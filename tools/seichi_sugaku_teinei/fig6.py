# -*- coding: utf-8 -*-
"""r5 の図（文章題・数の問題・確率など、2026-12-06 追加）。
ひろさん：大問2以降はステップごとに図で「どこを計算しているか」を見せる。"""
import math
from fig5 import Fig, lab, arrow, solid, RED, NAVY, GRN, K, GRAY, YEL, BLU, PUR

C1, C2, C3, C4 = "#FFE08A", "#BFD7F2", "#F6C9C9", "#CFE8CF"

def tape(rows, w=110, unit=1.0, label_w=3.2, marks=(), size=12.5, h=0.9, gap=0.55, braces=()):
    """テープ図。rows=[(左ラベル, [(長さ, 文字, 色), ...])]。
    marks=[(x, 文字)] たての点線。braces=[(row, x0, x1, 文字, "u"|"d", 色)] 下（上）に括弧"""
    total = max(sum(s[0] for s in segs) for _, segs in rows)
    total = max([total] + [m[0] for m in marks] + [b[2] for b in braces])
    unit = 12.0 / total          # 横の長さをそろえて、帯が細くなりすぎないようにする
    total = 12.0
    n = len(rows)
    f = Fig(-label_w, total + 0.6, -(n * (h + gap)) - 0.9, 0.9, w)
    for r, (lb, segs) in enumerate(rows):
        y1 = -r * (h + gap); y0 = y1 - h
        f.text((-0.25, (y0 + y1) / 2), lb, 0, 0, K, size, True, "end")
        x = 0
        for ln, t, col in segs:
            f.poly([(x, y0), (x + ln * unit, y0), (x + ln * unit, y1), (x, y1)], fill=col, col=K, w=1.2)
            if t:
                f.text((x + ln * unit / 2, (y0 + y1) / 2), t, 0, 0, K, size, True)
            x += ln * unit
    for x, t in marks:
        f.line((x * unit, 0.5), (x * unit, -(n * (h + gap)) + gap - 0.1), RED, 1.4, "4,3")
        if t:
            f.text((x * unit, 0.62), t, 0, 0, RED, size - 1, True)
    for r, x0, x1, t, ud, col in braces:
        y1 = -r * (h + gap); y0 = y1 - h
        yy = y0 - 0.22 if ud == "d" else y1 + 0.22
        sg = -1 if ud == "d" else 1
        f.line((x0 * unit, yy), (x1 * unit, yy), col, 1.6)
        f.line((x0 * unit, yy), (x0 * unit, yy - sg * 0.15), col, 1.6); f.line((x1 * unit, yy), (x1 * unit, yy - sg * 0.15), col, 1.6)
        f.text(((x0 + x1) / 2 * unit, yy + sg * 0.32), t, 0, 0, col, size - 0.5, True)
    return f.svg()

def area2(rl, cl, cells, w=56, size=13):
    """面積図（4回かける）。rl=[(文字, 長さ)]×2（たて）、cl=[(文字, 長さ)]×2（横）、cells=[[文字]*2]*2"""
    W = sum(c[1] for c in cl); Hh = sum(r[1] for r in rl)
    f = Fig(-1.0, W + 0.3, -Hh - 0.3, 1.0, w)
    cols = [[C2, C1], [C1, C4]]
    y = 0
    for i, (rt, rh) in enumerate(rl):
        x = 0
        f.text((-0.45, y - rh / 2), rt, 0, 0, NAVY, size, True)
        for j, (ct, cw) in enumerate(cl):
            if i == 0:
                f.text((x + cw / 2, 0.5), ct, 0, 0, NAVY, size, True)
            f.poly([(x, y), (x + cw, y), (x + cw, y - rh), (x, y - rh)], fill=cols[i][j], col=K, w=1.3)
            f.text((x + cw / 2, y - rh / 2), f"{'①②③④'[i * 2 + j]} {cells[i][j]}", 0, 0, K, size - 0.5, True)
            x += cw
        y -= rh
    return f.svg()

def cells(rows, cols=30, w=120, size=11):
    """マス目で割合を見せる。rows=[(ラベル, 全体, ぬる数, 色, 区切り)]"""
    n = len(rows)
    f = Fig(-4.2, cols + 0.4, -n * 1.6 - 0.2, 0.4, w)
    for r, (lb, tot, sh, col, grp) in enumerate(rows):
        y1 = -r * 1.6; y0 = y1 - 1
        f.text((-0.3, (y0 + y1) / 2), lb, 0, 0, K, size + 1, True, "end")
        for i in range(tot):
            f.poly([(i, y0), (i + 1, y0), (i + 1, y1), (i, y1)], fill=col if i < sh else "#fff", col="#7A8699", w=0.9)
            if grp and (i + 1) % grp == 0 and i + 1 < tot:
                f.line((i + 1, y0 - 0.15), (i + 1, y1 + 0.15), K, 2)
    return f.svg()

def sqdiff(w=120):
    """A²−B² ＝ (A＋B)(A−B)：大きい正方形から小さい正方形をとり、残りを長方形に並べかえる"""
    A, B = 4.0, 1.6
    f = Fig(-0.9, 15.6, -1.4, A + 0.9, w)
    f.poly([(0, 0), (A, 0), (A, A - B), (A - B, A - B), (A - B, A), (0, A)], fill=C1, col=K, w=1.4)
    f.poly([(A - B, A - B), (A, A - B), (A, A), (A - B, A)], fill="#fff", col=GRAY, w=1.2)
    f.line((0, 0), (0, A), NAVY, 2.4); f.text((-0.45, A / 2), "A", 0, 0, NAVY, 14, True)
    f.text((A - B / 2, A + 0.35), "B", 0, 0, RED, 13, True); f.text((A - B / 2, A - B / 2), "B²", 0, 0, GRAY, 12, True)
    f.text((A / 2 - 0.4, (A - B) / 2), "A²−B²", 0, 0, K, 13, True)
    arrow(f, (A + 0.5, A / 2), (A + 2.3, A / 2), PUR, 1.6); f.text((A + 1.4, A / 2 + 0.45), "切って並べる", 0, 0, PUR, 10.5, True)
    x0 = A + 2.8
    f.poly([(x0, 0), (x0 + A + B, 0), (x0 + A + B, A - B), (x0, A - B)], fill=C1, col=K, w=1.4)
    f.line((x0 + A, 0), (x0 + A, A - B), GRAY, 1.1, "3,3")
    f.text((x0 + (A + B) / 2, -0.45), "横 A＋B", 0, 0, NAVY, 12.5, True)
    f.text((x0 + A + B + 0.3, (A - B) / 2), "たて A−B", 0, 0, RED, 12.5, True, "start")
    return f.svg()

def divpairs(n, divs, w=90, size=13):
    """約数をかけ算のペアで結ぶ（同じ数どうしのペアは赤い輪）"""
    m = len(divs)
    f = Fig(-0.8, m - 0.2, -1.1, (m / 2) * 0.75 + 0.6, w)
    f.text((-0.6, 0), f"{n}：", 0, 0, K, size, True, "end")
    for i, d in enumerate(divs):
        f.circle((i, 0), 0.32, K, 1.2, fill="#fff"); f.text((i, 0), str(d), 0, 0, K, size, True)
    for i in range(m):
        j = m - 1 - i
        if i > j:
            break
        if i == j:
            f.circle((i, 0), 0.46, RED, 2.2); f.text((i, 0.75), f"{divs[i]}×{divs[i]}", 0, 0, RED, size - 1, True)
        else:
            c = ((i + j) / 2, 0.3); r = (j - i) / 2
            f.arc(c, r, 0, 180, NAVY, 1.6)
            f.text((c[0], 0.3 + r + 0.22), f"{divs[i]}×{divs[j]}", 0, 0, NAVY, size - 1.5, True)
    return f.svg()

def beakers(items, w=120, size=12):
    """食塩水のビーカー。items=[(上の文字, 全体g, 食塩g, 色, 下の文字)] と記号 "+" "=" """
    k = len(items)
    f = Fig(-0.4, k * 3.0, -2.2, 4.2, w)
    x = 0
    for it in items:
        if isinstance(it, str):
            f.text((x + 0.6, 1.6), it, 0, 0, K, 20, True); x += 1.2; continue
        top, tot, salt, col, bot = it
        hh = 3.2 * tot / 400
        sh = max(0.25, 3.2 * salt / 400 * 2.2) if salt else 0
        f.poly([(x, 0), (x + 2, 0), (x + 2, hh), (x, hh)], fill="#E3F0FB", col=NAVY, w=1.3)
        if sh:
            f.poly([(x, 0), (x + 2, 0), (x + 2, sh), (x, sh)], fill=col, col="none")
            f.text((x + 1, sh / 2), f"食塩 {salt}g", 0, 0, K, size - 1, True)
        f.line((x, 0), (x, 3.6), NAVY, 1.6); f.line((x + 2, 0), (x + 2, 3.6), NAVY, 1.6); f.line((x, 0), (x + 2, 0), NAVY, 1.6)
        f.text((x + 1, 3.95), top, 0, 0, NAVY, size, True)
        f.text((x + 1, -0.6), f"{tot}g", 0, 0, K, size, True)
        if bot:
            f.text((x + 1, -1.4), bot, 0, 0, RED, size - 0.5, True)
        x += 2.6
    return f.svg()

def candles(tA, w=70, rests=("残り 5", "残り 8"), burnt="燃えた"):
    """ロウソク A（4時間）、B（7時間）の燃えた長さ（灰）と残り（色）。長さ 1 を 12 目もりで"""
    f = Fig(-1.6, 7.6, -1.2, 13.6, w)
    for x, nm, burn, col, rest in [(0.5, "A", tA / 4, C3, rests[0]), (4.0, "B", tA / 7, C2, rests[1])]:
        L = 12
        b = burn * L
        f.poly([(x, 0), (x + 1.6, 0), (x + 1.6, L - b), (x, L - b)], fill=col, col=K, w=1.3)
        f.poly([(x, L - b), (x + 1.6, L - b), (x + 1.6, L), (x, L)], fill="#E5E5E5", col=GRAY, w=1.1)
        for i in range(1, 12):
            f.line((x, i), (x + 0.3, i), K, 0.8)
        f.text((x + 0.8, L + 0.8), nm, 0, 0, K, 14, True)
        f.text((x + 1.8, L - b / 2), burnt if isinstance(burnt, str) else burnt[0 if nm == "A" else 1], 0, 0, GRAY, 11.5, True, "start")
        f.text((x + 1.8, (L - b) / 2), rest, 0, 0, K, 12, True, "start")
    return f.svg()

def placebox(rows, w=100, size=14):
    """位取りの箱。rows=[(ラベル, 十の位, 一の位, 式)]"""
    n = len(rows)
    f = Fig(-4.6, 9.8, -n * 1.6 - 0.3, 1.0, w)
    f.text((0.9, 0.55), "十の位", 0, 0, NAVY, 11.5, True); f.text((2.7, 0.55), "一の位", 0, 0, NAVY, 11.5, True)
    for r, (lb, a, b, ex) in enumerate(rows):
        y1 = -r * 1.6; y0 = y1 - 1.1
        f.text((-0.3, (y0 + y1) / 2), lb, 0, 0, K, size - 1, True, "end")
        for x, t, col in [(0, a, C2), (1.8, b, C1)]:
            f.poly([(x, y0), (x + 1.8, y0), (x + 1.8, y1), (x, y1)], fill=col, col=K, w=1.3)
            f.text((x + 0.9, (y0 + y1) / 2), t, 0, 0, K, size, True)
        f.text((4.0, (y0 + y1) / 2), "→ " + ex, 0, 0, RED, size - 0.5, True, "start")
    return f.svg()

def cube_edges(w=46):
    """立方体の12本の辺に番号（となり合う2面の組 ＝ 辺）"""
    V = dict(A=(0, 0, 2), B=(2, 0, 2), C=(2, 2, 2), D=(0, 2, 2), E=(0, 0, 0), F=(2, 0, 0), G=(2, 2, 0), H=(0, 2, 0))
    E = [("A", "B"), ("B", "C"), ("C", "D"), ("D", "A"), ("A", "E"), ("B", "F"), ("C", "G"), ("E", "F"), ("F", "G")]
    Hd = [("E", "H"), ("H", "G"), ("D", "H")]
    allE = E[:4] + [("A", "E"), ("B", "F"), ("C", "G"), ("D", "H")] + [("E", "F"), ("F", "G"), ("G", "H"), ("H", "E")]
    def ex(f, P):
        for i, (a, b) in enumerate(allE):
            m = ((P[a][0] + P[b][0]) / 2, (P[a][1] + P[b][1]) / 2)
            f.circle(m, 0.17, RED, 1.2, fill="#fff"); f.text(m, str(i + 1), 0, 0, RED, 9.5, True)
    return solid(V, E, Hd, w, faces=[(["A", "B", "F", "E"], "#E4ECF7"), (["A", "B", "C", "D"], "#FFF3C4")], extra=[ex], rng=(-0.6, 3.6, -0.6, 3.4))

def cube_vertex(w=46):
    """立方体の頂点8つ（3面が見える ＝ 1つの頂点に集まる3面）。上の面に集まる頂点4つを赤"""
    V = dict(A=(0, 0, 2), B=(2, 0, 2), C=(2, 2, 2), D=(0, 2, 2), E=(0, 0, 0), F=(2, 0, 0), G=(2, 2, 0), H=(0, 2, 0))
    E = [("A", "B"), ("B", "C"), ("C", "D"), ("D", "A"), ("A", "E"), ("B", "F"), ("C", "G"), ("E", "F"), ("F", "G")]
    Hd = [("E", "H"), ("H", "G"), ("D", "H")]
    def ex(f, P):
        for n in "ABCDEFGH":
            on = n in "ABCD"
            f.circle(P[n], 0.13, RED if on else NAVY, 1.2, fill=RED if on else "#fff")
        f.text(((P["A"][0] + P["C"][0]) / 2, (P["A"][1] + P["C"][1]) / 2), "1", 0, 0, K, 14, True)
    return solid(V, E, Hd, w, faces=[(["A", "B", "C", "D"], "#FFF3C4")], extra=[ex], rng=(-0.6, 3.6, -0.6, 3.4))
