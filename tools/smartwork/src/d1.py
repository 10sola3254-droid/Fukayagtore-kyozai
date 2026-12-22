"""中1スマートワーク（Section 64〜102）の図の部品。
平面の図・作図のコマ送り（tools/math_teiki/koma.py を使う）・方眼・立体の見取図・円柱/円錐/球・表・ヒストグラム。"""
import sys, os, math, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../math_teiki'))
import koma as KM
from con import cc, inter, dist, add, sub, mul, norm, ang
import lib
from lib import T, fr, step, two, three, MODE
INK, RED, BLU, GRN, ORG, GRY, NAV = '#222', '#C00000', '#1769AA', '#2E7D32', '#E07000', '#8A97A5', '#1F4E79'
FY, FB, FG, FO, FP = '#FFE9A0', '#CBE3F7', '#D5EDD5', '#FBD9B5', '#EBD9F3'
EZ = lambda: MODE['ez']
def E(x, y=''): return x if MODE['ez'] else y      # やさしい解説だけに入れるもの
def sv(W, H, body, s=1.0):
    return f'<svg class="fig" width="{W * s:.0f}" height="{H * s:.0f}" viewBox="0 0 {W:.0f} {H:.0f}">{body}</svg>'
def tx(x, y, s, size=13, c=INK, a='middle', b=False, bg=False):
    r = ''
    if bg:
        w = sum(size if ord(ch) > 0x2fff else size * .58 for ch in str(s)) + 4
        r = f'<rect x="{x - w / 2:.1f}" y="{y - size * .62:.1f}" width="{w:.1f}" height="{size * 1.24:.1f}" fill="#fff" fill-opacity=".9"/>'
    return r + f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{c}" text-anchor="{a}" dominant-baseline="central"{" font-weight=\"bold\"" if b else ""}>{s}</text>'
def ln(p, q, c=INK, w=1.6, dash=None):
    return f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"{f" stroke-dasharray=\"{dash}\"" if dash else ""}/>'
def pg(pts, fill='none', c=INK, w=1.6, dash=None, op=1, close=True):
    s = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    return f'<{"polygon" if close else "polyline"} points="{s}" fill="{fill}" fill-opacity="{op}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"{f" stroke-dasharray=\"{dash}\"" if dash else ""}/>'
def dt(p, c=INK, r=2.8): return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="{c}"/>'
def ci(p, r, c=INK, w=1.6, fill='none', dash=None, op=1):
    return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r:.1f}" fill="{fill}" fill-opacity="{op}" stroke="{c}" stroke-width="{w}"{f" stroke-dasharray=\"{dash}\"" if dash else ""}/>'
def pol(c, r, a): return (c[0] + r * math.cos(math.radians(a)), c[1] - r * math.sin(math.radians(a)))   # 角度は反時計回り（上が＋）
def arc(c, r, a1, a2, col=INK, w=1.6, dash=None, fill='none', sector=False, op=1):
    """a1 から a2 へ反時計回りの弧。sector=True でおうぎ形"""
    p, q = pol(c, r, a1), pol(c, r, a2); big = 1 if (a2 - a1) % 360 > 180 else 0
    d = f'M{p[0]:.1f},{p[1]:.1f} A{r:.1f},{r:.1f} 0 {big},0 {q[0]:.1f},{q[1]:.1f}'
    if sector: d = f'M{c[0]:.1f},{c[1]:.1f} L{p[0]:.1f},{p[1]:.1f} A{r:.1f},{r:.1f} 0 {big},0 {q[0]:.1f},{q[1]:.1f} Z'
    return f'<path d="{d}" fill="{fill}" fill-opacity="{op}" stroke="{col}" stroke-width="{w}"{f" stroke-dasharray=\"{dash}\"" if dash else ""}/>'
def anga(v, a1, a2, r=16, c=RED, label=None, size=12, fill=None, lr=None):
    s = arc(v, r, a1, a2, c, 1.4, fill=fill or 'none', sector=bool(fill), op=.6 if fill else 1)
    if label is not None:
        m = (a1 + ((a2 - a1) % 360) / 2); p = pol(v, lr or r + 11, m); s += tx(p[0], p[1], label, size, c, b=True)
    return s
def rm(v, p, q, s=8, c=INK):
    a, b = norm(sub(p, v)), norm(sub(q, v)); p1 = add(v, mul(a, s)); p3 = add(v, mul(b, s)); p2 = add(p1, mul(b, s))
    return pg([p1, p2, p3], c=c, w=1.1, close=False)
def nm(p, s, d='n', c=INK, size=14, k=12, b=False):
    D = dict(n=(0, -1), s=(0, 1), e=(1, 0), w=(-1, 0), ne=(.75, -.75), nw=(-.75, -.75), se=(.75, .75), sw=(-.75, .75))
    dx, dy = D[d] if isinstance(d, str) else d
    return tx(p[0] + dx * k, p[1] + dy * k, s, size, c, b=b)
def dim(p, q, label, off=14, c=NAV, size=12):
    """寸法線：辺 p-q の外側に平行な点線（両はしに短い線）、まん中に長さ"""
    u = norm(sub(q, p)); n = (-u[1], u[0]); a = add(p, mul(n, off)); b = add(q, mul(n, off)); s = ln(a, b, c, 1.1, '3 2')
    for e in (a, b): s += ln(add(e, mul(n, -4)), add(e, mul(n, 4)), c, 1.2)
    m = mul(add(a, b), .5); return s + tx(m[0], m[1], label, size, c, b=True, bg=True)
def arrow(p, q, c=ORG, w=2.2, hs=7, dash=None):
    u = norm(sub(q, p)); n = (-u[1], u[0]); b = add(q, mul(u, -hs * 1.5))
    return ln(p, b, c, w, dash) + pg([q, add(b, mul(n, hs * .6)), add(b, mul(n, -hs * .6))], c, c, .5)
def tick(p, q, n=1, c=RED, s=5):
    m = mul(add(p, q), .5); u = norm(sub(q, p)); v = (-u[1], u[0]); o = ''
    for i in range(n):
        z = add(m, mul(u, (i - (n - 1) / 2) * 4)); o += ln(add(z, mul(v, -s)), add(z, mul(v, s)), c, 1.6)
    return o
def bbox(pts, pad=16):
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    return min(xs) - pad, min(ys) - pad, max(xs) - min(xs) + 2 * pad, max(ys) - min(ys) + 2 * pad
def fit(body, pts, pad=18, s=1.0):
    """座標をそのまま使ってかいた図を、点の集まりに合わせて切り出す"""
    x, y, w, h = bbox(pts, pad)
    return f'<svg class="fig" width="{w * s:.0f}" height="{h * s:.0f}" viewBox="{x:.1f} {y:.1f} {w:.1f} {h:.1f}">{body}</svg>'

# ---------------- コマ（1つの手順＝1つの図）。くわしい解説は横にならべ、やさしい解説は1コマずつ大きく
ZF = {'ez': .9, 'n': .78}       # コマの中の図の倍率（やさしい解説／くわしい解説）
def shrink(h, k):
    return re.sub(r'(<svg class="fig" )width="([\d.]+)" height="([\d.]+)"', lambda m: f'{m[1]}width="{float(m[2]) * k:.0f}" height="{float(m[3]) * k:.0f}"', h)
def komas(items, cols=None, start=1):
    """items=[(見出し, 本文, 図)…]"""
    k = ZF['ez' if MODE['ez'] else 'n']
    L = [step(start + i, t, b, shrink(f, k)) for i, (t, b, f) in enumerate(items)]
    if MODE['ez'] or len(L) == 1: return ''.join(L)
    cols = cols or min(len(L), 3); out = ''
    for i in range(0, len(L), cols):
        row = L[i:i + cols]; out += two(*row, g=' '.join(['1fr'] * cols)) if len(row) > 1 or cols > 1 and i == 0 else row[0]
    return out
PAIR = {'on': False}
def kscene(sc, s=None, fin='完成！[[赤い線]]が答え', memo='', ez=.74, nz=.8, cols=None):
    """作図のコマ送り（koma.Scene）。s＝図の倍率"""
    W, H = sc.W, sc.H; z = (ez * .896 / ZF['ez'] if MODE['ez'] else nz / ZF['n']) * (s or 1); it = []      # .896＝1.12／1.25（やさしい解説の図の拡大ぶんをもどす）
    for k, stp in enumerate(sc.steps): it.append((stp['cap'].replace('<b>', '[[').replace('</b>', ']]'), '', sv(W, H, sc.frame(k), z)))
    it.append((fin, memo, sv(W, H, sc.frame(0, True), z)))
    n = len(it)
    if MODE['ez'] and PAIR['on']:      # やさしい解説：作図のコマを2つずつ横にならべる（左 → 右の順）
        z2 = min(.95, 312 / (1.12 * W)) * .896 / ZF['ez']; it = [(t, b, re.sub(r'width="[\d.]+" height="[\d.]+"', f'width="{W * z2:.0f}" height="{H * z2:.0f}"', f, count=1)) for t, b, f in it]
        L = [komas([x], start=i + 1) for i, x in enumerate(it)]
        return ''.join('<div class="kp">' + ''.join(L[i:i + 2]) + '</div>' for i in range(0, n, 2))
    return komas(it, cols or min(n, 3))
S = KM.S
def scene(W, H, base, *steps):
    sc = KM.Scene(W, H, base)
    for st in steps: sc.add(st if isinstance(st, list) else [st])
    return sc

# ---------------- 方眼（左上が (0,0)、右・下が＋）
class Gd:
    def __init__(s, cols, rows, u=17, pad=14): s.c, s.r, s.u, s.pad = cols, rows, u, pad; s.W = cols * u + 2 * pad; s.H = rows * u + 2 * pad
    def P(s, x, y): return (s.pad + x * s.u, s.pad + y * s.u)
    def base(s):
        o = ''.join(ln(s.P(i, 0), s.P(i, s.r), '#B8C7D6', .8) for i in range(s.c + 1))
        return o + ''.join(ln(s.P(0, j), s.P(s.c, j), '#B8C7D6', .8) for j in range(s.r + 1))
    def poly(s, pts, names='', c=INK, fill='none', w=1.8, op=.6, close=True, off=11, d={}):
        P = [s.P(*p) for p in pts]; o = pg(P, fill, c, w, op=op, close=close)
        cx = sum(p[0] for p in P) / len(P); cy = sum(p[1] for p in P) / len(P)
        for p, n in zip(P, names):
            if n == ' ': continue
            v = d.get(n) or norm((p[0] - cx or .01, p[1] - cy)); o += tx(p[0] + v[0] * off, p[1] + v[1] * off, n, 13, c, b=True)
        return o
    def dot(s, p, name='', c=INK, d=(.7, -.7), r=3): q = s.P(*p); return dt(q, c, r) + (tx(q[0] + d[0] * 11, q[1] + d[1] * 11, name, 13, c, b=True) if name else '')
    def seg(s, a, b, c=INK, w=1.8, dash=None): return ln(s.P(*a), s.P(*b), c, w, dash)
    def arw(s, a, b, c=ORG, w=2.2, dash=None): return arrow(s.P(*a), s.P(*b), c, w, dash=dash)
    def cnt(s, a, b, c=ORG):
        """a から b へ、まっすぐ（たて か 横）にマスを数える矢印と数字"""
        n = int(round(abs(b[0] - a[0]) + abs(b[1] - a[1]))); m = s.P((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        hz = a[1] == b[1]
        return s.arw(a, b, c, 2) + tx(m[0] + (0 if hz else 9), m[1] - (9 if hz else 0), n, 12, c, b=True, bg=True)
    def svg(s, *parts, z=1.0): return sv(s.W, s.H, s.base() + ''.join(parts), z)

# ---------------- 立体の見取図（ななめ上から見た図）
class Sol:
    def __init__(s, V, sc=30, kx=.4, ky=.42, pad=22):
        s.sc, s.kx, s.ky = sc, kx, ky; s.V = {k: s._p(v) for k, v in V.items()}; s.V3 = dict(V)
        x, y, w, h = bbox(list(s.V.values()), pad); s.box = [x, y, w, h]
    def _p(s, v): return (v[0] * s.sc + v[1] * s.sc * s.kx, -(v[2] * s.sc + v[1] * s.sc * s.ky))
    def P(s, n): return s.V[n] if isinstance(n, str) else (n if len(n) == 2 else s._p(n))
    def mid(s, a, b, t=.5): p, q = s.P(a), s.P(b); return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)
    def E(s, names, c=INK, w=1.6, dash=None): return ''.join(ln(s.P(e[0]), s.P(e[1]), c, w, dash) for e in names.split())
    def Hd(s, names, c=INK): return s.E(names, c, 1.1, '4 3')
    def F(s, name, fill=FB, op=.6, c='none', w=1.6): return pg([s.P(n) for n in name], fill, c, w, op=op)
    def L(s, names=None, off=12, c=INK, size=14, d={}):
        P = s.V; cx = sum(p[0] for p in P.values()) / len(P); cy = sum(p[1] for p in P.values()) / len(P); o = ''
        for n in (names if names is not None else P):
            p = P[n]; v = d.get(n) or norm((p[0] - cx or .01, p[1] - cy)); o += tx(p[0] + v[0] * off, p[1] + v[1] * off, n, size, c, b=True)
        return o
    def D(s, a, b, label, off=14): return dim(s.P(a), s.P(b), label, off)
    def dot(s, n, name=None, d=(.7, -.7), c=INK): p = s.P(n); return dt(p, c) + (tx(p[0] + d[0] * 12, p[1] + d[1] * 12, name, 14, c, b=True) if name else '')
    def svg(s, *parts, z=1.0, grow=(0, 0, 0, 0)):
        x, y, w, h = s.box; x -= grow[0]; y -= grow[1]; w += grow[0] + grow[2]; h += grow[1] + grow[3]
        return f'<svg class="fig" width="{w * z:.0f}" height="{h * z:.0f}" viewBox="{x:.1f} {y:.1f} {w:.1f} {h:.1f}">{"".join(parts)}</svg>'
def box3(a, b, c, names='ABCDEFGH'):
    """直方体：上の面 ABCD（A 左手前・B 右手前・C 右奥・D 左奥）、下の面 EFGH"""
    A, B, C, D, E_, F, G, H = names
    return {A: (0, 0, c), B: (a, 0, c), C: (a, b, c), D: (0, b, c), E_: (0, 0, 0), F: (a, 0, 0), G: (a, b, 0), H: (0, b, 0)}
BOXE, BOXH = 'AB BC CD DA AE BF CG EF FG', 'DH EH HG'
def cube(sc=64, **k): return Sol(box3(1, 1, 1), sc, **k)
def prism(base, h, top, bot):
    """角柱：base＝底面の点 [(x,y)…]、top/bot＝上・下の面の点の名前"""
    V = {}
    for (x, y), t, b in zip(base, top, bot): V[t] = (x, y, h); V[b] = (x, y, 0)
    return V
def ell(c, rx, ry, col=INK, w=1.6, dash=None, fill='none', op=1, half=None):
    """だ円。half='f' 手前（下）半分、'b' 奥（上）半分"""
    da = f' stroke-dasharray="{dash}"' if dash else ''
    if half:
        sw = 0 if half == 'f' else 1
        return f'<path d="M{c[0] - rx:.1f},{c[1]:.1f} A{rx:.1f},{ry:.1f} 0 0,{sw} {c[0] + rx:.1f},{c[1]:.1f}" fill="none" stroke="{col}" stroke-width="{w}"{da}/>'
    return f'<ellipse cx="{c[0]:.1f}" cy="{c[1]:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{fill}" fill-opacity="{op}" stroke="{col}" stroke-width="{w}"{da}/>'
def cyl(r=34, h=62, k=.3, fill=None, parts='', pad=26, z=1.0, top=None, extra=lambda c0, c1: ''):
    """円柱。c0＝下の中心、c1＝上の中心"""
    c0 = (0, 0); c1 = (0, -h); ry = r * k; o = ''
    if fill: o += f'<path d="M{-r},{-h} L{-r},0 A{r},{ry} 0 0,0 {r},0 L{r},{-h} Z" fill="{fill}" fill-opacity=".6" stroke="none"/>' + ell(c1, r, ry, 'none', 0, fill=top or fill, op=.75)
    o += ell(c1, r, ry) + ln((-r, -h), (-r, 0)) + ln((r, -h), (r, 0)) + ell(c0, r, ry, half='f') + ell(c0, r, ry, w=1.1, dash='4 3', half='b') + extra(c0, c1) + parts
    return fit(o, [(-r, -h - ry), (r, ry)], pad, z)
def cone(r=40, h=70, k=.3, fill=None, parts='', pad=26, z=1.0, extra=lambda c0, ap: ''):
    c0 = (0, 0); ap = (0, -h); ry = r * k; o = ''
    if fill: o += f'<path d="M0,{-h} L{-r},0 A{r},{ry} 0 0,0 {r},0 Z" fill="{fill}" fill-opacity=".6" stroke="none"/>'
    o += ln(ap, (-r, 0)) + ln(ap, (r, 0)) + ell(c0, r, ry, half='f') + ell(c0, r, ry, w=1.1, dash='4 3', half='b') + extra(c0, ap) + parts
    return fit(o, [(-r, -h), (r, ry)], pad, z)
def ball(r=40, fill='#E6EEF7', parts='', pad=20, z=1.0, half=False):
    ry = r * .3; o = ''
    if half:
        o += f'<path d="M{-r},0 A{r},{r} 0 0,1 {r},0 A{r},{ry} 0 0,1 {-r},0 Z" fill="{fill}" stroke="none"/>' + f'<path d="M{-r},0 A{r},{r} 0 0,1 {r},0" fill="none" stroke="{INK}" stroke-width="1.6"/>'
        o += ell((0, 0), r, ry, half='f') + ell((0, 0), r, ry, w=1.1, dash='4 3', half='b') + parts
        return fit(o, [(-r, -r), (r, ry)], pad, z)
    o += ci((0, 0), r, fill=fill) + ell((0, 0), r, ry, w=1.1, half='f') + ell((0, 0), r, ry, w=1.1, dash='4 3', half='b') + parts
    return fit(o, [(-r, -r), (r, r)], pad, z)

# ---------------- 表・ヒストグラム
def tbl(rows, hl={}, cls='', w=None, head=1, col0=True):
    """rows＝行のリスト。hl＝{(行,列):'y'|'r'|'b'|'g'}（色）。セルの文字は T() を通す"""
    BG = dict(y='#FFF6B3', b='#DCEBF8', g='#DFF0DF', o='#FBE3C8', r='#FBDADA'); o = ''
    for i, r in enumerate(rows):
        o += '<tr>'
        for j, c in enumerate(r):
            k = hl.get((i, j)); st = f' style="background:{BG[k[0]]}{";color:#C00000;font-weight:bold" if len(k) > 1 else ""}"' if k else ''
            tag = 'th' if i < head or (col0 and j == 0) else 'td'; o += f'<{tag}{st}>{T(str(c))}</{tag}>'
        o += '</tr>'
    return f'<table class="tb {cls}"{f" style=\"width:{w}px\"" if w else ""}>{o}</table>'
def hist(lo, stp, fq, ymax, ystep=2, unit='', yunit='(人)', u=26, yh=13, poly=False, hl=(), top=True, show=None, labels=None, red=()):
    """ヒストグラム。lo＝最初の階級の下、stp＝階級の幅、fq＝度数。hl＝色をつける柱。poly＝度数折れ線"""
    n = len(fq); W = (n + 2) * u; H = ymax * yh; ox, oy = 34, H + 28; o = ''
    for v in range(0, ymax + 1, ystep):
        y = oy - v * yh; o += ln((ox, y), (ox + W, y), '#C5CFDA', .8) + tx(ox - 6, y, v, 11, a='end')
    o += ln((ox, oy), (ox, oy - H - 8)) + ln((ox, oy), (ox + W + 4, oy)) + tx(ox - 2, oy - H - 18, yunit, 11)
    for i, f in enumerate(fq):
        if show is not None and i >= show: f = 0
        x = ox + (i + 1) * u
        if f: o += f'<rect x="{x}" y="{oy - f * yh}" width="{u}" height="{f * yh}" fill="{FY if i in hl else FB}" stroke="{RED if i in red else INK}" stroke-width="1.3"/>'
        if f and top: o += tx(x + u / 2, oy - f * yh - 8, f, 11, RED, b=True)
    for i in range(n + 1): o += tx(ox + (i + 1) * u, oy + 10, (labels[i] if labels else lib.fmt(lo + i * stp)), 10.5)
    o += tx(ox + (n + 2) * u + 10, oy + 10, unit, 10.5)
    if poly:
        pts = [(ox + u / 2, oy)] + [(ox + (i + 1.5) * u, oy - f * yh) for i, f in enumerate(fq)] + [(ox + (n + 1.5) * u, oy)]
        o += pg(pts, c=RED, w=2, close=False) + ''.join(dt(p, RED, 2.6) for p in pts)
    return sv(ox + W + 34, oy + 22, o)
def subh(t): return f'<div class="sbh">{T(t)}</div>'
def note(s): return f'<div class="nt">{T(s)}</div>'

# ---------------- 問題（やさしい解説では、きかれていること・考え方・ひとことまとめを問題ごとに変えられる）
S1, S2, BU = 'STEP1', 'STEP2', 'Brush Up'
def Q(no, text, ans, *bl, f='', wide=False, ask=None, kg=None, tip=None):
    h = lib.q(no, text, ans, *bl, f=f, wide=wide)
    if MODE['ez']:
        for a, b in (('<!--ASK-->', ask), ('<!--KG-->', kg), ('<!--TIP-->', tip)):
            if b: h = h.replace(a, T(b))
    return h

# ---------------- 作図の問題（点の座標は問題用紙の px のまま書く。図の大きさは自動）
def pts(spec):
    d = {}
    for t in spec.split(';'):
        n, c = t.split(); x, y = c.split(','); d[n] = (float(x), float(y))
    return d
def B(P, segs='', lab={}, dots='', extra='', w=1.6):
    """問題の図：segs='AB BC'（線）、lab={'A':'n'}（名前と向き）、dots='AB'（点）"""
    o = ''.join(ln(P[e[0]], P[e[1]], INK, w) for e in segs.split()) + extra
    o += ''.join(dt(P[n]) for n in dots) + ''.join(nm(P[n], n, d, size=13, k=11, b=True) for n, d in lab.items())
    return o
def _oppts(steps):
    out = []
    for st in steps:
        for op in st['ops']:
            k = op[0]
            if k == 'arc': out += KM._arc_pts(op[1], op[2], ang(op[1], op[3]), op[4]) + [op[1], (op[1][0], op[1][1] - 16)]
            elif k == 'seg': out += [op[1], op[2]]
            elif k == 'pt': out += [op[1], (op[1][0] + op[3] * 1.5, op[1][1] + op[4] * 1.5)]
            elif k == 'circ': out += [(op[1][0] - op[2], op[1][1] - op[2]), (op[1][0] + op[2], op[1][1] + op[2])]
            elif k == 'txt': out += [(op[1] - 14, op[2] - 8), (op[1] + 14, op[2] + 8)]
    return out
def cq(no, text, spec, basef, build, ans='下の図の[[赤い線]]', memo='', more=(), pad=16, fin='完成！[[赤い線]]が答え', pz=.55, **kw):
    """作図の問題。basef(P)→問題の図、build(P)→コマ（koma.S のリスト）。2回組んで、図の大きさを決める"""
    P0 = pts(spec); st0 = build(P0); al = list(P0.values()) + _oppts(st0) + list(more)
    x0 = min(p[0] for p in al) - pad - 6; y0 = min(p[1] for p in al) - pad - 8
    W = max(p[0] for p in al) - x0 + pad; H = max(p[1] for p in al) - y0 + pad
    P = {n: (p[0] - x0, p[1] - y0) for n, p in P0.items()}
    sc = scene(W, H, basef(P), *build(P))
    ppts = list(P0.values()) + list(more)
    prob = fit(basef(P0), ppts, 16, pz)
    return Q(no, text, ans, kscene(sc, fin=fin, memo=memo), f=prob, **kw)
CP = lambda: not MODE['ez']      # くわしい解説は手順をまとめる（コマを少なく）
def ptS(cap, p, name, d=(8, -8)): return S(cap, ('pt', p, name, d[0], d[1], True), ruler=False)
def angm(v, p, q, r=16, c=RED, label=None, fill=None, lr=None, size=12):
    """角 p-v-q（小さい方）の印"""
    t1 = math.degrees(math.atan2(-(p[1] - v[1]), p[0] - v[0])); t2 = math.degrees(math.atan2(-(q[1] - v[1]), q[0] - v[0]))
    if (t2 - t1) % 360 > 180: t1, t2 = t2, t1
    return anga(v, t1, t1 + (t2 - t1) % 360, r, c, label, size, fill, lr)
def ray(p, q, k=.6): return add(q, mul(sub(q, p), k))          # p から q を通って、その先の点
def along(p, q, d): return add(p, mul(norm(sub(q, p)), d))      # p から q の向きへ d だけ進んだ点
def mid(p, q): return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
def foot(p, a, b):
    u = norm(sub(b, a)); t = (p[0] - a[0]) * u[0] + (p[1] - a[1]) * u[1]; return add(a, mul(u, t))
def lc(p, q, c, r):
    """直線 pq と円（中心 c・半径 r）の交点2つ"""
    h = foot(c, p, q); d = dist(c, h); w = math.sqrt(max(0, r * r - d * d)); u = norm(sub(q, p))
    return add(h, mul(u, -w)), add(h, mul(u, w))
def cut_to(target, over=28, back=None):
    """垂直二等分線を、target を通りこす所までのばす（perpbis の cut=）"""
    def f(i1, i2):
        m = mid(i1, i2); h = dist(i1, i2) / 2; u = norm(sub(target, m))
        return add(m, mul(u, max(dist(m, target) + over, h * 1.25))), add(m, mul(u, -(back or h * 1.3)))
    return f

CSS1 = '''
.kp{display:grid;grid-template-columns:1fr 1fr;gap:0 8px;break-inside:avoid}.kp .kb{justify-content:center;flex-direction:column;align-items:center}.kp .kf{max-width:100%}.kp .km{min-width:0}.kp .kh b{font-size:.93em;line-height:1.3}
.hq .q>.pb .mk{display:block;margin-bottom:3px}.sbh{font-weight:bold;color:#fff;background:#555;border-radius:4px;display:inline-block;padding:0 12px;margin:2px 0 4px;font-size:14px}.kfr{display:grid;gap:4px}
table.tb.sm td,table.tb.sm th{padding:1px 5px;font-size:12.5px}
'''

# ---------------- でこぼこのない立体：見える辺・見えない辺を自動で分ける
def hull_edges(sol, faces):
    V3 = sol.V3; n_ = len(V3); c = [sum(v[i] for v in V3.values()) / n_ for i in range(3)]; view = (-sol.kx, 1, -sol.ky); vis = set(); al = set()
    for f in faces:
        p = [V3[x] for x in f]; a = [p[1][i] - p[0][i] for i in range(3)]; b = [p[2][i] - p[0][i] for i in range(3)]
        n = [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; fc = [sum(q[i] for q in p) / len(p) for i in range(3)]
        if sum(n[i] * (fc[i] - c[i]) for i in range(3)) < 0: n = [-x for x in n]
        front = sum(n[i] * view[i] for i in range(3)) < -1e-9
        for i in range(len(f)):
            e = frozenset((f[i], f[(i + 1) % len(f)])); al.add(e)
            if front: vis.add(e)
    j = lambda S_: ' '.join(''.join(sorted(e)) for e in S_)
    return j(vis), j(al - vis)
def pfaces(top, bot): n = len(top); return [top, bot] + [top[i] + top[(i + 1) % n] + bot[(i + 1) % n] + bot[i] for i in range(n)]
def pyr(base, apex, bn, an='O'):
    V = {b: (x, y, 0) for (x, y), b in zip(base, bn)}; V[an] = apex; n = len(bn)
    return V, [bn] + [bn[i] + bn[(i + 1) % n] + an for i in range(n)]
def solid(V, faces, sc=30, fills={}, lab=None, parts=lambda s: '', z=1.0, pad=20, grow=(0, 0, 0, 0), d={}, kx=.4, ky=.42, back=''):
    """立体の見取図。fills＝{面:色}、lab＝名前を書く頂点（None で書かない）、parts(s)＝上に重ねるもの"""
    s = Sol(V, sc, kx, ky, pad); vis, hid = hull_edges(s, faces)
    o = back + ''.join(s.F(f, c, .75) for f, c in fills.items()) + s.Hd(hid) + s.E(vis) + (s.L(lab, d=d) if lab else '') + parts(s)
    return s.svg(o, z=z, grow=grow)
def rpoly(n, r=1, rot_=0, cx=0, cy=0): return [(cx + r * math.cos(math.radians(rot_ + 360 / n * i)), cy + r * math.sin(math.radians(rot_ + 360 / n * i))) for i in range(n)]
