package com.openshield.adblock;

import android.app.Notification;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.net.VpnService;
import android.os.Build;
import android.os.Handler;
import android.os.Looper;
import android.os.ParcelFileDescriptor;
import android.system.ErrnoException;
import android.system.Os;
import android.system.OsConstants;
import android.system.StructPollfd;
import android.util.Log;

import java.io.FileDescriptor;
import java.io.IOException;
import java.net.DatagramPacket;
import java.net.DatagramSocket;
import java.net.InetAddress;
import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;
import java.util.concurrent.LinkedBlockingQueue;
import java.util.concurrent.ThreadPoolExecutor;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.atomic.AtomicLong;

/**
 * A local, on-device VPN that only carries DNS traffic.
 *
 * Android is told that the device's DNS server is 10.111.222.2, and only that one
 * address is routed into this VPN. Every DNS question from every app therefore
 * arrives here. Ad/tracker domains are answered with 0.0.0.0; everything else is
 * forwarded to the chosen public DNS resolver. All other internet traffic never
 * touches the VPN, so speed and battery use are unaffected.
 */
public class AdBlockVpnService extends VpnService implements Runnable {

    static final String ACTION_START = "com.openshield.adblock.START";
    static final String ACTION_STOP = "com.openshield.adblock.STOP";

    private static final String TAG = "OpenShield";
    private static final String CHANNEL_ID = "protection";
    private static final int NOTIFICATION_ID = 1;
    private static final int FGS_TYPE_SPECIAL_USE = 0x40000000; // ServiceInfo, API 34
    private static final String VPN_ADDRESS = "10.111.222.1";
    private static final String VPN_DNS = "10.111.222.2";
    private static final int UPSTREAM_TIMEOUT_MS = 4000;
    private static final int MAX_RECENT = 60;

    // Live status, read by the screen (same process).
    static volatile boolean running;
    static final AtomicLong sessionBlocked = new AtomicLong();
    static final AtomicLong sessionQueries = new AtomicLong();
    private static final ArrayDeque<String> recent = new ArrayDeque<>();
    private static volatile long totalBase;
    private static long savedSession;

    private final Handler main = new Handler(Looper.getMainLooper());
    private final Object writeLock = new Object();

    private volatile ParcelFileDescriptor tun;
    private Thread worker;
    private FileDescriptor stopReadFd;
    private FileDescriptor stopWriteFd;
    private ThreadPoolExecutor pool;
    private volatile boolean stopping;

    // ------------------------------------------------------------------ lifecycle

    @Override
    public int onStartCommand(Intent intent, int flags, int startId) {
        String action = intent == null ? null : intent.getAction();
        if (ACTION_STOP.equals(action)) {
            Prefs.setEnabled(this, false);
            stopEverything();
            return START_NOT_STICKY;
        }
        // ACTION_START, the system's always-on VPN start, or a sticky restart.
        showForegroundNotification();
        Prefs.setEnabled(this, true);
        if (worker == null) startWorker();
        return START_STICKY;
    }

    @Override
    public void onRevoke() {
        // Another VPN app took over, or the user disconnected us in Settings.
        Prefs.setEnabled(this, false);
        stopEverything();
    }

    @Override
    public void onDestroy() {
        shutdownWorker();
        super.onDestroy();
    }

    private void startWorker() {
        stopping = false;
        try {
            FileDescriptor[] pipe = Os.pipe();
            stopReadFd = pipe[0];
            stopWriteFd = pipe[1];
        } catch (ErrnoException e) {
            Log.e(TAG, "pipe failed", e);
            stopEverything();
            return;
        }
        pool = new ThreadPoolExecutor(4, 16, 30, TimeUnit.SECONDS,
                new LinkedBlockingQueue<Runnable>(512), new ThreadPoolExecutor.DiscardOldestPolicy());
        worker = new Thread(this, "OpenShield-DNS");
        worker.start();
    }

    private void shutdownWorker() {
        stopping = true;
        Thread w = worker;
        worker = null;
        FileDescriptor wfd = stopWriteFd;
        stopWriteFd = null;
        if (wfd != null) {
            try {
                Os.close(wfd); // wakes up poll() in the worker
            } catch (ErrnoException ignored) {
            }
        }
        if (w != null) {
            w.interrupt();
            try {
                w.join(3000);
            } catch (InterruptedException ignored) {
            }
        }
    }

    private void stopEverything() {
        shutdownWorker();
        if (Build.VERSION.SDK_INT >= 24) {
            stopForeground(STOP_FOREGROUND_REMOVE);
        } else {
            //noinspection deprecation
            stopForeground(true);
        }
        stopSelf();
    }

    // ------------------------------------------------------------------ packet loop

    @Override
    public void run() {
        byte[] buf = new byte[32767];
        try {
            Blocklist.load(this);

            Builder b = new Builder();
            b.setSession(getString(R.string.app_name));
            b.addAddress(VPN_ADDRESS, 24);
            b.addDnsServer(VPN_DNS);
            b.addRoute(VPN_DNS, 32);
            b.setMtu(1500);
            b.setConfigureIntent(openAppIntent());
            try {
                // Our own traffic (blocklist downloads, forwarded DNS) skips the VPN.
                b.addDisallowedApplication(getPackageName());
            } catch (PackageManager.NameNotFoundException ignored) {
            }
            if (Build.VERSION.SDK_INT >= 29) b.setMetered(false);

            tun = b.establish();
            if (tun == null) {
                Log.w(TAG, "VPN permission missing; cannot start");
                return;
            }
            FileDescriptor tunFd = tun.getFileDescriptor();

            StructPollfd tunPoll = new StructPollfd();
            tunPoll.fd = tunFd;
            tunPoll.events = (short) OsConstants.POLLIN;
            StructPollfd stopPoll = new StructPollfd();
            stopPoll.fd = stopReadFd;
            stopPoll.events = (short) OsConstants.POLLIN;
            StructPollfd[] polls = {tunPoll, stopPoll};

            sessionBlocked.set(0);
            sessionQueries.set(0);
            totalBase = Prefs.get(this).getLong(Prefs.KEY_TOTAL_BLOCKED, 0);
            savedSession = 0;
            running = true;

            while (!stopping) {
                try {
                    Os.poll(polls, -1);
                } catch (ErrnoException e) {
                    if (e.errno == OsConstants.EINTR) continue;
                    throw e;
                }
                if (stopPoll.revents != 0 || stopping) break;
                if ((tunPoll.revents & (OsConstants.POLLERR | OsConstants.POLLNVAL)) != 0) break;
                if ((tunPoll.revents & OsConstants.POLLIN) == 0) continue;

                int n;
                try {
                    n = Os.read(tunFd, buf, 0, buf.length);
                } catch (ErrnoException e) {
                    if (e.errno == OsConstants.EAGAIN || e.errno == OsConstants.EINTR) continue;
                    throw e;
                }
                if (n > 0) handlePacket(buf, n);
            }
        } catch (Exception e) {
            Log.e(TAG, "DNS loop stopped", e);
        } finally {
            running = false;
            saveTotal();
            if (pool != null) pool.shutdownNow();
            ParcelFileDescriptor t = tun;
            tun = null;
            if (t != null) {
                try {
                    t.close();
                } catch (IOException ignored) {
                }
            }
            FileDescriptor rfd = stopReadFd;
            stopReadFd = null;
            if (rfd != null) {
                try {
                    Os.close(rfd);
                } catch (ErrnoException ignored) {
                }
            }
            if (!stopping) {
                // Ended by itself (error or missing permission): tidy up the service too.
                main.post(new Runnable() {
                    @Override
                    public void run() {
                        stopEverything();
                    }
                });
            }
        }
    }

    private void handlePacket(byte[] buf, int len) {
        final Packets.Query q = Packets.parse(buf, len);
        if (q == null) return;
        sessionQueries.incrementAndGet();

        if (q.name != null && q.questionCount == 1 && Blocklist.isBlocked(q.name)) {
            if (sessionBlocked.incrementAndGet() % 25 == 0) saveTotal();
            addRecent(q.name);
            writeToTun(Packets.reply(q, Packets.blockedAnswer(q)));
            return;
        }

        final InetAddress[] servers = Upstream.servers(Prefs.upstreamIndex(this));
        try {
            pool.execute(new Runnable() {
                @Override
                public void run() {
                    forward(q, servers);
                }
            });
        } catch (RuntimeException ignored) {
            // Pool is shutting down.
        }
    }

    private void forward(Packets.Query q, InetAddress[] servers) {
        byte[] rbuf = new byte[8192];
        for (InetAddress server : servers) {
            DatagramSocket s = null;
            try {
                s = new DatagramSocket();
                protect(s);
                s.setSoTimeout(UPSTREAM_TIMEOUT_MS);
                s.send(new DatagramPacket(q.dns, q.dns.length, server, 53));
                DatagramPacket rp = new DatagramPacket(rbuf, rbuf.length);
                s.receive(rp);
                int n = rp.getLength();
                if (n >= 12 && rbuf[0] == q.dns[0] && rbuf[1] == q.dns[1]) {
                    writeToTun(Packets.reply(q, Arrays.copyOf(rbuf, n)));
                    return;
                }
            } catch (IOException e) {
                // Timeout or network change: try the fallback server.
            } finally {
                if (s != null) s.close();
            }
        }
    }

    private void writeToTun(byte[] packet) {
        if (packet == null) return;
        ParcelFileDescriptor t = tun;
        if (t == null) return;
        synchronized (writeLock) {
            try {
                Os.write(t.getFileDescriptor(), packet, 0, packet.length);
            } catch (Exception ignored) {
                // Interface closed or queue full; the app will simply retry its query.
            }
        }
    }

    // ------------------------------------------------------------------ status helpers

    private static void addRecent(String domain) {
        synchronized (recent) {
            recent.remove(domain);
            recent.addFirst(domain);
            while (recent.size() > MAX_RECENT) recent.removeLast();
        }
    }

    /** Ads blocked since the app was installed. */
    static long totalBlocked(android.content.Context c) {
        if (running) return totalBase + sessionBlocked.get();
        return Prefs.get(c).getLong(Prefs.KEY_TOTAL_BLOCKED, 0);
    }

    private synchronized void saveTotal() {
        long session = sessionBlocked.get();
        if (session == savedSession) return;
        savedSession = session;
        Prefs.get(this).edit().putLong(Prefs.KEY_TOTAL_BLOCKED, totalBase + session).apply();
    }

    static List<String> recentBlocked() {
        synchronized (recent) {
            return new ArrayList<>(recent);
        }
    }

    // ------------------------------------------------------------------ notification

    private PendingIntent openAppIntent() {
        Intent i = new Intent(this, MainActivity.class).addFlags(Intent.FLAG_ACTIVITY_SINGLE_TOP);
        return PendingIntent.getActivity(this, 0, i, pendingFlags());
    }

    private static int pendingFlags() {
        int f = PendingIntent.FLAG_UPDATE_CURRENT;
        if (Build.VERSION.SDK_INT >= 23) f |= PendingIntent.FLAG_IMMUTABLE;
        return f;
    }

    @SuppressWarnings("deprecation")
    private void showForegroundNotification() {
        NotificationManager nm = (NotificationManager) getSystemService(NOTIFICATION_SERVICE);
        Notification.Builder nb;
        if (Build.VERSION.SDK_INT >= 26) {
            NotificationChannel ch = new NotificationChannel(CHANNEL_ID,
                    getString(R.string.channel_name), NotificationManager.IMPORTANCE_LOW);
            ch.setShowBadge(false);
            nm.createNotificationChannel(ch);
            nb = new Notification.Builder(this, CHANNEL_ID);
        } else {
            nb = new Notification.Builder(this).setPriority(Notification.PRIORITY_LOW);
        }

        Intent stop = new Intent(this, AdBlockVpnService.class).setAction(ACTION_STOP);
        PendingIntent stopPi = PendingIntent.getService(this, 1, stop, pendingFlags());

        nb.setSmallIcon(R.drawable.ic_shield)
                .setContentTitle(getString(R.string.notif_title))
                .setContentText(getString(R.string.notif_text))
                .setOngoing(true)
                .setShowWhen(false)
                .setContentIntent(openAppIntent())
                .addAction(R.drawable.ic_shield, getString(R.string.stop), stopPi);

        Notification n = nb.build();
        if (Build.VERSION.SDK_INT >= 34) {
            startForeground(NOTIFICATION_ID, n, FGS_TYPE_SPECIAL_USE);
        } else {
            startForeground(NOTIFICATION_ID, n);
        }
    }
}
