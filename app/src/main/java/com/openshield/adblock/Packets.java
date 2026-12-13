package com.openshield.adblock;

import java.util.Arrays;
import java.util.Locale;

/** Minimal IPv4 / UDP / DNS packet parsing and building. No external libraries. */
final class Packets {

    static final int TYPE_A = 1;
    static final int TYPE_AAAA = 28;
    private static final int CLASS_IN = 1;

    /** A DNS query read from the VPN interface. */
    static final class Query {
        byte[] srcIp = new byte[4];
        byte[] dstIp = new byte[4];
        int srcPort;
        int dstPort;
        byte[] dns;          // the DNS message (UDP payload)
        String name;         // question name, lower-case, no trailing dot; null if unparseable
        int qtype;
        int qclass;
        int questionEnd;     // offset in dns just after the first question
        int questionCount;
    }

    private Packets() {}

    /** Parses an IPv4 UDP packet sent to port 53. Returns null for anything else. */
    static Query parse(byte[] p, int len) {
        if (len < 20 + 8 + 12) return null;
        if (((p[0] >> 4) & 0xF) != 4) return null;
        int ihl = (p[0] & 0xF) * 4;
        if (ihl < 20 || len < ihl + 8) return null;
        int totalLen = u16(p, 2);
        if (totalLen < ihl + 8 || totalLen > len) return null;
        if ((p[9] & 0xFF) != 17) return null;               // UDP only
        if ((u16(p, 6) & 0x3FFF) != 0) return null;         // ignore fragments
        int dstPort = u16(p, ihl + 2);
        if (dstPort != 53) return null;
        int udpLen = u16(p, ihl + 4);
        if (udpLen < 8 + 12 || ihl + udpLen > totalLen) return null;

        Query q = new Query();
        System.arraycopy(p, 12, q.srcIp, 0, 4);
        System.arraycopy(p, 16, q.dstIp, 0, 4);
        q.srcPort = u16(p, ihl);
        q.dstPort = dstPort;
        q.dns = Arrays.copyOfRange(p, ihl + 8, ihl + udpLen);

        byte[] d = q.dns;
        if ((d[2] & 0x80) != 0) return null;                // a response, not a query
        q.questionCount = u16(d, 4);
        if (q.questionCount < 1) return q;

        StringBuilder sb = new StringBuilder();
        int pos = 12;
        while (true) {
            if (pos >= d.length) return q;
            int l = d[pos] & 0xFF;
            if (l == 0) {
                pos++;
                break;
            }
            if ((l & 0xC0) != 0 || pos + 1 + l > d.length || sb.length() > 255) return q;
            if (sb.length() > 0) sb.append('.');
            for (int i = 0; i < l; i++) sb.append((char) (d[pos + 1 + i] & 0xFF));
            pos += 1 + l;
        }
        if (pos + 4 > d.length) return q;
        q.qtype = u16(d, pos);
        q.qclass = u16(d, pos + 2);
        q.questionEnd = pos + 4;
        q.name = sb.toString().toLowerCase(Locale.ROOT);
        return q;
    }

    /**
     * Builds the DNS answer for a blocked name: 0.0.0.0 for A, :: for AAAA,
     * and NXDOMAIN for any other record type. Only valid when questionCount == 1.
     */
    static byte[] blockedAnswer(Query q) {
        byte[] d = q.dns;
        boolean a = q.qtype == TYPE_A && q.qclass == CLASS_IN;
        boolean aaaa = q.qtype == TYPE_AAAA && q.qclass == CLASS_IN;
        boolean withAnswer = a || aaaa;
        int rdLen = a ? 4 : 16;
        int answerLen = withAnswer ? 2 + 2 + 2 + 4 + 2 + rdLen : 0;

        byte[] out = new byte[q.questionEnd + answerLen];
        System.arraycopy(d, 0, out, 0, q.questionEnd);

        int flags = u16(d, 2);
        int newFlags = 0x8000              // QR: response
                | (flags & 0x7800)         // opcode
                | (flags & 0x0100)         // RD
                | 0x0080                   // RA
                | (withAnswer ? 0 : 3);    // RCODE: NOERROR or NXDOMAIN
        put16(out, 2, newFlags);
        put16(out, 4, 1);
        put16(out, 6, withAnswer ? 1 : 0);
        put16(out, 8, 0);
        put16(out, 10, 0);

        if (withAnswer) {
            int p = q.questionEnd;
            put16(out, p, 0xC00C);         // pointer to the question name
            put16(out, p + 2, q.qtype);
            put16(out, p + 4, CLASS_IN);
            put32(out, p + 6, 300);        // TTL 5 minutes
            put16(out, p + 10, rdLen);     // address bytes stay 0 => 0.0.0.0 / ::
        }
        return out;
    }

    /** Wraps a DNS message in IPv4 + UDP headers, going back to the app that asked. */
    static byte[] reply(Query q, byte[] dns) {
        int udpLen = 8 + dns.length;
        int total = 20 + udpLen;
        if (total > 65535) return null;
        byte[] p = new byte[total];

        p[0] = 0x45;                       // IPv4, 20-byte header
        put16(p, 2, total);
        p[6] = 0x40;                       // don't fragment
        p[8] = 64;                         // TTL
        p[9] = 17;                         // UDP
        System.arraycopy(q.dstIp, 0, p, 12, 4);
        System.arraycopy(q.srcIp, 0, p, 16, 4);
        put16(p, 10, checksum(p, 0, 20, 0));

        put16(p, 20, q.dstPort);
        put16(p, 22, q.srcPort);
        put16(p, 24, udpLen);
        System.arraycopy(dns, 0, p, 28, dns.length);

        long pseudo = 0;
        pseudo += u16(p, 12) + u16(p, 14) + u16(p, 16) + u16(p, 18);
        pseudo += 17;
        pseudo += udpLen;
        int udpSum = checksum(p, 20, udpLen, pseudo);
        put16(p, 26, udpSum == 0 ? 0xFFFF : udpSum);
        return p;
    }

    private static int checksum(byte[] b, int off, int len, long initial) {
        long sum = initial;
        int i = off;
        int end = off + len;
        while (i + 1 < end) {
            sum += ((b[i] & 0xFF) << 8) | (b[i + 1] & 0xFF);
            i += 2;
        }
        if (i < end) sum += (b[i] & 0xFF) << 8;
        while ((sum >> 16) != 0) sum = (sum & 0xFFFF) + (sum >> 16);
        return (int) (~sum & 0xFFFF);
    }

    static int u16(byte[] b, int off) {
        return ((b[off] & 0xFF) << 8) | (b[off + 1] & 0xFF);
    }

    private static void put16(byte[] b, int off, int v) {
        b[off] = (byte) (v >> 8);
        b[off + 1] = (byte) v;
    }

    private static void put32(byte[] b, int off, int v) {
        b[off] = (byte) (v >> 24);
        b[off + 1] = (byte) (v >> 16);
        b[off + 2] = (byte) (v >> 8);
        b[off + 3] = (byte) v;
    }
}
