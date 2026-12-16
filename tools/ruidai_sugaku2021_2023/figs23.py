# -*- coding: utf-8 -*-
"""2021〜2023 類題プリントで使う図（数字を変えられるもの）"""
from common import *   # noqa

YEL = '#fff59d'


def _plane(xr, yr, w, h):
    x0, x1 = 30, w - 20
    y0, y1 = h - 25, 15
    sx = (x1 - x0) / (xr[1] - xr[0])
    sy = (y0 - y1) / (yr[1] - yr[0])

    def P(x, y):
        return (x0 + (x - xr[0]) * sx, y0 - (y - yr[0]) * sy)
    s = line(P(xr[0], 0), P(xr[1], 0), '#000', 1.2) + line(P(0, yr[0]), P(0, yr[1]), '#000', 1.2)
    s += text((P(xr[1], 0)[0] - 4, P(xr[1], 0)[1] - 6), 'x', 13) + text((P(0, yr[1])[0] + 10, P(0, yr[1])[1] + 8), 'y', 13)
    s += text((P(0, 0)[0] - 9, P(0, 0)[1] + 15), 'O', 13)
    return s, P


def fig_func(f, xr, yr, pts=(), lines=(), w=300, h=280, segs=()):
    """f: y＝f(x) の曲線（反比例なら両側）。lines: [(m, b, 色, 名前)]"""
    s, P = _plane(xr, yr, w, h)
    q = []
    n = 300
    for i in range(n + 1):
        x = xr[0] + (xr[1] - xr[0]) * i / n
        if abs(x) < 1e-6:
            s += pline(q, '#000', 1.8) if len(q) > 1 else ''
            q = []
            continue
        y = f(x)
        if yr[0] - 0.5 <= y <= yr[1] + 0.5:
            q.append(P(x, y))
        else:
            if len(q) > 1:
                s += pline(q, '#000', 1.8)
            q = []
    if len(q) > 1:
        s += pline(q, '#000', 1.8)
    for m_, b_, col, nm in lines:
        xa, xb = xr[0], xr[1]
        if m_:
            xa = max(xa, (yr[0] - b_) / m_ if m_ > 0 else (yr[1] - b_) / m_)
            xb = min(xb, (yr[1] - b_) / m_ if m_ > 0 else (yr[0] - b_) / m_)
        s += line(P(xa, m_ * xa + b_), P(xb, m_ * xb + b_), col, 1.8)
        if nm:
            qq = P(xb, m_ * xb + b_)
            s += text((qq[0] - 4, qq[1] + 16), nm, 13, col, 'start')
    for p_, q_, col, wd in segs:
        s += line(P(*p_), P(*q_), col, wd, '4,3')
    for x, y, nm, dx, dy in pts:
        qq = P(x, y)
        s += dot(qq, 3.5) + text((qq[0] + dx, qq[1] + dy), nm, 13)
    return svg(w, h, s)


def fig_trap(ad, bc, stage=0, k=20, tri=False):
    """台形 ABCD（AD∥BC）と E（AB の中点）、F。stage1：AC と G、EG・GF の長さ。tri=True は △ABC と中点 M,N"""
    ox, oy, H = 30, 175, 140
    B = (ox, oy)
    C = (ox + bc * k, oy)
    if tri:
        A = (ox + bc * k * 0.35, oy - H)
        M, N = cen(A, B), cen(A, C)
        s = poly([A, B, C]) + line(M, N, BLU, 3)
        s += tick(A, M, 1, RED) + tick(M, B, 1, RED) + tick(A, N, 2, GRN) + tick(N, C, 2, GRN)
        s += dim(B, C, '%scm' % bc, 16, '#333', 14, away=A)
        for p_, nm, dx, dy in ((A, 'A', 0, -8), (B, 'B', -10, 10), (C, 'C', 10, 10), (M, 'M', -12, 0), (N, 'N', 12, 0)):
            s += text((p_[0] + dx, p_[1] + dy), nm, 14)
        return ns(svg(int(C[0] + 30), 205, s))
    A = (ox + (bc - ad) * k * 0.4, oy - H)
    D = (A[0] + ad * k, oy - H)
    E, F, G = cen(A, B), cen(D, C), cen(A, C)
    s = ''
    s += poly([A, B, C, D]) + line(E, F)
    s += tick(A, E, 1, RED) + tick(E, B, 1, RED)
    if stage >= 1:
        s += line(A, C, '#666', 1.4, '5,3') + dot(G, 3.5) + text((G[0] + 2, G[1] - 9), 'G', 13)
        s += line(E, G, BLU, 3.4) + line(G, F, ORG, 3.4)
        s += text(((E[0] + G[0]) / 2, E[1] + 18), '%s' % fmt(bc / 2), 14, BLU, 'middle', 'bold')
        s += text(((G[0] + F[0]) / 2, E[1] + 18), '%s' % fmt(ad / 2), 14, ORG, 'middle', 'bold')
    s += dim(A, D, '%scm' % ad, 14, '#333', 14, away=C) + dim(B, C, '%scm' % bc, 16, '#333', 14, away=A)
    for p_, nm, dx, dy in ((A, 'A', -6, -9), (D, 'D', 6, -9), (B, 'B', -10, 8), (C, 'C', 10, 8), (E, 'E', -11, 0), (F, 'F', 11, 0)):
        s += text((p_[0] + dx, p_[1] + dy), nm, 14)
    return ns(svg(int(C[0] + 30), 205, s))


def ns(x):
    """寸法線の自動変換をしない図"""
    return x.replace('<svg ', '<svg data-sunpo="0" ', 1)


def fmt(v):
    return str(int(v)) if v == int(v) else str(v)


def coin(p, v, r=13):
    col = '#c9a227' if v >= 100 else ('#d7a86e' if v == 10 else '#b0b0b0')
    return circle(p, r, '#555', 1.4, col) + text(p, str(v), 11 if v >= 100 else 12, '#000', 'middle', 'bold')


def tree_coins(vals, ok, oklab):
    """硬貨の樹形図（○表・×裏）を全部かく。vals：硬貨の金額、ok(合計)→True/False"""
    n = len(vals)
    rh = 26
    X = [40 + 80 * i for i in range(n)]
    xs, xo = X[-1] + 88, X[-1] + 150
    s = ''.join(coin((X[i], 12), v) for i, v in enumerate(vals))
    s += text((xs, 12), '合計', 13, '#333', 'middle', 'bold') + text((xo, 12), oklab, 12, '#333', 'middle', 'bold')
    L_ = 2 ** n
    y0 = 44
    ys = [[y0 + i * rh for i in range(L_)]]
    for d in range(n - 1):
        prev = ys[0]
        ys.insert(0, [(prev[2 * i] + prev[2 * i + 1]) / 2 for i in range(len(prev) // 2)])

    def mark(p, v):
        return text(p, '○' if v else '×', 17, BLU if v else ORG, 'middle', 'bold')
    cnt = 0

    def rec(d, idx, tot, py):
        nonlocal s, cnt
        for j, v in enumerate((1, 0)):
            i2 = idx * 2 + j
            y = ys[d][i2]
            if d > 0:
                s += line((X[d - 1] + 12, py), (X[d] - 12, y), '#999', 1.2)
            s += mark((X[d], y), v)
            t = tot + vals[d] * v
            if d == n - 1:
                g = ok(t)
                cnt += g
                if g:
                    s += '<rect x="%d" y="%.1f" width="105" height="22" rx="4" fill="#ffebee"/>' % (xs - 18, y - 11)
                s += text((xs, y), '%d円' % t, 13, RED if g else '#666', 'middle', 'bold')
                s += text((xo, y), '○' if g else '×', 15, RED if g else '#999', 'middle', 'bold')
            else:
                rec(d + 1, i2, t, y)
    rec(0, 0, 0, 0)
    return ns(svg(xo + 40, int(ys[-1][-1] + 18), s))


def fig_hist(lo, wd, freqs, unit='分', hl=None, cw=46, sq=15):
    """1人＝1マス（番号つき）のヒストグラム。hl：{番号: 色}"""
    x0, yb = 18, 20 + max(freqs) * sq + 14
    s = line((x0 - 4, yb), (x0 + cw * len(freqs) + 6, yb), '#000', 1.6)
    n = 0
    for i, f in enumerate(freqs):
        bx = x0 + i * cw + 5
        for j in range(f):
            n += 1
            y = yb - (j + 1) * sq
            fill, c = '#eee', '#666'
            if hl and n in hl:
                c, fill = hl[n]
            s += '<rect x="%.1f" y="%.1f" width="%d" height="%d" fill="%s" stroke="%s" stroke-width="1.1"/>' % (bx, y, cw - 10, sq, fill, c)
            s += text((bx + (cw - 10) / 2, y + sq / 2), str(n), 10, '#222', 'middle', 'bold')
        s += text((x0 + i * cw, yb + 13), str(lo + i * wd), 11, '#000')
    s += text((x0 + len(freqs) * cw, yb + 13), str(lo + len(freqs) * wd), 11, '#000') + text((x0 + len(freqs) * cw + 20, yb + 13), '（%s）' % unit, 9, '#666')
    return ns(svg(x0 + cw * len(freqs) + 44, yb + 20, s))


def fig_sphere(R, d, stage=0):
    """球を中心から d の平面で切る（横から見た断面）"""
    cx, cy, r = 130, 120, 95
    import math as _m
    dy = r * d / R
    hx = _m.sqrt(r * r - dy * dy)
    O, M, Pp = (cx, cy), (cx, cy - dy), (cx + hx, cy - dy)
    s = circle(O, r, '#000', 1.6) + '<ellipse cx="%d" cy="%.1f" rx="%.1f" ry="12" fill="%s" stroke="#000" stroke-width="1.4" opacity="0.8"/>' % (cx, cy - dy, hx, '#bbdefb' if stage else '#e3f2fd')
    s += dot(O) + text((cx - 12, cy + 6), 'O', 13)
    s += line(O, M, BLU, 2, '5,3') + text((cx - 18, cy - dy / 2 + 4), '%scm' % d, 13, BLU, 'middle', 'bold')
    s += line(O, Pp, RED, 2) + text(((cx + Pp[0]) / 2 + 14, (cy + Pp[1]) / 2 + 10), '%scm' % R, 13, RED, 'middle', 'bold')
    if stage:
        s += line(M, Pp, GRN, 3) + text(((cx + Pp[0]) / 2, cy - dy - 8), 'r', 15, GRN, 'middle', 'bold')
        s += '<path d="M %.1f %.1f h 9 v 9 h -9" fill="none" stroke="#000" stroke-width="1"/>' % (cx, cy - dy)
    return ns(svg(260, 230, s))
