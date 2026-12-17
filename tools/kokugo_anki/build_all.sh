#!/bin/bash
# 全単元を作って public/materials/ に置き、軽くする。使い方: bash build_all.sh [01 02 ...]
set -e
cd "$(dirname "$0")"
OUT=/tmp/kokugo_anki_out; mkdir -p $OUT
IDS=${@:-$(python3 -c "from names import UNITS;print(' '.join(UNITS))")}
for n in $IDS; do
  f=$(python3 -c "from names import UNITS;print(UNITS['$n'][0])")
  python3 u$n.py $OUT/$f.pdf
  cp $OUT/$f.pdf ../../public/materials/$f.pdf
  python3 ../compress_pdfs.py ../../public/materials/$f.pdf || true
  echo "$n -> $f.pdf"
done
