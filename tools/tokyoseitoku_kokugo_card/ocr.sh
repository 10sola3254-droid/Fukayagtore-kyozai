#!/bin/sh
# 回したページを tesseract（縦書き）で読む。並列にすると止まるので1枚ずつ。
for y in "$@"; do mkdir -p y$y/ocr; for f in y$y/rot/p*.png; do b=$(basename $f .png); [ -s y$y/ocr/$b.hocr ] || tesseract $f y$y/ocr/$b -l jpn_vert hocr 2>/dev/null; done; done
echo done
