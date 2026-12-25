# -*- coding: utf-8 -*-
"""materials.json に、本文チェッカー（タブレット）と本文 問題プリントを登録する。
本文読みとりガイドがある学校・単元すべてに、ガイドのすぐ下へ2行ずつ足す（何回動かしても同じ結果）。
その前に、Part ごとに分けたもの（U5-1・U5-2 …のガイド・チェッカー・プリント）を入れる（2026-12-25 先生の指示）。"""
import json, os, re
import model, parts
HERE = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(HERE, "..", "..", "public", "materials.json")
CHK = " 本文チェッカー（タブレットで1問ずつ）"
PRN = " 本文 問題プリント（解答・解説つき）"
lines = open(F, encoding="utf-8").read().split("\n")
lines = [l for l in lines if not (re.search(r"drill/eigo\.html\?set=(nh|hwg)\d", l) or re.search(r"english-honbun-[^\"]*(-mondai|-u\d+-\d+-sp)\.pdf", l))]
info = {}
for k in model.KEYS:
    D = model.load(k)
    info["materials/english-honbun-%s-sp.pdf" % k] = (D["full"], D["id"], k, [(c, parts.part_title(D, P, c)) for P, c in parts.codes(D)])
out, n = [], 0
for l in lines:
    m = re.search(r'"URL": "(materials/english-honbun-[^"]+-sp\.pdf)"', l)
    if m and m.group(1) in info:
        full, sid, k, ps = info[m.group(1)]
        x = json.loads(l.strip().rstrip(","))
        for c, t in ps:
            for name, url in ((t + " 本文読みとりガイド", "materials/english-honbun-%s-%d-sp.pdf" % (k, c)), (t + CHK, "drill/eigo.html?set=%s&p=%d" % (sid, c)),
                              (t + PRN, "materials/english-honbun-%s-%d-mondai.pdf" % (k, c))):
                y = dict(x); y["細かい単元"] = name; y["URL"] = url
                out.append("  " + json.dumps(y, ensure_ascii=False) + ",")
                n += 1
    out.append(l)
    if m and m.group(1) in info:
        for name, url in ((full + CHK, "drill/eigo.html?set=" + sid), (full + PRN, "materials/english-honbun-%s-mondai.pdf" % k)):
            y = dict(x); y["細かい単元"] = name; y["URL"] = url
            out.append("  " + json.dumps(y, ensure_ascii=False) + ",")
            n += 1
open(F, "w", encoding="utf-8").write("\n".join(out))
json.load(open(F, encoding="utf-8"))
print("登録", n, "行")
