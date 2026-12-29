# -*- coding: utf-8 -*-
"""英語の読み方マップ（横書き）。 python3 eigo.py 2026g out.pdf"""
import sys
import pymupdf
from ym import *

STEP = rgb("D84315")          # 読む順番の丸
SIDE, GAP = 146, 6


def region(M, S, n, i0, i1):
    """問題用紙の上に、読む順番の番号と、その範囲の線。"""
    ls = M.lines(i0, i1)
    if not ls:
        return
    y0, y1 = min(r.y0 for r in ls), max(r.y1 for r in ls)
    x = M.area.x0 + 4.5

    def draw():
        S.line((x, y0 - 1), (x, y1 + 1), color=STEP, width=2.2)
        S.badge(x + 4.5, y0 + 5, n, STEP, r=7.2)
    M.over.append(draw)


def eigo_page(S, src, c, pageno):
    pi = c["pno"]
    S.new()
    S.header("英語", c["title"], c.get("time"), c.get("sub"))
    st, rs = src.chars(pi)
    ispn = [ch.isdigit() and r.y0 > 760 and abs((r.x0 + r.x1) / 2 - 297.6) < 16 for ch, r in zip(st, rs)]
    pnr = [r for r, f in zip(rs, ispn) if f]                  # 下のまん中のページ番号（貼る範囲に入ったら白でかくす）
    body = [r for r, f in zip(rs, ispn) if not f]
    cy0 = min(r.y0 for r in body) - 9
    cy1 = min(max(r.y1 for r in body) + 7, 803)
    clip = pymupdf.Rect(25, cy0, 531, cy1)
    if c.get("clip"):                                         # スキャンの問題用紙（私立）：貼る範囲をデータで決める
        clip = pymupdf.Rect(c["clip"])
        cy1, pnr = clip.y1, []
        body = [r for r in rs if r.y1 <= clip.y1 + 2] or body
    px0, py0 = 8 + SIDE + GAP, 40
    s = min((S.W - px0 - 6) / clip.width, (S.H - py0 - 22) / clip.height)
    M = Map(S, src, pi, clip, px0, py0, s)
    M.mask = [(r.x0 - 36, r.y0 - 3, r.x1 + 36, r.y1 + 3) for r in pnr if r.y0 < cy1]

    def sp(ph):
        """('#', i0, i1)＝文字の番号そのまま／それ以外＝言葉でさがす。"""
        if not isinstance(ph, (tuple, list)):
            ph = (ph,)
        if ph and ph[0] == "#":
            return ph[1], ph[2]
        return src.span(pi, *ph)

    # ---- 本文：黄色（じっくり）／ふつう（たしかめ）／うすい（とばす）----
    b0, b1 = sp(c["body"]) if c.get("body") else (0, 0)
    state = [0] * len(st)                                     # 1=黄 2=ふつう
    starts = []                                               # (最初の行の四角, [問])
    for qs, *ph in c.get("read", []):
        i0, i1 = sp(ph)
        ls = M.yellow(i0, i1)
        for i in range(i0, i1):
            state[i] = 1
        qs = qs if isinstance(qs, tuple) else (qs,)
        starts.append((ls, qs))
    for ph in c.get("keep", []):
        i0, i1 = sp(ph)
        for i in range(i0, i1):
            state[i] = state[i] or 2
    for ph in c.get("nofade", []):                            # 場面の間の〔注〕・設問：そのまま（本文の字数にも入れない）
        i0, i1 = sp(ph)
        for i in range(i0, i1):
            state[i] = state[i] or 3
    i = b0
    while i < b1:
        if state[i]:
            i += 1
            continue
        j = i
        while j < b1 and not state[j]:
            j += 1
        M.veil(i, j)
        i = j
    ny = sum(1 for i in range(b0, b1) if state[i] == 1)
    nk = sum(1 for i in range(b0, b1) if state[i] == 2)
    nall = max(1, b1 - b0 - sum(1 for i in range(b0, b1) if state[i] == 3))

    # 黄色の所に、問の札と色の下線
    used = {}
    for ls, qs in starts:
        def draw(ls=ls, qs=qs):
            for k, q in enumerate(qs):
                col = qc(q)
                for r in ls:
                    yy = r.y1 + 0.8 + k * 1.7
                    S.line((r.x0, yy), (r.x1, yy), color=col, width=1.3)
            r = ls[0]
            key = round(r.y0)
            S.pg.draw_polyline([(r.x0 - 1.4, r.y0 - 3.4), (r.x0 + 3.0, r.y0 - 3.4), (r.x0 + 0.8, r.y0 + 0.3), (r.x0 - 1.4, r.y0 - 3.4)],
                               color=qc(qs[0]), fill=qc(qs[0]), width=0.3)
            for q in reversed(qs):                              # 札は、その行の左の余白にならべる
                if (key, q) in used:
                    continue
                used[(key, q)] = 1
                w = S.chip(M.X(c.get("mx", 75)) - 3 - used.get(key, 0), r.y0 + 1.0, c.get("qfmt", "問%d") % q, qc(q), size=6.4, padx=2.3, anchor="r")
                used[key] = used.get(key, 0) + w + 1.2
        M.over.append(draw)

    for ph in c.get("ring", []):
        i0, i1 = sp(ph)
        M.ring(i0, i1)

    # 設問の「問 N」に色の枠
    import re as _re
    qpos = {}
    qmid = []
    labs = []
    if c.get("qlab") is not None:                             # [(問, i0, i1)]：データで決めた設問の番号
        labs = [(x[0], x[1], False) if len(x) == 2 else (x[0], rs[x[1]] | rs[x[2] - 1], False) for x in c["qlab"]]
    else:
        for m in _re.finditer(r"問([1-9１-９])", st):
            r = rs[m.start()]
            mid = b1 and m.start() < b1 and state[m.start()] == 3
            if r.x0 < 84 and (mid or r.y0 > (rs[b1 - 1].y1 if b1 else 0)) and not (c.get("lead") and m.start() < sp(c["lead"])[1]):
                labs.append((int(m.group(1).translate(str.maketrans("１２３４５６７８９", "123456789"))), r | rs[m.start() + 1], mid))
    for q, r, mid in labs:
        if True:
            rr = M.R(r, 2)
            qpos[q] = rr
            if mid:
                qmid.append(rr)
            M.over.append(lambda rr=rr, q=q: S.rect(rr, color=qc(q), fill=qc(q), width=1.2, radius=0.25, op=0.16))

    # 読む順番の番号（問題用紙の上）
    order = c.get("order", ["lead", "notes", "qs", "body"])
    spans = {}
    if c.get("lead"):
        spans["lead"] = sp(c["lead"])
    if b1:
        spans["body"] = (b0, b1)
    if c.get("notes"):
        spans["notes"] = sp(c["notes"])
    if qpos:
        tail = [v for v in qpos.values() if v not in qmid] or list(qpos.values())
        qy0 = min(v.y0 for v in tail)
    order = [k for k in order if k in spans or (k == "qs" and (qpos or c.get("hints")))]
    for n, k in enumerate(order, 1):
        if k == "qs":
            if not qpos:
                continue
            x = M.area.x0 + 4.5
            y1 = M.Y(max(r.y1 for r in body))
            M.over.append(lambda x=x, n=n, y1=y1: (S.line((x, qy0 - 1), (x, y1), color=STEP, width=2.2), S.badge(x + 4.5, qy0 + 5, n, STEP, r=7.2)))
            for rr in qmid:                                     # 場面の間にある設問
                M.over.append(lambda rr=rr, x=x, n=n: (S.rect((x - 2, rr.y0 - 3, x + 2, rr.y1 + 3), fill=WHITE), S.badge(x + 4.5, (rr.y0 + rr.y1) / 2, n, STEP, r=7.2)))
        else:
            region(M, S, n, *spans[k])
    M.paste()

    # ---- 左：手順カード ----
    x, y, w = 8, 40, SIDE
    cards = {"lead": (c.get("lead_title", "まず 日本語の説明"), c.get("lead_t", "")),
             "notes": (c.get("notes_title", "〔注〕の日本語"), c.get("notes_t", "")),
             "qs": (c.get("qs_title", "設問を先に見る"), c.get("qs_t", "")),
             "body": ("本文は色の所だけ", c.get("body_t", ""))}
    for n, k in enumerate(order, 1):
        ti, h = cards[k]
        rows = [(c.get("qfmt", "問%d") % q, qc(q), t) for q, t in c["hints"]] if k == "qs" else None
        y = S.card(x, y, w, n, ti, h, STEP, rows=rows)
    # 色の見方
    y0 = y
    yy = y + 6
    S.t(x + 6, yy + 8, "色の見方", 8.6, NAVY)
    yy += 14
    leg = [("y", "黄色", "じっくり読む（答えはここ）")]
    if nk:
        leg.append(("k", "ふつうの字", c.get("keep_t", "ほかの選択肢のたしかめ")))
    if b1:
        leg.append(("s", "うすい字", "とばしてOK"))
    for kind, a, b in leg:
        if kind == "y":
            S.rect((x + 6, yy, x + 34, yy + 9), fill=rgb("FFF6B3"))
            S.t(x + 8, yy + 7.6, "abc", 7.5, INK, bold=False)
        elif kind == "k":
            S.t(x + 8, yy + 7.6, "abc", 7.5, INK, bold=False)
        else:
            S.t(x + 8, yy + 7.6, "abc", 7.5, rgb("C4C4C4"), bold=False)
        yy += S.para(x + 38, yy - 1.5, w - 44, "<b>%s</b>＝%s" % (a, b), 7.6, lh=1.22) + 3
    if c.get("ring"):
        S.pg.draw_oval((x + 7, yy, x + 33, yy + 9), color=RED, width=1)
        yy += S.para(x + 38, yy - 1.5, w - 44, "<b>赤い丸</b>＝設問と本文の同じ言葉", 7.6, lh=1.22) + 3
    yy += 2
    S.rect((x, y0, x + w, yy), color=rgb("9AA7B5"), width=0.8, radius=0.06, under=True)
    y = yy + 6
    # じっくり読む量
    pct = round(ny * 100 / nall)
    if b1:
        S.t(x + 4, y + 9, "じっくり読むのは 本文の", 8, NAVY)
        S.t(x + w - 4, y + 22, "約%d％" % pct, 13, RED, anchor="r")
        S.rect((x + 4, y + 26, x + w - 4, y + 34), fill=rgb("E3E7EC"), radius=0.4)
        S.rect((x + 4, y + 26, x + 4 + (w - 8) * ny / nall, y + 34), fill=rgb("FFD93B"), radius=0.4)
        y += 40
    if c.get("tip"):
        h = S.measure(w - 12, c["tip"], 8.3)
        S.rect((x, y, x + w, y + h + 22), fill=rgb("FFF3E0"), color=ORANGE, width=1, radius=0.06)
        S.t(x + 6, y + 12, "この大問のコツ", 8.8, ORANGE)
        S.para(x + 6, y + 16, w - 12, c["tip"], 8.3)
        y += h + 28
    if y > S.H - 20:
        print("  ⚠ 左のカードがはみ出し p%d (%d)" % (pageno, y))
    S.footer(pageno)
    print("p%d 大問%s：本文 %d字 → 黄 %d％・ふつう %d％・うすい %d％" % (pageno, c["title"][:6], nall, pct, round(nk * 100 / nall), round((nall - ny - nk) * 100 / nall)))


def eye(S, x, y, w, c):
    """目の動き：問題用紙の小さい図に、①→②→③→④ の矢印。"""
    S.t(x, y + 10, "目の動き（1ページの中で）", 11, NAVY)
    y += 17
    px, pw, ph = x + 6, 150, 128
    S.rect((px, y, px + pw, y + ph), fill=WHITE, color=rgb("9AA7B5"), width=1)
    blocks = c["blocks"]                      # (名前, 高さの割合, 順番, 色)
    yy = y + 5
    pos = {}
    for name, hh, n, col in blocks:
        bh = (ph - 10 - 3 * (len(blocks) - 1)) * hh
        S.rect((px + 6, yy, px + pw - 34, yy + bh), fill=rgb(col), radius=0.08, color=rgb("B8C4D0"), width=0.5)
        S.t(px + 12, yy + bh / 2 + 3, name, 8.2, INK)
        pos[n] = yy + bh / 2
        yy += bh + 3
    bx = px + pw - 17
    for n in sorted(pos):
        if n + 1 in pos:
            off = 0 if pos[n + 1] > pos[n] else 9
            S.arrow((bx + off, pos[n] + (9 if pos[n + 1] > pos[n] else -9)), (bx + off, pos[n + 1] - (9 if pos[n + 1] > pos[n] else -9) ), color=STEP, width=1.8, head=5)
    for n in sorted(pos):
        S.badge(bx + (9 if n == max(pos) and pos[n] < pos[n - 1] else 0), pos[n], n, STEP, r=8)
    S.box((px + pw + 14, y + 2, x + w, y + ph), c["text"], 9.6, lh=1.55)


def cover(S, c, pageno):
    S.new()
    W = S.W
    S.header(c["kyoka"], c["cover_title"], None, c.get("cover_sub"))
    y = 46
    S.box((14, y, W - 14, y + 34), c["lead"], 10.5, lh=1.45)
    y += 40
    # 時間の目安
    S.t(14, y + 10, "時間の目安（%d分）" % c["total"], 11, NAVY)
    y += 16
    x = 14
    full = W - 28
    for name, mins, col, long in c["times"]:
        w = full * mins / c["total"]
        S.rect((x, y, x + w, y + 34), fill=rgb(col), color=WHITE, width=1.2)
        fg = WHITE if long else INK
        S.t(x + w / 2, y + 14, name, 8.6 if w > 60 else 7.4, fg, anchor="c")
        S.t(x + w / 2, y + 28, "%d分" % mins, 11, fg, anchor="c")
        x += w
    y += 40
    S.box((14, y, W - 14, y + 16), c["time_note"], 8.6, "#555")
    y += 24
    # 4つの手順
    S.t(14, y + 10, "長文は、この順番で目を動かす", 11, NAVY)
    y += 18
    n = len(c["steps"])
    bw = (full - 14 * (n - 1)) / n
    for k, (ti, tx, sec) in enumerate(c["steps"]):
        bx = 14 + k * (bw + 14)
        S.rect((bx, y, bx + bw, y + 118), fill=PALE, color=STEP, width=1.3, radius=0.07)
        S.badge(bx + 15, y + 16, k + 1, STEP, r=10)
        S.box((bx + 28, y + 7, bx + bw - 4, y + 27), "<b>%s</b>" % ti, 10.2, "#1F4E79", 1.15)
        S.box((bx + 7, y + 31, bx + bw - 6, y + 98), tx, 8.8, lh=1.38)
        S.chip(bx + bw - 6, y + 100, sec, rgb("FFD54F"), size=8, padx=5, fg=rgb("5A3D00"), anchor="r")
        if k < n - 1:
            S.arrow((bx + bw + 2, y + 59), (bx + bw + 12, y + 59), color=STEP, width=2.4, head=6)
    y += 130
    # 色の見方（見本）
    S.t(14, y + 10, "マップの色の見方", 11, NAVY)
    y += 18
    S.rect((14, y, W - 14, y + 66), color=rgb("9AA7B5"), width=0.8, radius=0.05)
    cx = 24
    cw = (full - 20) / 4
    for k, (sample, kind, ti, tx) in enumerate(c["legend"]):
        bx = cx + k * cw
        if kind == "y":
            wd = FR.text_length(sample, 10)
            S.rect((bx - 1, y + 8, bx + wd + 1, y + 21), fill=rgb("FFF6B3"))
            S.t(bx, y + 18, sample, 10, INK, bold=False)
        elif kind == "s":
            S.t(bx, y + 18, sample, 10, rgb("C4C4C4"), bold=False)
        elif kind == "o":
            wd = FR.text_length(sample, 10)
            S.t(bx, y + 18, sample, 10, INK, bold=False)
            S.pg.draw_oval((bx - 3, y + 7, bx + wd + 3, y + 22), color=RED, width=1)
        elif kind == "f":
            wd = FR.text_length(sample, 10)
            S.t(bx, y + 18, sample, 10, INK, bold=False)
            S.rect((bx - 3, y + 7, bx + wd + 3, y + 22), color=RED, width=1.2, radius=0.15)
        elif kind == "c":
            wd = S.chip(bx, y + 9, sample, qc(1), size=8)
            S.chip(bx + wd + 3, y + 9, "問2", qc(2), size=8)
        else:
            S.t(bx, y + 18, sample, 10, INK, bold=False)
        S.box((bx, y + 25, bx + cw - 8, y + 64), "<b>%s</b><br>%s" % (ti, tx), 8.4, lh=1.3)
    y += 76
    # やらない / やる
    S.t(14, y + 10, "時間が足りなくなる読み方 → こう変える", 11, NAVY)
    y += 17
    for bad, good in c["ng"]:
        hw = full / 2 - 12
        S.rect((14, y, 14 + hw, y + 24), fill=rgb("FDECEC"), color=rgb("E6A5A5"), width=0.8, radius=0.2)
        S.t(22, y + 16, "×", 12, RED)
        S.box((38, y + 5.5, 14 + hw - 4, y + 22), bad, 9, lh=1.2)
        S.arrow((14 + hw + 4, y + 12), (14 + hw + 19, y + 12), color=GREEN, width=2.2, head=6)
        gx = 14 + hw + 24
        S.rect((gx, y, W - 14, y + 24), fill=rgb("E8F5E9"), color=rgb("9CCC9F"), width=0.8, radius=0.2)
        S.t(gx + 8, y + 16, "○", 11, GREEN)
        S.box((gx + 24, y + 5.5, W - 18, y + 22), good, 9, lh=1.2)
        y += 29
    y += 6
    # 使い方
    S.rect((14, y, W - 14, y + c.get("use_h", 74)), fill=rgb("FFF3E0"), color=ORANGE, width=1, radius=0.05)
    S.t(22, y + 14, "このマップの使い方", 10.5, ORANGE)
    S.box((22, y + 19, W - 22, y + c.get("use_h", 74) - 3), c["use"], 9.2, lh=1.45)
    y += c.get("use_h", 74) + 6
    eye(S, 14, y, W - 28, c["eye"])
    y += 150
    if y > S.H - 20:
        print("  ⚠ 表紙がはみ出し", y)
    S.footer(pageno, note=False)


def build(key, out):
    import importlib
    d = importlib.import_module("d_" + key)
    src = Src(d.SRC, sort_h=True)
    pages = d.PAGES if hasattr(d, "PAGES") else __import__("eigo_auto").make_pages(src, d)
    S = Sheet()
    cover(S, d.COVER, 1)
    for n, c in enumerate(pages, 2):
        eigo_page(S, src, c, n)
    S.save(out)
    dj = __import__("json").load(open(d.SRC.replace(".pdf", ".daimon.json"), encoding="utf-8"))
    write_daimon(out, [(c.get("dai") or dj["pages"][c["pno"]], sorted(q for q, _h in c.get("hints", [])), c.get("qnums")) for c in pages])


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
