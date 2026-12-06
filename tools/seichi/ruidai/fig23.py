# -*- coding: utf-8 -*-
"""類題プリント 2023年度 数学用の図（数を変えて使えるように、r5 の 2023 用の図を引数つきにしたもの）"""
import math
from rcommon import *
from svgfig import Fig
from fig5 import angfig, solid, flat, lab, rmark, _ell, RED, NAVY, GRN, K, GRAY, PUR
import fig6

# ---------------------------------------------------------------- 平行線と三角形の外角（2023-2 Ⅰ(ix) の形）
def ext_fig(a, v, ids=(), w=86):
    """ℓ 上の L（ℓ と LV の角 a）、交点 V（対頂角 v）、x は R の外角＝a＋v"""
    Lp, Rp = (0, 2), (5.0, 2)
    r = 180 - a - v
    a_, b_ = math.radians(a), math.radians(r)
    t_ = (Rp[0] - Lp[0]) / (math.cos(a_) + math.sin(a_) * math.cos(b_) / math.sin(b_))
    Vp = (Lp[0] + t_ * math.cos(a_), Lp[1] - t_ * math.sin(a_))
    ex = lambda P_, Q_, k: (P_[0] + (P_[0] - Q_[0]) * k, P_[1] + (P_[1] - Q_[1]) * k)
    V = dict(L=Lp, R=Rp, V=Vp, l0=(-1.3, 2), l1=(7.4, 2), m0=(-1.3, Vp[1] - 0.9), m1=(7.4, Vp[1] - 0.9),
             VL=ex(Vp, Lp, 0.25), VR=ex(Vp, Rp, 0.6), Rt=ex(Rp, Vp, 0.25))
    A = {1: ("V", "L", "R", 0.3, [f"① ∠LVR＝{v}°", f"{v}° と対頂角"], (1.4, Vp[1] - 0.5), RED),
         2: ("R", "l1", "V", 0.3, [f"② x＝{a}°＋{v}°＝{a + v}°", "（三角形の外角）"], (6.9, 3.15), NAVY)}
    giv = [("L", "R", "V", 1.4, f"{a}°", (2.1, 1.75), K), ("V", "VL", "VR", 0.3, f"{v}°", (Vp[0] + 0.9, Vp[1] - 0.45), K)]
    def deco(f, V_):
        f.text(V_["l1"], "ℓ", 8, -10, K, 14, True); f.text(V_["m1"], "m", 8, -10, K, 14, True)
        f.line(V_["m0"], V_["m1"], K, 1.5)
        if 2 not in ids:
            f.text(V_["R"], "x", 22, -12, RED, 15, True)
    return angfig(V, [("l0", "l1"), ("L", "VL"), ("Rt", "VR")], [A[i] for i in ids], (-1.6, 9.0, Vp[1] - 1.3, 3.6), w,
                  labels=[("L", -4, -12), ("R", -8, -12), ("V", -14, 4)], given=giv,
                  polys=[(["L", "R", "V"], "#EEF1F6")] if ids else [], extra=[deco])

# ---------------------------------------------------------------- △BOC を y 軸で回す（2023-1 Ⅳ(iii) の形）
def rot_y(By, C, mode, w=54, s=1.0):
    """B(0,By)、O、C(cx,cy)（cy<0）。mode: tri / big / small / diff"""
    cx, cy = C
    r = abs(cx)
    B, O, C1, C2, Hb = (0, By * s), (0, 0), (-r * s, cy * s), (r * s, cy * s), (0, cy * s)
    ry = 0.45 * r * s / 2
    f = Fig(-r * s - 1.2, r * s + 1.4, cy * s - 1.0, By * s + 1.1, w)
    f.line((-r * s - 1.0, 0), (r * s + 1.2, 0), K, 1.0); f.line((0, cy * s - 0.9), (0, By * s + 1.0), K, 1.0)
    f.text((r * s + 1.2, 0), "x", -2, 14, K, 14, True); f.text((0, By * s + 1.0), "y", 12, 6, K, 14, True)
    if mode == "tri":
        f.poly([B, O, C1], fill="#F6C9C9", col=RED, w=2.4)
        f.line(C1, Hb, NAVY, 1.4, "4,3"); f.text(((C1[0]) / 2, cy * s), str(r), 0, 16, NAVY, 14, True)
        f.arc((0, By * s + 0.55), 0.5, 200, 520, PUR, 1.6)
        f.text((0.6, By * s + 0.6), "1回転", 0, 0, PUR, 12, True, "start")
    else:
        if mode in ("big", "diff"):
            f.poly([B, C1, C2], fill="#D6E4F7", col=NAVY, w=1.6)
            _ell(f, 0, cy * s, r * s, ry, NAVY, 1.6, "#D6E4F7")
        if mode in ("small", "diff"):
            f.poly([O, C1, C2], fill="#FFFFFF" if mode == "diff" else "#FFE08A", col=GRN if mode == "small" else GRAY, w=1.6)
            _ell(f, 0, cy * s, r * s, ry, GRN if mode == "small" else GRAY, 1.4, None if mode == "diff" else "#FFE08A")
        if mode == "small":
            f.poly([B, C1, C2], fill="none", col="#BBB", w=1)
        f.line(Hb, C2, K, 1.2, "3,2"); f.text((r * s / 2, cy * s), str(r), 0, 15, K, 13, True)
        if mode == "big":
            f.line(B, Hb, RED, 2.6); f.text((0, (By + cy) * s / 2), str(By - cy), -9, 0, RED, 14, True, "end")
        if mode == "small":
            f.line(O, Hb, RED, 2.6); f.text((0, cy * s / 2), str(-cy), -9, 4, RED, 14, True, "end")
        if mode == "diff":
            f.poly([B, O, C1], fill="#d9d9d9", col=RED, w=2.2)
            f.text((-r * s - 1.0, By * s), "大−小", 0, 0, RED, 13, True, "start")
    for p, t_, dx, dy in [(B, "B", 12, -4), (O, "O", 12, 4), (C1, "C", -12, 8)]:
        f.dot(p, K, 3.2); lab(f, p, t_, dx, dy, K, 13)
    return f.svg()

def cone_rt(r, h, w=34, label=True):
    """直角三角形（直角が原点）を y 軸で回してできる円すい"""
    ry = r * 0.3
    f = Fig(-r - 1.2, r + 1.6, -ry - 1.0, h + 1.0, w)
    f.poly([(0, h), (-r, 0), (r, 0)], fill="#D6E4F7", col=NAVY, w=1.4)
    _ell(f, 0, 0, r, ry, NAVY, 1.4, "#D6E4F7")
    f.poly([(0, h), (0, 0), (r, 0)], fill="#F6C9C9", col=RED, w=2.2)
    f.line((0, -ry - 0.6), (0, h + 0.8), K, 1, "4,3")
    if label:
        f.text((r / 2, 0), str(r), 0, 16, K, 13, True); f.text((0, h / 2), str(h), -8, 0, RED, 13, True, "end")
    return f.svg()

# ---------------------------------------------------------------- 円すい（母線・半径・高さ）
def cone2(r, h, slant, mode="oh", w=36, hl=None):
    """mode: plain / oh（OHA の直角三角形）/ vol（底面に色）。hl は高さに書く文字"""
    sc = 4.0 / h
    R_, H_ = r * sc, h * sc
    ry = R_ * 0.3
    f = Fig(-R_ - 1.0, R_ + 1.8, -ry - 0.9, H_ + 0.9, w)
    O, Hc, A = (0, H_), (0, 0), (R_, 0)
    if mode == "vol":
        _ell(f, 0, 0, R_, ry, NAVY, 1.4, "#D6E4F7")
    else:
        _ell(f, 0, 0, R_, ry, K, 1.4)
    f.line(O, (-R_, 0), K, 1.5); f.line(O, A, K, 1.5)
    if mode == "oh":
        f.poly([O, Hc, A], fill="#FFE08A", op=0.8); f.line(O, A, K, 1.5)
        rmark(f, Hc, O, A, 0.35)
    f.line(Hc, A, NAVY, 1.4, "3,2"); f.dot(Hc, K, 2.4)
    f.text((R_ / 2, 0), str(r), 0, -8, NAVY, 13, True)
    f.text((R_ / 2, H_ / 2), str(slant), 12, 0, NAVY, 13, True, "start")
    if mode in ("oh", "vol"):
        f.line(O, Hc, RED, 3)
        f.text((0, H_ / 2), hl or ("?" if mode == "oh" else str(h)), -8, 0, RED, 14, True, "end")
    else:
        f.line(O, Hc, GRAY, 1.1, "3,3")
    lab(f, O, "O", 0, -10, K, 13); lab(f, Hc, "H", -9, 10, K, 13); lab(f, A, "A", 10, 4, K, 13)
    return f.svg()

def cut2(k, mode, w=58):
    """円すいを頂点から 1：(k−1) のところで切る（上の円すいと全体の相似比 1：k）。mode: cut / top / bottom"""
    h, r = 4.2, 2.4; ry = r * 0.3
    O = (0, h); yc = h - h / k; rc = r / k
    f = Fig(-r - 1.6, r + 2.6, -ry - 0.8, h + 0.7, w)
    if mode == "bottom":
        f.poly([(-rc, yc), (-r, 0), (r, 0), (rc, yc)], fill="#D6E4F7")
        _ell(f, 0, 0, r, ry, NAVY, 1, "#D6E4F7")
    if mode in ("top", "cut"):
        f.poly([O, (-rc, yc), (rc, yc)], fill="#FFE08A" if mode == "top" else "#d9d9d9")
    f.line(O, (-r, 0), K, 1.5); f.line(O, (r, 0), K, 1.5)
    _ell(f, 0, 0, r, ry, K, 1.4)
    _ell(f, 0, yc, rc, ry / k, RED, 2.0)
    f.line(O, (0, 0), GRAY, 1, "3,3")
    lab(f, O, "O", 0, -10, K, 13)
    if mode == "cut":
        f.text((0, (h + yc) / 2), "1", 10, 4, NAVY, 13, True, "start"); f.text((0, yc / 2), str(k - 1), 10, 4, NAVY, 13, True, "start")
        f.text((-r - 0.2, yc), "切る", 0, 0, RED, 12, True, "end")
    if mode == "top":
        f.text((rc + 0.3, (h + yc) / 2 + 0.2), "上：高さ 1", 0, 0, K, 12, True, "start")
        f.text((r * 0.55 + 0.2, yc * 0.35), f"全体：高さ {k}", 0, 0, K, 12, True, "start")
    if mode == "bottom":
        f.text((r * 0.55 + 0.2, yc * 0.35), f"下 ＝ {k ** 3} − 1", 0, 0, NAVY, 12, True, "start")
    return f.svg()

# ---------------------------------------------------------------- ロウソク（燃えつきる時間がちがう2本）
def candles2(hA, hB, t, w=60, rests=None, burnt=None):
    """長さが同じロウソク A（hA 時間）、B（hB 時間）を t 時間燃やした図。灰色が燃えた長さ"""
    f = Fig(-1.6, 8.6, -1.2, 13.6, w)
    for x, nm, hh, col, i in [(0.5, "A", hA, fig6.C3, 0), (4.4, "B", hB, fig6.C2, 1)]:
        L = 12; b = min(t / hh, 1) * L
        f.poly([(x, 0), (x + 1.6, 0), (x + 1.6, L - b), (x, L - b)], fill=col, col=K, w=1.3)
        f.poly([(x, L - b), (x + 1.6, L - b), (x + 1.6, L), (x, L)], fill="#E5E5E5", col=GRAY, w=1.1)
        f.text((x + 0.8, L + 0.8), f"{nm}（{hh}時間）", 0, 0, K, 12.5, True)
        if burnt:
            f.text((x + 1.8, L - b / 2), burnt[i], 0, 0, GRAY, 11.5, True, "start")
        if rests:
            f.text((x + 1.8, (L - b) / 2), rests[i], 0, 0, K, 12, True, "start")
    return f.svg()

# ---------------------------------------------------------------- △OPQ を x 軸で回す（2023-2 Ⅳ(iii) の形）
def rot_x(Pp, Qx, mode, w=56, s=1.0, names=("P", "O", "Q")):
    O, P, Q = (0, 0), (Pp[0] * s, Pp[1] * s), (Qx * s, 0)
    P2 = (P[0], -P[1]); M = (P[0], 0)
    f = Fig(-0.8, Q[0] + 1.0, -P[1] - 1.0, P[1] + 1.2, w)
    f.line((-0.6, 0), (Q[0] + 0.8, 0), K, 1.0); f.line((0, -P[1] - 0.8), (0, P[1] + 1.0), K, 1.0)
    f.text((Q[0] + 0.8, 0), "x", -2, 14, K, 14, True); f.text((0, P[1] + 1.0), "y", 12, 6, K, 14, True)
    if mode == "tri":
        f.poly([O, P, Q], fill="#F6C9C9", col=RED, w=2.2)
        f.line(P, M, NAVY, 1.4, "4,3")
        f.text((Q[0] + 0.3, -0.9), "x 軸で1回転", 0, 0, PUR, 12, True, "end")
    else:
        f.poly([O, P, Q, P2], fill="#D6E4F7", col=NAVY, w=1.6)
        ve = [(M[0] + 0.28 * P[1] / 2 * math.cos(math.radians(t)), P[1] * math.sin(math.radians(t))) for t in range(0, 361, 6)]
        for a, b in zip(ve, ve[1:]):
            f.line(a, b, NAVY, 1.4 if a[0] >= M[0] - 0.001 else 1.0, None if a[0] >= M[0] - 0.001 else "4,3")
        f.poly([O, P, Q], fill="#d9d9d9", col=RED, w=2)
        f.line(M, P, RED, 3)
        f.text((M[0], P[1] / 2), "半径", 8, 0, RED, 12, True, "start")
        f.text((M[0] / 2, 0), "左の円すい", 0, 30, NAVY, 11, True)
        f.text(((M[0] + Q[0]) / 2 + 0.2, 0), "右", 0, 30, NAVY, 11, True)
    for p, t_, dx, dy in [(P, names[0], 4, -10), (O, names[1], -10, 12), (Q, names[2], 6, 14)]:
        f.dot(p, K, 3.2); lab(f, p, t_, dx, dy, K, 13)
    return f.svg()

# ---------------------------------------------------------------- 立方体（2023-2 Ⅵ の形）
CL = [("A", -12, -2), ("B", 6, -10), ("C", 12, -4), ("D", -4, -11), ("E", -12, 6), ("F", 6, 12), ("G", 12, 4), ("H", -12, -4)]
def cube(a, mode="plain", w=50):
    CV = dict(A=(0, 0, 4), B=(4, 0, 4), C=(4, 4, 4), D=(0, 4, 4), E=(0, 0, 0), F=(4, 0, 0), G=(4, 4, 0), H=(0, 4, 0), Pc=(4 / 3, 4 / 3, 8 / 3))
    CE = [("A", "B"), ("B", "C"), ("C", "D"), ("D", "A"), ("A", "E"), ("B", "F"), ("C", "G"), ("E", "F"), ("F", "G")]
    CH = [("E", "H"), ("H", "G"), ("D", "H")]
    tri = lambda f, P_: (f.line(P_["D"], P_["E"], K, 1.4), f.line(P_["B"], P_["E"], K, 1.4), f.line(P_["B"], P_["D"], K, 1.4))
    if mode == "plain":
        return solid(CV, CE, CH, w, labels=CL, dims=[("E", "F", str(a), 0, 14, NAVY)], extra=[tri])
    if mode == "be":
        return solid(CV, CE, CH, w, faces=[(["A", "B", "F", "E"], "#FFE08A")], red=[("B", "E")], labels=CL, rmarks=[("A", "B", "E")],
                     dims=[("A", "B", str(a), 0, -10, NAVY), ("A", "E", str(a), -12, 0, NAVY)])
    if mode == "deb":
        return solid(CV, CE, CH, w, faces=[(["D", "E", "B"], "#F6C9C9")], red=[("D", "E"), ("E", "B"), ("B", "D")], labels=CL)
    if mode == "abd":
        return solid(CV, CE, CH, w, faces=[(["A", "B", "D"], "#FFE08A")], red=[("A", "E")], labels=CL,
                     extra=[lambda f, P_: (f.line(P_["D"], P_["E"], K, 1.2, "4,3"), f.line(P_["B"], P_["E"], K, 1.2), f.line(P_["B"], P_["D"], K, 1.4))])
    if mode == "ap":
        return solid(CV, CE, CH, w, faces=[(["D", "E", "B"], "#D6E4F7")], dashred=[("A", "Pc")], labels=CL,
                     extra=[tri, lambda f, P_: (f.dot(P_["Pc"], RED, 3.2), f.text(P_["Pc"], "P", 10, 4, RED, 13, True))])

def eq_tri(side_lbl, half_lbl, w=36, fill="#F6C9C9", names=("D", "E", "B", "M")):
    s6 = math.sqrt(6)
    D, E, B, M = names
    return flat({D: (0, 2 * s6), E: (-2 * math.sqrt(2), 0), B: (2 * math.sqrt(2), 0), M: (0, 0)}, [[D, E, B]], w, fill=fill,
                red=[(D, M)], rmarks=[(M, B, D)], labels=[(D, 0, -10), (E, -10, 8), (B, 10, 8), (M, 8, 15)],
                dims=[(D, B, side_lbl, 22, 0, NAVY), (E, M, half_lbl, 0, 14, NAVY), (D, M, "?", -10, 0, RED)])

# ---------------------------------------------------------------- ℓ 上の2点と下の頂点（2023-1 Ⅰ(ix) の形）。x の文字つき
def tri_ext(ea, eb, ids=(), w=80):
    Lp, Rp = (0, 2), (3.2, 2)
    a_, b_ = math.radians(180 - ea), math.radians(180 - eb)
    t_ = (Rp[0] - Lp[0]) / (math.cos(a_) + math.sin(a_) * math.cos(b_) / math.sin(b_))
    Vp = (Lp[0] + t_ * math.cos(a_), Lp[1] - t_ * math.sin(a_))
    ex = lambda P, Q, k: (P[0] + (P[0] - Q[0]) * k, P[1] + (P[1] - Q[1]) * k)
    V = dict(L=Lp, R=Rp, V=Vp, l0=(-1.3, 2), l1=(4.5, 2), Le=ex(Lp, Vp, 0.45), Re=ex(Rp, Vp, 0.45),
             m0=(-1.3, Vp[1] + 0.45), m1=(4.5, Vp[1] + 0.45))
    ia, ib = 180 - ea, 180 - eb
    A = {1: ("L", "R", "V", 0.36, [f"① ∠VLR＝{ia}°", f"180°−{ea}°"], (-1.4, 0.7), RED),
         2: ("R", "L", "V", 0.36, [f"② ∠VRL＝{ib}°", f"180°−{eb}°"], (4.8, 0.7), NAVY),
         3: ("V", "L", "R", 0.32, ["③ x＝180°−①−②", f"＝180°−{ia}°−{ib}°＝{180 - ia - ib}°"], (3.6, Vp[1] - 0.6), K)}
    def deco(f, V_):
        f.text(V_["l1"], "ℓ", 8, -10, K, 14, True); f.line(V_["m0"], V_["m1"], K, 1.5); f.text(V_["m1"], "m", 8, -10, K, 14, True)
        if 3 not in ids:
            f.text(V_["V"], "x", 0, -9, RED, 14, True)
    return angfig(V, [("l0", "l1"), ("Le", "V"), ("Re", "V")], [A[i] for i in ids], (-2.8, 6.6, Vp[1] - (1.3 if 3 in ids else 0.7), 3.1), w,
                  labels=[("L", -4, -12), ("R", 4, -12), ("V", 0, 16)],
                  given=[("L", "l0", "V", 0.24, f"{ea}°", (-0.9, 1.55), K), ("R", "l1", "V", 0.24, f"{eb}°", (4.2, 1.55), K)],
                  polys=[(["L", "R", "V"], "#EEF1F6")], extra=[deco])
