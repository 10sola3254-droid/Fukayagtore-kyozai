# -*- coding: utf-8 -*-
"""本庄東 数学「とてもていねいな解説（やさしい解説）」の部品。
農大三の とてもていねいな解説（tools/nousan_sugaku_teinei/tl.py）と、本庄東 くわしい解説の図（tools/honjo_sugaku）を使う。
ここには「計算のわけが目で見える図」だけを足す：てんびん式 eq・はさむ表 hasami・マイナスの数え方 pm・帯 bars・玉 balls・傾きの階段 など。"""
import os, sys, math, itertools
H = os.path.dirname(os.path.abspath(__file__))
for d in ('../nousan_sugaku', '../honjo_sugaku', '../nousan_sugaku_teinei'):
    sys.path.insert(0, os.path.join(H, d))
import hl as _hl                       # noqa  くわしい解説の部品（Plane・G・sunpo など）
from hl import Plane, Fig, G, sunpo, rightmark, angmark, numbadge, lab  # noqa
from tl import *                       # noqa  （step・calc・first などは tl のもの）
from common import ladder_pair, pairs, fig_sanhei, bunpai  # noqa
from lib import hissan                 # noqa

YEL = '#fff6b3'
CSS = '''
table.eq { border-collapse: separate; border-spacing: 0; margin: 1mm 0; }
table.eq td { text-align: center; vertical-align: middle; padding: 0; }
table.eq td.bx1 { border: 2px solid #1f6fb5; background: #eef6fd; border-radius: 2mm; padding: 0.8mm 4mm; min-width: 24mm; }
table.eq td.bx1 .katex { font-size: 1.3em; }
table.eq td.eqs { font-size: 17pt; font-weight: bold; padding: 0 3mm; }
table.eq td.op { color: #d9822b; font-weight: bold; font-size: 11.5pt; line-height: 1.25; padding: 0.3mm 0; }
table.eq td.nt { color: #2e7d32; font-size: 11.5pt; text-align: left; padding-left: 5mm; line-height: 1.4; }
.matome { border: 2.5px solid #2e7d32; background: #eef7ee; border-radius: 3mm; padding: 1.5mm 4mm; margin-bottom: 3mm; font-size: 13pt; font-weight: bold; color: #1b5e20; }
.tatoe { background: #fff8e1; border: 1.5px dashed #d9822b; border-radius: 2mm; padding: 1mm 3mm; margin: 1.5mm 0; font-size: 12pt; }
.flow { display: flex; align-items: center; gap: 2mm; flex-wrap: wrap; margin: 1mm 0; }
.flow .fbx { border: 2px solid #1f4e79; border-radius: 2mm; background: #fff; padding: 1mm 3mm; text-align: center; font-size: 12.5pt; }
.flow .far { color: #d9822b; font-weight: bold; font-size: 14pt; }
.bl { display: inline-block; vertical-align: middle; }
.bl svg { width: auto; }
.cset { display: flex; flex-wrap: wrap; gap: 1.5mm 3mm; margin: 0.5mm 0; }
.cset .c1 { border: 1.5px solid #bbb; border-radius: 2mm; padding: 0.5mm 1mm; background: #fff; }
.cset .c1.on { border: 2.5px solid #c00000; background: #fff6b3; }
.stb .row .grow table.eq td.nt { font-size: 10.5pt; }
'''


def matome(s):
    return '<div class="matome">ひとことまとめ：%s</div>' % s


def tatoe(s):
    return '<div class="tatoe"><b class="o">たとえば</b>　%s</div>' % s


def eq(rows):
    """てんびん式。rows: (左, 右, 次の行へ行くために両方にすること or '', メモ)"""
    h = '<table class="eq">'
    for r in rows:
        l, rr = r[0], r[1]
        op = r[2] if len(r) > 2 else ''
        n = r[3] if len(r) > 3 else ''
        h += '<tr><td class="bx1">%s</td><td class="eqs">＝</td><td class="bx1">%s</td><td class="nt">%s</td></tr>' % (m(l), m(rr), ('← ' + n) if n else '')
        if op:
            h += '<tr><td class="op">↓ %s</td><td></td><td class="op">↓ %s</td><td class="nt"></td></tr>' % (op, op)
    return h + '</table>'


def hasami(rows, sg=('＜', '＜')):
    """はさむ表。rows: (小さい, まん中, 大きい, 次の行へ：3 つ全部にすること)"""
    h = '<table class="eq">'
    for r in rows:
        h += '<tr><td class="bx1">%s</td><td class="eqs">%s</td><td class="bx1" style="background:%s">%s</td><td class="eqs">%s</td><td class="bx1">%s</td></tr>' % (
            m(r[0]), sg[0], YEL, m(r[1]), sg[1], m(r[2]))
        if len(r) > 3 and r[3]:
            o = '<td class="op">↓ %s</td>' % r[3]
            h += '<tr>%s<td></td>%s<td></td>%s</tr>' % (o, o, o)
    return h + '</table>'


def flow(*xs):
    """箱 → 箱 → 箱"""
    return '<div class="flow">%s</div>' % '<span class="far">→</span>'.join('<span class="fbx">%s</span>' % x for x in xs)


def pm(n, W=None):
    """マイナス n こをかける：2 こで 1 組 → ＋。のこりが 1 こなら −"""
    r, gap = 15, 40
    s = ''
    pos = lambda i: 34 + i * gap + (i // 2) * 34
    for i in range(n):
        x = pos(i)
        s += circle((x, 34), r, BLU, 2, '#e3f2fd') + line((x - 7, 34), (x + 7, 34), BLU, 3.4)
    for k in range(n // 2):
        x = pos(2 * k)
        s += '<rect x="%d" y="12" width="%d" height="44" rx="20" fill="none" stroke="%s" stroke-width="2.4"/>' % (x - 20, gap + 40, RED)
        s += text((x + gap / 2, 72), '2 こで ＋', 14, RED, 'middle', 'bold')
    if n % 2:
        s += text((pos(n - 1), 72), '1 こ のこる', 13, BLU, 'middle', 'bold')
    x = pos(n - 1) + 42
    s += text((x + 6, 34), '→', 22, '#555', 'middle', 'bold')
    s += text((x + 66, 34), '答えは ' + ('−' if n % 2 else '＋'), 17, BLU if n % 2 else RED, 'middle', 'bold')
    return svg(x + 120, 84, s)


def bars(rows, W=470, h=34, lw=70, total=None):
    """帯の図。rows: (名前, [(長さ, 中の文字, 色)], 下のメモ)"""
    tot = total or max(sum(a[0] for a in r[1]) for r in rows)
    k = (W - lw - 12) / tot
    s, y = '', 8
    for r in rows:
        s += text((lw - 8, y + h / 2), r[0], 14, '#000', 'end', 'bold')
        x = lw
        for a in r[1]:
            w = a[0] * k
            s += '<rect x="%.1f" y="%.1f" width="%.1f" height="%d" fill="%s" stroke="#444" stroke-width="1.5"/>' % (x, y, w, h, a[2])
            s += text((x + w / 2, y + h / 2), a[1], a[3] if len(a) > 3 else 14, '#000', 'middle', 'bold')
            x += w
        y += h + 10
        if len(r) > 2 and r[2]:
            s += text((lw, y + 2), r[2], 13, GRN, 'start', 'bold')
            y += 20
    return svg(W, int(y), s)


BC = {'白': ('#fff', '#111'), '赤': ('#e53935', '#fff'), '黒': ('#333', '#fff')}


def balls(names, r=11, on=None):
    """玉の絵。names: ['白1', '黒2', …] または '白黒黒'"""
    s = ''
    for i, n in enumerate(names):
        x = r + 2 + i * (2 * r + 3)
        f, c = BC[n[0]]
        s += circle((x, r + 2), r, '#111', 1.5, f) + text((x, r + 3), n, r * (0.82 if len(n) > 1 else 1.1), c, 'middle', 'bold')
    w = len(names) * (2 * r + 3) + 2
    return '<span class="bl"><svg width="%.1f" height="%d" viewBox="0 0 %.1f %d" xmlns="http://www.w3.org/2000/svg">%s</svg></span>' % (w * 1.15, (2 * r + 4) * 1.15, w, 2 * r + 4, s)


def cset(sets, on=lambda s: False):
    """取り出し方を全部ならべる"""
    return '<div class="cset">%s</div>' % ''.join('<span class="c1%s">%s</span>' % (' on' if on(s) else '', balls(s)) for s in sets)


def nline(pts, lo, hi, W=440, tick=1, seg=None, labf=str):
    """数直線。pts: (値, 上の文字, 色)、seg: (a, b, 文字, 色, a を含む, b を含む)"""
    X = lambda v: 24 + (v - lo) / (hi - lo) * (W - 48)
    y = 56
    s = line((8, y), (W - 8, y), '#000', 1.8)
    n = int(round((hi - lo) / tick))
    if seg:
        s += line((X(seg[0]), y), (X(seg[1]), y), seg[3], 7)
        s += text(((X(seg[0]) + X(seg[1])) / 2, y + 40), seg[2], 14, seg[3], 'middle', 'bold')
    for i in range(n + 1):
        v = lo + i * tick
        s += line((X(v), y - 6), (X(v), y + 6), '#000', 1.5) + text((X(v), y + 20), labf(v), 14)
    if seg:
        for v, inc in ((seg[0], seg[4]), (seg[1], seg[5])):
            s += circle((X(v), y), 6, seg[3], 2.4, seg[3] if inc else '#fff')
    for v, t, c in pts:
        s += '<polygon points="%.1f,%d %.1f,%d %.1f,%d" fill="%s"/>' % (X(v), y - 7, X(v) - 6, y - 19, X(v) + 6, y - 19, c)
        s += text((X(v), y - 32), t, 15, c, 'middle', 'bold')
    return svg(W, 108 if seg else 84, s)


def slope(p, q, right, up, W=250, H=170, line_lab='', names=('', ''), rng=None, rdx=None):
    """傾きの階段：p から右へ・上（下）へ"""
    x0, x1, y0, y1 = rng or (min(p[0], q[0], 0) - 1, max(p[0], q[0], 0) + 1.5, min(p[1], q[1], 0) - 1, max(p[1], q[1], 0) + 1.5)
    pl = Plane(W, H, x0, x1, y0, y1, pad=14)
    a = (q[1] - p[1]) / (q[0] - p[0])
    f = lambda x: p[1] + a * (x - p[0])
    pl.seg((x0 + .3, f(x0 + .3)), (x1 - .6, f(x1 - .6)), RED, 2.2)
    c = (q[0], p[1])
    pl.seg(p, c, BLU, 2.4); pl.seg(c, q, ORG, 2.4)
    dn = q[1] < p[1]
    pl.lab(((p[0] + q[0]) / 2, p[1]), right, dx=rdx if rdx is not None else (24 if p[1] == 0 else 0), dy=-12 if dn or p[1] == 0 else 13, size=14, c=BLU, bold=True)
    pl.lab((q[0], (p[1] + q[1]) / 2), up, dx=8, size=14, c=ORG, anchor='start', bold=True)
    pl.pt(p, names[0], dx=-6, dy=-14 if not dn else -14, size=13); pl.pt(q, names[1], dx=0, dy=15 if dn else -13, size=13)
    return pl.svg()


def chie(items):
    """○ や × のついた短い確かめ"""
    return p('<b class="g">確かめ</b>：' + items, 'g')


def machigai(items):
    h = '<div class="miss"><div class="mh">ここで間違える！</div>'
    for x, o in items:
        h += '<div class="mx"><span class="bx">×</span><span>%s</span></div><div class="mo"><span class="bo">○</span><span>%s</span></div>' % (x, o)
    return h + '</div>'


_bunpai = bunpai


def bunpai(tokens):
    """分配の矢印。右はしの ) が切れないように、はばを足す"""
    import re
    s = _bunpai(tokens)
    return re.sub(r'viewBox="0 0 (\d+) (\d+)"', lambda k: 'viewBox="0 0 %d %s"' % (int(k.group(1)) + 26, k.group(2)), s)


def problem(parts):
    """ひとことまとめ は、すぐ前の「ここで間違える」とはなさない"""
    parts = list(parts)
    if parts[-1].startswith('<div class="matome"'):
        parts[-2:] = [parts[-2] + parts[-1]]
    return '<div class="prob">%s</div>' % ''.join('<div class="chunk">%s</div>' % x for x in parts)


def d_zero():
    """かけて 0 → どちらかが 0"""
    return dougu('かけて 0 になるとき', center('<span style="font-size:17pt;font-weight:bold"><span class="blk" style="border-color:#1f6fb5">□</span>×<span class="blk" style="border-color:#d9822b">△</span>＝ 0</span>')
                 + p('2 つをかけて 0 なら、<b class="r">□ か △ のどちらかが 0</b>。だから「かけ算の形」に直せば解ける。'))


def zero2(l1, op1, r1, l2, op2, r2):
    """青の ( ) が 0 のとき・オレンジの ( ) が 0 のとき"""
    return row('<b class="b">青が 0 のとき</b>' + eq([(l1, '0', op1), ('x', r'\hl{%s}' % r1)]),
               '<b class="o">オレンジが 0 のとき</b>' + eq([(l2, '0', op2), ('x', r'\hl{%s}' % r2)]))


def d_kakuritsu(extra=''):
    return dougu('確率', center('<span style="font-size:15pt">' + m(r'\text{確率}=\dfrac{\text{あてはまる場合の数}}{\text{全部の場合の数}}') + '</span>') + extra)


def d_hi():
    return dougu('比の式の解き方', center('<span style="font-size:17pt;font-weight:bold"><span class="r">A</span>：<span class="b">B</span>＝<span class="b">C</span>：<span class="r">D</span></span>')
                 + p('<b class="r">外どうし</b>をかけた数と、<b class="b">内どうし</b>をかけた数は同じ：<b>A×D＝B×C</b>'))


def d_kaishiki(a, b, c):
    return dougu('解の公式', center('<span style="font-size:15pt">' + m(r'\bc{a}x^2+\oc{b}x+\gc{c}=0\ \to\ x=\dfrac{-\oc{b}\pm\sqrt{\oc{b}^2-4\bc{a}\gc{c}}}{2\bc{a}}') + '</span>') + p('かけ算の形に直せないときに使う。')
                 + tbl(['', m(r'\bc{a}'), m(r'\oc{b}'), m(r'\gc{c}')], [['この問題', a, b, c]], 13))
