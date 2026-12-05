# -*- coding: utf-8 -*-
# 使い方: python3 build3.py e2026_1 eigo   → out3/seichi-2026-1-eigo-r3-kaisetsu.pdf と -tnNN.pdf
import sys, importlib, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from up3 import prep, build_kaisetsu3, build_tokinaoshi3
name, code = sys.argv[1], sys.argv[2]
mod = importlib.import_module(name)
prep(name, mod)
y = mod.META["year"]; k = 1 if "第1回" in mod.META["kai"] else 2
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out3"); os.makedirs(out, exist_ok=True)
base = f"seichi-{y}-{k}-{code}-r3"
only = sys.argv[3] if len(sys.argv) > 3 else ""
if only != "tn":
    build_kaisetsu3(mod.META, mod.DAIMON, f"{out}/{base}-kaisetsu.pdf")
if only != "k":
    for i, d in enumerate(mod.DAIMON, 1):
        build_tokinaoshi3(mod.META, d, f"{out}/{base}-tn{i:02d}.pdf")
print("ok", base)
