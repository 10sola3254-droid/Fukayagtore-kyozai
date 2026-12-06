# -*- coding: utf-8 -*-
"""放物線 y=ax² と直線 y=mx+n の図（類題プリント用。数字を変えても使える）"""
import os, sys, math
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "r5"))
sys.path.insert(0, os.path.join(HERE, ".."))
from svgfig import Fig
from fig5 import callout, lab, rmark, arrow, NAVY, RED, GRN, K, GRAY, YEL

def fs(v):
    """数を表示用の文字に（分数は a/b ではなく、ここでは小数にしない：整数だけ想定）"""
    v = Fr(v).limit_denominator(100)
    s = str(abs(v.numerator)) if v.denominator == 1 else f"{abs(v.numerator)}/{v.denominator}"
    return ("−" if v < 0 else "") + s

class PL:
    def __init__(self, a, m, n, xa, xb, pad=1.2):
        self.a, self.m, self.n, self.xa, self.xb = Fr(a), Fr(m), Fr(n), xa, xb
        self.A = (xa, float(self.a * xa * xa)); self.B = (xb, float(self.a * xb * xb))
        self.D = (0, float(self.n)); self.O = (0, 0)
        ys = [self.A[1], self.B[1], self.D[1], 0]
        self.x0, self.x1 = min(xa, 0) - pad * 1.6, max(xb, 0) + pad * 1.6
        self.y0, self.y1 = min(ys) - pad * 1.2, max(ys) + pad * 1.4
    def lp(self, x):
        return float(self.m * x + self.n)
    def fig(self, w=60):
        # 縦横の比をそろえる（ゆがむと三平方の図がおかしくなる）
        return Fig(self.x0, self.x1, self.y0, self.y1, w)
    def base(self, f, pc=NAVY, lc=K, pw=2, lw=1.6, labels=True):
        f.line((self.x0 + 0.2, 0), (self.x1 - 0.2, 0), K, 1.1); f.line((0, self.y0 + 0.2), (0, self.y1 - 0.2), K, 1.1)
        f.text((self.x1 - 0.2, 0), "x", -2, 14, K, 14, True); f.text((0, self.y1 - 0.2), "y", 11, 6, K, 14, True)
        f.text((0, 0), "O", -10, 12, K, 14, True)
        if pc:
            pts = []
            N = 240
            for i in range(N + 1):
                x = self.x0 + (self.x1 - self.x0) * i / N
                y = float(self.a) * x * x
                if self.y0 <= y <= self.y1 - 0.3:
                    pts.append((x, y))
            for p, q in zip(pts, pts[1:]):
                if abs(p[0] - q[0]) < (self.x1 - self.x0) / N * 1.5:
                    f.line(p, q, pc, pw)
        if lc:
            # 直線を図のわくの中だけでかく
            xs = []
            for x in (self.x0 + 0.3, self.x1 - 0.3):
                xs.append(x)
            if self.m != 0:
                for y in (self.y0 + 0.3, self.y1 - 0.3):
                    xs.append(float((Fr(y).limit_denominator(1000) - self.n) / self.m))
            ok = sorted(x for x in xs if self.x0 + 0.29 <= x <= self.x1 - 0.29 and self.y0 + 0.29 <= self.lp(x) <= self.y1 - 0.29)
            if len(ok) >= 2:
                f.line((ok[0], self.lp(ok[0])), (ok[-1], self.lp(ok[-1])), lc, lw)
        if labels:
            self.pt(f, self.A, "A"); self.pt(f, self.B, "B")
    def pt(self, f, p, t, col=K, r=3.5, size=14):
        f.dot(p, col, r)
        dx = -12 if p[0] <= 0 else 12
        lab(f, p, t, dx, -6, col, size)

def fig_problem(pl, w=58):
    f = pl.fig(w); pl.base(f); return f.svg()

def fig_step(pl, mode, w=58, note=None):
    f = pl.fig(w)
    A, B, D, O = pl.A, pl.B, pl.D, pl.O
    xa, xb = pl.xa, pl.xb
    cx = (pl.x0 + pl.x1) / 2
    top = pl.y1 - 0.8
    if mode == "a_line":       # A は直線の上
        pl.base(f, pc="#BBB", lc=RED, lw=2.4, labels=False)
        f.line((xa, 0), A, K, 1.2, "4,3"); f.line(A, (0, A[1]), K, 1.2, "4,3")
        f.dot((xa, 0), K, 3); f.text((xa, 0), fs(xa), 0, 15, K, 13, True)
        f.text((0, A[1]), fs(A[1]), 9 if xa < 0 else -9, 4, RED, 13, True, "start" if xa < 0 else "end")
        pl.pt(f, A, "A", RED)
        callout(f, A, (cx - (pl.x1 - pl.x0) * 0.18, top), note or [f"直線に x＝{fs(xa)}", f"→ y＝{fs(A[1])}"], RED, 10.5)
    elif mode == "a_parab":    # A は放物線の上
        pl.base(f, pc=RED, lc="#BBB", pw=2.6, labels=False)
        pl.pt(f, A, f"A({fs(xa)}，{fs(A[1])})", RED, size=13)
        callout(f, A, (cx - (pl.x1 - pl.x0) * 0.18, top), note or ["y＝ax² に", f"x＝{fs(xa)}、y＝{fs(A[1])}"], RED, 10.5)
    elif mode == "ab_parab":   # A と B は放物線の上（x 座標から y 座標）
        pl.base(f, pc=RED, lc="#BBB", pw=2.6, labels=False)
        for P_, t in ((A, "A"), (B, "B")):
            f.line((P_[0], 0), P_, K, 1.2, "4,3"); f.dot((P_[0], 0), K, 3); f.text((P_[0], 0), fs(P_[0]), 0, 15, K, 13, True)
            pl.pt(f, P_, f"{t}({fs(P_[0])}，{fs(P_[1])})", RED, size=13)
    elif mode == "line_ab":    # 2点を通る直線
        pl.base(f, pc="#BBB", lc=RED, lw=2.4)
        f.line(A, (B[0], A[1]), NAVY, 1.4, "4,3"); f.line((B[0], A[1]), B, NAVY, 1.4, "4,3")
        f.text(((A[0] + B[0]) / 2, A[1]), f"右へ {fs(B[0] - A[0])}", 0, -8 if B[1] > A[1] else 16, NAVY, 12, True)
        f.text((B[0], (A[1] + B[1]) / 2), f"{'上へ' if B[1] > A[1] else '下へ'} {fs(abs(B[1] - A[1]))}", 8, 0, NAVY, 12, True, "start")
        pl.pt(f, D, "", RED, 4)
        callout(f, D, (cx + (pl.x1 - pl.x0) * 0.22, top), note or [f"切片 {fs(D[1])}"], RED, 10.5)
    elif mode == "b":          # 交点 B
        pl.base(f, pc=NAVY, lc=K, labels=False)
        f.line((xb, 0), B, K, 1.2, "4,3"); f.dot((xb, 0), K, 3); f.text((xb, 0), fs(xb), 0, 15, K, 13, True)
        pl.pt(f, A, "A"); pl.pt(f, B, "B", RED)
        callout(f, B, (cx - (pl.x1 - pl.x0) * 0.2, top), note or [f"x＝{fs(xb)} を直線に", f"y＝{fs(B[1])}"], RED, 10.5)
    elif mode == "tri":        # 直角三角形 ACB
        pl.base(f, pc="#CCC", lc="#999")
        C = (B[0], A[1]) if B[1] > A[1] else (A[0], B[1])
        f.poly([A, C, B], fill="#EEF4FB", col=K, w=1.4)
        f.line(A, B, RED, 3); rmark(f, C, A, B, (pl.x1 - pl.x0) * 0.04)
        pl.pt(f, A, "A"); pl.pt(f, B, "B")
        f.dot(C, K, 3); lab(f, C, "C", 10, 14, K, 14)
        if C[1] == A[1]:
            f.text(((A[0] + C[0]) / 2, C[1]), fs(C[0] - A[0]), 0, 17, NAVY, 14, True)
            f.text((C[0], (C[1] + B[1]) / 2), fs(B[1] - C[1]), 12, 4, NAVY, 14, True, "start")
        else:
            f.text(((C[0] + B[0]) / 2, C[1]), fs(B[0] - C[0]), 0, 17, NAVY, 14, True)
            f.text((C[0], (C[1] + A[1]) / 2), fs(A[1] - C[1]), -12, 4, NAVY, 14, True, "end")
    elif mode == "d":
        pl.base(f, pc="#BBB", lc=K)
        f.line(O, D, RED, 3.4); pl.pt(f, D, "D", RED)
        callout(f, D, (cx + (pl.x1 - pl.x0) * 0.22, top * 0.55), note or [f"切片は {fs(D[1])}", f"D(0，{fs(D[1])})"], RED, 10.5)
    elif mode in ("oad", "obd"):
        pl.base(f, pc="#DDD", lc="#999", labels=False)
        P_ = A if mode == "oad" else B
        f.poly([O, P_, D], fill=YEL, col=K, w=1.6)
        f.line(O, D, RED, 3.2)
        f.line(P_, (0, P_[1]), NAVY, 1.8, "4,3")
        f.text((P_[0] / 2, P_[1]), fs(abs(P_[0])), 0, -9, NAVY, 14, True)
        f.text((0, D[1] / 2), fs(D[1]), 10 if P_[0] < 0 else -10, 0, RED, 14, True, "start" if P_[0] < 0 else "end")
        pl.pt(f, P_, "A" if mode == "oad" else "B"); lab(f, D, "D", 12 if P_[0] < 0 else -12, -6, K, 14)
        callout(f, (P_[0] / 2, P_[1]), (P_[0] * 0.55, top), note or [f"高さ＝{fs(abs(P_[0]))}", "（x 座標の大きさ）"], NAVY, 10)
    elif mode == "oab":        # △OAB 全体
        pl.base(f, pc="#DDD", lc="#999")
        f.poly([O, A, B], fill=YEL, col=K, w=1.6)
        f.line(O, D, RED, 2.6); lab(f, D, "D", 12 if A[0] < 0 else -12, -8, RED, 13)
    elif mode == "oh":         # 垂線 OH
        pl.base(f, pc="#DDD", lc=K)
        f.poly([O, A, B], fill="#E4ECF7", col=K, w=1.4)
        m = float(pl.m); n = float(pl.n)
        hx = -m * n / (1 + m * m); H = (hx, m * hx + n)
        f.line(A, B, NAVY, 3); f.line(O, H, RED, 3)
        rmark(f, H, O, B if abs(H[0] - B[0]) > 0.01 else A, (pl.x1 - pl.x0) * 0.035, RED)
        same = "A" if abs(H[0] - A[0]) < 1e-6 else ("B" if abs(H[0] - B[0]) < 1e-6 else None)
        if same == "A":
            pl.pt(f, A, "A＝H"); pl.pt(f, B, "B")
        elif same == "B":
            pl.pt(f, A, "A"); pl.pt(f, B, "B＝H")
        else:
            pl.pt(f, A, "A"); pl.pt(f, B, "B"); pl.pt(f, H, "H", RED)
        callout(f, (H[0] / 2, H[1] / 2), (cx + (pl.x1 - pl.x0) * 0.15 * (1 if H[0] < 0 else -1), top * 0.45), note or ["OH（高さ）＝?"], RED, 10.5)
    elif mode == "ratio":      # AC：CB を x のきょりで
        pl.base(f, pc="#CCC", lc=K)
        f.line(A, D, RED, 3.2); f.line(D, B, NAVY, 3.2)
        pl.pt(f, D, "C", K)
        f.line(A, (A[0], 0), RED, 1.2, "4,3"); f.line(B, (B[0], 0), NAVY, 1.2, "4,3")
        y_ = -0.45 * (pl.y1 - pl.y0) / 10
        f.line((A[0], y_), (0, y_), RED, 2.2); f.line((0, y_), (B[0], y_), NAVY, 2.2)
        f.text((A[0] / 2, y_), fs(-A[0]), 0, 16, RED, 14, True); f.text((B[0] / 2, y_), fs(B[0]), 0, 16, NAVY, 14, True)
        pl.pt(f, A, "A"); pl.pt(f, B, "B")
    return f.svg()
