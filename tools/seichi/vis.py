# -*- coding: utf-8 -*-
"""ステップごとの図（数学）。どれも HTML か SVG の文字列を返す。"""
import math
from svgfig import Fig, inter, onc, ang
from seigen import mk, M, MR

FONT = 'font-family="BIZ UDPGothic"'
BLUE, RED, GREEN, ORANGE, GRAY = "#1F4E79", "#C00000", "#2E7D32", "#C07000", "#888"
YEL = "#FFF6B3"


def _t(x, y, s, size=11, col="#222", anchor="middle", bold=False):
    b = ' font-weight="bold"' if bold else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{col}" text-anchor="{anchor}" {FONT}{b}>{s}</text>'


def _svg(w, h, items):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.0f}" height="{h:.0f}" viewBox="0 0 {w:.0f} {h:.0f}">' + "".join(items) + "</svg>"


def _cw(s, size=11):
    """文字列のおよその幅（px）"""
    w = 0
    for ch in s:
        w += size * (0.58 if ord(ch) < 128 else 1.0)
    return w


# ---------------------------------------------------------------- 数直線
def numline(lo, hi, start, end, step=1, w_mm=52, note=None, show=None):
    """数直線：start から end へ矢印で動く（正負の数のたし算・ひき算）"""
    W = w_mm * 3.78; pad = 14; H = 70
    s = (W - 2 * pad) / (hi - lo)
    X = lambda v: pad + (v - lo) * s
    it = [f'<line x1="{pad-6}" y1="44" x2="{W-pad+8}" y2="44" stroke="#555" stroke-width="1.4"/>',
          f'<polygon points="{W-pad+8},44 {W-pad+2},41 {W-pad+2},47" fill="#555"/>']
    v = lo
    while v <= hi + 1e-9:
        big = abs(v - round(v)) < 1e-9 and (round(v) % (step * 2 if step >= 1 else 1) == 0 or (hi - lo) / step <= 12)
        it.append(f'<line x1="{X(v):.1f}" y1="40" x2="{X(v):.1f}" y2="48" stroke="#555" stroke-width="1"/>')
        if show is None or v in show or v in (start, end, 0):
            it.append(_t(X(v), 60, f"{v:g}".replace("-", "－"), 9, "#444"))
        v += step
    c = RED if end < start else BLUE
    x1, x2 = X(start), X(end)
    mid = (x1 + x2) / 2
    it.append(f'<path d="M{x1:.1f},40 Q{mid:.1f},{8:.1f} {x2:.1f},40" fill="none" stroke="{c}" stroke-width="2"/>')
    dx = -1 if end < start else 1
    it.append(f'<polygon points="{x2:.1f},40 {x2-dx*7:.1f},33 {x2-dx*1:.1f},31" fill="{c}"/>')
    it.append(f'<circle cx="{x1:.1f}" cy="44" r="3.4" fill="#222"/><circle cx="{x2:.1f}" cy="44" r="3.8" fill="{RED}"/>')
    if note:
        it.append(_t(mid, 16, note, 10, c, bold=True))
    return _svg(W, H, it)


# ---------------------------------------------------------------- はしご算
def ladder(n, coef=1):
    """はしご算（素因数分解）→ √n を a√b に"""
    fs, m, p = [], n, 2
    rows = ""
    while m > 1:
        while m % p == 0:
            rows += f'<tr><td style="border-right:1pt solid #1F4E79;border-bottom:1pt solid #1F4E79;padding:0 1.4mm;color:{BLUE};font-weight:bold">{p}</td><td style="border-bottom:1pt solid #1F4E79;padding:0 2mm">{m}</td></tr>'
            fs.append(p); m //= p
        p += 1
    rows += f'<tr><td></td><td style="padding:0 2mm">1</td></tr>'
    out, ins, i = 1, 1, 0
    cnt = {}
    for f in fs: cnt[f] = cnt.get(f, 0) + 1
    chips = []
    for f, c in sorted(cnt.items()):
        out *= f ** (c // 2); ins *= f ** (c % 2)
        for k in range(c // 2): chips.append(f'<span class="card c4">{f}×{f}</span>')
        if c % 2: chips.append(f'<span class="card c1">{f}</span>')
    res = (f"{coef*out}" if coef * out != 1 else "") + (f"√{ins}" if ins != 1 else "")
    return (f'<div style="display:inline-block;vertical-align:middle"><table style="border-collapse:collapse;font-size:9.5pt">{rows}</table></div>'
            f'<div style="display:inline-block;vertical-align:middle;margin-left:2mm;font-size:9pt">{n}＝{"".join(chips)}<br>'
            f'<span class="small">同じ数のペア → √の外へ1つ</span><br>'
            + (f'{coef}' if coef != 1 else '') + f'√{n} → <span class="r">{res}</span></div>')


# ---------------------------------------------------------------- タイル（同類項など）
def tiles(groups, result=None):
    """groups: [(名前, 色クラス c1〜c4, [項…])] → 種類ごとに色分け"""
    h = ""
    for name, cls, terms in groups:
        h += f'<div style="margin:0.6mm 0"><span class="small" style="display:inline-block;width:14mm">{name}</span>' + "".join(f'<span class="card {cls}">{mk(t)}</span>' for t in terms) + '</div>'
    if result:
        h += f'<div style="margin-top:0.8mm">まとめると <span class="r">{mk(result)}</span></div>'
    return f'<div style="font-size:9.5pt">{h}</div>'


# ---------------------------------------------------------------- 分配（かっこをはずす矢印）
def dist(outer, inner, outs, size=16):
    """outer( inner[0] inner[1] …) → 各項に矢印、下に outs（赤）"""
    pieces = [outer + "("] + [t for t in inner] + [")"]
    xs, x = [], 8
    for p in pieces:
        w = _cw(p, size) + 4
        xs.append((x, w)); x += w
    W = x + 8; H = 86
    it = []
    for (px, w), p in zip(xs, pieces):
        it.append(_t(px + w / 2, 50, p, size, "#222"))
    ox = xs[0][0] + _cw(outer, size) / 2 + 2
    for i in range(len(inner)):
        cx = xs[i + 1][0] + xs[i + 1][1] / 2
        it.append(f'<path d="M{ox:.1f},30 Q{(ox+cx)/2:.1f},{4+i*3} {cx:.1f},30" fill="none" stroke="{RED}" stroke-width="1.4"/>')
        it.append(f'<polygon points="{cx:.1f},31 {cx-3:.1f},25 {cx+3.5:.1f},26" fill="{RED}"/>')
        it.append(_t(cx, 80, outs[i], size - 1, RED, bold=True))
        it.append(f'<line x1="{cx:.1f}" y1="56" x2="{cx:.1f}" y2="64" stroke="{GRAY}" stroke-width="1" stroke-dasharray="2,2"/>')
    return _svg(W, H, it)


# ---------------------------------------------------------------- 面積図（因数分解・展開）
def area(p, q, w_mm=44, xl="x"):
    """(x＋p)(x＋q) の長方形。p, q は整数（負でもよい）。"""
    W = w_mm * 3.78; H = W * 0.78
    x0, y0 = 26, 18
    X = (W - x0 - 8) * 0.62; P = (W - x0 - 8) * 0.38
    Y = (H - y0 - 6) * 0.62; Qh = (H - y0 - 6) * 0.38
    sg = lambda v: (f"＋{v}" if v > 0 else f"－{-v}")
    def term(a, b):
        return a + b
    it = [f'<rect x="{x0}" y="{y0}" width="{X:.1f}" height="{Y:.1f}" fill="#e8f0f8" stroke="{BLUE}" stroke-width="1.2"/>',
          f'<rect x="{x0+X:.1f}" y="{y0}" width="{P:.1f}" height="{Y:.1f}" fill="#eef7ee" stroke="{BLUE}" stroke-width="1.2"/>',
          f'<rect x="{x0}" y="{y0+Y:.1f}" width="{X:.1f}" height="{Qh:.1f}" fill="#eef7ee" stroke="{BLUE}" stroke-width="1.2"/>',
          f'<rect x="{x0+X:.1f}" y="{y0+Y:.1f}" width="{P:.1f}" height="{Qh:.1f}" fill="{YEL}" stroke="{BLUE}" stroke-width="1.2"/>',
          _t(x0 + X / 2, 13, xl, 11, BLUE, bold=True), _t(x0 + X + P / 2, 13, sg(p), 11, RED, bold=True),
          _t(13, y0 + Y / 2 + 4, xl, 11, BLUE, bold=True), _t(13, y0 + Y + Qh / 2 + 4, sg(q), 11, RED, bold=True),
          _t(x0 + X / 2, y0 + Y / 2 + 4, f"{xl}²", 12),
          _t(x0 + X + P / 2, y0 + Y / 2 + 4, f"{sg(p)}{xl}".replace("＋1x", "＋x").replace("－1x", "－x"), 10),
          _t(x0 + X / 2, y0 + Y + Qh / 2 + 4, f"{sg(q)}{xl}".replace("＋1x", "＋x").replace("－1x", "－x"), 10),
          _t(x0 + X + P / 2, y0 + Y + Qh / 2 + 4, sg(p * q), 10, RED, bold=True)]
    return _svg(W, H, it)


def pairs(prod, sm, cand=None):
    """かけて prod・たして sm になる2つの数をさがす表"""
    if cand is None:
        cand = []
        for a in range(1, abs(prod) + 1):
            if prod % a == 0:
                b = prod // a
                for x, y in ((a, b), (-a, -b)):
                    if x <= y and (x, y) not in cand: cand.append((x, y))
        cand = [c for c in cand if c[0] * c[1] == prod]
        cand.sort(key=lambda c: abs(c[0]) + abs(c[1]))
    f = lambda v: f"{v}".replace("-", "－")
    rows = ""
    for a, b in cand[:6]:
        ok = a + b == sm
        st = ' style="background:#FFF6B3;font-weight:bold;color:#C00000"' if ok else ""
        rows += f'<tr{st}><td>{f(a)} と {f(b)}</td><td>{f(a+b)}</td><td style="text-align:center">{"○" if ok else ""}</td></tr>'
    return f'<table class="t" style="width:auto"><tr><th>かけて {f(prod)}</th><th>たすと</th><th>{f(sm)}?</th></tr>{rows}</table>'


# ---------------------------------------------------------------- 連立方程式・式の変形を縦にそろえる
def eqs(rows, title=None):
    """rows: [(左ラベル, 式, メモ)]。式に [[ ]] で黄色。"""
    h = "".join(f'<tr><td style="color:{BLUE};font-weight:bold;padding:0 1mm;font-size:8.5pt;white-space:nowrap">{a}</td>'
                f'<td style="padding:0.2mm 1mm">{mk(b)}</td><td class="g small" style="padding:0 1mm">{c}</td></tr>' for a, b, c in rows)
    cap = f'<div class="small" style="color:{BLUE};font-weight:bold">{title}</div>' if title else ""
    return f'{cap}<table style="border-collapse:collapse;font-size:10pt">{h}</table>'


def coef(a, b, c, names=("a", "b", "c")):
    """解の公式の a, b, c をカードで"""
    cls = ["c1", "c2", "c3"]
    return ('<div style="font-size:9.5pt">' + "".join(f'<span class="card {k}">{n} ＝ {v}</span>' for k, n, v in zip(cls, names, (a, b, c)))
            + '<br>' + M(r"x=\dfrac{-b\pm\sqrt{b^2-4ac}}{2a}", 11) + '</div>')


def flow(*xs, arrow="↓"):
    """縦の流れ図（カード）"""
    h = ""
    for i, x in enumerate(xs):
        h += f'<div class="card c{(i%3)+1}" style="display:block;margin:0.4mm 0;text-align:left">{mk(x)}</div>'
        if i < len(xs) - 1: h += f'<div style="text-align:center;color:{BLUE};font-weight:bold;line-height:1">{arrow}</div>'
    return f'<div style="font-size:9pt">{h}</div>'


def expo(rows, head=("文字", "指数の計算", "結果")):
    """文字ごとの指数の表"""
    from seigen import table
    return table(list(head), rows)


# ---------------------------------------------------------------- 座標平面
def plane(xr, yr, w_mm, objs, grid=False, axes=True, lab=True):
    """objs: タプルのリスト
    ('line', p, q, col, w, dash) / ('seg', p, q, col, w) / ('curve', f, x0, x1, col, w)
    ('pt', p, label, dx, dy, col) / ('poly', pts, fill, col, op) / ('txt', p, s, col, size)
    ('vline', x, col) / ('hline', y, col)"""
    f = Fig(xr[0], xr[1], yr[0], yr[1], w_mm)
    if grid:
        for x in range(math.ceil(xr[0]), math.floor(xr[1]) + 1):
            f.line((x, yr[0]), (x, yr[1]), "#e5e5e5", 0.6)
        for y in range(math.ceil(yr[0]), math.floor(yr[1]) + 1):
            f.line((xr[0], y), (xr[1], y), "#e5e5e5", 0.6)
    for o in objs:
        if o[0] == "poly":
            f.poly(o[1], fill=o[2] if len(o) > 2 else YEL, col=o[3] if len(o) > 3 else "none", w=1, op=o[4] if len(o) > 4 else 1)
    if axes:
        f.line((xr[0], 0), (xr[1], 0), "#666", 1); f.line((0, yr[0]), (0, yr[1]), "#666", 1)
        if lab:
            f.text((xr[1], 0), "x", -6, 9, "#444", 10); f.text((0, yr[1]), "y", 8, 6, "#444", 10); f.text((0, 0), "O", -7, 9, "#444", 10)
    for o in objs:
        k = o[0]
        if k == "line" or k == "seg":
            f.line(o[1], o[2], o[3] if len(o) > 3 else "#222", o[4] if len(o) > 4 else 1.5, o[5] if len(o) > 5 else None)
        elif k == "curve":
            fn, x0, x1 = o[1], o[2], o[3]
            n = 60; pts = [(x0 + (x1 - x0) * i / n, fn(x0 + (x1 - x0) * i / n)) for i in range(n + 1)]
            pts = [p for p in pts if yr[0] - 1 <= p[1] <= yr[1] + 1]
            for a, b in zip(pts, pts[1:]):
                f.line(a, b, o[4] if len(o) > 4 else "#333", o[5] if len(o) > 5 else 1.4)
        elif k == "pt":
            col = o[5] if len(o) > 5 else "#222"
            f.dot(o[1], col); f.text(o[1], o[2], o[3], o[4], col, 9.5, True)
        elif k == "txt":
            f.text(o[1], o[2], 0, 0, o[3] if len(o) > 3 else "#222", o[4] if len(o) > 4 else 9.5, True)
        elif k == "vline":
            f.line((o[1], yr[0]), (o[1], yr[1]), o[2] if len(o) > 2 else GRAY, 1, "3,3")
        elif k == "hline":
            f.line((xr[0], o[1]), (xr[1], o[1]), o[2] if len(o) > 2 else GRAY, 1, "3,3")
        elif k == "right":
            f.right(o[1], o[2], o[3], o[4] if len(o) > 4 else 0.3)
        elif k == "circle":
            f.circle(o[1], o[2], o[3] if len(o) > 3 else "#222", o[4] if len(o) > 4 else 1.4, o[5] if len(o) > 5 else None)
        elif k == "arc":
            f.arc(o[1], o[2], o[3], o[4], o[5] if len(o) > 5 else RED, 1.4, o[6] if len(o) > 6 else None)
    return f.svg()


# ---------------------------------------------------------------- 立体（斜投影）
class S3:
    """立体の見取図。座標 (x, y, z)：x 右、y 奥、z 上。"""
    def __init__(self, xr, zr, w_mm=50, k=0.45, deg=35):
        self.k, self.c, self.s = k, math.cos(math.radians(deg)), math.sin(math.radians(deg))
        self.f = Fig(xr[0], xr[1], zr[0], zr[1], w_mm)
    def P(self, p):
        x, y, z = p
        return (x + self.k * y * self.c, z + self.k * y * self.s)
    def seg(self, a, b, col="#222", w=1.4, hid=False):
        self.f.line(self.P(a), self.P(b), col, w, "3,3" if hid else None)
    def poly(self, pts, fill=YEL, op=0.8, col="none"):
        self.f.poly([self.P(p) for p in pts], fill=fill, col=col, op=op)
    def pt(self, p, lab, dx=0, dy=-8, col="#222", size=10, dot=True):
        if dot: self.f.dot(self.P(p), col, 2)
        self.f.text(self.P(p), lab, dx, dy, col, size, True)
    def txt(self, p, s, col=RED, size=9.5, dx=0, dy=0):
        self.f.text(self.P(p), s, dx, dy, col, size, True)
    def svg(self):
        return self.f.svg()


def box(a, b, c, lab="ABCDEFGH", hidden=True, w_mm=46, fills=(), hl=(), txt=(), pts=()):
    """直方体 a×b×c。上面 ABCD（A 左手前）、下面 EFGH（E は A の下）。"""
    V = {lab[0]: (0, 0, c), lab[1]: (a, 0, c), lab[2]: (a, b, c), lab[3]: (0, b, c),
         lab[4]: (0, 0, 0), lab[5]: (a, 0, 0), lab[6]: (a, b, 0), lab[7]: (0, b, 0)}
    s = S3((-0.6, a + 0.45 * b * 0.82 + 0.8), (-0.8, c + 0.45 * b * 0.57 + 0.8), w_mm)
    for poly, col in fills:
        s.poly([V[p] if isinstance(p, str) else p for p in poly], fill=col)
    E = [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4), (0, 4), (1, 5), (2, 6), (3, 7)]
    hidv = lab[7]
    for i, j in E:
        a1, b1 = lab[i], lab[j]
        s.seg(V[a1], V[b1], "#333", 1.2, hidden and hidv in (a1, b1))
    for p, q, col in hl:
        s.seg(V[p] if isinstance(p, str) else p, V[q] if isinstance(q, str) else q, col, 2.2)
    off = {lab[0]: (-7, -4), lab[1]: (6, 9), lab[2]: (7, -4), lab[3]: (-6, -6), lab[4]: (-7, 6), lab[5]: (5, 9), lab[6]: (8, 4), lab[7]: (-8, -2)}
    for n, p in V.items():
        s.pt(p, n, off[n][0], off[n][1], dot=False)
    for p, l, dx, dy, col in pts:
        s.pt(p, l, dx, dy, col)
    for p, t, col in txt:
        s.txt(p, t, col)
    return s.svg(), V


# ---------------------------------------------------------------- 線分図
def sarc(f, c, p, q, r, col=RED, w=1.6):
    """c を頂点、p・q 方向の小さいほうの角の弧"""
    a1, a2 = ang(c, p), ang(c, q)
    d = (a2 - a1) % 360
    if d > 180:
        a1, d = a2, 360 - d
    f.arc(c, r, a1, a1 + d, col, w)


def segbar(rows, total=None, w_mm=50, unit=None):
    """rows: [(ラベル, [(長さ, 文字, 色)…])]"""
    W = w_mm * 3.78; lw = 40
    mx = total or max(sum(s[0] for s in r[1]) for r in rows)
    sc = (W - lw - 8) / mx
    it, y = [], 6
    for lab, segs in rows:
        it.append(_t(lw - 4, y + 13, lab, 9.5, "#222", "end", True))
        x = lw
        for L, t, col in segs:
            it.append(f'<rect x="{x:.1f}" y="{y}" width="{L*sc:.1f}" height="18" fill="{col}" stroke="#333" stroke-width="0.8"/>')
            it.append(_t(x + L * sc / 2, y + 13, t, 9, "#222"))
            x += L * sc
        y += 26
    return _svg(W, y + 2, it)
