# -*- coding: utf-8 -*-
"""r5 の図。角度の数字は図の外に出し、矢印でどの角かを指す。"""
import math, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "r4"))
from svgfig import Fig, ang, onc, inter

NAVY, RED, GRN, K, GRAY = "#1F3F73", "#CC0000", "#2E7D32", "#1a1a1a", "#888"
YEL, BLU, PUR = "#FFE08A", "#BFD7F2", "#8E44AD"
TS = 15

def _mid(*ps):
    return (sum(p[0] for p in ps) / len(ps), sum(p[1] for p in ps) / len(ps))

def arrow(f, a, b, col=K, w=1.3, head=7, gap=0):
    """a → b の矢印（数学座標）。gap は b の手前で止める長さ（px）"""
    (x1, y1), (x2, y2) = f.P(*a), f.P(*b)
    d = math.hypot(x2 - x1, y2 - y1) or 1
    ux, uy = (x2 - x1) / d, (y2 - y1) / d
    x2, y2 = x2 - ux * gap, y2 - uy * gap
    f.items.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2 - ux * head * 0.6:.1f}" y2="{y2 - uy * head * 0.6:.1f}" stroke="{col}" stroke-width="{w}"/>')
    px, py = -uy, ux
    p1 = (x2 - ux * head + px * head * 0.45, y2 - uy * head + py * head * 0.45)
    p2 = (x2 - ux * head - px * head * 0.45, y2 - uy * head - py * head * 0.45)
    f.items.append(f'<polygon points="{x2:.1f},{y2:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{col}"/>')

def angarc(f, V, P, Q, r, col=NAVY, w=2, fill=None, dbl=False):
    a1, a2 = ang(V, P) % 360, ang(V, Q) % 360
    if (a2 - a1) % 360 > 180:
        a1, a2 = a2, a1
    a2 = a1 + (a2 - a1) % 360
    if fill:
        f.arc(V, r, a1, a2, col, 0.8, fill=fill)
    f.arc(V, r, a1, a2, col, w)
    if dbl:
        f.arc(V, r * 0.78, a1, a2, col, w)
    m = math.radians((a1 + a2) / 2)
    return (V[0] + r * math.cos(m), V[1] + r * math.sin(m))

def angtag(f, V, P, Q, r, text, at, col=NAVY, fill=None, dbl=False, size=TS):
    """角の弧をかき、数字は at（数学座標）に置いて、弧まで矢印"""
    m = angarc(f, V, P, Q, r, col, 2, fill, dbl)
    f.text(at, text, 0, 0, col, size, True)
    # 文字の少し手前から矢印
    (tx, ty), (mx, my) = f.P(*at), f.P(*m)
    d = math.hypot(mx - tx, my - ty) or 1
    start = ((tx + (mx - tx) / d * 13 - f.p) / f.s + f.xmin, f.ymin + (f.H - f.p - (ty + (my - ty) / d * 13)) / f.s)
    arrow(f, start, m, col, 1.2, 7, 1)

def rmark(f, V, P, Q, s, col=K):
    def u(a, b):
        d = math.hypot(b[0] - a[0], b[1] - a[1]); return ((b[0] - a[0]) / d, (b[1] - a[1]) / d)
    f.right(V, u(V, P), u(V, Q), s, col)

def lab(f, p, t, dx, dy, col=K, size=TS + 1):
    f.text(p, t, dx, dy, col=col, size=size, bold=True)

def tick(f, a, b, n=1, col=RED, L=0.12):
    """辺 ab の真ん中に、等しい印（n 本）"""
    m = _mid(a, b); d = math.hypot(b[0] - a[0], b[1] - a[1])
    ux, uy = (b[0] - a[0]) / d, (b[1] - a[1]) / d
    for i in range(n):
        o = (i - (n - 1) / 2) * L * 0.6
        c = (m[0] + ux * o, m[1] + uy * o)
        f.line((c[0] - uy * L, c[1] + ux * L), (c[0] + uy * L, c[1] - ux * L), col, 1.8)

def seglab(f, a, b, t, dx=0, dy=0, col=NAVY, size=TS):
    f.text(_mid(a, b), t, dx, dy, col, size, True)

# ================================================================ 公式の図
def fig_enshu(w=62):
    """円周角の定理：同じ弧に対する円周角は等しい／中心角は円周角の2倍"""
    f = Fig(-1.5, 1.5, -1.35, 1.5, w)
    O = (0, 0); A = onc(O, 1, 215); B = onc(O, 1, 325); P = onc(O, 1, 100); Q = onc(O, 1, 40)
    f.circle(O, 1, K, 1.5)
    f.arc(O, 1, 215, 325, RED, 3.2)
    for X in (P, Q):
        f.line(X, A, K, 1.4); f.line(X, B, K, 1.4)
    f.line(O, A, NAVY, 1.4); f.line(O, B, NAVY, 1.4); f.dot(O)
    angtag(f, P, A, B, 0.3, "●", (-0.8, 1.3), RED, fill="#FBD5D5", size=11)
    angtag(f, Q, A, B, 0.3, "●", (1.35, 0.85), RED, fill="#FBD5D5", size=11)
    angtag(f, O, A, B, 0.2, "●●", (0.0, -0.62), RED, fill="#FBD5D5", size=10)
    for p, t, dx, dy in [(A, "A", -10, 8), (B, "B", 10, 8), (P, "P", 0, -12), (Q, "Q", 10, -8), (O, "O", 0, -11)]:
        lab(f, p, t, dx, dy, K, 14)
    f.text((0, -1.22), "弧AB", 0, 0, RED, 12, True)
    return f.svg()

def fig_nitohen(w=46):
    """二等辺三角形の底角"""
    f = Fig(-1.4, 1.4, -0.45, 2.15, w)
    A, B, C = (0, 1.9), (-1.0, 0), (1.0, 0)
    f.poly([A, B, C], fill="#fff", col=K, w=1.6)
    tick(f, A, B); tick(f, A, C)
    angarc(f, B, C, A, 0.3, "#E08A00", 2, fill="#FFE3B0")
    angarc(f, C, A, B, 0.3, "#E08A00", 2, fill="#FFE3B0")
    f.text((-0.55, -0.25), "底角", 0, 0, "#C06A00", 12, True)
    f.text((0.55, -0.25), "底角", 0, 0, "#C06A00", 12, True)
    f.text((0, 2.05), "頂角", 0, 0, K, 11, False)
    return f.svg()

def fig_sanhei(w=50):
    """三平方の定理 a²＋b²＝c²"""
    f = Fig(-0.5, 3.6, -0.6, 2.6, w)
    C, B, A = (0, 0), (3, 0), (0, 2)
    f.poly([A, B, C], fill="#EEF4FB", col=K, w=1.6)
    rmark(f, C, A, B, 0.25)
    f.line(A, B, RED, 3)
    f.text((-0.25, 1.0), "a", 0, 0, NAVY, 16, True)
    f.text((1.5, -0.32), "b", 0, 0, NAVY, 16, True)
    f.text((1.75, 1.3), "c", 0, 0, RED, 17, True)
    f.text((2.5, 1.9), "斜辺", 0, 0, RED, 12, True)
    arrow(f, (2.3, 1.78), (1.9, 0.78), RED, 1.2, 7)
    f.text((0.55, 0.38), "直角", 0, 0, K, 10, False)
    return f.svg()

def fig_tokubetsu(w=86):
    """特別な直角三角形 1：1：√2 と 1：2：√3"""
    f = Fig(-0.4, 5.3, -0.6, 2.2, w)
    A, B, C = (0, 0), (1.7, 0), (0, 1.7)
    f.poly([A, B, C], fill="#EEF4FB", col=K, w=1.5); rmark(f, A, B, C, 0.2)
    angtag(f, B, A, C, 0.4, "45°", (2.1, 0.9), NAVY)
    f.text((0.85, -0.3), "1", 0, 0, K, 15, True); f.text((-0.25, 0.85), "1", 0, 0, K, 15, True)
    f.text((1.0, 1.05), "√2", 0, 0, RED, 15, True)
    D, E, F = (2.9, 0), (2.9 + 1.2 * math.sqrt(3), 0), (2.9, 1.2)
    f.poly([D, E, F], fill="#EEF4FB", col=K, w=1.5); rmark(f, D, E, F, 0.2)
    angtag(f, E, D, F, 0.5, "30°", (5.1, 0.85), NAVY)
    angtag(f, F, D, E, 0.3, "60°", (3.6, 1.75), RED)
    f.text((2.9 + 0.6 * math.sqrt(3), -0.3), "√3", 0, 0, K, 15, True)
    f.text((2.65, 0.6), "1", 0, 0, K, 15, True)
    f.text((4.15, 0.85), "2", 0, 0, RED, 15, True)
    return f.svg()

# ================================================================ 2026-1 Ⅰ(ix) 円周角
def _ix_pts(a_deg=78, f_deg=26, e_deg=262):
    O = (0, 0); B = onc(O, 1, 180); C = onc(O, 1, 0); F = onc(O, 1, f_deg); A = onc(O, 1, a_deg); E = onc(O, 1, e_deg)
    D = inter(A, F, B, C)
    return O, A, B, C, D, E, F

def fig_ix5(step=0, w=78):
    """step 0：問題の図に名前。1：直径→90°。2：26°を移す。3：13°を移す。4：三角形 ABD"""
    O, A, B, C, D, E, F = _ix_pts()
    f = Fig(-1.55, 2.05, -1.3, 1.45, w)
    if step == 4:
        f.poly([A, B, D], fill="#FFF3C4")
    f.circle(O, 1, K, 1.5)
    f.line(B, D, K, 1.5)
    for p, q in [(A, B), (A, D), (B, F), (E, A), (E, F)]:
        f.line(p, q, K, 1.5)
    if step >= 1:
        f.line(A, C, K, 1.5)
    f.dot(O)
    if step == 1:
        f.line(B, C, RED, 3)
        rmark(f, A, B, C, 0.11, RED)
        f.text((-0.2, 1.33), "90°", 0, 0, RED, TS, True)
        arrow(f, (-0.12, 1.24), (A[0] - 0.02, A[1] - 0.14), RED, 1.2, 7)
        f.text((0.5, -0.13), "直径", 0, 0, RED, 13, True)
    # 26°（E）
    if step in (0, 2):
        angtag(f, E, A, F, 0.26, "26°", (0.45, -1.15), NAVY, fill="#D6E4F7")
    if step == 2:
        angtag(f, B, A, F, 0.34, "26°", (-1.4, 0.75), NAVY, fill="#D6E4F7")
        f.arc((0, 0), 1, 26, 78, NAVY, 4)
        f.text((0.95, 0.85), "弧AF", 0, 0, NAVY, 12, True)
    # 13°（B）
    if step in (0, 3):
        angtag(f, B, C, F, 0.6, "13°", (-0.9, -0.55), RED, fill="#FBD5D5")
    if step == 3:
        angtag(f, A, C, F, 0.35, "13°", (0.75, 1.25), RED, fill="#FBD5D5")
        f.arc((0, 0), 1, 0, 26, RED, 4)
        f.text((1.22, 0.25), "弧CF", 0, 0, RED, 12, True)
    if step == 4:
        angtag(f, B, C, A, 0.3, "26°+13°", (-1.15, 0.85), NAVY, size=13)
        angtag(f, A, B, D, 0.18, "90°+13°", (0.55, 1.32), RED, size=13)
    angtag(f, D, B, A, 0.32, "x", (1.85, 0.45), K)
    for p, t, dx, dy in [(A, "A", -4, -12), (B, "B", -13, 0), (C, "C", 4, 13), (F, "F", 12, -6), (E, "E", 0, 13), (O, "O", -10, 12), (D, "D", 6, 13)]:
        lab(f, p, t, dx, dy, K, 14)
    return f.svg()

# ================================================================ 2026-1 Ⅱ 黒板
def fig_ii_enshu(w=60):
    """AB を弦とする円。45° の点 P がどこにあっても同じ角"""
    h = 3; r = h * math.sqrt(2); c = (0, -h)
    f = Fig(-r - 0.6, r + 0.6, c[1] - r - 0.5, 1.2, w)
    A, B = (-h, 0), (h, 0)
    f.circle(c, r, K, 1.2, "6,4")
    f.line(A, B, K, 3.5)
    for deg, lx in [(215, "P"), (270, "P"), (320, "P")]:
        P = onc(c, r, deg)
        f.line(P, A, NAVY, 1.2); f.line(P, B, NAVY, 1.2); f.dot(P)
        angarc(f, P, A, B, 0.6, RED, 2, fill="#FBD5D5")
        lab(f, P, lx, 0, 13, K, 13)
    f.text((0, c[1] - r - 0.15), "どこでも 45°", 0, 0, RED, 12, True)
    lab(f, A, "A", -10, -8, K, 14); lab(f, B, "B", 10, -8, K, 14)
    f.text((0, 0), "黒板 6m", 0, -10, K, 12, True)
    return f.svg()

def fig_ii45(w=58):
    h = 3
    f = Fig(-h - 1.0, h + 1.6, -h - 1.0, 1.0, w)
    A, B, H, O = (-h, 0), (h, 0), (0, 0), (0, -h)
    f.poly([A, B, O], fill="#EEF4FB")
    f.line(A, B, K, 3); f.line(A, O, RED, 2.4); f.line(B, O, NAVY, 1.6); f.line(H, O, K, 1.2, "5,4")
    rmark(f, O, A, B, 0.4, RED)
    angtag(f, O, A, B, 0.6, "90°", (2.6, -2.6), RED)
    lab(f, A, "A", -10, -8, K, 14); lab(f, B, "B", 10, -8, K, 14); lab(f, H, "H", 0, -12, K, 14); lab(f, O, "O", 0, 14, K, 14)
    seglab(f, A, H, "3", 0, -12, NAVY); seglab(f, H, B, "3", 0, -12, NAVY)
    f.text((-2.3, -1.6), "半径", 0, 0, RED, 13, True)
    return f.svg()

def fig_ii60(w=58):
    h = 3; oh = h / math.sqrt(3)
    f = Fig(-h - 1.0, h + 1.8, -oh - 1.2, 1.0, w)
    A, B, H, O = (-h, 0), (h, 0), (0, 0), (0, -oh)
    f.poly([A, H, O], fill="#EEF4FB")
    f.line(A, B, K, 3); f.line(A, O, RED, 2.4); f.line(B, O, NAVY, 1.6); f.line(H, O, K, 1.6)
    rmark(f, H, A, O, 0.3)
    angtag(f, O, A, H, 0.45, "60°", (2.0, -1.5), RED, fill="#FBD5D5")
    lab(f, A, "A", -10, -8, K, 14); lab(f, B, "B", 10, -8, K, 14); lab(f, H, "H", 0, -12, K, 14); lab(f, O, "O'", 0, 15, K, 14)
    seglab(f, A, H, "3", 0, -12, NAVY)
    f.text((-2.2, -1.2), "半径", 0, 0, RED, 13, True)
    return f.svg()

def fig_ii_ae(w=60):
    """端 A の正面：△ABE（60°）と △ABF（45°）。図4と同じ向き（A 左上、B 右上、E・F は A の下）"""
    f = Fig(-1.4, 7.6, -6.9, 1.0, w)
    A, B = (0, 0), (6, 0); E = (0, -2 * math.sqrt(3)); F = (0, -6)
    f.poly([A, B, E], fill="#EEF4FB")
    f.line(A, B, K, 3); f.line(A, F, K, 1.6); f.line(B, E, NAVY, 1.6); f.line(B, F, K, 1.3, "5,4")
    f.line(A, E, RED, 3)
    rmark(f, A, B, F, 0.4)
    angtag(f, E, A, B, 0.6, "60°", (2.3, -4.6), RED, fill="#FBD5D5")
    angtag(f, F, A, B, 0.8, "45°", (2.6, -6.4), NAVY)
    lab(f, A, "A", -10, -8, K, 14); lab(f, B, "B", 10, -8, K, 14); lab(f, E, "E", -12, 0, K, 14); lab(f, F, "F", -12, 4, K, 14)
    seglab(f, A, B, "6", 0, -12, NAVY)
    return f.svg()

# ================================================================ 2026-1 Ⅴ 直方体（平面の図は立体と同じ向き）
def fig_face_abfe(w=46):
    """面 ABFE を正面から（A 左上、B 右上、E 左下、F 右下）"""
    f = Fig(-1.2, 5.4, -1.0, 6.0, w)
    A, B, F, E = (0, 5), (4, 5), (4, 0), (0, 0)
    f.poly([A, E, F], fill="#FFF3C4")
    f.poly([A, B, F, E], fill="none", col=K, w=1.5)
    f.line(A, F, RED, 3); rmark(f, E, A, F, 0.4)
    for p, t, dx, dy in [(A, "A", -10, -6), (B, "B", 10, -6), (E, "E", -10, 8), (F, "F", 10, 8)]:
        lab(f, p, t, dx, dy, K, 14)
    seglab(f, A, E, "5", -12, 0); seglab(f, E, F, "4", 0, 14)
    f.text((2.6, 2.9), "?", 0, 0, RED, 17, True)
    return f.svg()

def fig_sec_afgd(w=62):
    """切り口 AFGD。立体と同じ向き（AF は右下へ、AD は右上へ＝奥へ）"""
    a1 = math.radians(-51); a2 = a1 + math.pi / 2
    s1, s2 = math.sqrt(41) * 0.62, 4 * 0.62
    A = (0, 0); F = (s1 * math.cos(a1), s1 * math.sin(a1)); D = (s2 * math.cos(a2), s2 * math.sin(a2)); G = (F[0] + D[0], F[1] + D[1])
    xs = [p[0] for p in (A, F, D, G)]; ys = [p[1] for p in (A, F, D, G)]
    f = Fig(min(xs) - 1.0, max(xs) + 1.0, min(ys) - 0.8, max(ys) + 0.8, w)
    f.poly([A, F, G, D], fill="#FFF3C4", col=K, w=1.6)
    f.line(A, F, RED, 3)
    rmark(f, A, F, D, 0.3)
    for p, t, dx, dy in [(A, "A", -11, -2), (F, "F", -4, 13), (G, "G", 11, 4), (D, "D", -2, -11)]:
        lab(f, p, t, dx, dy, K, 14)
    seglab(f, A, F, "√41", -26, 0, RED); seglab(f, A, D, "4", -10, -8)
    return f.svg()

# ================================================================ 2026-2
def fig_sim_para(w=80):
    """△GAB と △GED を同じ向きにならべる（△GED は G を中心に半回転）"""
    B, C, D, A = (0, 0), (5, 0), (7, 4), (2, 4)
    E = _mid(C, D); G = inter(A, E, B, D)
    f = Fig(-0.6, 9.6, -0.8, 4.6, w)
    # 大きい △GAB
    off = (-B[0] + 0.0, 0)
    gA, gB, gG = A, B, G
    f.poly([gA, gB, gG], fill="#FFF3C4", col=K, w=1.6)
    lab(f, gA, "A", -8, -10, K, 14); lab(f, gB, "B", -10, 8, K, 14); lab(f, gG, "G", 10, 6, K, 14)
    seglab(f, gA, gB, "2", -14, 0, RED)
    # 小さい △GED を半回転して、向きをそろえる
    def rot(p, c=G, k=1.0):
        return (2 * c[0] - p[0], 2 * c[1] - p[1])
    eG, eE, eD = G, rot(E), rot(D)
    sh = (4.6, 0.9)
    eG, eE, eD = [(p[0] + sh[0], p[1] + sh[1]) for p in (eG, eE, eD)]
    f.poly([eE, eD, eG], fill="#D6E4F7", col=K, w=1.6)
    lab(f, eE, "E", -8, -10, K, 14); lab(f, eD, "D", -10, 8, K, 14); lab(f, eG, "G", 10, 6, K, 14)
    seglab(f, eE, eD, "1", -12, 0, RED)
    f.text((5.6, 3.95), "∽", 0, 0, K, 20, True)
    return f.svg()

def fig_tree_pairs(w=84):
    """大人 A〜E と子ども F・G・H のペアの樹形図（15通り）。2列にならべる"""
    f = Fig(0, 14.6, -0.3, 8.9, w)
    y = {"A": 8.4, "B": 5.4, "C": 2.4, "D": 8.4, "E": 5.4}
    x0 = {"A": 0, "B": 0, "C": 0, "D": 7.4, "E": 7.4}
    for a in "ABCDE":
        X, Y = x0[a], y[a]
        ys = [Y - j * 0.95 for j in range(3)]
        f.text((X + 0.5, ys[1]), a, 0, 0, RED if a == "B" else NAVY, 16, True)
        for j, c in enumerate("FGH"):
            hit = (a == "B" and c == "H")
            f.line((X + 1.0, ys[1]), (X + 2.5, ys[j]), RED if hit else GRAY, 2.4 if hit else 1.1)
            f.text((X + 2.95, ys[j]), c, 0, 0, RED if hit else K, 14, True)
            f.text((X + 4.6, ys[j]), f"{a}－{c}", 0, 0, RED if hit else "#555", 12, hit)
            if hit:
                f.text((X + 6.3, ys[j]), "← ○", 0, 0, RED, 13, True)
    f.text((10.9, 1.6), "全部で 15 通り", 0, 0, K, 13, True)
    return f.svg()

def _p3(x, y, z, k=0.45, deg=28):
    a = math.radians(deg)
    return (x + k * y * math.cos(a), z + k * y * math.sin(a))

def fig_pyr(mode="base", w=66):
    """正四角錐 O-ABCD（A 手前左、B 手前右、C 奥右、D 奥左）。mode: base / oah / obc"""
    s, hh = 6, math.sqrt(7)
    A, B, C, D = _p3(0, 0, 0), _p3(s, 0, 0), _p3(s, s, 0), _p3(0, s, 0)
    H = _p3(s / 2, s / 2, 0); O = _p3(s / 2, s / 2, hh)
    M = _p3(s, s / 2, 0)
    f = Fig(-1.2, s + 0.45 * s * math.cos(math.radians(28)) + 1.2, -1.0, hh + 0.45 * s * 0.47 + 1.0, w)
    if mode == "base":
        f.poly([A, B, C], fill="#FFF3C4")
    if mode == "oah":
        f.poly([O, A, H], fill="#FFF3C4")
    if mode == "obc":
        f.poly([O, B, C], fill="#FFF3C4")
    for p, q in [(A, B), (B, C), (O, A), (O, B), (O, C)]:
        f.line(p, q, K, 1.5)
    for p, q in [(C, D), (D, A), (O, D)]:
        f.line(p, q, K, 1.1, "5,4")
    if mode == "base":
        f.line(A, C, RED, 2.6)
    else:
        f.line(A, C, GRAY, 1, "3,3"); f.line(B, D, GRAY, 1, "3,3")
    if mode == "oah":
        f.line(O, H, RED, 2.6); f.line(A, H, NAVY, 2.2); f.line(O, A, NAVY, 2.2)
    if mode == "obc":
        f.line(O, M, RED, 2.4, "6,3")
    for p, t, dx, dy in [(A, "A", -10, 8), (B, "B", 6, 13), (C, "C", 12, 2), (D, "D", -10, -6), (O, "O", 0, -12), (H, "H", 4, 13)]:
        lab(f, p, t, dx, dy, K, 14)
    return f.svg()

def fig_sq_top(w=46):
    """底面の正方形を真上から（立体と同じ向き：A 左下、B 右下、C 右上、D 左上）"""
    f = Fig(-1.0, 7.0, -1.0, 7.0, w)
    A, B, C, D = (0, 0), (6, 0), (6, 6), (0, 6)
    f.poly([A, B, C], fill="#FFF3C4")
    f.poly([A, B, C, D], fill="none", col=K, w=1.5)
    f.line(A, C, RED, 2.8); rmark(f, B, A, C, 0.5)
    for p, t, dx, dy in [(A, "A", -10, 8), (B, "B", 10, 8), (C, "C", 10, -6), (D, "D", -10, -6)]:
        lab(f, p, t, dx, dy, K, 14)
    seglab(f, A, B, "6", 0, 14); seglab(f, B, C, "6", 12, 0)
    f.text((2.2, 3.3), "?", 0, 0, RED, 17, True)
    return f.svg()

def fig_obc(w=50):
    """側面 OBC（立体と同じく O が上、B 左、C 右）"""
    f = Fig(-4.2, 4.2, -1.0, 5.0, w)
    B, C, O, M = (-3, 0), (3, 0), (0, 4), (0, 0)
    f.poly([O, B, C], fill="#FFF3C4", col=K, w=1.6)
    f.line(O, M, RED, 2.6, "6,3"); rmark(f, M, C, O, 0.35)
    lab(f, O, "O", 0, -12, K, 14); lab(f, B, "B", -10, 8, K, 14); lab(f, C, "C", 10, 8, K, 14)
    seglab(f, O, B, "5", -12, -2); seglab(f, O, C, "5", 12, -2)
    seglab(f, B, M, "3", 0, 14); seglab(f, M, C, "3", 0, 14)
    f.text((0, 2.0), "?", 14, 0, RED, 17, True)
    return f.svg()

def fig_parab_line(w=56):
    """y＝−x² と y＝−9"""
    f = Fig(-4.6, 4.6, -10.8, 1.6, w)
    f.line((-4.4, 0), (4.4, 0), K, 1.1); f.line((0, -10.6), (0, 1.4), K, 1.1)
    f.text((4.4, 0), "x", 0, -10, K, 13, True); f.text((0, 1.4), "y", 10, 4, K, 13, True)
    pts = [(x / 20, -(x / 20) ** 2) for x in range(-64, 65)]
    pts = [p for p in pts if p[1] >= -10.4]
    for p, q in zip(pts, pts[1:]):
        f.line(p, q, NAVY, 2)
    f.line((-4.2, -9), (4.2, -9), RED, 2)
    for x in (-3, 3):
        f.dot((x, -9), RED, 3.5)
        f.text((x, -9), f"x＝{x}".replace("-", "−"), 0, 16, RED, 13, True)
    f.text((0, -9), "−9", -14, -9, RED, 13, True)
    f.text((2.9, -5.0), "y＝−x²", 0, 0, NAVY, 13, True)
    return f.svg()

# ================================================================ r5.1 追加：吹き出し・番号つきの角
def _tw(t, size):
    return sum(size * (0.62 if ord(c) < 0x2000 else 1.0) for c in t)

def callout(f, target, pos, lines, col=RED, size=11.5, bg="#FFFFFF"):
    """pos（数学座標）に吹き出し（角丸の枠＋文）。target へ矢印。lines は1行か複数行"""
    if isinstance(lines, str):
        lines = [lines]
    cx, cy = f.P(*pos)
    w = max(_tw(t, size) for t in lines) + 10
    h = len(lines) * size * 1.3 + 6
    x0, y0 = cx - w / 2, cy - h / 2
    # 矢印（枠のふちから）
    tx_, ty_ = f.P(*target)
    dx, dy = tx_ - cx, ty_ - cy
    d = math.hypot(dx, dy) or 1
    k = min((w / 2) / abs(dx) if dx else 1e9, (h / 2) / abs(dy) if dy else 1e9)
    sx, sy = cx + dx * k, cy + dy * k
    start = ((sx - f.p) / f.s + f.xmin, f.ymin + (f.H - f.p - sy) / f.s)
    arrow(f, start, target, col, 1.2, 7, 1)
    f.items.append(f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{w:.1f}" height="{h:.1f}" rx="5" fill="{bg}" stroke="{col}" stroke-width="1.3"/>')
    for i, t in enumerate(lines):
        yy = y0 + 3 + size * 1.3 * (i + 0.5) + size * 0.35
        f.items.append(f'<text x="{x0 + 5:.1f}" y="{yy:.1f}" font-size="{size}" fill="{col}" {FONT_} font-weight="bold">{t}</text>')

FONT_ = 'font-family="BIZ UDPGothic, IPAGothic"'

# 2026-1 Ⅰ(ix)：見つけた順に ①〜⑥
IX_ANG = {
    # id: (頂点, 辺1, 辺2, 半径, ラベル, 吹き出し位置, 吹き出しの文, 色, 塗り)
    1: ("A", "B", "C", 0.13, ["① 90°", "直径BCの円周角"], (-1.25, 1.55), RED, "#FBD5D5"),
    2: ("B", "A", "F", 0.42, ["② 26°", "弧AFの円周角", "＝∠AEF"], (-2.05, 0.95), NAVY, "#D6E4F7"),
    3: ("A", "C", "F", 0.30, ["③ 13°", "弧CFの円周角", "＝∠CBF"], (1.25, 1.5), GRN, "#D7EFD8"),
    4: ("B", "C", "A", 0.30, ["④ 39°", "②＋13°＝26°＋13°"], (-1.85, 0.95), NAVY, "#D6E4F7"),
    5: ("A", "B", "D", 0.20, ["⑤ 103°", "①＋③＝90°＋13°"], (0.9, 1.55), RED, "#FBD5D5"),
    6: ("D", "B", "A", 0.32, ["⑥ x＝38°", "180°−④−⑤", "＝180°−39°−103°"], (2.05, -0.9), K, "#EEEEEE"),
}

def fig_ix6(ids, w=88, given=True):
    O, A, B, C, D, E, F = _ix_pts()
    pts = dict(O=O, A=A, B=B, C=C, D=D, E=E, F=F)
    f = Fig(-2.85, 2.95, -1.35, 1.95, w)
    if 4 in ids or 5 in ids or 6 in ids:
        f.poly([A, B, D], fill="#FFF3C4")
    f.circle(O, 1, K, 1.5)
    f.line(B, D, K, 1.5)
    for p, q in [(A, B), (A, D), (B, F), (E, A), (E, F), (A, C)]:
        f.line(p, q, K, 1.5)
    f.dot(O)
    if 1 in ids:
        f.line(B, C, RED, 2.6)
    if given:
        angtag(f, E, A, F, 0.26, "26°", (0.55, -1.2), NAVY, fill="#D6E4F7")
        if not (4 in ids):
            angtag(f, B, C, F, 0.62, "13°", (-1.0, -0.6), GRN, fill="#D7EFD8")
    for i in ids:
        v, p1, p2, r, lines, pos, col, fill = IX_ANG[i]
        V = pts[v]
        if i == 1:
            rmark(f, A, B, C, 0.11, RED); m = (A[0] - 0.02, A[1] - 0.13)
        else:
            m = angarc(f, V, pts[p1], pts[p2], r, col, 2, fill)
        callout(f, m, pos, lines, col, 11)
    for p, t, dx, dy in [(A, "A", -4, -12), (B, "B", -13, 0), (C, "C", 4, 13), (F, "F", 12, -6), (E, "E", 0, 13), (O, "O", -10, 12), (D, "D", 6, 13)]:
        lab(f, p, t, dx, dy, K, 14)
    if 6 not in ids:
        angtag(f, D, B, A, 0.32, "x", (2.0, 0.45), K)
    return f.svg()

# 2026-1 Ⅱ：中心角に番号と吹き出し
def fig_ii45b(w=66):
    h = 3
    f = Fig(-h - 1.0, h + 4.2, -h - 1.2, 1.0, w)
    A, B, H, O = (-h, 0), (h, 0), (0, 0), (0, -h)
    f.poly([A, B, O], fill="#EEF4FB")
    f.line(A, B, K, 3); f.line(A, O, RED, 2.4); f.line(B, O, NAVY, 1.6); f.line(H, O, K, 1.2, "5,4")
    rmark(f, O, A, B, 0.4, RED); rmark(f, H, B, O, 0.3)
    callout(f, (0.15, -h + 0.45), (4.6, -2.2), ["① ∠AOB＝90°", "45°×2（中心角）"], RED, 11)
    lab(f, A, "A", -10, -8, K, 14); lab(f, B, "B", 10, -8, K, 14); lab(f, H, "H", 0, -12, K, 14); lab(f, O, "O", 0, 14, K, 14)
    seglab(f, A, H, "3", 0, -12, NAVY); seglab(f, H, B, "3", 0, -12, NAVY)
    f.text((-2.3, -1.6), "半径", 0, 0, RED, 13, True)
    return f.svg()

def fig_ii60b(w=66):
    h = 3; oh = h / math.sqrt(3)
    f = Fig(-h - 1.0, h + 6.2, -oh - 2.6, 1.0, w)
    A, B, H, O = (-h, 0), (h, 0), (0, 0), (0, -oh)
    f.poly([A, H, O], fill="#EEF4FB")
    f.line(A, B, K, 3); f.line(A, O, RED, 2.4); f.line(B, O, NAVY, 1.6); f.line(H, O, K, 1.6)
    rmark(f, H, A, O, 0.3)
    m2 = angarc(f, O, A, B, 0.7, NAVY, 1.6)
    m3 = angarc(f, O, A, H, 0.42, RED, 2, fill="#FBD5D5")
    callout(f, m2, (5.6, -0.9), ["② ∠AO'B＝120°", "60°×2（中心角）"], NAVY, 11)
    callout(f, m3, (3.2, -3.0), ["③ ∠AO'H＝60°", "②÷2"], RED, 11)
    lab(f, A, "A", -10, -8, K, 14); lab(f, B, "B", 10, -8, K, 14); lab(f, H, "H", 0, -12, K, 14); lab(f, O, "O'", -6, 15, K, 14)
    seglab(f, A, H, "3", 0, -12, NAVY)
    f.text((-2.2, -1.2), "半径", 0, 0, RED, 13, True)
    return f.svg()

# ================================================================ データ：四分位数の求め方
def fig_quart(vals, w=150, unit=""):
    """小さい順の値を箱にならべ、前半・後半に分け、どこの平均が Q1・中央値・Q3 かを矢印で示す"""
    n = len(vals)
    f = Fig(-0.3, n + 0.3, -2.8, 1.9, w)
    half = n // 2
    for i, v in enumerate(vals):
        x = i
        f.poly([(x + 0.05, 0), (x + 0.95, 0), (x + 0.95, 0.9), (x + 0.05, 0.9)], fill="#FFFFFF", col="#7A8699", w=1)
        f.text((x + 0.5, 0.45), str(v), 0, 0, K, 12, True)
        f.text((x + 0.5, 1.15), f"{i+1}", 0, 0, GRAY, 10)
    # 前半・後半
    f.line((0.05, 1.55), (half - 0.05, 1.55), NAVY, 2); f.text((half / 2, 1.78), "前半", 0, 0, NAVY, 12, True)
    s2 = n - half if n % 2 == 0 else half + 1
    f.line((s2 + 0.05, 1.55), (n - 0.05, 1.55), NAVY, 2); f.text(((s2 + n) / 2, 1.78), "後半", 0, 0, NAVY, 12, True)
    def pair(i, j, y, t, col):
        for k in (i, j):
            f.poly([(k + 0.05, 0), (k + 0.95, 0), (k + 0.95, 0.9), (k + 0.05, 0.9)], fill="none", col=col, w=2.4)
        cx = (i + j + 1) / 2
        f.line((i + 0.5, -0.05), (cx, y + 0.4), col, 1.3); f.line((j + 0.5, -0.05), (cx, y + 0.4), col, 1.3)
        f.text((cx, y), t, 0, 0, col, 12, True)
    def mid(a):
        k = len(a)
        return (k // 2 - 1, k // 2) if k % 2 == 0 else (k // 2, k // 2)
    if n % 2 == 0:
        i, j = mid(vals); pair(i, j, -1.3, "中央値（第2四分位数）", RED)
        a, b = mid(vals[:half]); pair(a, b, -2.4, "第1四分位数", NAVY)
        a, b = mid(vals[half:]); pair(a + half, b + half, -2.4, "第3四分位数", GRN)
    return f.svg()

def fig_median15(vals, w=150):
    n = len(vals)
    f = Fig(-0.3, n + 0.3, -1.8, 1.6, w)
    for i, v in enumerate(vals):
        hl = (i == n // 2)
        f.poly([(i + 0.05, 0), (i + 0.95, 0), (i + 0.95, 0.9), (i + 0.05, 0.9)], fill="#FFF0F0" if hl else "#FFFFFF", col=RED if hl else "#7A8699", w=2.2 if hl else 1)
        f.text((i + 0.5, 0.45), str(v), 0, 0, RED if hl else K, 12, True)
        f.text((i + 0.5, 1.15), f"{i+1}", 0, 0, GRAY, 10)
    f.line((0.05, -0.25), (n // 2 - 0.05, -0.25), NAVY, 1.6); f.text((n // 4, -0.6), "7個", 0, 0, NAVY, 12, True)
    f.line((n // 2 + 1.05, -0.25), (n - 0.05, -0.25), NAVY, 1.6); f.text(((n // 2 + 1 + n) / 2, -0.6), "7個", 0, 0, NAVY, 12, True)
    f.text((n // 2 + 0.5, -1.2), "まん中＝中央値", 0, 0, RED, 12, True)
    return f.svg()

# ================================================================ 2026-1 Ⅴ 三角柱 AEF-DHG（面ごと）
def fig_prism_face(face="AEF", w=50):
    P = _p3v
    ab, ad, ae = 4, 4, 5
    E, F, G, H = P(0, 0, 0), P(ab, 0, 0), P(ab, ad, 0), P(0, ad, 0)
    A, D = P(0, 0, ae), P(0, ad, ae)
    f = Fig(-1.2, ab + 0.5 * ad + 1.4, -1.0, ae + 0.5 * ad * 0.574 + 1.0, w)
    faces = {"AEF": [A, E, F], "DHG": [D, H, G], "AEHD": [A, E, H, D], "EFGH": [E, F, G, H], "AFGD": [A, F, G, D]}
    f.poly(faces[face], fill="#FFE08A")
    for p, q in [(A, E), (E, F), (A, F), (A, D), (F, G), (D, G)]:
        f.line(p, q, K, 1.5)
    for p, q in [(E, H), (H, G), (D, H)]:
        f.line(p, q, K, 1.2, "5,4")
    for p, t, dx, dy in [(A, "A", -11, -4), (D, "D", -4, -12), (E, "E", -11, 8), (F, "F", 6, 13), (G, "G", 12, 4), (H, "H", -12, -4)]:
        lab(f, p, t, dx, dy, K, 14)
    dims = {"AEF": [(A, E, "5", -11, 0), (E, F, "4", 0, 14)], "DHG": [(D, H, "5", -11, 0), (H, G, "4", 0, -10)],
            "AEHD": [(A, E, "5", -11, 0), (E, H, "4", -10, -4)], "EFGH": [(E, F, "4", 0, 14), (F, G, "4", 12, 6)],
            "AFGD": [(A, F, "√41", 16, -4), (F, G, "4", 12, 6)]}
    for a, b, t, dx, dy in dims[face]:
        seglab(f, a, b, t, dx, dy, RED)
    return f.svg()

def _p3v(x, y, z, k=0.5, deg=35):
    a = math.radians(deg)
    return (x + k * y * math.cos(a), z + k * y * math.sin(a))

def fig_cuboid(mode, w=52):
    """直方体 ABCD-EFGH。mode: ad_fg（AD・FG）/ af_dg（AF・DG）/ dap（∠DAF＝90°）"""
    P = _p3v
    ab, ad, ae = 4, 4, 5
    E, F, G, H = P(0, 0, 0), P(ab, 0, 0), P(ab, ad, 0), P(0, ad, 0)
    A, B, C, D = P(0, 0, ae), P(ab, 0, ae), P(ab, ad, ae), P(0, ad, ae)
    f = Fig(-1.2, ab + 0.5 * ad + 1.4, -1.0, ae + 0.5 * ad * 0.574 + 1.0, w)
    if mode == "dap":
        f.poly([A, B, F, E], fill="#D6E4F7")
    for p, q in [(A, B), (B, C), (C, D), (D, A), (A, E), (B, F), (C, G), (E, F), (F, G)]:
        f.line(p, q, K, 1.4)
    for p, q in [(E, H), (H, G), (D, H)]:
        f.line(p, q, K, 1.1, "5,4")
    if mode == "ad_fg":
        f.line(A, D, RED, 3.2); f.line(F, G, RED, 3.2)
        seglab(f, A, D, "4", -8, -10, RED); seglab(f, F, G, "4", 12, 6, RED)
    if mode == "af_dg":
        f.line(A, F, RED, 3); f.line(D, G, RED, 3, "7,4")
        seglab(f, A, F, "√41", -18, 8, RED)
    if mode == "dap":
        f.line(A, D, RED, 3); f.line(A, F, RED, 3)
        rmark(f, A, D, F, 0.35, RED)
        f.text((2.0, 3.9), "面ABFE", 0, 0, NAVY, 12, True)
    for p, t, dx, dy in [(A, "A", -12, -4), (B, "B", 4, -12), (C, "C", 12, -6), (D, "D", -4, -12), (E, "E", -12, 8), (F, "F", 6, 13), (G, "G", 13, 4), (H, "H", -13, -4)]:
        lab(f, p, t, dx, dy, K, 14)
    return f.svg()

# ================================================================ 2026-2 Ⅴ 正四角錐の追加の図
def fig_sq_h(w=44):
    """底面を真上から：H は AC の真ん中、AH＝3√2"""
    f = Fig(-1.0, 7.0, -1.0, 7.0, w)
    A, B, C, D, H = (0, 0), (6, 0), (6, 6), (0, 6), (3, 3)
    f.poly([A, B, C, D], fill="none", col=K, w=1.5)
    f.line(A, C, NAVY, 1.6); f.line(B, D, GRAY, 1, "4,3")
    f.line(A, H, RED, 3.2)
    f.dot(H, K, 3)
    for p, t, dx, dy in [(A, "A", -10, 8), (B, "B", 10, 8), (C, "C", 10, -6), (D, "D", -10, -6), (H, "H", 12, 2)]:
        lab(f, p, t, dx, dy, K, 14)
    f.text((1.0, 2.2), "3√2", 0, 0, RED, 14, True)
    f.text((4.9, 4.2), "3√2", 0, 0, NAVY, 13, True)
    return f.svg()

def fig_pyr2(mode, w=62):
    """正四角錐（fig_pyr と同じ向き）。mode: vol（底面＋高さ）/ path（O→BC→A の糸）"""
    s, hh = 6, math.sqrt(7)
    A, B, C, D = _p3(0, 0, 0), _p3(s, 0, 0), _p3(s, s, 0), _p3(0, s, 0)
    H = _p3(s / 2, s / 2, 0); O = _p3(s / 2, s / 2, hh)
    f = Fig(-1.2, s + 0.45 * s * math.cos(math.radians(28)) + 1.2, -1.0, hh + 0.45 * s * 0.47 + 1.0, w)
    if mode == "vol":
        f.poly([A, B, C, D], fill="#FFE08A")
    if mode == "path":
        f.poly([O, B, C], fill="#D6E4F7")
        f.poly([A, B, C, D], fill="#FFF3C4")
    for p, q in [(A, B), (B, C), (O, A), (O, B), (O, C)]:
        f.line(p, q, K, 1.5)
    for p, q in [(C, D), (D, A), (O, D)]:
        f.line(p, q, K, 1.1, "5,4")
    if mode == "vol":
        f.line(O, H, RED, 2.8); rmark(f, H, A, O, 0.35, RED)
        f.text(_mid(O, H), "√7", 14, 0, RED, 14, True)
        f.text((2.6, 0.6), "36", 0, 0, NAVY, 13, True)
    if mode == "path":
        Q = _p3(s, s * 0.42, 0)
        f.line(O, Q, RED, 2.6); f.line(Q, A, RED, 2.6); f.dot(Q, RED, 3)
        f.text(Q, "辺BCの上", 18, 26, RED, 11, True)
    for p, t, dx, dy in [(A, "A", -10, 8), (B, "B", 6, 13), (C, "C", 12, 2), (D, "D", -10, -6), (O, "O", 0, -12), (H, "H", 4, 13)]:
        lab(f, p, t, dx, dy, K, 14)
    return f.svg()

# ================================================================ r5.2（2026-12-06 ひろさん追加修正）
# ---- データ：数直線に点 → 四分位数 → 箱ひげ図
def _numline(f, lo, hi, y, step=5, minor=1):
    f.line((lo, y), (hi, y), GRAY, 1.2)
    for v in range(lo, hi + 1, minor):
        f.line((v, y), (v, y - (0.35 if v % step == 0 else 0.15)), GRAY, 1 if v % step == 0 else 0.7)
    for v in range(lo, hi + 1, step):
        f.text((v, y - 0.85), str(v), 0, 0, "#444", 12)

def fig_dots_box(vals, w=160):
    """小さい順の値を数直線の上に点でおき、前半・後半、Q1・中央値・Q3 の位置をしめし、下の箱ひげ図に線でつなぐ"""
    v = sorted(vals); n = len(v); half = n // 2
    q1 = (v[half // 2 - 1] + v[half // 2]) / 2; md = (v[half - 1] + v[half]) / 2; q3 = (v[half + half // 2 - 1] + v[half + half // 2]) / 2
    f = Fig(-1.5, 32, -6.4, 7.6, w)
    yl = 2.0
    _numline(f, 0, 30, yl)
    seen = {}
    for i, x in enumerate(v):
        k = seen.get(x, 0); seen[x] = k + 1
        col = NAVY if i < half else GRN
        f.dot((x, yl + 0.45 + 0.5 * k), col, 4.2)
    # 前半・後半のかっこ
    def brace(x1, x2, y, t, col):
        f.line((x1, y), (x2, y), col, 1.6); f.line((x1, y), (x1, y - 0.25), col, 1.6); f.line((x2, y), (x2, y - 0.25), col, 1.6)
        f.text(((x1 + x2) / 2, y + 0.45), t, 0, 0, col, 12, True)
    brace(v[0], v[half - 1], 3.6, "前半 6個", NAVY)
    brace(v[half], v[-1], 3.6, "後半 6個", GRN)
    # 四分位数のしるし
    for x, col, lines, pos in [(q1, NAVY, ["第1四分位数 7.75", "(6.8＋8.7)÷2"], (5.0, 6.3)),
                              (md, RED, ["中央値 18.3", "(16.8＋19.8)÷2"], (16.0, 6.3)),
                              (q3, GRN, ["第3四分位数 25.25", "(23.8＋26.7)÷2"], (27.0, 6.3))]:
        f.poly([(x, yl + 0.05), (x - 0.35, yl - 0.55), (x + 0.35, yl - 0.55)], fill=col)
        callout(f, (x, yl + 0.35), pos, lines, col, 10.5)
    # 下の箱ひげ図
    yb = -4.2
    for x in (v[0], q1, md, q3, v[-1]):
        f.line((x, yl - 1.25), (x, yb + 0.9), "#999", 1, "3,3")
    f.line((v[0], yb), (q1, yb), NAVY, 2); f.line((q3, yb), (v[-1], yb), NAVY, 2)
    for x in (v[0], v[-1]):
        f.line((x, yb - 0.45), (x, yb + 0.45), NAVY, 2)
    f.poly([(q1, yb - 0.8), (q3, yb - 0.8), (q3, yb + 0.8), (q1, yb + 0.8)], fill="#fff", col=NAVY, w=2)
    f.line((md, yb - 0.8), (md, yb + 0.8), RED, 3.2)
    for x, t in [(v[0], "最小値"), (v[-1], "最大値")]:
        f.text((x, yb - 1.4), t, 0, 0, K, 11.5, True)
    return f.svg()

def fig_iqr(v5, w=150):
    """箱ひげ図に、範囲（最大−最小）と四分位範囲（箱の横の長さ）をかっこで示す"""
    mn, q1, md, q3, mx = v5
    f = Fig(-1.5, 32, -6.2, 4.0, w)
    _numline(f, 0, 30, -2.0)
    y = 0.6
    f.line((mn, y), (q1, y), NAVY, 2); f.line((q3, y), (mx, y), NAVY, 2)
    for x in (mn, mx):
        f.line((x, y - 0.45), (x, y + 0.45), NAVY, 2)
    f.poly([(q1, y - 0.8), (q3, y - 0.8), (q3, y + 0.8), (q1, y + 0.8)], fill="#EEF4FB", col=NAVY, w=2)
    f.line((md, y - 0.8), (md, y + 0.8), RED, 3.2)
    for x, t, dy in [(mn, "最小値", 1.6), (q1, "第1四分位数", 2.6), (md, "中央値", 1.6), (q3, "第3四分位数", 2.6), (mx, "最大値", 1.6)]:
        f.text((x, y + dy), t, 0, 0, K, 11, True)
        f.line((x, y + 0.85), (x, y + dy - 0.35), "#bbb", 0.8)
    def dim(x1, x2, yy, t, col):
        f.line((x1, yy), (x2, yy), col, 1.6)
        for x in (x1, x2):
            f.line((x, yy - 0.3), (x, yy + 0.3), col, 1.6)
            f.line((x, yy + 0.3), (x, y - 0.8), col, 0.7, "2,3")
        f.text(((x1 + x2) / 2, yy - 0.6), t, 0, 0, col, 11.5, True)
    dim(q1, q3, -3.6, "四分位範囲＝25.25−7.75＝17.5（箱の横の長さ）", PUR)
    dim(mn, mx, -5.2, "範囲＝29.4−5.7＝23.7（ひげの左はしから右はしまで）", "#B5651D")
    return f.svg()

def fig_quart_odd(w=96):
    """データが奇数個（7個）のときの分け方"""
    vals = [2, 3, 5, 6, 8, 9, 10]
    f = Fig(-0.3, 7.3, -2.5, 1.9, w)
    for i, v in enumerate(vals):
        hl = i == 3
        f.poly([(i + 0.05, 0), (i + 0.95, 0), (i + 0.95, 0.9), (i + 0.05, 0.9)], fill="#FFF0F0" if hl else "#fff", col=RED if hl else "#7A8699", w=2.2 if hl else 1)
        f.text((i + 0.5, 0.45), str(v), 0, 0, RED if hl else K, 12, True)
        f.text((i + 0.5, 1.15), str(i + 1), 0, 0, GRAY, 10)
    f.line((0.05, 1.55), (2.95, 1.55), NAVY, 2); f.text((1.5, 1.78), "前半3個", 0, 0, NAVY, 11, True)
    f.line((4.05, 1.55), (6.95, 1.55), GRN, 2); f.text((5.5, 1.78), "後半3個", 0, 0, GRN, 11, True)
    for i, col, t in [(1, NAVY, "第1四分位数"), (3, RED, "中央値"), (5, GRN, "第3四分位数")]:
        f.poly([(i + 0.05, 0), (i + 0.95, 0), (i + 0.95, 0.9), (i + 0.05, 0.9)], fill="none", col=col, w=2.4)
        arrow(f, (i + 0.5, -1.0), (i + 0.5, -0.05), col, 1.3, 6)
        f.text((i + 0.5, -1.35), t, 0, 0, col, 11, True)
    f.text((3.5, -2.15), "まん中の1個（中央値）は、前半にも後半にも入れない", 0, 0, K, 10.5)
    return f.svg()

# ---- 2026-1 Ⅳ 放物線 y＝½x² と直線 y＝x＋4（ステップごとの図）
def _iv_base(f, parab=True, line=True, pc=NAVY, lc=K, pw=2, lw=1.6):
    f.line((-4.8, 0), (6.2, 0), K, 1.1); f.line((0, -1.2), (0, 10.0), K, 1.1)
    f.text((6.2, 0), "x", -2, 14, K, 14, True); f.text((0, 10.0), "y", 11, 6, K, 14, True)
    f.text((0, 0), "O", -10, 12, K, 14, True)
    if parab:
        pts = [(x / 20, 0.5 * (x / 20) ** 2) for x in range(-90, 91)]
        pts = [q for q in pts if q[1] <= 9.6]
        for a, b in zip(pts, pts[1:]):
            f.line(a, b, pc, pw)
    if line:
        f.line((-4.8, -0.8), (5.6, 9.6), lc, lw)

def fig_iv_step(mode, w=62):
    f = Fig(-5.0, 6.6, -1.6, 10.2, w)
    A, B, D, O = (-2, 2), (4, 8), (0, 4), (0, 0)
    if mode == "a_line":       # A は直線の上 → x＝−2 を入れて y
        _iv_base(f, parab=True, line=True, pc="#BBB", lc=RED, lw=2.4)
        f.line((-2, 0), A, K, 1.2, "4,3"); f.line(A, (0, 2), K, 1.2, "4,3")
        f.dot((-2, 0), K, 3); f.text((-2, 0), "−2", 0, 13, K, 13, True); f.text((0, 2), "2", 9, 0, RED, 13, True, "start")
        f.dot(A, RED, 4); lab(f, A, "A", -12, -6, RED, 14)
        callout(f, (-1.9, 2.2), (-2.4, 6.6), ["y＝x＋4 に", "x＝−2 → y＝2"], RED, 10.5)
        f.text((5.0, 8.4), "y＝x＋4", 0, 0, RED, 12, True, "end")
    elif mode == "a_parab":    # A は放物線の上 → y＝ax² に入れる
        _iv_base(f, parab=True, line=True, pc=RED, lc="#BBB", pw=2.6)
        f.dot(A, RED, 4); lab(f, A, "A(−2，2)", -30, -8, RED, 13)
        callout(f, (-2.1, 2.2), (-2.3, 6.6), ["y＝ax² に", "x＝−2、y＝2"], RED, 10.5)
        f.text((3.4, 8.4), "y＝ax²", 0, 0, RED, 12, True, "end")
    elif mode == "b":          # 交点 B
        _iv_base(f, pc=NAVY, lc=K)
        f.line((4, 0), B, K, 1.2, "4,3")
        f.dot((4, 0), K, 3); f.text((4, 0), "4", 0, 13, K, 13, True)
        f.dot(A, K, 3.5); lab(f, A, "A", -12, -6, K, 14)
        f.dot(B, RED, 4.2); lab(f, B, "B", -12, -4, RED, 14)
        callout(f, (3.9, 8.0), (-2.5, 8.7), ["x＝4 を y＝x＋4 に", "y＝4＋4＝8"], RED, 10.5)
        callout(f, (-2.0, 0.0), (-3.0, -0.95), ["x＝−2 は A"], GRAY, 10)
    elif mode == "d":          # D（直線と y 軸の交点）
        _iv_base(f, pc="#BBB", lc=K)
        f.line(O, D, RED, 3.4)
        f.dot(D, RED, 4); lab(f, D, "D", -12, -6, RED, 14)
        f.dot(A, K, 3.5); lab(f, A, "A", -12, -6, K, 14); f.dot(B, K, 3.5); lab(f, B, "B", -12, -4, K, 14)
        callout(f, (0.1, 4.0), (3.6, 2.4), ["y＝x＋4 の切片", "D(0，4)　OD＝4"], RED, 10.5)
    elif mode in ("oad", "obd"):
        _iv_base(f, pc="#DDD", lc="#999")
        P_ = A if mode == "oad" else B
        f.poly([O, P_, D], fill="#FFE08A", col=K, w=1.6)
        f.line(O, D, RED, 3.2)
        f.line(P_, (0, P_[1]), NAVY, 1.8, "4,3")
        f.text((P_[0] / 2, P_[1]), str(abs(P_[0])), 0, -11 if mode == "obd" else 13, NAVY, 14, True)
        f.text((0, 2), "4", 10, 0, RED, 14, True, "start") if mode == "oad" else f.text((0, 2), "4", -10, 0, RED, 14, True, "end")
        f.dot(P_, K, 3.5); lab(f, P_, "A" if mode == "oad" else "B", -12, -6, K, 14)
        lab(f, D, "D", -12 if mode == "obd" else 10, -6, K, 14)
        if mode == "oad":
            callout(f, (-1.0, 2.0), (-2.9, 6.6), ["高さ＝2", "A の x 座標", "−2 の大きさ"], NAVY, 10)
        else:
            callout(f, (1.5, 8.0), (-2.6, 6.4), ["高さ＝4", "B の x 座標"], NAVY, 10)
    elif mode == "oh":         # AB を底辺にした高さ OH
        _iv_base(f, pc="#DDD", lc=K)
        f.poly([O, A, B], fill="#E4ECF7", col=K, w=1.6)
        f.line(A, B, NAVY, 3); f.line(O, A, RED, 3)
        rmark(f, A, O, B, 0.5, RED)
        f.dot(A, K, 3.5); lab(f, A, "A＝H", -26, -8, K, 13); f.dot(B, K, 3.5); lab(f, B, "B", -12, -4, K, 14)
        f.text((1.0, 5.6), "6√2", 0, 0, NAVY, 13, True, "end")
        callout(f, (-1.0, 1.0), (2.9, 2.0), ["OH（高さ）", "＝?"], RED, 10.5)
    return f.svg()

def fig_iv_tri(w=40):
    """直角三角形 ACB だけをぬき出す"""
    f = Fig(-0.8, 7.6, -1.2, 7.2, w)
    A, C, B = (0, 0), (6, 0), (6, 6)
    f.poly([A, C, B], fill="#EEF4FB", col=K, w=1.6)
    f.line(A, B, RED, 3); rmark(f, C, A, B, 0.6)
    lab(f, A, "A", -10, 4, K, 14); lab(f, C, "C", 10, 6, K, 14); lab(f, B, "B", 10, -4, K, 14)
    f.text((3, 0), "6", 0, 13, NAVY, 14, True); f.text((6, 3), "6", 11, 0, NAVY, 14, True)
    f.text((2.6, 3.6), "?", 0, 0, RED, 16, True)
    return f.svg()

# ---- 2026-1 Ⅴ 平面の図（立体と同じ向き）
def fig_flat(face, w=34, ask=None):
    """立体の面を、立体と同じ向きで平らにかく。face: AEF / DHG / AEHD / EFGH / AFGD / DCGH"""
    f = Fig(-1.6, 7.4, -1.4, 6.8, w)
    if face in ("AEF", "DHG", "DCGH"):
        a, b, c = ((0, 5), (0, 0), (4, 0))
        names = {"AEF": ("A", "E", "F"), "DHG": ("D", "H", "G"), "DCGH": ("D", "H", "G")}[face]
        f.poly([a, b, c], fill="#FFE08A", col=K, w=1.6)
        f.line(a, c, RED, 3); rmark(f, b, a, c, 0.5)
        lab(f, a, names[0], -10, -4, K, 14); lab(f, b, names[1], -10, 6, K, 14); lab(f, c, names[2], 10, 6, K, 14)
        f.text((0, 2.5), "5", -10, 0, NAVY, 14, True); f.text((2, 0), "4", 0, 13, NAVY, 14, True)
        f.text((2.0, 2.9), ask or "√41", 12, -4, RED, 14, True, "start")
    elif face == "AEHD":
        pts = [(0, 5), (0, 0), (4, 0), (4, 5)]
        f.poly(pts, fill="#FFE08A", col=K, w=1.6)
        for p, t, dx, dy in zip(pts, "AEHD", (-10, -10, 10, 10), (-4, 6, 6, -4)):
            lab(f, p, t, dx, dy, K, 14)
        f.text((0, 2.5), "5", -10, 0, NAVY, 14, True); f.text((2, 0), "4", 0, 13, NAVY, 14, True)
    elif face == "EFGH":
        pts = [(0, 0), (4, 0), (5.6, 2.3), (1.6, 2.3)]
        f.poly(pts, fill="#FFE08A", col=K, w=1.6)
        for p, t, dx, dy in zip(pts, "EFGH", (-10, 8, 10, -10), (6, 8, -4, -6)):
            lab(f, p, t, dx, dy, K, 14)
        f.text((2, 0), "4", 0, 13, NAVY, 14, True); f.text((4.8, 1.15), "4", 11, 0, NAVY, 14, True)
    elif face == "AFGD":
        A_ = (0, 5.4); F_ = (3.94, 5.4 - 5.04); D_ = (3.15, 5.4 + 2.46); G_ = (F_[0] + 3.15, F_[1] + 2.46)
        f = Fig(-1.6, 8.4, -0.4, 8.6, w)
        f.poly([A_, F_, G_, D_], fill="#FFE08A", col=K, w=1.6)
        f.line(A_, F_, RED, 3)
        for p, t, dx, dy in [(A_, "A", -10, 0), (F_, "F", 0, 13), (G_, "G", 11, 2), (D_, "D", -4, -11)]:
            lab(f, p, t, dx, dy, K, 14)
        f.text(_mid(A_, F_), "√41", -14, 2, RED, 14, True, "end"); f.text(_mid(F_, G_), "4", 10, 6, NAVY, 14, True)
        rmark(f, A_, F_, D_, 0.5)
    return f.svg()

def fig_cuboid2(mode, w=52):
    """直方体（fig_cuboid と同じ向き）。mode: sec（切り口を色）/ dcgh（奥の面 DCGH と DG）/ cut（切ってできた三角柱）"""
    P = _p3v
    ab, ad, ae = 4, 4, 5
    E, F, G, H = P(0, 0, 0), P(ab, 0, 0), P(ab, ad, 0), P(0, ad, 0)
    A, B, C, D = P(0, 0, ae), P(ab, 0, ae), P(ab, ad, ae), P(0, ad, ae)
    f = Fig(-1.2, ab + 0.5 * ad + 1.4, -1.0, ae + 0.5 * ad * 0.574 + 1.0, w)
    if mode == "sec":
        f.poly([A, F, G, D], fill="#FFE08A", op=0.85)
    if mode == "dcgh":
        f.poly([D, C, G, H], fill="#FFE08A", op=0.85)
    if mode == "cut":
        f.poly([A, E, F], fill="#D6E4F7"); f.poly([A, F, G, D], fill="#FFE08A", op=0.8)
    for p, q in [(A, B), (B, C), (C, D), (D, A), (A, E), (B, F), (C, G), (E, F), (F, G)]:
        f.line(p, q, K if mode != "cut" else "#AAA", 1.4)
    for p, q in [(E, H), (H, G), (D, H)]:
        f.line(p, q, K, 1.1, "5,4")
    if mode == "sec":
        for p, q in [(A, F), (F, G), (G, D), (D, A)]:
            f.line(p, q, RED, 2.6)
    if mode == "dcgh":
        f.line(D, G, RED, 3)
        seglab(f, D, H, "5", -10, 0, NAVY); seglab(f, H, G, "4", 0, -9, NAVY)
    if mode == "cut":
        for p, q in [(A, E), (E, F), (A, F), (F, G), (G, D), (D, A)]:
            f.line(p, q, K, 1.8)
    for p, t, dx, dy in [(A, "A", -12, -4), (B, "B", 4, -12), (C, "C", 12, -6), (D, "D", -4, -12), (E, "E", -12, 8), (F, "F", 6, 13), (G, "G", 13, 4), (H, "H", -13, -4)]:
        lab(f, p, t, dx, dy, K, 14)
    return f.svg()
