# -*- coding: utf-8 -*-
"""東京農業大学第三高校（農三）数学 くわしい解説の共通部品"""
import math
from lib import *
from common import *
from figs import Plane, Fig

MARU = '①②③④⑤⑥⑦⑧⑨⑩'


def choices(items):
    """解答群（① … ⑧）を問題枠の中に小さく並べる。items は KaTeX の式"""
    cells = ''.join('<span style="display:inline-block;min-width:23%%;margin:0.3mm 0">%s %s</span>' % (MARU[i], m(s)) for i, s in enumerate(items))
    return '<div style="font-size:10pt;margin-top:1mm;border-top:1px dashed #bbb;padding-top:1mm">%s</div>' % cells


def Q(no, unit, title, q, ans, fig='', figw=None, daimon=None, cho=None):
    """頭：大問の帯（daimon）＋見出し＋問題（＋解答群）＋答え"""
    h = section(daimon) if daimon else ''
    h += head(unit, no, title)
    if cho:
        q = q + choices(cho)
    h += mondai(q, fig, figw)
    h += answer(ans)
    return h


def wide(fig, w=110):
    return '<div style="width:%dmm;margin:1mm auto">%s</div>' % (w, fig)


class G:
    """図形用の座標変換。数学の座標（y 上向き）→ SVG"""
    def __init__(self, x0, x1, y0, y1, W, pad=24):
        self.x0, self.x1, self.y0, self.y1 = x0, x1, y0, y1
        self.k = (W - 2 * pad) / (x1 - x0)
        self.W = W
        self.H = (y1 - y0) * self.k + 2 * pad
        self.pad = pad

    def __call__(self, p):
        return (self.pad + (p[0] - self.x0) * self.k, self.H - self.pad - (p[1] - self.y0) * self.k)

    def svg(self, body, maxw=None):
        return svg(int(self.W), int(self.H), body, maxw)


def lab(p, s, c, d=15, size=16, color='#000'):
    """点 p に、c と反対側へ名前を置く（p, c は SVG 座標）"""
    dx, dy = p[0] - c[0], p[1] - c[1]
    L = math.hypot(dx, dy) or 1
    return text((p[0] + dx / L * d, p[1] + dy / L * d), s, size, color, 'middle', 'bold')


def numbadge(p, n, color=RED, r=10):
    """図の中の ①② などの番号（わかった順）"""
    return circle(p, r, color, 1.8, '#fff') + text(p, str(n), 13, color, 'middle', 'bold')


def ang_note(at, tip, label, n, color=RED, lsize=14):
    """矢印つきの角度ラベルに、わかった順の番号をつける"""
    s = arrow_label(at, tip, label, lsize, color)
    nn = sum(2 if ord(ch) > 255 else 1 for ch in label)
    bw = max(nn * lsize * 0.56 + 10, lsize + 8)
    s += numbadge((at[0] - bw / 2 - 11, at[1]), n, color, 9.5)
    return s


def numline(pts, lo, hi, W=420, marks=(), color=NAVY):
    """数直線。pts: (値, ラベル, 色)"""
    g = lambda v: 20 + (v - lo) / (hi - lo) * (W - 40)
    s = line((10, 40), (W - 10, 40), '#000', 1.6)
    for v in range(int(lo), int(hi) + 1):
        pass
    for v, l, c in pts:
        s += line((g(v), 33), (g(v), 47), c, 2) + text((g(v), 62), l, 14, c, 'middle', 'bold')
    for a, b, c, t in marks:
        s += line((g(a), 26), (g(b), 26), c, 4) + text(((g(a) + g(b)) / 2, 13), t, 13, c, 'middle', 'bold')
    return svg(W, 74, s)


def sq_cells(n, hl=(), lab0='', W=None, cs=34, labels=None):
    """1 列のマス（すごろく）。hl: {番号: 色}"""
    W = W or (n * cs + 20)
    s = ''
    for i in range(n):
        x = 10 + i * cs
        fill = dict(hl).get(i, '#fff')
        s += poly([(x, 20), (x + cs, 20), (x + cs, 20 + cs), (x, 20 + cs)], fill, '#444', 1.4)
        if labels:
            s += text((x + cs / 2, 20 + cs / 2), labels[i], 13, '#000')
    return svg(W, cs + 30, s)


def angn(v, p1, p2, r, color, label, at, n=None, fill='none', w=2):
    """角の印＋矢印つきラベル＋わかった順の番号"""
    a1 = math.atan2(p1[1] - v[1], p1[0] - v[0])
    a2 = math.atan2(p2[1] - v[1], p2[0] - v[0])
    da = (a2 - a1) % (2 * math.pi)
    if da > math.pi:
        a1, a2 = a2, a1
        da = 2 * math.pi - da
    am = a1 + da / 2
    tip = (v[0] + r * 0.8 * math.cos(am), v[1] + r * 0.8 * math.sin(am))
    s = angmark(v, p1, p2, r, color, w, fill=fill)
    if n is None:
        return s + arrow_label(at, tip, label, 14, color)
    return s + ang_note(at, tip, label, n, color)


def parallel_mark(p, q, t=0.5, color='#000', n=1):
    """辺 pq 上に平行の矢印（＞）"""
    mx, my = p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    s = ''
    for k in range(n):
        cx, cy = mx + ux * k * 6, my + uy * k * 6
        s += pline([(cx - ux * 7 + nx * 6, cy - uy * 7 + ny * 6), (cx, cy), (cx - ux * 7 - nx * 6, cy - uy * 7 - ny * 6)], color, 2)
    return s


def side(*blocks):
    """ステップなどを横に並べる（段にする）"""
    return '<div style="display:flex;gap:3mm;align-items:stretch">%s</div>' % ''.join(
        '<div style="flex:1;min-width:0">%s</div>' % b for b in blocks)


def ctree(levels, mark=None, rh=20, dx=62, fs=15, heads=None, leaftext=None):
    """何段でもかける樹形図。levels: [[1段目の候補], [2段目], ...]（各段は同じ候補、または関数 f(path) で候補を返す）。
    mark(path) が True の葉は赤○。返り値 (svg, ○の数, 全部の数)"""
    paths = []

    def rec(path, k):
        if k == len(levels):
            paths.append(path)
            return
        cand = levels[k](path) if callable(levels[k]) else levels[k]
        for c in cand:
            rec(path + [c], k + 1)
    rec([], 0)
    pos = {}
    for i, p in enumerate(paths):
        pos[tuple(p)] = 22 + i * rh
    for k in range(len(levels) - 1, 0, -1):
        keys = {}
        for p, y in list(pos.items()):
            if len(p) == k + 1:
                keys.setdefault(p[:k], []).append(y)
        for q, ys in keys.items():
            pos[q] = sum(ys) / len(ys)
    s = ''
    cnt = 0
    for p, y in pos.items():
        k = len(p)
        x = 16 + (k - 1) * dx
        leaf = k == len(levels)
        ok = leaf and mark and mark(list(p))
        if k > 1:
            py = pos[p[:-1]]
            s += line((x - dx + 14, py), (x - 14, y), '#999', 1)
        s += text((x, y), str(p[-1]), fs, RED if ok else '#000', 'middle', 'bold' if (ok or not leaf) else 'normal')
        if leaf:
            lx = x + 20
            if leaftext:
                lt = leaftext(list(p))
                s += text((lx, y), lt, fs - 2, RED if ok else '#555', 'start', 'bold' if ok else 'normal')
                lx += sum((fs - 2) * (1.0 if ord(c) > 255 else 0.6) for c in lt) + 8
            if ok:
                cnt += 1
                s += text((lx + 6, y), '○', fs, RED, 'middle', 'bold')
    H = 22 + len(paths) * rh
    if heads:
        for k, hd in enumerate(heads):
            s += text((16 + k * dx, H), hd, 11, '#666')
        H += 10
    W = 16 + (len(levels) - 1) * dx + 120
    return svg(int(W), int(H), s), cnt, len(paths)
