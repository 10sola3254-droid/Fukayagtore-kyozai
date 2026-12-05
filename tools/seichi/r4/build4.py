# -*- coding: utf-8 -*-
# 使い方: python3 build4.py s2026_1   → out/seichi-2026-1-sugaku-r4-kaisetsu.pdf と -tnNN.pdf
import sys, os, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kaisetsu4 import build
mod = importlib.import_module(sys.argv[1])
m = mod.META; y = m["year"]; k = 1 if "第1回" in m["kai"] else 2
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out"); os.makedirs(out, exist_ok=True)
base = f"seichi-{y}-{k}-sugaku-r4"
build(m, mod.DAIMON, f"{out}/{base}-kaisetsu.pdf")
if "--tn" in sys.argv:
    for i in range(len(mod.DAIMON)):
        build(m, mod.DAIMON, f"{out}/{base}-tn{i+1:02d}.pdf", only=i)
print("ok", base)
