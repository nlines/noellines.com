#!/usr/bin/env bash
# Build the PDF résumé by printing the /resume page from a production build.
#
# Usage: scripts/resume/build-pdf.sh [output.pdf]
#   Default output: public/downloads/noel-lines-resume.pdf
#
# Environment:
#   CHROME      path to Chrome (default: the macOS app location)
#   PORT        port for the temporary preview server (default: 3100)
#   SKIP_BUILD  set to 1 to reuse an existing .output instead of rebuilding
#
# The page's print styles make the sheet white and trim the layout to about two
# pages, whichever theme the machine is in.
set -euo pipefail

cd "$(dirname "$0")/../.."

OUT="${1:-public/downloads/noel-lines-resume.pdf}"
CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
PORT="${PORT:-3100}"

if [[ "${SKIP_BUILD:-}" != "1" ]]; then
  pnpm run build
fi

PORT="$PORT" node .output/server/index.mjs >/dev/null 2>&1 &
SERVER=$!
trap 'kill "$SERVER" 2>/dev/null || true' EXIT

for _ in $(seq 1 30); do
  curl -sf "http://localhost:$PORT/resume" >/dev/null && break
  sleep 1
done

# The virtual time budget gives the web font time to load before printing.
"$CHROME" --headless=new --disable-gpu --no-pdf-header-footer \
  --virtual-time-budget=8000 --print-to-pdf="$OUT" \
  "http://localhost:$PORT/resume" 2>/dev/null

echo "wrote $OUT"
