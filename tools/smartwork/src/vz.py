"""中1スマートワーク やさしい解説：計算の「わけ」を目で見せる図の部品。
円の分け図（pie）・テープ図（tape）・てんびん（bal）・絵の式（oprow）・マス目（gridrect）・
長方形の半分（halfrect）・板を積む（layers / cyl_layers）・柱の中の錐（pyr_in / cone_in）・
人数の点（dots）・帯（stackbar）・100マス（grid100）・数直線（numline）・ならす（levelbars）ほか。"""
import math, re
from fractions import Fraction as Fr
from d1 import *
from lib import T

LB = '#5B9BD5'
def _w(s, size): return sum(size if ord(ch) > 0x2fff else size * .58 for ch in str(s))
def stx(x, y, s, size=12, c=INK, a='middle', b=False, bg=False):
    """SVG の文字。{{a|b}} は縦の分数になる"""
    seg = []; tot = 0; fs = size * .84
    for p in re.split(r'(\{\{.*?\|.*?\}\})', str(s)):
        if not p: continue
        m = re.match(r'\{\{(.*?)\|(.*?)\}\}', p)
        w = max(_w(m[1], fs), _w(m[2], fs)) + 4 if m else _w(p, size)
        seg.append((m[1], m[2], w) if m else (p, None, w)); tot += w
    x0 = x - tot / 2 if a == 'middle' else (x - tot if a == 'end' else x); o = ''; fr_ = any(d is not None for _, d, _ in seg)
    if bg:
        hh = size * (2.3 if fr_ else 1.24); o += f'<rect x="{x0 - 2:.1f}" y="{y - hh / 2:.1f}" width="{tot + 4:.1f}" height="{hh:.1f}" fill="#fff" fill-opacity=".92"/>'
    fw = ' font-weight="bold"' if b else ''
    for t, d, w in seg:
        cx = x0 + w / 2
        if d is None: o += f'<text x="{cx:.1f}" y="{y:.1f}" font-size="{size}" fill="{c}" text-anchor="middle" dominant-baseline="central"{fw}>{t}</text>'
        else:
            o += f'<text x="{cx:.1f}" y="{y - size * .56:.1f}" font-size="{fs:.1f}" fill="{c}" text-anchor="middle" dominant-baseline="central"{fw}>{t}</text>'
            o += f'<line x1="{x0 + 1:.1f}" y1="{y:.1f}" x2="{x0 + w - 1:.1f}" y2="{y:.1f}" stroke="{c}" stroke-width="1.1"/>'
            o += f'<text x="{cx:.1f}" y="{y + size * .6:.1f}" font-size="{fs:.1f}" fill="{c}" text-anchor="middle" dominant-baseline="central"{fw}>{d}</text>'
        x0 += w
    return o
def rc(x, y, w, h, fill='#fff', c='#444', sw=1.1, op=1, rx=0, dash=None):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" fill-opacity="{op}" stroke="{c}" stroke-width="{sw}"{f" stroke-dasharray=\"{dash}\"" if dash else ""}/>'
def brace(x1, x2, y, label, c=NAV, size=11, up=True, t=4):
    """はばを示す線（両はしに短い線）と、その名前"""
    o = ln((x1, y), (x2, y), c, 1.2) + ln((x1, y - t), (x1, y + t), c, 1.2) + ln((x2, y - t), (x2, y + t), c, 1.2)
    w = _w(re.sub(r'\{\{(.*?)\|(.*?)\}\}', r'\1', label), size); cx = (x1 + x2) / 2
    return o + stx(cx, y, label, size, c, b=True, bg=True)

# ---------------- 円・おうぎ形
def pie(a, t0=0, R=46, each=None, num=True, col=FY, pad=16, deg=True):
    """円を等しく分けて、中心角 a° のぶんに色をつける（360°のうちの何こ分かが見える）"""
    f = Fr(a, 360); n, k = f.denominator, f.numerator; c = (0, 0); o = ''
    if 2 <= n <= 12:
        for i in range(n):
            s0 = t0 + i * 360 / n; on = i < k
            o += arc(c, R, s0, s0 + 360 / n, '#8A97A5', 1, fill=col if on else '#fff', sector=True)
            p = pol(c, R * (.64 if n > 2 else .5), s0 + 180 / n)
            if each and on: o += stx(p[0], p[1], each, 9.5 if n > 8 else 11.5, RED, b=True)
            elif num and not each: o += tx(p[0], p[1], i + 1, 9.5 if n > 8 else 11.5, RED if on else '#9AA6B2', b=on)
    else: o += ci(c, R, '#8A97A5', 1, '#fff') + arc(c, R, t0, t0 + a, '#8A97A5', 1, fill=col, sector=True)
    o += ci(c, R, INK, 1.4) + arc(c, R, t0, t0 + a, RED, 2.4, sector=True)
    if deg: p = pol(c, R + 13, t0 + a / 2); o += tx(p[0], p[1], f'{a}°', 11, RED, b=True, bg=True)
    return fit(o, [(-R, -R), (R, R)], pad + (8 if deg else 0))
def circL(r, R=42, unit='cm', d=None):
    """円周＝直径×π：円のふちを赤、直径を青"""
    c = (0, 0); o = ci(c, R, RED, 3.2) + ln((-R, 0), (R, 0), BLU, 2) + dt(c)
    o += tx(0, -10, f'直径 {d or 2 * r}{unit}', 11 if R >= 34 else 9.5, BLU, b=True, bg=True) + (tx(R / 2, 10, f'半径 {r}{unit}', 9.5, NAV, bg=True) if R >= 34 else '')
    o += tx(0, -R - 11, '円周（まわり1周）', 11, RED, b=True)
    return fit(o, [(-max(R, 50), -R - 16), (max(R, 50), R)], 12)
def circS(r, R=42, unit='cm', val=None):
    """円の面積＝半径×半径×π：半径×半径の正方形を重ねる"""
    c = (0, 0); o = ci(c, R, INK, 1.5, FB, op=.75) + pg([(0, 0), (R, 0), (R, -R), (0, -R)], FY, ORG, 1.5, op=.8)
    o += ln(c, (R, 0), NAV, 2) + ln(c, (0, -R), NAV, 2) + dt(c) + tx(R / 2, 10, f'{r}{unit}', 10.5, NAV, b=True, bg=True) + tx(-13, -R / 2, f'{r}{unit}', 10.5, NAV, b=True, bg=True)
    o += tx(R / 2, -R / 2, f'{r}×{r}', 11, ORG, b=True)
    if val: o += stx(-R * .45, R * .45, val, 11.5, RED, b=True)
    return fit(o, [(-R, -R), (R, R)], 12)
def arcon(a, t0=0, R=42, sector=False, lab=None, col=RED, whole=None):
    """点線の円の上に、弧（またはおうぎ形）だけ色をつける"""
    c = (0, 0); o = ci(c, R, GRY, 1.2, dash='4 3')
    if sector: o += arc(c, R, t0, t0 + a, INK, 1.2, fill=FY, sector=True, op=.9)
    else: o += ln(c, pol(c, R, t0), GRY, 1) + ln(c, pol(c, R, t0 + a), GRY, 1)
    o += arc(c, R, t0, t0 + a, col, 3.4) + dt(c, INK, 2)
    if lab: p = pol(c, R + 15, t0 + a / 2); o += stx(p[0], p[1], lab, 11, col, b=True, bg=True)
    if whole: o += stx(0, R + 11, whole, 10.5, NAV, b=True)
    return fit(o, [(-R, -R), (R, R)], 26 if lab else 12)
def tape(n, k, whole, part, wl='', pl='', W=216, each=None, col=FY, h=20):
    """テープ図：全体を n こに等しく分けた k こ分"""
    cw = W / n; y = 30; o = ''
    for i in range(n):
        o += rc(i * cw, y, cw, h, col if i < k else '#fff')
        fr_ = '{{' in each if each else False
        if each and cw > _w(re.sub(r'\{\{(.*?)\|.*?\}\}', r'\1', each), 10) + (9 if fr_ else 2) and (i < k or not fr_ or n <= 4): o += stx(i * cw + cw / 2, y + h / 2, each, 9 if fr_ else 10, RED if i < k else '#8A97A5', b=i < k)
    o += brace(0, W, y - 13, f'{wl}{whole}', NAV, 11.5)
    lab = f'{pl}{part}'; lw = _w(re.sub(r'\{\{(.*?)\|.*?\}\}', r'\1', lab), 12) + 6; x2 = k * cw
    o += ln((0, y + h + 6), (x2, y + h + 6), RED, 1.6) + ln((0, y + h + 2), (0, y + h + 10), RED, 1.6) + ln((x2, y + h + 2), (x2, y + h + 10), RED, 1.6)
    o += stx(max(x2 / 2, lw / 2), y + h + 22, lab, 12, RED, b=True)
    return fit(o, [(0, 2), (W, y + h + 34)], 8)
def vs(*figs, gap=4): return f'<div style="display:flex;flex-direction:column;align-items:center;gap:{gap}px">' + ''.join(figs) + '</div>'
def hs(*figs, gap=10): return f'<div style="display:flex;align-items:center;justify-content:center;gap:{gap}px">' + ''.join(figs) + '</div>'
def cap(f, t, c=NAV): return f'<div style="text-align:center;font-size:12.5px;line-height:1.35;color:{c};font-weight:bold">{f}<div>{T(t)}</div></div>'

# ---------------- 絵の式（絵 ＋ 絵 ＝ 絵）・てんびん
def oprow(*items, wide=None):
    """items：(図, 下の文字) と、間に入れる記号の文字列を交互に"""
    o = ''
    for it in items:
        o += f'<b>{T(it)}</b>' if isinstance(it, str) else f'<div>{it[0]}<div class="v">{T(str(it[1]))}</div></div>'
    return f'<div class="opr"{" data-wide=1" if wide else ""}>{o}</div>'
def bal(l, r): return f'<div class="bal"><div>{T(l)}</div><div>{T(r)}</div></div>'
def balstep(l1, r1, op, l2, r2):
    """てんびん：両方に同じことをしても、つり合ったまま"""
    return f'<div class="bals">{bal(l1, r1)}<div class="balop">▼ {T(op)} ▼</div>{bal(l2, r2)}</div>'
def chip(t, c=FY, bc='#C07000'): return f'<span style="display:inline-block;background:{c};border:1.3px solid {bc};border-radius:5px;padding:0 7px;font-weight:bold">{T(t)}</span>'

# ---------------- 面積のわけ
def gridrect(w, h, lw, lh, u=None, col=FY, val=None, size=11):
    """たて h・横 w の長方形を 1cm のマスに分ける（マスの数＝面積）"""
    u = u or min(18, 150 / w, 110 / h); o = rc(0, 0, w * u, h * u, col, INK, 1.6, .85)
    if w <= 16 and h <= 16 and w == int(w) and h == int(h):
        o += ''.join(ln((i * u, 0), (i * u, h * u), '#B58A00', .7) for i in range(1, int(w))) + ''.join(ln((0, j * u), (w * u, j * u), '#B58A00', .7) for j in range(1, int(h)))
    o += dim((0, h * u), (w * u, h * u), lw, 12, size=size) + dim((0, 0), (0, h * u), lh, 14, size=size)
    if val: o += stx(w * u / 2, h * u / 2, val, 13, RED, b=True, bg=True)
    return fit(o, [(-30, 0), (w * u, h * u + 18)], 8)
def halfrect(b, h, lb, lh, kind='right', u=None, val=None, size=11):
    """三角形＝長方形の半分。kind 'right' 直角三角形／'iso' 二等辺三角形"""
    u = u or min(18, 150 / b, 105 / h); W, H = b * u, h * u; o = rc(0, 0, W, H, '#F1F4F7', GRY, 1.1, 1, dash='4 3')
    if kind == 'right': P = [(0, H), (W, H), (0, 0)]; o += pg(P, FY, INK, 1.7, op=.9) + rm((0, H), (9, H), (0, H - 9), 7)
    else: P = [(0, H), (W, H), (W / 2, 0)]; o += pg(P, FY, INK, 1.7, op=.9) + ln((W / 2, 0), (W / 2, H), NAV, 1.1, '3 2') + rm((W / 2, H), (W / 2 + 9, H), (W / 2, H - 9), 6)
    o += dim((0, H), (W, H), lb, 12, size=size) + (dim((0, 0), (0, H), lh, 14, size=size) if kind == 'right' else tx(W / 2 + 4, H * .42, lh, size, NAV, a='start', b=True, bg=False))
    o += tx(W * (.72 if kind == 'right' else .86), H * (.24 if kind == 'right' else .16), '半分', 10.5, '#6B7785', b=True)
    if val: o += stx(W * (.3 if kind == 'right' else .5), H * (.68 if kind == 'right' else .84), val, 12.5, RED, b=True)
    return fit(o, [(-30, 0), (W, H + 18)], 8)
def rectS(w, h, lw, lh, val, u=None, col=FB, size=11, W=None):
    """長方形と、その中に面積"""
    u = u or min(16, 170 / w, 100 / h); o = rc(0, 0, w * u, h * u, col, INK, 1.6, .8)
    o += dim((0, h * u), (w * u, h * u), lw, 12, size=size) + dim((0, 0), (0, h * u), lh, 14, size=size) + stx(w * u / 2, h * u / 2, val, 13, RED, b=True, bg=True)
    return fit(o, [(-30, 0), (w * u, h * u + 18)], 8)

# ---------------- 体積のわけ：底面の板を積む
def _front(sol, faces):
    V3 = sol.V3; n_ = len(V3); c = [sum(v[i] for v in V3.values()) / n_ for i in range(3)]; view = (-sol.kx, 1, -sol.ky); out = []
    for f in faces:
        p = [V3[x] for x in f]; a = [p[1][i] - p[0][i] for i in range(3)]; b = [p[2][i] - p[0][i] for i in range(3)]
        n = [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; fc = [sum(q[i] for q in p) / len(p) for i in range(3)]
        if sum(n[i] * (fc[i] - c[i]) for i in range(3)) < 0: n = [-x for x in n]
        if sum(n[i] * view[i] for i in range(3)) < -1e-9: out.append(f)
    return out
def layers(base, h, n, top_lab, h_lab, sc=38, z=1.0, hoff=13):
    """角柱を、厚さ1の板 n まいに分けて見せる（底面積×高さ のわけ）。いちばん下の板に色"""
    m = len(base); tn = 'ABCDEFG'[:m]; bn = 'PQRSTUV'[:m]; V = prism(base, h, tn, bn); Fs = pfaces(tn, bn)
    def parts(s):
        o = ''; fr_ = [f for f in _front(s, Fs) if f not in (tn, bn)]
        for f in fr_:      # いちばん下の板（オレンジ）
            i = tn.index(f[0]); j = tn.index(f[1]); o += pg([s.P((*base[i], 0)), s.P((*base[j], 0)), s.P((*base[j], h / n)), s.P((*base[i], h / n))], FO, 'none', 0, op=.95)
        for f in fr_:
            i = tn.index(f[0]); j = tn.index(f[1])
            for k in range(1, n): zz = h * k / n; o += ln(s.P((*base[i], zz)), s.P((*base[j], zz)), LB, 1)
            o += ln(s.P((*base[i], 0)), s.P((*base[i], h)), INK, 1.6) + ln(s.P((*base[j], 0)), s.P((*base[j], h)), INK, 1.6) + ln(s.P((*base[i], 0)), s.P((*base[j], 0)), INK, 1.6)
        ty = min(s.P(t)[1] for t in tn); cx = sum(s.P(t)[0] for t in tn) / m; cy = sum(s.P(t)[1] for t in tn) / m
        o += ln((cx, cy), (cx, ty - 9), RED, 1) + dt((cx, cy), RED, 2) + stx(cx, ty - 17, '底面積 ' + top_lab, 11, RED, b=True)
        i = max(range(m), key=lambda i: s.P(bn[i])[0]); o += dim(s.P(bn[i]), s.P(tn[i]), h_lab, hoff, size=10.5)
        return o
    return solid(V, Fs, sc, fills={tn: FY}, parts=parts, z=z, grow=(26, 26, 44, 0))
def cyl_layers(n, top_lab, h_lab, r=40, h=72, z=1.0):
    ry = r * .3; slab = f'<path d="M{-r},{-h / n} L{-r},0 A{r},{ry} 0 0,0 {r},0 L{r},{-h / n} A{r},{ry} 0 0,1 {-r},{-h / n} Z" fill="{FO}" stroke="none"/>'
    ex = lambda c0, c1: slab + ''.join(ell((0, -h * k / n), r, ry, LB, 1, half='f') for k in range(1, n)) + ell(c0, r, ry, half='f') + ln((-r, -h), (-r, 0)) + ln((r, -h), (r, 0)) + ln((0, -h), (0, -h - ry - 9), RED, 1) + dt((0, -h), RED, 2) + stx(0, -h - ry - 17, '底面積 ' + top_lab, 11, RED, b=True) + dim((r, 0), (r, -h), h_lab, 13, size=10.5)
    return cyl(r, h, fill=FB, top=FY, extra=ex, z=z, pad=34)
def pyr_in(base, apex, sc=30, z=1.0, parts=lambda s: '', fill=FO):
    """同じ底面・同じ高さの柱（点線）の中に入った角錐"""
    m = len(base); bn = 'ABCDEFG'[:m]; tn = 'abcdefg'[:m]; Vp, Fs = pyr(base, apex, bn); h = apex[2]
    Va = dict(Vp); Va.update({t: (x, y, h) for (x, y), t in zip(base, tn)}); s = Sol(Va, sc); sp = Sol(Vp, sc); vis, hid = hull_edges(sp, Fs)
    o = ''.join(ln(s.P(tn[i]), s.P(tn[(i + 1) % m]), GRY, 1.1, '3 3') + ln(s.P(tn[i]), s.P(bn[i]), GRY, 1.1, '3 3') for i in range(m))
    o += ''.join(s.F(f, fill, .45) for f in _front(sp, Fs) if f != bn) + s.Hd(hid) + s.E(vis) + parts(s)
    return s.svg(o, z=z)
def cone_in(r=36, h=60, z=1.0, fill=FO):
    ry = r * .3; g = ell((0, -h), r, ry, GRY, 1.1, '3 3') + ln((-r, -h), (-r, 0), GRY, 1.1, '3 3') + ln((r, -h), (r, 0), GRY, 1.1, '3 3')
    return cone(r, h, fill=fill, parts=g, z=z, pad=22)
def cubefig(r, lab, sc=None, grid=True, z=1.0):
    """1辺 r の立方体（r が小さいときは 1cm の立方体に分ける）"""
    e = 1.55; s = Sol(box3(e, e, e), 34, .4, .42); o = s.F('ABCD', FY, .8) + s.F('ABFE', FY, .55) + s.F('BCGF', FY, .7)
    if grid and r <= 6:
        for k in range(1, r):
            t = e * k / r
            o += ln(s.P((t, 0, 0)), s.P((t, 0, e)), '#B58A00', .7) + ln(s.P((0, 0, t)), s.P((e, 0, t)), '#B58A00', .7)
            o += ln(s.P((t, 0, e)), s.P((t, e, e)), '#B58A00', .7) + ln(s.P((0, t, e)), s.P((e, t, e)), '#B58A00', .7)
            o += ln(s.P((e, t, 0)), s.P((e, t, e)), '#B58A00', .7) + ln(s.P((e, 0, t)), s.P((e, e, t)), '#B58A00', .7)
    o += s.Hd(BOXH) + s.E(BOXE) + (s.D('E', 'F', lab, 11) + s.D('F', 'G', lab, 11) + dim(s.P('E'), s.P('A'), lab, -12) if lab else '')
    return s.svg(o, z=z, grow=(16, 0, 14, 12) if lab else (0, 0, 0, 0))
def circ4(val, R=17):
    """同じ円が4つ"""
    o = ''
    for i in range(4):
        c = ((i % 2) * (2 * R + 6), (i // 2) * (2 * R + 6)); o += ci(c, R, INK, 1.3, FY, op=.9) + stx(c[0], c[1], val, 10, RED, b=True)
    return fit(o, [(-R, -R), (3 * R + 6, 3 * R + 6)], 4)

# ---------------- データ
def dots(n, k, cols=10, r=7, col=FY, k2=0, col2=FB):
    """n 人を点でならべ、はじめの k 人に色（k2＝次の色つき）"""
    g = r * 2 + 3; o = ''
    for i in range(n):
        c = ((i % cols) * g, (i // cols) * g); on = i < k; on2 = k <= i < k + k2
        o += ci(c, r, RED if on else (BLU if on2 else '#9AA6B2'), 1.3 if on or on2 else 1, col if on else (col2 if on2 else '#fff'))
    return fit(o, [(-r, -r), ((min(n, cols) - 1) * g + r, ((n - 1) // cols) * g + r)], 6)
def stackbar(segs, W=236, total=None, h=24, under=None, size=11):
    """帯グラフ：segs＝[(中の文字, 大きさ, 色)]。total＝上に書く全体、under＝[(はじめ, おわり, 文字)] 下のはば"""
    tot = sum(s[1] for s in segs); x = 0; y = 30 if total else 4; o = ''; xs = [0]
    for t, v, c in segs:
        w = W * v / tot; o += rc(x, y, w, h, c or '#fff')
        if t and w > _w(t, size) + 1: o += stx(x + w / 2, y + h / 2, t, size, RED if c in (FY, FO) else INK, b=c in (FY, FO))
        x += w; xs.append(x)
    if total: o += brace(0, W, y - 13, total, NAV, 11.5)
    yy = y + h
    for a, b, t in under or []:
        x1, x2 = xs[a], xs[b]; o += ln((x1, yy + 6), (x2, yy + 6), RED, 1.6) + ln((x1, yy + 2), (x1, yy + 10), RED, 1.6) + ln((x2, yy + 2), (x2, yy + 10), RED, 1.6)
        lw = _w(t, 12) + 4; o += stx(min(max((x1 + x2) / 2, lw / 2), W - lw / 2), yy + 20, t, 12, RED, b=True)
    return fit(o, [(0, 0), (W, yy + (30 if under else 4))], 8)
def grid100(k, u=9, col=FY):
    """100マスのうち k マスに色（%）"""
    o = ''
    for i in range(100):
        x, y = (i // 10) * u, (i % 10) * u; o += rc(x, y, u, u, col if i < k else '#fff', '#9AA6B2', .7)
    o += rc(0, 0, 10 * u, 10 * u, 'none', INK, 1.4)
    return fit(o, [(0, 0), (10 * u, 10 * u)], 6)
def numline(lo, hi, step, marks=(), W=224, sub=None, fmt=lambda v: f'{v:g}', span=None, size=10.5):
    """数直線。marks＝[(値, 文字, 色)]（上に▼）。span＝(a, b, 文字) 下に、はば"""
    X = lambda v: (v - lo) / (hi - lo) * W; y = 34; o = ln((-8, y), (W + 8, y), INK, 1.5)
    if sub:
        v = lo
        while v <= hi + 1e-9: o += ln((X(v), y - 3), (X(v), y + 3), '#8A97A5', .9); v += sub
    v = lo
    while v <= hi + 1e-9: o += ln((X(v), y - 6), (X(v), y + 6), INK, 1.3) + tx(X(v), y + 15, fmt(v), size); v += step
    for v, t, c in marks:
        x = X(v); o += pg([(x, y - 3), (x - 5, y - 13), (x + 5, y - 13)], c, c, .5) + dt((x, y), c, 3.2) + tx(x, y - 22, t, 11, c, b=True, bg=True)
    if span:
        a, b, t = span; o += ln((X(a), y + 26), (X(b), y + 26), RED, 1.6) + ln((X(a), y + 22), (X(a), y + 30), RED, 1.6) + ln((X(b), y + 22), (X(b), y + 30), RED, 1.6) + tx((X(a) + X(b)) / 2, y + 38, t, 11, RED, b=True)
    mw = [(X(v) - _w(t, 11) / 2, X(v) + _w(t, 11) / 2) for v, t, c in marks if t]      # 端の▼の文字が切れないように
    return fit(o, [(min([-10] + [a for a, _ in mw]), 2), (max([W + 10] + [b for _, b in mw]), y + (46 if span else 24))], 8)
def blocks(val, n, total=None, col=FY, w=None, unit=''):
    """同じ値の箱が n こ（値×こ数 のわけ）"""
    w = w or max(24, _w(val, 11) + 8); cols = min(n, 6 if w > 30 else 8); g = w + 3; o = ''
    for i in range(n): o += rc((i % cols) * g, (i // cols) * 23, w, 20, col, '#B58A00', 1.1, rx=3) + tx((i % cols) * g + w / 2, (i // cols) * 23 + 10, val, 11, INK, b=True)
    H = ((n - 1) // cols + 1) * 23
    if total: o += tx(cols * g / 2, H + 10, total, 12, RED, b=True)
    return fit(o, [(0, 0), (cols * g - 3, H + (18 if total else -3))], 6)
def share(total, n, each, W=236, show=None, tl='合計 ', el='1人分 '):
    """合計を n こに等しく分ける（平均のわけ）"""
    show = show or min(n, 6); cw = W / show; y = 30; o = ''
    for i in range(show):
        dotted = show < n and i == show - 2
        o += rc(i * cw, y, cw, 22, '#fff' if dotted else FY) + (tx(i * cw + cw / 2, y + 11, '…', 12) if dotted else (tx(i * cw + cw / 2, y + 11, each, 9.5 if cw < 30 else 11, RED, b=True) if cw > _w(each, 9.5) else ''))
    o += brace(0, W, y - 13, f'{tl}{total}', NAV, 11.5) + tx(W / 2, y + 36, f'{n}こに等しく分ける → {el}{each}', 11.5, RED, b=True)
    return fit(o, [(0, 2), (W, y + 46)], 8)
def levelbars(pairs, mean, u=None, unit=''):
    """値ごとの柱（1人1本）を、平均の高さの線でならす"""
    vals = [v for v, f in pairs for _ in range(f)]; n = len(vals); bw = min(18, 264 / n); lo = min(vals) - 2; u = u or 70 / (max(vals) - lo); H = (max(vals) - lo) * u; o = ''
    my = H - (float(mean) - lo) * u
    for i, v in enumerate(vals):
        x = i * bw; top = H - (v - lo) * u
        o += rc(x + 1, top, bw - 2, H - top, FB, '#5B7C99', .9)
        if v > mean: o += rc(x + 1, top, bw - 2, my - top, FO, RED, .9)
        elif v < mean: o += rc(x + 1, my, bw - 2, top - my, '#fff', RED, .9, dash='2 2')
        o += tx(x + bw / 2, H + 9, v, 8.5 if bw < 14 else 10.5)
    o += ln((-6, my), (n * bw + 6, my), RED, 1.8) + tx(n * bw + 10, my, f'平均 {float(mean):g}{unit}', 11, RED, a='start', b=True)
    return fit(o, [(-8, -4), (n * bw + 78, H + 16)], 6)
def propbars(rows, labels=None, W=150, target=None):
    """回数ごとの割合を、同じ長さの帯で見せる。rows＝[(起きた回数, 全体, 割合の文字)]"""
    o = ''; h = 15
    for i, (a, n, t) in enumerate(rows):
        y = i * (h + 7); o += tx(-6, y + h / 2, f'{n}回', 10.5, a='end') + rc(0, y, W, h, '#fff') + rc(0, y, W * a / n, h, FY, '#444') + tx(W + 6, y + h / 2, t, 11, RED, a='start', b=True)
    if target: x = W * target; o += ln((x, -6), (x, len(rows) * (h + 7)), BLU, 1.3, '4 3') + tx(x, -12, f'{target:g}', 10.5, BLU, b=True)
    return fit(o, [(-46, -18 if target else 0), (W + 44, len(rows) * (h + 7) - 7)], 6)
def trend(xs, vals, target, lo, hi, W=200, H=76):
    """回数がふえると、割合が1つの数に近づくようす"""
    X = lambda i: 18 + i * (W - 30) / (len(xs) - 1); Y = lambda v: H - (v - lo) / (hi - lo) * H; o = ln((0, H), (W, H), INK, 1.3) + ln((0, H), (0, -6), INK, 1.3)
    o += ln((0, Y(target)), (W, Y(target)), BLU, 1.3, '4 3') + tx(W + 4, Y(target), f'{target:g}', 11, BLU, a='start', b=True)
    P = [(X(i), Y(v)) for i, v in enumerate(vals)]; o += pg(P, c=RED, w=1.8, close=False) + ''.join(dt(p, RED, 3) for p in P)
    o += ''.join(tx(X(i), H + 10, x, 10) for i, x in enumerate(xs)) + ''.join(tx(p[0], p[1] - 10, f'{v:.3f}', 9.5, RED) for p, v in zip(P, vals)) + tx(W / 2, H + 23, '投げた回数（回）', 10)
    return fit(o, [(-6, -14), (W + 34, H + 30)], 6)
def cumbar(fq, k, labels=None, W=236, unit='人'):
    """累積度数：上の階級から k 番目までを、まとめて数える"""
    segs = [(str(f), f, FY if i <= k else None) for i, f in enumerate(fq)]
    return stackbar(segs, W, under=[(0, k + 1, f'ここまでで {sum(fq[:k + 1])}{unit}')])
def midline(lo, hi, unit=''):
    """階級値＝階級のまん中"""
    m = (lo + hi) / 2
    return numline(lo, hi, hi - lo, [(m, f'まん中 {m:g}{unit}', RED)], W=170, sub=(hi - lo) / 10 if (hi - lo) in (5, 10) else (hi - lo) / 4)

CSS = '''
.opr{display:flex;align-items:center;justify-content:center;gap:7px;flex-wrap:wrap}.opr>div{text-align:center;font-size:12.5px;line-height:1.3}.opr>b{font-size:20px;color:#C07000;font-weight:bold;white-space:nowrap}.opr .v{font-weight:bold;color:#C00000;font-size:13px}
.bal{display:grid;grid-template-columns:1fr 1fr;gap:0 22px;position:relative;padding:0 8px 21px;font-size:14.5px;line-height:1.5;align-items:end}
.bal>div{border:1.6px solid #1F4E79;border-radius:6px;background:#EEF5FC;padding:2px 9px;text-align:center;min-width:64px;font-weight:bold;white-space:nowrap}
.bal:before{content:"";position:absolute;left:2px;right:2px;bottom:14px;height:4px;background:#555;border-radius:2px}
.bal:after{content:"";position:absolute;left:calc(50% - 10px);bottom:0;border:10px solid transparent;border-bottom:14px solid #555;border-top:0}
.bals{display:inline-block}.balop{text-align:center;color:#C07000;font-weight:bold;font-size:12.5px;margin:1px 0 3px}
'''
def chain(items, total, W=228):
    """まがった線も直線も、まっすぐにのばして1本につなぐ。items＝[(文字, 色)]"""
    n = len(items); ww = W / n; y = 26; o = ''
    for i, (t, c) in enumerate(items):
        x = i * ww; o += ln((x + 3, y), (x + ww - 3, y), c, 5.5) + stx(x + ww / 2, y - 15, t, 11, c, b=True)
    o += ln((0, y + 10), (W, y + 10), RED, 1.4) + ln((0, y + 6), (0, y + 14), RED, 1.4) + ln((W, y + 6), (W, y + 14), RED, 1.4) + stx(W / 2, y + 25, total, 12, RED, b=True)
    return fit(o, [(0, 0), (W, y + 36)], 8)
def pynet(a, m, one=None, base=None, u=None):
    """正四角錐の展開図：まん中に正方形、まわりに三角形4つ"""
    u = u or 150 / (a + 2 * m); s = a * u; hh = m * u; o = rc(0, 0, s, s, FY, INK, 1.5, .85 if base else .25)
    for P in ([(0, 0), (s, 0), (s / 2, -hh)], [(s, 0), (s, s), (s + hh, s / 2)], [(0, s), (s, s), (s / 2, s + hh)], [(0, 0), (0, s), (-hh, s / 2)]):
        o += pg(P, FB, INK, 1.5, op=.85)
        if one: o += stx(sum(p[0] for p in P) / 3, sum(p[1] for p in P) / 3, one, 10.5, RED, b=True)
    if base: o += stx(s / 2, s / 2, base, 11.5, RED, b=True)
    return fit(o, [(-hh, -hh), (s + hh, s + hh)], 6)
def tri(b, h, val=None, u=None, col=FB):
    u = u or min(9, 60 / b); P = [(0, h * u), (b * u, h * u), (b * u / 2, 0)]
    return fit(pg(P, col, INK, 1.5, op=.85) + (stx(b * u / 2, h * u * .66, val, 11, RED, b=True) if val else ''), P, 5)
def disc(R=20, val=None, col=FY): return fit(ci((0, 0), R, INK, 1.4, col, op=.9) + (stx(0, 0, val, 10.5, RED, b=True) if val else ''), [(-R, -R), (R, R)], 4)
def sect(a, R=30, val=None, col=FB, t0=None):
    t0 = 90 - a / 2 if t0 is None else t0; c = (0, 0); pts_ = [c] + [pol(c, R, t0 + a * i / 12) for i in range(13)]; m = pol(c, R * .6, t0 + a / 2)
    return fit(arc(c, R, t0, t0 + a, INK, 1.4, fill=col, sector=True, op=.85) + (stx(m[0], m[1], val, 10.5, RED, b=True) if val else ''), pts_, 5)
