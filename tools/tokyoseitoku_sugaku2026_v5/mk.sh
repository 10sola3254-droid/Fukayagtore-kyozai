#!/bin/sh
# usage: ./mk.sh out.pdf [年度]   （node_modules: puppeteer-core, katex, @fontsource/biz-udpgothic を /home/claude/build に）
set -e
D=$(cd $(dirname $0) && pwd)
Y=${2:-2026}
cd $D && python3 build.py /tmp/ts$Y.html $Y
cp render.js /home/claude/build/render_ts.js
cd /home/claude/build && node render_ts.js /tmp/ts$Y.html $1
