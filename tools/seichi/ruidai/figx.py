# -*- coding: utf-8 -*-
"""類題プリント用の汎用の図（樹形図・平行四辺形など）"""
from rcommon import *
from svgfig import Fig
from fig5 import flat, lab, RED, NAVY, GRN, K, GRAY, YEL

def tree_pairs(left, right, hit=None, w=110, cols=2):
    """left の1人と right の1人の組の樹形図。hit=("B","G") を赤。cols 列に並べる"""
    n, m = len(left), len(right)
    rows = (n + cols - 1) // cols
    bh = m * 0.95 + 0.6
    f = Fig(0, 7.4 * cols, -0.3, rows * bh + 0.3, w)
    for i, a in enumerate(left):
        X = (i // rows) * 7.4; Y = rows * bh - (i % rows) * bh - 0.5
        ys = [Y - j * 0.95 for j in range(m)]
        mid = (ys[0] + ys[-1]) / 2
        f.text((X + 0.5, mid), a, 0, 0, RED if hit and a == hit[0] else NAVY, 16, True)
        for j, c in enumerate(right):
            h = hit and a == hit[0] and c == hit[1]
            f.line((X + 1.0, mid), (X + 2.5, ys[j]), RED if h else GRAY, 2.4 if h else 1.1)
            f.text((X + 2.95, ys[j]), c, 0, 0, RED if h else K, 14, True)
            f.text((X + 4.6, ys[j]), f"{a}－{c}", 0, 0, RED if h else "#555", 12, bool(h))
            if h:
                f.text((X + 6.3, ys[j]), "← ○", 0, 0, RED, 13, True)
    return f.svg()

def para(k, mode="plain", w=60, areas=None):
    """平行四辺形 ABCD（A 左下、B 右下、C 右上、D 左上）。E は CD 上で DE：EC＝1：k。G＝AE と BD の交点"""
    A, B, C, D = (0, 0), (6, 0), (7.5, 4), (1.5, 4)
    t = 1 / (1 + k); E = (D[0] + (C[0] - D[0]) * t, 4)
    # AE と BD の交点
    def inter(p1, p2, p3, p4):
        (x1, y1), (x2, y2), (x3, y3), (x4, y4) = p1, p2, p3, p4
        den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
        u = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
        return (x1 + u * (x2 - x1), y1 + u * (y2 - y1))
    G = inter(A, E, B, D)
    V = dict(A=A, B=B, C=C, D=D, E=E, G=G)
    f = Fig(-1.0, 8.6, -1.0, 5.0, w)
    if mode == "sim":
        f.poly([G, A, B], fill="#D6E4F7", col=K, w=1.4); f.poly([G, E, D], fill=YEL, col=K, w=1.4)
    if mode == "area":
        f.poly([D, E, G], fill=YEL, col=K, w=1); f.poly([A, D, G], fill="#F6C9C9", col=K, w=1)
        f.poly([A, B, G], fill="#D6E4F7", col=K, w=1); f.poly([B, C, E, G], fill="#CFE8CF", col=K, w=1)
    f.poly([A, B, C, D], fill="none", col=K, w=1.6)
    f.line(A, E, K, 1.4); f.line(B, D, K, 1.4)
    for n_, dx, dy in (("A", -10, 8), ("B", 10, 8), ("C", 10, -4), ("D", -10, -4), ("E", 0, -10), ("G", 0, 16)):
        lab(f, V[n_], n_, dx, dy, K, 14)
    if areas:
        for nm, t_ in areas.items():
            ps = [V[c] for c in nm]
            cx = sum(q[0] for q in ps) / len(ps); cy = sum(q[1] for q in ps) / len(ps)
            f.text((cx, cy), t_, 0, 5, RED, 15, True)
    return f.svg()

# ---------------------------------------------------------------- 正四角錐（見た目は固定、ラベルは引数）
import math
from fig5 import rmark, seglab, _mid, arrow

def _p3(x, y, z, k=0.45, deg=28):
    a = math.radians(deg)
    return (x + k * y * math.cos(a), z + k * y * math.sin(a))

def pyr(mode="base", w=60, s_lab="12", e_lab="10", h_lab="2√7", ah_lab="6√2"):
    """正四角錐 O-ABCD（A 手前左、B 手前右、C 奥右、D 奥左）。
    mode: plain / base（AC）/ oah（△OAH）/ vol（底面＋高さ）/ obc（側面 OBC）/ path（O→BC→A）"""
    s, hh = 6, 4.6
    A, B, C, D = _p3(0, 0, 0), _p3(s, 0, 0), _p3(s, s, 0), _p3(0, s, 0)
    H = _p3(s / 2, s / 2, 0); O = _p3(s / 2, s / 2, hh); M = _p3(s, s / 2, 0)
    f = Fig(-1.4, s + 0.45 * s * math.cos(math.radians(28)) + 1.4, -1.2, hh + 1.0, w)
    if mode == "base": f.poly([A, B, C], fill="#FFF3C4")
    if mode == "oah": f.poly([O, A, H], fill="#FFF3C4")
    if mode == "vol": f.poly([A, B, C, D], fill="#FFE08A")
    if mode == "obc": f.poly([O, B, C], fill="#FFF3C4")
    if mode == "path":
        f.poly([O, B, C], fill="#D6E4F7"); f.poly([A, B, C, D], fill="#FFF3C4")
    for p, q in [(A, B), (B, C), (O, A), (O, B), (O, C)]:
        f.line(p, q, K, 1.5)
    for p, q in [(C, D), (D, A), (O, D)]:
        f.line(p, q, K, 1.1, "5,4")
    if mode == "base":
        f.line(A, C, RED, 2.6); f.text(_mid(A, C), "?", -4, -10, RED, 16, True)
    elif mode in ("oah", "vol"):
        f.line(A, C, GRAY, 1, "3,3"); f.line(B, D, GRAY, 1, "3,3")
    if mode == "oah":
        f.line(O, H, RED, 2.6); f.line(A, H, NAVY, 2.4); f.line(O, A, NAVY, 2.4)
        f.text(_mid(A, H), ah_lab, 0, 14, NAVY, 13, True); f.text(_mid(O, A), e_lab, -14, 0, NAVY, 13, True)
        f.text(_mid(O, H), "?", 10, 0, RED, 15, True)
    if mode == "vol":
        f.line(O, H, RED, 2.8); rmark(f, H, A, O, 0.35, RED)
        f.text(_mid(O, H), h_lab, 22, 0, RED, 13, True)
    if mode == "obc":
        f.line(O, M, RED, 2.4, "6,3")
    if mode == "path":
        Q = _p3(s, s * 0.42, 0)
        f.line(O, Q, RED, 2.6); f.line(Q, A, RED, 2.6); f.dot(Q, RED, 3)
    if mode in ("plain", "base"):
        seglab(f, A, B, s_lab, 0, 14); seglab(f, O, B, e_lab, 12, 0)
    for p, t, dx, dy in [(A, "A", -10, 8), (B, "B", 6, 13), (C, "C", 12, 2), (D, "D", -10, -6), (O, "O", 0, -12)] + ([(H, "H", 4, 13)] if mode in ("oah", "vol") else []):
        lab(f, p, t, dx, dy, K, 14)
    return f.svg()

def sq_top(w=40, s_lab="12", mode="ac", ah_lab="6√2"):
    """底面を真上から（A 左下、B 右下、C 右上、D 左上）。mode: ac（直角三角形 ABC）/ ah（AH は AC の半分）"""
    f = Fig(-1.0, 7.0, -1.0, 7.0, w)
    A, B, C, D, H = (0, 0), (6, 0), (6, 6), (0, 6), (3, 3)
    if mode == "ac": f.poly([A, B, C], fill="#FFF3C4")
    f.poly([A, B, C, D], fill="none", col=K, w=1.5)
    if mode == "ac":
        f.line(A, C, RED, 2.8); rmark(f, B, A, C, 0.5)
        seglab(f, A, B, s_lab, 0, 14); seglab(f, B, C, s_lab, 14, 0)
        f.text((2.2, 3.3), "?", 0, 0, RED, 17, True)
    else:
        f.line(A, C, NAVY, 1.6); f.line(B, D, GRAY, 1, "4,3"); f.line(A, H, RED, 3.2); f.dot(H, K, 3)
        f.text((1.0, 2.2), ah_lab, 0, 0, RED, 13, True); f.text((4.9, 4.2), ah_lab, 0, 0, NAVY, 13, True)
        lab(f, H, "H", 12, 2, K, 14)
    for p, t, dx, dy in [(A, "A", -10, 8), (B, "B", 10, 8), (C, "C", 10, -6), (D, "D", -10, -6)]:
        lab(f, p, t, dx, dy, K, 14)
    return f.svg()

def tri_right(top, left, right, labs, w=34, fill="#FFF3C4"):
    """直角三角形をぬき出す。top＝上の頂点名、left＝直角の頂点（左下）、right＝右下。labs＝(たて, 横, 斜辺)"""
    f = Fig(-1.2, 5.6, -1.0, 5.0, w)
    T, L_, R = (0, 4), (0, 0), (4.4, 0)
    f.poly([T, L_, R], fill=fill, col=K, w=1.6); rmark(f, L_, R, T, 0.4)
    lab(f, T, top, 0, -12, K, 14); lab(f, L_, left, -10, 10, K, 14); lab(f, R, right, 10, 10, K, 14)
    seglab(f, T, L_, labs[0], -16, 0, RED); seglab(f, L_, R, labs[1], 0, 15); seglab(f, T, R, labs[2], 14, -6)
    return f.svg()

def face_obc(w=44, e_lab="10", half="6", h_lab="?"):
    """側面 OBC（O 上、B 左、C 右）と高さ OM"""
    f = Fig(-4.4, 4.4, -1.0, 5.0, w)
    B, C, O, M = (-3, 0), (3, 0), (0, 4), (0, 0)
    f.poly([O, B, C], fill="#D6E4F7", col=K, w=1.6)
    f.line(O, M, RED, 2.6, "6,3"); rmark(f, M, C, O, 0.35)
    lab(f, O, "O", 0, -12, K, 14); lab(f, B, "B", -10, 8, K, 14); lab(f, C, "C", 10, 8, K, 14); lab(f, M, "M", 0, 14, K, 13)
    seglab(f, O, B, e_lab, -14, -2); seglab(f, O, C, e_lab, 14, -2)
    seglab(f, B, M, half, 0, 14); seglab(f, M, C, half, 0, 14)
    f.text((0, 2.0), h_lab, 16, 0, RED, 15, True)
    return f.svg()

def net_obc(w=62, s_lab="12", h_lab="8", half="6", step=3):
    """底面 ABCD（真上から）の右に、面 OBC を BC で開いた三角形 O'。step=1 開くだけ / 2 AO' を結ぶ / 3 直角三角形"""
    s, hh = 6.0, 4.0
    A, B, C, D = (0, 0), (s, 0), (s, s), (0, s)
    O2 = (s + hh, s / 2); M = (s, s / 2); P = (s + hh, 0)
    f = Fig(-1.0, s + hh + 1.4, -1.6, s + 1.0, w)
    f.poly([A, B, C, D], fill="#FFF3C4", col=K, w=1.5)
    f.poly([B, O2, C], fill="#D6E4F7", col=K, w=1.5)
    f.line(M, O2, GRAY, 1.2, "4,3")
    if step >= 2:
        f.line(A, O2, RED, 2.8)
    if step >= 3:
        f.line(B, P, GRAY, 1.2, "4,3"); f.line(P, O2, GRAY, 1.2, "4,3"); rmark(f, P, A, O2, 0.35)
        f.text(((s + hh) / 2, 0), f"横 {s_lab}＋{h_lab}", 0, 32, NAVY, 13, True)
        f.text((s + hh, s / 4), f"たて {half}", 34, 0, NAVY, 13, True)
    seglab(f, A, B, s_lab, 0, 15, NAVY)
    f.text(_mid(M, O2), h_lab, 0, -8, NAVY, 13, True)
    for p, t, dx, dy in [(A, "A", -10, 8), (B, "B", 0, 15), (C, "C", 0, -10), (D, "D", -10, -6), (O2, "O'", 12, 0)]:
        lab(f, p, t, dx, dy, K, 14)
    return f.svg()
