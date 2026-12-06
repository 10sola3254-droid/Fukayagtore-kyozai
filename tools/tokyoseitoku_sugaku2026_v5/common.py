# -*- coding: utf-8 -*-
"""年度をまたいで使う部品（公式の枠・組さがし表・さいころ表・比の表など）"""
import math
from lib import *


def _circ_pts(cx, cy, r, deg):
    return (cx + r * math.cos(math.radians(deg)), cy - r * math.sin(math.radians(deg)))


# ---------- 公式の図 ----------
def fig_enshu():
    cx, cy, r = 110, 110, 85
    O = (cx, cy)
    B = _circ_pts(cx, cy, r, 215)
    C = _circ_pts(cx, cy, r, 325)
    A1 = _circ_pts(cx, cy, r, 100)
    A2 = _circ_pts(cx, cy, r, 140)
    s = circle(O, r) + arcpath(O, r, 215, 325, RED, 4)
    s += line(A1, B) + line(A1, C) + line(A2, B, '#777', 1.3) + line(A2, C, '#777', 1.3)
    s += line(O, B, BLU, 2) + line(O, C, BLU, 2)
    s += angmark(A1, B, C, 20, ORG, 1.8, fill='#ffcc80', label='●', lsize=11, lcolor=ORG, ldist=30)
    s += angmark(A2, B, C, 20, ORG, 1.8, fill='#ffcc80', label='●', lsize=11, lcolor=ORG, ldist=30)
    s += angmark(O, B, C, 16, BLU, 1.8, fill='#90caf9', label='●●', lsize=11, lcolor=BLU, ldist=-24)
    s += dot(O) + text((O[0] + 4, O[1] - 12), 'O') + text((cx, cy + r + 14), '弧BC', 12, RED, 'middle', 'bold')
    s += text((B[0] - 12, B[1] + 4), 'B') + text((C[0] + 12, C[1] + 4), 'C')
    return svg(220, 220, s)


def fig_niton():
    A, B, C = (90, 20), (25, 140), (155, 140)
    s = poly([A, B, C], '#fff', '#000', 1.8) + tick(A, B, 1, RED) + tick(A, C, 1, RED)
    s += angmark(B, A, C, 22, ORG, 1.8, fill='#ffcc80') + angmark(C, A, B, 22, ORG, 1.8, fill='#ffcc80')
    s += text((B[0] + 40, B[1] - 8), '底角', 11, ORG, 'middle', 'bold') + text((C[0] - 40, C[1] - 8), '底角', 11, ORG, 'middle', 'bold')
    s += text((A[0], A[1] - 10), '頂角', 11)
    return svg(180, 160, s)


ENSHU = koushiki('円周角の定理',
                 '<p>① 1 つの弧に対する<b>円周角</b>（●）は、その弧に対する<b>中心角</b>（●●）の<span class="r">半分</span>。</p>'
                 '<p>　→ 中心角 ＝ 円周角 × 2</p><p>② 同じ弧に対する円周角は、どこにあっても<span class="r">等しい</span>。</p>', fig_enshu(), 44)
NITON = koushiki('二等辺三角形の底角',
                 '<p>2 つの辺が等しい三角形（二等辺三角形）では、<b>底角</b>（下の 2 つの角）が<span class="r">等しい</span>。</p>'
                 '<p>円の中で、中心 O と円周上の 2 点を結ぶと、2 辺とも<b>半径</b>なので二等辺三角形になる。</p>', fig_niton(), 36)


def fig_sanhei():
    C, A, B = (30, 130), (30, 30), (180, 130)
    s = poly([A, B, C], '#e3f2fd', '#000', 1.8, 0.6) + rightmark(C, A, B, 11)
    s += text((16, 80), 'a', 16, BLU, 'middle', 'bold') + text((105, 146), 'b', 16, BLU, 'middle', 'bold') + text((118, 70), 'c', 18, RED, 'middle', 'bold')
    s += text((140, 52), '斜辺', 12, RED, 'middle', 'bold')
    return svg(200, 160, s)


SANHEI = koushiki('三平方の定理',
                  '<p>直角三角形で、直角をはさむ 2 辺を \\(a,\\ b\\)、いちばん長い辺（<b>斜辺</b>：直角の向かい側）を \\(c\\) とすると</p>'
                  '<p style="font-size:15pt;text-align:center">\\(a^2+b^2=c^2\\)</p>'
                  '<p class="g">短い 2 辺をそれぞれ 2 乗してたすと、斜辺の 2 乗になる。</p>', fig_sanhei(), 46)



def pairs(prod, target, rows):
    """因数分解の組さがし表。rows: [(a, b), ...]"""
    h = '<table class="grid"><tr><th>かけて %s</th><th>たすと</th><th></th></tr>' % prod
    for a, b in rows:
        ok = a + b == target
        h += '<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % (
            m('%s\\times%s' % (a if a >= 0 else '(%d)' % a, b if b >= 0 else '(%d)' % b)),
            m('%d' % (a + b)), '<span class="r">○ %d になる</span>' % target if ok else '<span style="color:#999">×</span>')
    return h + '</table>'


HENKA = (r'変化の割合（\(y=ax^2\)）',
         r'<p>\(x\) が \(x_1\) から \(x_2\) まで増えるとき</p><p style="font-size:14pt">変化の割合 ＝ \(a\times(x_1+x_2)\)</p>'
         r'<p class="g">（はじめの x と おわりの x をたして、a をかける）</p>')


# ====================== 大問1 ======================
U1 = '大問1'


def dice_table(cond):
    h = ['<table class="grid" style="font-size:12pt"><tr><th>m＼n</th>' + ''.join('<th>%d</th>' % n for n in range(1, 7)) + '<th>○の数</th></tr>']
    tot = 0
    for mm in range(1, 7):
        c = 0
        row = '<tr><th>%d</th>' % mm
        for n in range(1, 7):
            if cond(mm, n):
                row += '<td class="y">○</td>'
                c += 1
            else:
                row += '<td class="gr">×</td>'
        tot += c
        h.append(row + '<td><b>%d</b></td></tr>' % c)
    h.append('</table>')
    return ''.join(h), tot


# ---- 正三角形と相似 ----
TB, TC = (25, 215), (245, 215)
TA = (135, 215 - 220 * math.sqrt(3) / 2)
TP = lerp(TB, TC, 0.4)
TQ = lerp(TB, TA, 0.24)


HENKA = (r'変化の割合（\(y=ax^2\)）',
         r'<p>\(x\) が \(x_1\) から \(x_2\) まで増えるとき</p><p style="font-size:14pt">変化の割合 ＝ \(a\times(x_1+x_2)\)</p>'
         r'<p class="g">（はじめの x と おわりの x をたして、a をかける）</p>')




def ratio(words, nums):
    """言葉の比の下に数の比。words, nums: 4 つずつ（a:b＝c:d）"""
    def tr(cls, xs):
        return '<tr class="%s"><td>%s</td><td>:</td><td>%s</td><td>＝</td><td>%s</td><td>:</td><td>%s</td></tr>' % ((cls,) + tuple(xs))
    return '<table class="rt">%s%s</table>' % (tr('w', words), tr('n', nums))


def tree(first, second, mark, cols=3, rh=22, fs=17, lab=('1回目', '2回目'), leaf=None):
    """樹形図を全部かく。first: 1回目の候補, second(a): 2回目の候補, mark(a,b): ○ をつけるか"""
    groups = [(a, second(a)) for a in first]
    per = math.ceil(len(groups) / cols)
    s = ''
    cnt = 0
    tot = 0
    H = 0
    for col in range(cols):
        x0 = 6 + col * 165
        y = 18
        for a, leaves in groups[col * per:(col + 1) * per]:
            ys = [y + k * rh for k in range(len(leaves))]
            ry = (ys[0] + ys[-1]) / 2
            s += text((x0 + 14, ry), str(a), fs + 2, '#000', 'middle', 'bold')
            for b, yy in zip(leaves, ys):
                ok = mark(a, b)
                tot += 1
                s += line((x0 + 27, ry), (x0 + 72, yy), '#888', 1.1)
                s += text((x0 + 88, yy), str(b), fs, RED if ok else '#000', 'middle', 'bold' if ok else 'normal')
                lx = x0 + 122
                if leaf:
                    lt = leaf(a, b)
                    s += text((x0 + 104, yy), lt, fs - 3, RED if ok else '#555', 'start', 'bold' if ok else 'normal')
                    lx = x0 + 104 + sum((fs - 3) * (1.0 if ord(c) > 255 else 0.58) for c in lt) + 14
                if ok:
                    cnt += 1
                    s += text((lx, yy), '○', fs, RED, 'middle', 'bold')
            y = ys[-1] + rh * 1.7
        H = max(H, y)
    for col in range(cols):
        x0 = 6 + col * 165
        s += text((x0 + 14, H - 8), lab[0], 12, '#666') + text((x0 + 88, H - 8), lab[1], 12, '#666')
    return svg(500, int(H + 4), s, maxw=560), cnt, tot


def pf(lines):
    """証明のテンプレ。lines: (本文, 理由, 番号) 。理由は（ ）に入れる"""
    h = ['<div class="pf">']
    for ln in lines:
        t, r, n = (list(ln) + ['', ''])[:3]
        h.append('%s%s%s<br>' % (t, ('　<span class="rs">（%s）</span>' % r) if r else '', ('　…<span class="no">%s</span>' % n) if n else ''))
    h.append('</div>')
    return ''.join(h)


def _tri_label(p, c, name, size=16):
    """頂点 p に、重心 c と反対側へ名前を置く"""
    dx, dy = p[0] - c[0], p[1] - c[1]
    L = math.hypot(dx, dy) or 1
    return text((p[0] + dx / L * 14, p[1] + dy / L * 14), name, size, '#000', 'middle', 'bold')


def pair(t1, t2, n1, n2, angs=(), sides=(), sym='∽', fills=('#ffe082', '#bbdefb'), W=380, H=190):
    """2 つの三角形を同じ向きにそろえて並べる。
    t1, t2: 対応する順の 3 点。n1, n2: 名前。angs: (頂点番号, 色, 塗り, 矢印ラベル or None)。
    sides: (辺 i-j, ラベル1, ラベル2, 色)"""
    def C(p):
        return complex(p[0], p[1])

    def orient(t):
        a, b, c = [C(p) for p in t]
        return ((b - a).conjugate() * (c - a)).imag > 0
    T2 = list(t2)
    if orient(t1) != orient(t2):  # 裏返す
        T2 = [(-p[0], p[1]) for p in t2]
    a1, b1 = C(t1[0]), C(t1[1])
    a2, b2 = C(T2[0]), C(T2[1])
    k = (b1 - a1) / (b2 - a2)
    m2 = [(C(p) - a2) * k + a1 for p in T2]
    m1 = [C(p) for p in t1]

    def fit(pts, x0, x1):
        xs = [p.real for p in pts]
        ys = [p.imag for p in pts]
        sc = min((x1 - x0) / (max(xs) - min(xs)), (H - 40) / (max(ys) - min(ys)))
        return [((p.real - min(xs)) * sc + x0, (p.imag - min(ys)) * sc + 22) for p in pts]
    half = W / 2
    P1 = fit(m1, 22, half - 42)
    P2 = fit(m2, half + 34, W - 22)
    s = ''
    for P, n, fl in ((P1, n1, fills[0]), (P2, n2, fills[1])):
        s += poly(P, fl, '#000', 1.8, 0.85)
        c = ((P[0][0] + P[1][0] + P[2][0]) / 3, (P[0][1] + P[1][1] + P[2][1]) / 3)
        for p, nm in zip(P, n):
            s += _tri_label(p, c, nm)
        for (i, col, fill, lab) in angs:
            v = P[i]
            o = [P[j] for j in range(3) if j != i]
            s += angmark(v, o[0], o[1], 20, col, 1.8, fill=fill)
            if lab:
                cx, cy = c
                at = (v[0] + (v[0] - cx) * 0.0 + (12 if v[0] >= cx else -12) * 3, v[1] - 34)
                s += arrow_label(at, (v[0] + (cx - v[0]) * 0.22, v[1] + (cy - v[1]) * 0.22), lab, 13, col)
        for (i, j, l1, l2, col) in sides:
            pass
    for (i, j, l1, l2, col) in sides:
        for P, lab in ((P1, l1), (P2, l2)):
            if lab:
                mx, my = (P[i][0] + P[j][0]) / 2, (P[i][1] + P[j][1]) / 2
                c = ((P[0][0] + P[1][0] + P[2][0]) / 3, (P[0][1] + P[1][1] + P[2][1]) / 3)
                dx, dy = mx - c[0], my - c[1]
                L = math.hypot(dx, dy) or 1
                s += text((mx + dx / L * 13, my + dy / L * 13), lab, 15, col, 'middle', 'bold')
    s += text((half - 4, H / 2), sym, 28, '#000', 'middle', 'bold')
    return svg(W, H, s)
circ_pts = _circ_pts


def val_table(corner, val, ok):
    """6×6 の表。各マスに val(a,b) を書き、ok のマスは数字に赤○"""
    h = ['<table class="grid" style="font-size:12pt"><tr><th>%s</th>' % corner + ''.join('<th>%d</th>' % b for b in range(1, 7)) + '</tr>']
    cnt = 0
    for a in range(1, 7):
        row = '<tr><th>%d</th>' % a
        for b in range(1, 7):
            v = val(a, b)
            if ok(a, b):
                cnt += 1
                row += '<td><span style="display:inline-block;border:2.2px solid #c00000;border-radius:50%%;width:1.7em;line-height:1.6em;color:#c00000;font-weight:bold">%s</span></td>' % v
            else:
                row += '<td style="color:#555">%s</td>' % v
        h.append(row + '</tr>')
    h.append('</table>')
    return ''.join(h), cnt


def _w(ch, fs):
    if ch in '()':
        return fs * 0.45
    if ch == '−':
        return fs * 0.75
    if 'a' <= ch <= 'z':
        return fs * 0.66
    return fs * (1.0 if ord(ch) > 0x2200 else 0.6)


def bunpai(tokens, fs=24, cols=None):
    """分配法則の矢印。tokens: (文字, キー)。キー 'c1' がかける数、't1' がかけられる項（同じ番号どうし）。"""
    cols = cols or {'1': RED, '2': BLU, '3': GRN}
    x = 10
    pos = []
    for s_, k in tokens:
        w = sum(_w(c, fs) for c in s_)
        pos.append((x, x + w, s_, k))
        x += w + (1 if s_ in '()' else 4)
    W = x + 10
    base = 92
    out = ''
    for x0, x1, s_, k in pos:
        italic = any('a' <= c <= 'z' for c in s_)
        col = cols.get(k[1:], '#000') if k.startswith('c') else '#000'
        out += '<text x="%.1f" y="%d" font-size="%d" fill="%s" font-weight="%s" %s>%s</text>' % (
            x0, base, fs, col, 'bold' if k.startswith('c') else 'normal', 'font-style="italic"' if italic else '', s_)
    lvl = {}
    for x0, x1, s_, k in pos:
        if not k.startswith('c'):
            continue
        n = k[1:]
        cx = (x0 + x1) / 2
        col = cols.get(n, RED)
        tg = [(a + b) / 2 for a, b, _, kk in pos if kk == 't' + n]
        for j, tx in enumerate(tg):
            h = 22 + 14 * j
            y0 = base - fs + 2
            d = 'M %.1f %.1f Q %.1f %.1f %.1f %.1f' % (cx, y0, (cx + tx) / 2, y0 - 2 * h, tx, y0)
            out += '<path d="%s" fill="none" stroke="%s" stroke-width="2.2"/>' % (d, col)
            a = math.atan2(y0 - (y0 - 2 * h), tx - (cx + tx) / 2)
            out += poly([(tx, y0), (tx - 9 * math.cos(a - 0.45), y0 - 9 * math.sin(a - 0.45)), (tx - 9 * math.cos(a + 0.45), y0 - 9 * math.sin(a + 0.45))], col, col, 1)
            out += text(((cx + tx) / 2, y0 - h - 8), '×', 16, col, 'middle', 'bold')
    return '<div style="margin:1mm 0">' + svg(int(W), base + 12, out, maxw=int(W * 1.1)) + '</div>'


def ladder_pair(n, divs, fs=22):
    """はしご算（割り算の形）。同じ数 2 つを 1 つの○でくくり、左に外へ出る整数をのせる。"""
    rh = 34
    s = ''
    cur = n
    xd, xv = 62, 116
    for i, d in enumerate(divs):
        y = 26 + i * rh
        s += text((xd, y), str(d), fs, BLU, 'middle', 'bold') + text((xv, y), str(cur), fs, '#000', 'middle')
        s += line((xd + 18, y - rh / 2 + 2), (xd + 18, y + rh / 2 - 2), '#000', 2) + line((xd + 18, y + rh / 2 - 2), (xv + 34, y + rh / 2 - 2), '#000', 2)
        cur //= d
    y = 26 + len(divs) * rh
    s += text((xv, y), str(cur), fs, '#000', 'middle', 'bold')
    i = 0
    while i + 1 < len(divs):
        if divs[i] == divs[i + 1]:
            yc = 26 + (i + 0.5) * rh
            s += '<ellipse cx="%d" cy="%.1f" rx="16" ry="%.1f" fill="none" stroke="%s" stroke-width="2.4"/>' % (xd, yc, rh * 0.95, RED)
            s += text((xd - 34, yc), str(divs[i]), fs, RED, 'middle', 'bold') + text((xd - 18, yc), '←', 14, RED, 'middle', 'bold')
            i += 2
        else:
            i += 1
    return '<div style="width:34mm">%s</div>' % svg(165, int(y + 20), s)


def grid_table(rows, cols, corner, val, ok, fs=13):
    """rows×cols の表。各マスに val(r,c) を書き、ok のマスは数字に赤○"""
    h = ['<table class="grid" style="font-size:%dpt"><tr><th>%s</th>' % (fs, corner) + ''.join('<th>%s</th>' % c for c in cols) + '</tr>']
    cnt = 0
    for r in rows:
        row = '<tr><th>%s</th>' % r
        for c in cols:
            v = val(r, c)
            if ok(r, c):
                cnt += 1
                row += '<td><span style="display:inline-block;border:2.2px solid #c00000;border-radius:50%%;min-width:1.9em;line-height:1.7em;color:#c00000;font-weight:bold">%s</span></td>' % v
            else:
                row += '<td style="color:#444">%s</td>' % v
        h.append(row + '</tr>')
    h.append('</table>')
    return ''.join(h), cnt


def fig_bags(a_items, b_items, la='袋 A', lb='袋 B', sa='', sb=''):
    s = ''
    for k, (items, lab, sub, x0) in enumerate(((a_items, la, sa, 10), (b_items, lb, sb, 190))):
        w = 30 + 34 * len(items)
        s += '<path d="M %d 40 Q %d 30 %d 40 L %d 100 Q %d 112 %d 100 Z" fill="#fff8e1" stroke="#8d6e63" stroke-width="2"/>' % (
            x0, x0 + w / 2, x0 + w, x0 + w, x0 + w / 2, x0)
        s += text((x0 + w / 2, 20), lab, 17, '#000', 'middle', 'bold') + text((x0 + w / 2, 128), sub, 14, BLU, 'middle', 'bold')
        for i, it in enumerate(items):
            cx = x0 + 32 + 34 * i
            s += circle((cx, 72), 14, '#333', 1.6, '#fff') + text((cx, 72), str(it), 17, '#000', 'middle', 'bold')
    return svg(400, 140, s, maxw=420)


def mk(n, t):
    """問題文の大切なところ（黄色マーカー＋番号）"""
    return '<span class="mk"><sup>%s</sup>%s</span>' % (n, t)


def fukidashi(items):
    """マーカーの番号ごとの吹き出し。items: (番号, 説明)"""
    return '<div class="fks">%s</div>' % ''.join('<div class="fk"><b class="n">%s</b>%s</div>' % (n, t) for n, t in items)
