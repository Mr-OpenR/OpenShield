package com.openshield.adblock;

import android.content.Context;
import android.content.SharedPreferences;

import java.util.HashSet;
import java.util.Set;

/** Small wrapper around SharedPreferences. */
final class Prefs {
    private static final String NAME = "openshield";

    static final String KEY_ENABLED = "enabled";
    static final String KEY_UPSTREAM = "upstream";
    static final String KEY_ALLOW = "allow";
    static final String KEY_BLOCK = "block";
    static final String KEY_LAST_UPDATE = "last_update";
    static final String KEY_TOTAL_BLOCKED = "total_blocked";

    private Prefs() {}

    static SharedPreferences get(Context c) {
        return c.getApplicationContext().getSharedPreferences(NAME, Context.MODE_PRIVATE);
    }

    static Set<String> getSet(Context c, String key) {
        Set<String> stored = get(c).getStringSet(key, null);
        return stored == null ? new HashSet<String>() : new HashSet<>(stored);
    }

    static void putSet(Context c, String key, Set<String> value) {
        get(c).edit().putStringSet(key, new HashSet<>(value)).apply();
    }

    static boolean isEnabled(Context c) {
        return get(c).getBoolean(KEY_ENABLED, false);
    }

    static void setEnabled(Context c, boolean enabled) {
        get(c).edit().putBoolean(KEY_ENABLED, enabled).apply();
    }

    static int upstreamIndex(Context c) {
        int i = get(c).getInt(KEY_UPSTREAM, 0);
        return (i < 0 || i >= Upstream.NAMES.length) ? 0 : i;
    }
}
