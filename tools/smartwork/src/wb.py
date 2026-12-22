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
    last = ez.frac_koma(h, n, '赤〇') if MODE['ez'] else step(len(steps) + 1, '分数にする', f'確率＝{prob_frac(h, n)}')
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
def vbox(rows, lo, hi, big=5, w=300, h=190, hl=None, mark=None, unit='秒', kg=False):
    vf = (lambda v: f'{v / 10:g}') if kg else (lambda v: f'{v / 10:.1f}')
    """たて向きの箱ひげ図。値は10倍の整数。hl＝色をぬる行、mark＝('q2'など, 色)"""
    Y = lambda v: 12 + (hi - v) / (hi - lo) * (h - 34); o = ''
    for v in range(lo, hi + 1, 10 if kg else 1): o += f'<line x1="34" y1="{Y(v)}" x2="{w}" y2="{Y(v)}" stroke="{"#7FA8CC" if v % big == 0 else "#D5E3F0"}" stroke-width="{1.1 if v % big == 0 else .7}"/>' + (f'<text x="16" y="{Y(v)}" class="t" style="font-size:11px">{vf(v)}</text>' if v % big == 0 else '')
    g = (w - 34) / len(rows)
    for i, (n, (a, b, c, d, e)) in enumerate(rows):
        x = 34 + g * (i + .5); f = '#FFE9A0' if hl and n in hl else '#fff'
        o += f'<line x1="{x}" y1="{Y(a)}" x2="{x}" y2="{Y(e)}" stroke="#222" stroke-width="1.6"/>' + ''.join(f'<line x1="{x - 7}" y1="{Y(v)}" x2="{x + 7}" y2="{Y(v)}" stroke="#222" stroke-width="1.8"/>' for v in (a, e))
        o += f'<rect x="{x - 11}" y="{Y(d)}" width="22" height="{Y(b) - Y(d)}" fill="{f}" stroke="#222" stroke-width="1.6"/><line x1="{x - 11}" y1="{Y(c)}" x2="{x + 11}" y2="{Y(c)}" stroke="#C00000" stroke-width="2.2"/><text x="{x}" y="{h - 8}" class="t" style="font-size:12px">{n}</text>'
        T1 = lambda y, s, c='#C00000': f'<text x="{x + 13}" y="{y}" class="t" font-weight="bold" fill="{c}" style="font-size:12px;text-anchor:start;stroke:#fff;stroke-width:3;paint-order:stroke">{s}</text>'
        if mark == 'q2': o += T1(Y(c), vf(c))
        if mark == 'q1': o += T1(Y(b), vf(b))
        if mark == 'min': o += T1(Y(a), vf(a)) + f'<circle cx="{x}" cy="{Y(a)}" r="9" fill="none" stroke="#C00000" stroke-width="2"/>'
        if mark == 'iqr': o += f'<path d="M{x + 14},{Y(d)} H{x + 18} V{Y(b)} H{x + 14}" fill="none" stroke="#C00000" stroke-width="1.6"/>' + T1((Y(b) + Y(d)) / 2, '　' + vf(d - b))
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
# ---------------- 2026-12-22 追加（藤沢・三尻・明戸の6・7章）
FY, FB = V.FY, V.FB
def grid2(L, mode, hit, note=None, names=('1', '2'), show=True, s=None):
    """2つを取り出す表。mode：perm＝同じものは×／comb＝右上だけ／rep＝全部のマス。返り値（図, 赤〇, 全部）"""
    n = len(L); s = s or (30 if n > 6 else 34); o = ''; h = t = 0
    for a in range(n + 1):
        for b in range(n + 1):
            x, y = b * s + 1, a * s + 1; hd = a == 0 or b == 0
            out = not hd and ((mode == 'perm' and a == b) or (mode == 'comb' and a >= b))
            o += f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{"#E3EAF5" if hd else "#D9D9D9" if out else "#fff"}" stroke="#444"/>'
            if a == b == 0: o += f'<line x1="{x}" y1="{y}" x2="{x + s}" y2="{y + s}" stroke="#444"/><text x="{x + s * .72}" y="{y + s * .3}" class="t" style="font-size:9.5px">{names[1]}</text><text x="{x + s * .28}" y="{y + s * .75}" class="t" style="font-size:9.5px">{names[0]}</text>'
            elif hd:
                v = str(L[(a or b) - 1])
                if v[0] == '[': v = v[1:-1]; o += f'<rect x="{x + s / 2 - 8}" y="{y + s / 2 - 9}" width="16" height="18" rx="2" fill="#fff" stroke="#222"/>'
                o += f'<text x="{x + s / 2}" y="{y + s / 2 + .5}" class="t" font-weight="bold" style="font-size:12.5px">{v}</text>'
            elif out: o += f'<line x1="{x + s}" y1="{y}" x2="{x}" y2="{y + s}" stroke="#999"/>'
            else:
                p = (L[a - 1], L[b - 1]); t += 1; k = bool(hit(p)); h += k
                if note: o += f'<text x="{x + s / 2}" y="{y + s / 2 + .5}" class="t" fill="{"#000" if k and show else "#888"}" style="font-size:11.5px">{note(p)}</text>'
                if k and show: o += f'<circle cx="{x + s / 2}" cy="{y + s / 2}" r="{s / 2 - 3}" fill="none" stroke="#C00000" stroke-width="2.2"/>'
    return f'<svg width="{(n + 1) * s + 2}" height="{(n + 1) * s + 2}">{o}</svg>', h, t
GM = {'perm': '同じものは2回ひけない → ななめは消す', 'comb': '（A、B）と（B、A）は同じ組 → 右上だけ使う', 'rep': 'もとにもどすので、同じものがまた出てもよい'}
def sq(no, text, L, mode, hit, exp, memo='', note=None, names=('1', '2'), s=None):
    g, h, n = grid2(L, mode, hit, note, names, True, s); chk((h, n), exp)
    if MODE['ez']: return pq(no, text, h, n, step(1, '全部の場合を表にする', f'{GM[mode]}\n使うマスは [[{n}マス]]', grid2(L, mode, hit, note, names, False, s)[0]), step(2, 'あてはまるマスに赤〇', f'赤〇は [[{h}個]]' + (f'\n<<{memo}>>' if memo else ''), g))
    return q(no, text, pans(h, n), step(1, '表をかいて、あてはまるマスに赤〇', f'{GM[mode]}\n全部＝{n}（通り）\n赤〇＝{h}（通り）\n確率＝{prob_frac(h, n)}' + (f'\n<<{memo}>>' if memo else ''), g))
def cmpb(rows, total, W=170, h=18): return '<div>' + ''.join(f'<div style="display:flex;align-items:center;gap:6px;margin:3px 0"><b>{n}</b>{V.stackbar([(f"{k}", k, c)] + ([("", total - k, "#fff")] if total > k else []), W=W, h=h)}</div>' for (n, k), c in zip(rows, (FY, FB, FY, FB, FY))) + '</div>'
f5 = lambda v, u='': '<table class="tb"><tr><th>最小値</th><th>第1四分位数</th><th>中央値</th><th>第3四分位数</th><th>最大値</th></tr><tr>' + ''.join(f'<td><b class="r">{fmt(x)}{u}</b></td>' for x in v) + '</tr></table>'
def draw(no, text, rows, lo, hi, stp, tick, unit, ans='下の図', pre=()):
    """箱ひげ図をかく。rows の全部を1つずつかく"""
    k = len(pre) + 1
    return q(no, text, ans, *pre, step(k, '5つの数を確かめる', 'ひげのはし → 最小値と最大値\n箱のはし → 第1・第3四分位数\n箱の中の線 → 中央値', V.vs(*[(f'<b>{n}</b>' if n else '') + f5(v) for n, v in rows])), *[step(k + i, (f'{r[0]}：' if r[0] else '') + '5つの数に線をひいて、箱とひげをかく', '', bx([r], lo, hi, stp, tick, w=400, vals=True, unit=unit)) for i, r in enumerate(rows, 1)])
def f5q(no, text, data, u, s=33, extra=(), ans=None):
    """四分位数（＋最小・最大）を求める"""
    b, R = quarts(data, s); v = five(R)
    return q(no, text, ans or f'第1四分位数 {fmt(v[1])}{u}　中央値 {fmt(v[2])}{u}　第3四分位数 {fmt(v[3])}{u}', b, *extra), R
def coins(n, hit=None, heads=None): return gen(['○', '×'], n, 'rep', note=lambda p: f'表{p.count("○")}枚', hit=hit)
def rngbar(a, b, t='範囲'): return f'<svg width="330" height="58"><path d="M50,30 V22 H280 V30" fill="none" stroke="#C00000" stroke-width="1.6"/><line x1="50" y1="40" x2="280" y2="40" stroke="#222" stroke-width="1.6"/><line x1="50" y1="33" x2="50" y2="47" stroke="#222" stroke-width="2"/><line x1="280" y1="33" x2="280" y2="47" stroke="#222" stroke-width="2"/><text x="165" y="11" class="t" fill="#C00000" font-weight="bold">{t} {fmt(b)}−{fmt(a)}＝{fmt(b - a)}</text><text x="50" y="54" class="t" style="font-size:12px">{fmt(a)}</text><text x="280" y="54" class="t" style="font-size:12px">{fmt(b)}</text></svg>'
