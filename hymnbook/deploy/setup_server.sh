#!/usr/bin/env bash
# One-time setup for an Ubuntu server.
# Usage: sudo bash setup_server.sh <git-repo-url> [domain-name]
set -euo pipefail

REPO_URL="${1:?Usage: sudo bash setup_server.sh <git-repo-url> [domain-name]}"
DOMAIN="${2:-methodisthyms.com}"
APP_DIR=/opt/hymnbook
EMAIL="${CERTBOT_EMAIL:-}"

apt-get update
apt-get install -y python3 python3-venv python3-pip git nginx certbot python3-certbot-nginx

id hymnbook &>/dev/null || useradd --create-home --shell /bin/bash hymnbook
mkdir -p "$APP_DIR"
chown hymnbook:hymnbook "$APP_DIR"

if [ ! -d "$APP_DIR/.git" ]; then
  sudo -u hymnbook git clone "$REPO_URL" "$APP_DIR"
fi

sudo -u hymnbook python3 -m venv "$APP_DIR/venv"
sudo -u hymnbook "$APP_DIR/venv/bin/pip" install -r "$APP_DIR/requirements.txt"
sudo -u hymnbook env HYMNBOOK_DB="$APP_DIR/hymns.db" "$APP_DIR/venv/bin/python" "$APP_DIR/init_db.py"

cp "$APP_DIR/deploy/hymnbook.service" /etc/systemd/system/hymnbook.service

systemctl stop nginx
CERTBOT_ARGS=(--certonly --standalone --preferred-challenges http --non-interactive -d "$DOMAIN" -d "www.$DOMAIN")
if [ -n "$EMAIL" ]; then
  CERTBOT_ARGS+=(--agree-tos --email "$EMAIL")
else
  CERTBOT_ARGS+=(--register-unsafely-without-email --agree-tos)
fi
certbot "${CERTBOT_ARGS[@]}"

cp "$APP_DIR/deploy/nginx-hymnbook.conf" /etc/nginx/sites-available/hymnbook
sed -i "s/methodisthyms\\.com/$DOMAIN/g" /etc/nginx/sites-available/hymnbook
ln -sf /etc/nginx/sites-available/hymnbook /etc/nginx/sites-enabled/hymnbook
rm -f /etc/nginx/sites-enabled/default

# Let the deploy user restart only this service, without a password.
echo "hymnbook ALL=(root) NOPASSWD: /usr/bin/systemctl restart hymnbook" > /etc/sudoers.d/hymnbook
chmod 440 /etc/sudoers.d/hymnbook
visudo -cf /etc/sudoers.d/hymnbook

systemctl daemon-reload
systemctl enable --now hymnbook
nginx -t
systemctl reload nginx

echo "Done. Open the server's address in a browser."
