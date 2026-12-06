#!/bin/sh
# usage: ./mk.sh out.pdf   （node_modules: puppeteer-core, katex, @fontsource/biz-udpgothic を /home/claude/build に）
set -e
D=$(cd $(dirname $0) && pwd)
cd $D && python3 build.py /tmp/ts2026.html
cp render.js /home/claude/build/render_ts.js
cd /home/claude/build && node render_ts.js /tmp/ts2026.html $1
