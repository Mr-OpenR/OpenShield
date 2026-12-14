# Stillgate for Linux

**[English](linux.md) · [العربية](../ar/linux.md) · [中文](../zh/linux.md)**

Blocks ads, trackers and malware sites for **every browser and program** on your Linux computer.
Works on Ubuntu, Debian, Linux Mint, Pop!_OS, Fedora, openSUSE, Arch, Manjaro, elementary OS,
Zorin and others (64-bit x86). Free, MIT License.

**How it works:** Stillgate adds about 25,000 ad and malware domains to `/etc/hosts`, pointing them to `0.0.0.0`.
Nothing runs in the background. Your own entries in `/etc/hosts` are kept, and turning Stillgate off removes
exactly what it added.

---

## 1. Download and install

Open a terminal and run:

```bash
cd ~/Downloads
wget https://github.com/Mr-OpenR/OpenShield/releases/latest/download/Stillgate-Linux-x86_64.tar.gz
tar -xzf Stillgate-Linux-x86_64.tar.gz
cd Stillgate-Linux-x86_64
sudo ./install.sh
```

(No `wget`? Use `curl -LO <same link>` or download the file from the
[Releases page](https://github.com/Mr-OpenR/OpenShield/releases/latest) with your browser.)

The installer puts:
- the program in `/usr/local/bin/stillgate`
- **Stillgate** in your applications menu (with icon)

If the included program cannot run on a very old system, the installer automatically uses the Python version
instead (needs `python3`, which almost every distribution has).

## 2. Turn it on — with the window

1. Open **Stillgate** from the applications menu (or run `stillgate` in a terminal).
2. A password window appears (*"Authentication is needed to run … as the super user"*). Type **your password**.
   This is needed because `/etc/hosts` belongs to the system.
3. The Stillgate window opens **in your web browser** (a private page on your computer, `http://127.0.0.1:…`).
4. Click the big **OFF** button → it turns green **ON**.
5. **Restart your browser.**

Choose your language with **EN / العربية / 中文** at the top. Protection keeps working after you close the window
and after a reboot.

## 3. Turn it on — with the terminal

```bash
sudo stillgate enable        # turn protection on (downloads the full list the first time)
sudo stillgate disable       # turn protection off
sudo stillgate update        # download the newest list
stillgate status             # show status (no sudo needed)
sudo stillgate allow example.com       # never block this domain (and its subdomains)
sudo stillgate block ads.example.com   # always block this domain
sudo stillgate unallow example.com
sudo stillgate unblock ads.example.com
sudo stillgate autoupdate on # update the list every day automatically
```

**Daily automatic update** uses a systemd timer (`stillgate-update.timer`) or, on systems without systemd,
`/etc/cron.daily/stillgate`. Check it with `systemctl list-timers stillgate-update.timer`.

## 4. Without installing (portable)

You can also run it straight from the extracted folder:

```bash
./stillgate                      # window
sudo ./stillgate enable          # terminal
# or the Python version on any architecture (ARM, Raspberry Pi, etc.):
sudo python3 stillgate.py enable
```

## 5. Problems

**The password window does not appear**
Your desktop has no *polkit* agent (common on minimal window managers). Start it from a terminal instead:
`stillgate` asks for your password with `sudo`, or run `sudo stillgate enable`.

**The browser does not open**
The terminal shows an address like `http://127.0.0.1:41234/?t=…` — copy it into your browser.

**Ads still show**
- Restart the browser fully.
- Firefox: *Settings → Privacy & Security → DNS over HTTPS* → **Off**.
  Chrome/Chromium: *Settings → Privacy and security → Use secure DNS* → **Off**.
- Some programs inside **Flatpak/Snap** sandboxes still use the system `/etc/hosts` — no action needed.
- If you use your own DNS server software (Pi-hole, dnsmasq, unbound) that does not read `/etc/hosts`,
  Stillgate will not affect it.
- YouTube video ads and sponsored social-media posts cannot be blocked by any hosts/DNS blocker.

**A website stopped working**
`sudo stillgate allow example.com` (or use *Always allow* in the window).

**Check what was changed**
`grep -c "^0.0.0.0" /etc/hosts` shows how many lines Stillgate added. Your original file is saved at
`/var/lib/stillgate/hosts.original.backup`.

**Raspberry Pi / ARM computers**
The ready-made program is for 64-bit Intel/AMD. On ARM use the Python version: `sudo python3 stillgate.py enable`.

## 6. Remove completely

```bash
cd ~/Downloads/Stillgate-Linux-x86_64
sudo ./uninstall.sh
```

This removes the Stillgate block from `/etc/hosts`, the daily update, the menu entry and all program files.
