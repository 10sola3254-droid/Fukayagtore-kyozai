# -*- coding: utf-8 -*-
"""2024年度 類題プリント用の図（星形・ブーメラン・三角形の外角）"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "r5"))
from fig5 import Fig, angarc, angfig, lab, RED, NAVY, GRN, K, PUR

def _ray_x(P, a1, Q, a2):
    d1 = (math.cos(math.radians(a1)), math.sin(math.radians(a1))); d2 = (math.cos(math.radians(a2)), math.sin(math.radians(a2)))
    det = d1[0] * (-d2[1]) - d1[1] * (-d2[0])
    s = ((Q[0] - P[0]) * (-d2[1]) - (Q[1] - P[1]) * (-d2[0])) / det
    return (P[0] + s * d1[0], P[1] + s * d1[1])

def _inter(a, b, c, d):
    return _ray_x(a, math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])), c, math.degrees(math.atan2(d[1] - c[1], d[0] - c[0])))

def star(step=0, w=64):
    """星形五角形。step 0：印だけ、1：△FCE（赤）、2：△GBD（青）も、3：△AFG に集める"""
    T = {n: (2 * math.cos(math.radians(a)), 2 * math.sin(math.radians(a))) for n, a in zip("ABCDE", (90, 18, -54, -126, 162))}
    F = _inter(T["A"], T["C"], T["E"], T["B"]); G = _inter(T["A"], T["D"], T["E"], T["B"])
    f = Fig(-2.6, 2.6, -2.2, 2.5, w)
    if step >= 1:
        f.poly([F, T["C"], T["E"]], fill="#FBD5D5", col="none")
    if step >= 2:
        f.poly([G, T["B"], T["D"]], fill="#D6E4F7", col="none")
    if step >= 3:
        f.poly([T["A"], F, G], fill="#FFE08A", col=K, w=1.2)
    for a, b in [("A", "C"), ("C", "E"), ("E", "B"), ("B", "D"), ("D", "A")]:
        f.line(T[a], T[b], K, 1.6)
    col = {"A": K, "C": RED, "E": RED, "B": NAVY, "D": NAVY} if step else {n: RED for n in "ABCDE"}
    nb = {"A": ("C", "D"), "B": ("D", "E"), "C": ("E", "A"), "D": ("A", "B"), "E": ("B", "C")}
    for n, (p, q) in nb.items():
        angarc(f, T[n], T[p], T[q], 0.36, col[n], 2, "#FFFFFF" if not step else None)
    for n, (dx, dy) in zip("ABCDE", ((0, -10), (12, -2), (10, 12), (-10, 12), (-12, -2))):
        lab(f, T[n], n, dx, dy, K, 14)
    if step >= 1:
        angarc(f, F, T["A"], G, 0.3, RED, 2.4)
        lab(f, F, "F", 12, 2, RED, 13)
    if step >= 2:
        angarc(f, G, F, T["A"], 0.3, NAVY, 2.4)
        lab(f, G, "G", -12, 2, NAVY, 13)
    return f.svg()

def tri_ext(a=35, b=60, show=False, w=56):
    """三角形 PQR、辺 QR を R の先へのばした S。P に a°、Q に b°、R の外角が x"""
    Q, R = (0, 0), (4, 0)
    P = _ray_x(Q, b, R, 180 - (180 - a - b))
    V = dict(P=P, Q=Q, R=R, S=(5.6, 0))
    given = [("P", "Q", "R", 0.45, f"{a}°", (P[0] - 1.3, P[1] - 0.6), NAVY), ("Q", "R", "P", 0.6, f"{b}°", (1.2, 0.35), GRN)]
    angs = [("R", "P", "S", 0.45, [f"x＝{a}°＋{b}°", f"＝{a + b}°"] if show else ["x"], (5.0, 1.6), RED)]
    return angfig(V, [("P", "Q"), ("Q", "S"), ("P", "R")], angs, (-0.6, 6.4, -0.6, P[1] + 0.6), w,
                  labels=[("P", 0, -10), ("Q", -10, 10), ("R", 0, 14), ("S", 8, 12)], given=given)

def boomerang(step=0, A_=70, B_=25, C_=30, w=60):
    A = (0, 3); h = 3 * math.tan(math.radians(A_ / 2)); B, C = (-h, 0), (h, 0)
    aB = math.degrees(math.atan2(A[1] - B[1], A[0] - B[0])); aC = math.degrees(math.atan2(A[1] - C[1], A[0] - C[0]))
    D = _ray_x(B, aB - B_, C, aC + C_)
    E = _inter(B, D, A, C)
    V = dict(A=A, B=B, C=C, D=D, E=E)
    segs = [("A", "B"), ("A", "C"), ("B", "D"), ("D", "C")]
    if step >= 1:
        segs.append(("D", "E"))
    given = [("A", "B", "C", 0.45, f"{A_}°", (0.9, 3.2), NAVY), ("B", "A", "D", 0.9, f"{B_}°", (B[0] - 0.2, 0.9), GRN), ("C", "D", "A", 0.9, f"{C_}°", (C[0] + 0.3, 0.9), PUR)]
    angs = []
    if step >= 1:
        angs.append(("E", "B", "C", 0.3, [f"① {A_}°＋{B_}°", f"＝{A_ + B_}°"], (C[0] + 0.6, 2.6), RED))
    if step >= 2:
        angs.append(("D", "B", "C", 0.3, [f"x＝①＋{C_}°", f"＝{A_ + B_ + C_}°"], (0.0, -0.9), K))
    def ex(f, V):
        if step == 0:
            angarc(f, V["D"], V["B"], V["C"], 0.3, RED, 2); f.text(V["D"], "x", 0, 22, RED, 15, True)
    return angfig(V, segs, angs, (B[0] - 1.0, C[0] + 2.2, -1.4, 3.6), w,
                  labels=[("A", 0, -10), ("B", -10, 10), ("C", 10, 10), ("D", 0, -10)] + ([("E", 10, -2)] if step else []),
                  given=given, polys=[(["A", "B", "E"], "#FBD5D5")] if step == 1 else ([(["D", "E", "C"], "#D6E4F7")] if step == 2 else []), extra=[ex])

def cone_x(r, h, w=50, lab_r="3", lab_h="4", names=("O", "A", "B")):
    """直角三角形（O、x 軸上の A(h,0)、y 軸上の B(0,r)）を x 軸のまわりに1回転した円すい"""
    f = Fig(-r * 0.6 - 0.8, h + 1.2, -r - 0.8, r + 0.9, w)
    f.line((-r * 0.6 - 0.6, 0), (h + 1.0, 0), K, 1.1, "6,3"); f.text((h + 1.0, 0), "x", 0, 12, K, 12, True)
    f.poly([(0, 0), (h, 0), (0, r)], fill="#FFE08A", col=K, w=1.6)
    f.line((0, -r), (h, 0), K, 1.4); f.line((0, 0), (0, -r), K, 1.0, "4,3")
    pts = [(0.35 * r * math.cos(math.radians(t)), r * math.sin(math.radians(t))) for t in range(0, 361, 6)]
    for a, b in zip(pts, pts[1:]):
        f.line(a, b, K, 1.4 if a[0] >= 0 or b[0] >= 0 else 1.0, None if a[0] >= -0.001 and b[0] >= -0.001 else "4,3")
    f.text((-0.25, r / 2), lab_r, -8, 0, RED, 13, True); f.text((h / 2, 0), lab_h, 0, 14, NAVY, 13, True)
    lab(f, (0, 0), names[0], -10, 14, K, 13); lab(f, (h, 0), names[1], 4, 14, K, 13); lab(f, (0, r), names[2], -10, -4, K, 13)
    # 回転の矢印
    f.arc((h + 0.55, 0), 0.35, 30, 330, RED, 1.4)
    return f.svg()

def slider6(pos=4.5, w=110, ans=None):
    """スライダー（−5〜5、a の位置 pos）と、6つの放物線 [1]〜[6]（上に開く a＝5,2,0.5／下に開く a＝−5,−2,−0.5）"""
    f = Fig(-0.5, 12.5, -3.4, 4.6, w)
    # スライダー
    f.poly([(0.3, 3.75), (11.7, 3.75), (11.7, 4.25), (0.3, 4.25)], fill="#FFFFFF", col=K, w=1.4)
    x = 0.3 + (pos + 5) / 10 * 11.4
    f.circle((x, 4.0), 0.28, K, 1.2, fill="#333"); f.text((x, 4.0), "a", 0, 1, "#FFF", 11, True)
    f.text((0.3, 4.25), "−5", 0, -8, K, 11, True); f.text((11.7, 4.25), "5", 0, -8, K, 11, True)
    f.line((-0.3, 0), (12.3, 0), K, 1.2)
    cs = [(1.6, 5, "[1]", "[4]"), (5.4, 2, "[2]", "[5]"), (9.6, 0.5, "[3]", "[6]")]
    for cx, a, t1, t2 in cs:
        for sgn, t in ((1, t1), (-1, t2)):
            ps = [(cx + u / 50, sgn * a * (u / 50) ** 2) for u in range(-150, 151)]
            ps = [p for p in ps if abs(p[1]) <= 3.0]
            col = RED if ans == t else K
            for p, q in zip(ps, ps[1:]):
                if abs(p[0] - q[0]) < 0.1:
                    f.line(p, q, col, 2.4 if ans == t else 1.5)
            f.text((cx, sgn * 2.2), t, 0, 0, col, 12, True)
    return f.svg()
