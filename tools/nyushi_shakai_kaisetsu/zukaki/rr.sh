#!/bin/bash
# usage: rr.sh module [grid]  -> /tmp/w/<module>-N.png
cd /home/claude/shakai; Y=${Y:-2026}
GRID=$2 python3 -W ignore -c "import sys;sys.path.insert(0,'.');from core2 import build;import $1 as m;print(build($Y,m.PDF,m.QS,'/tmp/w/$1.pdf'))" 2>&1 | grep -v -i warn
python3 -W ignore -c "
import fitz;d=fitz.open('/tmp/w/$1.pdf')
for i,p in enumerate(d): p.get_pixmap(dpi=${DPI:-100}).save(f'/tmp/w/$1-{i}.png')
print(len(d))"
