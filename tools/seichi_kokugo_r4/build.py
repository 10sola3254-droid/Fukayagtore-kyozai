# -*- coding: utf-8 -*-
# 使い方: python3 build.py k2026_1 [k2026_2 ...]  → out/seichi-年-回-kokugo-r4-kaisetsu.pdf と .html
# 1小問が1ページに入りきらないときは、自動で「選択肢を確かめる」の前で改ページする（2ページ構成）。
import sys, os, re, importlib, copy
import pymupdf as fitz
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from parts import build

def overflow_qs(pdf):
    d = fitz.open(pdf); bad = set(); cur = None
    for i, p in enumerate(d):
        spans = [s for b in p.get_text("dict")["blocks"] for l in b.get("lines", []) for s in l["spans"] if s["text"].strip()]
        body = [s for s in spans if 30 < s["bbox"][1] < 790 and s["size"] > 9.5]
        if i > 0 and body and cur is not None:
            y0 = min(s["bbox"][1] for s in body)
            band = [s for s in body if s["bbox"][1] < y0 + 10]
            ok = any(s["size"] >= 14.4 and s["text"].strip()[:1] in "問一二三四五" for s in band) or any(s["text"].strip().startswith("確認問題") or s["text"].strip()[:2] in ("一　","二　","三　","四　","五　") for s in band)
            if not ok: bad.add(cur)
        for s in spans:
            m = re.search(r"§Q(\d+)§", s["text"])
            if m: cur = int(m.group(1))
    return bad

for name in sys.argv[1:]:
    m = importlib.import_module(name)
    y = m.META["year"]; k = 1 if "第1回" in m.META["kai"] else 2
    out = os.path.join(here, "out"); os.makedirs(out, exist_ok=True)
    base = f"{out}/seichi-{y}-{k}-kokugo-r4-kaisetsu"
    splits = set()
    for it in range(4):
        build(m.META, copy.deepcopy(m.DAIMON), base + ".pdf", base + ".html", splits)
        bad = overflow_qs(base + ".pdf") - splits
        if not bad: break
        splits |= bad
    print("ok", base, "2ページにした小問:", sorted(splits), "残り:", sorted(bad))
