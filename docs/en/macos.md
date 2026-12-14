# Stillgate for Mac (macOS)

**[English](macos.md) · [العربية](../ar/macos.md) · [中文](../zh/macos.md)**

Blocks ads, trackers and malware sites in **every browser and app** on your Mac — Safari, Chrome, Firefox, Spotify,
everything. Free, MIT License. Two ways — choose one:

| | **Way A: Stillgate app** (recommended) | **Way B: DNS profile** (simplest) |
|---|---|---|
| Lists | ~25,000 domains (Stillgate list) + built-in | AdGuard DNS lists |
| Your own allow / block rules | ✅ | ❌ |
| Works offline / no outside DNS service | ✅ | ❌ (uses AdGuard DNS) |
| Needs | macOS 11 Big Sur or newer | macOS 11 Big Sur or newer |

---

## Way A — Stillgate app

**How it works:** the app adds ad and malware domains to the Mac's `/etc/hosts` file, pointing them to `0.0.0.0`.
Nothing runs in the background. Your own hosts entries are kept, and turning it off removes exactly what it added.

### 1. Download the right file

Check your Mac: Apple menu  → **About This Mac** → *Chip* (Apple M1/M2/M3/M4…) or *Processor* (Intel).

- **Apple Silicon (M1, M2, M3, M4…):**
  [Stillgate-macOS-AppleSilicon.zip](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/Stillgate-macOS-AppleSilicon.zip)
- **Intel:**
  [Stillgate-macOS-Intel.zip](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/Stillgate-macOS-Intel.zip)

### 2. Install

1. Open the downloaded zip (Safari usually unzips it by itself) → you get **Stillgate.app**.
2. Drag **Stillgate.app** into your **Applications** folder.

### 3. First start (the app is not from the App Store)

macOS blocks apps that are not signed by a paid Apple developer, so the first start needs one extra step:

**macOS 15 Sequoia and newer**
1. Double-click **Stillgate** → a message says it *"Not Opened"* → click **Done**.
2. Open **System Settings → Privacy & Security**, scroll down to *"Stillgate was blocked…"* → click **Open Anyway**
   → enter your password → **Open Anyway** again.

**macOS 11–14**
1. In Applications, **right-click** (or Control-click) **Stillgate** → **Open** → **Open**.

**If macOS says the app "is damaged and can't be opened"**, open **Terminal** and run this once, then try again:

```bash
xattr -dr com.apple.quarantine /Applications/Stillgate.app
```

You only need to do this the first time.

### 4. Turn it on

1. Open **Stillgate**. macOS asks: *"Stillgate needs your password to change the hosts file"* → enter your Mac
   password → **OK**.
2. The Stillgate window opens **as its own app window**, not in a browser tab. It talks only to your Mac (`127.0.0.1`).
3. Click the big **OFF** button → it turns green **ON**.
4. **Restart your browser** (Cmd+Q, then open it again).

Choose your language with **EN / العربية / 中文** at the top. Protection keeps working after you close the window and
after restarting the Mac. To change settings later, just open Stillgate again.

| Window part | What it does |
|---|---|
| Big button | Blocking ON / OFF |
| Update blocklist now | Downloads the newest list |
| Update automatically every day | Installs a small daily task (`/Library/LaunchDaemons/com.stillgate.update.plist`) |
| Always allow / Always block | Your own rules |
| Close this window | Closes the control page. **Protection stays on.** |

### 5. Terminal commands (optional)

```bash
OS=/Applications/Stillgate.app/Contents/MacOS/Stillgate
sudo $OS enable
sudo $OS disable
sudo $OS update
$OS status
sudo $OS allow example.com
sudo $OS block ads.example.com
sudo $OS autoupdate on
```

### 6. Problems

**Ads still show** — Restart the browser. In Chrome: *Settings → Privacy and security → Use secure DNS → Off*.
In Firefox: *Settings → Privacy & Security → DNS over HTTPS → Off*. Turn off **iCloud Private Relay** if you use it
(*System Settings → [your name] → iCloud → Private Relay*). YouTube video ads and sponsored social posts cannot be
blocked by any hosts/DNS blocker.

**A website stopped working** — add it to **Always allow**.

**The browser did not open** — open Stillgate again. If it still does not appear, run
`/Applications/Stillgate.app/Contents/MacOS/Stillgate` in Terminal: it prints the window address to copy into your browser.

**Undo everything** — open Stillgate and turn it OFF, or run `sudo /Applications/Stillgate.app/Contents/MacOS/Stillgate disable`.
Your original hosts file is saved at `/Library/Application Support/Stillgate/hosts.original.backup`.

### 7. Remove completely

1. Open Stillgate → turn protection **OFF** → turn **Update automatically** off.
2. Drag **Stillgate.app** to the Trash.
3. Optional: delete the folder `/Library/Application Support/Stillgate`.

---

## Way B — DNS profile (no app)

1. Download **[Stillgate-iOS-Mac.mobileconfig](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/Stillgate-iOS-Mac.mobileconfig)**.
2. Double-click the file. macOS says *"Profile installation — review the profile in System Settings"*.
3. Open **System Settings → General → Device Management** (macOS 13+) or **System Preferences → Profiles** (macOS 11–12).
4. Double-click **Stillgate Ad Blocker** → **Install…** → enter your password.

Ads are now blocked through AdGuard's encrypted DNS. To remove: same place → select the profile → **−** (Remove).

> You don't need both ways — one is enough.
