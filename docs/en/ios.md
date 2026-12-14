# Stillgate for iPhone and iPad

**[English](ios.md) · [العربية](../ar/ios.md) · [中文](../zh/ios.md)**

Blocks ads and trackers in **every app and browser** on your iPhone or iPad — Safari, Chrome, games, all apps.
Free, no App Store, no account, nothing runs in the background, no battery use.
Works on **iOS / iPadOS 14 and newer**.

**How it works:** you install a small Apple *DNS settings profile*. It tells your iPhone to look up website addresses
through **AdGuard DNS** over an encrypted connection (DNS-over-HTTPS). AdGuard DNS answers "nothing" for ad and tracker
domains, so ads cannot load. This uses a feature built into iOS, so nothing needs to be installed from the App Store.

> **Why is there no Stillgate app for iPhone?** Apple only allows ad-blocking VPN apps to be installed from the App Store
> or with a paid Apple developer account. A free app downloaded from GitHub cannot be installed on an iPhone.
> The profile is the free, ready-to-use way.

---

## 1. Download the profile (use Safari)

1. On the iPhone, open **Safari** (Chrome and other browsers cannot install profiles).
2. Open this address: **https://github.com/Mr-OpenR/Stillgate/releases/latest/download/Stillgate-iOS-Mac.mobileconfig**
3. Tap **Allow** when Safari asks *"This website is trying to download a configuration profile."*
4. Tap **Close** on *"Profile Downloaded"*.

## 2. Install the profile

1. Open **Settings → General → VPN & Device Management**. The line **Stillgate Ad Blocker** appears under *Configuration Profile*. Tap it.
2. Tap **Install** (top right) and enter your iPhone passcode.
3. The profile shows **Signed by: Not Signed**. This is expected: the profile is open source and not signed with a paid Apple certificate. Tap **Install** again.
4. Tap **Done**.

## 3. Check that it is active

Go back to **Settings → General → VPN & Device Management** and check the three lines:

| Line | What you should see | Meaning |
|---|---|---|
| **VPN** | *Not Connected* | Normal. This profile uses DNS, not a VPN. |
| **DNS** | *Stillgate DNS (AdGuard ad blocking)* | The profile is active. |
| **Configuration Profile** | *Stillgate Ad Blocker* | The profile is installed. |

Then test it:

1. Close Safari and all apps (swipe them away), then open Safari again.
2. Open a news website with ads and check that the ad boxes are gone or empty.
3. Optional: open the AdBlockTest page (<https://adblock.turtlecute.org/>). Ads should be reported as blocked.

## 4. Troubleshooting

**The DNS line is missing or says something other than Stillgate**
Remove the profile (section 5), restart the iPhone, then install the profile again from section 1.

**Ads still show**
- Close the app completely and open it again.
- Turn off **iCloud Private Relay** if it is on (**Settings → [your name] → iCloud → Private Relay**). It uses its own DNS in Safari.
- If a **VPN app** is connected, turn it off. A VPN can replace the DNS setting.
- YouTube video ads and sponsored posts come from the same servers as the content, so no DNS blocker can remove them.

**A website or app does not work**
Turn the profile off for a moment: **Settings → General → VPN & Device Management → Stillgate Ad Blocker → Remove Profile**. Then install it again from section 1 when you want ad blocking back.

**Public Wi-Fi login page does not appear (hotel, airport)**
Remove the profile, log in to the Wi-Fi, then install it again.

**Mainland China**
AdGuard DNS may be slow or blocked in mainland China. If websites load slowly, remove the profile.

## 5. Remove

**Settings → General → VPN & Device Management → Stillgate Ad Blocker → Remove Profile.**
Your iPhone goes back to normal immediately.

## Privacy

DNS lookups go to AdGuard DNS (https://adguard-dns.io), encrypted. AdGuard says it does not log queries of its public DNS.
Stillgate has no servers and collects nothing. The profile file is plain text — you can read it in this repository
under `apple/Stillgate-iOS-Mac.mobileconfig`.
