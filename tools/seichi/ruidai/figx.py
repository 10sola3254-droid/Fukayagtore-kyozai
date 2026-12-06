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

def sq_top(w=40, s_lab="12", mode="ac", ah_lab="6√2", hname="H"):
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
        lab(f, H, hname, 12, 2, K, 14)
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

# ---------------------------------------------------------------- 円すい・おうぎ形
def _ell(f, c, rx, ry, a0, a1, col=K, w=1.4, dash=None, n=60):
    ps = [(c[0] + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), c[1] + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    for p, q in zip(ps, ps[1:]):
        f.line(p, q, col, w, dash)

def cone(w=40, r_lab="4", l_lab="12", mode="plain"):
    """円すい。mode: plain / circ（底面の円周を赤）/ path（A から1周する糸）"""
    R, H = 3.0, 6.5
    f = Fig(-4.2, 4.2, -1.8, H + 0.8, w)
    O = (0, H); L_, Rr = (-R, 0), (R, 0)
    f.poly([O, L_, Rr], fill="#FFF8E1")
    _ell(f, (0, 0), R, 0.9, 180, 360, RED if mode == "circ" else K, 2.4 if mode == "circ" else 1.4)
    _ell(f, (0, 0), R, 0.9, 0, 180, RED if mode == "circ" else K, 1.6 if mode == "circ" else 1.1, "5,4")
    f.line(O, L_, K, 1.5); f.line(O, Rr, NAVY, 2.2)
    f.line((0, 0), Rr, GRAY, 1.2, "4,3"); f.dot((0, 0), K, 2.2)
    f.text(((0 + R) / 2, 0), r_lab, 0, -8, K, 13, True)
    f.text(_mid(O, Rr), l_lab, 14, 0, NAVY, 13, True)
    if mode == "path":
        A = (R * math.cos(math.radians(250)), 0.9 * math.sin(math.radians(250)))
        ps = []
        for i in range(41):
            t = i / 40; a = 250 + 360 * t; z = 2.2 * math.sin(math.pi * t)
            rr = R * (1 - z / H)
            ps.append((rr * math.cos(math.radians(a)), 0.9 * (1 - z / H) * math.sin(math.radians(a)) + z))
        for p, q in zip(ps, ps[1:]):
            front = math.sin(math.radians(math.degrees(math.atan2(p[1], p[0])))) < 0
            f.line(p, q, RED, 2.2, None if p[1] < 1.4 or p[0] < 0 else "4,3")
        f.dot(A, RED, 3); lab(f, A, "A", -6, 12, RED, 13)
    return f.svg()

def sector(deg, w=44, r_lab="12", arc_lab="8π", chord=False, tri=False, show_deg=True):
    """側面のおうぎ形（中心 O が上、左右対称）。chord で A と A' を結ぶ、tri で 30°-60°-90° の三角形"""
    r = 5.0; a1 = 270 - deg / 2; a2 = 270 + deg / 2
    O = (0, 0)
    P1 = (r * math.cos(math.radians(a1)), r * math.sin(math.radians(a1))); P2 = (r * math.cos(math.radians(a2)), r * math.sin(math.radians(a2)))
    xs = [P1[0], P2[0], -r * (1 if deg > 180 else 0), r * (1 if deg > 180 else 0)]
    f = Fig(min(xs + [-1]) - 1.4, max(xs + [1]) + 1.4, -r - 1.2, 1.4 if deg <= 180 else r + 1.0, w)
    f.arc(O, r, a1, a2, K, 1.5, fill="#FFF8E1")
    f.arc(O, r, a1, a2, NAVY, 2.4)
    f.arc(O, 0.9, a1, a2, RED, 1.4)
    if show_deg:
        f.text((0, -1.5), f"{deg}°" if isinstance(deg, int) else "?", 0, 0, RED, 13, True)
    f.text(_mid(O, P1), r_lab, -12, 0, K, 13, True)
    f.text((0, -r), arc_lab, 0, 14, NAVY, 13, True)
    lab(f, O, "O", 0, -12, K, 14)
    if chord or tri:
        f.line(P1, P2, RED, 2.6)
        lab(f, P1, "A", -10, 6, K, 14); lab(f, P2, "A'", 12, 6, K, 14)
    if tri:
        M = ((P1[0] + P2[0]) / 2, (P1[1] + P2[1]) / 2)
        f.line(O, M, GRAY, 1.4, "5,3"); rmark(f, M, P2, O, 0.35); lab(f, M, "M", 0, 14, K, 13)
    return f.svg()

# ---------------------------------------------------------------- さいころの表（6×6）
def dice_table(shade, w=38, size=10, hits=()):
    """shade(i, j) が真のマスを灰色。hits=[(i,j)] は赤丸"""
    f = Fig(-1, 6, -6, 1, w)
    for j in range(6):
        f.text((j + 0.5, 0.5), str(j + 1), 0, 0, K, size, True)
    for i in range(6):
        f.text((-0.5, -i - 0.5), str(i + 1), 0, 0, K, size, True)
        for j in range(6):
            f.poly([(j, -i), (j + 1, -i), (j + 1, -i - 1), (j, -i - 1)], fill="#555" if shade(i + 1, j + 1) else "#fff", col="#888", w=0.8)
            if (i + 1, j + 1) in hits:
                f.circle((j + 0.5, -i - 0.5), 0.36, RED, 1.8)
    return f.svg()

# ---------------------------------------------------------------- 箱ひげ図の選択肢
def boxplots(items, lo, hi, w=110, step=1):
    """items=[("⓪", (mn,q1,md,q3,mx)), ...] を上から並べ、下に目もり"""
    n = len(items)
    f = Fig(lo - 1.6, hi + 0.6, -1.6, n * 1.4, w)
    for k, (lb, (mn, q1, md, q3, mx)) in enumerate(items):
        y = (n - 1 - k) * 1.4 + 0.6
        f.text((lo - 0.9, y), lb, 0, 0, K, 13, True)
        f.line((mn, y), (q1, y), NAVY, 1.6); f.line((q3, y), (mx, y), NAVY, 1.6)
        for x in (mn, mx): f.line((x, y - 0.3), (x, y + 0.3), NAVY, 1.6)
        f.poly([(q1, y - 0.45), (q3, y - 0.45), (q3, y + 0.45), (q1, y + 0.45)], fill="#EEF4FB", col=NAVY, w=1.6)
        f.line((md, y - 0.45), (md, y + 0.45), RED, 2.2)
    f.line((lo, -0.3), (hi, -0.3), GRAY, 1)
    for v in range(lo, hi + 1, step):
        f.line((v, -0.3), (v, -0.45), GRAY, 1); f.text((v, -0.95), str(v), 0, 0, "#444", 11)
    return f.svg()

# ---------------------------------------------------------------- 道のりと時間のグラフ（往復するバス）
def bus_graph(D, tr, st, first, tmax, walk=None, w=110, marks=(), xt=None, dlab=None, ylab="（m）", hl=()):
    """バス：first 分に図書館（上）を出発、tr 分で駅（下）へ、st 分停車、もどって st 分停車…。
    walk=[(t0, d0, t1, d1, col)] 人の線。marks=[(t, d, "文字")]"""
    k = tmax * 0.55 / D
    _f = Fig(-tmax * 0.12, tmax * 1.06, -D * k * 0.16, D * k * 1.16, w)
    class _S:
        def line(self, a, b, *x): _f.line((a[0], a[1] * k), (b[0], b[1] * k), *x)
        def text(self, c, *x, **y): _f.text((c[0], c[1] * k), *x, **y)
        def dot(self, c, *x): _f.dot((c[0], c[1] * k), *x)
        def svg(self): return _f.svg()
    f = _S()
    sx = tmax; sy = D
    f.line((0, 0), (tmax, 0), K, 1.1); f.line((0, 0), (0, D * 1.1), K, 1.1)
    f.text((tmax, 0), "（分）", 0, 14, K, 11)
    f.text((0, D * 1.1), ylab, -14, 0, K, 11)
    ps = [(0, D), (first, D)]
    t = first
    while t < tmax:
        ps += [(t + tr, 0), (t + tr + st, 0), (t + 2 * tr + st, D), (t + 2 * tr + 2 * st, D)]
        t += 2 * (tr + st)
    ps = [(min(x, tmax), y) for x, y in ps]
    for p, q in zip(ps, ps[1:]):
        if p[0] < tmax:
            f.line(p, q, NAVY, 1.8)
    f.line((0, D), (tmax, D), "#bbb", 0.8, "3,3")
    f.text((0, D), dlab or str(D), -16, 0, K, 11)
    for x in (xt or []):
        f.line((x, 0), (x, -D * 0.02), K, 1); f.text((x, 0), str(x), 0, 13, K, 10.5)
    for (t0, d0, t1, d1, col) in (walk or []):
        f.line((t0, d0), (t1, d1), col, 2.4)
    for (t, d, s) in marks:
        f.dot((t, d), RED, 3.4)
        if s: f.text((t, d), s, 0, -10, RED, 12, True)
    return f.svg()

def quart_row(vals, w=130):
    """小さい順の値を箱で並べ、前半・後半に分けて、第1四分位数・中央値・第3四分位数をしめす（偶数個・奇数個どちらも）"""
    v = sorted(vals); n = len(v); h = n // 2
    lo = v[:h]; hi = v[h + (n % 2):]
    def med_idx(a, off):
        m = len(a)
        return (off + m // 2 - 1, off + m // 2) if m % 2 == 0 else (off + m // 2,)
    q1i = med_idx(lo, 0); q3i = med_idx(hi, h + (n % 2)); mi = (h - 1, h) if n % 2 == 0 else (h,)
    val = lambda ix: sum(v[i] for i in ix) / len(ix)
    fmt = lambda x: str(int(x)) if x == int(x) else str(x)
    f = Fig(-0.3, n + 0.3, -3.2, 2.6, w)
    cols = {}
    for ix, c in ((q1i, NAVY), (mi, RED), (q3i, GRN)):
        for i in ix: cols[i] = c
    for i, x in enumerate(v):
        c = cols.get(i)
        f.poly([(i + 0.05, 0), (i + 0.95, 0), (i + 0.95, 0.9), (i + 0.05, 0.9)], fill="#FFF8F0" if c else "#fff", col=c or "#7A8699", w=2.2 if c else 1)
        f.text((i + 0.5, 0.45), fmt(x), 0, 0, c or K, 12, True)
    def brace(a, b, t, c):
        f.line((a + 0.05, 1.3), (b - 0.05, 1.3), c, 1.5); f.line((a + 0.05, 1.3), (a + 0.05, 1.1), c, 1.5); f.line((b - 0.05, 1.3), (b - 0.05, 1.1), c, 1.5)
        f.text(((a + b) / 2, 1.85), t, 0, 0, c, 11.5, True)
    brace(0, h, f"前半 {h}個", NAVY); brace(h + (n % 2), n, f"後半 {len(hi)}個", GRN)
    for ix, c, name, xo in ((q1i, NAVY, "第1四分位数", 0), (mi, RED, "中央値", 0), (q3i, GRN, "第3四分位数", 0)):
        cx = (min(ix) + max(ix) + 1) / 2
        f.line((cx, -0.05), (cx, -0.7), c, 1.4)
        expr = f"({fmt(v[ix[0]])}＋{fmt(v[ix[1]])})÷2＝{fmt(val(ix))}" if len(ix) == 2 else fmt(val(ix))
        f.text((cx, -1.1), name, 0, 0, c, 11, True); f.text((cx, -1.75), expr, 0, 0, c, 11, True)
    return f.svg()

def tree3(levels=(("1", "6"), ("2", "5"), ("3", "4")), w=90, sums=False, hit=None):
    """3段の樹形図（各段から1つずつ選ぶ）。sums で右に和、hit(和) が真なら赤"""
    a, b, c = levels
    f = Fig(-0.5, 10.5 if sums else 8, -8.6, 0.6, w)
    y = 0; leaves = []
    for i, x in enumerate(a):
        ya = -2 - i * 4.2
        f.text((0.3, ya), x, 0, 0, NAVY, 14, True)
        for j, yv in enumerate(b):
            yb = ya + 1 - j * 2.1 + 0.05
            f.line((0.7, ya), (2.3, yb), GRAY, 1.1); f.text((2.7, yb), yv, 0, 0, NAVY, 14, True)
            for k, z in enumerate(c):
                yc = yb + 0.5 - k * 1.0
                s = int(x) + int(yv) + int(z)
                h = hit and hit(s)
                f.line((3.1, yb), (4.7, yc), RED if h else GRAY, 1.8 if h else 1.0); f.text((5.1, yc), z, 0, 0, RED if h else K, 13, True)
                f.text((6.9, yc), f"{x}・{yv}・{z}", 0, 0, RED if h else "#555", 11.5, bool(h))
                if sums:
                    f.text((9.2, yc), f"和 {s}", 0, 0, RED if h else "#555", 11.5, bool(h))
    return f.svg()

def bus_win(D, tr, st, first, ta, tb, w=110, walk=None, marks=(), ticks=()):
    """bus_graph の時間 ta〜tb の部分。ticks=[(t, "文字")]"""
    per = 2 * (tr + st)
    def pos(t):
        if t < first: return D
        p = (t - first) % per
        if p <= tr: return D - D * p / tr
        if p <= tr + st: return 0
        if p <= 2 * tr + st: return D * (p - tr - st) / tr
        return D
    bps = {ta, tb}
    k = 0
    while first + k * per <= tb:
        for d in (0, tr, tr + st, 2 * tr + st, per):
            t = first + k * per + d
            if ta < t < tb: bps.add(t)
        k += 1
    ts = sorted(bps)
    L = tb - ta; kk = L * 0.55 / D
    f = Fig(-L * 0.12, L * 1.06, -D * kk * 0.2, D * kk * 1.16, w)
    X = lambda t: t - ta
    f.line((0, 0), (L, 0), K, 1.1); f.line((0, 0), (0, D * kk * 1.1), K, 1.1)
    f.text((0, D * kk), "図書館", -20, 0, K, 10.5); f.text((0, 0), "駅", -12, 0, K, 10.5)
    f.line((0, D * kk), (L, D * kk), "#bbb", 0.8, "3,3")
    for a, b in zip(ts, ts[1:]):
        f.line((X(a), pos(a) * kk), (X(b), pos(b) * kk), NAVY, 1.8)
    for t, s in ticks:
        f.line((X(t), 0), (X(t), -D * kk * 0.02), K, 1); f.text((X(t), 0), s, 0, 13, K, 10)
    for (t0, d0, t1, d1, col) in (walk or []):
        f.line((X(t0), d0 * kk), (X(t1), d1 * kk), col, 2.4)
    for (t, d, s) in marks:
        f.dot((X(t), d * kk), RED, 3.6)
        if s: f.text((X(t), d * kk), s, 0, -11, RED, 12, True)
    return f.svg()

def sq_arc(w=60, a_lab="a", r_lab="r", mode="plain", ang=False):
    """正方形 ABCD（A 左下）と、A 中心・半径 AC の弧 CE（E は AB の延長上）。mode: plain / tri（△ABC）/ sector / triACE / shade"""
    a = 4.0; r = a * math.sqrt(2)
    A, B, C, D, E = (0, 0), (a, 0), (a, a), (0, a), (r, 0)
    f = Fig(-1.0, r + 0.9, -0.9, a + 0.8, w)
    if mode == "tri": f.poly([A, B, C], fill="#FFF3C4")
    if mode == "sector": f.arc(A, r, 0, 45, NAVY, 1.4, fill="#D6E4F7")
    if mode == "triACE": f.poly([A, C, E], fill="#FFF3C4")
    if mode in ("plain", "shade"):
        ps = [(r * math.cos(math.radians(t)), r * math.sin(math.radians(t))) for t in [45 - 45 * i / 30 for i in range(31)]]
        f.poly(ps, fill="#F4B6B6")
    f.poly([A, B, C, D], fill="none", col=K, w=1.5)
    f.line(B, E, K, 1.5); f.line(A, C, K, 1.3); f.line(C, E, K, 1.4)
    f.arc(A, r, 0, 45, K, 1.5)
    if mode == "triACE": f.line(C, B, RED, 2.2, "5,3"); rmark(f, B, E, C, 0.3)
    if mode == "tri": f.line(A, C, RED, 2.6); rmark(f, B, A, C, 0.3)
    for p, t, dx, dy in [(A, "A", -10, 8), (B, "B", 0, 14), (C, "C", 0, -10), (D, "D", -10, -6), (E, "E", 6, 14)]:
        lab(f, p, t, dx, dy, K, 14)
    seglab(f, A, D, a_lab, -12, 0, NAVY)
    f.text(_mid(A, C), r_lab, -8, -10, RED, 14, True)
    if ang:
        f.arc(A, 0.9, 0, 45, RED, 1.4); f.text((1.2, 0.45), "45°", 10, 0, RED, 12, True)
    return f.svg()

def cube_pyr(w=46, s_lab="4", oa_lab="√17", mode="plain", water=None):
    """容器：立方体 ABCD-EFGH の下の面 ABCD に、正四角すい O-ABCD（O が下）をつけた図。
    mode: plain / oh（△OAH）/ vol。water=水面の高さ（O からの、立方体部分の割合 0〜1 で ABCD より上）"""
    s, hp = 4.0, 3.0
    def P(x, y, z): return _p3(x, y, z)
    A, B, C, D = P(0, 0, hp), P(s, 0, hp), P(s, s, hp), P(0, s, hp)
    E, F, G, H_ = P(0, 0, hp + s), P(s, 0, hp + s), P(s, s, hp + s), P(0, s, hp + s)
    O = P(s / 2, s / 2, 0); Hc = P(s / 2, s / 2, hp)
    f = Fig(-1.4, s + 0.45 * s * math.cos(math.radians(28)) + 1.4, -1.0, hp + s + 0.45 * s * 0.47 + 0.8, w)
    if water is not None:
        z = hp + s * water
        f.poly([O, A, B], fill="#CFE6FA"); f.poly([O, B, C], fill="#BFDDF7")
        f.poly([A, B, P(s, 0, z), P(0, 0, z)], fill="#CFE6FA"); f.poly([B, C, P(s, s, z), P(s, 0, z)], fill="#BFDDF7")
        f.poly([P(0, 0, z), P(s, 0, z), P(s, s, z), P(0, s, z)], fill="#A9D0F2", col="#4A90D9", w=1.2)
    if mode == "oh": f.poly([O, A, Hc], fill="#FFF3C4")
    for p, q in [(A, B), (B, C), (O, A), (O, B), (O, C), (E, F), (F, G), (G, H_), (H_, E), (A, E), (B, F), (C, G)]:
        f.line(p, q, K, 1.5)
    for p, q in [(C, D), (D, A), (O, D), (D, H_)]:
        f.line(p, q, K, 1.1, "5,4")
    if mode == "oh":
        f.line(O, Hc, RED, 2.6); f.line(A, Hc, NAVY, 2.2); f.line(A, C, GRAY, 1, "3,3")
    if mode == "vol":
        f.line(O, Hc, RED, 2.6, "5,3")
    seglab(f, E, F, s_lab, 0, -10); seglab(f, O, A, oa_lab, -16, 4, NAVY)
    for p, t, dx, dy in [(A, "A", -12, 4), (B, "B", 8, 12), (C, "C", 12, 2), (D, "D", -10, -8), (E, "E", -12, 0), (F, "F", 8, 10), (G, "G", 10, -4), (H_, "H", -8, -10), (O, "O", 0, 14)] + ([(Hc, "I", 8, -6)] if mode == "oh" else []):
        lab(f, p, t, dx, dy, K, 13)
    return f.svg()
