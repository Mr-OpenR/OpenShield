#!/bin/sh
# Stillgate for Linux - uninstaller. Removes the blocklist from /etc/hosts and all files.
if [ "$(id -u)" -ne 0 ]; then
    echo "Please run:  sudo ./uninstall.sh"; exit 1
fi
if command -v stillgate >/dev/null 2>&1; then
    stillgate disable || true
    stillgate autoupdate off >/dev/null 2>&1 || true
fi
rm -f /usr/local/bin/stillgate /usr/share/applications/stillgate.desktop \
      /usr/share/icons/hicolor/256x256/apps/stillgate.png
rm -rf /usr/local/lib/stillgate /var/lib/stillgate
echo "Stillgate was removed. Your hosts file is back to normal."
