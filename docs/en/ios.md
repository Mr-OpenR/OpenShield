# OpenShield for iPhone and iPad

**[English](ios.md) · [العربية](../ar/ios.md) · [中文](../zh/ios.md)**

Blocks ads and trackers in **every app and browser** on your iPhone or iPad — Safari, Chrome, games, all apps.
Free, no App Store, no account, nothing runs in the background, no battery use.
Works on **iOS / iPadOS 14 and newer**.

**How it works:** you install a small Apple *DNS settings profile*. It tells your iPhone to look up website addresses
through **AdGuard DNS** over an encrypted connection (DNS-over-HTTPS). AdGuard DNS answers "nothing" for ad and tracker
domains, so ads cannot load. This uses a feature built into iOS, so nothing needs to be installed from the App Store.

> **Why is there no OpenShield app for iPhone?** Apple only allows ad-blocking VPN apps to be installed from the App Store
> or with a paid Apple developer account. A free app downloaded from GitHub cannot be installed on an iPhone.
> The profile is the free, ready-to-use way.

---

## 1. Download the profile (use Safari)

On your iPhone, open this link in **Safari** (Chrome and other browsers cannot install profiles):

**https://github.com/Mr-OpenR/OpenShield/releases/latest/download/OpenShield-iOS-Mac.mobileconfig**

Safari asks *"This website is trying to download a configuration profile. Do you want to allow this?"* → tap **Allow**.
You will see *"Profile Downloaded"* → tap **Close**.

## 2. Install it

1. Open **Settings**. At the top you see **Profile Downloaded** — tap it.
   (If not: **Settings → General → VPN & Device Management → OpenShield Ad Blocker**.)
2. Tap **Install** (top right) and enter your iPhone **passcode**.
3. A warning says the profile is *"Not Verified"* — this only means it is not signed by a company. Tap **Install** again.
4. Tap **Done**.

## 3. Check that it is on

**Settings → General → VPN & Device Management → DNS** must show **OpenShield DNS (AdGuard ad blocking)**
as selected (a check mark ✓). If you have more than one DNS entry, tap OpenShield to select it.

Done. Close and reopen your apps and Safari. Ads in apps, games and websites are now blocked on Wi-Fi and mobile data.

## 4. Problems

**A website or app does not work**
The profile cannot allow single domains. Turn it off temporarily: **Settings → General → VPN & Device Management →
DNS → Automatic**, use the app, then select OpenShield again.

**Ads still show**
- Close the app completely (swipe it away) and open it again.
- If you use a **VPN app**, it may replace the DNS setting while it is connected.
- Turn off **iCloud Private Relay** if it is on (**Settings → [your name] → iCloud → Private Relay**): it uses its own DNS in Safari.
- YouTube video ads and sponsored posts in social apps come from the same servers as the content and cannot be
  blocked by any DNS blocker.

**Public Wi-Fi login page does not appear (hotel, airport)**
Set DNS to **Automatic** for a moment, log in, then select OpenShield again.

**Mainland China**
AdGuard DNS may be slow or blocked in mainland China. If websites load slowly, remove the profile.

## 5. Remove

**Settings → General → VPN & Device Management → OpenShield Ad Blocker → Remove Profile.**
Your iPhone goes back to normal immediately.

## Privacy

DNS lookups go to AdGuard DNS (https://adguard-dns.io), encrypted. AdGuard says it does not log queries of its public DNS.
OpenShield has no servers and collects nothing. The profile file is plain text — you can read it in this repository
under `apple/OpenShield-iOS-Mac.mobileconfig`.
