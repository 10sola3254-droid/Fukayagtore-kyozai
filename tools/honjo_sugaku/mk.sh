#!/bin/sh
# usage: ./mk.sh h2026_1 out.pdf   （/home/claude/build に puppeteer-core・katex・@fontsource/biz-udpgothic）
set -e
D=$(cd $(dirname $0) && pwd)
cd $D && python3 -c "
import sys; sys.path.insert(0, '$D'); sys.path.insert(0, '$D/../nousan_sugaku')
import importlib, build
G = importlib.import_module('$1')
open('/tmp/$1.html', 'w').write(build.build(G.TITLE, G.PROBS, getattr(G, 'COVER', '')))
"
cp ../nousan_sugaku/render.js /home/claude/build/render_ns.js
cd /home/claude/build && node render_ns.js /tmp/$1.html $2
