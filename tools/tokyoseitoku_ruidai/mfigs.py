# -*- coding: utf-8 -*-
"""類題プリント（数学）で使う図"""
import math
from mprint import *   # noqa
from figs import Plane


def solid(P, edges, hidden=(), red=(), org=(), gray=(), labels=None, W=260, H=210, lab_off=None):
    """見取図。P: 点名→座標、edges: ['AB', ...]、hidden: 点線の辺、red/org: 色をつける辺、gray: うすくする辺"""
    s = ''
    for e in edges:
        a, b = P[e[0]], P[e[1]]
        dash = '6,4' if e in hidden else None
        col, w = '#000', 1.6
        if e in gray:
            col, w = '#bbb', 1.3
        if e in org:
            col, w = ORG, 3.2
        if e in red:
            col, w = RED, 3.6
        s += line(a, b, col, w, dash)
    off = lab_off or {}
    for k, p in P.items():
        dx, dy = off.get(k, (0, 0))
        s += text((p[0] + dx, p[1] + dy), k, 16, '#000', 'middle', 'bold')
    return svg(W, H, s)


CUBOID = dict(A=(40, 60), B=(170, 60), C=(220, 25), D=(90, 25), E=(40, 165), F=(170, 165), G=(220, 130), H=(90, 130))
CUBOID_E = ['AB', 'BC', 'CD', 'DA', 'EF', 'FG', 'GH', 'HE', 'AE', 'BF', 'CG', 'DH']
CUBOID_OFF = dict(A=(-12, -4), B=(4, -12), C=(12, -4), D=(-6, -12), E=(-12, 6), F=(4, 14), G=(12, 6), H=(-12, -8))


def fig_cuboid(red=(), org=(), gray=()):
    return solid(CUBOID, CUBOID_E, hidden=('GH', 'HE', 'DH'), red=red, org=org, gray=gray, lab_off=CUBOID_OFF, W=250, H=185)


PRISM = dict(A=(40, 45), B=(200, 45), C=(140, 15), D=(40, 170), E=(200, 170), F=(140, 140))
PRISM_E = ['AB', 'BC', 'CA', 'DE', 'EF', 'FD', 'AD', 'BE', 'CF']
PRISM_OFF = dict(A=(-12, -4), B=(12, -4), C=(0, -10), D=(-12, 6), E=(12, 6), F=(0, -12))


def fig_prism(red=(), org=(), gray=()):
    return solid(PRISM, PRISM_E, hidden=('DF', 'FD', 'EF', 'CF'), red=red, org=org, gray=gray, lab_off=PRISM_OFF, W=240, H=190)


def eqtri(n=12, bp=3, stage=0, lens=None):
    """正三角形 ABC（A 上・B 左下・C 右下）、P は BC 上、Q は AC 上、∠APQ＝60°"""
    k = 220 / n
    B_ = (25, 215); C_ = (245, 215); A_ = (135, 215 - 220 * math.sqrt(3) / 2)
    P_ = (B_[0] + bp * k, 215)
    cq = bp * (n - bp) / n
    Q_ = lerp(C_, A_, cq / n)
    s = ''
    if stage >= 1:
        s += poly([A_, B_, P_], '#ffe082', ORG, 1, 0.75) + poly([P_, C_, Q_], '#bbdefb', BLU, 1, 0.75)
    s += poly([A_, B_, C_], 'none', '#000', 1.8) + line(A_, P_, '#000', 1.6) + line(P_, Q_, '#000', 1.6)
    s += text((A_[0], A_[1] - 13), 'A', 16, '#000', 'middle', 'bold') + text((B_[0] - 12, B_[1] + 4), 'B', 16, '#000', 'middle', 'bold')
    s += text((C_[0] + 12, C_[1] + 4), 'C', 16, '#000', 'middle', 'bold') + text((P_[0], P_[1] + 16), 'P', 16, '#000', 'middle', 'bold')
    s += text((Q_[0] + 14, Q_[1] - 2), 'Q', 16, '#000', 'middle', 'bold')
    s += angmark(P_, Q_, A_, 22, RED, 2)
    s += text((P_[0] + 14, P_[1] - 40), '60°', 14, RED, 'middle', 'bold')
    if stage >= 1:
        s += angmark(B_, P_, A_, 22, BLU, 2, fill='#90caf9') + angmark(C_, Q_, P_, 22, BLU, 2, fill='#90caf9')
    if stage >= 2:
        s += angmark(A_, B_, P_, 30, ORG, 2.2, fill='#ffcc80') + angmark(P_, C_, Q_, 30, ORG, 2.2, fill='#ffcc80')
    if lens:
        pts = dict(A=A_, B=B_, C=C_, P=P_, Q=Q_)
        for (a, b, t, dx, dy) in lens:
            mm = lerp(pts[a], pts[b], 0.5)
            s += text((mm[0] + dx, mm[1] + dy), t, 16, RED, 'middle', 'bold')
    return svg(270, 252, s)
