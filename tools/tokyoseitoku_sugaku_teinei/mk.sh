#!/bin/sh
# usage: ./mk.sh t2026 out.pdf   （node_modules: puppeteer-core, katex, @fontsource/biz-udpgothic を /home/claude/build に）
set -e
D=$(cd $(dirname $0) && pwd)
cd $D && python3 build.py /tmp/$1.html $1
cp $D/../tokyoseitoku_sugaku2026_v5/render.js /home/claude/build/render_ts.js
cd /home/claude/build && node render_ts.js /tmp/$1.html $2
