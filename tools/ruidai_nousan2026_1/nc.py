# -*- coding: utf-8 -*-
"""農三（東京農業大学第三高校）2026 第1回 数学 類題プリント（大問別）の共通部品。
公立入試 数学 類題プリント（../ruidai_sugaku2024_2025・../ruidai_sugaku2026）と同じ形・見た目：
  A 型の確認（1つの型につき2問）→ A の答えと解説 → B 本番と同じ形の類題 → B の答えと解説
割り算は分数の形で書く（先生の指示）。答えはすべて kenzan.py で検算（python3 kenzan.py）。"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
p = os.path.abspath(os.path.join(HERE, '..', 'ruidai_sugaku2024_2025'))
if p not in sys.path:
    sys.path.insert(0, p)
from common import *   # noqa

MARU = '①②③④⑤⑥⑦⑧'


def choices(items):
    """解答群（本番と同じ ①〜⑧ の4列）"""
    cells = ['%s %s' % (MARU[i], m(s)) for i, s in enumerate(items)]
    rows = ''.join('<tr>%s</tr>' % ''.join('<td style="padding:1mm 3mm;border:1px solid #bbb">%s</td>' % c for c in cells[k:k + 4]) for k in (0, 4))
    return '<table style="border-collapse:collapse;margin:1.5mm 0 0;font-size:11.5pt"><tr><td rowspan="2" style="padding:1mm 2mm;border:1px solid #bbb;background:#eee">解答群</td>%s</table>' % rows[4:]


def freq(rows, head_=('階級(点)', '度数(人)'), extra=None):
    h = '<table class="grid" style="font-size:10.5pt"><tr>%s</tr>' % ''.join('<th>%s</th>' % x for x in head_)
    for r in rows:
        h += '<tr>%s</tr>' % ''.join('<td>%s</td>' % x for x in r)
    return h + '</table>'


def sugo(rem, hits):
    """6×6 の表：1回目＼2回目、ゴールのマスに赤○"""
    h = '<table class="grid" style="font-size:10pt;text-align:center"><tr><th>1回目＼2回目</th>%s</tr>' % ''.join('<th>%d</th>' % j for j in range(1, 7))
    for i in range(1, 7):
        h += '<tr><th>%d</th>' % i
        for j in range(1, 7):
            v = i + j
            h += ('<td style="color:#c00000;font-weight:bold;border-radius:50%%;outline:2px solid #c00000;outline-offset:-3px">%d</td>' % v) if (i, j) in hits else '<td>%d</td>' % v
        h += '</tr>'
    return h + '</table>'


# ---------- 円（大問2⑷） ----------
CC, CR = (135, 125), 92


def cpt(d):
    return (CC[0] + CR * math.cos(math.radians(d)), CC[1] - CR * math.sin(math.radians(d)))


def lab_(p, n):
    dx, dy = p[0] - CC[0], p[1] - CC[1]
    L = math.hypot(dx, dy)
    return text((p[0] + dx / L * 14, p[1] + dy / L * 14 + 5), n, 15, '#000', 'middle', 'bold')


def parmark(p, q, t, col):
    c = lerp(p, q, t)
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    tip = (c[0] + ux * 6, c[1] + uy * 6)
    return pline([(c[0] - ux * 2 + nx * 6, c[1] - uy * 2 + ny * 6), tip, (c[0] - ux * 2 - nx * 6, c[1] - uy * 2 - ny * 6)], col, 2)


def fig_en5(t, st=0):
    """本番と同じ形：BD は直径、EC∥AB、∠ECA＝t。st1=∠BAD 90°、2=錯角、3=∠CAD、4=答え"""
    A, B, D = cpt(234), cpt(306), cpt(126)
    E = cpt(234 - 2 * t)
    C = cpt(180 - (234 - 2 * t))
    s = circle(CC, CR)
    if st == 1:
        s += line(D, B, BLU, 3.5)
    if st == 2:
        s += line(E, C, ORG, 3.5) + line(A, B, ORG, 3.5)
    for p_, q in ((D, B), (E, C), (A, B), (A, C), (A, D), (D, E)):
        s += line(p_, q)
    s += parmark(E, C, 0.55, '#000') + parmark(A, B, 0.55, '#000')
    s += dot(CC) + text((CC[0] - 12, CC[1] + 14), 'O', 15, '#000', 'middle', 'bold')
    for p_, n in ((D, 'D'), (E, 'E'), (C, 'C'), (A, 'A'), (B, 'B')):
        s += lab_(p_, n)
    s += angmark(C, E, A, 26, ORG if st >= 2 else '#000', 1.6, fill='#ffe0b2' if st >= 2 else 'none', label='%d°' % t, lsize=14, lcolor=ORG if st >= 2 else '#000', at=(C[0] + 10, C[1] - 50))
    if st >= 1:
        s += angmark(A, B, D, 18, BLU, 1.6, label='90°', lsize=14, lcolor=BLU, at=(A[0] - 42, A[1] + 26))
    if st >= 2:
        s += angmark(A, B, C, 40, ORG, 1.6, fill='#ffe0b2', label='%d°' % t, lsize=14, lcolor=ORG, at=(A[0] + 96, A[1] + 30))
    if st >= 3:
        s += angmark(A, C, D, 30, RED, 1.6, fill='#ffcdd2', label='%d°' % (90 - t), lsize=14, lcolor=RED, at=(A[0] - 48, A[1] - 50))
    if st >= 4:
        s += angmark(E, D, C, 28, RED, 1.6, fill='#ffcdd2', label='%d°' % (90 - t), lsize=14, lcolor=RED, at=(E[0] - 6, E[1] - 48))
    if st == 0:
        s += angmark(E, D, C, 24, RED, 2) + text((E[0] + 38, E[1] - 12), '?', 16, RED, 'middle', 'bold')
    return svg(275, 255, s, cls='fig angfig')


def fig_enA1(st=0):
    """BD 直径、∠BDC＝28°、∠CAD を求める"""
    B, D, C, A = cpt(330), cpt(150), cpt(26), cpt(230)
    s = circle(CC, CR)
    if st:
        s += line(B, D, BLU, 3.5)
    for p_, q in ((B, D), (D, C), (B, C), (A, C), (A, D)):
        s += line(p_, q)
    s += dot(CC) + text((CC[0] - 4, CC[1] + 18), 'O', 15, '#000', 'middle', 'bold')
    for p_, n in ((B, 'B'), (D, 'D'), (C, 'C'), (A, 'A')):
        s += lab_(p_, n)
    s += angmark(D, B, C, 34, '#000', 1.6, label='28°', lsize=14, at=(D[0] + 70, D[1] - 34))
    if st >= 1:
        s += rightmark(C, B, D, 10, BLU)
        s += angmark(B, D, C, 26, RED, 1.6, fill='#ffcdd2', label='62°', lsize=14, lcolor=RED, at=(B[0] + 4, B[1] + 50))
        s += angmark(A, C, D, 26, RED, 1.6, fill='#ffcdd2', label='62°', lsize=14, lcolor=RED, at=(A[0] - 30, A[1] + 22))
    else:
        s += angmark(A, C, D, 24, RED, 2) + text((A[0] + 2, A[1] - 34), '?', 16, RED, 'middle', 'bold')
    return svg(275, 255, s, cls='fig angfig')


def fig_enA2(st=0):
    """EC∥AB、∠ECA＝40°、∠BEC を求める"""
    E, C, A, B = cpt(150), cpt(30), cpt(230), cpt(310)
    s = circle(CC, CR)
    if st:
        s += line(E, C, ORG, 3.5) + line(A, B, ORG, 3.5)
    for p_, q in ((E, C), (A, B), (A, C), (E, B)):
        s += line(p_, q)
    s += parmark(E, C, 0.3, '#000') + parmark(A, B, 0.3, '#000')
    for p_, n in ((E, 'E'), (C, 'C'), (A, 'A'), (B, 'B')):
        s += lab_(p_, n)
    s += angmark(C, E, A, 30, ORG if st else '#000', 1.6, fill='#ffe0b2' if st else 'none', label='40°', lsize=14, lcolor=ORG if st else '#000', at=(C[0] + 14, C[1] - 40))
    if st >= 1:
        s += angmark(A, C, B, 30, ORG, 1.6, fill='#ffe0b2', label='40°', lsize=14, lcolor=ORG, at=(A[0] - 24, A[1] + 34))
    if st >= 2:
        s += angmark(E, C, B, 30, RED, 1.6, fill='#ffcdd2', label='40°', lsize=14, lcolor=RED, at=(E[0] - 18, E[1] - 40))
    if st == 0:
        s += angmark(E, C, B, 26, RED, 2) + text((E[0] + 30, E[1] + 30), '?', 16, RED, 'middle', 'bold')
    return svg(275, 255, s, cls='fig angfig')


# ---------- 放物線と正方形（大問3） ----------
def fig_sq(k, b, st=0, showD=False, w=250, h=270):
    """y＝k x²、B(0,b)、正方形 OABC。st1=直線AB、2=D、3=四角形OADC、4=2等分線"""
    t = b / 2
    dx = -2 * t       # D の x
    D = (dx, k * dx * dx)
    xr = (dx - 1.5 if (showD or st >= 2) else -t - 2.5, t + 2.5)
    yr = (-1, (D[1] + 1.5) if (showD or st >= 2) else b + 2)
    polys, segs, pts, lines = [], [], [], []
    if st >= 3:
        polys.append(([(0, 0), (t, t), D, (-t, t)], '#fff59d'))
    if st == 3:
        polys.append(([(0, b), D, (-t, t)], '#ffcc80'))
    segs += [((0, 0), (t, t), '#000', 1.8), ((t, t), (0, b), '#000', 1.8), ((0, b), (-t, t), '#000', 1.8), ((-t, t), (0, 0), '#000', 1.8)]
    if st >= 1:
        lines.append((-1, b, BLU, ''))
    if st == 4:
        segs.append(((0, 0), (0, b), '#888', 1))
        segs.append(((t, t), (-t, t), '#888', 1))
        lines.append((-1.5, t, RED, ''))
    pts += [(0, b, 'B', 12, -2), (t, t, 'A', 12, 6), (-t, t, 'C', -12, 6)]
    if st >= 2 or showD:
        pts.append((D[0], D[1], 'D', -12, 4))
    if st == 4:
        pts.append((0, t, 'M', 12, 4))
    w = max(160, int(50 + (xr[1] - xr[0]) * (h - 40) / (yr[1] - yr[0])))
    return fig_par(k, xr, yr, pts, segs, polys, lines, w, h)


def fig_sqP(st=0):
    """正方形 O, A(3,3), B(0,6), C(−3,3) と P(6,9)"""
    segs = [((0, 0), (3, 3), '#000', 1.8), ((3, 3), (0, 6), '#000', 1.8), ((0, 6), (-3, 3), '#000', 1.8), ((-3, 3), (0, 0), '#000', 1.8)]
    lines = []
    if st:
        segs += [((0, 0), (0, 6), '#888', 1), ((3, 3), (-3, 3), '#888', 1)]
        lines.append((1, 3, RED, ''))
    pts = [(0, 6, 'B', 12, -2), (3, 3, 'A', 12, 6), (-3, 3, 'C', -12, 6), (6, 9, 'P', 12, 4)] + ([(0, 3, 'M', 12, 14)] if st else [])
    return fig_par(0, (-5, 8), (-1, 10.5), pts, segs, (), lines, 268, 230, curve=False)


# ---------- 直角三角形と半円（大問4） ----------
def fig_hc(ab, ac, st=0, lab_ab=None, lab_ac=None, lab_bc=None, w=300, h=230):
    """∠A＝90°、AB は左、AC は右。斜辺 BC 上に中心 O、半径 r＝ab·ac/(ab+ac)。
    st1=OD・OE（半径）、2=△ABO と △ACO に色、3=正方形ADOE と四分円"""
    r = ab * ac / (ab + ac)
    # 座標：A を原点、AB 方向 u、AC 方向 v（直角）。BC を水平に置く
    bc = math.hypot(ab, ac)
    ang = math.atan2(ac, ab)          # ∠B
    sc = (w - 50) / bc
    Bp = (25, h - 30)
    Cp = (25 + bc * sc, h - 30)
    Ap = (Bp[0] + ab * sc * math.cos(ang), Bp[1] - ab * sc * math.sin(ang))
    uB = ((Bp[0] - Ap[0]) / (ab * sc), (Bp[1] - Ap[1]) / (ab * sc))
    uC = ((Cp[0] - Ap[0]) / (ac * sc), (Cp[1] - Ap[1]) / (ac * sc))
    D = (Ap[0] + uB[0] * r * sc, Ap[1] + uB[1] * r * sc)
    E = (Ap[0] + uC[0] * r * sc, Ap[1] + uC[1] * r * sc)
    O = (D[0] + uC[0] * r * sc, D[1] + uC[1] * r * sc)
    R_ = r * sc
    s = ''
    if st == 2:
        s += poly([Ap, Bp, O], '#bbdefb', 'none', 0, 0.9) + poly([Ap, Cp, O], '#ffe0b2', 'none', 0, 0.9)
    if st == 3:
        s += poly([Ap, D, O, E], '#fff59d', ORG, 2)
    # かげ：正方形 ADOE − 四分円
    shade = 'M%.1f %.1f L%.1f %.1f A%.1f %.1f 0 0 1 %.1f %.1f Z' % (Ap[0], Ap[1], D[0], D[1], R_, R_, E[0], E[1])
    s += '<path d="%s" fill="#9e9e9e" fill-opacity="0.55" stroke="none"/>' % shade
    s += poly([Ap, Bp, Cp])
    # 半円（BC の上側）
    s += '<path d="M%.1f %.1f A%.1f %.1f 0 0 1 %.1f %.1f" fill="none" stroke="#000" stroke-width="1.6"/>' % (O[0] - R_, O[1], R_, R_, O[0] + R_, O[1])
    s += rightmark(Ap, Bp, Cp, 9)
    if st >= 1:
        s += line(O, D, RED, 2) + line(O, E, RED, 2) + rightmark(D, Ap, O, 7, RED) + rightmark(E, Ap, O, 7, RED)
        s += text(lerp(O, D, 0.5), 'r', 14, RED, 'end', 'bold') + text((lerp(O, E, 0.5)[0] + 8, lerp(O, E, 0.5)[1]), 'r', 14, RED, 'start', 'bold')
    if st >= 2:
        s += line(Ap, O, '#555', 1.2, '4,3')
    s += dot(O, 3) + text((O[0], O[1] + 17), 'O', 14, '#000', 'middle', 'bold')
    s += text((Bp[0] - 10, Bp[1] + 6), 'B', 15, '#000', 'middle', 'bold') + text((Cp[0] + 10, Cp[1] + 6), 'C', 15, '#000', 'middle', 'bold')
    s += text((Ap[0], Ap[1] - 9), 'A', 15, '#000', 'middle', 'bold')
    s += text((D[0] - 12, D[1] - 2), 'D', 14, '#000', 'middle', 'bold')
    if st >= 1:
        s += text((E[0] + 12, E[1] - 2), 'E', 14, '#000', 'middle', 'bold')
    mAB, mAC = lerp(Ap, Bp, 0.75), lerp(Ap, Cp, 0.75)
    if lab_ab:
        s += text((mAB[0] - 18, mAB[1]), lab_ab, 13, BLU, 'middle', 'bold')
    if lab_ac:
        s += text((mAC[0] + 18, mAC[1]), lab_ac, 13, BLU, 'middle', 'bold')
    if lab_bc:
        s += text(((Bp[0] + Cp[0]) / 2, Bp[1] + 20), lab_bc, 13, BLU, 'middle', 'bold')
    return svg(w, h, s, cls='fig angfig')
