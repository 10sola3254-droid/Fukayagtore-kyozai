#!/bin/sh
# usage: ./mk.sh ts2026_1 out.pdf   （/home/claude/build に puppeteer-core・katex・@fontsource/biz-udpgothic）
set -e
D=$(cd $(dirname $0) && pwd)
cd $D && PYTHONPATH=$D python3 ../nousan_sugaku_teinei/build.py /tmp/$1.html $1
cp $D/../nousan_sugaku/render.js /home/claude/build/render_ns.js
cd /home/claude/build && node render_ns.js /tmp/$1.html $2
