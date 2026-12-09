#!/usr/bin/env python3
"""図を大きくして組み直した教材に、○×チェック用 .json の位置を移す（2026-12-09）

relayout.py が出す .layout.json（元の位置 → 新しい位置の対応）を使い、
元の .json の表のマス・解説の範囲・チェックテストの枠を、新しいページ・高さに移す。
ページをまたぐ範囲は、ページごとに分ける。

  python3 tools/enlarge_figs/move_quiz_json.py 元.pdf 元.json 新.pdf 新.layout.json 新.json
"""
import json, sys
import pymupdf as fitz


def main(src_pdf, src_json, dst_pdf, lay_json, dst_json):
    old = fitz.open(src_pdf)
    new = fitz.open(dst_pdf)
    lay = json.load(open(lay_json))
    j = json.load(open(src_json, encoding="utf-8"))

    def segs(pno):
        return [s for s in lay if s[0] == pno]

    def point(pno, y):
        """元のページ pno の高さ y（pt）→ (新しいページ, y)"""
        ss = segs(pno)
        if not ss:
            return None
        for a, z, np_, dy, h in ((s[1], s[2], s[3], s[4], s[5]) for s in ss):
            if a - 0.01 <= y <= z + 0.01:
                return np_, dy + (y - a) * (h / (z - a) if z > a else 1)
        # すき間（捨てた余白・帯の外）：いちばん近い区切りへ
        best = min(ss, key=lambda s: min(abs(y - s[1]), abs(y - s[2])))
        if y < best[1]:
            return best[3], best[4]
        return best[3], best[4] + best[5]

    def rect(pno, f):
        """割合の rect → [(新しいページ, 割合の rect)]（ページをまたぐときは分ける）"""
        W, H = old[pno - 1].rect.width, old[pno - 1].rect.height
        y0, y1 = f["y"] * H, (f["y"] + f["h"]) * H
        p0, y0n = point(pno, y0)
        p1, y1n = point(pno, y1)
        out = []
        for p in range(p0, p1 + 1):
            NH = new[p - 1].rect.height
            mine = [s for s in lay if s[3] == p]
            top = min(s[4] for s in mine) if mine else 60
            bot = max(s[4] + s[5] for s in mine) if mine else NH - 50
            a = y0n if p == p0 else top
            z = y1n if p == p1 else bot
            if z - a < 4:
                continue
            out.append((p, dict(f, y=round(a / NH, 4), h=round((z - a) / NH, 4))))
        return out

    res = dict(j)
    qp = j["pages"]["quiz"]
    cells = []
    newq = None
    for c in j.get("cells", []):
        r = rect(qp, c)
        if r:
            newq = newq or r[0][0]
            cells.append(r[0][1])
    res["cells"] = cells
    pages = dict(j["pages"])
    if newq:
        pages["quiz"] = newq
    if "explain" in j:
        ex = []
        for e in j["explain"]:
            ar = rect(e["page"], e["area"])
            hd = rect(e["page"], e["heading"])
            for k, (p, a) in enumerate(ar):
                d = dict(e, page=p, area=a)
                d["heading"] = hd[0][1] if (k == 0 and hd and hd[0][0] == p) else dict(a, h=min(a["h"], 0.03))
                ex.append(d)
        res["explain"] = ex
        pages["explain"] = sorted({e["page"] for e in ex})
    if "test" in j:
        ts = []
        for t in j["test"]:
            for p, r in rect(t["page"], t["rect"]):
                ts.append(dict(t, page=p, rect=r))
        res["test"] = ts
        if ts:
            pages["test"] = min(t["page"] for t in ts)
    res["pages"] = pages
    with open(dst_json, "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(*sys.argv[1:6])
