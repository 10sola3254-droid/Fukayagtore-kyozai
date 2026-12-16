# -*- coding: utf-8 -*-
"""2021 類題プリントで使う図（数字を変えられるもの）"""
from figs23 import *   # noqa
from kit import L, inter   # noqa
import math


def fig_dart(a, b, c, stage=0):
    """ブーメラン形。左下の角 a，右下の角 b，へこんだ角 c（＝a＋b＋x），上の角 x。stage1：補助線と外角"""
    Lp, Rp, T, D = (30, 190), (260, 190), (150, 30), (165, 130)
    s = ''
    if stage == 1:
        E = inter(Rp, D, Lp, T)
        s += poly([Lp, Rp, E], '#bbdefb', 'none', 0, 0.6) + poly([E, T, D], '#fff59d', 'none', 0, 0.8)
        s += line(D, E, RED, 2, '6,4') + L(E, 'E', -12, -4, 14, RED, 'bold')
        s += L(E, '%d°' % (a + b), 30, 18, 12, ORG, 'bold')
    s += line(Lp, Rp) + line(Lp, T) + line(T, D) + line(D, Rp)
    s += angmark(Lp, Rp, T, 26, '#000', 1.3) + L(Lp, '%d°' % a, 46, -10, 13)
    s += angmark(Rp, Lp, D, 22, '#000', 1.3) + L(Rp, '%d°' % b, -40, -8, 13)
    s += angmark(D, T, Rp, 14, '#000', 1.3) + L(D, '%d°' % c, 30, 8, 13)
    s += angmark(T, Lp, D, 26, GRN if stage else '#000', 1.6) + L(T, 'x' if not stage else 'x＝%d°' % (c - a - b), 0 if not stage else 34, 40, 14, GRN if stage else '#000', 'bold')
    return ns(svg(290, 210, s))


NETS21 = {
    'ア': {(1, 0): 'A', (1, 1): 'B', (1, 2): '', (1, 3): '', (0, 0): '', (2, 0): ''},
    'イ': {(1, 0): 'A', (1, 1): '', (1, 2): 'B', (1, 3): '', (0, 1): '', (2, 3): ''},
    'ウ': {(1, 0): '', (1, 1): 'B', (1, 2): '', (1, 3): '', (0, 1): 'A', (2, 1): ''},
    'エ': {(1, 0): '', (1, 1): '', (1, 2): '', (1, 3): 'B', (0, 2): 'A', (2, 2): ''},
}


def netfig21(key, hl=(), k=24):
    net = NETS21[key]
    s = ''
    for (r, c), lab in net.items():
        x, y = 6 + c * k, 6 + r * k
        fill = '#fff59d' if (r, c) in hl else ('#ffcdd2' if lab else '#fff')
        s += '<rect x="%d" y="%d" width="%d" height="%d" fill="%s" stroke="#000" stroke-width="1.4"/>' % (x, y, k, k, fill)
        if lab:
            s += text((x + k / 2, y + k / 2 + 5), lab, 14, RED, 'middle', 'bold')
    return ns(svg(12 + 4 * k, 12 + 3 * k, s))


def nets_row(hlmap=None):
    return '<div style="display:flex;gap:2mm">' + ''.join('<div style="text-align:center;width:30mm"><b>%s</b>%s</div>' % (kk, netfig21(kk, (hlmap or {}).get(kk, ()))) for kk in 'アイウエ') + '</div>'


def rope(C, hull, R=1.0, stage=0, k=16):
    """円（中心 C）を並べてひもで巻く。hull は外側の中心（反時計回り）"""
    xs = [c[0] for c in C]
    ys = [c[1] for c in C]
    mg = 26 if stage == 2 else 10
    ox, oy = mg + (R - min(xs)) * k, mg + (max(ys) + R) * k
    W = (max(xs) - min(xs) + 2 * R) * k + 2 * mg
    H = (max(ys) - min(ys) + 2 * R) * k + 2 * mg
    P = lambda p: (ox + p[0] * k, oy - p[1] * k)
    s = ''
    n = len(hull)
    for c in C:
        s += circle(P(c), R * k, '#999' if stage else '#000', 1.2) + dot(P(c), 2.5)
    for i in range(n):
        a, b = hull[i], hull[(i + 1) % n]
        dx, dy = b[0] - a[0], b[1] - a[1]
        dl = math.hypot(dx, dy)
        nx, ny = dy / dl, -dx / dl
        pa, pb = (a[0] + nx * R, a[1] + ny * R), (b[0] + nx * R, b[1] + ny * R)
        s += line(P(pa), P(pb), BLU if stage else '#000', 3 if stage else 1.8)
        if stage == 2:
            s += line(P(a), P(b), BLU, 1.2, '4,3')
    for i in range(n):
        v = hull[i]
        prv, nxt = hull[i - 1], hull[(i + 1) % n]
        a1 = math.degrees(math.atan2(v[1] - prv[1], v[0] - prv[0])) - 90
        a2 = math.degrees(math.atan2(nxt[1] - v[1], nxt[0] - v[0])) - 90
        if n == 2:
            a1, a2 = (90, 270) if i == 0 else (-90, 90)
        sweep = (a2 - a1) % 360
        pts = [P((v[0] + R * math.cos(math.radians(a1 + sweep * t / 30)), v[1] + R * math.sin(math.radians(a1 + sweep * t / 30)))) for t in range(31)]
        s += pline(pts, RED if stage else '#000', 3 if stage else 1.8)
        if stage == 2:
            am = a1 + sweep / 2
            s += L(P((v[0] + (R + 0.9) * math.cos(math.radians(am)), v[1] + (R + 0.9) * math.sin(math.radians(am)))), '%d°' % round(sweep), 0, 4, 11, RED, 'bold')
    return ns(svg(int(W), int(H), s))


def rope_row4(stage=0, R=1.0):
    C = [(2 * R * i, 0) for i in range(4)]
    return rope(C, [C[0], C[3]], R, stage)


def rope_sq4(stage=0, R=1.0):
    C = [(0, 0), (2 * R, 0), (2 * R, 2 * R), (0, 2 * R)]
    return rope(C, C, R, stage)


def rope_row2(stage=0, R=1.0):
    C = [(0, 0), (2 * R, 0)]
    return rope(C, C, R, stage)


def rope_tri(stage=0, R=1.0):
    h3 = R * math.sqrt(3)
    C = [(0, 0), (2 * R, 0), (R, h3)]
    return rope(C, C, R, stage)
