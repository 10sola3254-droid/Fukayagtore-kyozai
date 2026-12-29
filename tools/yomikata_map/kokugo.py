# -*- coding: utf-8 -*-
"""国語の読み方マップ（縦書き・横向きページ）。 python3 kokugo.py 2026 out.pdf
根拠の場所は、くわしい解説と同じ spec（tools/nyushi_kokugo2026_r7/spec.py の Q）を使う。"""
import sys
import pymupdf
from ym import *
from eigo import cover, STEP

SIDE = 150
SCENE = rgb("2E7D32")


def marks(src, Q, dai):
    """spec の Q から、この大問のマーカーを (問, 種類, ページ, i0, i1) にする。"""
    out = []
    for key, _v, pages, ms in Q:
        if not key.startswith("%d-問" % dai):
            continue
        q = int(key[key.index("問") + 1])
        for m in ms:
            kind, _lab, phrase = m[:3]
            nth = m[3] if len(m) > 3 else 0
            hits = []
            for pi in pages:
                s, _ = src.chars(pi)
                ph, k = nz(phrase), -1
                while True:
                    k = s.find(ph, k + 1)
                    if k < 0:
                        break
                    hits.append((pi, k, k + len(ph)))
            if len(hits) <= nth:
                best = None
                if getattr(src, "image_only", False):            # OCR：いちばん似ている所
                    for pi in pages:
                        r = src.fuzzy(pi, phrase)
                        if r and (best is None or r[0] > best[0]):
                            best = (r[0], pi, r[1], r[2])
                if best and best[0] >= 0.6:
                    if best[0] < 0.8:
                        print("  △ あいまい一致 %.2f %s「%s」" % (best[0], key, phrase[:18]))
                    out.append((q, kind) + best[1:])
                    continue
                print("  ⚠ 見つからない:", key, phrase)
                continue
            out.append((q, kind) + hits[nth])
    return out


def kokugo_page(S, src, c, mk, pageno):
    pi = c["pno"]
    S.new()
    S.header("国語", c["title"], c.get("time"), c.get("sub"))
    st, rs = src.chars(pi)
    clip = pymupdf.Rect(*c.get("clip", (52, 62, 796, 540)))
    px0, py0 = 8, 40
    bottom = c.get("bottom", 92)
    s = min((S.W - SIDE - 22) / clip.width, (S.H - py0 - bottom - 22) / clip.height)
    M = Map(S, src, pi, clip, px0, py0, s, vertical=True)
    M.mask = c.get("mask", [])

    if c.get("body") and c["body"][0] == "#":                 # 私立（shk.py）：文字の番号そのまま
        b0, b1 = c["body"][1], c["body"][2]
    else:
        b0, b1 = src.span(pi, *c["body"]) if c.get("body") else (0, 0)
    # 列の番号
    col, cols = [], []
    for r in rs:
        xc = (r.x0 + r.x1) / 2
        if not cols or abs(cols[-1] - xc) > 5:
            cols.append(xc)
        col.append(len(cols) - 1)
    state = [0] * len(st)
    here = [m for m in mk if m[2] == pi]
    for q, kind, _p, i0, i1 in here:
        for i in range(i0, i1):
            state[i] = 1
    for q, *ph in c.get("bs", []):                        # spec にない傍線
        i0, i1 = src.span(pi, *ph)
        here.append((q, "bs", pi, i0, i1))
    for ph in c.get("read", []):                          # spec にない黄色
        q, *ph = ph
        i0, i1 = src.span(pi, *ph)
        here.append((q, "hl", pi, i0, i1))
        for i in range(i0, i1):
            state[i] = 1
    keepc = set()
    ctx = c.get("ctx", 1)
    for i in range(b0, b1):
        if state[i]:
            for d in range(-ctx, ctx + 1):
                keepc.add(col[i] + d)
    for ph in c.get("keep", []):
        i0, i1 = (ph[1], ph[2]) if isinstance(ph, tuple) and ph[0] == "#" else src.span(pi, *(ph if isinstance(ph, tuple) else (ph,)))
        for i in range(i0, i1):
            keepc.add(col[i])
    for w in c.get("conj", []):                            # 接続語のある列と次の列は、うすくしない
        k = -1
        while True:
            k = st.find(w, k + 1)
            if k < 0:
                break
            if b0 <= k < b1 and (st[k - 1] in "。」" or k == b0):
                keepc.update((col[k], col[k] + 1))
    conjcols = set()
    scenes = []
    for ph, lab in c.get("scenes", []):
        i0, _ = src.span(pi, ph)
        keepc.add(col[i0])
        scenes.append((i0, lab))
    nv = 0
    if c.get("fade", True) and b1 and c.get("minread"):      # 読む所が少なすぎるページは、うすくしない（「読まなくてよい」とまちがえる）
        if sum(1 for i in range(b0, b1) if col[i] in keepc) < c["minread"] * (b1 - b0):
            c = dict(c, fade=False)
    if c.get("fade", True) and b1:
        i = b0
        while i < b1:
            if col[i] in keepc:
                i += 1
                continue
            j = i
            while j < b1 and col[j] not in keepc:
                j += 1
            M.veil(i, j, op=c.get("veil", 0.70))
            nv += j - i
            i = j
    ny = sum(1 for i in range(b0, b1) if state[i])

    # 黄色・赤わく・問の丸
    for q, kind, _p, i0, i1 in here:
        ls = M.yellow(i0, i1) if kind == "hl" else M.lines(i0, i1)
        if kind == "bs":
            M.frame(i0, i1, RED, 1.2)
        r = ls[0]
        if q:
            M.over.append(lambda r=r, q=q, kind=kind: S.badge(r.x1 + 3.6, r.y0 + 4.2, q, qc(q), r=4.6, size=6.6))
    for ctxp, w in c.get("ringw", []):                    # 文の中の、その言葉だけ赤い丸
        i0, _ = src.span(pi, ctxp)
        i0 += nz(ctxp).index(w)
        M.ring(i0, i0 + len(w))
    for w, _col in c.get("allring", []):
        k = -1
        while True:
            k = st.find(w, k + 1)
            if k < 0:
                break
            if b0 <= k < b1:
                M.ring(k, k + len(w), GREEN, 1.1)
    for w in c.get("conj", []):                            # 文のはじめの接続語（この後ろが大事）
        k = -1
        while True:
            k = st.find(w, k + 1)
            if k < 0:
                break
            if b0 <= k < b1 and (st[k - 1] in "。」" or k == b0):
                M.ring(k, k + len(w), GREEN, 1.1)
                conjcols.update((col[k], col[k] + 1))
    # 場面の切れ目
    for i0, lab in scenes:
        r = M.R(rs[i0])
        x = r.x1 + 4.2

        def draw(x=x, lab=lab):
            S.line((x, M.area.y0 + 16), (x, M.area.y1 - 6), color=SCENE, width=1.2, dashes="[3 2] 0")
            S.chip(x - 10, M.area.y0 + 3, lab, SCENE, size=7.2, padx=3, anchor="r")
        M.over.append(draw)
    # 読む順番の番号
    for n, ph in c.get("steps_at", []):
        i0, i1 = src.span(pi, *(ph if isinstance(ph, tuple) else (ph,)))
        ls = M.lines(i0, i1)
        x1 = max(r.x1 for r in ls) + 5
        x0 = min(r.x0 for r in ls) - 3
        y0 = min(r.y0 for r in ls) - 9

        def draw(n=n, x0=x0, x1=x1, y0=y0):
            S.line((x0, y0), (x1, y0), color=STEP, width=2.2)
            S.badge(x1 - 3, y0, n, STEP, r=7.4)
        M.over.append(draw)
    M.paste()

    # ---- 右：手順カード ----
    x, y, w = S.W - SIDE - 8, 40, SIDE
    for n, (ti, h) in enumerate(c["cards"], 1):
        y = S.card(x, y, w, n, ti, h, STEP, size=8.3)
    y0 = y
    yy = y + 6
    S.t(x + 6, yy + 8, "色の見方", 8.6, NAVY)
    yy += 14
    for kind, a, b in c["legend"]:
        if kind == "y":
            S.rect((x + 7, yy, x + 31, yy + 9), fill=rgb("FFF6B3"))
        elif kind == "f":
            S.rect((x + 7, yy, x + 31, yy + 9), color=RED, width=1.2, radius=0.2)
        elif kind == "s":
            S.t(x + 8, yy + 7.6, "あいう", 7, rgb("C4C4C4"), bold=False)
        elif kind == "o":
            S.pg.draw_oval((x + 7, yy, x + 31, yy + 9), color=RED, width=1)
        elif kind == "g":
            S.pg.draw_oval((x + 7, yy, x + 31, yy + 9), color=GREEN, width=1.1)
        elif kind == "n":
            S.badge(x + 13, yy + 4.5, 1, qc(1), r=4.6, size=6.6)
            S.badge(x + 25, yy + 4.5, 2, qc(2), r=4.6, size=6.6)
        yy += S.para(x + 36, yy - 1.5, w - 42, "<b>%s</b>＝%s" % (a, b), 7.6, lh=1.22) + 3
    S.rect((x, y0, x + w, yy + 2), color=rgb("9AA7B5"), width=0.8, radius=0.06, under=True)
    y = yy + 8
    if b1 and c.get("fade", True):
        pct = round((b1 - b0 - nv) * 100 / (b1 - b0))
        S.t(x + 4, y + 9, "しっかり読むのは このページの", 7.6, NAVY)
        S.t(x + w - 4, y + 23, "約%d％" % pct, 13, RED, anchor="r")
        S.rect((x + 4, y + 27, x + w - 4, y + 35), fill=rgb("E3E7EC"), radius=0.4)
        S.rect((x + 4, y + 27, x + 4 + (w - 8) * pct / 100, y + 35), fill=rgb("FFD93B"), radius=0.4)
        y += 41
    if y > S.H - 20:
        print("  ⚠ 右のカードがはみ出し p%d (%d)" % (pageno, y))

    # ---- 下：場面の流れ ＋ 設問メモ ----
    bx0, bx1 = 8, S.W - SIDE - 14
    by = M.area.y1 + 6
    if c.get("flow"):
        xx = bx0
        S.t(xx, by + 10, c.get("flow_t", "場面の流れ"), 8.6, SCENE)
        xx += FB.text_length(c.get("flow_t", "場面の流れ"), 8.6) + 8
        for k, (lab, on) in enumerate(c["flow"]):
            wd = S.chip(xx, by + 1, lab, SCENE if on else rgb("DDE5DD"), size=8, padx=5, h=13, fg=WHITE if on else rgb("6B7B6B"))
            xx += wd
            if k < len(c["flow"]) - 1:
                S.arrow((xx + 2, by + 7.5), (xx + 11, by + 7.5), color=SCENE, width=1.4, head=4)
                xx += 14
        by += 19
    memo = c.get("memo", [])
    if memo:
        S.t(bx0, by + 10, c.get("memo_t", "設問メモ（このページで解く問題）"), 8.6, STEP)
        by += 14
        per = c.get("memo_cols") or len(memo)                    # 1行にならべる数（私立の縦長ページは3つまで）
        if c.get("memo_wide"):
            bx1 = S.W - 8
        for r0 in range(0, len(memo), per):
            row = memo[r0:r0 + per]
            n = len(row) if not c.get("memo_cols") else per
            gw = 5
            cw = (bx1 - bx0 - gw * (n - 1)) / n
            hmax = 0
            for k, (q, h) in enumerate(row):
                cx = bx0 + k * (cw + gw)
                lab = "問%d" % q if isinstance(q, int) else q
                colr = qc(q) if isinstance(q, int) else STEP
                wd = S.chip(cx + 4, by + 4, lab, colr, size=7.6, padx=3)
                hh = S.para(cx + 4 + wd + 4, by + 2.5, cw - 12 - wd, h, c.get("memo_size", 8), lh=1.3) if c.get("memo_cols") else \
                    S.para(cx + 4, by + 17, cw - 8, h, 8, lh=1.3)
                hmax = max(hmax, hh + (7 if c.get("memo_cols") else 21))
            for k, (q, h) in enumerate(row):
                cx = bx0 + k * (cw + gw)
                colr = qc(q) if isinstance(q, int) else STEP
                S.rect((cx, by, cx + cw, by + hmax), fill=WHITE, color=colr, width=1, radius=0.08, under=True)
            by += hmax + 4
    if by > S.H - 19:
        print("  ⚠ 下のメモがはみ出し p%d (%.0f)" % (pageno, by))
    S.footer(pageno)
    print("p%d %s：本文 %d字 → 黄 %d字・うすい %d％ ／ 印 %d" % (pageno, c["title"][6:], b1 - b0, ny, round(nv * 100 / max(1, b1 - b0)), len(here)))


def build(key, out):
    import importlib
    d = importlib.import_module("k_" + key)
    src = OcrSrc(d.SRC, d.OCR) if hasattr(d, "OCR") else Src(d.SRC)
    for pi, ps in getattr(d, "PATCH", {}).items():      # OCR が読み落とした列を手で足す：(前の言葉, 足す字, x0, x1, y0, y1)
        st, rs = src.chars(pi)
        rs = list(rs)
        for after, text, x0, x1, y0, y1 in ps:
            k = src.span(pi, after)[1]
            n = len(text)
            st = st[:k] + text + st[k:]
            rs[k:k] = [pymupdf.Rect(x0, y0 + (y1 - y0) * i / n, x1, y0 + (y1 - y0) * (i + 1) / n) for i in range(n)]
        src._c[pi] = (st, rs)
    S = Sheet(land=True)
    S2 = Sheet()                                   # 表紙も横向きにする
    cover_land(S, d.COVER, 1)
    mk = {}
    for n, c in enumerate(d.PAGES, 2):
        dai = c["dai"]
        if dai not in mk:
            mk[dai] = marks(src, d.Q, dai)
        if "memo" not in c and hasattr(d, "QD"):               # 設問メモ：解説データの「題・解き方」から
            memo = []
            for q in sorted({m[0] for m in mk[dai]}):
                ms = [m for m in mk[dai] if m[0] == q]
                bs = [m for m in ms if m[1] == "bs"]
                home = bs[0][2] if bs else max(m[2] for m in ms)
                if home == c["pno"]:
                    info = d.QD["%d-問%d" % (dai, q)]
                    how = getattr(d, "MEMO", {}).get("%d-問%d" % (dai, q), info["toki"])   # MEMO＝答えが出てしまう解き方の言いかえ
                    memo.append((q, "<b>%s</b><br>%s" % (info["title"], how)))
            c["memo"] = memo + list(c.get("memo_add", []))
        kokugo_page(S, src, c, mk[dai], n)
    S.save(out)
    write_daimon(out, [(c["dai"], [q for q, _h in c.get("memo", []) if isinstance(q, int)]) for c in d.PAGES])


def cover_land(S, c, pageno):
    """横向きの表紙（左：時間と手順　右：色の見方・×○・使い方）。"""
    S.new()
    W, H = S.W, S.H
    S.header(c["kyoka"], c["cover_title"], None, c.get("cover_sub"))
    y = 42
    S.box((14, y, W - 14, y + 34), c["lead"], 10.8, lh=1.45)
    y += 40
    S.t(14, y + 10, "時間の目安（%d分）" % c["total"], 10.5, NAVY)
    y += 15
    x, full = 14, W - 28
    for name, mins, colr, long in c["times"]:
        wd = full * mins / c["total"]
        S.rect((x, y, x + wd, y + 30), fill=rgb(colr), color=WHITE, width=1.2)
        fg = WHITE if long else INK
        S.t(x + wd / 2, y + 12.5, name, 8.6, fg, anchor="c")
        S.t(x + wd / 2, y + 25.5, "%d分" % mins, 10.5, fg, anchor="c")
        x += wd
    y += 34
    S.box((14, y, W - 14, y + 14), c["time_note"], 8.4, "#555")
    y += 19
    # 手順（3種類の文章 × 手順）
    S.t(14, y + 10, "文章の種類ごとの読む順番", 10.5, NAVY)
    y += 16
    n = len(c["kinds"])
    bw = (full - 10 * (n - 1)) / n
    hh = c.get("kind_h", 150)
    for k, (ti, colr, steps, note) in enumerate(c["kinds"]):
        bx = 14 + k * (bw + 10)
        S.rect((bx, y, bx + bw, y + hh), fill=PALE, color=rgb(colr), width=1.3, radius=0.05)
        S.rect((bx, y, bx + bw, y + 18), fill=rgb(colr), radius=0.2)
        S.t(bx + bw / 2, y + 13.5, ti, 10.5, WHITE, anchor="c")
        yy = y + 24
        for j, tx in enumerate(steps, 1):
            S.badge(bx + 13, yy + 7, j, STEP, r=7)
            yy += max(S.para(bx + 25, yy, bw - 31, tx, 9.6, lh=1.36), 14) + 6
        S.rect((bx + 5, y + hh - 27, bx + bw - 5, y + hh - 5), fill=rgb("FFF3E0"), radius=0.2)
        S.box((bx + 9, y + hh - 24, bx + bw - 8, y + hh - 6), note, 9, "#7A4B00", lh=1.25)
    y += hh + 8
    # 色の見方
    S.t(14, y + 10, "マップの色の見方", 10.5, NAVY)
    y += 15
    S.rect((14, y, W - 14, y + 44), color=rgb("9AA7B5"), width=0.8, radius=0.08)
    n = len(c["legend"])
    cw = (full - 16) / n
    for k, (kind, ti, tx) in enumerate(c["legend"]):
        bx = 22 + k * cw
        if kind == "y":
            S.rect((bx, y + 7, bx + 30, y + 18), fill=rgb("FFF6B3"))
        elif kind == "f":
            S.rect((bx, y + 7, bx + 30, y + 18), color=RED, width=1.2, radius=0.2)
        elif kind == "s":
            S.t(bx, y + 16.5, "あいうえ", 8, rgb("C4C4C4"), bold=False)
        elif kind == "o":
            S.pg.draw_oval((bx, y + 7, bx + 30, y + 18), color=RED, width=1)
        elif kind == "g":
            S.pg.draw_oval((bx, y + 7, bx + 30, y + 18), color=GREEN, width=1.1)
        elif kind == "n":
            S.badge(bx + 6, y + 12.5, 1, qc(1), r=5.4, size=7.4)
            S.badge(bx + 20, y + 12.5, 2, qc(2), r=5.4, size=7.4)
        S.box((bx + 36, y + 5, bx + cw - 6, y + 42), "<b>%s</b><br>%s" % (ti, tx), 8.2, lh=1.28)
    y += 52
    # ×→○ と 使い方
    half = full / 2 - 6
    S.t(14, y + 10, "時間が足りなくなる読み方 → こう変える", 10.5, NAVY)
    S.t(14 + half + 12, y + 10, "このマップの使い方", 10.5, ORANGE)
    y += 15
    yy = y
    for bad, good in c["ng"]:
        hw = half / 2 - 10
        S.rect((14, yy, 14 + hw, yy + 21), fill=rgb("FDECEC"), color=rgb("E6A5A5"), width=0.8, radius=0.2)
        S.t(19, yy + 14.5, "×", 10.5, RED)
        S.box((31, yy + 4.5, 14 + hw - 2, yy + 20), bad, 8.2, lh=1.15)
        S.arrow((14 + hw + 3, yy + 10.5), (14 + hw + 15, yy + 10.5), color=GREEN, width=2, head=5)
        gx = 14 + hw + 19
        S.rect((gx, yy, 14 + half, yy + 21), fill=rgb("E8F5E9"), color=rgb("9CCC9F"), width=0.8, radius=0.2)
        S.t(gx + 5, yy + 14.5, "○", 9.5, GREEN)
        S.box((gx + 18, yy + 4.5, 14 + half - 2, yy + 20), good, 8.2, lh=1.15)
        yy += 25
    S.rect((14 + half + 12, y, W - 14, yy - 4), fill=rgb("FFF3E0"), color=ORANGE, width=1, radius=0.06)
    S.box((14 + half + 20, y + 5, W - 20, yy - 7), c["use"], 9.4, lh=1.5)
    if yy > H - 18:
        print("  ⚠ 表紙がはみ出し", yy)
    S.footer(pageno, note=False)


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
