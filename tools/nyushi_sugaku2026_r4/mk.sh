#!/bin/sh
# usage: mk.sh gakuryoku|sentaku out.pdf
set -e
cd /home/claude/sg && python3 build.py $1 /tmp/$1.html
cd /home/claude/build && node render.js /tmp/$1.html $2
