#!/bin/sh
# Stillgate for Linux - installer (MIT License)
# Usage:  sudo ./install.sh
set -e
cd "$(dirname "$0")"
if [ "$(id -u)" -ne 0 ]; then
    echo "Please run:  sudo ./install.sh"; exit 1
fi

echo "Installing Stillgate..."
if [ -x ./stillgate ] && ./stillgate version >/dev/null 2>&1; then
    install -m 755 ./stillgate /usr/local/bin/stillgate
    echo "  - program: /usr/local/bin/stillgate"
elif command -v python3 >/dev/null 2>&1; then
    # Fallback for very old or unusual systems: run the Python version.
    install -d /usr/local/lib/stillgate
    install -m 644 ./stillgate.py ./blocklist_builtin.txt ./icon256.png /usr/local/lib/stillgate/
    printf '#!/bin/sh\nexec python3 /usr/local/lib/stillgate/stillgate.py "$@"\n' > /usr/local/bin/stillgate
    chmod 755 /usr/local/bin/stillgate
    echo "  - program (Python version): /usr/local/bin/stillgate"
else
    echo "This system cannot run the included program and has no python3. Install python3 and try again."
    exit 1
fi

install -d /usr/share/icons/hicolor/256x256/apps /usr/share/applications
install -m 644 ./icon256.png /usr/share/icons/hicolor/256x256/apps/stillgate.png
install -m 644 ./stillgate.desktop /usr/share/applications/stillgate.desktop
command -v update-desktop-database >/dev/null 2>&1 && update-desktop-database -q /usr/share/applications || true
command -v gtk-update-icon-cache >/dev/null 2>&1 && gtk-update-icon-cache -q /usr/share/icons/hicolor || true
echo "  - menu shortcut: Stillgate"
echo
echo "Done. Open 'Stillgate' from your applications menu, or run:  stillgate"
echo "Terminal commands:  sudo stillgate enable | disable | update | status"
