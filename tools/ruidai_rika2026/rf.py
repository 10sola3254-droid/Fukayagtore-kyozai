# -*- coding: utf-8 -*-
"""理科 類題プリントの部品（組版は ../ruidai_sugaku2026/rd.py と同じ）"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'ruidai_sugaku2026'))
from rd import *   # noqa


def rhead(unit, no, title):
    return head(unit, no, title).replace('中3 数学', '中3 理科')


def tbl(rows, head_rows=1, hl=None):
    """rows: [[セル...]]。hl: {(r,c)} 黄色"""
    h = ['<table class="grid" style="font-size:11.5pt">']
    for i, r in enumerate(rows):
        tag = 'th' if i < head_rows else 'td'
        h.append('<tr>%s</tr>' % ''.join('<%s%s>%s</%s>' % (tag if j or i < head_rows else 'th', ' class="y"' if hl and (i, j) in hl else '', c, tag if j or i < head_rows else 'th') for j, c in enumerate(r)))
    h.append('</table>')
    return ''.join(h)


def ch(*opts, cols=2):
    """選択肢（ア〜）"""
    k = 'アイウエオカ'
    cells = ''.join('<div>%s　%s</div>' % (k[i], o) for i, o in enumerate(opts))
    return '<div style="display:grid;grid-template-columns:repeat(%d,1fr);gap:0.5mm 4mm;margin:1mm 0 0 3mm">%s</div>' % (cols, cells)


def figch(figs, w=40):
    """図の選択肢（ア〜エ）"""
    k = 'アイウエオ'
    return '<div style="display:flex;gap:3mm;flex-wrap:wrap;margin-top:1mm">%s</div>' % ''.join(
        '<div style="width:%dmm;text-align:center">%s<div>%s</div></div>' % (w, f, k[i]) for i, f in enumerate(figs))


def flow(items, cols=None):
    """原因 → 結果 の流れ図（箱を矢印でつなぐ）"""
    cols = cols or [BLU] * len(items)
    out = []
    for i, t in enumerate(items):
        out.append('<span style="display:inline-block;border:2px solid %s;border-radius:2mm;padding:0.6mm 2.5mm;margin:0.8mm 0;background:#fff">%s</span>' % (cols[i % len(cols)], t))
    return '<div style="line-height:2.1">%s</div>' % ' <b style="color:#c00000">→</b> '.join(out)


def chem(s):
    """H2O → H<sub>2</sub>O（数字を下つきに。係数は先頭の数字なのでそのまま）"""
    import re
    def one(tok):
        m_ = re.match(r'^(\d*)(.*)$', tok)
        coef, body = m_.group(1), m_.group(2)
        body = re.sub(r'([A-Za-z\)])(\d+)', r'\1<sub>\2</sub>', body)
        return coef + body
    return ' '.join(one(t) for t in s.split(' '))


# ---------- 音の波形 ----------
def wave(amp=1.0, n=3, w=150, h=80, col='#1f4e79', grid=True):
    s = ''
    if grid:
        for x in range(0, w + 1, 15):
            s += line((x, 0), (x, h), '#ddd', 0.6)
        for y in range(0, h + 1, 10):
            s += line((0, y), (w, y), '#ddd', 0.6)
    pts = []
    for i in range(0, 301):
        x = w * i / 300
        y = h / 2 - amp * (h * 0.4) * math.sin(2 * math.pi * n * i / 300)
        pts.append((x, y))
    s += pline(pts, col, 2)
    return svg(w, h, s)


# ---------- 小さいグラフ（形の選択肢） ----------
def sgraph(pts, ylab='', xlab='', w=150, h=110, col='#c00000', ticks=None):
    x0, y0 = 22, h - 22
    X = lambda v: x0 + v / 6 * (w - 32)
    Y = lambda v: y0 - v * (h - 36)
    s = line((x0, y0), (w - 6, y0), '#000', 1.2) + line((x0, y0), (x0, 8), '#000', 1.2)
    for t in range(0, 7):
        s += text((X(t), y0 + 12), str(t), 11)
    s += pline([(X(a), Y(b)) for a, b in pts], col, 2.4)
    if ylab:
        s += text((x0 + 4, 10), ylab, 11, '#000', 'start')
    return svg(w, h, s)


# ---------- 大気の動き（高気圧・低気圧） ----------
def airmove(up, inward, ccw, w=150, h=112):
    """up: 上昇気流か、inward: ふきこむか、ccw: 反時計回りか（上から見た向き）"""
    cx, cy = 75, 80
    s = '<ellipse cx="%d" cy="%d" rx="68" ry="26" fill="#e3f2fd" stroke="#555" stroke-width="1.2"/>' % (cx, cy)
    if up:
        s += line((cx, cy - 4), (cx, 16), RED, 2.6) + poly([(cx - 7, 24), (cx + 7, 24), (cx, 10)], RED, RED, 1)
    else:
        s += line((cx, 8), (cx, cy - 12), BLU, 2.6) + poly([(cx - 7, cy - 18), (cx + 7, cy - 18), (cx, cy - 4)], BLU, BLU, 1)
    E = lambda r, a: (cx + 62 * r * math.cos(math.radians(a)), cy - 23 * r * math.sin(math.radians(a)))
    sg = 1 if ccw else -1   # 画面上で反時計回り＝角度が増える
    for a0 in (20, 110, 200, 290):
        if inward:
            pts = [E(0.95 - 0.6 * t, a0 + sg * 70 * t) for t in [k / 12 for k in range(13)]]
        else:
            pts = [E(0.35 + 0.6 * t, a0 + sg * 70 * t) for t in [k / 12 for k in range(13)]]
        s += pline(pts, '#2e7d32', 2)
        q2, p = pts[-1], pts[-3]
        d = (q2[0] - p[0], q2[1] - p[1]); L = math.hypot(*d); u = (d[0] / L, d[1] / L)
        s += poly([(q2[0] + 3 * u[0], q2[1] + 3 * u[1]), (q2[0] - 6 * u[0] - 4.5 * u[1], q2[1] - 6 * u[1] + 4.5 * u[0]), (q2[0] - 6 * u[0] + 4.5 * u[1], q2[1] - 6 * u[1] - 4.5 * u[0])], '#2e7d32', '#2e7d32', 1)
    return svg(w, h, s, 190)


# ---------- 等圧線 ----------
def isobar(center_lab='低', vals=(1000, 1004, 1008, 1012), pts=None, w=230, h=170, hl=None, maxw=300):
    """pts: {'A': (リング番号, 角度)}"""
    cx, cy = 110, 85
    s = ''
    for i, v in enumerate(vals):
        rx, ry = 22 + 24 * i, 16 + 18 * i
        s += '<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="none" stroke="#555" stroke-width="%s"/>' % (cx, cy, rx, ry, '1.2')
        s += '<rect x="%.1f" y="%.1f" width="24" height="11" fill="#fff"/>' % (cx - 12, cy - ry - 5.5) + text((cx, cy - ry), str(v), 9, '#555', 'middle')
    s += text((cx, cy + 5), center_lab, 14, RED, 'middle', 'bold')
    for k, (ring, deg) in (pts or {}).items():
        rx, ry = 22 + 24 * ring, 16 + 18 * ring
        p = (cx + rx * math.cos(math.radians(deg)), cy - ry * math.sin(math.radians(deg)))
        s += dot(p, 4, RED if hl and k in hl else '#000') + text((p[0] + 8, p[1] - 6), k, 12, RED if hl and k in hl else '#000', 'start', 'bold')
    return svg(w, h, s, maxw)


# ---------- 茎の断面 ----------
def stem(kind, color_inner=False, mark=False, w=110, color_outer=False):
    """kind='ring'（双子葉）/'scatter'（単子葉）。color_inner=True で道管（内側）を赤く"""
    cx, cy, R = 55, 55, 46
    s = circle((cx, cy), R, '#2e7d32', 1.6, '#f1f8e9')
    if kind == 'ring':
        pos = [(cx + 30 * math.cos(math.radians(a)), cy + 30 * math.sin(math.radians(a))) for a in range(0, 360, 45)]
    else:
        pos = [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for r, a in
               [(14, 30), (14, 150), (14, 270), (30, 0), (30, 60), (30, 120), (30, 180), (30, 240), (30, 300), (37, 30), (37, 150), (37, 270)]]
    for p in pos:
        ang = math.atan2(p[1] - cy, p[0] - cx)
        inner = (p[0] - 4 * math.cos(ang), p[1] - 4 * math.sin(ang))
        outer = (p[0] + 4 * math.cos(ang), p[1] + 4 * math.sin(ang))
        if kind == 'scatter' and abs(p[0] - cx) < 1 and abs(p[1] - cy) < 1:
            inner = p
        s += circle(inner, 4, '#555', 1, RED if color_inner else '#fff') + circle(outer, 4, '#555', 1, RED if color_outer else '#fff')
    return svg(w, 110, s, 150)


# ---------- 回路図 ----------
def meter(c, lab):
    return circle(c, 11, '#000', 1.5, '#fff') + text((c[0], c[1] + 1), lab, 13, '#000', 'middle', 'bold')


def resistor(p, q):
    """横向きの抵抗（長方形）"""
    mx = (p[0] + q[0]) / 2
    return line(p, (mx - 18, p[1])) + '<rect x="%.1f" y="%.1f" width="36" height="12" fill="#fff" stroke="#000" stroke-width="1.5"/>' % (mx - 18, p[1] - 6) + line((mx + 18, p[1]), q)


def battery(p):
    x, y = p
    return line((x - 6, y - 12), (x - 6, y + 12), '#000', 1.6) + line((x + 4, y - 6), (x + 4, y + 6), '#000', 3)


def circuit(series_meter='A', parallel_meter='V', two=False, par_target=0, w=150, h=120):
    """左に電源、上に抵抗（two=True で2つ直列）、下に series_meter、抵抗に並列に parallel_meter"""
    L, R, T, B = 20, 130, 50, 105
    s = line((L, T), (L, 70)) + battery((L, 78)) + line((L, 86), (L, B))
    if two:
        s += resistor((L, T), (75, T)) + resistor((75, T), (R, T))
        rs = [(L, 75), (75, R)]
        s += text((47, T + 15), 'a', 13) + text((103, T + 15), 'b', 13)
    else:
        s += resistor((L + 20, T), (R - 20, T)) + line((L, T), (L + 20, T)) + line((R - 20, T), (R, T))
        rs = [(L + 20, R - 20)]
    s += line((R, T), (R, B)) + line((L, B), (60, B)) + meter((75, B), series_meter) + line((86, B), (R, B))
    a, b = rs[par_target]
    s += line((a + 4, T), (a + 4, 18)) + line((b - 4, T), (b - 4, 18)) + line((a + 4, 18), ((a + b) / 2 - 11, 18)) + meter(((a + b) / 2, 18), parallel_meter) + line(((a + b) / 2 + 11, 18), (b - 4, 18))
    s += dot((a + 4, T), 2.5) + dot((b - 4, T), 2.5)
    return svg(w, h, s)
