# OpenShield for Android TV and Google TV

**[English](android-tv.md) · [العربية](../ar/android-tv.md) · [中文](../zh/android-tv.md)**

The same app as for phones (`OpenShield-Android.apk`) works on **Android TV**, **Google TV**,
**Chromecast with Google TV**, **NVIDIA Shield**, **Xiaomi Mi Box / Mi TV Stick**, **Amazon Fire TV**
(Fire OS is based on Android) and TV boxes. It has a TV home-screen banner and works fully with the remote.

---

## 1. Allow installing apps from outside the store

1. **Settings → System → About** → select **Android TV OS build** 7 times until *"You are now a developer"*.
   (Google TV: *Settings → System → About → Android TV OS build*.)
2. Go back to **Settings → Apps → Security & restrictions → Unknown sources** (or *Install unknown apps*)
   and allow the app you will use to install (for example **Downloader** or your file manager).

**Fire TV:** *Settings → My Fire TV → Developer options → Install unknown apps* → turn on for **Downloader**.
(If Developer options is hidden: *My Fire TV → About* → press the select button on your device name 7 times.)

## 2. Download and install — choose one way

### Way A: "Downloader" app (easiest, no computer needed)

1. Install **Downloader** (by AFTVnews) from the Google Play Store / Amazon Appstore on your TV.
2. Open it and type this address in the URL box:

   `https://github.com/Mr-OpenR/OpenShield/releases/latest/download/OpenShield-Android.apk`

3. Select **Go**. When the download finishes select **Install**, then **Open**.

### Way B: USB stick

1. On a computer, download `OpenShield-Android.apk` from the
   [Releases page](https://github.com/Mr-OpenR/OpenShield/releases/latest) and copy it to a USB stick.
2. Plug the stick into the TV, open a file manager (e.g. **File Commander**, **X-plore**, **FX File Explorer**)
   and open the APK → **Install**.

### Way C: "Send files to TV" app

Install **Send files to TV** on both phone and TV, then send the APK from your phone and open it on the TV.

## 3. Turn it on with the remote

1. Open **OpenShield** from the TV home screen (look in **Apps** if you do not see the banner).
2. The big round button is already selected (white ring). Press the **center / OK** button on the remote.
3. A window asks *"OpenShield wants to set up a VPN connection"* → select **OK**.
4. The button turns green **ON**. Done — ads are blocked in all TV apps and the TV browser.

Use the **arrow keys** to move between buttons; the selected item has a white or green border.
Selecting the **Recently blocked** list lets you allow a domain if an app stops working.

## 4. Keep it running after a restart

OpenShield turns itself back on after the TV restarts if it was on before. For extra safety:

- **Settings → Network & Internet → VPN** (on some TVs: *Settings → Device preferences → Network → VPN*) →
  ⚙ next to OpenShield → **Always-on VPN**. Not every TV has this menu — that is fine.
- **Fire TV / some boxes:** keep OpenShield in the recent apps; some boxes aggressively stop background apps.

## 5. Problems

**"VPN connection request" never appears or nothing happens**
A few TV makers removed the VPN permission window from their software (seen on some Sony and Hisense models).
On those TVs no VPN-based ad blocker can work. Alternative: use OpenShield on your Windows/Linux computer
or set your **router's DNS** to an ad-blocking DNS such as AdGuard DNS (`94.140.14.14`).

**Ads still show in YouTube**
YouTube video ads come from the same servers as the videos, so DNS blocking cannot remove them
(same for every DNS ad blocker). Ads in most other TV apps and banners are blocked.

**An app does not load**
Open OpenShield → select **Recently blocked** → choose the domain to allow.

**Typing domains with the remote is slow**
Use the on-screen keyboard, or connect a phone with the *Google TV* app as a keyboard.

## 6. Remove

**Settings → Apps → OpenShield → Uninstall.**
