# -*- coding: utf-8 -*-
"""類題プリント用の図（数値を変えられる形）"""
import math
from rd import *                       # noqa
from p_zukei import cube, lab, tree, cards_line, ENSHU, NITON, SANHEI   # noqa
from p_keisan import HENKA             # noqa
from p_dai2 import circ_inter, arc_around   # noqa


def cp(cx, cy, r, deg):
    return (cx + r * math.cos(math.radians(deg)), cy - r * math.sin(math.radians(deg)))


# ---------- 円周角 ----------
def fig_circ(alpha, ask='OBC', stage=0):
    """∠BAC=alpha。ask='BOC' は中心角、'OBC' は ∠OBC を求める。stage 1=中心角、2=底角"""
    cx, cy, r = 160, 120, 92
    O = (cx, cy)
    A = cp(cx, cy, r, 105)
    B = cp(cx, cy, r, 270 - alpha)
    C = cp(cx, cy, r, 270 + alpha)
    s = circle(O, r) + line(A, B) + line(A, C)
    if ask == 'OBC':
        s += line(B, C)
    s += line(O, B, BLU if stage else '#000', 2.2 if stage else 1.6) + line(O, C, BLU if stage else '#000', 2.2 if stage else 1.6)
    s += angmark(A, B, C, 22, RED, 1.6, label='%d°' % alpha, lsize=17, lcolor=RED, at=(48, 30))
    if stage >= 1:
        s += angmark(O, B, C, 18, BLU, 1.6, label='%d°' % (2 * alpha), lsize=17, lcolor=BLU, at=(cx + 105, cy + 20))
    elif ask == 'BOC':
        s += angmark(O, B, C, 18, '#000', 1.4, label='x', lsize=18, at=(cx + 100, cy + 20))
    if ask == 'OBC':
        b = (180 - 2 * alpha) // 2
        if stage >= 2:
            s += tick(O, B, 1, ORG) + tick(O, C, 1, ORG)
            s += angmark(B, O, C, 40, GRN, 1.8, fill='#a5d6a7', label='%d°' % b, lsize=17, lcolor=GRN, at=(40, 236))
            s += angmark(C, O, B, 40, GRN, 1.8, fill='#a5d6a7', label='%d°' % b, lsize=17, lcolor=GRN, at=(282, 236))
        else:
            s += angmark(B, O, C, 40, '#000', 1.4, label='x', lsize=18, at=(40, 236))
    s += dot(O) + text((O[0] + 10, O[1] - 12), 'O') + text((A[0] - 4, A[1] - 13), 'A')
    s += text((B[0] - 14, B[1] + 4), 'B') + text((C[0] + 14, C[1] + 4), 'C')
    return svg(330, 260, s, cls='fig angfig')


# ---------- 直方体（立方体） ----------
def prism_pts(o, w, h, dx, dy):
    E = o
    F = (o[0] + w, o[1])
    A = (o[0], o[1] - h)
    B = (o[0] + w, o[1] - h)
    H = (E[0] + dx, E[1] + dy)
    G = (F[0] + dx, F[1] + dy)
    D = (A[0] + dx, A[1] + dy)
    C = (B[0] + dx, B[1] + dy)
    return dict(A=A, B=B, C=C, D=D, E=E, F=F, G=G, H=H)


def fig_prism(ab, bc, bf, stage=0, unit_px=None):
    """ACF で切る。ab=AB、bc=BC（おくゆき）、bf=BF（高さ）。stage1=切り口、2=三角すい B−ACF だけ"""
    k = unit_px or 140 / max(ab, bf)
    w, h = ab * k, bf * k
    d = bc * k * 0.45
    P = prism_pts((30, 30 + h + d * 0.8), w, h, d, -d * 0.8)
    A, B, C, F = P['A'], P['B'], P['C'], P['F']
    s = ''
    if stage == 2:
        s += poly([A, B, C], '#ffe082', ORG, 2, 0.9)
        s += line(A, F, '#999', 1.3) + line(C, F, '#999', 1.3) + line(B, F, RED, 3)
        s += rightmark(B, A, C, 9) + rightmark(B, A, F, 9)
        s += text((A[0] - 12, A[1]), 'A') + text((B[0] + 4, B[1] + 16), 'B') + text((C[0] + 12, C[1]), 'C') + text((F[0] + 12, F[1] + 4), 'F')
        s += text(((A[0] + B[0]) / 2, A[1] - 10), str(ab), 15, BLU, 'middle', 'bold')
        s += text(((B[0] + C[0]) / 2 + 14, (B[1] + C[1]) / 2 + 10), str(bc), 15, BLU, 'middle', 'bold')
        s += text((B[0] - 14, (B[1] + F[1]) / 2), str(bf), 15, RED, 'middle', 'bold')
    else:
        if stage >= 1:
            s += poly([A, B, C], '#ffe082', ORG, 1.5, 0.7) + poly([A, B, F], '#ffcc80', ORG, 1.5, 0.7)
        s += cube(P)
        s += line(A, C, RED, 2.2) + line(A, F, RED, 2.2) + line(C, F, RED, 2.2)
        s += lab(P, 'ABCDEFGH')
        if stage == 0:
            s += text(((P['E'][0] + P['F'][0]) / 2, P['E'][1] + 16), '%dcm' % ab, 13)
            s += text((P['F'][0] + d / 2 + 22, (P['F'][1] + P['G'][1]) / 2 + 6), '%dcm' % bc, 13)
            s += text((P['E'][0] - 22, (P['A'][1] + P['E'][1]) / 2), '%dcm' % bf, 13)
    W = int(30 + w + d + 50)
    H = int(30 + h + d * 0.8 + 30)
    return svg(W, H, s)


# ---------- 直角三角形の中の正方形 ----------
def fig_trisq(ac, bc, ab=None, stage=0, show_bc=True):
    k = 200 / bc
    C = (34, 20 + ac * k)
    A = (34, 20)
    B = (34 + bc * k, 20 + ac * k)
    x = ac * bc / (ac + bc)
    D = (34 + x * k, C[1] - x * k)
    E = (34 + x * k, C[1])
    F = (34, C[1] - x * k)
    s = ''
    if stage == 2:
        s += poly([A, F, D], '#ffe082', ORG, 2, 0.8)
    s += poly([A, B, C]) + rightmark(C, A, B)
    if stage >= 1:
        s += poly([F, D, E, C], '#bbdefb', BLU, 1.8, 0.6)
    s += line(D, E) + line(D, F)
    s += text((A[0] - 12, A[1]), 'A') + text((B[0] + 10, B[1] + 6), 'B') + text((C[0] - 12, C[1] + 8), 'C')
    s += text((D[0] + 8, D[1] - 10), 'D') + text((E[0], E[1] + 15), 'E') + text((F[0] - 12, F[1] + 6), 'F')
    if stage == 0:
        s += text((C[0] - 18, (A[1] + F[1]) / 2), str(ac), 14)
        if ab:
            s += text(((A[0] + B[0]) / 2 + 14, (A[1] + B[1]) / 2 - 8), str(ab), 14)
        if show_bc:
            s += text(((E[0] + B[0]) / 2, B[1] + 15), str(bc), 14)
    else:
        s += text(((C[0] + E[0]) / 2, C[1] + 15), 'x', 15, BLU, 'middle', 'bold') + text(((F[0] + D[0]) / 2, F[1] - 8), 'x', 15, BLU, 'middle', 'bold')
        s += text(((E[0] + B[0]) / 2, B[1] + 15), '%d − x' % bc, 13) + text((C[0] - 22, (A[1] + F[1]) / 2 + 4), '%d−x' % ac, 12, ORG, 'middle', 'bold')
    return svg(int(34 + bc * k + 30), int(C[1] + 26), s)


# ---------- 数直線（近似値） ----------
def fig_numline(lo, hi, mid, unit=''):
    x0, x1 = 30, 290
    s = line((15, 50), (305, 50), '#000', 1.6)
    s += line((x0, 40), (x0, 60), '#000', 1.4) + line((x1, 40), (x1, 60), '#000', 1.4) + line((160, 44), (160, 56), '#000', 1.4)
    s += line((x0, 30), (x1, 30), RED, 4)
    s += circle((x0, 30), 6, RED, 2.2, RED) + circle((x1, 30), 6, RED, 2.2, '#fff')
    s += text((x0, 78), lo, 15, RED, 'middle', 'bold') + text((x1, 78), hi, 15, RED, 'middle', 'bold') + text((160, 78), mid, 15)
    s += text((x0, 98), '●＝ふくむ（≦）', 11, RED) + text((x1, 98), '○＝ふくまない（＜）', 11, RED)
    return svg(320, 108, s)


# ---------- 2乗の差の因数分解：組さがし ----------
def kumi(c, k, ans):
    """n² − k n − c = 0 を (n−p)(n+q) にする組さがし表（かけて −c、たして −k）"""
    rows = []
    for p in range(1, int(c ** 0.5) + 2):
        if c % p == 0:
            q = c // p
            ok = (q - p == k)
            rows.append('<tr><td>%d × %d</td><td>%d − %d ＝ %d</td><td>%s</td></tr>' % (p, q, q, p, q - p, '<b class="r">○</b>' if ok else '×'))
    return ('<table class="grid" style="font-size:11pt"><tr><th>かけて %d</th><th>差が %d？</th><th></th></tr>%s</table>' % (c, k, ''.join(rows)))


# ---------- 道のりのグラフ ----------
def fig_graph(series, xmax, ymax, xt, yt, marks='', w=320, h=240, xl='x(分)', yl='y(m)'):
    """series: [(点のリスト, 色, ラベル)]。marks(P) は追加の図形を返す関数"""
    x0, y0 = 50, h - 30
    sx = (w - 75) / xmax
    sy = (h - 55) / ymax

    def P(x, y):
        return (x0 + x * sx, y0 - y * sy)
    s = line(P(0, 0), P(xmax * 1.05, 0), '#000', 1.3) + line(P(0, 0), P(0, ymax * 1.08), '#000', 1.3)
    s += text((P(xmax * 1.05, 0)[0] + 4, y0 - 12), xl, 11, '#000', 'end') + text((x0 - 6, P(0, ymax * 1.08)[1]), yl, 11, '#000', 'end')
    for xv in xt:
        s += line(P(xv, 0), P(xv, ymax), '#ccc', 0.8, '3,3') + text((P(xv, 0)[0], y0 + 13), str(xv), 11)
    for yv in yt:
        s += line(P(0, yv), P(xmax, yv), '#ccc', 0.8, '3,3') + text((x0 - 6, P(0, yv)[1] + 4), str(yv), 11, '#000', 'end')
    s += text((x0 - 6, y0 + 10), '0', 11, '#000', 'end')
    for pts, col, lb in series:
        s += pline([P(*p) for p in pts], col, 2.4)
        if lb:
            q = P(*pts[-1])
            s += text((q[0] + 6, q[1] - 6), lb, 13, col, 'start', 'bold')
    if marks:
        s += marks(P)
    return svg(w, h, s)


# ---------- 箱ひげ図 ----------
def fig_box(rows, lo=0, hi=50, step_=10, vals=False, hl=None, w=440):
    x0, x1 = 60, w - 50

    def X(v):
        return x0 + (v - lo) / (hi - lo) * (x1 - x0)
    H = 50 + 52 * len(rows)
    s = ''
    for v in range(lo, hi + 1, step_):
        s += line((X(v), 15), (X(v), H - 25), '#ccc', 0.8, '3,3') + text((X(v), H - 10), str(v), 12)
    for i, (nm_, mn, q1, md, q3, mx) in enumerate(rows):
        y = 40 + i * 52
        s += text((x0 - 10, y + 4), nm_, 13, '#000', 'end', 'bold')
        s += line((X(mn), y), (X(q1), y)) + line((X(q3), y), (X(mx), y)) + line((X(mn), y - 8), (X(mn), y + 8)) + line((X(mx), y - 8), (X(mx), y + 8))
        fill = '#fff59d' if hl == nm_ else '#fff'
        s += '<rect x="%.1f" y="%.1f" width="%.1f" height="26" fill="%s" stroke="#000" stroke-width="1.6"/>' % (X(q1), y - 13, X(q3) - X(q1), fill)
        s += line((X(md), y - 13), (X(md), y + 13), '#000', 1.6)
        if vals:
            for v in (mn, q1, md, q3, mx):
                s += text((X(v), y - 19), str(v), 11, RED if v in (q1, q3) else '#555')
            s += text((X(mx) + 8, y + 4), '箱 %s' % (q3 - q1), 12, BLU, 'start', 'bold')
    return svg(w, H, s)
