# -*- coding: utf-8 -*-
"""r4 の図。文字は 15px（約11pt）以上。黒・濃紺・赤だけ。赤の所は線も太くする（白黒印刷用）。"""
import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "seichi"))
from svgfig import Fig, ang, onc, inter

NAVY, RED, GRAY, K = "#1B3A6B", "#C62828", "#888", "#111"
TS = 16  # 図の文字（px）

def _norm(a):
    return a % 360

def angmark(f, V, P, Q, r, col=NAVY, w=1.6, label=None, lr=None, size=TS, dbl=False):
    """∠PVQ の弧（小さいほう）とラベル"""
    a1, a2 = _norm(ang(V, P)), _norm(ang(V, Q))
    if (a2 - a1) % 360 > 180:
        a1, a2 = a2, a1
    f.arc(V, r, a1, a1 + (a2 - a1) % 360, col, w)
    if dbl:
        f.arc(V, r * 0.82, a1, a1 + (a2 - a1) % 360, col, w)
    if label:
        m = math.radians(a1 + ((a2 - a1) % 360) / 2)
        L = lr or r * 1.9
        f.text((V[0] + L * math.cos(m), V[1] + L * math.sin(m)), label, col=col, size=size, bold=True)

def rmark(f, V, P, Q, s, col=K):
    """直角マーク"""
    def u(a, b):
        d = math.hypot(b[0] - a[0], b[1] - a[1]); return ((b[0] - a[0]) / d, (b[1] - a[1]) / d)
    f.right(V, u(V, P), u(V, Q), s, col)

def lab(f, p, t, dx, dy, col=K, size=TS + 1):
    f.text(p, t, dx, dy, col=col, size=size, bold=True)

# ---------------------------------------------------------------- Ⅰ(ix) 円周角
def fig_ix(a_deg=78, f_deg=26, e_deg=262, ang13="13°", ang26="26°", answer=True, w=110):
    f = Fig(-1.25, 1.95, -1.2, 1.25, w)
    O = (0, 0); B = onc(O, 1, 180); C = onc(O, 1, 0); F = onc(O, 1, f_deg); A = onc(O, 1, a_deg); E = onc(O, 1, e_deg)
    D = inter(A, F, B, C)
    if answer:
        f.poly([A, B, D], fill="#EEF1F6")
    f.circle(O, 1, K, 1.6)
    f.line(B, D, K, 1.6)
    for p, q in [(A, B), (A, D), (B, F), (E, A), (E, F)] + ([(A, C)] if answer else []):
        f.line(p, q, K, 1.6)
    f.dot(O)
    angmark(f, E, A, F, 0.26, NAVY, 2.2, ang26, 0.46)
    angmark(f, B, C, F, 0.7, RED, 2.2, ang13, 1.02, dbl=True)
    if answer:
        angmark(f, B, A, F, 0.36, NAVY, 2.2, ang26, 0.56)
        angmark(f, A, C, F, 0.4, RED, 2.2, ang13, 0.74, dbl=True)
        rmark(f, A, B, C, 0.1)
        m = math.radians((ang(A, B) + ang(A, C)) / 2)
        f.text((A[0] + 0.3 * math.cos(m), A[1] + 0.3 * math.sin(m)), "90°", col=K, size=TS, bold=True)
    angmark(f, D, B, A, 0.3, K, 2.2, "x", 0.48)
    for p, t, dx, dy in [(A, "A", -4, -14), (B, "B", -14, 0), (C, "C", 6, 14), (F, "F", 12, -8), (E, "E", 0, 15), (O, "O", -13, 14), (D, "D", 8, 14)]:
        lab(f, p, t, dx, dy)
    return f.svg()

# ---------------------------------------------------------------- Ⅰ(xi) 箱ひげ図
def boxplot2(v5, lo=0, hi=30, w=120, lstep=5):
    mn, q1, md, q3, mx = v5
    u = (hi - lo) / 30
    f = Fig(lo - 1.5 * u, hi + 1.5 * u, -1.6 * u, 3.0 * u, w)
    f.line((lo, 0), (hi, 0), GRAY, 1.2)
    for v in range(lo, hi + 1, lstep):
        f.line((v, 0), (v, -0.35 * u), GRAY, 1.2); f.text((v, -1.05 * u), str(v), size=15, col="#444")
    for v in range(lo, hi + 1, 1):
        f.line((v, 0), (v, -0.15 * u), GRAY, 0.8)
    y = 1.5 * u
    f.line((mn, y), (q1, y), NAVY, 2); f.line((q3, y), (mx, y), NAVY, 2)
    for v in (mn, mx):
        f.line((v, y - 0.45 * u), (v, y + 0.45 * u), NAVY, 2)
    f.poly([(q1, y - 0.8 * u), (q3, y - 0.8 * u), (q3, y + 0.8 * u), (q1, y + 0.8 * u)], fill="#fff", col=NAVY, w=2)
    f.line((md, y - 0.8 * u), (md, y + 0.8 * u), RED, 3.2)
    return f.svg()

# ---------------------------------------------------------------- Ⅱ 黒板と円
def fig_ii_45(ab=6, w=70):
    h = ab / 2
    f = Fig(-h - 1.2, h + 1.2, -h - 1.0, 1.1, w)
    A, B, H, O = (-h, 0), (h, 0), (0, 0), (0, -h)
    f.poly([A, B, O], fill="#EEF1F6")
    f.line(A, B, K, 3); f.line(A, O, NAVY, 1.8); f.line(B, O, NAVY, 1.8); f.line(H, O, K, 1.3, "5,4")
    rmark(f, O, A, B, 0.45); rmark(f, H, B, O, 0.35)
    lab(f, A, "A", -12, -8); lab(f, B, "B", 12, -8); lab(f, H, "H", 0, -14); lab(f, O, "O", 0, 16)
    f.text(((A[0] + H[0]) / 2, 0), "3", 0, -14, NAVY, TS, True); f.text(((B[0] + H[0]) / 2, 0), "3", 0, -14, NAVY, TS, True)
    f.text((0, -h / 2), "3", 12, 0, NAVY, TS, True)
    f.text(((A[0] + O[0]) / 2, (A[1] + O[1]) / 2), "半径", -26, 6, RED, TS, True)
    return f.svg()

def fig_ii_60(ab=6, w=70):
    h = ab / 2; oh = h / math.sqrt(3)
    f = Fig(-h - 1.2, h + 1.2, -oh - 1.2, 1.1, w)
    A, B, H, O = (-h, 0), (h, 0), (0, 0), (0, -oh)
    f.poly([A, H, O], fill="#EEF1F6")
    f.line(A, B, K, 3); f.line(A, O, NAVY, 1.8); f.line(B, O, NAVY, 1.8); f.line(H, O, K, 1.6)
    rmark(f, H, A, O, 0.32)
    angmark(f, O, A, H, 0.45, RED, 2, "60°", 0.95)
    lab(f, A, "A", -12, -8); lab(f, B, "B", 12, -8); lab(f, H, "H", 0, -14); lab(f, O, "O'", 0, 17)
    f.text(((A[0] + H[0]) / 2, 0), "3", 0, -14, NAVY, TS, True)
    f.text(((A[0] + O[0]) / 2, (A[1] + O[1]) / 2), "半径", -22, 12, RED, TS, True)
    return f.svg()

def fig_ii_lines(ab=6, w=92):
    h = ab / 2
    rO = h * math.sqrt(2); cO = (0, -h)
    rP = 2 * h / math.sqrt(3); cP = (0, -h / math.sqrt(3))
    f = Fig(-rO - 0.4, rO + 4.4, cO[1] - rO - 0.5, 1.4, w)
    A, B, H = (-h, 0), (h, 0), (0, 0)
    f.circle(cO, rO, K, 1.3, "6,4"); f.circle(cP, rP, NAVY, 1.6)
    f.line(A, B, K, 3)
    C = (0, cP[1] - rP); D = (0, cO[1] - rO)
    E = (-h, cP[1] - math.sqrt(rP ** 2 - h ** 2)); Fp = (-h, cO[1] - math.sqrt(rO ** 2 - h ** 2))
    f.line(H, D, K, 1.4); f.line(A, Fp, K, 1.4)
    f.line(C, D, RED, 4); f.line(E, Fp, RED, 4)
    for p in (C, D, E, Fp, cO, cP):
        f.dot(p, K, 3)
    rmark(f, A, B, Fp, 0.35); rmark(f, H, B, D, 0.35)
    lab(f, A, "A", -12, -8); lab(f, B, "B", 12, -8); lab(f, H, "H", 8, -12)
    lab(f, C, "C", 12, 2); lab(f, D, "D", 12, 6); lab(f, E, "E", -13, 0); lab(f, Fp, "F", -13, 4)
    lab(f, cO, "O", 12, 0); lab(f, cP, "O'", 14, -2)
    # 寸法
    x0 = rO + 1.0
    def dim(y1, y2, t, col, x):
        f.line((x, y1), (x, y2), col, 1.4)
        f.line((x - 0.18, y1), (x + 0.18, y1), col, 1.4); f.line((x - 0.18, y2), (x + 0.18, y2), col, 1.4)
        f.text((x, (y1 + y2) / 2), t, 8, 0, col, 15, True, "start")
    dim(0, cP[1], "√3", K, x0 - 0.6)
    dim(cP[1], C[1], "2√3", NAVY, x0 - 0.6)
    dim(0, cO[1], "3", K, x0 + 1.9)
    dim(cO[1], D[1], "3√2", K, x0 + 1.9)
    f.line((0, cP[1]), (x0 - 0.6, cP[1]), GRAY, 0.8, "2,3"); f.line((0, C[1]), (x0 - 0.6, C[1]), GRAY, 0.8, "2,3")
    f.line((0, cO[1]), (x0 + 1.9, cO[1]), GRAY, 0.8, "2,3"); f.line((0, D[1]), (x0 + 1.9, D[1]), GRAY, 0.8, "2,3")
    return f.svg()

# ---------------------------------------------------------------- Ⅳ 放物線と直線
def _axes(f, x0, x1, y0, y1):
    f.line((x0, 0), (x1, 0), K, 1.2); f.line((0, y0), (0, y1), K, 1.2)
    f.text((x1, 0), "x", -2, 14, K, 15, True); f.text((0, y1), "y", 12, 6, K, 15, True)

def _parab(f, a, x0, x1, ymax, col=NAVY):
    pts = [(x / 20, a * (x / 20) ** 2) for x in range(int(x0 * 20), int(x1 * 20) + 1)]
    pts = [p for p in pts if p[1] <= ymax]
    for p, q in zip(pts, pts[1:]):
        f.line(p, q, col, 2)

def fig_iv_ab(a=0.5, b=4, xa=-2, xb=4, w=80):
    ya, yb = a * xa * xa, a * xb * xb
    f = Fig(-4.6, 6, -1.2, yb + 1.6, w)
    _axes(f, -4.6, 6, -1.2, yb + 1.6)
    _parab(f, a, -4.4, 4.4, yb + 1.2)
    f.line((-4.6, -4.6 + b), (yb + 1.4 - b, yb + 1.4), K, 1.6)
    A, B, C = (xa, ya), (xb, yb), (xb, ya)
    f.poly([A, B, C], fill="#EEF1F6", col=RED, w=2.6)
    rmark(f, C, A, B, 0.45)
    for p, t, dx, dy in [(A, "A(−2，2)", -40, -4), (B, "B(4，8)", -38, -6), (C, "C(4，2)", 34, 12)]:
        f.dot(p, K, 3); lab(f, p, t, dx, dy, K, 15)
    f.text(((xa + xb) / 2, ya), "6", 0, 14, RED, TS, True)
    f.text((xb, (ya + yb) / 2), "6", 12, 0, RED, TS, True)
    f.text((0, 0), "O", -10, 12, K, 15, True)
    return f.svg()

def fig_iv_area(a=0.5, b=4, xa=-2, xb=4, w=80):
    ya, yb = a * xa * xa, a * xb * xb
    f = Fig(-4.6, 6, -1.2, yb + 1.6, w)
    O, A, B, D = (0, 0), (xa, ya), (xb, yb), (0, b)
    f.poly([O, A, D], fill="#EEF1F6"); f.poly([O, B, D], fill="#D3DAE6")
    _axes(f, -4.6, 6, -1.2, yb + 1.6)
    _parab(f, a, -4.4, 4.4, yb + 1.2, "#999")
    f.line((-4.6, -4.6 + b), (yb + 1.4 - b, yb + 1.4), K, 1.6)
    f.line(O, A, NAVY, 1.8); f.line(O, B, NAVY, 1.8); f.line(O, D, RED, 3.4)
    f.line(A, (0, ya), K, 1.3, "4,3"); f.line(B, (0, yb), K, 1.3, "4,3")
    f.text((xa / 2, ya), "2", 0, 14, K, TS, True); f.text((xb / 2, yb), "4", 0, -12, K, TS, True)
    for p, t, dx, dy in [(A, "A", -14, -4), (B, "B", 14, 4), (D, "D", -14, -6)]:
        f.dot(p, K, 3); lab(f, p, t, dx, dy, K, 15)
    f.text((0, b / 2), "4", 12, 4, RED, TS, True)
    f.text((0, 0), "O", 10, 12, K, 15, True)
    return f.svg()

# ---------------------------------------------------------------- Ⅴ 直方体
def _P3(x, y, z, k=0.5, deg=35):
    a = math.radians(deg)
    return (x + k * y * math.cos(a), z + k * y * math.sin(a))

def fig_v(ab=4, ad=4, ae=5, mode="af", w=62):
    P = _P3
    E, F, G, H = P(0, 0, 0), P(ab, 0, 0), P(ab, ad, 0), P(0, ad, 0)
    A, B, C, D = P(0, 0, ae), P(ab, 0, ae), P(ab, ad, ae), P(0, ad, ae)
    f = Fig(-1.2, ab + 0.5 * ad + 1.4, -1.0, ae + 0.5 * ad * 0.574 + 1.0, w)
    if mode == "af":
        f.poly([A, E, F], fill="#EEF1F6")
    if mode == "sec":
        f.poly([A, F, G, D], fill="#EEF1F6")
    for p, q in [(A, B), (B, C), (C, D), (D, A), (A, E), (B, F), (C, G), (E, F), (F, G)]:
        f.line(p, q, K, 1.5)
    for p, q in [(E, H), (H, G), (D, H)]:
        f.line(p, q, K, 1.2, "5,4")
    if mode == "af":
        f.line(A, F, RED, 3); rmark(f, E, A, F, 0.4)
    if mode == "sec":
        f.line(A, F, RED, 3); f.line(D, G, RED, 3, "7,4"); f.line(A, D, RED, 3); f.line(F, G, RED, 3)
    for p, t, dx, dy in [(A, "A", -12, -4), (B, "B", 4, -12), (C, "C", 12, -6), (D, "D", -4, -12), (E, "E", -12, 8), (F, "F", 6, 13), (G, "G", 13, 4), (H, "H", -13, -4)]:
        lab(f, p, t, dx, dy, K, 15)
    f.text(((A[0] + E[0]) / 2, (A[1] + E[1]) / 2), str(ae), -12, 0, NAVY, TS, True)
    f.text(((E[0] + F[0]) / 2, (E[1] + F[1]) / 2), str(ab), 0, 14, NAVY, TS, True)
    f.text(((F[0] + G[0]) / 2, (F[1] + G[1]) / 2), str(ad), 12, 6, NAVY, TS, True)
    return f.svg()

def fig_v_prism(ab=4, ad=4, ae=5, w=62):
    P = _P3
    E, F, G, H = P(0, 0, 0), P(ab, 0, 0), P(ab, ad, 0), P(0, ad, 0)
    A, D = P(0, 0, ae), P(0, ad, ae)
    f = Fig(-1.2, ab + 0.5 * ad + 1.4, -1.0, ae + 0.5 * ad * 0.574 + 1.0, w)
    f.poly([A, F, G, D], fill="#EEF1F6")
    for p, q in [(A, E), (E, F), (A, F), (F, G), (G, D), (D, A)]:
        f.line(p, q, K, 1.6)
    for p, q in [(E, H), (H, G), (D, H)]:
        f.line(p, q, K, 1.2, "5,4")
    rmark(f, E, A, F, 0.4)
    for p, t, dx, dy in [(A, "A", -12, -4), (D, "D", -4, -12), (E, "E", -12, 8), (F, "F", 6, 13), (G, "G", 13, 4), (H, "H", -13, -4)]:
        lab(f, p, t, dx, dy, K, 15)
    f.text(((A[0] + E[0]) / 2, (A[1] + E[1]) / 2), str(ae), -12, 0, NAVY, TS, True)
    f.text(((E[0] + F[0]) / 2, (E[1] + F[1]) / 2), str(ab), 0, 14, NAVY, TS, True)
    f.text(((F[0] + G[0]) / 2, (F[1] + G[1]) / 2), str(ad), 12, 6, NAVY, TS, True)
    f.text(((A[0] + G[0]) / 2, (A[1] + G[1]) / 2), "切り口", 0, 0, RED, 15, True)
    return f.svg()

# ================================================================ 2026年度 第2回
def _cent(*ps):
    return (sum(p[0] for p in ps) / len(ps), sum(p[1] for p in ps) / len(ps))

def fig_para(areas=("1", "2", "4", "5"), w=90, show=4):
    """平行四辺形 ABCD、E は CD の中点、G は AE と BD の交点。show：何個目の面積まで書くか"""
    B, C, D, A = (0, 0), (5, 0), (7, 4), (2, 4)
    E = _cent(C, D); G = inter(A, E, B, D)
    f = Fig(-0.8, 7.8, -0.8, 4.8, w)
    if show >= 4:
        f.poly([B, C, E, G], fill="#EEF1F6")
    f.poly([D, E, G], fill="#D3DAE6")
    for p, q in [(A, B), (B, C), (C, D), (D, A)]:
        f.line(p, q, K, 1.8)
    f.line(B, D, K, 1.5); f.line(A, E, K, 1.5)
    for p, t, dx, dy in [(A, "A", -8, -12), (B, "B", -12, 8), (C, "C", 8, 12), (D, "D", 10, -10), (E, "E", 14, 0), (G, "G", 2, 16)]:
        lab(f, p, t, dx, dy)
    pos = [_cent(D, E, G), _cent(A, D, G), _cent(A, B, G), _cent(B, C, E, G)]
    for i in range(min(show, 4)):
        f.text(pos[i], areas[i], 0, 0, RED if i in (0, 3) else NAVY, 18, True)
    return f.svg()

def fig_two_parab(t=2.0, a=1.0, c=-0.5, w=72, labels=True, tname=None):
    """y=ax² 上の A(−t, at²)、B(t, at²) と y=cx² 上の C(t, ct²)"""
    A, B, C = (-t, a * t * t), (t, a * t * t), (t, c * t * t)
    ymax = a * t * t + 1.2; ymin = c * t * t - 1.0
    f = Fig(-4.6, 4.2, ymin, ymax, w)
    _axes(f, -4.4, 4.0, ymin, ymax)
    _parab(f, a, -3.0, 3.0, ymax - 0.2)
    pts = [(x / 20, c * (x / 20) ** 2) for x in range(-64, 65)]
    pts = [p for p in pts if p[1] >= ymin + 0.2]
    for p, q in zip(pts, pts[1:]):
        f.line(p, q, NAVY, 2)
    f.line(A, B, RED, 2.6); f.line(B, C, RED, 2.6); f.line(A, C, K, 1.6)
    rmark(f, B, A, C, 0.3)
    for p, s, dx, dy in [(A, "A", -14, -8), (B, "B", 12, -8), (C, "C", 12, 6)]:
        f.dot(p, K, 3)
        lab(f, p, s, dx, dy, K, 15)
    if labels:
        f.text(A, "(−2，4)", -10, 14, K, 15, True, "end") if t == 2 else None
        f.text(B, "(2，4)", 6, 12, K, 15, True, "start") if t == 2 else None
        f.text(C, "(2，−2)", 10, 14, K, 15, True, "start") if t == 2 else None
    f.text((0, 0), "O", -10, 12, K, 15, True)
    return f.svg()

def fig_oah(w=60, oa="5", ah="3√2"):
    """正四角錐の高さ：直角三角形 OAH（OA=5、AH=3√2）"""
    O, A, H = (0, 4), (-3.2, 0), (0, 0)
    f = Fig(-4.6, 1.6, -1.0, 4.8, w)
    f.poly([O, A, H], fill="#EEF1F6", col=K, w=1.8)
    rmark(f, H, A, O, 0.35)
    lab(f, O, "O", 0, -12); lab(f, A, "A", -12, 6); lab(f, H, "H", 10, 8)
    f.text(_cent(O, A), oa, -14 - 4 * (len(oa) - 1), -2, NAVY, TS, True)
    f.text(_cent(A, H), ah, 0, 16, NAVY, TS, True)
    f.text(_cent(O, H), "高さ", 22, 0, RED, TS, True)
    return f.svg()

def fig_net(base=6, h=4, w=70, hlab="4"):
    """底面 ABCD と、BC で開いた側面 O'BC。O'A が最短の糸"""
    s = base
    A, B, C, D = (0, 0), (s, 0), (s, s), (0, s)
    M = (s, s / 2); O2 = (s + h, s / 2)
    f = Fig(-1.0, s + h + 1.2, -1.2, s + 1.0, w)
    f.poly([A, B, C, D], fill="#fff", col=K, w=1.6)
    f.poly([B, O2, C], fill="#EEF1F6", col=K, w=1.6)
    f.line(A, O2, RED, 2.8)
    f.line(M, O2, NAVY, 1.4, "5,4")
    f.line(A, (s + h, 0), GRAY, 1, "3,3"); f.line((s + h, 0), O2, GRAY, 1, "3,3")
    rmark(f, (s + h, 0), A, O2, 0.35, GRAY)
    for p, t, dx, dy in [(A, "A", -12, 8), (B, "B", -6, 16), (C, "C", -12, -8), (D, "D", -12, -8), (O2, "O'", 14, -4)]:
        lab(f, p, t, dx, dy)
    f.text(((s + s + h) / 2, s / 2), hlab, 0, -10, NAVY, TS, True)
    f.text((s / 2, 0), str(s), 0, 16, K, TS, True)
    f.text((s + h, s / 4), str(s // 2), 12, 0, GRAY, TS, True, "start")
    f.text(((s + h) / 2, 0), "", 0, 0)
    return f.svg()


# ================================================================ 2025-1
def fig_bus(mode="ii", w=96):
    """Ⅳ バスと智子さんのグラフ。y は 100m 単位。
    mode="ii"：行き（0〜36分）と交点。mode="iii"：帰り（140〜170分）を重ねる"""
    f = Fig(-5.5, 45, -3.6, 26.5, w)
    f.line((0, 0), (38, 0), K, 1.2); f.line((0, 0), (0, 26), K, 1.2)
    f.text((38, 0), "（分）", 4, 0, K, 14, False, "start")
    f.text((0, 26), "（m）", -6, -2, K, 14, False, "end")
    f.line((0, 24), (38, 24), GRAY, 0.8, "3,3")
    f.text((0, 24), "2400", -5, 0, K, 15, True, "end")
    f.text((0, 0), "0", -6, 10 if mode == "ii" else -4, K, 15, True, "end")
    if mode == "ii":
        bus = [(0, 24), (6, 0), (10, 0), (16, 24), (20, 24), (26, 0), (30, 0), (36, 24)]
        ticks = [6, 10, 16, 20, 26, 30, 36]
        me = [(0, 0), (30, 24)]
        tl = {}
    else:
        bus = [(0, 24), (6, 0), (10, 0), (16, 24), (20, 24), (26, 0), (30, 0), (36, 24)]
        ticks = [10, 20, 30]
        me = [(0, 24), (30, 0)]
    for p, q in zip(bus, bus[1:]):
        f.line(p, q, NAVY, 2.2)
    f.line(me[0], me[1], RED, 3.0)
    for t in ticks:
        f.line((t, 0), (t, -0.5), K, 1)
        lb = str(t) if mode == "ii" else str(140 + t)
        f.text((t, 0), lb, 0, 16, K, 14, False)
    if mode == "ii":
        X = (5, 4)
        f.line((5, 0), X, GRAY, 1, "3,3")
        f.text((5, 0), "5", 0, 30, RED, 15, True)
        f.dot(X, RED, 4.5)
        f.text((30, 24), "智子", 0, -12, RED, 15, True)
        f.text((13, 12), "バス", -24, 0, NAVY, 15, True)
    else:
        f.line((0, 0), (0, -0.5), K, 1); f.text((0, 0), "140", 0, 16, K, 14, False)
        pts = [(0, 24), (40 / 3, 40 / 3), (25, 4), (30, 0)]
        for i, p in enumerate(pts, 1):
            f.dot(p, RED, 4.5)
            f.text(p, "①②③④"[i - 1], 14, -10, RED, 16, True)
        f.text((0, 0), "（8時からの分）", -4, 34, K, 13, False, "start")
    return f.svg()

def fig_cone_net(R=12, deg=90, r=3, chord=True, w=60):
    """円すいの展開図（側面のおうぎ形）。chord=True で AA' を赤で結ぶ"""
    O = (0, 0)
    a1, a2 = 90 - deg / 2 + 0.0, 90 + deg / 2
    A = onc(O, R, a1); A2 = onc(O, R, a2)
    f = Fig(-R * 0.85, R * 0.85, -1.5, R + 1.8, w)
    f.arc(O, R, a1, a2, K, 1.8, fill="#EEF1F6")
    f.line(O, A, K, 1.8); f.line(O, A2, K, 1.8)
    angmark(f, O, A, A2, R * 0.16, NAVY, 2, f"{deg}°", R * 0.32)
    if chord:
        f.line(A, A2, RED, 3.0)
        f.text(((A[0] + A2[0]) / 2, (A[1] + A2[1]) / 2), "最短", 0, 16, RED, TS, True)
    f.text(((O[0] + A[0]) / 2, (O[1] + A[1]) / 2), str(R), 12, 4, K, TS, True)
    f.text(((O[0] + A2[0]) / 2, (O[1] + A2[1]) / 2), str(R), -12, 4, K, TS, True)
    f.text((0, R), f"弧＝{2*r}π", 0, -12, NAVY, TS, True)
    lab(f, O, "O", 0, 14); lab(f, A, "A", 10, 4); lab(f, A2, "A'", -12, 4)
    return f.svg()


# ================================================================ 2025-2
def fig_sq_sector(w=70):
    """Ⅱ 正方形 ABCD と、A 中心・半径 AC のおうぎ形 ACE。斜線部＝おうぎ形−△ACE"""
    A, B, C, D = (0, 0), (1, 0), (1, 1), (0, 1)
    r = math.sqrt(2); E = (r, 0)
    f = Fig(-0.25, 1.65, -0.28, 1.2, w)
    pts = [onc(A, r, 45 - i * 45 / 30) for i in range(31)]
    f.poly(pts, fill="#c9c9c9", col="none")
    f.poly([A, B, C, D], fill="none", col=K, w=1.6)
    f.line(A, C, K, 1.6); f.line(C, E, RED, 2.6); f.line(B, E, K, 1.6)
    f.arc(A, r, 0, 45, RED, 2.6)
    f.line(C, B, NAVY, 2.4, "6,4")
    angmark(f, A, B, C, 0.28, NAVY, 2, "45°", 0.5)
    rmark(f, B, A, C, 0.08)
    for p, t, dx, dy in [(A, "A", -10, 8), (B, "B", -2, 16), (C, "C", 0, -12), (D, "D", -10, -6), (E, "E", 10, 10)]:
        lab(f, p, t, dx, dy)
    f.text((1, 0.5), "45", -16, 0, NAVY, TS, True)
    f.text((0.5, 0.5), "r", -10, -8, K, TS, True)
    return f.svg()

def fig_pl(b=2, xa=-1, xb=2, mode="area", sy=1.0, w=70):
    """Ⅳ y＝x² と y＝x＋b。mode="area"：△OAB を y 軸で2つに分ける。mode="ratio"：AC：CB を x 座標の比で見る"""
    Y = lambda y: y * sy
    x0, x1 = xa - 1.2, xb + 1.0
    ytop = xb * xb + 1.2
    f = Fig(x0, x1, -0.9 * max(1, sy * 3), Y(ytop) + 0.6, w)
    f.line((x0, 0), (x1, 0), K, 1.2); f.line((0, -0.6 * max(1, sy * 3)), (0, Y(ytop) + 0.3), K, 1.2)
    f.text((x1, 0), "x", -4, 14, K, 15, True); f.text((0, Y(ytop) + 0.3), "y", 12, 6, K, 15, True)
    pts = [(t / 40, Y((t / 40) ** 2)) for t in range(int(x0 * 40), int(x1 * 40) + 1) if (t / 40) ** 2 <= ytop]
    for p, q in zip(pts, pts[1:]):
        f.line(p, q, NAVY, 2)
    A, B, C = (xa, Y(xa * xa)), (xb, Y(xb * xb)), (0, Y(b))
    if mode == "area":
        f.poly([(0, 0), A, C], fill="#d9d9d9", col=K, w=1.2)
        f.poly([(0, 0), C, B], fill="#EEF1F6", col=K, w=1.2)
    lx0, lx1 = xa - 0.8, xb + 0.6
    f.line((lx0, Y(lx0 + b)), (lx1, Y(lx1 + b)), K, 1.8)
    for p, t, dx, dy in [(A, "A", -12, -6), (B, "B", 12, 4), (C, "C", -12, -8)]:
        f.dot(p, K, 3.5); lab(f, p, t, dx, dy)
    f.text((0, 0), "O", -10, 12, K, 15, True)
    if mode == "area":
        f.text(C, str(b), 12, 6, RED, TS, True)
        f.text((xa / 2, 0), str(-xa), 0, 16, RED, TS, True)
        f.text((xb / 2, 0), str(xb), 0, 16, RED, TS, True)
        f.line((xa, A[1]), (xa, 0), GRAY, 1, "3,3"); f.line((xb, B[1]), (xb, 0), GRAY, 1, "3,3")
    else:
        f.line(A, (xa, 0), GRAY, 1.2, "4,3"); f.line(B, (xb, 0), GRAY, 1.2, "4,3")
        f.text((xa / 2, 0), "3", 0, 16, RED, TS, True); f.text((xb / 2, 0), "4", 0, 16, RED, TS, True)
    return f.svg()

def fig_circ25(step=2, w=72):
    """2025-2 Ⅰ(ix)。L・R は中心角140°、∠BQR＝38°、x＝∠LPB。step=1：70°、step=2：38°も"""
    f = Fig(-1.3, 1.35, -1.25, 1.3, w)
    O = (0, 0); L = onc(O, 1, 200); R = onc(O, 1, 340); B = onc(O, 1, 264); P = onc(O, 1, 112); Q = onc(O, 1, 50)
    f.circle(O, 1, K, 1.6)
    f.line(L, O, K, 1.4); f.line(O, R, K, 1.4)
    f.line(P, L, K, 1.6); f.line(P, B, K, 1.6); f.line(Q, B, K, 1.6); f.line(Q, R, K, 1.6)
    f.line(P, R, RED if step >= 1 else K, 2.2, "6,4")
    angmark(f, O, L, R, 0.2, K, 1.6, "140°", 0.42)
    if step == 1:
        angmark(f, P, L, R, 0.42, RED, 2.2, "70°", 0.66)
    if step >= 2:
        angmark(f, Q, B, R, 0.3, NAVY, 2.2, "38°", 0.56)
        angmark(f, P, B, R, 0.3, NAVY, 2.2, "38°", 0.56)
    angmark(f, P, L, B, 0.2, K, 1.8, "x", 0.34)
    f.dot(O)
    for p, t, dx, dy in [(P, "P", -6, -12), (Q, "Q", 10, -8), (L, "L", -12, 2), (R, "R", 12, 4), (B, "B", 0, 14), (O, "O", -6, -12)]:
        lab(f, p, t, dx, dy)
    return f.svg()

# ================================================================ 2024-1
def fig_par70(w=100):
    """2024-1 Ⅰ(ix) l∥m、70°と163°。三角形 XM1M2 の外角"""
    T = (1.0, 3.0); d1 = (math.cos(math.radians(250)), math.sin(math.radians(250)))
    u = 3 / math.sin(math.radians(70)); X = (T[0] + u * d1[0], 0)
    M1 = (T[0] + (1.4 / math.sin(math.radians(70))) * d1[0], 1.6)
    s = 1.6 / math.sin(math.radians(17)); M2 = (X[0] + s * math.cos(math.radians(17)), 1.6)
    f = Fig(-1.4, 6.6, -0.6, 3.5, w)
    f.line((-1.2, 3), (6.4, 3), K, 1.6); f.line((-1.2, 1.6), (6.4, 1.6), K, 1.6)
    f.text((6.4, 3), "l", 10, 0, K, TS, True); f.text((6.4, 1.6), "m", 12, 0, K, TS, True)
    f.poly([X, M1, M2], fill="#EEF1F6", col="none")
    f.line(T, X, K, 1.6); f.line(X, M2, K, 1.6)
    angmark(f, T, (-1, 3), X, 0.3, NAVY, 2, "70°", 0.62)
    angmark(f, M1, (-1, 1.6), X, 0.3, RED, 2.4, "70°", 0.66)
    angmark(f, M2, M1, X, 1.4, NAVY, 2, None)
    f.text((M2[0] - 2.0, 1.6 - 0.32), "17°", 0, 0, NAVY, TS, True)
    f.arc(M2, 0.22, 197 - 360, 0, K, 1.4); f.text(M2, "163°", 30, 20, K, TS, True)
    angmark(f, X, M1, M2, 0.32, K, 1.8, "x", 0.55)
    for p, t, dx, dy in [(X, "X", -4, 14), (M1, "M", 12, -10), (M2, "N", 4, -12)]:
        lab(f, p, t, dx, dy)
    return f.svg()

def fig_lines24(mode="base", w=72):
    """2024-1 Ⅳ。l：y＝x/2＋4、m：y＝−2x＋14。mode="ii"：P(0,1)、"iii"：P(6,0) と外側の正方形"""
    f = Fig(-1.6, 8.6, -1.4, 9.0, w)
    f.line((-1.4, 0), (8.4, 0), K, 1.2); f.line((0, -1.2), (0, 8.8), K, 1.2)
    f.text((8.4, 0), "x", -2, 14, K, 15, True); f.text((0, 8.8), "y", 12, 6, K, 15, True)
    A, B, C, O = (0, 4), (7, 0), (4, 6), (0, 0)
    if mode == "iii":
        Pp = (6, 0)
        f.poly([(0, 0), (6, 0), (6, 6), (0, 6)], fill="none", col=GRAY, w=1.2)
        f.line((0, 6), (6, 6), GRAY, 1.2, "4,3"); f.line((6, 0), (6, 6), GRAY, 1.2, "4,3")
        f.poly([A, C, Pp], fill="#d9d9d9", col=RED, w=2.4)
        for c, t in [((1.3, 5.3), "4"), ((5.3, 4.4), "6"), ((2.2, 1.3), "12")]:
            f.text(c, t, 0, 0, NAVY, TS, True)
    elif mode == "ii":
        Pp = (0, 1)
        f.poly([A, C, Pp], fill="#d9d9d9", col=RED, w=2.4)
        f.line(C, (0, 6), GRAY, 1, "3,3"); f.text((2, 6), "4", 0, -10, NAVY, TS, True)
        f.text((0, 2.5), "3", -12, 0, NAVY, TS, True)
    f.line((-1.4, -1.4 / 2 + 4), (8.4, 8.4 / 2 + 4), K, 1.8)
    f.line((2.6, 8.8), (7.6, -1.2), K, 1.8)
    f.text((8.0, 8.0), "l", 0, -12, K, TS, True); f.text((2.6, 8.8), "m", -12, 4, K, TS, True)
    pts = [(A, "A", -14, 0), (B, "B", 8, 14), (C, "C", 0, -14)]
    if mode in ("ii", "iii"):
        pts.append((Pp, "P", 12 if mode == "ii" else 4, 12 if mode == "ii" else 14))
    for p, t, dx, dy in pts:
        f.dot(p, K, 3.5); lab(f, p, t, dx, dy)
    f.text(O, "O", -10, 12, K, 15, True)
    return f.svg()

def fig_para24(w=66, dpts=True):
    """2024-1 Ⅴ。y＝−x²、A(−1,−1)、B(3,−9)、C(1,−1)。D の3つの位置"""
    sy = 0.6
    f = Fig(-4.4, 6.4, -10.2 * sy, 8.2 * sy, w)
    f.line((-4.2, 0), (6.2, 0), K, 1.2); f.line((0, -10 * sy), (0, 8 * sy), K, 1.2)
    f.text((6.2, 0), "x", -2, 14, K, 15, True); f.text((0, 8 * sy), "y", 12, 6, K, 15, True)
    pts = [(x / 20, -(x / 20) ** 2 * sy) for x in range(-62, 63) if (x / 20) ** 2 <= 9.6]
    for p, q in zip(pts, pts[1:]):
        f.line(p, q, NAVY, 2)
    A, B, C = (-1, -1 * sy), (3, -9 * sy), (1, -1 * sy)
    f.poly([A, B, C], fill="#EEF1F6", col=K, w=1.6)
    for p, t, dx, dy in [(A, "A", -14, 8), (B, "B", 12, 6), (C, "C", 12, -8)]:
        f.dot(p, K, 3.5); lab(f, p, t, dx, dy)
    if dpts:
        for (x, y), t, dx in [((1, -9), "D<tspan dy='4' font-size='12'>1</tspan>", -16), ((-3, 7), "D<tspan dy='4' font-size='12'>2</tspan>", -16), ((5, -9), "D<tspan dy='4' font-size='12'>3</tspan>", 14)]:
            D = (x, y * sy); f.dot(D, RED, 4.5); f.text(D, t, dx, -8, RED, TS, True)
        f.poly([A, (1, -9 * sy), B, C], fill="none", col=RED, w=1.2)
    f.text((0, 0), "O", 10, -10, K, 15, True)
    return f.svg()

def fig_rt(a="3", b="3", c="UR", n=("R", "M", "U"), w=46):
    """直角二等辺三角形：直角の頂点 n[1]、斜辺 n[0]n[2]"""
    P0, M, P2 = (0, 0), (3, 0), (3, 3)
    f = Fig(-0.9, 4.4, -0.9, 3.7, w)
    f.poly([P0, M, P2], fill="#EEF1F6", col=K, w=1.8)
    f.line(P0, P2, RED, 2.8)
    rmark(f, M, P0, P2, 0.35)
    f.text((1.5, 0), a, 0, 16, NAVY, TS, True); f.text((3, 1.5), b, 14, 0, NAVY, TS, True)
    f.text((1.5, 1.5), c, -16, -8, RED, TS, True)
    lab(f, P0, n[0], -12, 6); lab(f, M, n[1], 10, 8); lab(f, P2, n[2], 10, -6)
    return f.svg()

# ================================================================ 2024-2
def fig_tri24(w=80, ea=124, eb=137):
    """2024-2 Ⅰ(ix) l 上の2点 L、R と下の頂点 V。124°、137° のとなりの角"""
    L, R = (0, 2), (3.2, 2)
    a, b = math.radians(180 - ea), math.radians(180 - eb)
    # V：L から下向き右へ 56°、R から下向き左へ 43°
    t = (R[0] - L[0]) / (math.cos(a) + math.sin(a) * math.cos(b) / math.sin(b))
    V = (L[0] + t * math.cos(a), L[1] - t * math.sin(a))
    f = Fig(-1.4, 4.6, V[1] - 0.6, 3.0, w)
    f.line((-1.3, 2), (4.5, 2), K, 1.6); f.text((4.5, 2), "l", 8, -10, K, TS, True)
    f.poly([L, R, V], fill="#EEF1F6", col="none")
    ex = lambda P, Q, k: (P[0] + (P[0] - Q[0]) * k, P[1] + (P[1] - Q[1]) * k)
    f.line(ex(L, V, 0.45), V, K, 1.6); f.line(ex(R, V, 0.45), V, K, 1.6)
    angmark(f, L, (-1, 2), V, 0.24, K, 1.4)
    f.text(L, f"{ea}°", -30, 18, K, TS, True)
    angmark(f, R, (4.4, 2), V, 0.24, K, 1.4)
    f.text(R, f"{eb}°", 32, 18, K, TS, True)
    angmark(f, L, R, V, 0.32, RED, 2.4, f"{180 - ea}°", 0.62)
    angmark(f, R, L, V, 0.32, RED, 2.4, f"{180 - eb}°", 0.62)
    angmark(f, V, L, R, 0.3, K, 1.8, "x", 0.52)
    for p, t_, dx, dy in [(L, "L", -4, -12), (R, "R", 4, -12), (V, "V", 0, 14)]:
        lab(f, p, t_, dx, dy)
    return f.svg()

def _isect(p1, p2, p3, p4):
    return inter(p1, p2, p3, p4)

def fig_star24(mode=1, w=72):
    """2024-2 Ⅱ 6つの印の角。mode=1：三角形 TBY、mode=2：五角形"""
    S_ = 0.02
    pt = lambda x, y: (x * S_, -y * S_)
    L1, TR, B, T, BR, BL = pt(10, 50), pt(205, 15), pt(105, 215), pt(55, 15), pt(215, 180), pt(45, 175)
    Y = _isect(TR, B, T, BR)
    f = Fig(-0.3, 4.7, -4.7, 0.2, w)
    if mode == 1:
        f.poly([T, B, Y], fill="#d9d9d9", col="none")
    else:
        f.poly([L1, TR, Y, BR, BL], fill="#EEF1F6", col="none")
    for p, q in [(L1, TR), (TR, B), (B, T), (T, BR), (BR, BL), (BL, L1)]:
        f.line(p, q, K, 1.6)
    marks1 = [(T, B, BR), (B, TR, T)]
    marks2 = [(L1, TR, BL), (TR, L1, B), (BR, T, BL), (BL, BR, L1)]
    for V, P1, P2 in marks1:
        angmark(f, V, P1, P2, 0.28, RED if mode == 1 else GRAY, 2.4 if mode == 1 else 1.2)
    for V, P1, P2 in marks2:
        angmark(f, V, P1, P2, 0.28, NAVY if mode == 2 else GRAY, 2.4 if mode == 2 else 1.2)
    angmark(f, Y, T, B, 0.22, K, 1.6, "y", 0.42)
    f.dot(Y, K, 3)
    for p, t_, dx, dy in [(T, "T", -6, -10), (B, "B", 0, 14), (Y, "Y", 14, -10)]:
        lab(f, p, t_, dx, dy)
    return f.svg()

def fig_iv24(mode="ii", w=70):
    """2024-2 Ⅳ l：y＝2x＋6、m：y＝−x＋3。mode="ii"：△QOR−△PTR、"iii"：△OST の回転"""
    f = Fig(-4.2, 4.4, -1.4 if mode == "ii" else -3.6, 7.2, w)
    f.line((-4.0, 0), (4.2, 0), K, 1.2); f.line((0, -1.2 if mode == "ii" else -3.4), (0, 7.0), K, 1.2)
    f.text((4.2, 0), "x", -2, 14, K, 15, True); f.text((0, 7.0), "y", 12, 6, K, 15, True)
    P_, Q_, R_, S_, T_, O = (-1, 4), (-3, 0), (0, 6), (3, 0), (0, 3), (0, 0)
    if mode == "ii":
        f.poly([Q_, O, R_], fill="#EEF1F6", col="none")
        f.poly([P_, T_, R_], fill="#fff", col=RED, w=1.6, op=1)
        f.poly([P_, Q_, O, T_], fill="#d9d9d9", col=K, w=2.2)
        f.line(P_, (0, 4), GRAY, 1, "3,3"); f.text((-0.5, 4), "1", 0, -10, RED, TS, True)
    else:
        f.poly([O, S_, T_], fill="#d9d9d9", col=K, w=2.2)
        f.poly([O, S_, (0, -3)], fill="#f2f2f2", col=GRAY, w=1.2)
        f.line(T_, (0, -3), NAVY, 1, "4,3")
        f.text((0, 1.5), "3", -12, 0, NAVY, TS, True); f.text((1.5, 0), "3", 0, 16, NAVY, TS, True)
    f.line((-3.6, -1.2), (0.5, 7.0), K, 1.8); f.line((-3.8, 6.8), (4.2, -1.2), K, 1.8)
    pts = [(P_, "P", -12, -6), (Q_, "Q", -6, 14), (R_, "R", 12, 0), (S_, "S", 4, 14), (T_, "T", 12, -4)]
    if mode == "iii":
        pts = [(S_, "S", 4, 14), (T_, "T", 12, -4)]
    for p, t_, dx, dy in pts:
        f.dot(p, K, 3.5); lab(f, p, t_, dx, dy)
    f.text(O, "O", -10, 12, K, 15, True)
    return f.svg()


# ================================================================ 2023-1
def fig_rot23(w=64):
    """2023-1 Ⅳ(iii) △BOC を y 軸のまわりに回す。B(0,3)、O、C(−2,−1)"""
    B, O, C = (0, 3), (0, 0), (-2, -1); C2 = (2, -1)
    f = Fig(-3.0, 3.0, -2.0, 4.0, w)
    f.line((-2.8, 0), (2.8, 0), K, 1.0); f.line((0, -1.8), (0, 3.8), K, 1.0)
    f.text((2.8, 0), "x", -2, 14, K, 15, True); f.text((0, 3.8), "y", 12, 6, K, 15, True)
    f.poly([B, C, C2], fill="#EEF1F6", col=NAVY, w=1.4)
    f.poly([O, C, C2], fill="#fff", col=GRAY, w=1.2)
    f.poly([B, O, C], fill="#d9d9d9", col=RED, w=2.4)
    f.line(C, C2, NAVY, 1.4, "5,3")
    f.line((0, -1), C, GRAY, 1, "3,3")
    for p, t_, dx, dy in [(B, "B", 12, -4), (O, "O", 12, 4), (C, "C", -12, 8)]:
        f.dot(p, K, 3.5); lab(f, p, t_, dx, dy)
    f.text((-1, -1), "2", 0, 16, NAVY, TS, True)
    return f.svg()

def fig_para23(w=70):
    """2023-1 Ⅴ y＝x²、A(1,1)、B(2,4)、C(−2,4)、D(−3,9)。CB で2つに分ける"""
    sy = 0.45
    A, B, C, D = (1, 1 * sy), (2, 4 * sy), (-2, 4 * sy), (-3, 9 * sy)
    f = Fig(-4.6, 4.8, -0.8, 10.2 * sy, w)
    f.line((-4.0, 0), (3.2, 0), K, 1.2); f.line((0, -0.6), (0, 10 * sy), K, 1.2)
    f.text((3.2, 0), "x", -2, 14, K, 15, True); f.text((0, 10 * sy), "y", 12, 6, K, 15, True)
    pts = [(x / 20, (x / 20) ** 2 * sy) for x in range(-64, 64) if (x / 20) ** 2 <= 10]
    for p, q in zip(pts, pts[1:]):
        f.line(p, q, NAVY, 2)
    f.poly([A, B, C], fill="#d9d9d9", col=K, w=1.6)
    f.poly([B, D, C], fill="#EEF1F6", col=K, w=1.6)
    f.line(C, B, RED, 2.6)
    for p, t_, dx, dy in [(A, "A(1，1)", 34, 6), (B, "B(2，4)", 34, 0), (C, "C(−2，4)", -38, 4), (D, "D(−3，9)", -10, -12)]:
        f.dot(p, K, 3.5); f.text(p, t_, dx, dy, K, 15, True)
    f.text((0, 0), "O", -10, 12, K, 15, True)
    return f.svg()

def fig_cone_cut(w=52):
    """円すいを高さの半分で切る（断面の三角形）"""
    O, A, A2 = (0, 4), (-2.4, 0), (2.4, 0)
    M1, M2 = (-1.2, 2), (1.2, 2)
    f = Fig(-3.4, 3.6, -0.8, 4.6, w)
    f.poly([O, M1, M2], fill="#d9d9d9", col=K, w=1.6)
    f.poly([M1, A, A2, M2], fill="#EEF1F6", col=K, w=1.6)
    f.line(M1, M2, RED, 2.4)
    f.line(O, (0, 0), GRAY, 1, "3,3")
    f.text((0, 3), "1", 14, 4, NAVY, TS, True); f.text((0, 1), "1", 14, 0, NAVY, TS, True)
    f.text((-2.0, 3.0), "上", 0, 0, K, TS, True); f.text((-2.6, 1.0), "下", 0, 0, K, TS, True)
    lab(f, O, "O", 0, -12)
    return f.svg()


# ================================================================ 2023-2
def fig_ix23b(w=84, a=23, v=89):
    """2023-2 Ⅰ(ix) l 上の L（23°）と R（x）、下の交点 V（89°）。x は △LRV の外角"""
    L, R = (0, 2), (3.4, 2)
    r_in = math.radians(180 - a - v)
    da = (math.cos(math.radians(-a)), math.sin(math.radians(-a)))
    db = (math.cos(math.radians(180 + (180 - a - v))), math.sin(math.radians(180 + (180 - a - v))))
    V = inter(L, (L[0] + da[0], L[1] + da[1]), R, (R[0] + db[0], R[1] + db[1]))
    f = Fig(-1.4, 4.9, -0.7, 3.0, w)
    f.line((-1.3, 2), (4.8, 2), K, 1.6); f.text((-1.3, 2), "l", -8, -10, K, TS, True)
    f.line((-1.3, 0), (4.8, 0), K, 1.6); f.text((-1.3, 0), "m", -8, -10, K, TS, True)
    f.poly([L, R, V], fill="#EEF1F6", col="none")
    def seg(P0, d, y0, y1):
        t0, t1 = (y0 - P0[1]) / d[1], (y1 - P0[1]) / d[1]
        f.line((P0[0] + d[0] * t0, y0), (P0[0] + d[0] * t1, y1), K, 1.6)
    seg(L, da, 2.5, -0.4); seg(R, db, 2.6, -0.4)
    angmark(f, L, R, V, 0.5, RED, 2.4)
    f.text(L, f"{a}°", 66, 12, RED, TS, True)
    angmark(f, V, L, R, 0.26, RED, 2.4, f"{v}°", 0.55)
    below1 = (2 * V[0] - L[0], 2 * V[1] - L[1]); below2 = (2 * V[0] - R[0], 2 * V[1] - R[1])
    angmark(f, V, below1, below2, 0.22, K, 1.4, f"{v}°", 0.5)
    angmark(f, R, (4.8, 2), V, 0.3, K, 2.0, "x", 0.6)
    for p, t_, dx, dy in [(L, "L", -6, -12), (R, "R", -4, -12), (V, "V", -16, 2)]:
        lab(f, p, t_, dx, dy)
    return f.svg()

def fig_sq23(mode="i", w=66):
    """2023-2 Ⅳ ①y＝x、②y＝−2x＋4。P(4/3,4/3)、Q(2,0)"""
    O, P_, Q_ = (0, 0), (4 / 3, 4 / 3), (2, 0)
    lo = -1.9 if mode == "iii" else -0.7
    f = Fig(-0.8, 3.0, lo, 2.9, w)
    f.line((-0.7, 0), (2.9, 0), K, 1.2); f.line((0, lo + 0.1), (0, 2.8), K, 1.2)
    f.text((2.9, 0), "x", -2, 14, K, 15, True); f.text((0, 2.8), "y", 12, 6, K, 15, True)
    if mode == "i":
        f.poly([O, P_, Q_], fill="#d9d9d9", col=K, w=1.6)
        f.line(P_, (4 / 3, 0), RED, 2.2, "4,3")
        f.text((4 / 3, 0.66), "4/3", 22, 0, RED, TS, True); f.text((1, 0), "2", 0, 16, NAVY, TS, True)
    elif mode == "ii":
        t = 0.8
        f.poly([(t, t), (2 * t, t), (2 * t, 0), (t, 0)], fill="#d9d9d9", col=RED, w=2.2)
        for p, t_, dx, dy in [((t, t), "A", -14, -4), ((2 * t, t), "B", 10, -10), ((2 * t, 0), "C", 6, 14), ((t, 0), "D", -4, 14)]:
            f.dot(p, K, 3); lab(f, p, t_, dx, dy)
        f.text((t, t / 2), "t", -10, 0, NAVY, TS, True); f.text((1.5 * t, t), "t", 0, -12, NAVY, TS, True)
    else:
        P2 = (4 / 3, -4 / 3)
        f.poly([O, P_, Q_, P2], fill="#EEF1F6", col=NAVY, w=1.4)
        f.poly([O, P_, Q_], fill="#d9d9d9", col=K, w=1.6)
        f.line(P_, P2, RED, 2.2, "5,3")
        f.text((4 / 3, 0.66), "4/3", 22, 0, RED, TS, True)
        f.text((2 / 3, 0), "4/3", 0, 18, NAVY, TS, True); f.text((5 / 3, 0), "2/3", 4, 18, NAVY, TS, True)
    f.line((-0.6, -0.6), (2.6, 2.6), K, 1.6); f.line((0.5, 3.0), (2.4, -0.8), K, 1.6)
    f.text((2.6, 2.6), "①", 12, 6, K, TS, True); f.text((0.6, 2.8), "②", 16, 0, K, TS, True)
    for p, t_, dx, dy in [(P_, "P", -14, -4), (Q_, "Q", 12, -10)]:
        f.dot(p, K, 3.5); lab(f, p, t_, dx, dy)
    f.text(O, "O", -10, 12, K, 15, True)
    return f.svg()

def fig_par23b(mode="ii", w=70):
    """2023-2 Ⅴ y＝x²/4、A(−2,1)、B(6,9)、直線 y＝x＋3。mode="ii"：y 軸で分ける、"iii"：P(9,9)"""
    sy = 0.9
    A, B, C = (-2, 1 * sy), (6, 9 * sy), (0, 3 * sy)
    f = Fig(-3.6, 10.4, -1.2, 10.2 * sy, w)
    f.line((-3.4, 0), (10.2, 0), K, 1.2); f.line((0, -0.7), (0, 10 * sy), K, 1.2)
    f.text((10.2, 0), "x", -2, 14, K, 15, True); f.text((0, 10 * sy), "y", 12, 6, K, 15, True)
    pts = [(x / 10, (x / 10) ** 2 / 4 * sy) for x in range(-34, 64)]
    for p, q in zip(pts, pts[1:]):
        f.line(p, q, NAVY, 2)
    f.line((-3.0, 0), (7.0, 10 * sy), K, 1.6)
    if mode == "ii":
        f.poly([(0, 0), A, C], fill="#d9d9d9", col=K, w=1.6)
        f.poly([(0, 0), C, B], fill="#EEF1F6", col=K, w=1.6)
        f.line((0, 0), C, RED, 2.6)
        f.text((0, 1.5 * sy), "3", 10, 0, RED, TS, True)
        f.line(A, (-2, 0), GRAY, 1, "3,3"); f.line(B, (6, 0), GRAY, 1, "3,3")
        f.text((-1.1, 0), "2", 0, 16, NAVY, TS, True); f.text((3, 0), "6", 0, 16, NAVY, TS, True)
    else:
        Pp = (9, 9 * sy)
        f.line((0, 9 * sy), (10.2, 9 * sy), GRAY, 1.2, "5,3")
        f.poly([A, B, Pp], fill="#d9d9d9", col=K, w=1.6)
        f.line(B, Pp, RED, 2.6)
        f.line(A, (-2, 9 * sy), GRAY, 1, "3,3")
        f.text((7.5, 9 * sy), "p−6", 8, -14, RED, TS, True); f.text((-2, 5 * sy), "8", -12, 0, NAVY, TS, True)
        f.dot(Pp, K, 3.5); lab(f, Pp, "P", 12, 8)
    for p, t_, dx, dy in [(A, "A", -14, -6), (B, "B", -14 if mode == "ii" else -4, -6 if mode == "ii" else -16), (C, "C", 12, -6)]:
        if t_ == "C" and mode != "ii":
            continue
        f.dot(p, K, 3.5); lab(f, p, t_, dx, dy)
    f.text((0, 0), "O", 12, 12, K, 15, True)
    return f.svg()

def fig_cube23(mode="ii", w=58):
    """2023-2 Ⅵ 1辺4の立方体と三角すい A-DEB。mode="ii"：△DEB、"iii"：底面 △ABD と高さ AE"""
    off = (1.7, 1.3)
    A, B, F, E = (0, 4), (4, 4), (4, 0), (0, 0)
    sh = lambda p: (p[0] + off[0], p[1] + off[1])
    D, C, G, H = sh(A), sh(B), sh(F), sh(E)
    f = Fig(-1.0, 6.6, -0.9, 6.2, w)
    if mode == "ii":
        f.poly([D, E, B], fill="#d9d9d9", col=RED, w=2.4)
    else:
        f.poly([A, B, D], fill="#d9d9d9", col=K, w=1.6)
        f.line(A, E, RED, 2.6)
        f.line(D, E, GRAY, 1.2); f.line(B, E, GRAY, 1.2)
    for p, q in [(A, B), (B, F), (F, E), (E, A), (A, D), (D, C), (C, B), (C, G), (G, F)]:
        f.line(p, q, K, 1.4)
    for p, q in [(H, E), (H, D), (H, G)]:
        f.line(p, q, GRAY, 1.2, "4,3")
    if mode == "iii":
        f.text((0, 2), "4", -12, 0, RED, TS, True)
    else:
        f.text((2, 2), "4√2", 22, 12, RED, TS, True)
    for p, t_, dx, dy in [(A, "A", -12, -4), (B, "B", 12, 6), (C, "C", 10, -8), (D, "D", -10, -8),
                          (E, "E", -10, 10), (F, "F", 10, 10), (G, "G", 10, 4), (H, "H", -12, 0)]:
        lab(f, p, t_, dx, dy)
    return f.svg()
