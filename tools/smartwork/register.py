#!/usr/bin/env python3
"""定期試験対策の中2の各学校フォルダに「数学スマートワーク」を登録する（materials.json の古い登録は入れかえ）。
   テスト範囲は、その学校の「数学」のスタートに合わせる：4章（合同）から → Section 56〜、5章（二等辺三角形）から → 61〜。
   「数学（復習：前の範囲も出る）」に合同がある学校は、56〜60 を最後に「復習」として足す。"""
import json, os, re
from marks import TITLES, page_no
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../public")
P = os.path.join(ROOT, "materials.json")
d = json.load(open(P, encoding="utf-8"))
SUB = "/数学スマートワーク"
d = [x for x in d if not str(x.get("フォルダ", "")).endswith(SUB)]
schools = []
for x in d:
    if x["教科"] == "定期試験対策" and re.match("中2", x["フォルダ"]) and x["フォルダ"] not in schools: schools.append(x["フォルダ"])
rows = []
for f in schools:
    math = [x for x in d if x.get("フォルダ") == f and x["教科"] == "定期試験対策"]
    main = [x["細かい単元"] for x in math if x["単元"] == "数学"]
    rev = [x["細かい単元"] for x in math if x["単元"].startswith("数学（復習")]
    secs = [s for s in TITLES if int(s) >= (56 if any(re.match("4章", m) for m in main) else 61)]
    if "56" not in secs and any("合同の証明" in m for m in rev): secs += [s for s in TITLES if int(s) <= 60]
    print(f, secs[0], "〜", max(secs), len(secs), "復習あり" if secs[-1] == "60" else "")
    for s in secs:
        n = page_no(s); b = {"教科": "定期試験対策", "フォルダ": f + SUB, "単元": f"{s} {TITLES[s]}"}
        rows.append({**b, "細かい単元": f"問題（p.{n}〜{n+1}）", "URL": f"materials/smart2-{s}-mondai.pdf"})
        rows.append({**b, "細かい単元": "くわしい解説", "URL": f"materials/smart2-{s}-kaisetsu-r2.pdf"})
        rows.append({**b, "細かい単元": "やさしい解説", "URL": f"materials/smart2-{s}-yasashii.pdf"})
for r in rows: assert os.path.exists(os.path.join(ROOT, r["URL"])), r["URL"]
d += rows
with open(P, "w", encoding="utf-8") as o:
    o.write("[\n" + ",\n".join("  " + json.dumps(x, ensure_ascii=False) for x in d) + "\n]\n")
print("登録", len(rows))
