# OpenShield for Huawei / HarmonyOS

**[English](harmonyos.md) · [العربية](../ar/harmonyos.md) · [中文](../zh/harmonyos.md)**

## Step 0 — Which HarmonyOS do you have?

Open **Settings → About phone** and look at **HarmonyOS version**.

| Your version | What to do |
|---|---|
| **HarmonyOS 2, 3, 4** (incl. 4.2) or **EMUI** | The OpenShield app works fully → follow **Part A** |
| **HarmonyOS NEXT / HarmonyOS 5 or newer** | Android apps cannot be installed at all → follow **Part B** |

OpenShield does **not** need Google services, so it works on Huawei phones without Google.

---

## Part A — HarmonyOS 2 / 3 / 4 and EMUI (app works)

### 1. Download

Open this link in **Huawei Browser** (or any browser):

**https://github.com/Mr-OpenR/OpenShield/releases/latest/download/OpenShield-Android.apk**

### 2. Allow the installation

Huawei protects phones with **Pure Mode** (纯净模式), which only allows AppGallery apps.

1. Open the downloaded file (**Files → Downloads**, or the browser's download list).
2. If you see *"Pure mode is protecting your device"*: tap **Continue installation** / **Allow this time**.
   Or turn it off: **Settings → System & updates → Pure mode → Exit**.
   (HarmonyOS 2/3: *Settings → Security → More security settings → Install external sources apps* → allow your browser / Files.)
3. If a security check says the app is not verified, tap **Install anyway** (the app is open source).
4. Tap **Install** → **Open**.

### 3. Turn it on

1. Tap the big **OFF** button → **OK** on *"OpenShield wants to set up a VPN connection"*.
2. Allow notifications.
3. The button turns green **ON**.

### 4. Stop HarmonyOS from closing OpenShield (important on Huawei)

Huawei is very strict with background apps:

1. **Settings → Battery → App launch** → find **OpenShield** → switch off *Manage automatically* →
   turn **on** all three: **Auto-launch**, **Secondary launch**, **Run in background** → **OK**.
2. Open recent apps, swipe down on OpenShield to **lock** it (a lock icon appears).
3. **Settings → Battery → More battery settings** → turn on **Stay connected when device is asleep** (if present).

### 5. Daily use, problems, limits

Everything else is the same as the Android version — see the **[Android guide](android.md)**.
Huawei tips:
- If ads still show: **Settings → Mobile network → … → Private DNS** (if present) must be **Off/Automatic**.
- For users in mainland China, choose **AliDNS (223.5.5.5)** in the DNS server list.

---

## Part B — HarmonyOS NEXT / HarmonyOS 5+ (no app possible)

HarmonyOS NEXT does not run Android apps, and it only installs native apps that are signed through
**Huawei AppGallery**. That means no free app downloaded from the web — OpenShield or any other — can be installed
on it. You can still block ads on these phones **without installing anything**:

### Option 1 — Ad-blocking DNS on the phone (if your phone has the setting)

1. Open **Settings** and search for **DNS**.
2. If you find **Private DNS** / **Encrypted DNS**, choose *custom / specified* and enter:

   `dns.adguard-dns.com`

3. Save. Ads and trackers are now blocked in apps and browsers on any network.

To undo it, set Private DNS back to **Off** / **Automatic**.

### Option 2 — Block ads for every device on your Wi-Fi (router)

Open your router's admin page (often `192.168.1.1` or `192.168.3.1` for Huawei routers), find **DNS** settings
(WAN / Internet / DHCP), and set:

- Primary DNS: `94.140.14.14`
- Secondary DNS: `94.140.15.15`

(These are AdGuard DNS servers. Every phone, TV and PC on your Wi-Fi gets ad blocking, including HarmonyOS NEXT.)

### Option 3 — Use OpenShield on your computer

Use **[OpenShield for Windows](windows.md)** or **[OpenShield for Linux](linux.md)** on your PC.

> In mainland China, AdGuard DNS may be slow or unreachable. In that case Option 3 is the most reliable.

### Will there be a native HarmonyOS NEXT app?

A native HarmonyOS NEXT version (ArkTS, using HarmonyOS's VPN extension) is possible, but it can only reach users
through Huawei AppGallery, which needs a Huawei developer account. Contributions are welcome.
