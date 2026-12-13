#!/bin/sh
# OpenShield for Linux - installer (MIT License)
# Usage:  sudo ./install.sh
set -e
cd "$(dirname "$0")"
if [ "$(id -u)" -ne 0 ]; then
    echo "Please run:  sudo ./install.sh"; exit 1
fi

echo "Installing OpenShield..."
if [ -x ./openshield ] && ./openshield version >/dev/null 2>&1; then
    install -m 755 ./openshield /usr/local/bin/openshield
    echo "  - program: /usr/local/bin/openshield"
elif command -v python3 >/dev/null 2>&1; then
    # Fallback for very old or unusual systems: run the Python version.
    install -d /usr/local/lib/openshield
    install -m 644 ./openshield.py ./blocklist_builtin.txt ./icon256.png /usr/local/lib/openshield/
    printf '#!/bin/sh\nexec python3 /usr/local/lib/openshield/openshield.py "$@"\n' > /usr/local/bin/openshield
    chmod 755 /usr/local/bin/openshield
    echo "  - program (Python version): /usr/local/bin/openshield"
else
    echo "This system cannot run the included program and has no python3. Install python3 and try again."
    exit 1
fi

install -d /usr/share/icons/hicolor/256x256/apps /usr/share/applications
install -m 644 ./icon256.png /usr/share/icons/hicolor/256x256/apps/openshield.png
install -m 644 ./openshield.desktop /usr/share/applications/openshield.desktop
command -v update-desktop-database >/dev/null 2>&1 && update-desktop-database -q /usr/share/applications || true
command -v gtk-update-icon-cache >/dev/null 2>&1 && gtk-update-icon-cache -q /usr/share/icons/hicolor || true
echo "  - menu shortcut: OpenShield"
echo
echo "Done. Open 'OpenShield' from your applications menu, or run:  openshield"
echo "Terminal commands:  sudo openshield enable | disable | update | status"
