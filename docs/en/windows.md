# OpenShield for Windows

**[English](windows.md) · [العربية](../ar/windows.md) · [中文](../zh/windows.md)**

Blocks ads, trackers and malware sites in **every browser and program** on your PC — Chrome, Edge, Firefox,
games, Spotify, Skype, everything. Works on **Windows 10 and Windows 11** (64-bit). Free, MIT License.

**How it works:** OpenShield adds about 88,000 ad and malware domains to the Windows `hosts` file
(`C:\Windows\System32\drivers\etc\hosts`) and points them to `0.0.0.0`. No program runs in the background,
so there is **no slowdown**. Your own hosts entries are kept, and turning OpenShield off removes everything it added.

---

## 1. Download

Download **[OpenShield-Windows.exe](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/OpenShield-Windows.exe)**
(or from the [Releases page](https://github.com/Mr-OpenR/OpenShield/releases/latest)).

Nothing to install — it is one program file. Put it anywhere you like, e.g. your Desktop or `Documents`.

## 2. First start

1. Double-click **OpenShield-Windows.exe**.
2. **"Windows protected your PC" (SmartScreen)** appears because the program is new and not signed by a company.
   Click **More info → Run anyway**.
3. **"Do you want to allow this app to make changes to your device?"** → click **Yes**.
   Administrator permission is needed because the hosts file belongs to Windows.
4. The OpenShield window opens **in your web browser**. (It is a private page on your own PC —
   `http://127.0.0.1:…` — nothing is online.)
5. Click the big **OFF** button. After a few seconds it turns green **ON** and shows the number of blocked domains.
6. **Restart your browser** (close all its windows and open it again).

That's it. Protection keeps working after you close the window and after you restart the PC.

Choose your language with the **EN / العربية / 中文** buttons at the top.

## 3. The window

| Part | What it does |
|---|---|
| Big button | Turns blocking ON / OFF |
| Blocked domains / List updated | How many domains are blocked and the list date |
| Update blocklist now | Downloads the newest list |
| Update automatically every day | Creates a Windows scheduled task *OpenShield Daily Update* (runs daily, invisible). A copy of the program is kept in `C:\ProgramData\OpenShield` so this keeps working even if you move the download |
| Always allow / Always block | Your own rules (allowing a domain also allows its subdomains) |
| × next to a rule | Deletes the rule |
| Close this window | Closes the control page. **Protection stays on.** |

The page also closes itself about 10 minutes after you close the browser tab.
To change settings later, just start `OpenShield-Windows.exe` again.

## 4. Command line (optional)

Open **Terminal / PowerShell as administrator** (right-click Start → *Terminal (Admin)*), go to the folder with the
program and run:

```
.\OpenShield-Windows.exe status
.\OpenShield-Windows.exe enable
.\OpenShield-Windows.exe disable
.\OpenShield-Windows.exe update
.\OpenShield-Windows.exe allow example.com
.\OpenShield-Windows.exe block ads.example.com
.\OpenShield-Windows.exe unallow example.com
.\OpenShield-Windows.exe unblock ads.example.com
.\OpenShield-Windows.exe autoupdate on
```

## 5. Problems

**Windows Defender says "SettingsModifier:Win32/HostsFileHijack" or blocks the change**
Defender warns about *any* program that edits the hosts file. Open **Windows Security → Virus & threat protection →
Protection history**, select the item and choose **Allow on device**, then turn OpenShield on again.
Other antivirus programs (Avast, Kaspersky, Norton…) may have a "hosts file protection" option — allow OpenShield
or turn that option off.

**Antivirus deletes OpenShield-Windows.exe**
Programs made with PyInstaller sometimes cause false alarms. The full source is public in this repository and the
file is built automatically by GitHub. You can check the file's SHA-256 against `SHA256SUMS.txt` on the Releases page:
`Get-FileHash .\OpenShield-Windows.exe`.

**Ads still show**
- Restart the browser completely.
- Chrome / Edge: **Settings → Privacy → Use secure DNS**. Turn it **off** or choose *With your current service provider*.
  Firefox: **Settings → Privacy & Security → DNS over HTTPS → Off**.
- Click **Update blocklist now**.
- YouTube video ads and sponsored social-media posts cannot be blocked by any hosts/DNS blocker.

**A website stopped working**
Add it to **Always allow** (for example `example.com`), then reload the page.

**"Permission was not given"**
You clicked *No* at the Windows question. Start the program again and click **Yes**. On a work computer you may need
your IT administrator.

**Internet stopped working completely**
This should not happen, but you can always undo everything: start OpenShield and click **ON** to turn it off, or run
`OpenShield-Windows.exe disable` as administrator. A copy of your original hosts file is saved at
`C:\ProgramData\OpenShield\hosts.original.backup`.

## 6. Remove completely

1. Start OpenShield → turn protection **OFF** → turn **Update automatically** off.
2. Delete `OpenShield-Windows.exe` and the folder `C:\ProgramData\OpenShield`.

Your hosts file is now exactly as before.
