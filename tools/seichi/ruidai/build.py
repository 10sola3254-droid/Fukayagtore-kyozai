# -*- coding: utf-8 -*-
# 使い方: python3 build.py m2026_1_01 [m2026_1_02 ...]  → out/seichi-2026-1-sugaku-ruidai-01.pdf
#   m=数学 e=英語 k=国語。モジュールに META と SEQ（形C）、あれば CHECK（sympy で答えの確かめ）
import sys, os, importlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from ruidai import build_c
SUBJ = {"m": "sugaku", "e": "eigo", "k": "kokugo"}
def check(mod):
    ck = getattr(mod, "CHECK", None)
    if not ck:
        return
    from sympy import sympify, simplify, symbols, sqrt, Rational
    for e, v in ck.items():
        d = simplify(sympify(e) - sympify(v))
        assert abs(float(d)) < 1e-9 if d.is_number else d == 0, f"答えがちがう: {e} = {simplify(sympify(e))}（データは {v}）"
for name in sys.argv[1:]:
    mod = importlib.import_module(name)
    check(mod)
    y, k, d = name[1:].split("_")
    out = os.path.join(HERE, "out"); os.makedirs(out, exist_ok=True)
    pdf = f"{out}/seichi-{y}-{k}-{SUBJ[name[0]]}-ruidai-{d}.pdf"
    if name[0] == "k":
        from kruidai import build_k
        build_k(mod.META, mod.SETS, pdf, keep_html=pdf.replace(".pdf", ".html"))
    else:
        build_c(mod.META, mod.SEQ, pdf, keep_html=pdf.replace(".pdf", ".html"))
    print("ok", pdf)
