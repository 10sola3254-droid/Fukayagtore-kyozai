# -*- coding: utf-8 -*-
"""公立入試2026 数学くわしい解説 r4（ひろの見本PDFの形）の部品"""
import math

NM = '/home/claude/build/node_modules'
NAVY = '#1f4e79'
RED = '#c00000'
GRN = '#2e7d32'
ORG = '#d9822b'
BLU = '#1f6fb5'
KYOSHITSU = '学習空間　深谷上柴教室'


def m(s):
    return r'\(' + s + r'\)'


# ---------- 文章の部品 ----------
def head(unit, no, title):
    return ('<div class="hd"><span class="hk">中3 数学</span><span class="ht">%s　%s　%s</span></div>'
            % (unit, no, title))


def mondai(html, fig='', figw=None):
    if fig:
        st = ' style="width:%dmm"' % figw if figw else ''
        return '<div class="mondai flex"><div class="mt">%s</div><div class="mf"%s>%s</div></div>' % (html, st, fig)
    return '<div class="mondai">%s</div>' % html


def answer(html):
    return '<div class="ans"><span class="al">答え</span><span class="av">%s</span></div>' % html


def kata(items, title='この問題で使う型'):
    return '<div class="kata"><div class="kt">%s</div>%s</div>' % (
        title, ''.join('<p>%s %s</p>' % ('①②③④⑤⑥'[i], s) for i, s in enumerate(items)))


def junban(items):
    """計算の順番（大問1の基礎計算用）"""
    return '<div class="kata"><div class="kt">計算する順番</div>%s</div>' % ''.join(
        '<p>%s %s</p>' % ('①②③④⑤⑥'[i], s) for i, s in enumerate(items))


def first(reason, then):
    return '<div class="first"><b>最初の一手の理由：</b>%s<br>→ %s</div>' % (reason, then)


def calc(rows, cls=''):
    """rows: (式, 注)。式は KaTeX。注は「← 」をつけて緑で右に。"""
    h = ['<table class="calc %s">' % cls]
    for r in rows:
        f = r[0]
        n = r[1] if len(r) > 1 else ''
        h.append('<tr><td class="f">%s</td><td class="n">%s</td></tr>' % (m(f) if f else '', ('← ' + n) if n else ''))
    h.append('</table>')
    return ''.join(h)


def why(s):
    return '<p class="why">なぜ？：%s</p>' % s


def step(n, title, body, fig='', figw=62):
    if fig:
        inner = '<div class="sflex"><div class="stx">%s</div><div class="sfig" style="width:%dmm">%s</div></div>' % (body, figw, fig)
    else:
        inner = body
    return ('<div class="step"><div class="sh"><span class="sn">ステップ%d</span>%s</div><div class="sb">%s</div></div>'
            % (n, title, inner))


def miss(items):
    return '<div class="miss"><div class="mh">間違えやすい！</div>%s</div>' % ''.join('<p>%s</p>' % s for s in items)


def toan(lines, pts=''):
    t = '答案の書き方' + ('（この形で書けば%s点）' % pts if pts else '')
    return '<div class="toan"><div class="th">%s</div><div class="tb">%s</div></div>' % (t, ''.join('<p>%s</p>' % s for s in lines))


def section(title):
    return '<div class="daimon">%s</div>' % title


def problem(parts, pack=False, nocol=False):
    """parts の最初の要素は頭（見出し＋問題＋答え＋型など）、残りはステップなど。
    pack=True は前の問題と同じページに入れてよい（大問1の短い計算）。"""
    cls = 'prob pack' if pack else 'prob'
    if nocol:
        cls += ' nocol'
    h0 = parts[0]
    cut = [h0.find(k) for k in ('<div class="kos"', '<div class="kata"', '<div class="first"') if h0.find(k) > 0]
    if cut and not pack:
        c = min(cut)
        parts = [h0[:c], h0[c:]] + list(parts[1:])
    return '<div class="%s">%s</div>' % (cls, ''.join('<div class="chunk">%s</div>' % p for p in parts))


# はしご算（割り算の逆の形）
def ladder(n, divs):
    rows = []
    cur = n
    for d in divs:
        rows.append('<tr><td class="d">%d</td><td class="v">%d</td></tr>' % (d, cur))
        cur //= d
    rows.append('<tr><td></td><td class="last">%d</td></tr>' % cur)
    return '<table class="ladder">%s</table>' % ''.join(rows)


# ---------- SVG ----------
FONT = "font-family:'BIZ UDPGothic';"


def svg(w, h, body, maxw=None, cls='fig'):
    st = FONT + ('max-width:%dpx;' % maxw if maxw else '')
    return '<svg class="%s" viewBox="0 0 %d %d" xmlns="http://www.w3.org/2000/svg" style="%s">%s</svg>' % (cls, w, h, st, body)


def line(p, q, color='#000', w=1.6, dash=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ''
    return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s stroke-linecap="round"/>' % (p[0], p[1], q[0], q[1], color, w, d)


def poly(pts, fill='none', stroke='#000', w=1.6, op=1, dash=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ''
    return '<polygon points="%s" fill="%s" fill-opacity="%s" stroke="%s" stroke-width="%s"%s stroke-linejoin="round"/>' % (
        ' '.join('%.1f,%.1f' % p for p in pts), fill, op, stroke, w, d)


def pline(pts, stroke='#000', w=1.6, dash=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ''
    return '<polyline points="%s" fill="none" stroke="%s" stroke-width="%s"%s stroke-linejoin="round"/>' % (
        ' '.join('%.1f,%.1f' % p for p in pts), stroke, w, d)


def text(p, s, size=15, color='#000', anchor='middle', weight='normal'):
    return '<text x="%.1f" y="%.1f" font-size="%s" fill="%s" text-anchor="%s" font-weight="%s" dominant-baseline="central">%s</text>' % (
        p[0], p[1], size, color, anchor, weight, s)


def dot(p, r=3.5, color='#000'):
    return '<circle cx="%.1f" cy="%.1f" r="%s" fill="%s"/>' % (p[0], p[1], r, color)


def circle(c, r, stroke='#000', w=1.6, fill='none', dash=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ''
    return '<circle cx="%.1f" cy="%.1f" r="%.1f" stroke="%s" stroke-width="%s" fill="%s"%s/>' % (c[0], c[1], r, stroke, w, fill, d)


def arcpath(c, r, a1, a2, stroke='#000', w=1.5, dash=None):
    """中心c 半径r、角度a1→a2（度、反時計回り＝画面では上向き）"""
    def P(a):
        return (c[0] + r * math.cos(math.radians(a)), c[1] - r * math.sin(math.radians(a)))
    s, e = P(a1), P(a2)
    large = 1 if (a2 - a1) % 360 > 180 else 0
    d = ' stroke-dasharray="%s"' % dash if dash else ''
    return '<path d="M%.1f %.1f A%.1f %.1f 0 %d 0 %.1f %.1f" stroke="%s" stroke-width="%s" fill="none"%s/>' % (
        s[0], s[1], r, r, large, e[0], e[1], stroke, w, d)


def angmark(v, p1, p2, r=20, color='#000', w=1.4, fill='none', label=None, lsize=14, lcolor='#000', ldist=None, at=None):
    a1 = math.atan2(p1[1] - v[1], p1[0] - v[0])
    a2 = math.atan2(p2[1] - v[1], p2[0] - v[0])
    da = (a2 - a1) % (2 * math.pi)
    if da > math.pi:
        a1, a2 = a2, a1
        da = 2 * math.pi - da
    s = (v[0] + r * math.cos(a1), v[1] + r * math.sin(a1))
    e = (v[0] + r * math.cos(a2), v[1] + r * math.sin(a2))
    if fill != 'none':
        d = 'M%.1f %.1f L%.1f %.1f A%d %d 0 0 1 %.1f %.1f Z' % (v[0], v[1], s[0], s[1], r, r, e[0], e[1])
    else:
        d = 'M%.1f %.1f A%d %d 0 0 1 %.1f %.1f' % (s[0], s[1], r, r, e[0], e[1])
    out = '<path d="%s" stroke="%s" stroke-width="%s" fill="%s" fill-opacity="0.45"/>' % (d, color, w, fill)
    if label and at is not None:
        am = a1 + da / 2
        tip = (v[0] + r * 0.75 * math.cos(am), v[1] + r * 0.75 * math.sin(am))
        out += arrow_label(at, tip, label, lsize, lcolor)
    elif label:
        am = a1 + da / 2
        ld = ldist or (r + 13)
        out += text((v[0] + ld * math.cos(am), v[1] + ld * math.sin(am)), label, lsize, lcolor)
    return out


def arrow_label(at, tip, label, lsize=14, color='#000', bg='#fff'):
    """ラベル（角度の数字）を at に枠つきで置き、tip（角の印）まで矢印をひく。改行 \n で複数行"""
    rows = label.split('\n')
    n = max(sum(2 if (ord(ch) > 255 and ch not in '°×÷−') else 1 for ch in r) for r in rows)
    lh = lsize * 1.25
    bw, bh = max(n * lsize * 0.56 + 12, lsize + 8), lh * len(rows) + 8
    dx, dy = tip[0] - at[0], tip[1] - at[1]
    L = math.hypot(dx, dy) or 1
    ux, uy = dx / L, dy / L
    t = min(bw / 2 / abs(ux) if ux else 1e9, bh / 2 / abs(uy) if uy else 1e9)
    st = (at[0] + ux * (t + 2), at[1] + uy * (t + 2))
    hl = 9
    base = (tip[0] - ux * hl, tip[1] - uy * hl)
    nx, ny = -uy, ux
    out = line(st, base, color, 1.6)
    out += '<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="%s"/>' % (
        tip[0], tip[1], base[0] + nx * 4.5, base[1] + ny * 4.5, base[0] - nx * 4.5, base[1] - ny * 4.5, color)
    out += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="4" fill="%s" stroke="%s" stroke-width="1.4"/>' % (
        at[0] - bw / 2, at[1] - bh / 2, bw, bh, bg, color)
    for i, r in enumerate(rows):
        y = at[1] - lh * (len(rows) - 1) / 2 + lh * i
        out += text((at[0], y), r, lsize if i == 0 else lsize * 0.9, color, 'middle', 'bold')
    return out


def polar(c, rho, deg):
    """c から角度 deg（数学の向き、反時計回り）・距離 rho の点"""
    return (c[0] + rho * math.cos(math.radians(deg)), c[1] - rho * math.sin(math.radians(deg)))


def tick(p, q, n=1, color='#000', size=6):
    """辺pqの中点に等しい印（n本）"""
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    out = ''
    for k in range(n):
        off = (k - (n - 1) / 2) * 4
        cx, cy = mx + ux * off, my + uy * off
        out += line((cx - nx * size, cy - ny * size), (cx + nx * size, cy + ny * size), color, 1.6)
    return out


def rightmark(v, p1, p2, s=9, color='#000'):
    def u(p):
        dx, dy = p[0] - v[0], p[1] - v[1]
        L = math.hypot(dx, dy)
        return dx / L, dy / L
    a, b = u(p1), u(p2)
    q1 = (v[0] + a[0] * s, v[1] + a[1] * s)
    q3 = (v[0] + b[0] * s, v[1] + b[1] * s)
    q2 = (q1[0] + b[0] * s, q1[1] + b[1] * s)
    return pline([q1, q2, q3], color, 1.2)


def lerp(p, q, t):
    return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)


# ---------- 追加（12/6 修正） ----------
def koushiki(title, body, fig='', figw=48):
    """覚えておく公式（図つき）"""
    if fig:
        inner = '<div class="sflex"><div class="stx">%s</div><div class="sfig" style="width:%dmm">%s</div></div>' % (body, figw, fig)
    else:
        inner = body
    return '<div class="kos"><div class="ksh">覚えよう（公式）　%s</div><div class="ksb">%s</div></div>' % (title, inner)


def hissan(rows, cols=4):
    """筆算（手書き風の縦の計算）。
    rows: dict(lab=左の説明, t=[項...], line=True で上に線, mul=True で ×3 などの小さい行, op='+)' など)
    t は KaTeX の項。'' は空らん。"""
    h = ['<table class="hs">']
    for r in rows:
        cls = []
        if r.get('line'):
            cls.append('ln')
        if r.get('mul'):
            cls.append('mul')
        tds = ''.join('<td class="t">%s</td>' % (m(x) if x else '') for x in r['t'])
        h.append('<tr class="%s"><td class="lab">%s</td><td class="op">%s</td>%s<td class="nt">%s</td></tr>' % (
            ' '.join(cls), r.get('lab', ''), m(r['op']) if r.get('op') else '', tds, r.get('n', '')))
    h.append('</table>')
    return ''.join(h)


def sfrac(p, num, den, size=14, color='#000', pre='', post='', weight='bold'):
    """SVG の中に縦の分数を書く（/ を使わない）"""
    x, y = p
    w = max(len(str(num)), len(str(den))) * size * 0.62 + 4
    s = ''
    if pre:
        s += text((x - w / 2 - 2, y), pre, size, color, 'end', weight)
    s += text((x, y - size * 0.62), str(num), size * 0.9, color, 'middle', weight)
    s += line((x - w / 2, y), (x + w / 2, y), color, 1.3)
    s += text((x, y + size * 0.66), str(den), size * 0.9, color, 'middle', weight)
    if post:
        s += text((x + w / 2 + 2, y), post, size, color, 'start', weight)
    return s


def bigfig(fig, w=105):
    """図を本文の下に大きく置く"""
    return '<div class="bigfig" style="width:%dmm;margin:1mm auto 0">%s</div>' % (w, fig)


# ---------- √ の素因数分解（ひろの指示 2026-12-06：同じ数 2 つを赤い○でくくり、1 つが外へ） ----------
def _pairs(n):
    outs, rows, r, p = [], [], n, 2
    while p * p <= r:
        while r % (p * p) == 0:
            rows += [p, p]
            outs.append(p)
            r //= p * p
        p += 1
    return rows, outs, r


def rladder(n, eq=True, note=True):
    rows, outs, r = _pairs(n)
    rh, top = 32, 8
    s = ''
    cur = n
    for i, p in enumerate(rows):
        y = top + i * rh
        s += text((58, y + rh / 2), str(p), 20, BLU, 'middle', 'bold')
        s += line((72, y + 2), (72, y + rh), '#000', 2) + line((72, y + rh), (150, y + rh), '#000', 2)
        s += text((110, y + rh / 2), str(cur), 20, '#000')
        cur //= p
        if i % 2 == 0:
            cy = y + rh
            s += '<ellipse cx="58" cy="%.1f" rx="14" ry="%.1f" fill="none" stroke="%s" stroke-width="2.2"/>' % (cy, rh - 2, RED)
            s += text((18, cy), str(p), 20, RED, 'middle', 'bold') + text((34, cy), '←', 12, RED, 'middle', 'bold')
    yb = top + len(rows) * rh + rh / 2
    s += text((110, yb), str(cur), 20, '#000', 'middle', 'bold')
    H = int(yb + 18)
    fig = '<div style="width:%dmm;flex:none">%s</div>' % (max(26, int(160 * 0.19)), svg(160, H, s))
    body = fig
    if eq:
        prod = 1
        for o in outs:
            prod *= o
        mid = r'\times'.join(str(o) for o in outs)
        rt = (r'\sqrt{%d}' % r) if r > 1 else ''
        if len(outs) == 1:
            ex = r'\sqrt{%d}=%s%s' % (n, outs[0], rt)
        else:
            res = '%d%s' % (prod, rt)
            ex = r'\sqrt{%d}=%s%s=%s' % (n, mid, rt, res)
        body += '<div style="font-size:14pt">\\(%s\\)</div>' % ex
    out = '<div style="display:flex;gap:5mm;align-items:center;margin:1mm 0">%s</div>' % body
    if note:
        out += '<p style="color:%s;margin:0.5mm 0">同じ数 2 つを○でくくると、1 つが √ の外に出る（左の赤い数）</p>' % GRN
    if not eq:
        return '<div class="rlad" style="width:36mm;flex:none">%s</div>' % out
    return '<div class="rlad">%s</div>' % out


def dim(p, q, label, off=16, color='#333', size=14, lcolor=None, weight='bold', side=1, ext=True, lpos=None, away=None, toward=None):
    """寸法線：p から q までの長さを、辺から off だけはなれた点線（両はしに短い線）で示し、まん中に label。
    side=1 / -1 で辺のどちら側に置くかを決める（p→q の向きの左が 1）。"""
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy) or 1
    ux, uy = dx / L, dy / L
    nx, ny = uy * side, -ux * side
    if away is not None:   # away の点から遠ざかる側に置く
        mx, my = (p[0] + q[0]) / 2 - away[0], (p[1] + q[1]) / 2 - away[1]
        if mx * nx + my * ny < 0:
            nx, ny = -nx, -ny
    if toward is not None and (toward[0] * nx + toward[1] * ny) < 0:   # ラベルを置いていた向きの側に
        nx, ny = -nx, -ny
    P = (p[0] + nx * off, p[1] + ny * off)
    Q = (q[0] + nx * off, q[1] + ny * off)
    s = ''
    if ext and off > 4:
        s += line((p[0] + nx * 3, p[1] + ny * 3), (P[0] + nx * 4, P[1] + ny * 4), color, 0.9)
        s += line((q[0] + nx * 3, q[1] + ny * 3), (Q[0] + nx * 4, Q[1] + ny * 4), color, 0.9)
    s += line(P, Q, color, 1.3, '4,3')
    for E in (P, Q):
        s += line((E[0] - nx * 5, E[1] - ny * 5), (E[0] + nx * 5, E[1] + ny * 5), color, 1.4)
    t = 0.5 if lpos is None else lpos
    M = (P[0] + (Q[0] - P[0]) * t, P[1] + (Q[1] - P[1]) * t)
    w = len(str(label)) * size * 0.62 + 6
    if abs(ux) > 0.05 and abs(uy) > 0.05:   # ななめの辺：ラベルは点線の外側へ
        lo = abs(nx) * w / 2 + abs(ny) * (size / 2 + 2) + 2
        M = (M[0] + nx * lo, M[1] + ny * lo)
    h = size + 4
    if label != '':
        s += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="3" fill="#fff" fill-opacity="0.92"/>' % (M[0] - w / 2, M[1] - h / 2, w, h)
        s += text(M, label, size, lcolor or color, 'middle', weight)
    return s


def cen(*pts):
    return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))
