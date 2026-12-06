#!/bin/sh
# usage: mk.sh g2025|s2025|g2024|s2024 out.pdf   （node_modules は /home/claude/build）
set -e
D=$(cd "$(dirname "$0")" && pwd)
python3 "$D/make.py" $1 /tmp/$1.html
cd /home/claude/build && cp "$D/../nyushi_sugaku2026_r4/render.js" . && node render.js /tmp/$1.html $2
