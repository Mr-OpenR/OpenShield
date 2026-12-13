package com.openshield.adblock;

import android.app.Activity;
import android.app.AlertDialog;
import android.content.ActivityNotFoundException;
import android.content.Context;
import android.content.DialogInterface;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.net.ConnectivityManager;
import android.net.LinkProperties;
import android.net.Network;
import android.net.VpnService;
import android.os.Build;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;
import android.provider.Settings;
import android.text.format.DateUtils;
import android.view.View;
import android.view.inputmethod.InputMethodManager;
import android.widget.AdapterView;
import android.widget.ArrayAdapter;
import android.widget.Button;
import android.widget.EditText;
import android.widget.Spinner;
import android.widget.TextView;
import android.widget.Toast;

import java.text.NumberFormat;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.Set;

public class MainActivity extends Activity {

    private static final int REQ_VPN = 1;
    private static final int REQ_NOTIFY = 2;
    private static final String PERM_NOTIFY = "android.permission.POST_NOTIFICATIONS";

    private final Handler handler = new Handler(Looper.getMainLooper());
    private final NumberFormat nf = NumberFormat.getIntegerInstance();

    private TextView power;
    private TextView status;
    private TextView statBlocked;
    private TextView statTotal;
    private TextView statRules;
    private TextView listInfo;
    private TextView recentView;
    private TextView warning;
    private Button updateButton;
    private EditText domainInput;

    private boolean busy;
    private boolean startRequested;

    private final Runnable ticker = new Runnable() {
        @Override
        public void run() {
            refresh();
            handler.postDelayed(this, 1000);
        }
    };

    // ------------------------------------------------------------------ setup

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        power = findViewById(R.id.power);
        status = findViewById(R.id.status);
        statBlocked = findViewById(R.id.stat_blocked);
        statTotal = findViewById(R.id.stat_total);
        statRules = findViewById(R.id.stat_rules);
        listInfo = findViewById(R.id.list_info);
        recentView = findViewById(R.id.recent);
        warning = findViewById(R.id.warning);
        updateButton = findViewById(R.id.btn_update);
        domainInput = findViewById(R.id.domain_input);

        power.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                if (AdBlockVpnService.running || startRequested) stopProtection();
                else startProtection();
            }
        });

        Spinner dns = findViewById(R.id.dns_spinner);
        ArrayAdapter<String> adapter = new ArrayAdapter<>(this,
                android.R.layout.simple_spinner_item, getResources().getStringArray(R.array.dns_names));
        adapter.setDropDownViewResource(android.R.layout.simple_spinner_dropdown_item);
        dns.setAdapter(adapter);
        dns.setSelection(Prefs.upstreamIndex(this));
        dns.setOnItemSelectedListener(new AdapterView.OnItemSelectedListener() {
            @Override
            public void onItemSelected(AdapterView<?> parent, View view, int position, long id) {
                // Takes effect on the next DNS query; no restart needed.
                Prefs.get(MainActivity.this).edit().putInt(Prefs.KEY_UPSTREAM, position).apply();
            }

            @Override
            public void onNothingSelected(AdapterView<?> parent) {
            }
        });

        updateButton.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                downloadList(true);
            }
        });
        findViewById(R.id.btn_allow).setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                addCustom(Prefs.KEY_ALLOW, Prefs.KEY_BLOCK);
            }
        });
        findViewById(R.id.btn_block).setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                addCustom(Prefs.KEY_BLOCK, Prefs.KEY_ALLOW);
            }
        });
        findViewById(R.id.btn_manage).setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                showManageDialog();
            }
        });
        findViewById(R.id.btn_always_on).setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                openVpnSettings();
            }
        });
        recentView.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                showRecentAllowDialog();
            }
        });
        recentView.setOnLongClickListener(new View.OnLongClickListener() {
            @Override
            public boolean onLongClick(View v) {
                showRecentAllowDialog();
                return true;
            }
        });

        askNotificationPermission();
        loadListsInBackground();
        if (!Blocklist.hasDownloadedList(this)) downloadList(false);
    }

    @Override
    protected void onResume() {
        super.onResume();
        handler.post(ticker);
    }

    @Override
    protected void onPause() {
        handler.removeCallbacks(ticker);
        super.onPause();
    }

    // ------------------------------------------------------------------ start / stop

    private void startProtection() {
        Intent consent;
        try {
            consent = VpnService.prepare(this);
        } catch (RuntimeException e) {
            toast(getString(R.string.vpn_unavailable));
            return;
        }
        if (consent != null) {
            try {
                startActivityForResult(consent, REQ_VPN);
            } catch (ActivityNotFoundException e) {
                toast(getString(R.string.vpn_unavailable));
            }
        } else {
            onActivityResult(REQ_VPN, RESULT_OK, null);
        }
    }

    @Override
    protected void onActivityResult(int requestCode, int resultCode, Intent data) {
        super.onActivityResult(requestCode, resultCode, data);
        if (requestCode != REQ_VPN) return;
        if (resultCode != RESULT_OK) {
            toast(getString(R.string.vpn_denied));
            return;
        }
        Intent i = new Intent(this, AdBlockVpnService.class).setAction(AdBlockVpnService.ACTION_START);
        if (Build.VERSION.SDK_INT >= 26) startForegroundService(i);
        else startService(i);
        startRequested = true;
        handler.postDelayed(new Runnable() {
            @Override
            public void run() {
                startRequested = false;
            }
        }, 4000);
        refresh();
    }

    private void stopProtection() {
        startRequested = false;
        Intent i = new Intent(this, AdBlockVpnService.class).setAction(AdBlockVpnService.ACTION_STOP);
        try {
            startService(i);
        } catch (RuntimeException ignored) {
        }
        refresh();
    }

    // ------------------------------------------------------------------ screen refresh

    private void refresh() {
        boolean on = AdBlockVpnService.running;
        if (on) startRequested = false;

        if (on) {
            power.setText(R.string.on);
            power.setBackgroundResource(R.drawable.bg_power_on);
            status.setText(R.string.status_on);
            status.setTextColor(color(R.color.accent));
        } else if (startRequested) {
            power.setText(R.string.starting);
            power.setBackgroundResource(R.drawable.bg_power_off);
            status.setText(R.string.status_starting);
            status.setTextColor(color(R.color.muted));
        } else {
            power.setText(R.string.off);
            power.setBackgroundResource(R.drawable.bg_power_off);
            status.setText(R.string.status_off);
            status.setTextColor(color(R.color.muted));
        }

        statBlocked.setText(nf.format(AdBlockVpnService.sessionBlocked.get()));
        statTotal.setText(nf.format(AdBlockVpnService.totalBlocked(this)));
        statRules.setText(nf.format(Blocklist.ruleCount()));

        if (!busy) {
            long last = Prefs.get(this).getLong(Prefs.KEY_LAST_UPDATE, 0);
            listInfo.setText(last == 0
                    ? getString(R.string.list_never)
                    : getString(R.string.list_updated,
                    DateUtils.getRelativeTimeSpanString(last, System.currentTimeMillis(),
                            DateUtils.MINUTE_IN_MILLIS)));
        }

        List<String> recent = AdBlockVpnService.recentBlocked();
        if (recent.isEmpty()) {
            recentView.setText(on ? R.string.recent_empty_on : R.string.recent_empty_off);
        } else {
            StringBuilder sb = new StringBuilder();
            int max = Math.min(recent.size(), 25);
            for (int i = 0; i < max; i++) {
                if (i > 0) sb.append('\n');
                sb.append("•  ").append(recent.get(i));
            }
            recentView.setText(sb);
        }

        String privateDns = strictPrivateDns();
        if (privateDns != null) {
            warning.setVisibility(View.VISIBLE);
            warning.setText(getString(R.string.warn_private_dns, privateDns));
        } else {
            warning.setVisibility(View.GONE);
        }
    }

    /** Strict "Private DNS" (DNS-over-TLS to a named host) bypasses any DNS filter. */
    @SuppressWarnings("deprecation")
    private String strictPrivateDns() {
        if (Build.VERSION.SDK_INT < 28) return null;
        try {
            ConnectivityManager cm = (ConnectivityManager) getSystemService(Context.CONNECTIVITY_SERVICE);
            for (Network n : cm.getAllNetworks()) {
                LinkProperties lp = cm.getLinkProperties(n);
                if (lp != null && lp.getPrivateDnsServerName() != null) return lp.getPrivateDnsServerName();
            }
        } catch (RuntimeException ignored) {
        }
        return null;
    }

    // ------------------------------------------------------------------ blocklists

    private void loadListsInBackground() {
        new Thread(new Runnable() {
            @Override
            public void run() {
                Blocklist.load(getApplicationContext());
            }
        }, "OpenShield-load").start();
    }

    private void downloadList(final boolean userAsked) {
        if (busy) return;
        busy = true;
        updateButton.setEnabled(false);
        listInfo.setText(R.string.list_downloading);
        final Context app = getApplicationContext();
        new Thread(new Runnable() {
            @Override
            public void run() {
                String msg;
                try {
                    int n = Blocklist.download(app);
                    msg = getString(R.string.list_done, NumberFormat.getIntegerInstance().format(n));
                } catch (Exception e) {
                    msg = getString(R.string.list_failed, String.valueOf(e.getMessage()));
                }
                final String result = msg;
                handler.post(new Runnable() {
                    @Override
                    public void run() {
                        busy = false;
                        updateButton.setEnabled(true);
                        if (userAsked || result.startsWith("✓")) toast(result);
                        refresh();
                    }
                });
            }
        }, "OpenShield-download").start();
    }

    private void addCustom(String addKey, String removeKey) {
        String domain = Blocklist.normalize(domainInput.getText().toString()
                .replaceFirst("^[a-zA-Z]+://", "").replaceFirst("[/:?#].*$", ""));
        if (domain == null) {
            toast(getString(R.string.invalid_domain));
            return;
        }
        Set<String> add = Prefs.getSet(this, addKey);
        Set<String> remove = Prefs.getSet(this, removeKey);
        add.add(domain);
        remove.remove(domain);
        Prefs.putSet(this, addKey, add);
        Prefs.putSet(this, removeKey, remove);
        domainInput.setText("");
        hideKeyboard();
        loadListsInBackground();
        toast(getString(Prefs.KEY_ALLOW.equals(addKey) ? R.string.added_allow : R.string.added_block, domain));
    }

    private void showManageDialog() {
        final List<String> items = new ArrayList<>();
        final List<String> keys = new ArrayList<>();
        List<String> allow = new ArrayList<>(Prefs.getSet(this, Prefs.KEY_ALLOW));
        List<String> block = new ArrayList<>(Prefs.getSet(this, Prefs.KEY_BLOCK));
        Collections.sort(allow);
        Collections.sort(block);
        for (String d : allow) {
            items.add("✅  " + d);
            keys.add(Prefs.KEY_ALLOW);
        }
        for (String d : block) {
            items.add("⛔  " + d);
            keys.add(Prefs.KEY_BLOCK);
        }
        if (items.isEmpty()) {
            toast(getString(R.string.manage_empty));
            return;
        }
        new AlertDialog.Builder(this)
                .setTitle(R.string.manage_title)
                .setItems(items.toArray(new String[0]), new DialogInterface.OnClickListener() {
                    @Override
                    public void onClick(DialogInterface dialog, int which) {
                        String key = keys.get(which);
                        String domain = items.get(which).substring(3).trim();
                        Set<String> set = Prefs.getSet(MainActivity.this, key);
                        set.remove(domain);
                        Prefs.putSet(MainActivity.this, key, set);
                        loadListsInBackground();
                        toast(getString(R.string.removed, domain));
                    }
                })
                .setNegativeButton(R.string.close, null)
                .show();
    }

    /** Tap the "recently blocked" list to unblock something that broke an app. */
    private void showRecentAllowDialog() {
        final List<String> recent = AdBlockVpnService.recentBlocked();
        if (recent.isEmpty()) return;
        new AlertDialog.Builder(this)
                .setTitle(R.string.allow_recent_title)
                .setItems(recent.toArray(new String[0]), new DialogInterface.OnClickListener() {
                    @Override
                    public void onClick(DialogInterface dialog, int which) {
                        domainInput.setText(recent.get(which));
                        addCustom(Prefs.KEY_ALLOW, Prefs.KEY_BLOCK);
                    }
                })
                .setNegativeButton(R.string.close, null)
                .show();
    }

    // ------------------------------------------------------------------ misc

    private void openVpnSettings() {
        try {
            startActivity(new Intent(Settings.ACTION_VPN_SETTINGS));
            toast(getString(R.string.always_on_hint));
        } catch (ActivityNotFoundException e) {
            toast(getString(R.string.vpn_unavailable));
        }
    }

    private void askNotificationPermission() {
        if (Build.VERSION.SDK_INT >= 33
                && checkSelfPermission(PERM_NOTIFY) != PackageManager.PERMISSION_GRANTED) {
            requestPermissions(new String[]{PERM_NOTIFY}, REQ_NOTIFY);
        }
    }

    @SuppressWarnings("deprecation")
    private int color(int id) {
        return Build.VERSION.SDK_INT >= 23 ? getColor(id) : getResources().getColor(id);
    }

    private void hideKeyboard() {
        InputMethodManager imm = (InputMethodManager) getSystemService(Context.INPUT_METHOD_SERVICE);
        if (imm != null) imm.hideSoftInputFromWindow(domainInput.getWindowToken(), 0);
    }

    private void toast(String s) {
        Toast.makeText(this, s, Toast.LENGTH_LONG).show();
    }
}
