# -*- coding: utf-8 -*-
# 使い方: python3 build5.py s2026_1   → out/seichi-2026-1-sugaku-r5-kaisetsu.pdf
import sys, os, importlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from kaisetsu5 import build
mod = importlib.import_module(sys.argv[1])
y, k = sys.argv[1][1:].split("_")
out = os.path.join(HERE, "out"); os.makedirs(out, exist_ok=True)
pdf = f"{out}/seichi-{y}-{k}-sugaku-r5-kaisetsu.pdf"
build(mod.META, mod.PAGES, pdf, keep_html=f"{out}/seichi-{y}-{k}-sugaku-r5-kaisetsu.html")
print("ok", pdf)
