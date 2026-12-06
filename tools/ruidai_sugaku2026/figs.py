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


# ---------- 円周上の4点（学校選択⑺） ----------
def fig_circ4(bc, cd, given, ask, steps=None):
    """B→C→D の中心角 bc, cd。A は残りの弧の上。given: [('BAD',74) / ('BOC',82) / ('BAC',30)]、ask='CBD'。
    steps: [(角の名前, 表示)] 求めた順に色つき"""
    cx, cy, r = 190, 140, 95
    O = (cx, cy)
    b0 = 220
    B = cp(cx, cy, r, b0)
    C = cp(cx, cy, r, b0 + bc)
    D = cp(cx, cy, r, b0 + bc + cd)
    A = cp(cx, cy, r, (b0 + bc + cd + b0 + 360) / 2)
    P = dict(A=A, B=B, C=C, D=D, O=O)
    s = circle(O, r) + line(A, B) + line(A, D) + line(B, D) + line(B, C)
    names = [g[0] for g in given] + [x[0] for x in (steps or [])] + [ask]
    if any('O' in n for n in names):
        for k in set(ch for n in names if 'O' in n for ch in n if ch != 'O'):
            s += line(O, P[k], '#000', 1.4)
    if any(n in ('BAC', 'CAD') for n in names):
        s += line(A, C)
    cols = [RED, BLU, GRN, ORG]
    pos = {'A': (40, 22), 'B': (36, 200), 'O': (350, 236), 'C': (150, 286), 'D': (360, 60)}
    used = {}
    def mark(n, lab, col, fill):
        v, p1, p2 = P[n[1]], P[n[0]], P[n[2]]
        rr = 22 if n[1] != 'O' else 18 + 14 * used.get('O', 0)
        if n[1] == 'B':
            rr = 40 + 14 * used.get('B', 0)
        k = used.get(n[1], 0)
        used[n[1]] = k + 1
        at = pos[n[1]]
        at = (at[0], at[1] + 36 * k) if n[1] != 'O' else (at[0], at[1] - 40 * k)
        return angmark(v, p1, p2, rr, col, 1.6, fill=fill, label=lab, lsize=15, lcolor=col, at=at)
    for i, (n, v) in enumerate(given):
        s += mark(n, '%d°' % v, RED, '#ef9a9a' if i == 0 else 'none')
    for i, (n, lab) in enumerate(steps or []):
        s += mark(n, lab, cols[(i + 1) % 4], '#c8e6c9')
    if not steps or ask not in [x[0] for x in steps]:
        s += mark(ask, 'x', '#000', 'none')
    s += dot(O) + text((O[0] - 4, O[1] - 12), 'O')
    s += text((A[0], A[1] - 12), 'A') + text((B[0] - 13, B[1] + 6), 'B') + text((C[0] + 6, C[1] + 15), 'C') + text((D[0] + 14, D[1]), 'D')
    return svg(400, 300, s, cls='fig angfig')


# ---------- 立方体を M, N, G, E で切る（学校選択⑼） ----------
def fig_cube_mn(a, stage=0):
    """stage 0：問題　1：のばして P（大きい三角すい）　2：小さい三角すい"""
    k = 120
    d = 52
    P = prism_pts((30, 40 + k + 2 * k / 2 + d * 0.8), k, k, d, -d * 0.8)
    P['M'] = lerp(P['A'], P['B'], 0.5)
    P['N'] = lerp(P['B'], P['C'], 0.5)
    P['P'] = (P['B'][0], P['B'][1] - k)
    s = ''
    if stage >= 1:
        s += poly([P['E'], P['F'], P['G']], '#ffe082', ORG, 1.5, 0.8) + poly([P['P'], P['E'], P['F']], '#ffcc80', ORG, 1.2, 0.3)
        s += line(P['B'], P['P'], '#000', 1.4, '5,3') + line(P['M'], P['P'], '#000', 1.4, '5,3') + line(P['N'], P['P'], '#000', 1.4, '5,3')
        s += text((P['P'][0] + 12, P['P'][1]), 'P', 15, RED, 'start', 'bold')
    if stage >= 2:
        s += poly([P['M'], P['B'], P['N']], '#ef9a9a', RED, 1.5, 0.9)
    s += poly([P['M'], P['N'], P['G'], P['E']], '#90caf9' if stage == 0 else 'none', BLU, 2, 0.35)
    s += cube(P) + lab(P, 'ABCDEFGH') + text((P['M'][0], P['M'][1] - 9), 'M', 14) + text((P['N'][0] + 12, P['N'][1] + 2), 'N', 14)
    s += text(((P['E'][0] + P['F'][0]) / 2, P['E'][1] + 17), '%dcm' % a, 13)
    if stage >= 1:
        s += text((P['B'][0] + 22, (P['B'][1] + P['P'][1]) / 2), '%d' % a, 14, RED, 'middle', 'bold')
        s += text((P['B'][0] + 22, (P['B'][1] + P['F'][1]) / 2), '%d' % a, 14, '#000', 'middle', 'bold')
    return svg(260, int(40 + k + 2 * k / 2 + d * 0.8 + 26), s)


def fig_frustum(legs, h):
    """三角すい（直角二等辺の底面 legs、高さ h）を高さの半分で切る"""
    k = 26
    E = (40, 40 + h * k)
    F = (40 + legs * k * 1.6, 40 + h * k)
    G = (40 + legs * k * 1.6 + 50, 40 + h * k - 40)
    T = (F[0], 40)
    m = lambda p: lerp(T, p, 0.5)
    s = poly([E, F, G], '#ffe082', ORG, 1.5, 0.8) + line(T, E) + line(T, F) + line(T, G, '#000', 1.4)
    s += poly([m(E), m(F), m(G)], '#ef9a9a', RED, 1.5, 0.8)
    s += line((F[0] + 12, T[1]), (F[0] + 12, F[1]), BLU, 1.3) + text((F[0] + 24, (T[1] + F[1]) / 2), '%dcm' % h, 13, BLU, 'start')
    s += text(((E[0] + F[0]) / 2, E[1] + 16), '%dcm' % legs, 13)
    return svg(int(G[0] + 80), int(E[1] + 26), s)


# ---------- 平行四辺形と垂線の作図 ----------
def fig_perp(poly_pts, names, O, base, stage, show_diag=False, r=None, r2=None, W=330, H=250, extra=''):
    """点 O から直線 base(2点) への垂線を作図。stage 0 問題 1 O から円 2 交点から弧 3 垂線"""
    p, q = base
    s = ''
    if len(poly_pts) > 2:
        s += poly(poly_pts, 'none', '#000', 1.8)
    else:
        s += line(lerp(p, q, -0.1), lerp(p, q, 1.1), '#000', 1.8)
    if show_diag and stage >= 1:
        s += line(poly_pts[0], poly_pts[2], GRN, 1.3) + line(poly_pts[1], poly_pts[3], GRN, 1.3)
    if stage >= 1 or not show_diag:
        s += dot(O, 4, RED) + text((O[0] + 6, O[1] - 12), 'O' if show_diag else 'P', 15, RED, 'middle', 'bold')
    # 直線 pq と O を中心とする円の交点
    ux, uy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(ux, uy)
    ux, uy = ux / L, uy / L
    t0 = (O[0] - p[0]) * ux + (O[1] - p[1]) * uy
    H0 = (p[0] + ux * t0, p[1] + uy * t0)
    dist = math.hypot(O[0] - H0[0], O[1] - H0[1])
    r = r or dist * 1.35
    w_ = math.sqrt(r * r - dist * dist)
    X = (H0[0] - ux * w_, H0[1] - uy * w_)
    Y = (H0[0] + ux * w_, H0[1] + uy * w_)
    if stage >= 2 and show_diag:
        s += line(lerp(p, q, -0.15), lerp(p, q, 1.6), '#888', 1.1, '5,4')
    if stage >= 2:
        s += arc_around(O, r, X, 14, BLU) + arc_around(O, r, Y, 14, BLU) + dot(X, 3.5, BLU) + dot(Y, 3.5, BLU)
    r2 = r2 or w_ * 1.25
    Q1, Q2 = circ_inter(X, r2, Y, r2)
    far = Q1 if math.hypot(Q1[0] - O[0], Q1[1] - O[1]) > math.hypot(Q2[0] - O[0], Q2[1] - O[1]) else Q2
    if stage >= 3:
        s += arc_around(X, r2, far, 14, ORG) + arc_around(Y, r2, far, 14, ORG) + dot(far, 3.5, ORG)
    if stage >= 4:
        s += line(lerp(O, far, -0.6), lerp(O, far, 1.1), RED, 2.6) + rightmark(H0, O, q, 9, RED)
    for pt, (n, dx, dy) in names.items():
        s += text((pt[0] + dx, pt[1] + dy), n, 15)
    return svg(W, H, s + extra)


# ---------- 直方体（大問5） ----------
def fig_box5(ab, ae, mode='AG', k=None):
    """底面が1辺 ab の正方形、高さ ae。mode: 'AG' 問題（AG と EM）/ 'OP'（O と P）"""
    k = k or 150 / max(ab, ae)
    w, h = ab * k, ae * k
    d = ab * k * 0.5
    P = prism_pts((30, 30 + h + d * 0.8), w, h, d, -d * 0.8)
    A, G, E = P['A'], P['G'], P['E']
    s = cube(P) + line(A, G, RED, 2)
    if mode == 'AG':
        t = (ae * ae) / (ae * ae + 2 * ab * ab)
        M = lerp(A, G, t)
        s += line(E, G, '#000', 1.2, '5,3') + line(E, M, BLU, 1.8) + dot(M, 3.5, BLU) + text((M[0] + 10, M[1] - 6), 'M', 14, BLU)
    else:
        O = lerp(A, G, 0.5)
        Pp = lerp(P['B'], P['F'], 0.5)
        s += line(O, Pp, BLU, 1.8) + dot(O, 3.5, RED) + dot(Pp, 3.5, BLU) + text((O[0] - 10, O[1] - 6), 'O', 14, RED) + text((Pp[0] + 12, Pp[1]), 'P', 14, BLU)
    s += lab(P, 'ABCDEFGH')
    s += text(((E[0] + P['F'][0]) / 2, E[1] + 16), '%gcm' % ab, 13) + text((E[0] - 26, (A[1] + E[1]) / 2), '%gcm' % ae, 13)
    return svg(int(30 + w + d + 40), int(30 + h + d * 0.8 + 28), s)


def fig_aeg(ae, eg_lab, eg_len, ag_lab, em_lab='', am_lab=''):
    """長方形 AEGC の中の直角三角形 AEG（直角は E）と、E から AG への垂線 EM"""
    k = 170 / max(ae, eg_len)
    E = (40, 30 + ae * k)
    A = (40, 30)
    G = (40 + eg_len * k, 30 + ae * k)
    t = ae * ae / (ae * ae + eg_len * eg_len)
    M = lerp(A, G, t)
    s = poly([A, E, G], '#e3f2fd', '#000', 1.8, 0.7) + rightmark(E, A, G, 10) + line(E, M, BLU, 2) + rightmark(M, E, A, 8, BLU)
    s += poly([A, E, M], '#ffe082', ORG, 1.6, 0.6)
    s += text((A[0] - 12, A[1]), 'A') + text((E[0] - 12, E[1] + 8), 'E') + text((G[0] + 12, G[1] + 6), 'G') + text((M[0] + 10, M[1] - 8), 'M', 14, BLU)
    s += text((E[0] - 20, (A[1] + E[1]) / 2), '%g' % ae, 14, '#000', 'middle', 'bold') + text(((E[0] + G[0]) / 2, E[1] + 18), eg_lab, 14, '#000', 'middle', 'bold')
    s += text(((A[0] + G[0]) / 2 + 34, (A[1] + G[1]) / 2 - 4), ag_lab, 14, RED, 'start', 'bold')
    if em_lab:
        s += text(((E[0] + M[0]) / 2 + 4, (E[1] + M[1]) / 2 + 16), em_lab, 13, BLU, 'start', 'bold')
    return svg(int(40 + eg_len * k + 110), int(30 + ae * k + 30), s)


def fig_cone(r_lab, h_lab):
    s = '<ellipse cx="120" cy="190" rx="80" ry="20" fill="#e3f2fd" stroke="#000" stroke-width="1.6"/>'
    s += line((40, 190), (120, 30)) + line((200, 190), (120, 30)) + line((120, 30), (120, 190), RED, 1.8, '5,3') + line((120, 190), (200, 190), BLU, 1.8)
    s += text((160, 182), r_lab, 13, BLU, 'middle', 'bold') + text((108, 110), h_lab, 13, RED, 'end', 'bold')
    return svg(240, 220, s)
