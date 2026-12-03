#!/usr/bin/env bash
# Render the link-preview image (public/images/og-image.jpg) from og.html.
#
# Usage: scripts/og/render.sh [output.jpg]
#   Default output: public/images/og-image.jpg  (1200x627)
#
# Environment:
#   CHROME  path to Chrome (default: the macOS app location)
#
# Needs network access (Inter loads from Google Fonts) and macOS `sips` for the
# PNG to JPEG step. Link-preview caches keep the old image for a while after a
# deploy; LinkedIn's Post Inspector can refresh LinkedIn sooner.
set -euo pipefail

cd "$(dirname "$0")/../.."

OUT="${1:-public/images/og-image.jpg}"
CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

"$CHROME" --headless=new --disable-gpu --hide-scrollbars \
  --allow-file-access-from-files --force-device-scale-factor=1 \
  --window-size=1200,627 --virtual-time-budget=8000 \
  --screenshot="$TMP/og.png" "file://$PWD/scripts/og/og.html" 2>/dev/null

sips -s format jpeg -s formatOptions 88 "$TMP/og.png" --out "$OUT" >/dev/null
echo "wrote $OUT"
