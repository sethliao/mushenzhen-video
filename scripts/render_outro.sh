#!/usr/bin/env bash
# Render the mushenzhen logo reveal (HTML → PNG sequence → MP4).
# Usage: scripts/render_outro.sh [out.mp4] [fps] [frames]
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT="${1:-$ROOT/out/outro_1080x1920.mp4}"
FPS="${2:-24}"
FRAMES="${3:-72}"
CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

[ -x "$CHROME" ] || { echo "Chrome not found at $CHROME (set CHROME=)"; exit 1; }

for ((i=0;i<FRAMES;i++)); do
  "$CHROME" --headless=new --disable-gpu --hide-scrollbars \
    --force-device-scale-factor=1 --window-size=1080,1920 \
    --virtual-time-budget=1500 \
    --screenshot="$TMP/$(printf '%04d' "$i").png" \
    "file://$ROOT/outro/outro.html?f=$i&total=$FRAMES" >/dev/null 2>&1
done

mkdir -p "$(dirname "$OUT")"
ffmpeg -v error -y -framerate "$FPS" -i "$TMP/%04d.png" \
  -vf "format=yuv420p" -c:v libx264 -crf 14 -preset slow -movflags +faststart "$OUT"
echo "$OUT  $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT")s"
