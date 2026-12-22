#!/bin/sh
# Installs the 2WakeOnLan helper on Linux with systemd, such as Raspberry Pi
# OS, and shows the address and token for the app. Run it again to update; the
# token stays the same.
#
#   sudo sh install.sh             install or update
#   sudo sh install.sh --remove    remove everything again
set -eu

files=/opt/2wakeonlan-helper
service=/etc/systemd/system/2wakeonlan-helper.service
token=/etc/2wakeonlan-helper.token

[ "$(id -u)" = 0 ] || { echo "Run this with sudo." >&2; exit 1; }

if [ "${1:-}" = --remove ]; then
  systemctl disable --now 2wakeonlan-helper 2> /dev/null || true
  rm -f "$service" "$token" "$files/wakehelper.py"
  rmdir "$files" 2> /dev/null || true
  systemctl daemon-reload
  echo "The 2WakeOnLan helper was removed."
  exit 0
fi

command -v python3 > /dev/null || { echo "Install Python 3 first: apt install python3" >&2; exit 1; }
source="$(dirname "$0")/wakehelper.py"
[ -f "$source" ] || { echo "wakehelper.py must be next to this script." >&2; exit 1; }

mkdir -p "$files"
install -m 644 "$source" "$files/wakehelper.py"
if [ ! -s "$token" ]; then
  (umask 077 && python3 -c 'import secrets; print(secrets.token_urlsafe(24))' > "$token")
fi

# Runs as a user of its own that can do nothing else.
cat > "$service" << 'UNIT'
[Unit]
Description=2WakeOnLan helper
Wants=network-online.target
After=network-online.target

[Service]
ExecStart=/usr/bin/env python3 /opt/2wakeonlan-helper/wakehelper.py --token-file ${CREDENTIALS_DIRECTORY}/token
LoadCredential=token:/etc/2wakeonlan-helper.token
DynamicUser=yes
NoNewPrivileges=yes
ProtectSystem=strict
ProtectHome=yes
PrivateDevices=yes
RestrictAddressFamilies=AF_INET
CapabilityBoundingSet=
Restart=on-failure
RestartSec=5

[Install]
WantedBy=multi-user.target
UNIT
systemctl daemon-reload
systemctl enable 2wakeonlan-helper > /dev/null 2>&1
systemctl restart 2wakeonlan-helper

echo
echo "The 2WakeOnLan helper is running. In the app, open Settings, then"
echo "Raspberry Pi Helper, and enter:"
echo
for ip in $(hostname -I); do
  case "$ip" in *:*) ;; *) echo "  Address: $ip:8709" ;; esac
done
echo "  Token:   $(cat "$token")"
