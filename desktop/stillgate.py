#!/usr/bin/env python3
# Stillgate Desktop - free ad blocker for Windows, macOS and Linux.
# MIT License - Copyright (c) 2026 Stillgate contributors
#
# How it works: Stillgate adds known ad / tracker / malware domains to the
# system "hosts" file, pointing them to 0.0.0.0. Every program on the computer
# (all browsers, games, apps) then fails to reach those servers, so ads never load.
# Your own entries in the hosts file are kept; Stillgate only manages its own
# clearly marked block and can remove it completely at any time.
#
# Run with no arguments for the window (opens in your browser), or use commands:
#   stillgate enable | disable | update | status
#   stillgate allow <domain> | block <domain> | unallow <domain> | unblock <domain>
#   stillgate autoupdate on|off
# Changing the hosts file needs Administrator (Windows) or root (Linux).

import argparse
import json
import os
import re
import secrets
import shutil
import socket
import ssl
import stat
import subprocess
import sys
import threading
import time
import urllib.request
import webbrowser
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

APP = "Stillgate"
VERSION = "2.0.0"
IS_WIN = os.name == "nt"
IS_MAC = sys.platform == "darwin"
LIST_URL = "https://raw.githubusercontent.com/Mr-OpenR/OpenShield/main/lists/stillgate-hosts.txt"
MARK_START = "# >>> Stillgate START - managed automatically, do not edit inside this block >>>"
MARK_END = "# <<< Stillgate END <<<"
# Blocks written by the earlier name (OpenShield 1.x) are recognised, so an upgrade removes them.
LEGACY_START = "# >>> OpenShield START - managed automatically, do not edit inside this block >>>"
LEGACY_END = "# <<< OpenShield END <<<"
BLOCK_RE = re.compile(r"(?:%s|%s).*?(?:%s|%s)\n?" % (re.escape(MARK_START), re.escape(LEGACY_START),
                                                   re.escape(MARK_END), re.escape(LEGACY_END)), re.S)
IGNORED = {"localhost", "localhost.localdomain", "local", "broadcasthost", "ip6-localhost",
           "ip6-loopback", "ip6-localnet", "ip6-mcastprefix", "ip6-allnodes", "ip6-allrouters",
           "ip6-allhosts", "0.0.0.0"}
# Windows Defender treats a hosts file that blocks Microsoft's own services as
# "SettingsModifier:Win32/HostsFileHijack", so on Windows these are never written.
MICROSOFT_SUFFIXES = (
    "microsoft.com", "microsoftonline.com", "windows.com", "windows.net", "windowsupdate.com",
    "live.com", "live.net", "msn.com", "bing.com", "bing.net", "msedge.net", "azure.com", "azure.net",
    "azureedge.net", "office.com", "office.net", "office365.com", "officeapps.live.com", "skype.com",
    "xbox.com", "xboxlive.com", "outlook.com", "onedrive.com", "sharepoint.com", "visualstudio.com",
    "msftncsi.com", "msftconnecttest.com", "linkedin.com", "clarity.ms", "microsoftstore.com",
    "s-microsoft.com", "aka.ms", "msecnd.net", "trafficmanager.net", "applicationinsights.io",
)
DOMAIN_RE = re.compile(r"^[a-z0-9_]([a-z0-9_-]{0,62}\.)+[a-z0-9_-]{1,63}$")
LOCK = threading.RLock()


# --------------------------------------------------------------------------- paths

def hosts_path():
    if os.environ.get("STILLGATE_HOSTS"):  # for testing
        return os.environ["STILLGATE_HOSTS"]
    if IS_WIN:
        return os.path.join(os.environ.get("SystemRoot", r"C:\Windows"), "System32", "drivers", "etc", "hosts")
    return "/etc/hosts"


def data_dir():
    if os.environ.get("STILLGATE_DATA"):  # for testing
        return os.environ["STILLGATE_DATA"]
    if IS_WIN:
        return os.path.join(os.environ.get("ProgramData", r"C:\ProgramData"), APP)
    if IS_MAC:
        return "/Library/Application Support/Stillgate"
    return "/var/lib/stillgate"


def resource(name):
    """Files bundled next to the script, inside the PyInstaller bundle, or in the repo."""
    here = os.path.dirname(os.path.abspath(__file__))
    for base in (getattr(sys, "_MEIPASS", None), here,
                 os.path.join(here, "..", "android", "app", "src", "main", "assets")):
        if base and os.path.exists(os.path.join(base, name)):
            return os.path.join(base, name)
    return None


def self_command():
    """How to start this program again (frozen executable or python script)."""
    if getattr(sys, "frozen", False):
        return [os.path.abspath(sys.executable)]
    return [os.path.abspath(sys.executable), os.path.abspath(__file__)]


# --------------------------------------------------------------------------- admin

def is_admin():
    if IS_WIN:
        try:
            import ctypes
            return bool(ctypes.windll.shell32.IsUserAnAdmin())
        except Exception:
            return False
    return os.geteuid() == 0


def need_admin():
    if not is_admin():
        if IS_WIN:
            sys.exit("Please run this command in a terminal opened with 'Run as administrator'.")
        if IS_MAC and getattr(sys, "frozen", False):
            sys.exit("Please run this command with sudo, for example:\n  sudo " + sys.executable + " " + " ".join(sys.argv[1:]))
        sys.exit("Please run this command with sudo, for example:  sudo stillgate " + " ".join(sys.argv[1:]))


# --------------------------------------------------------------------------- config

def migrate_old_data():
    """First start after the rename: copy rules and settings from the old OpenShield data folder."""
    new = data_dir()
    old = new.replace("Stillgate", "OpenShield").replace("stillgate", "openshield")
    if old == new or os.path.exists(os.path.join(new, "config.json")) or not os.path.isdir(old):
        return
    os.makedirs(new, exist_ok=True)
    for name in ("config.json", "downloaded_hosts.txt", "hosts.original.backup"):
        src = os.path.join(old, name)
        if os.path.exists(src):
            shutil.copyfile(src, os.path.join(new, name))


def load_config():
    cfg = {"allow": [], "block": [], "auto_update": False, "last_update": 0, "lang": ""}
    try:
        with open(os.path.join(data_dir(), "config.json"), encoding="utf-8") as f:
            cfg.update(json.load(f))
    except (OSError, ValueError):
        pass
    return cfg


def save_config(cfg):
    os.makedirs(data_dir(), exist_ok=True)
    path = os.path.join(data_dir(), "config.json")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(cfg, f, indent=2, ensure_ascii=False)
    os.replace(tmp, path)


# --------------------------------------------------------------------------- lists

def normalize(raw):
    if not raw:
        return None
    d = raw.strip().lower()
    d = re.sub(r"^[a-z]+://", "", d)
    d = re.split(r"[/:?#\s]", d)[0]
    if d.startswith("*."):
        d = d[2:]
    d = d.strip(".")
    if d in IGNORED or len(d) > 253 or not DOMAIN_RE.match(d):
        return None
    if re.fullmatch(r"[0-9.]+", d):
        return None
    return d


def parse_list(text):
    """Accepts hosts lines ('0.0.0.0 ads.example.com'), plain domains and '||domain^' rules."""
    out = set()
    for line in text.splitlines():
        line = line.split("#", 1)[0].strip()
        if not line or line.startswith("!"):
            continue
        if line.startswith("||"):
            d = normalize(line[2:].split("^", 1)[0])
            if d:
                out.add(d)
            continue
        parts = line.split()
        if len(parts) == 1:
            d = normalize(parts[0])
            if d:
                out.add(d)
        elif re.fullmatch(r"[0-9a-fA-F.:]+", parts[0]):
            for p in parts[1:]:
                d = normalize(p)
                if d:
                    out.add(d)
    return out


def ssl_context():
    try:
        import certifi  # bundled in the ready-made executables
        return ssl.create_default_context(cafile=certifi.where())
    except Exception:
        return ssl.create_default_context()


def download_list():
    req = urllib.request.Request(LIST_URL, headers={"User-Agent": "Stillgate-Desktop/" + VERSION})
    with urllib.request.urlopen(req, timeout=60, context=ssl_context()) as r:
        text = r.read().decode("utf-8", "replace")
    domains = parse_list(text)
    if len(domains) < 1000:
        raise RuntimeError("downloaded list looks invalid (%d entries)" % len(domains))
    os.makedirs(data_dir(), exist_ok=True)
    with open(os.path.join(data_dir(), "downloaded_hosts.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return len(domains)


def is_microsoft(d):
    return any(d == s or d.endswith("." + s) for s in MICROSOFT_SUFFIXES)


def collect_domains(cfg):
    domains = set()
    builtin = resource("blocklist_builtin.txt")
    if builtin:
        with open(builtin, encoding="utf-8") as f:
            domains |= parse_list(f.read())
    cached = os.path.join(data_dir(), "downloaded_hosts.txt")
    if os.path.exists(cached):
        with open(cached, encoding="utf-8", errors="replace") as f:
            domains |= parse_list(f.read())
    if IS_WIN:
        domains = {d for d in domains if not is_microsoft(d)}
    domains |= {d for d in (normalize(x) for x in cfg.get("block", [])) if d}
    allow = {d for d in (normalize(x) for x in cfg.get("allow", [])) if d}
    if allow:
        def allowed(d):
            parts = d.split(".")
            return any(".".join(parts[i:]) in allow for i in range(len(parts)))
        domains = {d for d in domains if not allowed(d)}
    return domains


# --------------------------------------------------------------------------- hosts file

def read_hosts():
    with open(hosts_path(), "rb") as f:
        raw = f.read()
    for enc in ("utf-8-sig", "cp1252", "latin-1"):
        try:
            return raw.decode(enc).replace("\r\n", "\n")
        except UnicodeDecodeError:
            continue
    return raw.decode("latin-1")


def write_hosts(text):
    path = hosts_path()
    if IS_WIN:
        try:
            os.chmod(path, stat.S_IWRITE | stat.S_IREAD)  # clear "read-only" if another tool set it
        except OSError:
            pass
    # Write in place (works with symlinked / bind-mounted hosts files too).
    with open(path, "w", encoding="utf-8", newline="\r\n" if IS_WIN else "\n") as f:
        f.write(text)


def backup_hosts_once():
    os.makedirs(data_dir(), exist_ok=True)
    dst = os.path.join(data_dir(), "hosts.original.backup")
    if not os.path.exists(dst):
        shutil.copyfile(hosts_path(), dst)


def strip_block(text):
    return BLOCK_RE.sub("", text).rstrip("\n") + "\n"


def managed_count(text=None):
    text = read_hosts() if text is None else text
    m = BLOCK_RE.search(text)
    if not m:
        return 0
    n = 0
    for line in m.group(0).splitlines():
        if line.startswith("0.0.0.0 "):
            n += len(line.split()) - 1
    return n


def build_block(domains):
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    lines = [MARK_START,
             "# Stillgate %s - %d blocked domains - updated %s" % (VERSION, len(domains), now),
             "# To remove: open Stillgate and turn protection OFF (or run: stillgate disable)."]
    ordered = sorted(domains)
    # Windows reads hosts files faster with several names per line (max 9).
    per_line = 9 if IS_WIN else 1
    for i in range(0, len(ordered), per_line):
        lines.append("0.0.0.0 " + " ".join(ordered[i:i + per_line]))
    lines.append(MARK_END)
    return "\n".join(lines) + "\n"


def flush_dns():
    if IS_WIN:
        cmds = [["ipconfig", "/flushdns"]]
    elif IS_MAC:
        cmds = [["dscacheutil", "-flushcache"], ["killall", "-HUP", "mDNSResponder"]]
    else:
        cmds = [["resolvectl", "flush-caches"], ["systemd-resolve", "--flush-caches"], ["nscd", "-i", "hosts"]]
    for c in cmds:
        if shutil.which(c[0]):
            try:
                subprocess.run(c, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=20,
                               creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
            except Exception:
                pass


def is_enabled():
    try:
        return bool(BLOCK_RE.search(read_hosts()))
    except OSError:
        return False


def enable(download_if_missing=True):
    with LOCK:
        cfg = load_config()
        if download_if_missing and not os.path.exists(os.path.join(data_dir(), "downloaded_hosts.txt")):
            try:
                download_list()
                cfg["last_update"] = int(time.time())
                save_config(cfg)
            except Exception as e:
                print("Note: could not download the full list (%s); using the built-in list." % e)
        backup_hosts_once()
        domains = collect_domains(cfg)
        write_hosts(strip_block(read_hosts()) + "\n" + build_block(domains))
        flush_dns()
        return len(domains)


def disable():
    with LOCK:
        write_hosts(strip_block(read_hosts()))
        flush_dns()


def record_update(ok, text):
    cfg = load_config()
    if ok:
        cfg["last_update"] = int(time.time())
        cfg["last_error"] = ""
    else:
        cfg["last_error"] = datetime.now().strftime("%Y-%m-%d %H:%M") + ": " + text[:300]
    save_config(cfg)
    log_line(("update ok: " if ok else "update FAILED: ") + text)


def update():
    """Downloads the newest list and applies it if protection is on. Used by the daily task too."""
    with LOCK:
        try:
            n = download_list()
            if is_enabled():
                enable(download_if_missing=False)
        except Exception as e:
            record_update(False, str(e) or e.__class__.__name__)
            raise
        record_update(True, "%d domains" % n)
        return n


def set_rule(kind, domain, add=True):
    if kind not in ("allow", "block"):
        raise ValueError("kind must be allow or block")
    d = normalize(domain)
    if not d:
        raise ValueError("not a valid domain: %r" % domain)
    with LOCK:
        cfg = load_config()
        other = "block" if kind == "allow" else "allow"
        cur = set(cfg.get(kind, []))
        (cur.add if add else cur.discard)(d)
        cfg[kind] = sorted(cur)
        if add:
            cfg[other] = sorted(set(cfg.get(other, [])) - {d})
        save_config(cfg)
        if is_enabled():
            enable(download_if_missing=False)
    return d


# --------------------------------------------------------------------------- auto update

UNIT_SERVICE = "/etc/systemd/system/stillgate-update.service"
UNIT_TIMER = "/etc/systemd/system/stillgate-update.timer"
CRON_FILE = "/etc/cron.daily/stillgate"
WIN_TASK = "Stillgate Daily Update"
OLD_WIN_TASK = "OpenShield Daily Update"
OLD_UNITS = ("/etc/systemd/system/openshield-update.service", "/etc/systemd/system/openshield-update.timer",
             "/etc/cron.daily/openshield")
MAC_LABEL = "com.stillgate.update"
MAC_DAEMON = "/Library/LaunchDaemons/" + MAC_LABEL + ".plist"
UPDATE_HOUR, UPDATE_MINUTE = 13, 17
_sched_cache = {"time": 0.0, "value": False}


def install_stable_copy():
    """Copies the program to a fixed place so the daily update keeps working if the download is moved."""
    if IS_WIN and not getattr(sys, "frozen", False):
        here = os.path.dirname(os.path.abspath(__file__))
        bundled = os.path.join(here, "python", "pythonw.exe")
        if os.path.exists(bundled):  # installed by Stillgate-Windows-Setup.exe
            return [bundled, os.path.abspath(__file__)]
    if IS_WIN:
        dst_dir = data_dir()
        os.makedirs(dst_dir, exist_ok=True)
        if getattr(sys, "frozen", False):
            dst = os.path.join(dst_dir, "Stillgate.exe")
            if os.path.abspath(sys.executable).lower() != dst.lower():
                shutil.copyfile(sys.executable, dst)
            return [dst]
        dst = os.path.join(dst_dir, "stillgate.py")
        shutil.copyfile(os.path.abspath(__file__), dst)
        b = resource("blocklist_builtin.txt")
        if b:
            shutil.copyfile(b, os.path.join(dst_dir, "blocklist_builtin.txt"))
        return [sys.executable, dst]
    if IS_MAC:
        base = data_dir()
        os.makedirs(base, exist_ok=True)
        if getattr(sys, "frozen", False):
            exe = os.path.abspath(sys.executable)
            app = exe.split(".app/Contents/")[0] + ".app" if ".app/Contents/" in exe else None
            if app:
                dst_app = os.path.join(base, "Stillgate.app")
                if os.path.abspath(app) != dst_app:
                    if os.path.exists(dst_app):
                        shutil.rmtree(dst_app)
                    shutil.copytree(app, dst_app, symlinks=True)
                return [os.path.join(dst_app, "Contents", "MacOS", os.path.basename(exe))]
            dst = os.path.join(base, "stillgate")
            if exe != dst:
                shutil.copyfile(exe, dst)
                os.chmod(dst, 0o755)
            return [dst]
        dst = os.path.join(base, "stillgate.py")
        shutil.copyfile(os.path.abspath(__file__), dst)
        b = resource("blocklist_builtin.txt")
        if b:
            shutil.copyfile(b, os.path.join(base, "blocklist_builtin.txt"))
        return ["/usr/bin/env", "python3", dst]
    if getattr(sys, "frozen", False):
        dst = "/usr/local/bin/stillgate"
        if os.path.abspath(sys.executable) != dst:
            shutil.copyfile(sys.executable, dst)
            os.chmod(dst, 0o755)
        return [dst]
    lib = "/usr/local/lib/stillgate"
    os.makedirs(lib, exist_ok=True)
    shutil.copyfile(os.path.abspath(__file__), os.path.join(lib, "stillgate.py"))
    b = resource("blocklist_builtin.txt")
    if b:
        shutil.copyfile(b, os.path.join(lib, "blocklist_builtin.txt"))
    return ["/usr/bin/env", "python3", os.path.join(lib, "stillgate.py")]


def has_systemd():
    return os.path.isdir("/run/systemd/system") and shutil.which("systemctl") is not None


def _quiet(cmd):
    """Runs a command and returns (exit code, text output)."""
    try:
        p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=60,
                           creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        return p.returncode, p.stdout.decode("utf-8", "replace").strip()
    except (OSError, subprocess.SubprocessError) as e:
        return 1, str(e)


def windows_task_xml(cmd):
    """Task definition: runs every day at 13:17, and once more as soon as the PC is on again
    if it was off at that time (StartWhenAvailable). Without this, the task was skipped
    whenever the computer was asleep or turned off at 13:17."""
    from xml.sax.saxutils import escape
    start = datetime.now().strftime("%Y-%m-%dT") + "%02d:%02d:00" % (UPDATE_HOUR, UPDATE_MINUTE)
    args = subprocess.list2cmdline(cmd[1:])
    return ('<?xml version="1.0" encoding="UTF-16"?>\n'
            '<Task version="1.4" xmlns="http://schemas.microsoft.com/windows/2004/02/mit/task">\n'
            '  <RegistrationInfo><Description>Daily Stillgate blocklist update (free ad blocker, MIT License)'
            '</Description></RegistrationInfo>\n'
            '  <Triggers><CalendarTrigger><StartBoundary>%s</StartBoundary><Enabled>true</Enabled>'
            '<ScheduleByDay><DaysInterval>1</DaysInterval></ScheduleByDay></CalendarTrigger></Triggers>\n'
            '  <Principals><Principal id="Author"><UserId>S-1-5-18</UserId>'
            '<RunLevel>HighestAvailable</RunLevel></Principal></Principals>\n'
            '  <Settings>\n'
            '    <MultipleInstancesPolicy>IgnoreNew</MultipleInstancesPolicy>\n'
            '    <DisallowStartIfOnBatteries>false</DisallowStartIfOnBatteries>\n'
            '    <StopIfGoingOnBatteries>false</StopIfGoingOnBatteries>\n'
            '    <StartWhenAvailable>true</StartWhenAvailable>\n'
            '    <RunOnlyIfNetworkAvailable>true</RunOnlyIfNetworkAvailable>\n'
            '    <AllowStartOnDemand>true</AllowStartOnDemand>\n'
            '    <Enabled>true</Enabled>\n'
            '    <Hidden>true</Hidden>\n'
            '    <ExecutionTimeLimit>PT1H</ExecutionTimeLimit>\n'
            '  </Settings>\n'
            '  <Actions Context="Author"><Exec><Command>%s</Command><Arguments>%s</Arguments>'
            '<WorkingDirectory>%s</WorkingDirectory></Exec></Actions>\n'
            '</Task>\n') % (start, escape(cmd[0]), escape(args), escape(os.path.dirname(cmd[0]) or "."))


def _windows_task_on(cmd):
    os.makedirs(data_dir(), exist_ok=True)
    xml_path = os.path.join(data_dir(), "update-task.xml")
    with open(xml_path, "w", encoding="utf-16") as f:
        f.write(windows_task_xml(cmd))
    try:
        code, out = _quiet(["schtasks", "/Create", "/F", "/TN", WIN_TASK, "/XML", xml_path])
    finally:
        try:
            os.remove(xml_path)
        except OSError:
            pass
    if code != 0:
        raise RuntimeError("Windows could not create the daily task: " + out)


def scheduler_installed():
    """True only if the operating system really has the daily job (not just our saved setting)."""
    if IS_WIN:
        code, _ = _quiet(["schtasks", "/Query", "/TN", WIN_TASK])
        return code == 0
    if IS_MAC:
        if not os.path.exists(MAC_DAEMON):
            return False
        code, _ = _quiet(["launchctl", "print", "system/" + MAC_LABEL])
        return code == 0
    if has_systemd() and os.path.exists(UNIT_TIMER):
        code, _ = _quiet(["systemctl", "is-enabled", "stillgate-update.timer"])
        return code == 0
    return os.path.exists(CRON_FILE)


def set_auto_update(on):
    """Turns the daily update on or off. Raises RuntimeError with the reason if the system refuses."""
    with LOCK:
        if IS_WIN:
            _quiet(["schtasks", "/Delete", "/F", "/TN", OLD_WIN_TASK])
            if on:
                _windows_task_on(install_stable_copy() + ["update"])
            else:
                _quiet(["schtasks", "/Delete", "/F", "/TN", WIN_TASK])
        elif IS_MAC:
            import plistlib
            _quiet(["launchctl", "bootout", "system/" + MAC_LABEL])
            if on:
                cmd = install_stable_copy() + ["update"]
                with open(MAC_DAEMON, "wb") as f:
                    plistlib.dump({"Label": MAC_LABEL, "ProgramArguments": cmd,
                                   "StartCalendarInterval": {"Hour": UPDATE_HOUR, "Minute": UPDATE_MINUTE},
                                   "RunAtLoad": False}, f)
                os.chmod(MAC_DAEMON, 0o644)
                code, out = _quiet(["launchctl", "bootstrap", "system", MAC_DAEMON])
                if code != 0:
                    raise RuntimeError("macOS could not start the daily task: " + out)
            elif os.path.exists(MAC_DAEMON):
                os.remove(MAC_DAEMON)
        else:
            import shlex
            for old in OLD_UNITS:
                if os.path.exists(old) and not (on and old.endswith(".service") and has_systemd()):
                    if old.endswith("timer") or old.endswith("service"):
                        _quiet(["systemctl", "disable", "--now", os.path.basename(old)])
                    os.remove(old)
            cmd = " ".join(shlex.quote(c) for c in install_stable_copy() + ["update"])
            if on:
                if has_systemd():
                    for p in (CRON_FILE,):
                        if os.path.exists(p):
                            os.remove(p)
                    with open(UNIT_SERVICE, "w") as f:
                        f.write("[Unit]\nDescription=Stillgate ad blocker - update blocklist\n"
                                "Wants=network-online.target\nAfter=network-online.target\n\n"
                                "[Service]\nType=oneshot\nExecStart=%s\n" % cmd)
                    with open(UNIT_TIMER, "w") as f:
                        f.write("[Unit]\nDescription=Daily Stillgate blocklist update\n\n"
                                "[Timer]\nOnCalendar=*-*-* %02d:%02d:00\nRandomizedDelaySec=10min\n"
                                "Persistent=true\n\n[Install]\nWantedBy=timers.target\n"
                                % (UPDATE_HOUR, UPDATE_MINUTE))
                    _quiet(["systemctl", "daemon-reload"])
                    code, out = _quiet(["systemctl", "enable", "--now", "stillgate-update.timer"])
                    if code != 0:
                        raise RuntimeError("systemd could not enable the daily timer: " + out)
                else:
                    with open(CRON_FILE, "w") as f:
                        f.write("#!/bin/sh\n# Stillgate daily blocklist update\n%s >/dev/null 2>&1\n" % cmd)
                    os.chmod(CRON_FILE, 0o755)
            else:
                if os.path.exists(UNIT_TIMER):
                    _quiet(["systemctl", "disable", "--now", "stillgate-update.timer"])
                for p in (UNIT_TIMER, UNIT_SERVICE, CRON_FILE):
                    if os.path.exists(p):
                        os.remove(p)
                if has_systemd():
                    _quiet(["systemctl", "daemon-reload"])
        cfg = load_config()
        cfg["auto_update"] = bool(on)
        save_config(cfg)
        _sched_cache["time"] = 0.0


def scheduler_cached():
    # Asking the system costs a process start, so the answer is kept for 30 seconds.
    now = time.time()
    if now - _sched_cache["time"] > 30:
        _sched_cache["value"] = scheduler_installed()
        _sched_cache["time"] = now
    return _sched_cache["value"]


def log_line(msg):
    """Keeps a small log in the data folder, so a scheduled update that failed can be checked."""
    try:
        os.makedirs(data_dir(), exist_ok=True)
        path = os.path.join(data_dir(), "stillgate.log")
        with open(path, "a", encoding="utf-8") as f:
            f.write("%s  %s\n" % (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), msg))
        if os.path.getsize(path) > 200_000:
            with open(path, encoding="utf-8") as f:
                tail = f.readlines()[-500:]
            with open(path, "w", encoding="utf-8") as f:
                f.writelines(tail)
    except OSError:
        pass


# --------------------------------------------------------------------------- state

def state(with_scheduler=True):
    cfg = load_config()
    try:
        text = read_hosts()
        enabled = bool(BLOCK_RE.search(text))
        count = managed_count(text)
        error = ""
    except OSError as e:
        enabled, count, error = False, 0, str(e)
    # The switch shows what the system really has, not only what was saved.
    auto = scheduler_cached() if with_scheduler else bool(cfg.get("auto_update"))
    return {
        "version": VERSION,
        "os": "Windows" if IS_WIN else ("macOS" if IS_MAC else "Linux"),
        "enabled": enabled,
        "rules": count,
        "last_update": cfg.get("last_update", 0),
        "last_error": cfg.get("last_error", ""),
        "has_full_list": os.path.exists(os.path.join(data_dir(), "downloaded_hosts.txt")),
        "allow": sorted(cfg.get("allow", [])),
        "block": sorted(cfg.get("block", [])),
        "auto_update": bool(auto),
        "lang": cfg.get("lang", ""),
        "hosts": hosts_path(),
        "admin": is_admin(),
        "error": error,
    }


# --------------------------------------------------------------------------- window (local web UI)

class Server:
    def __init__(self, port, token):
        self.port = port
        self.token = token
        self.last_ping = time.time()
        self.pinged = False
        self.httpd = None

    def run(self):
        srv = self

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *a):
                pass

            def _ok_origin(self):
                host = self.headers.get("Host", "")
                return host in ("127.0.0.1:%d" % srv.port, "localhost:%d" % srv.port)

            def _send(self, code, body, ctype="application/json; charset=utf-8"):
                data = body.encode("utf-8") if isinstance(body, str) else body
                self.send_response(code)
                self.send_header("Content-Type", ctype)
                self.send_header("Content-Length", str(len(data)))
                self.send_header("Cache-Control", "no-store")
                self.send_header("X-Content-Type-Options", "nosniff")
                self.send_header("Referrer-Policy", "no-referrer")
                self.end_headers()
                self.wfile.write(data)

            def do_GET(self):
                if not self._ok_origin():
                    return self._send(403, "forbidden", "text/plain")
                u = urlparse(self.path)
                if u.path == "/":
                    if parse_qs(u.query).get("t", [""])[0] != srv.token:
                        return self._send(403, "Please start Stillgate again.", "text/plain; charset=utf-8")
                    return self._send(200, PAGE, "text/html; charset=utf-8")
                if u.path == "/icon.png":
                    p = resource("icon256.png")
                    if p:
                        with open(p, "rb") as f:
                            return self._send(200, f.read(), "image/png")
                return self._send(404, "not found", "text/plain")

            def do_POST(self):
                if not self._ok_origin() or self.headers.get("X-Token") != srv.token:
                    return self._send(403, json.dumps({"error": "forbidden"}))
                n = int(self.headers.get("Content-Length") or 0)
                try:
                    body = json.loads(self.rfile.read(n) or b"{}")
                except ValueError:
                    body = {}
                path = urlparse(self.path).path
                srv.last_ping = time.time()
                srv.pinged = True
                msg = ""
                try:
                    if path == "/api/ping" or path == "/api/state":
                        pass
                    elif path == "/api/enable":
                        msg = "enabled:%d" % enable()
                    elif path == "/api/disable":
                        disable()
                        msg = "disabled"
                    elif path == "/api/update":
                        msg = "updated:%d" % update()
                    elif path == "/api/rule":
                        d = set_rule(body.get("kind"), body.get("domain", ""), bool(body.get("add", True)))
                        msg = "rule:" + d
                    elif path == "/api/autoupdate":
                        set_auto_update(bool(body.get("on")))
                    elif path == "/api/lang":
                        cfg = load_config()
                        cfg["lang"] = str(body.get("lang", ""))[:5]
                        save_config(cfg)
                    elif path == "/api/quit":
                        self._send(200, json.dumps({"ok": True}))
                        threading.Thread(target=srv.httpd.shutdown, daemon=True).start()
                        return
                    else:
                        return self._send(404, json.dumps({"error": "unknown"}))
                    st = state()
                    st["message"] = msg
                    return self._send(200, json.dumps(st))
                except Exception as e:
                    return self._send(500, json.dumps({"error": str(e)}))

        self.httpd = ThreadingHTTPServer(("127.0.0.1", self.port), Handler)
        self.httpd.daemon_threads = True
        threading.Thread(target=self._watchdog, daemon=True).start()
        self.httpd.serve_forever()

    def stop(self):
        if self.httpd is not None:
            threading.Thread(target=self.httpd.shutdown, daemon=True).start()

    def _watchdog(self):
        # Close by itself after the browser tab is gone (protection stays active).
        while True:
            time.sleep(10)
            limit = 600 if self.pinged else 900
            if time.time() - self.last_ping > limit:
                self.httpd.shutdown()
                return


def free_port():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    p = s.getsockname()[1]
    s.close()
    return p


def wait_for_port(port, seconds):
    end = time.time() + seconds
    while time.time() < end:
        try:
            socket.create_connection(("127.0.0.1", port), timeout=1).close()
            return True
        except OSError:
            time.sleep(0.4)
    return False


def open_browser(url):
    # If we were started with sudo/pkexec, open the browser as the real user, not root.
    if not IS_WIN and os.geteuid() == 0:
        print("Open this address in your browser if it does not open by itself:\n  " + url)
        user = os.environ.get("SUDO_USER")
        if IS_MAC:
            if user:
                subprocess.Popen(["sudo", "-u", user, "open", url],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return
        if user and shutil.which("xdg-open"):
            try:
                import pwd
                uid = pwd.getpwnam(user).pw_uid
                env = ["DISPLAY=" + os.environ.get("DISPLAY", ":0"),
                       "XDG_RUNTIME_DIR=/run/user/%d" % uid,
                       "DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/%d/bus" % uid]
                if os.environ.get("WAYLAND_DISPLAY"):
                    env.append("WAYLAND_DISPLAY=" + os.environ["WAYLAND_DISPLAY"])
                subprocess.Popen(["sudo", "-u", user, "env"] + env + ["xdg-open", url],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            except Exception:
                pass
        return
    try:
        webbrowser.open(url)
    except Exception:
        print("Open this address in your browser:\n  " + url)


def win_message(msg, wait=True):
    """Show a message on Windows: in the console if there is one, else as a message box."""
    if sys.stdout is not None and sys.stdin is not None and sys.stdin.isatty():
        print(msg)
        if wait:
            try:
                input("Press Enter to close.")
            except Exception:
                pass
        return
    try:
        import ctypes
        ctypes.windll.user32.MessageBoxW(None, msg, "Stillgate", 0x40)
    except Exception:
        pass


def mac_alert(msg):
    try:
        subprocess.run(["osascript", "-e", 'display alert "Stillgate" message "%s"' % msg.replace('"', "'")],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    except Exception:
        pass


def native_window_available():
    try:
        import webview  # noqa: F401  (pywebview: a real app window that uses the system's web engine)
        return True
    except Exception:
        return False


def show_native_window(url):
    """Shows Stillgate in its own window, not in a browser tab. Blocks until the window is closed.
    Returns False if no window could be created, so the caller can use the browser instead."""
    if os.environ.get("STILLGATE_NO_WINDOW"):
        return False
    try:
        import webview
        webview.create_window(APP, url, width=540, height=820, min_size=(440, 640),
                              background_color="#0B1220")
        webview.start()
        return True
    except Exception as e:
        log_line("native window not available: %s" % e)
        return False


def request_quit(port, token):
    """Asks the elevated server to stop (protection stays on)."""
    try:
        req = urllib.request.Request("http://127.0.0.1:%d/api/quit" % port, data=b"{}", method="POST",
                                     headers={"X-Token": token, "Content-Type": "application/json"})
        urllib.request.urlopen(req, timeout=5).read()
    except Exception:
        pass


def start_window():
    port, token = free_port(), secrets.token_urlsafe(24)
    url = "http://127.0.0.1:%d/?t=%s" % (port, token)
    server_args = ["--server", "--port", str(port), "--token", token]

    if is_admin():
        # Already administrator: run the server here, and show the window in this process.
        srv = Server(port, token)
        worker = threading.Thread(target=srv.run, daemon=True)
        worker.start()
        if not wait_for_port(port, 20):
            print("Stillgate did not start.")
            return
        if show_native_window(url):
            srv.stop()
            return
        open_browser(url)
        print("Window: " + url + "\nClose the browser tab or press Ctrl+C here to exit (protection stays on).")
        try:
            while worker.is_alive():
                worker.join(1)
        except KeyboardInterrupt:
            srv.stop()
        return

    print("Stillgate %s - starting..." % VERSION)
    cmd = self_command() + server_args
    if IS_MAC:
        import shlex
        shell = " ".join(shlex.quote(c) for c in cmd) + " >/dev/null 2>&1 &"
        script = ('do shell script "%s" with administrator privileges with prompt '
                  '"Stillgate needs your password to change the hosts file."'
                  % shell.replace("\\", "\\\\").replace('"', '\\"'))
        if subprocess.run(["osascript", "-e", script]).returncode != 0:
            mac_alert("Stillgate was not allowed to change the hosts file.")
            return
    elif IS_WIN:
        import ctypes
        rc = ctypes.windll.shell32.ShellExecuteW(None, "runas", cmd[0], subprocess.list2cmdline(cmd[1:]), None, 0)
        if rc <= 32:
            win_message("Stillgate needs administrator permission to change the hosts file.\n"
                        "Please open it again and choose Yes.")
            return
    else:
        gui = os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY")
        if gui and shutil.which("pkexec"):
            subprocess.Popen(["pkexec"] + cmd, start_new_session=True)
        elif sys.stdin.isatty() and shutil.which("sudo"):
            print("Stillgate needs your password to change /etc/hosts.")
            if subprocess.run(["sudo", "-v"]).returncode != 0:
                return
            subprocess.Popen(["sudo", "-n"] + cmd, start_new_session=True,
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        else:
            sys.exit("Please run:  sudo " + " ".join(self_command()))

    if not wait_for_port(port, 120):
        print("Stillgate did not start (permission denied or blocked).")
        if IS_MAC:
            mac_alert("Stillgate did not start. Please try again.")
        if IS_WIN:
            win_message("Stillgate did not start. Please try again.")
        return
    # The window runs as the normal user; only the server above has administrator rights.
    if show_native_window(url):
        request_quit(port, token)
        return
    print("Window: " + url)
    open_browser(url)
    print("The Stillgate window is open in your browser. You can close this console.")
    if IS_WIN and sys.stdout is not None:
        time.sleep(3)


# --------------------------------------------------------------------------- command line

def main():
    ap = argparse.ArgumentParser(prog="stillgate", description="Stillgate - free ad blocker (hosts file).")
    ap.add_argument("command", nargs="?", default="window",
                    choices=["window", "enable", "disable", "update", "status", "allow", "block",
                             "unallow", "unblock", "autoupdate", "version"])
    ap.add_argument("value", nargs="?")
    ap.add_argument("--server", action="store_true", help=argparse.SUPPRESS)
    ap.add_argument("--port", type=int, help=argparse.SUPPRESS)
    ap.add_argument("--token", help=argparse.SUPPRESS)
    # macOS may pass a "-psn_..." argument when an app bundle is opened from Finder.
    a = ap.parse_args([x for x in sys.argv[1:] if not x.startswith("-psn_")])
    migrate_old_data()

    if a.server:
        if not is_admin() or not a.port or not a.token:
            sys.exit(1)
        Server(a.port, a.token).run()
        return

    c = a.command
    if c == "version":
        print("Stillgate", VERSION)
    elif c == "window":
        start_window()
    elif c == "status":
        st = state()
        print("Stillgate %s on %s" % (VERSION, st["os"]))
        print("Protection : %s" % ("ON" if st["enabled"] else "OFF"))
        print("Blocked    : %d domains" % st["rules"])
        print("Last update: %s" % (datetime.fromtimestamp(st["last_update"]).strftime("%Y-%m-%d %H:%M")
                                   if st["last_update"] else "never"))
        print("Auto-update: %s" % ("on" if st["auto_update"] else "off"))
        print("Allowed    : %s" % (", ".join(st["allow"]) or "-"))
        print("Blocked +  : %s" % (", ".join(st["block"]) or "-"))
    else:
        need_admin()
        if c == "enable":
            print("Protection ON - %d domains blocked." % enable())
        elif c == "disable":
            disable()
            print("Protection OFF - Stillgate entries removed from the hosts file.")
        elif c == "update":
            try:
                n = update()
            except Exception as e:
                sys.exit("Update failed: %s  (details in %s)" % (e, os.path.join(data_dir(), "stillgate.log")))
            print("Blocklist updated: %d domains%s." % (n, "" if is_enabled() else " (protection is OFF)"))
        elif c in ("allow", "block", "unallow", "unblock"):
            if not a.value:
                sys.exit("Please give a domain, e.g.  stillgate %s example.com" % c)
            kind = "allow" if c in ("allow", "unallow") else "block"
            d = set_rule(kind, a.value, add=not c.startswith("un"))
            print("%s: %s" % (c, d))
        elif c == "autoupdate":
            if a.value not in ("on", "off"):
                sys.exit("Use:  stillgate autoupdate on   or   stillgate autoupdate off")
            try:
                set_auto_update(a.value == "on")
            except RuntimeError as e:
                sys.exit("Could not change the daily update: %s" % e)
            print("Daily automatic update: " + a.value)


# --------------------------------------------------------------------------- page

PAGE = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Stillgate</title>
<link rel="icon" href="/icon.png">
<style>
  :root { --bg:#0B1220; --card:#152033; --stroke:#22304A; --text:#F1F5F9; --muted:#94A3B8;
          --accent:#22C55E; --accent2:#15803D; --off:#334155; --warn:#FCD34D; --danger:#F87171; }
  * { box-sizing: border-box; }
  body { margin:0; background:var(--bg); color:var(--text);
         font: 15px/1.5 system-ui, -apple-system, "Segoe UI", "Noto Sans", "Noto Sans Arabic",
               "Microsoft YaHei", "PingFang SC", "Noto Sans CJK SC", sans-serif; }
  main { max-width: 620px; margin: 0 auto; padding: 24px 20px 40px; }
  header { display:flex; align-items:center; gap:12px; }
  header img { width:40px; height:40px; }
  h1 { font-size:24px; margin:0; }
  .tag { color:var(--muted); margin:2px 0 0; font-size:14px; }
  .langs { margin-inline-start:auto; display:flex; gap:6px; }
  .langs button { background:none; border:1px solid var(--stroke); color:var(--muted); border-radius:8px;
                  padding:4px 10px; cursor:pointer; font:inherit; font-size:13px; white-space:nowrap; }
  .langs button.on { color:var(--text); border-color:var(--accent); }
  .power { display:block; width:170px; height:170px; margin:28px auto 0; border-radius:50%; border:none;
           cursor:pointer; color:var(--text); font-size:30px; font-weight:700; background:var(--off);
           box-shadow:0 0 0 12px rgba(148,163,184,.10); transition:.2s; font-family:inherit; }
  .power.on { background:linear-gradient(180deg,var(--accent),var(--accent2));
              box-shadow:0 0 0 12px rgba(34,197,94,.15), 0 0 40px rgba(34,197,94,.25); }
  .power:focus-visible { outline:4px solid #fff; outline-offset:4px; }
  .power:disabled { opacity:.6; cursor:wait; }
  .status { text-align:center; margin-top:16px; color:var(--muted); }
  .status.on { color:var(--accent); }
  .card { background:var(--card); border:1px solid var(--stroke); border-radius:16px; padding:16px; margin-top:14px; }
  .stats { display:flex; text-align:center; }
  .stats div { flex:1; }
  .stats b { display:block; font-size:20px; }
  .stats span { color:var(--muted); font-size:12px; }
  h2 { font-size:15px; margin:0 0 6px; }
  .muted { color:var(--muted); font-size:13px; }
  .btn { width:100%; height:44px; border-radius:12px; border:1px solid var(--stroke); background:#1E2B42;
         color:var(--text); font:inherit; cursor:pointer; margin-top:10px; }
  .btn.primary { background:var(--accent); color:#06210F; font-weight:700; border:none; }
  .btn:disabled { opacity:.6; cursor:wait; }
  .btn:focus-visible, input:focus-visible { outline:3px solid var(--accent); outline-offset:2px; }
  .row { display:flex; gap:10px; }
  .row .btn { flex:1; }
  input[type=text] { width:100%; height:44px; border-radius:12px; border:1px solid var(--stroke);
                     background:#0F192B; color:var(--text); padding:0 12px; font:inherit; margin-top:8px; }
  .switch { display:flex; align-items:center; justify-content:space-between; gap:10px; margin-top:12px; cursor:pointer; }
  .switch input { width:20px; height:20px; accent-color: var(--accent); }
  ul { list-style:none; padding:0; margin:8px 0 0; }
  li { display:flex; justify-content:space-between; align-items:center; padding:6px 0;
       border-top:1px solid var(--stroke); font-family:ui-monospace, Consolas, monospace; font-size:13px; direction:ltr; }
  li button { background:none; border:none; color:var(--danger); cursor:pointer; font-size:18px; }
  .toast { position:fixed; inset-inline:0; bottom:18px; margin:auto; width:max-content; max-width:90%;
           background:#0F192B; border:1px solid var(--stroke); padding:10px 16px; border-radius:12px; display:none; }
  .warn { background:#3B2A0B; color:var(--warn); border-radius:12px; padding:12px; margin-top:14px; display:none; }
  footer { text-align:center; color:var(--muted); font-size:12px; margin-top:22px; }
  footer button { background:none; border:none; color:var(--muted); text-decoration:underline; cursor:pointer; font:inherit; }
</style>
</head>
<body>
<main>
  <header>
    <img src="/icon.png" alt="">
    <div><h1>Stillgate</h1><p class="tag" data-t="tagline"></p></div>
    <div class="langs">
      <button data-lang="en">EN</button><button data-lang="ar">العربية</button><button data-lang="zh">中文</button>
    </div>
  </header>

  <button id="power" class="power" aria-live="polite"></button>
  <div id="status" class="status"></div>
  <div id="warn" class="warn"></div>

  <section class="card stats">
    <div><b id="rules">0</b><span data-t="rules"></span></div>
    <div><b id="updated">-</b><span data-t="lastUpdate"></span></div>
  </section>

  <section class="card">
    <h2 data-t="listTitle"></h2>
    <div class="muted" data-t="listInfo"></div>
    <button id="update" class="btn primary" data-t="update"></button>
    <label class="switch"><span data-t="auto"></span><input id="auto" type="checkbox"></label>
    <div id="autoInfo" class="muted"></div>
  </section>

  <section class="card">
    <h2 data-t="custom"></h2>
    <input id="domain" type="text" placeholder="example.com" autocomplete="off" spellcheck="false" dir="ltr">
    <div class="row">
      <button id="allow" class="btn" data-t="allow"></button>
      <button id="block" class="btn" data-t="block"></button>
    </div>
    <ul id="rulesList"></ul>
  </section>

  <section class="card">
    <h2 data-t="tipsTitle"></h2>
    <div class="muted" data-t="tips"></div>
  </section>

  <footer>
    <div id="ver"></div>
    <button id="quit" data-t="quit"></button>
  </footer>
</main>
<div id="toast" class="toast"></div>

<script>
const T = {
 en: { tagline:"Free, open-source ad blocker for your whole computer", on:"ON", off:"OFF",
   statusOn:"Protected — ads and trackers are blocked in every browser and app",
   statusOff:"Not protected — click the button to start", working:"Working…",
   rules:"Blocked domains", lastUpdate:"List updated", never:"never",
   listTitle:"Blocklist", listInfo:"Built-in list + Stillgate list: ads, trackers and malware (~25,000 domains, MIT-licensed sources).",
   update:"Update blocklist now", auto:"Update automatically every day",
   autoOn:"Scheduled daily at 13:17. If the computer was off then, it updates as soon as it is on again.",
   autoOff:"Not scheduled. Turn the switch on to update automatically every day.",
   autoLast:"Last automatic or manual update: ", autoErr:"Last update failed: ", autoNever:"No update has run yet.",
   custom:"Your own rules", allow:"Always allow", block:"Always block",
   allowed:"allowed", blocked:"blocked", noRules:"No custom rules yet.",
   tipsTitle:"Good to know",
   tips:"Restart your browser after turning protection on or off. Protection keeps working after you close this window and after a restart. If a website breaks, add it to “Always allow”.",
   quit:"Close this window (protection stays on)", closed:"Stillgate window closed. Start the app again to make changes.",
   done:"Done", invalid:"Please enter a domain, like ads.example.com", err:"Error: ",
   enabledMsg:n=>`Protection ON — ${n} domains blocked`, updatedMsg:n=>`Blocklist updated — ${n} domains`,
   notAdmin:"Stillgate is not running with administrator rights, so it cannot change the hosts file." },
 ar: { tagline:"مانع إعلانات مجاني ومفتوح المصدر لجهاز الكمبيوتر بالكامل", on:"تشغيل", off:"إيقاف",
   statusOn:"محمي — يتم حظر الإعلانات وأدوات التتبع في كل المتصفحات والبرامج",
   statusOff:"غير محمي — اضغط على الزر للبدء", working:"جارٍ العمل…",
   rules:"النطاقات المحظورة", lastUpdate:"آخر تحديث للقائمة", never:"أبدًا",
   listTitle:"قائمة الحظر", listInfo:"القائمة المدمجة + قائمة Stillgate الموحدة (إعلانات وبرمجيات ضارة، نحو 25,000 نطاق).",
   update:"تحديث قائمة الحظر الآن", auto:"التحديث تلقائيًا كل يوم",
   autoOn:"مجدول كل يوم الساعة 13:17. إذا كان الجهاز مغلقًا في ذلك الوقت، يتم التحديث فور تشغيله.",
   autoOff:"غير مجدول. فعّل المفتاح للتحديث تلقائيًا كل يوم.",
   autoLast:"آخر تحديث تلقائي أو يدوي: ", autoErr:"فشل آخر تحديث: ", autoNever:"لم يتم أي تحديث بعد.",
   custom:"قواعدك الخاصة", allow:"السماح دائمًا", block:"الحظر دائمًا",
   allowed:"مسموح", blocked:"محظور", noRules:"لا توجد قواعد خاصة بعد.",
   tipsTitle:"معلومات مفيدة",
   tips:"أعد تشغيل المتصفح بعد تشغيل الحماية أو إيقافها. تبقى الحماية تعمل بعد إغلاق هذه النافذة وبعد إعادة تشغيل الجهاز. إذا تعطل موقع، أضفه إلى «السماح دائمًا».",
   quit:"إغلاق هذه النافذة (تبقى الحماية تعمل)", closed:"تم إغلاق نافذة Stillgate. شغّل البرنامج مرة أخرى لإجراء تغييرات.",
   done:"تم", invalid:"أدخل نطاقًا صحيحًا، مثل ads.example.com", err:"خطأ: ",
   enabledMsg:n=>`الحماية تعمل — تم حظر ${n} نطاق`, updatedMsg:n=>`تم تحديث القائمة — ${n} نطاق`,
   notAdmin:"لا يعمل Stillgate بصلاحيات المسؤول، لذلك لا يمكنه تعديل ملف hosts." },
 zh: { tagline:"免费开源的全电脑广告拦截器", on:"开", off:"关",
   statusOn:"已保护 — 所有浏览器和应用中的广告与跟踪器都会被拦截",
   statusOff:"未保护 — 点击按钮开始", working:"处理中…",
   rules:"已拦截域名", lastUpdate:"列表更新时间", never:"从未",
   listTitle:"拦截列表", listInfo:"内置列表 + Stillgate（广告和恶意软件，约 25,000 个域名）。",
   update:"立即更新拦截列表", auto:"每天自动更新",
   autoOn:"已设定每天 13:17 运行。如果当时电脑关机，开机后会立即补做更新。",
   autoOff:"未设定。打开开关即可每天自动更新。",
   autoLast:"最近一次自动或手动更新：", autoErr:"最近一次更新失败：", autoNever:"还没有进行过更新。",
   custom:"自定义规则", allow:"始终放行", block:"始终拦截",
   allowed:"放行", blocked:"拦截", noRules:"还没有自定义规则。",
   tipsTitle:"小贴士",
   tips:"开启或关闭保护后请重启浏览器。关闭此窗口或重启电脑后，保护依然有效。如果某个网站无法正常使用，请把它加入“始终放行”。",
   quit:"关闭此窗口（保护保持开启）", closed:"Stillgate 窗口已关闭。如需更改，请重新打开程序。",
   done:"完成", invalid:"请输入域名，例如 ads.example.com", err:"错误：",
   enabledMsg:n=>`保护已开启 — 已拦截 ${n} 个域名`, updatedMsg:n=>`列表已更新 — ${n} 个域名`,
   notAdmin:"Stillgate 没有以管理员权限运行，无法修改 hosts 文件。" }
};
const token = new URLSearchParams(location.search).get("t");
history.replaceState(null, "", "/?t=" + token);
let S = null, lang = "en", busy = false, dead = false;
const $ = id => document.getElementById(id);
const fmt = n => new Intl.NumberFormat(lang === "ar" ? "ar-EG" : lang).format(n);

async function api(path, body) {
  const r = await fetch(path, { method:"POST", headers:{ "X-Token":token, "Content-Type":"application/json" },
                                body: JSON.stringify(body || {}) });
  const j = await r.json();
  if (!r.ok) throw new Error(j.error || r.status);
  return j;
}
function toast(msg) { const t = $("toast"); t.textContent = msg; t.style.display = "block";
  clearTimeout(toast.h); toast.h = setTimeout(() => t.style.display = "none", 4000); }

function setLang(l) {
  lang = T[l] ? l : "en";
  document.documentElement.lang = lang;
  document.documentElement.dir = lang === "ar" ? "rtl" : "ltr";
  document.querySelectorAll("[data-t]").forEach(e => e.textContent = T[lang][e.dataset.t]);
  document.querySelectorAll(".langs button").forEach(b => b.classList.toggle("on", b.dataset.lang === lang));
  render();
}
function render() {
  if (!S) return;
  const t = T[lang];
  const p = $("power");
  p.textContent = busy ? "…" : (S.enabled ? t.on : t.off);
  p.classList.toggle("on", S.enabled);
  p.disabled = busy || dead;
  $("status").textContent = dead ? t.closed : (busy ? t.working : (S.enabled ? t.statusOn : t.statusOff));
  $("status").className = "status" + (S.enabled && !dead ? " on" : "");
  $("rules").textContent = fmt(S.rules);
  $("updated").textContent = S.last_update ? new Date(S.last_update * 1000).toLocaleDateString(lang === "ar" ? "ar-EG" : lang) : t.never;
  $("auto").checked = S.auto_update;
  const ai = $("autoInfo");
  ai.textContent = S.auto_update ? t.autoOn : t.autoOff;
  if (S.last_error) { ai.textContent += " " + t.autoErr + S.last_error; ai.style.color = "var(--danger)"; }
  else { ai.style.color = ""; ai.textContent += " " + (S.last_update ? t.autoLast + new Date(S.last_update * 1000).toLocaleString(lang === "ar" ? "ar-EG" : lang) : t.autoNever); }
  ["update","allow","block","auto"].forEach(id => $(id).disabled = busy || dead);
  $("ver").textContent = `Stillgate ${S.version} · ${S.os} · MIT License`;
  const w = $("warn");
  if (!S.admin || S.error) { w.style.display = "block"; w.textContent = S.error || t.notAdmin; } else w.style.display = "none";
  const ul = $("rulesList"); ul.innerHTML = "";
  const items = S.allow.map(d => ["allow", d]).concat(S.block.map(d => ["block", d]));
  if (!items.length) { const li = document.createElement("li"); li.textContent = t.noRules; li.style.color = "var(--muted)"; ul.appendChild(li); }
  for (const [kind, d] of items) {
    const li = document.createElement("li");
    const s = document.createElement("span"); s.textContent = (kind === "allow" ? "✅ " : "⛔ ") + d;
    const b = document.createElement("button"); b.textContent = "×"; b.title = "Remove";
    b.onclick = () => run(() => api("/api/rule", { kind, domain:d, add:false }));
    li.append(s, b); ul.appendChild(li);
  }
}
async function run(fn, okMsg) {
  if (busy || dead) return;
  busy = true; render();
  try { S = await fn(); const m = S.message || "";
        if (m.startsWith("enabled:")) toast(T[lang].enabledMsg(fmt(+m.split(":")[1])));
        else if (m.startsWith("updated:")) toast(T[lang].updatedMsg(fmt(+m.split(":")[1])));
        else if (okMsg) toast(okMsg); }
  catch (e) { toast(T[lang].err + e.message); }
  busy = false; render();
}
$("power").onclick = () => run(() => api(S.enabled ? "/api/disable" : "/api/enable"));
$("update").onclick = () => run(() => api("/api/update"));
$("auto").onchange = e => run(() => api("/api/autoupdate", { on:e.target.checked }), T[lang].done);
function addRule(kind) {
  const d = $("domain").value.trim();
  if (!/^[^\s]+\.[^\s]+$/.test(d)) { toast(T[lang].invalid); return; }
  run(() => api("/api/rule", { kind, domain:d, add:true }), T[lang].done);
  $("domain").value = "";
}
$("allow").onclick = () => addRule("allow");
$("block").onclick = () => addRule("block");
$("domain").onkeydown = e => { if (e.key === "Enter") addRule("block"); };
document.querySelectorAll(".langs button").forEach(b => b.onclick = () => { setLang(b.dataset.lang); api("/api/lang", { lang:b.dataset.lang }).catch(()=>{}); });
$("quit").onclick = async () => { try { await api("/api/quit"); } catch (e) {} dead = true; render(); };

async function ping() {
  if (dead) return;
  try { const s = await api("/api/ping"); if (!busy) { S = s; render(); } }
  catch (e) { if (e instanceof TypeError) { dead = true; render(); } }
}
(async () => {
  try { S = await api("/api/state"); } catch (e) { dead = true; S = { enabled:false, rules:0, allow:[], block:[], version:"", os:"" }; }
  const pref = (S.lang || navigator.language || "en").slice(0, 2);
  setLang(T[pref] ? pref : "en");
  setInterval(ping, 5000);
  document.addEventListener("visibilitychange", ping);
})();
</script>
</body>
</html>
"""


if __name__ == "__main__":
    main()
