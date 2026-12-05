# -*- coding: utf-8 -*-
# 使い方: python3 build.py e2026_1 eigo
import sys, importlib, os
sys.path.insert(0, os.path.dirname(__file__))
from seigen import build_kaisetsu, build_tokinaoshi

mod = importlib.import_module(sys.argv[1])
code = sys.argv[2]                     # eigo / sugaku / kokugo
suf = sys.argv[3] if len(sys.argv) > 3 else ""
try:
    ss = importlib.import_module("ss_" + sys.argv[1]).SS
    for d in mod.DAIMON:
        for q in d["qs"]:
            if (d["id"], q["no"]) in ss: q["ss"] = ss[(d["id"], q["no"])]
except ModuleNotFoundError:
    pass
y = mod.META["year"]; k = 1 if "第1回" in mod.META["kai"] else 2
out = os.path.join(os.path.dirname(__file__), "out"); os.makedirs(out, exist_ok=True)
base = f"seichi-{y}-{k}-{code}{suf}"
build_kaisetsu(mod.META, mod.DAIMON, f"{out}/{base}-kaisetsu.pdf")
for i, d in enumerate(mod.DAIMON, 1):
    build_tokinaoshi(mod.META, d, f"{out}/{base}-tn{i:02d}.pdf")
print("ok", base)
