# -*- coding: utf-8 -*-
# 使い方: python3 build.py k2026_1   → out/seichi-2026-1-kokugo-r4-kaisetsu.pdf と .html
import sys, os, importlib
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from parts import build
for name in sys.argv[1:]:
    m = importlib.import_module(name)
    y = m.META["year"]; k = 1 if "第1回" in m.META["kai"] else 2
    out = os.path.join(here, "out"); os.makedirs(out, exist_ok=True)
    base = f"{out}/seichi-{y}-{k}-kokugo-r4-kaisetsu"
    build(m.META, m.DAIMON, base + ".pdf", base + ".html")
    print("ok", base)
