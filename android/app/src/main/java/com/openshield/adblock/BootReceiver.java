package com.openshield.adblock;

import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import android.net.VpnService;
import android.os.Build;

/** Turns protection back on after a reboot or app update, if it was on before. */
public class BootReceiver extends BroadcastReceiver {
    @Override
    public void onReceive(Context context, Intent intent) {
        String action = intent == null ? null : intent.getAction();
        if (!Intent.ACTION_BOOT_COMPLETED.equals(action)
                && !Intent.ACTION_MY_PACKAGE_REPLACED.equals(action)) return;
        if (!Prefs.isEnabled(context)) return;
        // Only possible if the user already granted the VPN permission.
        if (VpnService.prepare(context) != null) return;

        Intent start = new Intent(context, AdBlockVpnService.class)
                .setAction(AdBlockVpnService.ACTION_START);
        try {
            if (Build.VERSION.SDK_INT >= 26) {
                context.startForegroundService(start);
            } else {
                context.startService(start);
            }
        } catch (RuntimeException ignored) {
            // Some phones block background starts; the user can tap Start.
        }
    }
}
