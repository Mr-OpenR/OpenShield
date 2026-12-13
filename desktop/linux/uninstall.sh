#!/bin/sh
# OpenShield for Linux - uninstaller. Removes the blocklist from /etc/hosts and all files.
if [ "$(id -u)" -ne 0 ]; then
    echo "Please run:  sudo ./uninstall.sh"; exit 1
fi
if command -v openshield >/dev/null 2>&1; then
    openshield disable || true
    openshield autoupdate off >/dev/null 2>&1 || true
fi
rm -f /usr/local/bin/openshield /usr/share/applications/openshield.desktop \
      /usr/share/icons/hicolor/256x256/apps/openshield.png
rm -rf /usr/local/lib/openshield /var/lib/openshield
echo "OpenShield was removed. Your hosts file is back to normal."
