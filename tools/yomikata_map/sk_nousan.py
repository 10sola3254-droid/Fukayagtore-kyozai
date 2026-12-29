# -*- coding: utf-8 -*-
"""東京農業大学第三高校 国語の読み方マップ。 python3 shk.py nousan 2026-1 out.pdf
根拠（E）・傍線（B）・題（theme）・解き方（how）は、くわしい解説のデータ（tools/nousan_kokugo/n年_回.py）をそのまま使う。"""
import importlib
import json
import os
import re
import sys
import types

import sk_common as C

HERE = os.path.dirname(os.path.abspath(__file__))
M = os.path.join(HERE, "..", "..", "public", "materials")
KEYS = ["2026-1", "2026-2", "2025-1", "2025-2", "2024-1", "2024-2", "2023-1"]
NAME = "東京農大三"
QRE = r"[問間][一1]"
QWORD = r"解答番号|マークしなさい|マークLなさい"      # 設問の決まり文句（本文の終わりを見つける）
KIND = C.kinds("16分", "15分", "10分")
KAN = {c: i for i, c in enumerate("一二三四五六七八九十", 1)}


def src(key):
    for suf in ("-r2", ""):
        p = os.path.join(M, "nousan-%s-kokugo-mondai%s.pdf" % (key, suf))
        if os.path.exists(p):
            return p


def label(key):
    y, k = key.split("-")
    return "%s年度 第%s回" % (y, k)


def load(key):
    sys.path.insert(0, os.path.join(HERE, "..", "nousan_kokugo"))
    kb = types.ModuleType("kobun")
    kb.kobun_pages = lambda *a, **k: None
    sys.modules["kobun"] = kb
    import api
    api.DAI.clear()
    api.QS.clear()
    name = "n" + key.replace("-", "_")
    sys.modules.pop(name, None)
    importlib.import_module(name)
    dj = json.load(open(src(key).replace(".pdf", ".daimon.json"), encoding="utf-8"))
    first = lambda p: p[0] if isinstance(p, tuple) else p
    base = first(api.DAI["一"]["pages"][0]) - dj["pages"].index(1)
    out = []
    for did, D in api.DAI.items():
        n = KAN[did]
        pages = [first(p) - base for p in D["pages"]]
        ok = pages and 0 <= pages[0] < len(dj["pages"]) and all(dj["pages"][p] == n for p in pages if p < len(dj["pages"]))
        pages = None            # 問題用紙PDFとページがずれる回がある → 大問のページ全部からさがす
        qs, memo = [], {}
        for q in api.QS:
            if q["dai"] != did:
                continue
            m = re.match(r"問([一二三四五六七八九十])", q["no"])
            if not m:
                continue
            qn = KAN[m.group(1)]
            for x in q["m"]:
                qs.append((qn, "bs" if x["k"] == "bou" else "hl", x["t"], (x["p"] - base) if x.get("p") and pages else None))
            t = "<b>%s</b>" % (q.get("theme") or re.sub(r"<[^>]+>", "", q["ask"]))
            if q.get("how"):
                t += "<br>" + q["how"]
            memo[qn] = t
        out.append(dict(n=n, kind=C.kind_of(D["title"]), title=D["title"], pages=pages, qs=qs, memo=memo))
    return out


def cover(key, dais):
    names = "・".join("大問%d %s" % (d["n"], d["kind"]) for d in dais)
    col = {"論説文": "2E7D32", "随筆": "2E7D32", "小説": "1565C0", "古文": "E65100", "漢文": "E65100"}
    mins = [16, 15, 10]
    times = [("大問%d %s" % (d["n"], d["kind"]), mins[i], col[d["kind"]], 1) for i, d in enumerate(dais)] + [("見直し", 45 - sum(mins[:len(dais)]), "CFD8DC", 0)]
    return C.cover(NAME, label(key), 45, times, names)
