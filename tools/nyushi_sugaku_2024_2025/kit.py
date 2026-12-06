# -*- coding: utf-8 -*-
"""2024・2025 公立入試 数学くわしい解説：共通部品（2026 r4 の lib を使う）"""
import os, sys, math
R4 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'nyushi_sugaku2026_r4')
sys.path.insert(0, os.path.abspath(R4))
from lib import *                      # noqa
from p_zukei import ENSHU, NITON, SANHEI   # noqa
from p_dai2 import circ_inter, arc_around, ang, tri_marked  # noqa
from p_rittai import rtri, pair, side, row  # noqa
from p_keisan import HENKA  # noqa

U1 = '大問1'
PURPLE = '#6a1b9a'


def P2(c, r, deg):
    return (c[0] + r * math.cos(math.radians(deg)), c[1] - r * math.sin(math.radians(deg)))


def inter(p1, p2, p3, p4):
    """直線 p1p2 と p3p4 の交点"""
    x1, y1 = p1; x2, y2 = p2; x3, y3 = p3; x4, y4 = p4
    d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    a = x1 * y2 - y1 * x2
    b = x3 * y4 - y3 * x4
    return ((a * (x3 - x4) - (x1 - x2) * b) / d, (a * (y3 - y4) - (y1 - y2) * b) / d)


def foot(p, a, b):
    """p から直線 ab への垂線の足"""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)
    return (a[0] + t * dx, a[1] + t * dy)


def L(p, s, dx=0, dy=0, size=15, color='#000', w='normal'):
    return text((p[0] + dx, p[1] + dy), s, size, color, 'middle', w)


def koushiki2(title, body, fig='', figw=48):
    return koushiki(title, body, fig, figw)


GAIKAKU_FIG = None


def fig_gaikaku():
    A, B, C = (70, 20), (20, 120), (150, 120)
    D = (205, 120)
    s = poly([A, B, C], '#fff', '#000', 1.8) + line(C, D, '#000', 1.8)
    s += angmark(A, B, C, 18, BLU, 1.6, fill='#90caf9') + angmark(B, A, C, 18, GRN, 1.6, fill='#a5d6a7')
    s += angmark(C, A, D, 22, RED, 2, fill='#ef9a9a')
    s += text((70, 52), '●', 11, BLU) + text((38, 106), '▲', 11, GRN) + text((178, 104), '●＋▲', 12, RED, 'middle', 'bold')
    return svg(215, 135, s)


GAIKAKU = koushiki('三角形の外角', '<p>三角形の 1 つの<b>外角</b>は、そのとなりにない 2 つの内角の<span class="r">和</span>に等しい。</p>'
                   '<p class="g">（内角の和 180° からも出せる）</p>', fig_gaikaku(), 44)


def fig_rni():
    A, B, C = (25, 20), (25, 120), (125, 120)
    s = poly([A, B, C], '#e3f2fd', '#000', 1.8, 0.6) + rightmark(B, A, C, 10)
    s += angmark(C, A, B, 22, ORG, 1.6) + text((92, 108), '45°', 11, ORG)
    s += text((12, 70), '1', 15, BLU, 'middle', 'bold') + text((75, 135), '1', 15, BLU, 'middle', 'bold') + text((88, 60), '√2', 15, RED, 'middle', 'bold')
    return svg(150, 145, s)


RNI = koushiki('直角二等辺三角形の辺の比', '<p>45°・45°・90° の三角形の辺の比は</p><p style="font-size:15pt;text-align:center">1 ： 1 ： √2</p>'
               '<p class="g">斜辺（いちばん長い辺）が √2。三平方の定理 1²＋1²＝(√2)² から。</p>', fig_rni(), 36)


def fig_chuten():
    A, B, C = (90, 15), (15, 125), (175, 125)
    M, N = lerp(A, B, 0.5), lerp(A, C, 0.5)
    s = poly([A, B, C], '#fff', '#000', 1.8) + line(M, N, RED, 2.6) + line(B, C, BLU, 2.6)
    s += tick(A, M, 1) + tick(M, B, 1) + tick(A, N, 2) + tick(N, C, 2)
    s += L(M, 'M', -12) + L(N, 'N', 12) + L(A, 'A', 0, -10) + L(B, 'B', -10, 6) + L(C, 'C', 10, 6)
    return svg(190, 140, s)


CHUTEN = koushiki('中点連結定理', '<p>三角形の 2 辺の中点 M、N を結ぶと</p><p style="font-size:13pt">MN ∥ BC，　MN ＝ <span class="r">½</span> BC</p>'
                  '<p class="g">（中点どうしを結んだ線は、残りの辺と平行で、長さは半分）</p>', fig_chuten(), 40)


def fig_heikou():
    A, B, C, D = (50, 20), (20, 110), (150, 110), (180, 20)
    s = poly([A, B, C, D], '#fff8e1', '#000', 1.8) + line(A, D, RED, 3) + line(B, C, RED, 3)
    s += tick(A, D, 1, RED) + tick(B, C, 1, RED)
    return svg(200, 130, s)


HEIKOU = koushiki('平行四辺形になる条件（よく使うもの）', '<p>① 2 組の向かい合う辺がそれぞれ平行</p><p>② 2 組の向かい合う辺がそれぞれ等しい</p>'
                  '<p>③ <b class="r">1 組の向かい合う辺が平行で、その長さが等しい</b></p><p>④ 対角線がそれぞれの中点で交わる</p>', fig_heikou(), 40)


# ---------- 四分位数（データの個数が何個でも） ----------
def quart_pos(n):
    """n 個のデータの 第1四分位数・中央値・第3四分位数 の位置。
    返り値は (前半の範囲, 後半の範囲, [(名前, [位置...])])"""
    def med(a, b):
        k = b - a + 1
        if k % 2:
            return [a + k // 2]
        return [a + k // 2 - 1, a + k // 2]
    if n % 2:
        m = [(n + 1) // 2]
        lo, hi = (1, m[0] - 1), (m[0] + 1, n)
    else:
        m = [n // 2, n // 2 + 1]
        lo, hi = (1, n // 2), (n // 2 + 1, n)
    return lo, hi, [('第1四分位数', med(*lo)), ('中央値', m), ('第3四分位数', med(*hi))]


def qfig_n(vals, box=True, unit=''):
    n = len(vals)
    cw = 40 if n <= 14 else 33
    x0 = 30
    cx = lambda i: x0 + cw * (i - 0.5)
    lo, hi, qs = quart_pos(n)
    s = ''
    for (a, b), t in [(lo, '前半 %d 個' % (lo[1] - lo[0] + 1)), (hi, '後半 %d 個' % (hi[1] - hi[0] + 1))]:
        xa, xb = x0 + cw * (a - 1) + 4, x0 + cw * b - 4
        s += '<path d="M%.1f 42 Q%.1f 28 %.1f 28 L%.1f 28 Q%.1f 28 %.1f 42" fill="none" stroke="#666" stroke-width="1.4"/>' % (xa, xa, xa + 10, xb - 10, xb, xb)
        s += text(((xa + xb) / 2, 16), t, 15, '#444', 'middle', 'bold')
    cols = {'第1四分位数': GRN, '中央値': RED, '第3四分位数': BLU}
    hl = {}
    for nm, ps in qs:
        for p in ps:
            hl[p] = cols[nm]
    for i in range(1, n + 1):
        x = x0 + cw * (i - 1)
        f = '#fff'
        if i in hl:
            f = {GRN: '#c8e6c9', RED: '#ffcdd2', BLU: '#bbdefb'}[hl[i]]
        s += '<rect x="%d" y="50" width="%d" height="38" fill="%s" stroke="#444" stroke-width="1.3"/>' % (x, cw, f)
        s += text((cx(i), 69), str(vals[i - 1]), 15 if cw < 40 else 17, '#000', 'middle', 'bold')
        s += text((cx(i), 100), '%d' % i, 11, '#888')
    qv = {}
    order = []
    for idx, (nm, ps) in enumerate(qs):
        c = cols[nm]
        if len(ps) == 2:
            xm = x0 + cw * ps[0]
            s += '<path d="M%.1f 110 L%.1f 120 L%.1f 120 L%.1f 110" fill="none" stroke="%s" stroke-width="2.2"/>' % (cx(ps[0]), cx(ps[0]), cx(ps[1]), cx(ps[1]), c)
            v = (vals[ps[0] - 1] + vals[ps[1] - 1]) / 2
            how = '%d番目と%d番目の平均\n(%g＋%g)÷2＝%g' % (ps[0], ps[1], vals[ps[0] - 1], vals[ps[1] - 1], v)
            tip = (xm, 122)
        else:
            xm = cx(ps[0])
            v = vals[ps[0] - 1]
            how = '%d番目そのまま\n＝%g' % (ps[0], v)
            tip = (xm, 108)
            if nm == '中央値':
                s += '<rect x="%d" y="50" width="%d" height="38" fill="none" stroke="%s" stroke-width="3"/>' % (x0 + cw * (ps[0] - 1), cw, c)
        qv[nm] = v
        ly = 215 if nm == '中央値' else 160
        s += arrow_label((xm, ly), tip, nm + '\n' + how, 13, c, '#fff')
        order.append((nm, xm, ly + 26))
    H = 250
    if box:
        mn, mx = vals[0], vals[-1]
        lo_v = int(mn // 10 * 10)
        hi_v = int(-(-mx // 10) * 10)
        W = cw * n
        X = lambda v: x0 + 10 + (v - lo_v) / (hi_v - lo_v) * (W - 20)
        y = 310
        for v in range(lo_v, hi_v + 1, 10 if hi_v - lo_v > 30 else 5):
            s += line((X(v), y + 22), (X(v), y + 28), '#999', 1) + text((X(v), y + 38), str(v), 12, '#666')
        s += line((X(lo_v), y + 22), (X(hi_v), y + 22), '#999', 1)
        s += line((X(mn), y), (X(qv['第1四分位数']), y)) + line((X(qv['第3四分位数']), y), (X(mx), y))
        s += line((X(mn), y - 9), (X(mn), y + 9)) + line((X(mx), y - 9), (X(mx), y + 9))
        s += '<rect x="%.1f" y="%d" width="%.1f" height="26" fill="#fff" stroke="#000" stroke-width="1.6"/>' % (
            X(qv['第1四分位数']), y - 13, X(qv['第3四分位数']) - X(qv['第1四分位数']))
        s += line((X(qv['中央値']), y - 13), (X(qv['中央値']), y + 13), RED, 2.4)
        for nm, xm, yb in order:
            s += line((xm, yb + 8), (X(qv[nm]), y - 16), cols[nm], 1.6, '4,3') + dot((X(qv[nm]), y - 14), 3.5, cols[nm])
        s += text((X(mn), y + 52), '最小値 %g' % mn, 12, '#666') + text((X(mx), y + 52), '最大値 %g' % mx, 12, '#666')
        H = 375
    return svg(x0 * 2 + cw * n, H, s)


# ---------- 確率：順番に 2 枚取り出す樹形図 ----------
def tree_ordered(items, judge, labf=None, cols=2, leafw=120, rh=21):
    """items: 番号のリスト。judge(a,b) -> (表示文字, ok)。1枚目→2枚目（戻さない）"""
    groups = [(a, [b for b in items if b != a]) for a in items]
    per = math.ceil(len(groups) / cols)
    colg = [groups[i * per:(i + 1) * per] for i in range(cols)]
    colw = 60 + leafw + 40
    rows = max(sum(len(g[1]) for g in cg) + 0.6 * (len(cg) - 1) for cg in colg)
    H = int(rows * rh + 24)
    s = ''
    ok_n = 0
    tot = 0
    for ci, cg in enumerate(colg):
        x0 = 10 + ci * colw
        y = 16
        for a, leaves in cg:
            ys = [y + k * rh for k in range(len(leaves))]
            ry = (ys[0] + ys[-1]) / 2
            s += '<rect x="%d" y="%.1f" width="24" height="24" rx="3" fill="#fff" stroke="#000" stroke-width="1.4"/>' % (x0 + 4, ry - 12)
            s += text((x0 + 16, ry), str(a), 15, '#000', 'middle', 'bold')
            for b, yy in zip(leaves, ys):
                s += line((x0 + 30, ry), (x0 + 58, yy), '#888', 1.2)
                s += text((x0 + 68, yy), str(b), 14, '#000', 'middle', 'bold')
                lab, ok = judge(a, b)
                tot += 1
                if ok:
                    ok_n += 1
                if isinstance(lab, tuple):
                    s += lab[0](x0 + 82, yy)
                else:
                    s += text((x0 + 82, yy), lab, 12, '#333', 'start')
                s += text((x0 + 82 + leafw, yy), '○' if ok else '×', 14, RED if ok else '#999', 'middle', 'bold')
            y = ys[-1] + rh * 1.6
    return svg(colw * cols + 10, H, s), ok_n, tot


def hstack(*items, gap=6):
    return ('<div style="display:flex;gap:%dmm;align-items:center;flex-wrap:wrap">%s</div>' % (gap, ''.join(items)))


def figbox(fig, w):
    return '<div style="width:%dmm">%s</div>' % (w, fig)
