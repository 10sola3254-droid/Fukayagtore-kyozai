# -*- coding: utf-8 -*-
"""数学の図（SVG）。座標は数学の座標 → SVG に変換して描く。"""
import math

FONT = 'font-family="BIZ UDPGothic, IPAGothic"'

class Fig:
    def __init__(self, xmin, xmax, ymin, ymax, w_mm=60, pad=4):
        self.xmin, self.xmax, self.ymin, self.ymax = xmin, xmax, ymin, ymax
        self.W = w_mm * 3.78  # px
        self.s = (self.W - 2 * pad * 3.78) / (xmax - xmin)
        self.H = (ymax - ymin) * self.s + 2 * pad * 3.78
        self.p = pad * 3.78
        self.items = []
    def P(self, x, y):
        return (self.p + (x - self.xmin) * self.s, self.H - self.p - (y - self.ymin) * self.s)
    def line(self, a, b, col="#222", w=1.4, dash=None):
        (x1, y1), (x2, y2) = self.P(*a), self.P(*b)
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.items.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}"{d}/>')
    def poly(self, pts, fill="#FFF6B3", col="none", w=1, op=1):
        s = " ".join(f"{self.P(*p)[0]:.1f},{self.P(*p)[1]:.1f}" for p in pts)
        self.items.append(f'<polygon points="{s}" fill="{fill}" fill-opacity="{op}" stroke="{col}" stroke-width="{w}"/>')
    def circle(self, c, r, col="#222", w=1.4, dash=None, fill="none"):
        x, y = self.P(*c)
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.items.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r*self.s:.1f}" stroke="{col}" stroke-width="{w}" fill="{fill}"{d}/>')
    def dot(self, c, col="#222", r=2.4):
        x, y = self.P(*c)
        self.items.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{col}"/>')
    def text(self, c, t, dx=0, dy=0, col="#222", size=11, bold=False, anchor="middle"):
        x, y = self.P(*c)
        b = ' font-weight="bold"' if bold else ""
        self.items.append(f'<text x="{x+dx:.1f}" y="{y+dy+size*0.35:.1f}" font-size="{size}" fill="{col}" text-anchor="{anchor}" {FONT}{b}>{t}</text>')
    def arc(self, c, r, a1, a2, col="#C00000", w=1.4, fill=None):
        """中心 c、半径 r（数学座標）、角 a1→a2（度・反時計回り）の扇形の弧"""
        x0, y0 = self.P(*c); R = r * self.s
        p1 = (x0 + R * math.cos(math.radians(a1)), y0 - R * math.sin(math.radians(a1)))
        p2 = (x0 + R * math.cos(math.radians(a2)), y0 - R * math.sin(math.radians(a2)))
        large = 1 if (a2 - a1) % 360 > 180 else 0
        if fill:
            self.items.append(f'<path d="M{x0:.1f},{y0:.1f} L{p1[0]:.1f},{p1[1]:.1f} A{R:.1f},{R:.1f} 0 {large} 0 {p2[0]:.1f},{p2[1]:.1f} Z" fill="{fill}" stroke="{col}" stroke-width="{w}"/>')
        else:
            self.items.append(f'<path d="M{p1[0]:.1f},{p1[1]:.1f} A{R:.1f},{R:.1f} 0 {large} 0 {p2[0]:.1f},{p2[1]:.1f}" fill="none" stroke="{col}" stroke-width="{w}"/>')
    def right(self, c, d1, d2, size=0.25, col="#222"):
        """直角マーク：c から方向 d1, d2（単位ベクトル）"""
        a = (c[0] + d1[0] * size, c[1] + d1[1] * size); b = (a[0] + d2[0] * size, a[1] + d2[1] * size); e = (c[0] + d2[0] * size, c[1] + d2[1] * size)
        self.line(a, b, col, 1); self.line(b, e, col, 1)
    def svg(self):
        return f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.W:.0f}" height="{self.H:.0f}" viewBox="0 0 {self.W:.0f} {self.H:.0f}">' + "".join(self.items) + "</svg>"

def ang(p, q):
    return math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))

def onc(c, r, deg):
    return (c[0] + r * math.cos(math.radians(deg)), c[1] + r * math.sin(math.radians(deg)))

def inter(p1, p2, p3, p4):
    """直線 p1p2 と p3p4 の交点"""
    x1, y1 = p1; x2, y2 = p2; x3, y3 = p3; x4, y4 = p4
    d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / d
    return (x1 + t * (x2 - x1), y1 + t * (y2 - y1))

def boxplot(vals5, lo=0, hi=30, step=5, w_mm=70, labels=True, col="#1F4E79"):
    """箱ひげ図 1本（最小・Q1・中央・Q3・最大）"""
    k = (hi - lo) / 10.0
    f = Fig(lo - 1, hi + 1, -1.2 * k, 2.4 * k, w_mm)
    mn, q1, md, q3, mx = vals5
    f.line((lo, 0), (hi, 0), "#888", 1)
    for v in range(lo, hi + 1, step):
        f.line((v, 0), (v, -0.25 * k), "#888", 1); f.text((v, -0.75 * k), str(v), size=10, col="#555")
    y = 1.0 * k
    f.line((mn, y), (q1, y), col, 1.8); f.line((q3, y), (mx, y), col, 1.8)
    f.line((mn, y - 0.3 * k), (mn, y + 0.3 * k), col, 1.8); f.line((mx, y - 0.3 * k), (mx, y + 0.3 * k), col, 1.8)
    f.poly([(q1, y - 0.5 * k), (q3, y - 0.5 * k), (q3, y + 0.5 * k), (q1, y + 0.5 * k)], fill="#e8f0f8", col=col, w=1.8)
    f.line((md, y - 0.5 * k), (md, y + 0.5 * k), "#C00000", 2.4)
    if labels:
        for i, (v, t) in enumerate([(mn, "最小"), (q1, "Q1"), (md, "中央値"), (q3, "Q3"), (mx, "最大")]):
            f.text((v, y + (0.9 if i % 2 == 0 else 1.3) * k), f"{t} {v:g}", size=9, col="#C00000" if t == "中央値" else "#333")
    return f.svg()
