#!/usr/bin/env bash
# Render one HTML card to an MP4 (1080x1920).
# Usage: scripts/render_card.sh <html> <out.mp4> [fps] [frames]
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
HTML="$1"; OUT="$2"; FPS="${3:-24}"; FRAMES="${4:-60}"
CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
for ((i=0;i<FRAMES;i++)); do
  "$CHROME" --headless=new --disable-gpu --hide-scrollbars \
    --force-device-scale-factor=1 --window-size=1080,1920 --virtual-time-budget=1500 \
    --screenshot="$TMP/$(printf '%04d' "$i").png" \
    "file://$HTML?f=$i&total=$FRAMES" >/dev/null 2>&1
done
mkdir -p "$(dirname "$OUT")"
ffmpeg -v error -y -framerate "$FPS" -i "$TMP/%04d.png" -vf "format=yuv420p" \
  -c:v libx264 -crf 14 -preset slow -movflags +faststart "$OUT"
echo "$OUT $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT")s"
