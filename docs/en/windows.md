# OpenShield for Windows

**[English](windows.md) · [العربية](../ar/windows.md) · [中文](../zh/windows.md)**

Blocks ads, trackers and malware sites in **every browser and program** on your PC — Chrome, Edge, Firefox,
games, Spotify, everything. Works on **Windows 10 and Windows 11** (64-bit). Free, MIT License.

**How it works:** OpenShield adds about 87,000 ad and malware domains to the Windows `hosts` file
(`C:\Windows\System32\drivers\etc\hosts`) and points them to `0.0.0.0`. No program runs in the background,
so there is **no slowdown**. Your own hosts entries are kept, and turning OpenShield off removes everything it added.

**Built to be antivirus-friendly (version 1.1.1 and newer):**
- OpenShield runs on the **official Python from python.org**, whose `python.exe` / `pythonw.exe` are digitally signed by the
  *Python Software Foundation*. There is no packed or self-extracting program.
- Microsoft's own domains (Windows Update, telemetry, Bing, MSN, Office…) are **never** blocked on Windows, because
  Windows Defender reports any hosts file that blocks them as *"HostsFileHijack"*.

---

## 1. Download

Download **[OpenShield-Windows-Setup.exe](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/OpenShield-Windows-Setup.exe)**
(or from the [Releases page](https://github.com/Mr-OpenR/OpenShield/releases/latest)).

> Upgrading from version 1.0 / 1.1 (`OpenShield-Windows.exe`)? Just delete the old file and install this one.
> Your settings are kept.

## 2. Install

1. Double-click **OpenShield-Windows-Setup.exe**.
2. If **"Windows protected your PC" (SmartScreen)** appears, click **More info → Run anyway**.
   (It appears for new programs that are not signed with a paid company certificate.)
3. **"Do you want to allow this app to make changes to your device?"** → **Yes**.
4. Follow the setup: accept the MIT License → **Next** → (optional) *Create a desktop shortcut* → **Install** → **Finish**.

OpenShield is installed in `C:\Program Files\OpenShield` and appears in the **Start menu**.

## 3. Turn it on

1. Open **OpenShield** from the Start menu (it also opens automatically after setup).
2. Windows asks *"Do you want to allow this app to make changes?"* and shows **Python** — verified publisher
   **Python Software Foundation**. That is OpenShield's engine. Click **Yes**.
   (Administrator permission is needed because the hosts file belongs to Windows.)
3. The OpenShield window opens **as its own app window**, not in a browser tab. It talks only to your own PC (`127.0.0.1`),
   nothing is online.
4. Click the big **OFF** button. After a few seconds it turns green **ON** and shows the number of blocked domains.
5. **Restart your browser** (close all its windows and open it again).

That's it. Protection keeps working after you close the window and after you restart the PC.
Choose your language with the **EN / العربية / 中文** buttons at the top.

## 4. The window

| Part | What it does |
|---|---|
| Big button | Turns blocking ON / OFF |
| Blocked domains / List updated | How many domains are blocked and the list date |
| Update blocklist now | Downloads the newest list |
| Update automatically every day | Creates a Windows scheduled task *OpenShield Daily Update* (runs every day at 13:17, invisible; if the PC was off then, it runs as soon as it is on again) |
| Always allow / Always block | Your own rules (allowing a domain also allows its subdomains) |
| × next to a rule | Deletes the rule |
| Close this window | Closes the control page. **Protection stays on.** |

Closing the OpenShield window only closes the window; protection stays on. To change settings later,
open OpenShield from the Start menu again.

## 5. Command line (optional)

Open **Terminal / PowerShell as administrator** (right-click Start → *Terminal (Admin)*) and run:

```
openshield status
openshield enable
openshield disable
openshield update
openshield allow example.com
openshield block ads.example.com
openshield unallow example.com
openshield unblock ads.example.com
openshield autoupdate on
```

(If `openshield` is not found, open a new terminal, or use `"C:\Program Files\OpenShield\openshield.cmd"`.)

## 6. Problems

**Windows Defender or another antivirus still warns**
1. Open **Windows Security → Virus & threat protection → Protection history** and open the newest item.
   Check **Affected items**: only items that mention `OpenShield`, `hosts` or `C:\Program Files\OpenShield` are about OpenShield.
   Alerts from other dates or other files are about a different program.
2. If it is about OpenShield, choose **Actions → Allow on device**, then open OpenShield again.
3. Please report the false alarm to Microsoft so it is fixed for everyone:
   **https://www.microsoft.com/en-us/wdsi/filesubmission** → *Software developer* or *Home customer* → upload
   `OpenShield-Windows-Setup.exe` → choose *Incorrectly detected as malware*.
4. Other antivirus programs (Avast, Kaspersky, Norton…) may have a "hosts file protection" option — allow OpenShield
   or turn that option off.

You can check that your download is the original file: compare
`Get-FileHash .\OpenShield-Windows-Setup.exe` with `SHA256SUMS.txt` on the Releases page.
The installer is built automatically by GitHub from the public source code, and each build is scanned with
Microsoft Defender before it is published.

**Ads still show**
- Restart the browser completely.
- Chrome / Edge: **Settings → Privacy → Use secure DNS** → turn it **off** or choose *With your current service provider*.
  Firefox: **Settings → Privacy & Security → DNS over HTTPS → Off**.
- Click **Update blocklist now**.
- YouTube video ads and sponsored social-media posts cannot be blocked by any hosts/DNS blocker.
- Ads served by Microsoft (Bing, MSN) are not blocked on Windows — see the note at the top.

**A website stopped working**
Add it to **Always allow** (for example `example.com`), then reload the page.

**"OpenShield needs administrator permission"**
You clicked *No* at the Windows question. Open OpenShield again and click **Yes**. On a work computer you may need your
IT administrator.

**Undo everything**
Open OpenShield and turn it OFF, or uninstall it (below) — uninstalling removes all OpenShield entries automatically.
A copy of your original hosts file is kept at `C:\ProgramData\OpenShield\hosts.original.backup`.

## 7. Uninstall

**Settings → Apps → Installed apps → OpenShield → ⋯ → Uninstall.**
This removes OpenShield's entries from the hosts file, the daily update task and all program files.
Your hosts file is exactly as before.
