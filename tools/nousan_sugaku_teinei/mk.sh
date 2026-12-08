#!/bin/sh
# usage: ./mk.sh t2026_1 out.pdf   （node_modules: puppeteer-core, katex, @fontsource/biz-udpgothic を /home/claude/build に）
set -e
D=$(cd $(dirname $0) && pwd)
cd $D && python3 build.py /tmp/$1.html $1
cp $D/../nousan_sugaku/render.js /home/claude/build/render_ns.js
cd /home/claude/build && node render_ns.js /tmp/$1.html $2
