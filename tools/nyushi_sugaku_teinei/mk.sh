#!/bin/sh
# usage: ./mk.sh g2026 out.pdf   （node_modules: puppeteer-core, katex, @fontsource/biz-udpgothic を /home/claude/build に）
set -e
D=$(cd $(dirname $0) && pwd)
cd $D && python3 bk.py /tmp/t_$1.html $1
cp $D/../nousan_sugaku/render.js /home/claude/build/render_ns.js
cd /home/claude/build && node render_ns.js /tmp/t_$1.html $2
