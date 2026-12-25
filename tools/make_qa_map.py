#!/usr/bin/env python3
"""1冊の中の 問題 ⇔ 解説 の位置データ（.qa.json）を作る（先生の指示：2026-12-25 定期試験で問題⇔解説を切りかえ）。

Gトレ教材（数学・英語・理科）は、1冊のPDFに
    解説 → 確認問題 → 確認問題の解答・解説 → チェックテスト → チェックテストの解答・解説
が入っている。アプリの教材画面の［問題｜解説］は、この .qa.json を見て、
見ていた問題の番号 ⇔ その番号の解答・解説 へ飛ぶ（app.js setupInQa）。

使い方:
    python3 tools/make_qa_map.py                          # materials.json の 数学・英語・理科（Gトレ教材）すべて
    python3 tools/make_qa_map.py public/materials/x.pdf   # そのPDFだけ（理科は -A・-B・-C も）
    python3 tools/make_qa_map.py --check x.pdf out.png    # ページ画像に位置の線を引いて目で確かめる

できるもの（PDFと同じ名前）:
    xxx.qa.json = {
      "names": ["確認問題", "チェックテスト"],        # 組の名前（1番目・2番目…）
      "pages": ["", "", "q1", "a1", "a1", "q2", "a2"],  # 各ページ：""＝解説ページ、q1＝1番目の組の問題、a1＝その解答・解説
      "marks": [[ページ, 上からの位置, "q"/"a", 組, 番号, "①"], …]   # 番号0＝その組のはじめ
    }
問題と解答の組がないPDF（まとめだけ・北辰の解説など）には作らない（前の .qa.json は消す）。
PDFを差しかえたら作り直す。出力の ⚠ は目で確かめる。
"""
import json
import os
import re
import sys

import pymupdf
from pypdf import PdfReader

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PUB = os.path.join(ROOT, "public")
sys.path.insert(0, HERE)
from split_rika import classify as rika_classify  # noqa: E402

CIRC = "①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳"
GROUP_NAME = {"K": "確認問題", "T": "チェックテスト", "A": "A問題", "B": "B問題", "C": "C問題"}


def squash(s):
    return re.sub(r"\s+", "", s)


def page_kind(page, rika):
    """'e'（解説）・'q'＋組の字・'a'＋組の字・'?'（帯が読めない＝前のページの続き）"""
    k = band_kind(page)
    if rika is not None:   # 理科：A問題・B問題・C問題の帯（split_rika.py と同じ読み方）。解答は帯の「解答・解説」でも見分ける
        c = rika_classify(rika)
        if c != "m":
            return ("a" if c.endswith("ans") or k[0] == "a" else "q") + c[0]
    return k


def band_kind(page):
    h = page.rect.height
    blocks = sorted([b for b in page.get_text("blocks") if b[1] < h * 0.105 and b[4].strip()], key=lambda b: (b[1], b[0]))
    ts = [squash(b[4]) for b in blocks]
    for t in ts:
        if re.match(r"確認問題.{0,3}解答", t):
            return "aK"
        if re.match(r"チェックテスト.{0,3}解答", t):
            return "aT"
    for t in ts:
        if re.match(r"解答", t):
            return "a"
    low = [squash(b[4]) for b in page.get_text("blocks") if b[1] < h * 0.13 and b[4].strip()]
    if any(t.startswith("すすめかたSTEP1") for t in low):   # 確認問題のページ（帯が図で読めない前の形）
        return "qK"
    for t in ts:
        if re.match(r"確認問題", t):
            return "qK"
        if re.match(r"チェックテスト", t):
            return "qT"
    joined = "".join(ts)
    if "氏名" in joined and "得点" in joined:
        return "q"
    head = squash(" ".join(b[4] for b in sorted(page.get_text("blocks"), key=lambda b: (b[1], b[0]))[:4]))[:120]
    if re.search(r"[ABC]問題(解答|解説)|解答・解説", head):
        return "a"
    # 帯が図になっていて読めない前の形（数学 2章-15〜22・5章-1〜5）：帯のすぐ下の字で見分ける
    if any(t.startswith("解き直しのしかた") for t in low):
        return "aK"
    if any(t.startswith("チェックテスト") for t in low):
        return "qT"
    if any(t == "問題" for t in ts):
        return "a"
    for t in ts:
        if re.match(r"解説|本日の学習|例題", t) or re.search(r"^\d*(まとめ|補強|応用)", t):
            return "e"
    return "?"


def labels(page):
    """そのページの問題番号の候補 {型: [(y, x, 字の大きさ, 番号, 字)]}。型 M＝①、E＝問1、R＝大問の数字、P＝(1)"""
    w, h = page.rect.width, page.rect.height
    out = {"M": [], "E": [], "R": [], "P": []}
    for b in page.get_text("dict")["blocks"]:
        for ln in b.get("lines", []):
            t = "".join(s["text"] for s in ln["spans"]).strip()
            if not t:
                continue
            size = max(s["size"] for s in ln["spans"])
            x, y = ln["bbox"][0] / w, ln["bbox"][1] / h
            if y < 0.06 or size < 9.4:
                continue
            col = x < 0.12 or 0.45 < x < 0.56   # 左はし、または右の段の左はし
            m = re.match(r"^([①-⑳])", t)
            if m and (size >= 11.5 or x < 0.09):
                out["M"].append((y, x, size, CIRC.index(m.group(1)) + 1, m.group(1)))
                continue
            m = re.match(r"^問\s*(\d{1,2})(?!\d)", t)
            if m and size >= 10.4 and x < 0.2:
                out["E"].append((y, x, size, int(m.group(1)), "問" + m.group(1)))
                continue
            m = re.match(r"^(\d{1,2})([\s　]|$)", t)
            if m and size >= 9.9 and col:
                out["R"].append((y, x, size, int(m.group(1)), "大問" + m.group(1)))
                continue
            m = re.match(r"^[（(](\d{1,2})[)）]", t)
            if m and size >= 10.4 and x < 0.1:
                out["P"].append((y, x, size, int(m.group(1)), "(" + m.group(1) + ")"))
    return out


def chain(pages, lab, typ):
    """番号が 1, 2, 3… と順にならぶものだけ拾う → [(ページ, y, 番号, 字)]"""
    ref = None
    for n in pages:
        for c in sorted(lab[n][typ], key=lambda c: (round(c[0], 2), c[1])):
            if c[3] == 1:
                ref = c
                break
        if ref:
            break
    if not ref:
        return []
    last, out = 0, []
    for n in pages:
        cands = [c for c in lab[n][typ] if abs(c[2] - ref[2]) <= 0.7]
        best = None
        for key in (lambda c: (round(c[0], 2), c[1]), lambda c: (c[1] >= 0.45, c[0])):   # 横にならぶ／左の段から
            seq, l = [], last
            for c in sorted(cands, key=key):
                if c[3] == l + 1:
                    seq.append(c)
                    l += 1
            if best is None or len(seq) > len(best[0]):
                best = (seq, l)
        out += [(n, c[0], c[3], c[4]) for c in best[0]]
        last = best[1]
    return out


def build(path):
    doc = pymupdf.open(path)
    is_rika = bool(re.match(r"rika-", os.path.basename(path)))
    reader = PdfReader(path) if is_rika else None
    kinds = [page_kind(p, reader.pages[i] if reader else None) for i, p in enumerate(doc)]
    # 帯が読めないページは、前のページの続き
    prev = "e"
    for i, k in enumerate(kinds):
        if k == "?":
            kinds[i] = prev
        prev = kinds[i]
    # 問題のページのかたまり → 解答のページのかたまり で1組
    groups = []   # {letter, q:[ページ], a:[ページ]}
    cur = None
    for i, k in enumerate(kinds):
        n = i + 1
        if k[0] == "q":
            if cur is None or cur["a"] or (k[1:] and cur["letter"] and k[1:] != cur["letter"]):
                cur = {"letter": k[1:], "q": [], "a": []}
                groups.append(cur)
            cur["q"].append(n)
        elif k[0] == "a":
            if cur is not None and (not k[1:] or not cur["letter"] or k[1:] == cur["letter"]):
                cur["a"].append(n)
        # 'e' は組に入れない（問題のあいだにはさまる解説ページ）
    groups = [g for g in groups if g["q"] and g["a"]]
    if not groups:
        return None, "".join(k[0] for k in kinds)
    pages = [""] * len(kinds)
    names, marks, warn = [], [], []
    used = {}
    for gi, g in enumerate(groups, 1):
        suffix = re.search(r"-([ABC])\.pdf$", path)   # 理科の A問題・B問題・C問題 に分けたPDF
        nm = GROUP_NAME.get(g["letter"] or (suffix.group(1) if suffix else ""), "問題")
        used[nm] = used.get(nm, 0) + 1
        names.append(nm if used[nm] == 1 else nm + "（" + str(used[nm]) + "）")
        for n in g["q"]:
            pages[n - 1] = "q" + str(gi)
        for n in g["a"]:
            pages[n - 1] = "a" + str(gi)
        lab = {n: labels(doc[n - 1]) for n in g["q"] + g["a"]}
        best, best_common, best_ch = None, set(), None
        for typ in ("M", "E", "R", "P"):
            if typ == "P" and best_common:
                break   # (1)(2)… は、ほかの番号がないときだけ
            ch = {side: chain(g[side], lab, typ) for side in ("q", "a")}
            common = {c[2] for c in ch["q"]} & {c[2] for c in ch["a"]}
            if len(common) > len(best_common):
                best, best_common, best_ch = typ, common, ch
        for side in ("q", "a"):
            marks.append([g[side][0], 0, side, gi, 0, ""])
            for n, y, no, lb in (best_ch[side] if best_ch else []):
                if no in best_common:
                    marks.append([n, round(max(0, y - 0.012), 4), side, gi, no, lb])
        if not best_common:
            warn.append(names[-1] + "：番号が読めない（ページだけ合わせる）")
    if len(names) >= 2 and names[0] == "問題":
        names = ["問題（" + str(i + 1) + "）" for i in range(len(names))]
    return {"names": names, "pages": pages, "marks": marks}, "".join(k[0] for k in kinds) + ("　⚠ " + " / ".join(warn) if warn else "")


def targets():
    mats = json.load(open(os.path.join(PUB, "materials.json"), encoding="utf-8"))
    urls = []
    for x in mats:
        u = x.get("URL", "")
        if not (u.startswith("materials/") and u.endswith(".pdf")):
            continue
        sub, folder, unit = x.get("教科", ""), x.get("フォルダ", ""), x.get("単元", "")
        ok = sub in ("数学", "英語", "理科")
        if sub == "定期試験対策" and "/" not in folder and re.sub("（.*", "", unit) in ("数学", "英語", "理科") \
                and not re.search("学校ワーク|本文|冬休み", unit):
            ok = True
        if ok and u not in urls:
            urls.append(u)
    return [os.path.join(PUB, u) for u in urls]


def with_sets(path):
    """理科の まとめ／A／B／C に分けたPDFも（"of" で問題・解説を別のPDFにしてあるものは、そちらのしくみで切りかわるので作らない）"""
    out = [path]
    sj = path[:-4] + ".sets.json"
    if os.path.exists(sj):
        sets = json.load(open(sj, encoding="utf-8")).get("sets", [])
        ofs = {s.get("of") for s in sets if s.get("of")}
        for s in sets:
            if s.get("of") or s["key"] in ofs:
                continue
            f = os.path.join(os.path.dirname(path), s["file"])
            if os.path.exists(f):
                out.append(f)
    return out


def check(path, out_png):
    mp = json.load(open(path[:-4] + ".qa.json", encoding="utf-8"))
    doc = pymupdf.open(path)
    pix = []
    for i, page in enumerate(doc):
        for m in mp["marks"]:
            if m[0] != i + 1:
                continue
            y = m[1] * page.rect.height
            col = (0.9, 0.1, 0.1) if m[2] == "q" else (0.1, 0.3, 0.9)
            page.draw_line((0, y), (page.rect.width, y), color=col, width=1.5)
            page.insert_text((4, y + 10), "%s%d-%d %s" % (m[2], m[3], m[4], mp["pages"][i]), fontsize=9, color=col)
        pix.append(page.get_pixmap(dpi=45))
    w = sum(p.width for p in pix)
    h = max(p.height for p in pix)
    sheet = pymupdf.Pixmap(pymupdf.csRGB, pymupdf.IRect(0, 0, w, h), False)
    sheet.clear_with(255)
    x = 0
    for p in pix:
        p.set_origin(x, 0)
        sheet.copy(p, p.irect)
        x += p.width
    sheet.save(out_png)
    print(out_png)


def main(args):
    if args and args[0] == "--check":
        check(args[1], args[2])
        return
    files = []
    for p in (args or targets()):
        files += with_sets(p)
    made = skipped = 0
    for f in files:
        if not os.path.exists(f):
            print("  × ない:", f)
            continue
        mp, note = build(f)
        out = f[:-4] + ".qa.json"
        if not mp:
            skipped += 1
            if os.path.exists(out):
                os.remove(out)
            print("  － %-46s %s（問題と解答の組なし）" % (os.path.basename(f), note))
            continue
        json.dump(mp, open(out, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
        made += 1
        nums = sum(1 for m in mp["marks"] if m[4])
        print("  ○ %-46s %s　%s　番号%d" % (os.path.basename(f), note, "・".join(mp["names"]), nums))
    print("作った: %d　作らない: %d" % (made, skipped))


if __name__ == "__main__":
    main(sys.argv[1:])
