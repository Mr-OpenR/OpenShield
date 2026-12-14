package com.stillgate.adblock;

import android.content.Context;

import java.io.BufferedReader;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.util.Collections;
import java.util.HashSet;
import java.util.Locale;
import java.util.Set;

/**
 * Holds the domains to block.
 *
 * Two kinds of rules:
 *  - "exact" rules come from the downloaded hosts list and block only that host name.
 *  - "wildcard" rules (built-in list + domains the user blocks) also block every subdomain.
 * The user's allow list always wins.
 */
final class Blocklist {
    /** Stillgate's blocklist: compiled only from MIT-licensed sources (see lists/ in the repository). */
    static final String DOWNLOAD_URL =
            "https://raw.githubusercontent.com/Mr-OpenR/OpenShield/main/lists/stillgate-hosts.txt";

    private static final String DOWNLOADED_FILE = "hosts_downloaded.txt";
    private static final String BUILTIN_ASSET = "blocklist_builtin.txt";

    private static volatile Set<String> exact = Collections.emptySet();
    private static volatile Set<String> wildcard = Collections.emptySet();
    private static volatile Set<String> allowed = Collections.emptySet();

    private Blocklist() {}

    /** (Re)loads all lists. Takes ~1 s for a large list, so call it off the main thread. */
    static synchronized void load(Context ctx) {
        Set<String> wild = new HashSet<>();
        try (InputStream in = ctx.getAssets().open(BUILTIN_ASSET)) {
            parse(in, wild);
        } catch (IOException ignored) {
        }
        for (String d : Prefs.getSet(ctx, Prefs.KEY_BLOCK)) {
            String n = normalize(d);
            if (n != null) wild.add(n);
        }

        Set<String> ex = new HashSet<>(200_000);
        File f = new File(ctx.getFilesDir(), DOWNLOADED_FILE);
        if (f.exists()) {
            try (InputStream in = new FileInputStream(f)) {
                parse(in, ex);
            } catch (IOException ignored) {
            }
        }

        Set<String> allow = new HashSet<>();
        for (String d : Prefs.getSet(ctx, Prefs.KEY_ALLOW)) {
            String n = normalize(d);
            if (n != null) allow.add(n);
        }

        wildcard = wild;
        exact = ex;
        allowed = allow;
    }

    static int ruleCount() {
        return exact.size() + wildcard.size();
    }

    static boolean hasDownloadedList(Context ctx) {
        return new File(ctx.getFilesDir(), DOWNLOADED_FILE).exists();
    }

    /** True if DNS lookups for this domain should be answered with 0.0.0.0. */
    static boolean isBlocked(String domain) {
        Set<String> allow = allowed;
        Set<String> wild = wildcard;
        Set<String> ex = exact;

        // Allow list wins, and it covers subdomains too.
        String d = domain;
        while (true) {
            if (allow.contains(d)) return false;
            int dot = d.indexOf('.');
            if (dot < 0) break;
            d = d.substring(dot + 1);
        }

        if (ex.contains(domain)) return true;

        d = domain;
        while (true) {
            if (wild.contains(d)) return true;
            int dot = d.indexOf('.');
            if (dot < 0) return false;
            d = d.substring(dot + 1);
        }
    }

    /** Downloads the big hosts list, checks it, saves it and reloads. Blocking network call. */
    static int download(Context ctx) throws IOException {
        File dir = ctx.getFilesDir();
        File tmp = new File(dir, DOWNLOADED_FILE + ".tmp");
        HttpURLConnection c = (HttpURLConnection) new URL(DOWNLOAD_URL).openConnection();
        c.setConnectTimeout(20_000);
        c.setReadTimeout(60_000);
        c.setRequestProperty("User-Agent", "Stillgate-Android");
        try {
            int code = c.getResponseCode();
            if (code != HttpURLConnection.HTTP_OK) throw new IOException("Server answered HTTP " + code);
            try (InputStream in = c.getInputStream(); OutputStream out = new FileOutputStream(tmp)) {
                byte[] buf = new byte[16 * 1024];
                int n;
                while ((n = in.read(buf)) > 0) out.write(buf, 0, n);
            }
        } finally {
            c.disconnect();
        }

        Set<String> check = new HashSet<>(200_000);
        try (InputStream in = new FileInputStream(tmp)) {
            parse(in, check);
        }
        if (check.size() < 1000) {
            //noinspection ResultOfMethodCallIgnored
            tmp.delete();
            throw new IOException("Downloaded list looks invalid (" + check.size() + " entries)");
        }
        File dst = new File(dir, DOWNLOADED_FILE);
        if (!tmp.renameTo(dst)) throw new IOException("Could not save the list");
        Prefs.get(ctx).edit().putLong(Prefs.KEY_LAST_UPDATE, System.currentTimeMillis()).apply();
        load(ctx);
        return check.size();
    }

    /** Accepts hosts-file lines ("0.0.0.0 ads.example.com"), plain domains and "||domain^" rules. */
    static void parse(InputStream in, Set<String> out) throws IOException {
        BufferedReader r = new BufferedReader(new InputStreamReader(in, "UTF-8"));
        String line;
        while ((line = r.readLine()) != null) {
            int hash = line.indexOf('#');
            if (hash >= 0) line = line.substring(0, hash);
            line = line.trim();
            if (line.isEmpty() || line.startsWith("!")) continue;

            if (line.startsWith("||")) {
                int end = line.indexOf('^');
                String host = normalize(end > 2 ? line.substring(2, end) : line.substring(2));
                if (host != null) out.add(host);
                continue;
            }

            String[] parts = line.split("\\s+");
            if (parts.length == 1) {
                String host = normalize(parts[0]);
                if (host != null) out.add(host);
            } else if (looksLikeIp(parts[0])) {
                for (int i = 1; i < parts.length; i++) {
                    String host = normalize(parts[i]);
                    if (host != null) out.add(host);
                }
            }
        }
    }

    /** Lower-cases and validates a domain name. Returns null if it is not a usable domain. */
    static String normalize(String raw) {
        if (raw == null) return null;
        String d = raw.trim().toLowerCase(Locale.ROOT);
        if (d.startsWith("*.")) d = d.substring(2);
        while (d.endsWith(".")) d = d.substring(0, d.length() - 1);
        if (d.length() < 3 || d.length() > 253 || d.indexOf('.') < 0) return null;
        if (d.startsWith(".") || d.contains("..")) return null;
        boolean hasLetter = false;
        for (int i = 0; i < d.length(); i++) {
            char ch = d.charAt(i);
            boolean ok = (ch >= 'a' && ch <= 'z') || (ch >= '0' && ch <= '9') || ch == '-' || ch == '.' || ch == '_';
            if (!ok) return null;
            if (ch >= 'a' && ch <= 'z') hasLetter = true;
        }
        if (!hasLetter) return null; // an IP address, not a domain
        if (d.equals("localhost.localdomain") || d.equals("local") || d.equals("broadcasthost")) return null;
        return d;
    }

    private static boolean looksLikeIp(String s) {
        if (s.isEmpty()) return false;
        for (int i = 0; i < s.length(); i++) {
            char ch = s.charAt(i);
            boolean ok = (ch >= '0' && ch <= '9') || ch == '.' || ch == ':'
                    || (ch >= 'a' && ch <= 'f') || (ch >= 'A' && ch <= 'F');
            if (!ok) return false;
        }
        return s.indexOf('.') >= 0 || s.indexOf(':') >= 0;
    }
}
