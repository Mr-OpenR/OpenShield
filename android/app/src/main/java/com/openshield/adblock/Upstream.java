package com.openshield.adblock;

import java.net.InetAddress;
import java.net.UnknownHostException;

/** Public DNS resolvers that allowed (non-ad) queries are forwarded to. */
final class Upstream {
    /** Display names live in res/values/strings.xml (R.array.dns_names), same order. */
    private static final String[][] SERVERS = {
            {"1.1.1.1", "1.0.0.1"},
            {"9.9.9.9", "149.112.112.112"},
            {"8.8.8.8", "8.8.4.4"},
            {"94.140.14.14", "94.140.15.15"},
            {"223.5.5.5", "223.6.6.6"},
    };

    static final int COUNT = 5;

    private Upstream() {}

    /** Returns the primary and fallback server. IP literals never trigger a DNS lookup. */
    static InetAddress[] servers(int index) {
        String[] ips = SERVERS[(index < 0 || index >= SERVERS.length) ? 0 : index];
        InetAddress[] out = new InetAddress[ips.length];
        for (int i = 0; i < ips.length; i++) {
            try {
                out[i] = InetAddress.getByName(ips[i]);
            } catch (UnknownHostException e) {
                throw new IllegalStateException(e);
            }
        }
        return out;
    }
}
