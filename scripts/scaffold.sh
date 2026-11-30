#!/usr/bin/env bash
# 建一个剪辑项目夹：projects/<slug>/
# Usage: scripts/scaffold.sh <素材目录> <slug>
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SRC="${1:?素材目录}"; SLUG="${2:?slug}"
[ -d "$SRC" ] || { echo "不是目录: $SRC"; exit 1; }
P="$ROOT/projects/$SLUG"
mkdir -p "$P/export"
printf '%s\n' "$SRC" > "$P/source.txt"
if [ ! -f "$P/cut.json" ]; then
cat > "$P/cut.json" <<'JSON'
{
  "title": "mushenzhen · <title>",
  "fps": 24,
  "canvas": [1080, 1920],
  "clips": [
    { "id": "c1", "mediaRef": "<Palmier mediaRef>", "in": 0.0, "out": 3.0,
      "lines": ["first line", "second line"] }
  ]
}
JSON
fi
echo "$P"
find "$SRC" -maxdepth 1 -type f \( -iname '*.mov' -o -iname '*.mp4' \) | head -20 > "$P/raw.txt"
wc -l < "$P/raw.txt" | xargs echo "视频文件数:"
