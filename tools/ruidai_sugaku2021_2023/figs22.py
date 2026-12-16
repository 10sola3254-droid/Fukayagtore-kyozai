# -*- coding: utf-8 -*-
"""2022 類題プリントで使う図（数字を変えられるもの）"""
from figs23 import *   # noqa
import math


def fig_circ(deg, stage=0, R=95):
    """円 O。∠AOC＝deg（上側）、B は上側の弧の上。x＝∠ABC＝(360−deg)/2。stage1：反対側の中心角と答え"""
    O = (150, 135)
    pa = lambda a: (O[0] + R * math.cos(math.radians(a)), O[1] - R * math.sin(math.radians(a)))
    A, C, B = pa(90 - deg / 2), pa(90 + deg / 2), pa(80)
    s = circle(O, R) + line(O, A) + line(O, C) + line(B, A) + line(B, C)
    s += angmark(O, C, A, 18, '#000', 1.4, label='%d°' % deg, lsize=13, ldist=30)
    if stage:
        s += '<path d="M%.1f %.1f A%d %d 0 1 0 %.1f %.1f" fill="none" stroke="%s" stroke-width="4" opacity="0.7"/>' % (*C, R, R, *A, ORG)
        s += angmark(B, C, A, 22, RED, 2, fill='#ffcdd2', label='%d°' % ((360 - deg) / 2), lsize=13, lcolor=RED, at=(B[0] + 60, B[1] + 4))
        s += text((O[0], O[1] + R + 16), '反対側の中心角 %d°' % (360 - deg), 12, ORG, 'middle', 'bold')
    else:
        s += angmark(B, C, A, 16, '#000', 1.2) + text((B[0] + 2, B[1] + 30), 'x', 14)
    s += dot(O, 3.5) + text((O[0], O[1] + 16), 'O', 13) + text((A[0] + 12, A[1] + 2), 'A', 13) + text((C[0] - 12, C[1] + 2), 'C', 13) + text((B[0] + 4, B[1] - 10), 'B', 13)
    return ns(svg(300, 255 if stage else 245, s))


def fig_signs(a, b, c, w=240, h=220):
    lines = [(a, b, BLU, '')] if a is not None else []
    return ns(fig_func(lambda x: c / x, (-6, 6), (-6, 6), (), lines, w, h))


def fig_x(ab, cd, stage=0, k=14, ef=True):
    """AB と CD が平行（たて）。AD と BC の交点 E、E から下ろした EF も平行"""
    k = 150 / max(ab, cd)
    B, D = (50, 190), (200, 190)
    A, C = (B[0], 190 - ab * k), (D[0], 190 - cd * k)
    t = ab / (ab + cd)
    E = (A[0] + (D[0] - A[0]) * t, A[1] + (D[1] - A[1]) * t)
    F = (E[0], 190)
    s = line(A, B, '#000', 2) + line(C, D, '#000', 2) + line(B, D) + line(A, D) + line(C, B)
    if ef:
        s += line(E, F, RED if stage else '#000', 2.4)
    s += dim(A, B, '%gcm' % ab, 16, '#333', 13, side=-1) + dim(D, C, '%gcm' % cd, 16, '#333', 13, side=-1)
    for p, nm, dx, dy in ((A, 'A', -10, -6), (B, 'B', -10, 10), (C, 'C', 10, -6), (D, 'D', 10, 10), (E, 'E', 0, -12), (F, 'F', 0, 14)):
        s += text((p[0] + dx, p[1] + dy), nm, 13)
    if stage:
        s += text(((B[0] + F[0]) / 2, 205), '%d' % ab, 13, BLU, 'middle', 'bold') + text(((F[0] + D[0]) / 2, 205), '%d' % cd, 13, ORG, 'middle', 'bold')
    return ns(svg(265, 215, s))


def cups2(rs, hs, labs=('S', 'M', 'L'), k=9, show=True):
    s = ''
    x = 10
    for r, hh, lab, col in zip(rs, hs, labs, ('#fff59d', '#ffe0b2', '#bbdefb')):
        R, H = r * k, hh * k
        cx = x + R
        top = 150 - H
        s += '<path d="M%.1f %.1f L%.1f %.1f A%.1f %.1f 0 0 0 %.1f %.1f L%.1f %.1f" fill="%s" stroke="#000" stroke-width="1.4"/>' % (cx - R, top, cx - R, 150, R, R * 0.25, cx + R, 150, cx + R, top, col)
        s += '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="#fff" stroke="#000" stroke-width="1.4"/>' % (cx, top, R, R * 0.25)
        s += text((cx, 178), lab, 13, '#000', 'middle', 'bold') + (text((cx, top - R * 0.25 - 8), '半径%g・高さ%g' % (r, hh), 10, BLU) if show else '')
        x += 2 * R + 22
    return ns(svg(int(x), 190, s))
