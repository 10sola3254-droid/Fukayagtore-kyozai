# -*- coding: utf-8 -*-
"""類題プリント 2025 数学の図"""
import math
from mfigs import *   # noqa
from figs import Fig, Plane

LBLU = '#dfe7f1'
LORG = '#fbd9bd'


def fig_steps(cells, unit='2cm', mode=0, s=30):
    """正方形をならべた図。cells=[(段, 軸からの列)]。右はしが回転の軸 ℓ。mode=1 で段ごとに色と半径"""
    rows = max(r for r, c in cells)
    cmax = max(c for r, c in cells)
    ax = 20 + cmax * s
    f = Fig(ax + (150 if mode else 40), rows * s + 46)
    for r, c in cells:
        x = ax - c * s; y = 16 + (r - 1) * s
        fill = (LORG if r % 2 else LBLU) if mode else '#eee'
        f.poly([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], '#111', 1.6, fill=fill)
    f.line(ax, 4, ax, rows * s + 30, '#1f4e79', 2.2, '8,4')
    f.text(ax + 10, 12, 'ℓ', 18, '#1f4e79', italic=True)
    c0 = min(c for r, c in cells if r == rows)
    f.text(ax - c0 * s + s / 2, rows * s + 34, unit, 13)
    if mode:
        u = float(unit.replace('cm', ''))
        for r in range(1, rows + 1):
            cs = sorted(c for rr, c in cells if rr == r)
            outer = cs[-1] * u
            inner = (cs[0] - 1) * u
            txt = '%d段目：半径 %g' % (r, outer) if inner == 0 else '%d段目：半径 %g〜%g' % (r, inner, outer)
            f.text(ax + 10, 16 + (r - 0.5) * s + 5, txt, 13, '#1f4e79', anchor='start')
    return f.svg()


def fig_circle(theta, mode=0, xlab=True, show=None):
    """円 O に二等辺三角形 ABC（AB＝AC）。∠OBC＝theta。show: 解答で書きこむ角 dict"""
    f = Fig(240, 236)
    cx, cy, r = 120, 120, 96
    phi = 90 - theta

    def P(deg):
        return (cx + r * math.cos(math.radians(deg)), cy - r * math.sin(math.radians(deg)))
    A = P(90); B = P(270 - phi); C = P(270 + phi); O = (cx, cy)
    f.circle(cx, cy, r, '#111', 1.8)
    if mode == 1:
        f.poly([O, B, C], 'none', 0, fill=LBLU)
    f.poly([A, B, C]); f.line(*O, *B); f.line(*O, *C); f.dot(*O, 3.5)
    for p, s, dx, dy in [(A, 'A', 0, -10), (B, 'B', -12, 10), (C, 'C', 12, 10), (O, 'O', 12, -10)]:
        f.text(p[0] + dx, p[1] + dy, s, 16, bold=True)
    for k, (txt, col) in (show or {}).items():
        pos = {'OBC': (B[0] + 42, B[1] - 6), 'OCB': (C[0] - 42, C[1] - 6), 'BOC': (O[0], O[1] + 26),
               'BAC': (A[0], A[1] + 38), 'x': (B[0] + 26, B[1] - 30), 'ABC': (B[0] + 20, B[1] - 46)}[k]
        f.text(pos[0], pos[1], txt, 14, col, bold=True)
    return f.svg()


def fig_ring(names, mode=0):
    """円形にならんだマス（A が上、右回り）"""
    n = len(names)
    f = Fig(230, 170)
    cx, cy, rx, ry = 115, 88, 80, 58
    f.add('<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="none" stroke="#999" stroke-width="1.5"/>' % (cx, cy, rx, ry))
    for i, k in enumerate(names):
        a = math.radians(90 - 360 * i / n)
        x, y = cx + rx * math.cos(a), cy - ry * math.sin(a)
        f.poly([(x - 14, y - 14), (x + 14, y - 14), (x + 14, y + 14), (x - 14, y + 14)], '#111', 1.8, fill='#fff' if k != 'A' else '#fff3c4')
        f.text(x, y + 6, k, 17, bold=True)
    f.arrow(150, 16, 178, 34, '#c00000', 2); f.text(196, 16, '右回り', 13, '#c00000')
    return f.svg()


def _cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def _cdiv(a, b):
    d = b[0] ** 2 + b[1] ** 2
    return ((a[0] * b[0] + a[1] * b[1]) / d, (a[1] * b[0] - a[0] * b[1]) / d)


def fig_sim(mode=0, labels=None):
    """D は BC 上。△ABD∽△ACE（E は A を中心に回して広げた位置）。mode 1: △ABD と △ACE に色、2: ●（∠ABC＝∠ADE）"""
    A = (95, 22); B = (22, 182); C = (212, 182); D = (88, 182)
    z = _cdiv((C[0] - A[0], C[1] - A[1]), (B[0] - A[0], B[1] - A[1]))
    w = _cmul(z, (D[0] - A[0], D[1] - A[1]))
    E = (A[0] + w[0], A[1] + w[1])
    f = Fig(int(max(E[0], C[0]) + 30), 212)
    if mode == 1:
        f.poly([A, B, D], 'none', 0, fill=LORG); f.poly([A, C, E], 'none', 0, fill=LBLU)
    f.poly([A, B, C]); f.line(*A, *D); f.line(*A, *E); f.line(*D, *E); f.line(*C, *E)
    for p, s, dx, dy in [(A, 'A', 0, -8), (B, 'B', -10, 12), (C, 'C', 2, 18), (D, 'D', 0, 18), (E, 'E', 13, 4)]:
        f.text(p[0] + dx, p[1] + dy, s, 16, bold=True)
    for (x, y, t, c) in (labels or []):
        f.text(x, y, t, 14, c, bold=True)
    return f.svg(), dict(A=A, B=B, C=C, D=D, E=E)


def fig_sq(a, ax_, t, mode=0, xr=None, yr=None, w=250, h=260, lab=None):
    """y＝ax² と正方形 ABCD（A(ax_, a·ax_²)、B(t, yA)、C(t, yA+t−ax_)、D）"""
    yA = a * ax_ * ax_
    side = t - ax_
    A, B, C, D = (ax_, yA), (t, yA), (t, yA + side), (ax_, yA + side)
    x0, x1 = xr or (ax_ - 1.5, t + 2)
    y0, y1 = yr or (-1, yA + side + 2)
    pl = Plane(w, h, x0, x1, y0, y1)
    import math as _m
    xm = _m.sqrt((y1 - 0.3) / a)
    pl.curve(lambda x: a * x * x, -xm, xm)
    if mode >= 1:
        pl.poly([(pl.X(p[0]), pl.Y(p[1])) for p in (A, B, C, D)], '#d9822b', 2.4, fill='#fff3e0')
    else:
        pl.poly([(pl.X(p[0]), pl.Y(p[1])) for p in (A, B, C, D)], '#111', 1.8)
    names = lab or {}
    pl.pt(A, names.get('A', 'A'), (-12 if len(names.get('A', 'A')) < 3 else 30), (-8 if len(names.get('A', 'A')) < 3 else 18), size=14); pl.pt(B, names.get('B', 'B'), 14, 14, size=14)
    pl.pt(C, names.get('C', 'C'), (14 if len(names.get('C', 'C')) < 3 else -34), (-6 if len(names.get('C', 'C')) < 3 else 16), size=14); pl.lab(D, names.get('D', 'D'), -12, -8, size=14)
    return pl
