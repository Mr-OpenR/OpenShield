# OpenShield — free ad blocker for Android (MIT)

OpenShield blocks ads, trackers and known malware domains in **every app and browser** on your
Android phone. No root, no account, no subscription, no data collection. MIT licensed.

## How it works

OpenShield creates a small **local VPN on your phone** that carries only DNS lookups
(the "phone book" requests apps make before connecting to a server).

* If an app asks for an ad or tracker domain (for example `ads.doubleclick.net`),
  OpenShield answers `0.0.0.0`, so the ad never loads.
* Every other lookup is forwarded to the public DNS server you choose
  (Cloudflare, Quad9, Google or AdGuard).
* Your normal internet traffic does **not** go through the VPN, so speed and battery are not affected.
  Nothing is sent to any OpenShield server — there isn't one.

Blocklists:

* A built-in list of ~150 major ad networks, in-app ad SDKs and trackers (blocks subdomains too).
* The **Steven Black unified hosts list** (~88,000 ad + malware domains, MIT licensed),
  downloaded on first start and refreshable with **Update blocklist**.
* Your own rules: **Always allow** / **Always block** any domain.

## Install

1. Download `OpenShield.apk` to your phone.
2. Open it. Android will ask to allow installing from this source (Chrome / Files) — allow it.
3. Open **OpenShield**, tap the big **OFF** button, and accept the VPN request.
4. Recommended: tap **Keep it always on**, open the ⚙ next to OpenShield and switch on **Always-on VPN**.

Works on Android 5.0 to Android 15+.

## Important tips

* **Private DNS:** if Settings → Network → *Private DNS* is set to a hostname, Android bypasses
  every DNS filter. Set it to **Off** or **Automatic**. The app shows a warning when this happens.
* **Only one VPN at a time:** Android allows one VPN app. Starting another VPN turns OpenShield off.
* **Browsers with their own "Secure DNS / DNS over HTTPS"** (e.g. Firefox, Chrome with a custom
  provider) skip system DNS. Turn that option off, or set it to "use current provider".
* **Something broke?** Long-press the *Recently blocked* list and allow the domain.

## Limits (true for every DNS ad blocker)

DNS blocking cannot remove ads that come from the **same server as the content**, such as
YouTube video ads in the YouTube app, or sponsored posts in Facebook/Instagram/TikTok feeds.
Banner, pop-up and in-app game ads from ad networks are blocked very well.

## Build it yourself

No third-party libraries — only the Android framework.

* **Android Studio:** File → Open → this folder → Build → Build APK(s).
* **Command line:** `./gradlew assembleRelease` (needs JDK 17 and the Android SDK).
  The APK appears in `app/build/outputs/apk/release/`.
* **GitHub (no PC needed):** push this folder to a GitHub repository. The included workflow
  `.github/workflows/build-apk.yml` builds the APK automatically; download it from the
  **Actions** tab → latest run → *Artifacts*. Push a tag like `v1.0.0` to publish a Release.

Without your own signing key, the release APK is signed with a debug key. That installs fine,
but to install future updates over it, keep signing with the same key (add the
`KEYSTORE_BASE64`, `KEYSTORE_PASSWORD`, `KEY_ALIAS`, `KEY_PASSWORD` repository secrets).

## Project layout

```
app/src/main/java/com/openshield/adblock/
  AdBlockVpnService.java   local DNS-only VPN, blocking + forwarding
  Packets.java             IPv4 / UDP / DNS parsing and replies
  Blocklist.java           list loading, download, matching
  MainActivity.java        the screen
  BootReceiver.java        restarts protection after reboot
  Prefs.java, Upstream.java
app/src/main/assets/blocklist_builtin.txt
```

## License

MIT — see [LICENSE](LICENSE). The downloadable hosts list is © Steven Black, also MIT licensed
(https://github.com/StevenBlack/hosts).
