#!/bin/sh
# usage: mk.sh g2023|s2023|g2022|s2022|g2021|s2021 out.pdf   （node_modules は /home/claude/build）
set -e
D=$(cd "$(dirname "$0")" && pwd)
python3 "$D/make.py" $1 /tmp/$1.html
cd /home/claude/build && cp "$D/../nyushi_sugaku2026_r4/render.js" . && node render.js /tmp/$1.html $2
