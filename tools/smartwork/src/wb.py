"""学校ワークの解説の共通部品（くわしい解説・やさしい解説の両方で動く）。w_○○.py から使う。"""
from lib import *
import lib as L_, ez
from c5 import cd, comb, note, wr, chk, coin, W, M, eo, TF, DF, dq
from c6 import PF, DP, kf, cf, bf, lf, QF, HF, items, cards, iq, bl, dp, tp, pans, qs, dt, srt, five, avg, half, rangebar, bt, col
import vz as V
full = lambda x: '<div style="width:100%;text-align:center">' + x + '</div>'
def cq(no, text, ans, t, exp, heads=None, memo='', f='', ask='全部で何通りあるかを、もれなく数える', cw=48, lh=21):
    """全部で何通りか（樹形図）"""
    chk(cnt(t)[1], exp)
    if MODE['ez']:
        F, h, n = ez.tree_frames(t, heads, lh, cw, memo, count=False)
        return ez.q(no, text, ans, F, f, ask=ask)
    return q(no, text, ans, step(1, '樹形図を全部かいて、右はしを数える', '', tree(t, heads=heads, cw=cw, lh=lh) + (note(memo) if memo else '')), f=f)
def fz(h, n): return E(ez.fracfig(h, n))
def pq(no, text, h, n, *steps, f='', ans=None, wide=False):
    """確率：前のステップ＋「分数にする」"""
    last = ez.frac_koma(h, n, 'あてはまる場合') if MODE['ez'] else step(len(steps) + 1, '分数にする', f'確率＝{prob_frac(h, n)}')
    return q(no, text, ans or pans(h, n), *steps, last, f=f, wide=wide)
def nums(ns, hit=None, cols=10, u=25):
    """数のカードを並べ、あてはまるものに赤〇"""
    ns = list(ns); o = ''
    for i, v in enumerate(ns):
        x, y = (i % cols) * u + u / 2 + 2, (i // cols) * u + u / 2 + 2
        o += f'<rect x="{x - 9}" y="{y - 10}" width="18" height="20" rx="2" fill="#fff" stroke="#222"/><text x="{x}" y="{y + .5}" class="t" style="font-size:12px">{v}</text>'
        if hit and hit(v): o += f'<circle cx="{x}" cy="{y}" r="12" fill="none" stroke="#C00000" stroke-width="2"/>'
    return f'<svg width="{min(len(ns), cols) * u + 4}" height="{-(-len(ns) // cols) * u + 4}">{o}</svg>'
def nq(no, text, ns, hit, exp, memo=''):
    ns = list(ns); h = sum(map(bool, map(hit, ns))); chk((h, len(ns)), exp)
    return pq(no, text, h, len(ns), step(1, '全部かく', f'カードは全部で [[{len(ns)}枚]] → 全部で{len(ns)}通り', nums(ns)), step(2, 'あてはまる数に赤〇 → 数える', f'赤〇は [[{h}枚]]' + (f'\n<<{memo}>>' if memo else ''), nums(ns, hit)))
def vbox(rows, lo, hi, big=5, w=300, h=190, hl=None, mark=None, unit='秒'):
    """たて向きの箱ひげ図。値は10倍の整数。hl＝色をぬる行、mark＝('q2'など, 色)"""
    Y = lambda v: 12 + (hi - v) / (hi - lo) * (h - 34); o = ''
    for v in range(lo, hi + 1): o += f'<line x1="34" y1="{Y(v)}" x2="{w}" y2="{Y(v)}" stroke="{"#7FA8CC" if v % big == 0 else "#D5E3F0"}" stroke-width="{1.1 if v % big == 0 else .7}"/>' + (f'<text x="16" y="{Y(v)}" class="t" style="font-size:11px">{v / 10:.1f}</text>' if v % big == 0 else '')
    g = (w - 34) / len(rows)
    for i, (n, (a, b, c, d, e)) in enumerate(rows):
        x = 34 + g * (i + .5); f = '#FFE9A0' if hl and n in hl else '#fff'
        o += f'<line x1="{x}" y1="{Y(a)}" x2="{x}" y2="{Y(e)}" stroke="#222" stroke-width="1.6"/>' + ''.join(f'<line x1="{x - 7}" y1="{Y(v)}" x2="{x + 7}" y2="{Y(v)}" stroke="#222" stroke-width="1.8"/>' for v in (a, e))
        o += f'<rect x="{x - 11}" y="{Y(d)}" width="22" height="{Y(b) - Y(d)}" fill="{f}" stroke="#222" stroke-width="1.6"/><line x1="{x - 11}" y1="{Y(c)}" x2="{x + 11}" y2="{Y(c)}" stroke="#C00000" stroke-width="2.2"/><text x="{x}" y="{h - 8}" class="t" style="font-size:12px">{n}</text>'
        T1 = lambda y, s, c='#C00000': f'<text x="{x + 13}" y="{y}" class="t" font-weight="bold" fill="{c}" style="font-size:12px;text-anchor:start;stroke:#fff;stroke-width:3;paint-order:stroke">{s}</text>'
        if mark == 'q2': o += T1(Y(c), f'{c / 10:.1f}')
        if mark == 'min': o += T1(Y(a), f'{a / 10:.1f}') + f'<circle cx="{x}" cy="{Y(a)}" r="9" fill="none" stroke="#C00000" stroke-width="2"/>'
        if mark == 'iqr': o += f'<path d="M{x + 14},{Y(d)} H{x + 18} V{Y(b)} H{x + 14}" fill="none" stroke="#C00000" stroke-width="1.6"/>' + T1((Y(b) + Y(d)) / 2, f'　{(d - b) / 10:.1f}')
    return f'<svg class="bp" width="{w + 14}" height="{h}">{o}</svg>'
def bx(rows, lo, hi, stp, tick=None, w=330, rh=34, vals=False, good=None, unit='', iqr=False, hl=()):
    """横向きの箱ひげ図（tick＝細い目もり）"""
    X = lambda v: 40 + (v - lo) / (hi - lo) * (w - 66); top = 16 if vals or iqr else 3; H = top + len(rows) * (rh + (14 if vals or iqr else 0)); o = ''; tick = tick or stp; v = lo
    while v <= hi + 1e-9: o += f'<line x1="{X(v)}" y1="0" x2="{X(v)}" y2="{H}" stroke="{"#9DBAD6" if (v - lo) % stp == 0 else "#DCE7F1"}"/>'; v += tick
    for v in range(lo, hi + 1, stp): o += f'<text x="{X(v)}" y="{H + 9}" class="t" style="font-size:11px">{v}</text>'
    if unit: o += f'<text x="{w - 8}" y="{H + 9}" class="t" style="font-size:10px">{unit}</text>'
    for i, (n, (a, b, c, d, e)) in enumerate(rows):
        y = top + i * (rh + (14 if vals or iqr else 0)) + rh / 2; f = '#FFE9A0' if n in hl or n == good or vals else '#fff'
        o += f'<text x="15" y="{y}" class="t" font-weight="bold" style="font-size:13px">{n}</text><line x1="{X(a)}" y1="{y}" x2="{X(e)}" y2="{y}" stroke="#222" stroke-width="1.6"/>' + ''.join(f'<line x1="{X(v)}" y1="{y - 7}" x2="{X(v)}" y2="{y + 7}" stroke="#222" stroke-width="1.8"/>' for v in (a, e))
        o += f'<rect x="{X(b)}" y="{y - 9}" width="{X(d) - X(b)}" height="18" fill="{f}" stroke="#222" stroke-width="1.6"/><line x1="{X(c)}" y1="{y - 9}" x2="{X(c)}" y2="{y + 9}" stroke="#C00000" stroke-width="2.3"/>'
        if n == good and n: o += f'<circle cx="15" cy="{y}" r="11" fill="none" stroke="#C00000" stroke-width="2"/>'
        if vals: o += ''.join(f'<text x="{X(v)}" y="{y - 17}" class="t" font-weight="bold" fill="{k}" style="font-size:12px">{fmt(v)}</text>' for v, k in zip((a, b, c, d, e), ('#222', '#2E7D32', '#C00000', '#1769AA', '#222')))
        if iqr: o += f'<path d="M{X(b)},{y - 11} V{y - 15} H{X(d)} V{y - 11}" fill="none" stroke="#C00000" stroke-width="1.6"/><text x="{(X(b) + X(d)) / 2}" y="{y - 21}" class="t" font-weight="bold" fill="#C00000" style="font-size:12px">{fmt(d - b)}</text>'
    return f'<svg class="bp" width="{w}" height="{H + 18}">{o}</svg>'
def quarts(data, s=33):
    """並べる → 中央値 → 第1・第3 の2ステップ（番号 1・2）"""
    R = quart(data); D = R['D']; n, m = R['n'], R['m']
    t = f'全部で{n}個。' + (f'まん中は{n // 2 + 1}番目 → 中央値 [[{fmt(R["q2"])}]]' if n % 2 else f'まん中は{n // 2}番目と{n // 2 + 1}番目\n中央値＝' + avg(D[n // 2 - 1], D[n // 2]))
    b = step(1, '小さい順に並べて、まん中（中央値）を見つける', t, full(qfig(data, s, ('q2',))))
    b += step(2, '前半・後半それぞれのまん中を見つける', '', full(qfig(data, s)) + two(f'<div class="tx"><b class="g">第1四分位数</b>（前半）<br>{T(half(D[:m], 0))}</div>', f'<div class="tx"><b style="color:#1769AA">第3四分位数</b>（後半）<br>{T(half(D[-m:], n - m))}</div>'))
    return b, R
def hist(hs, w=150, h=90, hl=(), parts=None):
    u = (w - 20) / len(hs); mx = max(hs); o = f'<rect x="1" y="1" width="{w}" height="{h}" fill="#fff" stroke="#222"/>'
    for i, v in enumerate(hs): o += f'<rect x="{10 + i * u}" y="{h + 1 - v / mx * (h - 14)}" width="{u}" height="{v / mx * (h - 14)}" fill="{"#CBE3F7" if i not in hl else "#FFE9A0"}" stroke="#222"/>'
    for x in parts or []: o += f'<line x1="{10 + x * u}" y1="4" x2="{10 + x * u}" y2="{h + 6}" stroke="#C00000" stroke-width="2" stroke-dasharray="4 2"/>'
    return f'<svg width="{w + 2}" height="{h + 8}">{o}</svg>'
def setup(secs): ez.SEC.update(secs)
