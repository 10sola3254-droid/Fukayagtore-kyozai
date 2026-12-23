#!/usr/bin/env python3
"""学校ワーク（数学・理科）の単元ごとの問題・くわしい解説・やさしい解説を「中2 ○○中/数学学校ワーク」に登録する（wk_*.py を全部読む。古い登録は入れかえ）。
   章をまとめたPDF（単元「数学（学校ワーク）」）は、そのまま残す。"""
import json, os, glob, importlib, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
ROOT = os.path.join(HERE, "../../public"); P = os.path.join(ROOT, "materials.json"); SUB = ("/数学学校ワーク", "/理科学校ワーク", "/地理学校ワーク", "/歴史学校ワーク")
d = [x for x in json.load(open(P, encoding="utf-8")) if not str(x.get("フォルダ", "")).endswith(SUB)]
rows = {}
for f in sorted(glob.glob(HERE + "/wk_*.py")):
    n = os.path.basename(f)[3:-3]; W = importlib.import_module("wk_" + n)
    for sc, only in W.SCHOOLS.items():
        assert any(x.get("フォルダ") == sc for x in d), sc
        for u in W.UNITS:
            if only and u[0] not in only: continue
            b = {"教科": "定期試験対策", "フォルダ": sc + f"/{getattr(W, 'KIND', getattr(W, 'SUBJ', '数学'))}学校ワーク", "単元": f"{u[0]} {u[1]}"}
            for t, k in ((f"問題（{u[4]}）", "mondai"), ("くわしい解説", "kaisetsu"), ("やさしい解説", "yasashii"))[:3 if getattr(W, "EASY", True) else 2]:
                r = {**b, "細かい単元": t, "URL": f"materials/work-{n}-{u[0]}-{k}.pdf"}
                assert os.path.exists(os.path.join(ROOT, r["URL"])), r["URL"]
                rows.setdefault((sc, getattr(W, "KIND", getattr(W, "SUBJ", "数学"))), []).append((tuple(map(int, u[0].split("-"))), r))
for sc in rows: rows[sc] = [r for _, r in sorted(rows[sc], key=lambda x: x[0])]; print(sc, len({r["単元"] for r in rows[sc]}), "単元")
d += [r for v in rows.values() for r in v]
with open(P, "w", encoding="utf-8") as o: o.write("[\n" + ",\n".join("  " + json.dumps(x, ensure_ascii=False) for x in d) + "\n]\n")
