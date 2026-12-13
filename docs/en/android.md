# OpenShield for Android phones and tablets

**[English](android.md) · [العربية](../ar/android.md) · [中文](../zh/android.md)**

Blocks ads, trackers and malware sites in **every app and browser** on your phone.
No root, no account, free forever (MIT License). Works on Android 5.0 and newer.

---

## 1. Download

On your phone, open this link in Chrome (or any browser):

**https://github.com/Mr-OpenR/OpenShield/releases/latest/download/OpenShield-Android.apk**

Or go to the [Releases page](https://github.com/Mr-OpenR/OpenShield/releases/latest) and tap
`OpenShield-Android.apk`. If the browser warns *"This type of file can harm your device"*, tap **Download anyway**.
The app is open source; the warning appears for every app that is not from the Play Store.

## 2. Install

1. Open the downloaded file (pull down the notification bar and tap the download, or open **Files → Downloads**).
2. Android asks: *"For your security, your phone is not allowed to install unknown apps from this source."*
   Tap **Settings** → switch on **Allow from this source** → press **Back**.
3. Tap **Install**, then **Open**.
4. If **Play Protect** shows *"Unsafe app blocked"* or *"Scan app"*, tap **More details → Install anyway**
   (or **Scan app**, which will report it as safe).

> Xiaomi / Redmi / POCO (MIUI, HyperOS): if installation is blocked, open **Settings → Additional settings →
> Privacy → Unknown sources** (or *Install via USB* on some models) and allow your browser / file manager.

## 3. Turn it on

1. Tap the big **OFF** button.
2. Android shows *"Connection request — OpenShield wants to set up a VPN connection"*. Tap **OK**.
   This VPN runs **only on your phone**. No data is sent to OpenShield or anyone else.
3. Android 13+: allow **notifications** so you can see that protection is running.
4. The button turns green: **ON**. A key icon 🔑 appears in the status bar.

On first start the app downloads the full blocklist (~88,000 domains). This needs internet for a few seconds.

## 4. Keep it always on (recommended)

1. In OpenShield tap **Keep it always on (Android VPN settings)**.
2. Tap the ⚙ next to **OpenShield**.
3. Switch on **Always-on VPN**. Leave *Block connections without VPN* **off**.

OpenShield also turns itself back on after a restart if it was on before.

**Battery optimisation (Samsung, Xiaomi, Huawei, Oppo, Vivo, OnePlus):** these phones may close background apps.
Go to **Settings → Apps → OpenShield → Battery** and choose **Unrestricted** / **No restrictions**.
On Xiaomi also enable **Autostart** for OpenShield.

## 5. Daily use

| Screen part | What it does |
|---|---|
| Big button | Turns blocking ON / OFF |
| Blocked now / Blocked total | Ads blocked in this session / since install |
| Rules | Number of blocked domains |
| DNS server | Where allowed (normal) lookups go: Cloudflare, Quad9 (also blocks malware), Google, AdGuard (blocks even more ads) or AliDNS (best in mainland China) |
| Update blocklist | Downloads the newest list. Do this every week or two |
| Always allow / Always block | Your own rules. "Block" also blocks all subdomains |
| Manage my rules | Tap a rule to delete it |
| Recently blocked | Live list. **Tap it** to allow something that broke an app |

## 6. Fixing problems

**Ads still show**
- Check that **Private DNS** is not set to a hostname: **Settings → Network & internet → Private DNS → Off** or
  **Automatic**. (Samsung: *Settings → Connections → More connection settings → Private DNS*.)
  The app shows a yellow warning if this is the problem.
- Close and reopen the app that shows ads (apps remember addresses for a few minutes).
- In Chrome: **Settings → Privacy and security → Use secure DNS → Off** (or *With your current service provider*).
  In Firefox: **Settings → DNS over HTTPS → Off**.
- Tap **Update blocklist**.

**An app or website stopped working**
Open OpenShield, tap the **Recently blocked** list and choose the domain to allow. Or type the domain
and tap **Always allow**.

**"VPN is not available" / another VPN app**
Android allows only one VPN at a time. Turning on another VPN app turns OpenShield off.

**OpenShield turns off by itself**
Set battery to **Unrestricted** (section 4) and turn on **Always-on VPN**.

## 7. What cannot be blocked

DNS blocking stops ads that come from ad servers: banners, pop-ups, video ads in most games and apps,
trackers and many malware sites. It **cannot** remove ads that come from the same server as the content,
such as **YouTube video ads in the YouTube app** or **sponsored posts** in Facebook, Instagram and TikTok.
This is true for every DNS or VPN ad blocker.

## 8. Update or remove

- **Update:** download the newest APK from the Releases page and install it over the old one.
  If Android says *"App not installed"* (the signature changed), uninstall the old version first.
- **Remove:** long-press the OpenShield icon → **Uninstall**. Nothing is left behind.

## 9. Privacy

OpenShield has no servers, no account, no analytics and no ads. It only connects to:
the DNS server you choose (for normal lookups) and `raw.githubusercontent.com` (to download the blocklist).
The full source code is in this repository.
