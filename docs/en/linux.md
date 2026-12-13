# OpenShield for Linux

**[English](linux.md) · [العربية](../ar/linux.md) · [中文](../zh/linux.md)**

Blocks ads, trackers and malware sites for **every browser and program** on your Linux computer.
Works on Ubuntu, Debian, Linux Mint, Pop!_OS, Fedora, openSUSE, Arch, Manjaro, elementary OS,
Zorin and others (64-bit x86). Free, MIT License.

**How it works:** OpenShield adds about 88,000 ad and malware domains to `/etc/hosts`, pointing them to `0.0.0.0`.
Nothing runs in the background. Your own entries in `/etc/hosts` are kept, and turning OpenShield off removes
exactly what it added.

---

## 1. Download and install

Open a terminal and run:

```bash
cd ~/Downloads
wget https://github.com/Mr-OpenR/OpenShield/releases/latest/download/OpenShield-Linux-x86_64.tar.gz
tar -xzf OpenShield-Linux-x86_64.tar.gz
cd OpenShield-Linux-x86_64
sudo ./install.sh
```

(No `wget`? Use `curl -LO <same link>` or download the file from the
[Releases page](https://github.com/Mr-OpenR/OpenShield/releases/latest) with your browser.)

The installer puts:
- the program in `/usr/local/bin/openshield`
- **OpenShield** in your applications menu (with icon)

If the included program cannot run on a very old system, the installer automatically uses the Python version
instead (needs `python3`, which almost every distribution has).

## 2. Turn it on — with the window

1. Open **OpenShield** from the applications menu (or run `openshield` in a terminal).
2. A password window appears (*"Authentication is needed to run … as the super user"*). Type **your password**.
   This is needed because `/etc/hosts` belongs to the system.
3. The OpenShield window opens **in your web browser** (a private page on your computer, `http://127.0.0.1:…`).
4. Click the big **OFF** button → it turns green **ON**.
5. **Restart your browser.**

Choose your language with **EN / العربية / 中文** at the top. Protection keeps working after you close the window
and after a reboot.

## 3. Turn it on — with the terminal

```bash
sudo openshield enable        # turn protection on (downloads the full list the first time)
sudo openshield disable       # turn protection off
sudo openshield update        # download the newest list
openshield status             # show status (no sudo needed)
sudo openshield allow example.com       # never block this domain (and its subdomains)
sudo openshield block ads.example.com   # always block this domain
sudo openshield unallow example.com
sudo openshield unblock ads.example.com
sudo openshield autoupdate on # update the list every day automatically
```

**Daily automatic update** uses a systemd timer (`openshield-update.timer`) or, on systems without systemd,
`/etc/cron.daily/openshield`. Check it with `systemctl list-timers openshield-update.timer`.

## 4. Without installing (portable)

You can also run it straight from the extracted folder:

```bash
./openshield                      # window
sudo ./openshield enable          # terminal
# or the Python version on any architecture (ARM, Raspberry Pi, etc.):
sudo python3 openshield.py enable
```

## 5. Problems

**The password window does not appear**
Your desktop has no *polkit* agent (common on minimal window managers). Start it from a terminal instead:
`openshield` asks for your password with `sudo`, or run `sudo openshield enable`.

**The browser does not open**
The terminal shows an address like `http://127.0.0.1:41234/?t=…` — copy it into your browser.

**Ads still show**
- Restart the browser fully.
- Firefox: *Settings → Privacy & Security → DNS over HTTPS* → **Off**.
  Chrome/Chromium: *Settings → Privacy and security → Use secure DNS* → **Off**.
- Some programs inside **Flatpak/Snap** sandboxes still use the system `/etc/hosts` — no action needed.
- If you use your own DNS server software (Pi-hole, dnsmasq, unbound) that does not read `/etc/hosts`,
  OpenShield will not affect it.
- YouTube video ads and sponsored social-media posts cannot be blocked by any hosts/DNS blocker.

**A website stopped working**
`sudo openshield allow example.com` (or use *Always allow* in the window).

**Check what was changed**
`grep -c "^0.0.0.0" /etc/hosts` shows how many lines OpenShield added. Your original file is saved at
`/var/lib/openshield/hosts.original.backup`.

**Raspberry Pi / ARM computers**
The ready-made program is for 64-bit Intel/AMD. On ARM use the Python version: `sudo python3 openshield.py enable`.

## 6. Remove completely

```bash
cd ~/Downloads/OpenShield-Linux-x86_64
sudo ./uninstall.sh
```

This removes the OpenShield block from `/etc/hosts`, the daily update, the menu entry and all program files.
