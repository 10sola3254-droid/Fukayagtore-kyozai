# ページあふれ検出：ページの最初の文字が見出し（14pt以上）でなければ、前の問題のはみ出し
import sys, pymupdf as fitz
for f in sys.argv[1:]:
    d = fitz.open(f); bad = []
    for i, p in enumerate(d):
        if i == 0: continue
        spans = [s for b in p.get_text("dict")["blocks"] for l in b.get("lines", []) for s in l["spans"] if s["text"].strip() and 30 < s["bbox"][1] < 790 and s["size"] > 9.5]
        if not spans: bad.append((i+1, "EMPTY")); continue
        y0 = min(s["bbox"][1] for s in spans)
        band = [s for s in spans if s["bbox"][1] < y0 + 10]
        ok = any((s["size"] >= 14.5 and (s["text"].strip()[:1] in "問一二三四五" or "確認問題" in s["text"])) for s in band) \
             or any(s["text"].strip().startswith("確認問題") or s["text"].strip()[:2] in ("一　","二　","三　","四　","五　") for s in band)
        if not ok:
            prev = [s["text"] for b in d[i-1].get_text("dict")["blocks"] for l in b.get("lines", []) for s in l["spans"] if s["size"] >= 14.5]
            bad.append((i+1, band[0]["text"][:12], (prev[0][:22] if prev else "")))
    print(f.split("/")[-1], d.page_count, "pages; overflow:", bad)
