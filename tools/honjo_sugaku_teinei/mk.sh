#!/bin/sh
# usage: ./mk.sh y2026_1 out.pdf   （/home/claude/build に puppeteer-core・katex・@fontsource/biz-udpgothic）
set -e
D=$(cd $(dirname $0) && pwd)
case "$2" in /*) O=$2;; *) O=$(pwd)/$2;; esac
cd $D && python3 -c "
import sys; sys.path.insert(0, '$D')
import importlib, importlib.util, bl
sp = importlib.util.spec_from_file_location('tbuild', '$D/../nousan_sugaku_teinei/build.py'); build = importlib.util.module_from_spec(sp); sp.loader.exec_module(build)
G = importlib.import_module('$1')
h = build.build(G.TITLE, G.PROBS, getattr(G, 'COVER', '')).replace('</style>', bl.CSS + '</style>', 1).replace('pi>1 &&', 'pi>0 &&').replace('′', chr(39))
open('/tmp/$1.html', 'w').write(h)
"
cp ../nousan_sugaku/render.js /home/claude/build/render_ns.js
cd /home/claude/build && node render_ns.js /tmp/$1.html $O
