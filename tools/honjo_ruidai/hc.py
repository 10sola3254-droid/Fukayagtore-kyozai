# -*- coding: utf-8 -*-
"""本庄東高校 数学 類題プリント（大問別）の共通部品。
公立・農大三の類題（../ruidai_nousan）と同じ形・見た目：A 型の確認（1つの型に2問）→ A の答えと解説 → B 本番と同じ形 → B の答えと解説。
1つの型＝関数1つ。gen(数) が（問題・答え・ステップ・図）を返し、同じ関数で A の2問と B の1問を作る。
答えは関数の中の ck() で計算し直して確かめる（ちがえば止まる）。"""
import os, sys, math, importlib.util
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
R = lambda *p: os.path.abspath(os.path.join(HERE, '..', *p))
# 図の部品は 農大三・本庄東のくわしい解説のもの（common という名前がぶつかるので先に読んで外す）
for d in ('nousan_sugaku', 'honjo_sugaku'):
    sys.path.insert(0, R(d))
import hl as H
_mine = {k: v for k, v in sys.modules.items() if getattr(v, '__file__', None) and (R('nousan_sugaku') in v.__file__ or R('honjo_sugaku') in v.__file__)}
for k in _mine: del sys.modules[k]
for d in ('nousan_sugaku', 'honjo_sugaku'):
    sys.path.remove(R(d))
sys.path.insert(0, R('ruidai_nousan'))
from nc import *   # noqa
HERE = os.path.dirname(os.path.abspath(__file__))
G, Plane, sunpo, tbl, P = H.G, H.Plane, H.sunpo, H.tbl, H.P
line, poly, pline, circle, text, rightmark, angmark, koushiki = H.line, H.poly, H.pline, H.circle, H.text, H.rightmark, H.angmark, H.koushiki
HFig = H.Fig
RED, BLU, GRN = H.RED, H.BLU, H.GRN
YEL = '#fff6b3'


def ck(cond, msg=''):
    assert cond, '検算が合わない ' + str(msg)


def F(x):
    """分数を LaTeX に"""
    x = Fr(x)
    if x.denominator == 1: return str(x.numerator)
    return '%s\\dfrac{%d}{%d}' % ('-' if x < 0 else '', abs(x.numerator), x.denominator)


def lin(a, b, x='x'):
    """ax+b を LaTeX に"""
    a, b = Fr(a), Fr(b)
    s = '' if a == 0 else (x if a == 1 else '-' + x if a == -1 else F(a) + x)
    if b: s += ('+' if b > 0 and s else '') + F(b)
    return s or '0'


def fit(svg):
    """図を枠の幅いっぱいに（はみ出さないように）"""
    import re
    return re.sub(r'<svg width="[\d.]+" height="[\d.]+"', '<svg style="width:100%;height:auto;display:block"', svg, count=1) if svg else svg


def S(title, rows=None, body='', fig='', fw=50, sm=False, pre=''):
    """ステップ1つ。rows＝calc の行"""
    return dict(t=title, b=pre + (calc(rows, 'sm' if sm else '') if rows else '') + body, bs=pre + (calc(rows, 'sm') if rows else '') + body, fig=fit(fig), fw=fw)


def X(q, ans, steps, h=26, fig='', fw=42, ah=None):
    """1問。h＝B の解く場所(mm)、ah＝A の解く場所"""
    return dict(q=q, ans=ans, steps=steps, h=h, ah=ah or h, fig=fit(fig), fw=fw)


class K:
    """1つの型：番号・型の名前・分野・ねらい・関数・A の数2つ・B の数・間違えやすい・使う型"""
    def __init__(self, no, name, field, aim, gen, a1, a2, b, miss=None, kt=None, hint=None, wide=False):
        self.no, self.name, self.field, self.aim, self.miss, self.kt, self.hint, self.wide = no, name, field, aim, miss, kt, hint, wide
        self.x = [gen(*p) if isinstance(p, tuple) else gen(p) for p in (a1, a2, b)]


def sheet(T, U, sub, ks, bsec, stem=None):
    """stem＝B の共通の問題文（大問2〜6）。(html, fig, fw)"""
    A = [(k.no, k.name, [(x['q'], x['ah'], x['fig'], min(x['fw'], 40)) if x['fig'] else (x['q'], x['ah']) for x in k.x[:2]]) for k in ks]
    aa = []
    for k in ks:
        aa.append(akh(k.no, k.hint or k.name))
        two = []
        for i, x in enumerate(k.x[:2]):
            body = ''
            for s in x['steps']:
                body += s['bs'] + ('<div style="width:%dmm;margin:1mm auto 0">%s</div>' % (min(s['fw'], 62), s['fig']) if s['fig'] else '')
            two.append(ac('%s-%d' % (k.no, i + 1), x['q'], x['ans'], body))
        aa.append(apair(*two))
    B, bb = [], []
    for i, k in enumerate(ks):
        x = k.x[2]
        q = x['q']
        B.append((q, x['h'], '' if stem else x['fig'], x['fw'], k.no))
        st = [step(n + 1, s['t'], s['b'], s['fig'], s['fw']) if s['fig'] else step(n + 1, s['t'], s['b']) for n, s in enumerate(x['steps'])]
        if k.miss: st.append(miss(k.miss))
        bq_ = (stem[0].replace('次の各問いに答えなさい。', '') + '<br><b>%s</b> ' % k.no + q) if stem else q
        bb += bk(U, k.no, (k.field, k.aim), bq_, x['ans'], *st, fig=x['fig'], fw=x['fw'], kt=k.kt)
    blocks = page(T, sub, A, aa, B, bb, bsec)
    if stem:
        i = max(j for j, b in enumerate(blocks) if 'class="sec b"' in b)
        fig = '<div style="width:%dmm;flex:none">%s</div>' % (stem[2], fit(stem[1])) if stem[1] else ''
        blocks[i] = wrap(blocks[i], '<div class="mondai flex"><div class="mt">%s</div>%s</div>' % (stem[0], fig))
    return blocks


# ---------- 図 ----------
def fig_cone_net(l, r, ask=True):
    """円錐の展開図（おうぎ形の中心角は 360×r/l）"""
    deg = 360 * r / l
    g = G(-1.25, 1.25, -1.05 - 2 * r / l, 1.2, 190, pad=4)
    a0 = 270 - deg / 2
    pt = lambda t, k=1: (k * math.cos(math.radians(t)), k * math.sin(math.radians(t)))
    c, p, q = g((0, 0)), g(pt(a0)), g(pt(a0 + deg))
    rr = 1 * g.k
    s = '<path d="M%.1f,%.1f L%.1f,%.1f A%.1f,%.1f 0 %d 0 %.1f,%.1f Z" fill="#e3f2fd" stroke="#111" stroke-width="1.8"/>' % (c + p + (rr, rr, 1 if deg > 180 else 0) + q)
    s += '<path d="M%.1f,%.1f A%.1f,%.1f 0 %d 0 %.1f,%.1f" fill="none" stroke="%s" stroke-width="3"/>' % (p + (rr, rr, 1 if deg > 180 else 0) + q + (RED,))
    b = (0, -1 - r / l)
    s += circle(g(b), r / l * g.k, RED, 2.6) + line(g(b), g((r / l, b[1])), '#555', 1.3)
    s += text((g((r / l / 2, b[1]))[0], g(b)[1] - 8), '%d' % r, 13, '#333', weight='bold')
    s += sunpo(p, c, '%d' % l, 13, '#333', 13)
    s += text((c[0], c[1] + (20 if deg > 120 else 26)), '中心角', 11, BLU, weight='bold')
    return g.svg(s)


def fig_reflect(A, B, py=None):
    """y 軸上の点 P。py があれば折り返しの線も"""
    x0 = -A[0] - 1.6 if py is not None else -1.2
    pl = Plane(210, 160, x0, B[0] + 1.6, -1, max(A[1], B[1]) + 1.6, pad=8)
    if py is not None:
        A2 = (-A[0], A[1])
        pl.seg(A2, A, '#888', 1.2, '4 3'); pl.seg(A2, B, RED, 2.4); pl.seg(A, (0, py), BLU, 1.8, '5 3')
        pl.pt(A2, 'A′', dx=-4, dy=-12, c=RED, size=13)
        pl.pt((0, py), 'P', dx=-9, dy=11, c=RED, size=14)
    pl.pt(A, 'A(%d, %d)' % A, dx=14, dy=-12, size=12); pl.pt(B, 'B(%d, %d)' % B, dx=0, dy=-12 if py is None else 12, size=12)
    return pl.svg()


def fig_fold(a, la='', lx='', ex=False):
    """長方形の帯を折った図。折り目と上の辺の角＝a°、x＝2a°"""
    h = 2.0
    t = lambda d: math.tan(math.radians(d))
    R0 = (6.0, 0.0); T = (6 + h / t(a), h); S0 = (6 - h / t(180 - 2 * a), h)
    d = (math.cos(math.radians(2 * a)), math.sin(math.radians(2 * a)))
    L = 4.3; L2 = L - h / t(a)
    R2 = (R0[0] + L * d[0], L * d[1]); T2 = (T[0] + L2 * d[0], T[1] + L2 * d[1])
    g = G(0.8, 8.4, -0.4, 4.7, 215, pad=6)
    s = ''
    if ex: s += poly([g(S0), g(T), g(R0)], YEL, 'none', 0) + line(g(R0), g((8.3, 0)), '#888', 1.2, '4 3') + line(g(T), g((8.3, h)), '#888', 1.2, '4 3')
    s += pline([g(S0), g((1, h)), g((1, 0)), g(R0)], '#000', 1.8) + line(g(S0), g(T), '#000', 1.3, '5 4')
    s += pline([g(R0), g(R2), g(T2), g(T), g(R0)], '#000', 1.8)
    s += angmark(g(T), g(S0), g(R0), 15, RED if ex else '#000', 1.6, label=la, lsize=12, lcolor=RED if ex else '#000', ldist=30)
    s += angmark(g(S0), g((1, h)), g(R0), 12, BLU if ex else '#000', 1.6, label=lx, lsize=12, lcolor=BLU if ex else '#000', ldist=25)
    if ex: s += angmark(g(R0), g(S0), g(T), 17, RED, 1.6, label=la, lsize=12, lcolor=RED, ldist=-14)
    return g.svg(s)


def bag(balls, w=170):
    """balls＝[(色, 字)...] 6個まで"""
    f = HFig(190, 150)
    f.path('M52,8 L70,34 C10,60 20,140 95,140 C170,140 180,60 120,34 L138,8', '#111', 2)
    pos = [(68, 70), (104, 82), (128, 58), (60, 108), (96, 122), (134, 104)]
    for (x, y), t in zip(pos, balls):
        c = {'白': '#fff', '赤': '#e53935', '黒': '#333', '青': '#1e66c8'}[t]
        f.circle(x, y, 15, '#111', 1.6, c); f.text(x, y + 1, t, 13, '#111' if t == '白' else '#fff', bold=True)
    return f.svg()


def fig_para_rect(k, a, mode=0, lab=True, rect=None, W=190, H_=215, sq=True, para=True):
    """放物線 y＝k x²、左に正方形 ODEF、右に長方形 OABC。mode 1=正方形だけ、2=長方形だけ、3=2等分線"""
    k = float(k); t = 1 / k
    A, B = (a, 0), rect or (a, k * a * a)
    C, D, E, Fp = (0, B[1]), (0, t), (-t, t), (-t, 0)
    top = t * 1.5 if mode == 1 else B[1] * 1.12
    pl = Plane(W, H_, -t * 1.6 if sq else -a * .45, (t * .8 if mode == 1 else a * 1.3), -top * .1, top, pad=10)
    if mode == 3:
        Gp, M = (-t / 2, t / 2), (a / 2, B[1] / 2); sl = (M[1] - Gp[1]) / (M[0] - Gp[0]); f = lambda x: Gp[1] + sl * (x - Gp[0])
        pl.poly([(pl.X(p[0]), pl.Y(p[1])) for p in (E, D, (0, 0), Fp)], '#111', 0, YEL); pl.poly([(pl.X(p[0]), pl.Y(p[1])) for p in ((0, 0), A, B, C)], '#111', 0, YEL)
    if para: pl.curve(lambda x: k * x * x, -math.sqrt(top / k), math.sqrt(top / k))
    if mode != 1:
        for p, q in ((A, B), (B, C)): pl.seg(p, q, '#111', 2)
    if sq:
        for p, q in ((D, E), (E, Fp)): pl.seg(p, q, '#111', 2)
        if mode != 2: pl.seg((0, 0), E, '#555', 1.2); pl.seg(D, Fp, '#555', 1.2); pl.pt((-t / 2, t / 2), 'G', dx=11, dy=3, size=13)
        pl.lab(D, 'D', dx=9, dy=-8, size=13); pl.lab(E, 'E', dx=-9, dy=-6, size=13); pl.lab(Fp, 'F', dx=-2, dy=12, size=13)
    if mode != 1: pl.lab(A, 'A', dx=8, dy=11, size=13); pl.lab(B, 'B', dx=9, dy=-3, size=13); pl.lab(C, 'C', dx=-9, dy=-4, size=13)
    if mode == 3:
        pl.seg((0, 0), B, BLU, 1.1, '5 3'); pl.seg(A, C, BLU, 1.1, '5 3')
        xs = [x for x in (-t * 1.5, a * 1.25)]
        ys = [min(max(f(x), -top * .08), top) for x in xs]; xs = [Gp[0] + (y - Gp[1]) / sl for y in ys]
        pl.seg((xs[0], ys[0]), (xs[1], ys[1]), RED, 2.4); pl.pt(M, 'M', dx=12, dy=7, c=BLU, size=13)
    return pl.svg()


def fig_foldrect(ab, qd, mode=0, unit='cm', bc=None):
    """長方形 ABCD を CP で折って B を AD 上の Q へ。mode0=問題、1=△CDQ、2=△APQ、3=△PQC と垂線"""
    w = math.hypot(ab, qd); aq = w - qd; x = (aq * aq + ab * ab) / (2 * ab)
    k = 10 / w
    p_ = lambda x_, y_: (x_ * k, y_ * k)
    A, D, B, C, Q_, Pp = p_(0, ab), p_(w, ab), p_(0, 0), p_(w, 0), p_(aq, ab), p_(0, ab - (ab - x) - 0 if False else x)
    h = ab * k
    g = G(-3.2 if mode == 2 else -1.9, 11.9, -1.4, h + 1.7, 205, pad=4)
    s = ''
    for md, ps in ((1, (C, D, Q_)), (2, (A, Pp, Q_)), (3, (Pp, Q_, C))):
        if mode == md: s += poly([g(z) for z in ps], YEL, 'none', 0)
    s += pline([g(Pp), g(A), g(D), g(C)], '#000', 1.8) + line(g(Pp), g(Q_), '#000', 1.8) + line(g(Q_), g(C), '#000', 1.8) + line(g(Pp), g(C), '#000', 1.8)
    s += pline([g(Pp), g(B), g(C)], '#000', 1.3, '5 4')
    for p, n, dx, dy in ((A, 'A', -8, -7), (D, 'D', 8, -7), (B, 'B', -8, 8), (C, 'C', 8, 8), (Q_, 'Q', 0, -10), (Pp, 'P', -10, 0)):
        s += text((g(p)[0] + dx, g(p)[1] + dy), n, 13)
    if mode in (0, 1):
        c = BLU if mode else '#333'
        s += sunpo(g(B), g(A), '%g' % ab, 20, '#333', 12) if not mode else sunpo(g(D), g(C), '%g' % ab, 18, c, 12)
        s += sunpo(g(Q_), g(D), '%g' % qd, 16, c, 12)
        if mode: s += line(g(Q_), g(C), RED, 3) + rightmark(g(D), g(Q_), g(C), 8, RED)
    if mode == 2:
        s += rightmark(g(A), g(Pp), g(Q_), 8, RED) + sunpo(g(A), g(Q_), '%g' % aq, 16, BLU, 12) + sunpo(g(Pp), g(A), '%g−x' % ab, 20, BLU, 12)
        s += line(g(Pp), g(Q_), RED, 3) + line(g(Pp), g(B), RED, 2.2, '5 4') + sunpo(g(Pp), g(B), 'x', -14, RED, 13)
    if mode == 3:
        s += sunpo(g(Pp), g(Q_), '%g' % x, 11, BLU, 12) + sunpo(g(Q_), g(C), '%g' % w, 11, BLU, 12)
        t = ((Q_[0] - Pp[0]) * (C[0] - Pp[0]) + (Q_[1] - Pp[1]) * (C[1] - Pp[1])) / ((C[0] - Pp[0]) ** 2 + (C[1] - Pp[1]) ** 2)
        Hh = (Pp[0] + t * (C[0] - Pp[0]), Pp[1] + t * (C[1] - Pp[1]))
        s += line(g(Q_), g(Hh), RED, 2.6) + rightmark(g(Hh), g(Q_), g(C), 8, RED) + rightmark(g(Q_), g(Pp), g(C), 8, BLU) + text((g(Hh)[0] - 4, g(Hh)[1] + 11), 'H', 13, RED)
    return g.svg(s)


def fig_rtri(a, b, la, lb, lc='', perp=False, names='PQC'):
    """∠Q＝90° の直角三角形。QP＝a（左）、QC＝b（下）。perp＝Q からの垂線 QH"""
    k = 5 / max(a, b); a, b = a * k, b * k
    g = G(-.9, b + .8, -.9, a + .7, 170, pad=4)
    Q_, Pp, C = (0, 0), (0, a), (b, 0)
    s = poly([g(Q_), g(Pp), g(C)], 'none', '#000', 1.8) + rightmark(g(Q_), g(Pp), g(C), 9)
    s += sunpo(g(Q_), g(Pp), la, 13, '#333', 13) + sunpo(g(C), g(Q_), lb, 13, '#333', 13)
    if lc: s += sunpo(g(Pp), g(C), lc, 13, BLU, 13)
    if perp:
        c2 = a * a + b * b; Hh = (a * a * b / c2, a * b * b / c2)
        s += line(g(Q_), g(Hh), RED, 2.6) + rightmark(g(Hh), g(Q_), g(C), 8, RED)
        s += text((g(Hh)[0] + 7, g(Hh)[1] - 9), 'H', 13, RED)
    for p, n, dx, dy in ((Pp, names[0], -4, -9), (Q_, names[1], -8, 8), (C, names[2], 9, 6)): s += text((g(p)[0] + dx, g(p)[1] + dy), n, 13)
    return g.svg(s)


def fig_cube_ball(lab):
    f = HFig(210, 180); a, dx, dy = 96, 42, -32; x0, y0 = 40, 148
    _cube(f, x0, y0, a, a, dx, dy)
    cx, cy = x0 + a / 2 + dx / 2, y0 - a / 2 + dy / 2
    f.circle(cx, cy, a / 2, RED, 2.2, 'none'); f.line(cx - a / 2, cy, cx + a / 2, cy, RED, 1.4, '4 3'); f.dot(cx, cy, 3, RED)
    f.add(sunpo((x0 + a, y0), (x0, y0), lab, 14, '#333', 13))
    return f.svg()


def _cube(f, x0, y0, w, h, dx, dy):
    fr_ = [(x0, y0), (x0 + w, y0), (x0 + w, y0 - h), (x0, y0 - h)]; b = [(x + dx, y + dy) for x, y in fr_]
    f.poly(fr_, '#111', 2); f.poly([fr_[1], b[1], b[2], fr_[2]], '#111', 2); f.poly([fr_[3], fr_[2], b[2], b[3]], '#111', 2)
    for i in (1, 3): f.line(*b[0], *b[i], '#777', 1.3, '4 3')
    f.line(*fr_[0], *b[0], '#777', 1.3, '4 3')
    return fr_, b


def fig_boxdiag(lw, ld, lh, w=96, h=96, dx=42, dy=-32, st=1):
    """直方体と対角線。st=0 は問題（対角線だけ）"""
    f = HFig(w + dx + 80, h - dy + 50); x0, y0 = 26, h - dy + 14
    fr_, b = _cube(f, x0, y0, w, h, dx, dy)
    if st: f.line(*fr_[0], *b[1], BLU, 2, '6 3')
    f.line(*fr_[0], *b[2], RED, 2.6)
    f.add(sunpo(fr_[1], fr_[0], lw, 14, '#333', 13)); f.add(sunpo(b[1], fr_[1], ld, 12, '#333', 13)); f.add(sunpo(b[2], b[1], lh, 13, '#333', 13))
    return f.svg()


def fig_cone_cut(hw, hh, h, R_, lt, lR, lh, lH='h', ans=False):
    """円錐の断面。中に横 2hw・縦 hh の長方形。lt＝長方形の横の半分、lR＝底面の半径、lh＝長方形の縦"""
    k = 5 / R_; hw, hh, h, R_ = hw * k, hh * k, h * k, 5.0
    if h > 8: s_ = 8 / h; hh, h = hh * s_, h * s_
    g = G(-6.4, 5.4, -1.3, h + .5, 205, pad=4)
    s = poly([g((-5, 0)), g((5, 0)), g((0, h))], 'none', '#000', 1.8) + poly([g((-hw, hh)), g((hw, hh)), g((0, h))], YEL, 'none', 0)
    s += poly([g((-hw, 0)), g((hw, 0)), g((hw, hh)), g((-hw, hh))], '#e3f2fd', '#000', 1.6) + line(g((0, h)), g((0, 0)), '#555', 1.2, '4 3')
    s += sunpo(g((5, 0)), g((0, 0)), lR, 14, BLU, 12) + line(g((0, hh)), g((hw, hh)), RED, 3) + text((g((hw / 2, hh))[0], g((0, hh))[1] + 11), lt, 12, RED, weight='bold')
    s += sunpo(g((hw, hh)), g((hw, 0)), lh, 12 if hw < 3.5 else -12, '#333', 12)
    s += sunpo(g((-5, 0)), g((-5, h)), lH, 12, GRN, 13)
    return g.svg(s)
