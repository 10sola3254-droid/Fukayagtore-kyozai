# -*- coding: utf-8 -*-
# 使い方: python3 build.py s2026_1_iv  → out/seichi-2026-1-sugaku-ruidai-iv.pdf（形B：本番の最新解説→類題→類題の答え）
import sys, os, importlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from ruidai import build_c
mod = importlib.import_module(sys.argv[1])
y, k, d = sys.argv[1][1:].split("_")
out = os.path.join(HERE, "out"); os.makedirs(out, exist_ok=True)
pdf = f"{out}/seichi-{y}-{k}-sugaku-ruidai-{d}.pdf"
build_c(mod.META, mod.SEQ, pdf, keep_html=pdf.replace(".pdf", ".html"))
print("ok", pdf)
