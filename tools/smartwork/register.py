#!/usr/bin/env python3
"""定期試験対策の中2（SMART_SET=1 のときは中1）の各学校フォルダに「数学スマートワーク」を登録する（materials.json の古い登録は入れかえ）。
   テスト範囲は、その学校の「数学」のスタートに合わせる：4章（合同）から → Section 56〜、5章（二等辺三角形）から → 61〜。
   「数学（復習：前の範囲も出る）」に合同がある学校は、56〜60 を最後に「復習」として足す。
   中1（Section 64〜102）：5章-1（直線と角）から → 64〜、5章-6（図形の移動）から → 66〜（64・65 をのぞく）、
   5章-9（基本の作図）から → 66〜77 と 81〜（64・65 と、移動の 78〜80 をのぞく）。"""
import json, os, re
from marks import TITLES, page_no, SET, PRE, rev2
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../public")
P = os.path.join(ROOT, "materials.json")
d = json.load(open(P, encoding="utf-8"))
SUB = "/数学スマートワーク"
d = [x for x in d if not (str(x.get("フォルダ", "")).endswith(SUB) and str(x.get("フォルダ", "")).startswith("中" + SET))]
schools = []
for x in d:
    if x["教科"] == "定期試験対策" and re.match("中" + SET, x.get("フォルダ", "")) and "/" not in x["フォルダ"] and x["フォルダ"] not in schools: schools.append(x["フォルダ"])
rows = []
for f in schools:
    math = [x for x in d if x.get("フォルダ") == f and x["教科"] == "定期試験対策"]
    main = [x["細かい単元"] for x in math if x["単元"] == "数学"]
    rev = [x["細かい単元"] for x in math if x["単元"].startswith("数学（復習")]
    if SET == "1":
        m0 = re.match(r"5章-(\d+)", main[0] if main else ""); n0 = int(m0[1]) if m0 else 1      # 数学のいちばん最初の教材
        skip = set() if n0 <= 5 else ({64, 65} if n0 <= 8 else {64, 65, 78, 79, 80})
        secs = [s for s in TITLES if int(s) not in skip]
    else:
        secs = [s for s in TITLES if int(s) >= (56 if any(re.match("4章", m) for m in main) else 61)]
        if "56" not in secs and any("合同の証明" in m for m in rev): secs += [s for s in TITLES if int(s) <= 60]
    print(f, secs[0], "〜", max(secs, key=int), len(secs), "復習あり" if secs[-1] == "60" else "")
    for s in secs:
        n = page_no(s); b = {"教科": "定期試験対策", "フォルダ": f + SUB, "単元": f"{s} {TITLES[s]}"}
        rows.append({**b, "細かい単元": f"問題（p.{n}〜{n+1}）", "URL": f"materials/{PRE}-{s}-mondai.pdf"})
        rows.append({**b, "細かい単元": "くわしい解説", "URL": f"materials/{PRE}-{s}-kaisetsu{rev2(s) if SET == '2' else '-r2'}.pdf"})
        rows.append({**b, "細かい単元": "やさしい解説", "URL": f"materials/{PRE}-{s}-yasashii{rev2(s) if SET == '2' else '-r3'}.pdf"})
for r in rows: assert os.path.exists(os.path.join(ROOT, r["URL"])), r["URL"]
d += rows
with open(P, "w", encoding="utf-8") as o:
    o.write("[\n" + ",\n".join("  " + json.dumps(x, ensure_ascii=False) for x in d) + "\n]\n")
print("登録", len(rows))
