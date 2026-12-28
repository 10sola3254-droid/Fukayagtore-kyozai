# -*- coding: utf-8 -*-
"""本庄東 2025年度 第2回 数学 類題プリント（大問1〜6）"""
from hc import *   # noqa
from itertools import combinations
from h2026_1 import rt
from h2026_2 import sgn, ja
NAME = '本庄東 2025 第2回 数学 類題プリント　'
rad = math.radians
co = lambda a, v: ('' if a == 1 else '-' if a == -1 else str(a)) + v          # 係数の 1 を書かない
CIR = '①②③④⑤⑥⑦⑧⑨'


# ---------- 大問1 ----------
def t1(v, n):
    k = n // 2; s = ''.join(('' if i == 1 else '+' if i % 2 else '-') + co(i, v) for i in range(1, n + 1)); ck(sum(i if i % 2 else -i for i in range(1, n + 1)) == -k)
    g = '+'.join('(%s-%s)' % (co(i, v), co(i + 1, v)) for i in range(1, n, 2))
    return X(r'\(%s\) を計算しなさい。' % s, m('-%d%s' % (k, v)), [S('2つずつ組にする', pre='<p>%s</p>' % ' ＋ '.join(m(z) for z in g.split('+')), rows=[('=' + '+'.join(['(-%s)' % v] * k), 'どの組も −%s' % v), ('=-%d%s' % (k, v), '−%s が %d 個' % (v, k))])], 24)


def t2(r, *ns):
    cs = [math.isqrt(n // r) for n in ns]; ck(all(c * c * r == n for c, n in zip(cs, ns)))
    return X(r'\(%s\) を計算しなさい。' % '+'.join(r'\sqrt{%d}' % n for n in ns), m(r'%d\sqrt{%d}' % (sum(cs), r)), [
        S('それぞれ ○√%d の形にする' % r, [(r'\sqrt{%d}=\sqrt{%d\times%d}=%d\sqrt{%d}' % (n, c * c, r, c, r), '') for n, c in zip(ns, cs)]),
        S('√ の外の数をたす', [(r'%s=%d\sqrt{%d}' % ('+'.join(r'%d\sqrt{%d}' % (c, r) for c in cs), sum(cs), r), '√%d が %d 個' % (r, sum(cs)))])], 26)


def t3(a, b, c, d, u='x', v='y'):
    """(au+bv)(cu+dv)"""
    A, B1, B2, C = a * c, a * d, b * c, b * d; f = lambda p, q: '(%s%s)' % (co(p, u), sgn(q, v)); uv = u + v
    ck((a * 2 + b * 5) * (c * 2 + d * 5) == A * 4 + (B1 + B2) * 10 + C * 25)
    sq = lambda p, x, first=False: (co(p, x + '^{2}') if first else sgn(p, x + '^{2}'))
    return X(r'\(%s%s\) を展開しなさい。' % (f(a, b), f(c, d)), m(sq(A, u, True) + sgn(B1 + B2, uv) + sq(C, v)), [
        S('前の2つを、後ろの2つにそれぞれかける', [(sq(A, u, True) + sgn(B1, uv) + sgn(B2, uv) + sq(C, v), '4回かける'), ('=' + sq(A, u, True) + sgn(B1 + B2, uv) + sq(C, v), '%s の項をまとめる' % uv)])], 22)


def t4(p, q, s, u='x', v='y'):
    o = '+' if s > 0 else '-'
    return X(r'\(%d%s^{2}%s%d%s%s%d%s^{2}\) を因数分解しなさい。' % (p * p, u, o, 2 * p * q, u + v, '+', q * q, v), m('(%d%s%s%d%s)^{2}' % (p, u, o, q, v)), [
        S('両はしが2乗の形か調べる', [(r'%d%s^{2}=(%d%s)^{2}' % (p * p, u, p, u), '左はし'), (r'%d%s^{2}=(%d%s)^{2}' % (q * q, v, q, v), '右はし'), (r'%d%s=2\times%d%s\times%d%s' % (2 * p * q, u + v, p, u, q, v), 'まん中は「2×○×△」'), (r'(%d%s%s%d%s)^{2}' % (p, u, o, q, v), 'まん中の符号は %s' % ('＋' if s > 0 else '−'))])], 24)


def t5(a, b, p, q):
    L = math.lcm(a, b, q); A, B, C = L // a, L // b, L * p // q; x = Fr(C, A + B); ck(x / a + x / b == Fr(p, q))
    fin = r'x=\dfrac{%d}{%d}' % (C, A + B) + ('=' + F(x) if x.denominator != A + B else '')
    return X(r'方程式 \(\dfrac{x}{%d}+\dfrac{x}{%d}=\dfrac{%d}{%d}\) を解きなさい。' % (a, b, p, q), m('x=' + F(x)), [
        S('両辺に %d をかける' % L, [(r'%d\times\dfrac{x}{%d}+%d\times\dfrac{x}{%d}=%d\times\dfrac{%d}{%d}' % (L, a, L, b, L, p, q), '全部の項に %d' % L), (r'%s+%s=%d' % (co(A, 'x'), co(B, 'x'), C), '約分する'), (r'%dx=%d' % (A + B, C), ''), (fin, '')])], 28)


def t6(d1, d2, dc, k1, r1, n1, den1, n2, den2, cn, cd, k2, r2):
    """d1 x + d2 y = dc （×k1、そのあと ÷r1）／ n1x/den1 + n2y/den2 = cn/cd （×k2）"""
    a1, b1, c1 = [int(round(float(z) * k1)) for z in (d1, d2, dc)]; ck(all(z % r1 == 0 for z in (a1, b1, c1))); a, b, c = a1 // r1, b1 // r1, c1 // r1
    p, q, r = [Fr(z) * k2 / r2 for z in (Fr(n1, den1), Fr(n2, den2), Fr(cn, cd))]; ck(all(z.denominator == 1 for z in (p, q, r))); p, q, r = map(int, (p, q, r))
    ck(b == q); x = Fr(c - r, a - p); y = (r - p * x) / q; ck(Fr(d1) * x + Fr(d2) * y == Fr(dc) and Fr(n1, den1) * x + Fr(n2, den2) * y == Fr(cn, cd))
    f1 = r'%sx+%sy=%s' % (d1, d2, dc)
    row1 = r'%dx+%dy=%d' % (a1, b1, c1) + (r'\ \to\ %dx+%dy=%d' % (a, b, c) if r1 > 1 else '') + r'\ \cdots\text{①}'
    px = p * x
    return X(r'連立方程式 \(\begin{cases}%s\\[1mm]\dfrac{x}{%d}+\dfrac{y}{%d}=\dfrac{%d}{%d}\end{cases}\) を解きなさい。' % (f1, den1, den2, cn, cd), m(r'x=%s,\ y=%s' % (F(x), F(y))), [
        S('整数の式に直す', [(row1, '上の式×%d' % k1 + ('、%d でわる' % r1 if r1 > 1 else '')), (r'%s+%s=%d\ \cdots\text{②}' % (co(p, 'x'), co(q, 'y'), r), '下の式×%d' % k2)]),
        S('①−② で y を消す', [(r'%dx=%d' % (a - p, c - r), '%d−%d＝%d' % (c, r, c - r) if r >= 0 else ''), (r'x=%s' % F(x), '')]),
        S('x を ② に入れる', [(r'%s%s=%d' % (F(px), sgn(q, 'y'), r), ''), (r'%dy=%s' % (q, F(r - px)), ''), (r'y=%s' % F(y), '')])], 40)


def t7(*d):
    n = len(d); s = sorted(d); md = Fr(s[(n - 1) // 2] + s[n // 2], 2); mid = {(n - 1) // 2, n // 2}
    b = lambda i, z: '<b style="color:#c00000">%s</b>' % z if i in mid else str(z)
    t = tbl([str(i + 1) for i in range(n)], [[b(i, z) for i, z in enumerate(s)]], fs=11)
    st = [(r'\dfrac{%d+%d}{2}=%g' % (s[n // 2 - 1], s[n // 2], md), '%d番目と%d番目の平均' % (n // 2, n // 2 + 1))] if n % 2 == 0 else [(r'%d' % md, '%d番目がまん中' % (n // 2 + 1))]
    return X('10点満点のテストを%d人に行った結果は，次のようになりました。<br>「%s」<br>このデータの中央値を求めなさい。' % (n, '，'.join(map(str, d))), '%g 点' % md, [
        S('小さい順にならべる', None, '<p>上の段は「何番目か」。</p>' + t), S('まん中の値', st)], 26)


def t8(x, a, b, p):
    """1次 ax+b=a'、2次 x²+px+b'=0"""
    A = a * x + b; B = -(x * x + p * x); ck(x * x + p * x + B == 0); xs = '(%d)' % x if x < 0 else str(x)
    return X(r'1次方程式 \(%dx%s=a\) と2次方程式 \(x^{2}%s+b=0\) は，どちらも \(x=%d\) を解にもちます。\(a,\ b\) の値を求めなさい。' % (a, sgn(b), sgn(p, 'x'), x), m(r'a=%d,\ b=%d' % (A, B)), [
        S('1次方程式に x＝%s' % ja(x), [(r'%d\times%s%s=a' % (a, xs, sgn(b)), ''), (r'a=%d' % A, '')]),
        S('2次方程式に x＝%s' % ja(x), [(r'%s^{2}%s\times%s+b=0' % (xs, sgn(p), xs), ''), (r'%d%s+b=0' % (x * x, sgn(p * x)), ''), (r'b=%d' % B, '')])], 32)


def fig_zig(sl, L, ask, ex=False):
    """2本の平行線の間の折れ線。sl＝各線分の水平からの角、L＝横の長さ、ask＝聞く頂点（1〜）"""
    hs = [l * math.tan(rad(s)) for s, l in zip(sl, L)]; W, y0 = 262, 20; H_ = y0 + sum(hs) + 22; f = HFig(W, H_)
    p = [(70, y0)]
    for i, (l, h_) in enumerate(zip(L, hs)): p.append((p[-1][0] + (l if i % 2 == 0 else -l), p[-1][1] + h_))
    for y in (y0, p[-1][1]): f.line(12, y, W - 14, y, '#111', 2); f.arrow(W - 40, y, W - 14, y, '#111', 1.6)
    n = len(sl); side = lambda i: (W, p[i][1]) if i % 2 == 0 else (0, p[i][1])       # 線分 i の始点から見た水平の向き
    C = [BLU, '#c07000', RED, GRN]
    if ex:
        for q in p[1:-1]: f.line(12, q[1], W - 14, q[1], GRN, 1.4, '6 4')
        for i in range(n):
            for u, v, z in ((p[i], p[i + 1], side(i)), (p[i + 1], p[i], (0 if i % 2 == 0 else W, p[i + 1][1]))):
                f.add(angmark(u, v, z, 30, C[i], 1.7, label='%d°' % sl[i], lsize=12.5, lcolor=C[i], ldist=50 if sl[i] > 22 else 62))
    else:
        f.add(angmark(p[0], p[1], side(0), 26, '#111', 1.3, label='%d°' % sl[0], lsize=12.5, ldist=46 if sl[0] > 22 else 58))
        for i in range(1, n): f.add(angmark(p[i], p[i - 1], p[i + 1], 20, '#111', 1.3, label='∠x' if i == ask else '%d°' % (sl[i - 1] + sl[i]), lsize=12.5, ldist=40))
        f.add(angmark(p[n], p[n - 1], (0 if n % 2 else W, p[n][1]), 26, '#111', 1.3, label='%d°' % sl[-1], lsize=12.5, ldist=46 if sl[-1] > 22 else 58))
    f.poly(p, '#111', 2.2, 'none', close=False)
    return f.svg()


def t9(sl, L, ask):
    ans = sl[ask - 1] + sl[ask]; n = len(sl); body = []
    for i in range(1, ask): body.append((r'%d-%d=%d' % (sl[i - 1] + sl[i], sl[i - 1], sl[i]), '%d° の角の残り' % (sl[i - 1] + sl[i])))
    low = [(r'%d-%d=%d' % (sl[i - 1] + sl[i], sl[i], sl[i - 1]), '%d° の角の残り' % (sl[i - 1] + sl[i])) for i in range(n - 1, ask, -1)]
    return X(r'図で，上下の2本の直線は平行です。\(\angle x\) の大きさを求めなさい。', '%d°' % ans, [
        S('曲がる点に平行線（緑）をひく', None, '<p>平行線の<b>錯角は等しい</b>ので、同じ色の角は等しい。</p>', fig_zig(sl, L, ask, True), 62 if n < 4 else 84),
        S('分けた角をたす', body + low + [(r'%d+%d=%d' % (sl[ask - 1], sl[ask], ans), '∠x は2つの角の合計')])], 30, fig_zig(sl, L, ask), 46)


def fig_cone(r, l):
    f = HFig(200, 186); ap, c, rx, ry = (100, 14), (100, 150), 68, 15
    f.path('M%d,%d A%d,%d 0 0 0 %d,%d' % (c[0] - rx, c[1], rx, ry, c[0] + rx, c[1]), '#111', 2); f.path('M%d,%d A%d,%d 0 0 1 %d,%d' % (c[0] - rx, c[1], rx, ry, c[0] + rx, c[1]), '#777', 1.3, 'none', '4 3')
    f.line(*ap, c[0] - rx, c[1], '#111', 2); f.line(*ap, c[0] + rx, c[1], '#111', 2); f.dot(*c, r=3); f.text(c[0] - 11, c[1] + 4, 'O', 13)
    f.add(sunpo(ap, (c[0] + rx, c[1]), str(l), 14, BLU, 13)); f.line(*c, c[0] + rx, c[1], RED, 1.8); f.text(c[0] + rx / 2, c[1] - 8, str(r), 13, RED, bold=True)
    return f.svg()


def t10(r, l):
    ck(Fr(1, 2) * 2 * r * l == r * l)
    return X('図のような，底面の円の中心がOである円すいがあります。この円すいの表面積を求めなさい。', m(r'%d\pi' % (r * r + r * l)), [
        S('底面積と、底面の円周', [(r'\pi\times%d^{2}=%s\pi' % (r, r * r), '底面積'), (r'2\pi\times%d=%d\pi' % (r, 2 * r), '円周＝おうぎ形の弧（赤）')], fig=fig_cone_net(l, r), fw=46),
        S('側面積をたす', [(r'\dfrac{1}{2}\times%d\pi\times%d=%d\pi' % (2 * r, l, r * l), '½×弧の長さ×母線'), (r'%d\pi+%d\pi=%d\pi' % (r * r, r * l, r * r + r * l), '底面積＋側面積')])], 32, fig_cone(r, l), 36)


D1 = lambda: (NAME + '大問1', sheet(NAME + '大問1', '大問1', '本番 大問1 ⑴〜⑽ と同じ型', [
    K('⑴', '＋と−が交互の計算', '式の計算', '2つずつ組にする', t1, ('a', 6), ('y', 8), ('x', 12), ['× 組を 5 つと数える → ○ 項が 12 個なので組は 6 つ']),
    K('⑵', '√ のたし算', '平方根', '√ の中を小さくしてからたす', t2, (3, 12, 27, 48), (5, 20, 80, 125), (3, 12, 27, 75, 108), [r'× \(\sqrt{12+27+75+108}\) → ○ √ の中どうしはたせない']),
    K('⑶', '( )( ) の展開', '式の展開', '4回かける', t3, (1, 3, 2, 1), (3, -1, 1, 2, 'a', 'b'), (1, 3, 3, 1, 'a', 'b'), [r'× \(3a^{2}+3b^{2}\) → ○ まん中の \(ab\) と \(9ab\) を忘れない']),
    K('⑷', '(○±△)² の因数分解', '因数分解', '両はしが2乗の形', t4, (3, 2, 1), (2, 5, -1, 'a', 'b'), (3, 5, 1), [r'× \((9x+25y)^{2}\) → ○ 2乗する前の数は 3x と 5y']),
    K('⑸', '分数の1次方程式', '1次方程式', '分母の最小公倍数をかける', t5, (3, 4, 1, 2), (2, 5, 1, 3), (6, 9, 1, 4), ['× 右辺に 36 をかけ忘れる → ○ 両辺の全部の項にかける']),
    K('⑹', '小数・分数の連立方程式', '連立方程式', '整数の式に直してから', t6, ('0.7', '0.2', '1', 10, 1, 1, 2, 1, 5, 3, 5, 10, 1), ('0.5', '0.3', '1.1', 10, 1, 1, 3, 1, 2, 1, 3, 6, 1), ('1.25', '0.15', '1', 100, 5, 1, 3, 1, 5, 2, 3, 15, 1), ['× 右辺の 1 を 100 倍し忘れる → ○ 両辺に 100 をかける']),
    K('⑺', '中央値', 'データの活用', '小さい順にならべる', t7, (3, 7, 5, 9, 4, 8, 6, 2), (6, 2, 9, 7, 7, 4, 10, 5, 3), (4, 9, 6, 7, 3, 10, 7, 5, 2, 8), ['× ならべかえずにまん中の 3 と 10 を使う → ○ 必ず小さい順にならべてから']),
    K('⑻', '解から a, b を求める', '方程式の解', '解を代入する', t8, (2, 3, -1, 4), (-2, 4, 3, -3), (4, 3, -5, 5), ['× b＝36 → ○ 36＋b＝0 なので b は −36']),
    K('⑼', '折れ線と平行線の角', '平行線と角', '曲がる点ごとに平行線をひく', t9, ((35, 40), (105, 95), 1), ((45, 25, 30), (75, 120, 90), 2), ((20, 24, 18, 30), (125, 125, 130, 80), 2), ['× 角を全部たす → ○ 平行線で分けて、錯角でうつす']),
    K('⑽', '円すいの表面積', '円すいの表面積', '底面積 ＋ 側面積', t10, (2, 5), (3, 4), (2, 6), ['× 側面積 12π だけ答える → ○ 表面積は底面もふくむ']),
], '大問1 全10問。時間のめやす 20分'))


# ---------- 大問2 ----------
fx = lambda p, t='x': '%s^{2}%s' % (t, sgn(p, t)) if len(t) == 1 else '(%s)^{2}%s(%s)' % (t, sgn(p) if abs(p) != 1 else '+' if p > 0 else '-', t)
DF = lambda p: r'\(f(x)=%s\) とします。' % fx(p)


def u1(p, a, full=True):
    s = '(%d)' % a if a < 0 else str(a); v = a * a + p * a
    mid = {1: '+' + s, -1: '-' + s}.get(p, sgn(p) + r'\times' + s)
    return X((DF(p) if full else '') + r'\(f(%d)\) の値を求めなさい。' % a, str(v), [S('x を %s に置きかえる' % ja(a), [(r'f(%d)=%s^{2}%s' % (a, s, mid), ''), (r'=%d%s=%d' % (a * a, sgn(p * a), v), '')])], 20)


def u2(p, full=True):
    c = [1, 2 * p, p * p + p, p * p]     # x⁴, x³, x², x
    g = lambda x: x * x + p * x
    for x in (2, 3, 5): ck(g(g(x)) == c[0] * x ** 4 + c[1] * x ** 3 + c[2] * x * x + c[3] * x)
    pol = lambda cs: 'x^{4}' + ''.join(sgn(k, v) for k, v in zip(cs, ('x^{3}', 'x^{2}', 'x')) if k)
    return X((DF(p) if full else '') + r'\(f(f(x))\) を計算しなさい。', m(pol(c[1:])), [
        S('x に %s をまるごと入れる' % m(fx(p)), [(r'f(f(x))=%s' % fx(p, fx(p)), '')]),
        S('展開してまとめる', [(r'(%s)^{2}=%s' % (fx(p), pol([2 * p, p * p, 0])), 'まん中は 2×x²×%s' % ('x' if p == 1 else '(−x)' if p == -1 else '%dx' % p)), (r'%s(%s)=%s' % (sgn(p) if abs(p) != 1 else '+' if p > 0 else '-', fx(p), (sgn(p, 'x^{2}') + sgn(p * p, 'x')).lstrip('+')), ''), (r'f(f(x))=%s' % pol(c[1:]), 'たしてまとめる')])], 32)


def u3(p, b, c, full=True):
    """t＝x²+px として t²+bt+c＝0"""
    d = math.isqrt(b * b - 4 * c); ck(d * d == b * b - 4 * c); ts = sorted([(-b - d) // 2, (-b + d) // 2]); f = lambda v: '(t%s)' % sgn(-v); rows, sol = [], []
    for t in ts:
        D = p * p + 4 * t; e = r'%s%s=0' % (fx(p), sgn(-t)); r = math.isqrt(D) if D >= 0 else -1; ck(D >= 0)
        if r * r == D:
            xs = sorted({Fr(-p - r, 2), Fr(-p + r, 2)}); ck(all(x * x + p * x == t for x in xs)); g = ''.join('(x%s)' % sgn(int(-x)) for x in xs) if len(xs) == 2 else '(x%s)^{2}' % sgn(int(-xs[0]))
            rows.append([m('t=%d' % t), m(e) + '<br>' + m(g + '=0'), m('x=' + r',\ '.join(F(x) for x in xs))]); sol += [(float(x), F(x)) for x in xs]
        else:
            ck(D % 4 == 0 and p % 2 == 0); s = r'%d\pm\sqrt{%d}' % (-p // 2, D // 4); ck(all(abs(x * x + p * x - t) < 1e-9 for x in (-p / 2 + math.sqrt(D) / 2, -p / 2 - math.sqrt(D) / 2)))
            rows.append([m('t=%d' % t), m(e) + '<br>解の公式', m('x=' + s)]); sol.append((99, s))
    sol = r',\ '.join(z for _, z in sorted(sol))
    if full: q = r'\((%s)^{2}%s(%s)%s=0\) を解きなさい。' % (fx(p), sgn(b) if abs(b) != 1 else '+' if b > 0 else '-', fx(p), sgn(c)); r0 = []
    else: q = r'\(f(f(x))%sf(x)%s=0\) を満たす \(x\) をすべて求めなさい。' % (sgn(b - p), sgn(c)); r0 = [(r'(t^{2}%s)%s%s=0' % (sgn(p, 't'), sgn(b - p, 't'), sgn(c)), 'f(t)＝t²＋%dt' % p)]
    return X(q, m('x=' + sol), [
        S(('%s を t とおく' % m(fx(p))) if full else 'f(x) を t とおく', r0 + [(r't^{2}%s%s=0' % (sgn(b, 't'), sgn(c)), ''), (r'%s%s=0' % (f(ts[0]), f(ts[1])), ''), (r't=%d,\ %d' % tuple(ts), '')]),
        S('t を x の式にもどす', None, tbl(['t', 'x の方程式', '解'], rows, fs=10.5))], 44)


Q2 = r'\(f(x)=x^{2}+2x\) について，この式の \(x\) を 3 に置き換えると \(f(3)=3^{2}+2\times3=15\)，\(x\) を ☆ に置き換えると f(☆)＝☆²＋2☆ となります。'
D2 = lambda: (NAME + '大問2', sheet(NAME + '大問2', '大問2', '本番 大問2 ⑴〜⑶ と同じ型', [
    K('⑴', 'f( ) の値', '式の値', '( ) の中の数を入れる', u1, (1, 3), (-3, -2), (2, 4, False), [r'× \(4^{2}=8\) → ○ 4×4＝16']),
    K('⑵', 'f( f(x) ) の計算', '式の展開', 'f(x) をまるごと入れる', u2, (-1,), (3,), (2, False), [r'× \((x^{2}+2x)^{2}=x^{4}+4x^{2}\) → ○ まん中の \(4x^{3}\) を忘れない']),
    K('⑶', '同じ形を t とおく方程式', '2次方程式', '1つの文字でおきかえる', u3, (1, -8, 12), (-2, -2, -3), (2, -4, 3, False), ['× t＝1, 3 を答える → ○ 求めるのは x。t を x の式にもどす']),
], '大問2 全3問。時間のめやす 12分', (Q2 + '次の各問いに答えなさい。', '', 0)))


# ---------- 大問3 ----------
QC = lambda n: '%s の%d枚のカードから2枚を引きます。' % (', '.join(map(str, range(1, n + 1))), n)


def ptb(n, cond=None, sm=False):
    rows = []
    for a in range(1, n):
        r = ['<b>%d</b>' % a]
        for b in range(2, n + 1):
            v = '' if b <= a else str(a + b) if sm else '%d,%d' % (a, b)
            r.append('<b style="color:#c00000;background:#fff6b3">%s</b>' % v if v and cond and cond(a, b) else v)
        rows.append(r)
    return tbl(['小＼大'] + list(map(str, range(2, n + 1))), rows, fs=9 if n > 5 else 10.5)


def v1(n, full=True):
    c = len(list(combinations(range(n), 2)))
    return X((QC(n) if full else '') + '引いた2枚の組み合わせは，全部で何通りありますか。', '%d 通り' % c, [S('小さい順に書き出す', [(r'%s=%d' % ('+'.join(map(str, range(n - 1, 0, -1))), c), '1段目から順に数える')], ptb(n))], 30)


def v2(n, full=True):
    P_ = list(combinations(range(1, n + 1), 2)); ev = lambda a, b: a % 2 == 0 or b % 2 == 0; no = [z for z in P_ if not ev(*z)]; k = len(P_) - len(no); p = Fr(k, len(P_)); od = [i for i in range(1, n + 1) if i % 2]
    return X((QC(n) if full else '') + '引いた2枚の中に，偶数のカードがふくまれる確率を求めなさい。', m(F(p)), [
        S('ふくまれない組（2枚とも奇数）を数える', None, '<p>奇数は %s。2枚とも奇数の組は<br>%s の <b>%d通り</b>。</p>' % ('・'.join(map(str, od)), '、'.join('(%d, %d)' % z for z in no), len(no))),
        S('全体からひく', [(r'%d-%d=%d' % (len(P_), len(no), k), '偶数がふくまれる組'), (r'\dfrac{%d}{%d}' % (k, len(P_)) + ('=' + F(p) if p.denominator != len(P_) else ''), '')])], 32)


def v3(n, full=True):
    P_ = list(combinations(range(1, n + 1), 2)); e = lambda a, b: (a + b) % 2 == 0; t = lambda a, b: (a + b) % 3 == 0; ok = lambda a, b: e(a, b) or t(a, b)
    E_, T_, B_, K_ = [sum(1 for z in P_ if g(*z)) for g in (e, t, lambda a, b: e(a, b) and t(a, b), ok)]; ck(E_ + T_ - B_ == K_); p = Fr(K_, len(P_))
    return X((QC(n) if full else '') + '引いた2枚のカードの和が，偶数または3の倍数になる確率を求めなさい。', m(F(p)), [
        S('和の表をつくる', None, '<p>色のマス＝和が偶数か3の倍数。</p>' + ptb(n, ok, True)),
        S('数えて確率にする', [(r'%d+%d-%d=%d' % (E_, T_, B_, K_), '偶数＋3の倍数−両方（6の倍数）'), (r'\dfrac{%d}{%d}' % (K_, len(P_)) + ('=' + F(p) if p.denominator != len(P_) else ''), '')])], 40)


D3 = lambda: (NAME + '大問3', sheet(NAME + '大問3', '大問3', '本番 大問3 ⑴〜⑶ と同じ型', [
    K('⑴', '2枚の組み合わせの数', '場合の数', '小さい順に書き出す', v1, (4,), (6,), (7, False), ['× 7×6＝42 通り → ○ それは順番を区別した数。組み合わせは半分の 21']),
    K('⑵', '「ふくまれる」確率', '確率', '「ふくまれない」方を数えてひく', v2, (4,), (6,), (7, False), ['× 偶数2枚の組だけ数える → ○ 1枚でも偶数ならよい']),
    K('⑶', '「または」の確率', '確率', '重なりを1回ひく', v3, (4,), (6,), (7, False), ['× 重なりをひかない → ○ 和が 6・12 の組は、偶数にも3の倍数にも入っている']),
], '大問3 全3問。時間のめやす 15分', (QC(7) + '次の各問いに答えなさい。', '', 0)))


# ---------- 大問4 ----------
def fig_g4(k, t, lab=None, sq=False):
    k = float(k); y = k * t * t; xr, yr = (2.2 * t, 2.52 * t) if sq else (1.6 * t, 1.32 * y); cm = min(math.sqrt(yr / k) * .99, xr * .97)
    pl = Plane(205, 235, -xr, xr, -yr, yr, pad=12, ticks=False); pl.curve(lambda x: k * x * x, -cm, cm); pl.curve(lambda x: -k * x * x, -cm, cm)
    A, B, C, D = (t, y), (t, -y), (-t, y), (-t, -y); pt = lambda z: (pl.X(z[0]), pl.Y(z[1])); q = [pt(z) for z in (A, B, D, C)]
    if lab: pl.add(poly(q, YEL, 'none', 0, 0.6))
    pl.add(poly(q, 'none', '#111', 1.8))
    for z, n, dx, dy in ((A, 'A', 11, -4), (B, 'B', 11, 7), (C, 'C', -11, -4), (D, 'D', -11, 7)): pl.pt(z, n, dx=dx, dy=dy, size=13)
    if lab: pl.add(sunpo(pt(B), pt(D), lab[0], 13, BLU, 12) + sunpo(pt(D), pt(C), lab[1], 24, RED, 12))
    return pl.svg()


ky = lambda k, s='': s + ('' if Fr(k) == 1 else F(k)) + 'x^{2}'
Q4 = lambda k: r'2つの放物線 \(y=%s\) と \(y=%s\) の上に4点A，B，C，Dがあります。点Aの \(x\) 座標，\(y\) 座標は正の数で，点Aと \(x\) 軸について対称な点をB，\(y\) 軸について対称な点をC，原点について対称な点をDとします。' % (ky(k), ky(k, '-'))
kt_ = lambda k, v='t^{2}': ('' if k == 1 else F(k)) + v


def w1(k, x, full=True):
    k = Fr(k); y = k * x * x; ck(y.denominator == 1); y = int(y); s = (2 * x + 2 * y) * 2
    return X((Q4(k) if full else '') + r'点Aの \(x\) 座標が %d のとき，四角形ABDCの4辺の長さの和を求めなさい。' % x, str(s), [
        S('A の座標 → 横とたて', [(r'y=%s%d^{2}=%d' % ('' if k == 1 else F(k) + r'\times', x, y), 'A は（%d，%d）' % (x, y)), (r'\text{横}=%d\times2=%d' % (x, 2 * x), 'A から C まで'), (r'\text{たて}=%d\times2=%d' % (y, 2 * y), 'A から B まで')], fig=fig_g4(k, x, (str(2 * x), str(2 * y))), fw=38),
        S('長方形のまわりの長さ', [(r'(%d+%d)\times2=%d' % (2 * x, 2 * y, s), '（横＋たて）×2')])], 32, fig_g4(k, x) if full else '', 36)


def w2(k, full=True):
    k = Fr(k); t = 1 / k; ck(2 * t == 2 * k * t * t); a = m(r'\left(%s,\ %s\right)' % (F(t), F(t))) if t.denominator > 1 else m(r'(%s,\ %s)' % (F(t), F(t)))
    n = k.denominator; k2 = 2 * k
    return X((Q4(k) if full else '') + '四角形ABDCが正方形となるとき，点Aの座標を求めなさい。', a, [
        S('A の x 座標を t とする', [(r'\text{横}=2t', 'A から C まで'), (r'\text{たて}=%s' % kt_(k2), 'A の y 座標 %s の2倍' % m(kt_(k)))], fig=fig_g4(k, float(t), ('2t', 'たて'), True), fw=38),
        S('横＝たて の方程式', [(r'%s=2t' % kt_(k2), '正方形は辺が等しい'), (r'%s=0' % ((kt_(k, 't^{2}')) + '-t' if n == 1 else 't^{2}-%dt' % n), '整理して左辺へ'), (r't=0,\ %s' % F(t), 't は正の数 → t＝%s' % m(F(t)))])], 34, fig_g4(k, float(t), None, True) if full else '', 36)


def solve(k, s):
    """4kt²+4t＝s を t²+pt−q＝0 にして解く → (行, 答えの LaTeX)"""
    p, q = 1 / Fr(k), Fr(s) / (4 * Fr(k)); ck(p.denominator == 1 and q.denominator == 1); p, q = int(p), int(q); D = p * p + 4 * q; r = math.isqrt(D); rows = [(r't^{2}%s-%d=0' % (sgn(p, 't'), q), '')]
    if r * r == D:
        a, b = (-p - r) // 2, (-p + r) // 2; rows.append((r'(t%s)(t%s)=0' % (sgn(-a), sgn(-b)), '')); an = str(b); v = b; rows.append((r't=%d,\ %d' % (a, b), 't は正の数'))
    elif D % 4 == 0: ck(p % 2 == 0); an = r'-%d+\sqrt{%d}' % (p // 2, D // 4); v = -p / 2 + math.sqrt(D) / 2; rows.append((r't=-%d\pm\sqrt{%d}' % (p // 2, D // 4), '解の公式。t は正の数'))
    else: an = r'\dfrac{-%d+\sqrt{%d}}{2}' % (p, D); v = (-p + math.sqrt(D)) / 2; rows.append((r't=\dfrac{-%d\pm\sqrt{%d}}{2}' % (p, D), '解の公式。t は正の数'))
    ck(abs(4 * float(k) * v * v + 4 * v - s) < 1e-9 and v > 0)
    return rows, an


def w3(k, s, d=None):
    """d なし：4辺の和が s。d あり：正方形の和 s との差が d"""
    k = Fr(k); w = r'(2t+%s)\times2=%s+4t' % (kt_(2 * k), kt_(4 * k))
    if d is None:
        r, an = solve(k, s)
        return X(Q4(k) + r'四角形ABDCの4辺の長さの和が %d のとき，点Aの \(x\) 座標を求めなさい。' % s, m(an), [
            S('4辺の和を t で表す', [(w, '横 2t、たて %s' % m(kt_(2 * k)))]), S('方程式を解く', [(r'%s+4t=%d' % (kt_(4 * k), s), '')] + r)], 36, fig_g4(k, 1.5), 36)
    r1, a1 = solve(k, s + d); r2, a2 = solve(k, s - d)
    return X('⑵で求めた正方形と，四角形ABDCの4辺の長さの和をくらべると，その差が %d になりました。このとき，点Aの \\(x\\) 座標をすべて求めなさい。' % d, m(a2 + r',\ ' + a1), [
        S('4辺の和を t で表す', [(r'%s\times4=%d' % (F(2 / k), s), '⑵の正方形（1辺 %s）' % ja(int(2 / k))), (w, '四角形ABDC')]),
        S('和が %d＋%d＝%d のとき' % (s, d, s + d), [(r'%s+4t=%d' % (kt_(4 * k), s + d), '')] + r1), S('和が %d−%d＝%d のとき' % (s, d, s - d), [(r'%s+4t=%d' % (kt_(4 * k), s - d), '')] + r2)], 44)


D4 = lambda: (NAME + '大問4', sheet(NAME + '大問4', '大問4', '本番 大問4 ⑴〜⑶ と同じ型', [
    K('⑴', '対称な点でできる長方形', '関数 y＝ax²', '対称な点までの長さは2倍', w1, (1, 3), (2, 2), (Fr(1, 2), 6, False), ['× 横 6、たて 18 で計算 → ○ 辺は A から C、A から B まで。2倍の長さ']),
    K('⑵', '正方形になるとき', '関数と図形', '横の長さ＝たての長さ', w2, (2,), (Fr(1, 3),), (Fr(1, 2), False), [r'× \(\frac12t^{2}=2t\) → ○ たては A から B まで。y 座標の2倍']),
    K('⑶', '4辺の長さの和から t を求める', '2次方程式の利用', '差 → 大きい場合と小さい場合', w3, (1, 24), (1, 12), (Fr(1, 2), 16, 4), ['× 和が 20 の場合だけ → ○ 「差が 4」は大きい場合も小さい場合もある', '× − の方の解も答える → ○ A の x 座標は正の数'], hint='4辺の長さの和から x 座標を求める'),
], '大問4 全3問。時間のめやす 18分', (Q4(Fr(1, 2)) + '次の各問いに答えなさい。', fig_g4(Fr(1, 2), 3), 40)))


# ---------- 大問5 ----------
def fig_t5(p, q, mode=0):
    """AF：FG＝p：q。D は AB の中点。AD＝DB＝p、DH＝q、BG：GC＝(p−q)：q"""
    gx = 6 * (p - q) / p; g = G(-0.9, 6.9, -0.9, 7.6, 205, pad=6); A, B, C = (gx, 7), (0, 0), (6, 0); D, Gp, F_ = (gx / 2, 3.5), (gx, 0), (gx, 7 * q / (p + q))
    ck(abs((F_[0] - D[0]) * (C[1] - D[1]) - (F_[1] - D[1]) * (C[0] - D[0])) < 1e-9)          # F は CD の上
    u = F_[1] / F_[0]; v = 7 / (gx - 6); ex = -v * 6 / (u - v); E_ = (ex, u * ex); Hh = (gx * (p - q) / (2 * p), 7 * (p - q) / (2 * p)); s = ''
    if mode == 1: s += poly([g(A), g(Hh), g(Gp)], YEL, 'none', 0)
    if mode == 2: s += poly([g(B), g(C), g(D)], '#d6ecff', 'none', 0)
    if mode == 3: s += poly([g(A), g(B), g(Gp)], YEL, 'none', 0) + poly([g(B), g(F_), g(Gp)], '#ffb3b3', 'none', 0)
    s += poly([g(A), g(B), g(C)], 'none', '#000', 1.8) + line(g(A), g(Gp), '#000', 1.4) + line(g(C), g(D), '#000', 1.4) + line(g(B), g(E_), '#000', 1.4)
    if mode in (1, 2): s += line(g(Gp), g(Hh), RED, 2.2, '5 3') + text((g(Hh)[0] - 10, g(Hh)[1] - 3), 'H', 13, RED)
    if mode == 1: s += line(g(D), g(F_), RED, 2.2)
    if mode == 2: s += sunpo(g(D), g(A), str(p), 26, BLU, 12) + sunpo(g(Hh), g(D), str(q), 26, RED, 12) + sunpo(g(B), g(Hh), str(p - q), 26, RED, 12)
    if mode in (1, 3): s += sunpo(g(A), g(F_), CIR[p - 1], 11, BLU, 12) + sunpo(g(F_), g(Gp), CIR[q - 1], 11, BLU, 12)
    if mode == 3: s += sunpo(g(Gp), g(B), CIR[p - q - 1], 22, BLU, 12) + sunpo(g(C), g(Gp), CIR[q - 1], 22, BLU, 12)
    for z, n, dx, dy in ((A, 'A', 0, -9), (B, 'B', -9, 8), (C, 'C', 9, 8), (D, 'D', -10, -4), (E_, 'E', 10, -3), (F_, 'F', -8, -9), (Gp, 'G', 0, 13)): s += text((g(z)[0] + dx, g(z)[1] + dy), n, 13)
    return g.svg(s)


Q5 = lambda p, q: '△ABCがあり，辺ABの中点をD，辺AC上の点をE，BEとCDの交点をF，直線AFと辺BCの交点をGとすると，AF：FG＝%d：%d です。' % (p, q)


def y1(p, q, full=True):
    return X((Q5(p, q) if full else '') + '点Gを通り辺CDに平行な直線と，辺ABの交点をHとします。AD：DHを求めなさい。', '%d：%d' % (p, q), [
        S('△AHG で DF∥HG を使う', [(r'\text{AD}:\text{DH}=\text{AF}:\text{FG}=%d:%d' % (p, q), '平行線は2辺を同じ比に分ける')], '<p>F は CD の上の点なので、DF∥HG。</p>', fig_t5(p, q, 1), 44)], 26, fig_t5(p, q) if full else '', 38)


def y2(p, q, full=True):
    return X((Q5(p, q) if full else '') + 'BG：GCを，もっとも簡単な整数の比で表しなさい。', '%d：%d' % (p - q, q), [
        S('AB の上の長さを数でそろえる', [(r'\text{DB}=\text{AD}=%d' % p, 'D は AB の中点'), (r'\text{BH}=%d-%d=%d' % (p, q, p - q), 'DB から DH をひく')], '' if not full else '<p>G を通り CD に平行な直線をひき、AB との交点を H とする。AD：DH＝%d：%d。</p>' % (p, q), fig_t5(p, q, 2), 44),
        S('△BCD で HG∥DC を使う', [(r'\text{BG}:\text{GC}=\text{BH}:\text{HD}=%d:%d' % (p - q, q), '')])], 30, fig_t5(p, q) if full else '', 38)


def y3(p, q, T, full=True):
    a = Fr(T * (p - q), p); b = a * Fr(q, p + q); ck(b == Fr(T) * (p - q) / p * q / (p + q))
    return X((Q5(p, q) if full else '') + '△ABCの面積が %d のとき，△BFGの面積を求めなさい。' % T, m(F(b)), [
        S('△ABG を求める', [(r'\triangle\text{ABG}=%d\times\dfrac{%d}{%d}=%s' % (T, p - q, p, F(a)), 'BG は BC の %d分の%d' % (p, p - q))], '<p>高さが同じ → 面積の比＝底辺の比。BG：GC＝%d：%d。</p>' % (p - q, q), fig_t5(p, q, 3), 44),
        S('△BFG を求める', [(r'\triangle\text{BFG}=%s\times\dfrac{%d}{%d}=%s' % (F(a), q, p + q, F(b)), 'FG は AG の %d分の%d' % (p + q, q))])], 34, fig_t5(p, q) if full else '', 38)


D5 = lambda: (NAME + '大問5', sheet(NAME + '大問5', '大問5', '本番 大問5 ⑴〜⑶ と同じ型', [
    K('⑴', '平行な線をひいて比を求める', '平行線と線分の比', '△AHG の中の平行線', y1, (4, 1), (3, 2), (5, 2, False), ['× AD：AH＝5：2 → ○ AF：FG に対応するのは AD：DH']),
    K('⑵', '底辺を分ける比', '平行線と線分の比', '△BCD の中の平行線', y2, (4, 1), (3, 2), (5, 2, False), ['× BH を 5 のままにする → ○ BH は DB（5）から DH（2）をひいた 3']),
    K('⑶', '三角形の面積の比', '面積の比', '高さが同じ → 底辺の比', y3, (4, 1, 40), (3, 2, 30), (5, 2, 35, False), ['× FG を AG の 5分の2 とする → ○ AG 全体は 5＋2＝7。FG はその 7分の2']),
], '大問5 全3問。時間のめやす 15分', (Q5(5, 2) + '次の各問いに答えなさい。', fig_t5(5, 2), 42)))


# ---------- 大問6 ----------
def fig_cu(mode=0, lab=''):
    """0＝球の入った立方体、1＝立体P、2＝まん中の正方形に色"""
    f = HFig(235, 225); a, dx, dy = 118, 52, -42; x0, y0 = 26, 202
    E_, F_, B, A = (x0, y0), (x0 + a, y0), (x0 + a, y0 - a), (x0, y0 - a); Hh, Gp, C, D = [(p[0] + dx, p[1] + dy) for p in (E_, F_, B, A)]
    cen = lambda *ps: (sum(p[0] for p in ps) / len(ps), sum(p[1] for p in ps) / len(ps))
    T, U = cen(A, B, C, D), cen(E_, F_, Gp, Hh); r4 = [cen(A, B, F_, E_), cen(B, C, Gp, F_), cen(D, C, Gp, Hh), cen(A, D, Hh, E_)]; O = cen(A, Gp)
    if mode == 0: f.circle(O[0], O[1], a / 2 + 9, '#111', 1.6, 'none')
    if mode == 2: f.poly(r4, 'none', 0, YEL)
    f.poly([E_, F_, B, A], '#111', 2); f.poly([F_, Gp, C, B], '#111', 2); f.poly([A, B, C, D], '#111', 2)
    for p, q in ((E_, Hh), (Hh, Gp), (Hh, D)): f.line(*p, *q, '#777', 1.2, '4 3')
    if mode:
        for p in r4: f.line(*T, *p, RED, 1.8); f.line(*U, *p, RED, 1.8)
        f.poly(r4, BLU if mode == 2 else RED, 2)
        for p in [T, U] + r4: f.dot(*p, r=3, c=RED)
    for p, n, ddx, ddy in ((A, 'A', -10, -2), (B, 'B', 10, 10), (C, 'C', 10, -4), (D, 'D', -4, -10), (E_, 'E', -10, 6), (F_, 'F', 8, 10), (Gp, 'G', 10, 2), (Hh, 'H', 9, 11)): f.text(p[0] + ddx, p[1] + ddy, n, 13)
    if lab: f.add(sunpo(F_, E_, str(lab), 13, '#333', 13))
    return f.svg()


def fig_se(a, top=False):
    f = HFig(180, 182); x0, y0, w = 30, 24, 120; f.poly([(x0, y0), (x0 + w, y0), (x0 + w, y0 + w), (x0, y0 + w)], '#111', 1.8); c = (x0 + w / 2, y0 + w / 2)
    if top:
        q = [(c[0], y0), (x0 + w, c[1]), (c[0], y0 + w), (x0, c[1])]; f.poly(q, BLU, 2.2, YEL); f.line(*q[0], *q[2], RED, 1.8, '5 3'); f.line(*q[3], *q[1], RED, 1.8, '5 3'); f.text(c[0], 13, '真上から見た図', 12)
        f.text(c[0] + 11, c[1] - 24, str(a), 13, RED, bold=True); f.text(c[0] - 26, c[1] - 8, str(a), 13, RED, bold=True)
    else: f.circle(*c, w / 2, RED, 2, YEL); f.dot(*c, r=3); f.line(*c, x0 + w, c[1], BLU, 2.2); f.text(c[0] + w / 4, c[1] - 8, '半径', 12, BLU)
    f.add(sunpo((x0 + w, y0 + w), (x0, y0 + w), str(a), 14, '#333', 13))
    return f.svg()


QB = lambda a: '1辺の長さが %d の立方体ABCD−EFGHの内部に，6つの面とそれぞれ1点で接する球があります。' % a


def z1(a, full=True):
    return X((QB(a) if full else '') + '球の半径を求めなさい。', m(F(Fr(a, 2))), [S('まん中で切った図で考える', [(r'\text{直径}=%d' % a, '立方体の1辺と同じ'), (r'\text{半径}=%s' % F(Fr(a, 2)), '直径の半分')], '<p>球は、向かい合う面の両方にふれている。</p>', fig_se(a), 36)], 22, fig_cu(0, a) if full else '', 36)


def z2(r, full=True):
    r = Fr(r); v = Fr(4, 3) * r ** 3; rs = F(r); c3 = r'\left(%s\right)^{3}' % rs if r.denominator > 1 else rs + '^{3}'
    vt = (r'\dfrac{%d}{%d}\pi' % (v.numerator, v.denominator) if v.denominator > 1 else '%d\\pi' % v)
    return X((r'半径 \(%s\) の球の体積を求めなさい。' % rs) if full else '球の体積を求めなさい。', m(vt), [S('公式に r＝%s を入れる' % m(rs), [(r'\dfrac{4}{3}\pi\times%s' % c3, '球の体積＝3分の4×π×r³'), (r'=\dfrac{4}{3}\pi\times%s' % F(r ** 3), '%s を3回かける' % m(rs)), ('=' + vt, '約分' if (4 * r ** 3 / 3).denominator != 3 else '')])], 24)


def z3s(d, h):
    s = Fr(d * d, 2); v = s * h / 3
    f = HFig(210, 190); A, B, C, D, O = (18, 140), (105, 176), (192, 140), (105, 104), (105, 16); c = (105, 140)
    f.poly([A, B, C, D], 'none', 0, YEL)
    for p, q in ((A, B), (B, C), (O, A), (O, B), (O, C)): f.line(*p, *q, '#111', 2)
    for p, q in ((A, D), (D, C), (O, D)): f.line(*p, *q, '#777', 1.2, '4 3')
    f.line(*A, *C, RED, 1.8, '5 3'); f.line(*B, *D, RED, 1.8, '5 3'); f.line(*O, *c, BLU, 1.8, '5 3'); f.text(60, 131, str(d), 13, RED, bold=True); f.text(116, 158, str(d), 13, RED, bold=True); f.text(95, 78, str(h), 13, BLU, bold=True)
    return X('底面が，対角線の長さがどちらも %d の正方形で，高さが %d の正四角すいがあります。この体積を求めなさい。' % (d, h), m(F(v)), [
        S('底面の正方形の面積', [(r'\dfrac{1}{2}\times%d\times%d=%s' % (d, d, F(s)), '½×対角線×対角線')]), S('四角すいの体積', [(r'\dfrac{1}{3}\times%s\times%d=%s' % (F(s), h, F(v)), '⅓×底面積×高さ')])], 34, f.svg(), 36)


def z3(a, full=True):
    s, h = Fr(a * a, 2), Fr(a, 2); one = s * h / 3; ck(2 * one == Fr(a ** 3, 6))
    q = '1辺の長さが %d の立方体があります。6つの面のまん中の点を頂点とする立体Pの体積を求めなさい。' % a if full else '球と立方体の6つの接点を頂点とする立体Pの体積を求めなさい。'
    return X(q, m(F(2 * one)), [
        S('上下2つの四角すいに分ける', None, '<p>まん中の正方形（黄色）を底面とする四角すいが、上と下に2つ。高さは %d の半分で <b>%s</b>。</p>' % (a, m(F(h))), fig_cu(2, a), 42),
        S('まん中の正方形の面積', [(r'\dfrac{1}{2}\times%d\times%d=%s' % (a, a, F(s)), '½×対角線×対角線')], fig=fig_se(a, True), fw=34),
        S('四角すい2つ分の体積', [(r'\dfrac{1}{3}\times%s\times%s=%s' % (F(s), F(h), F(one)), '1つ分'), (r'%s\times2=%s' % (F(one), F(2 * one)), '上下2つ')])], 44, fig_cu(1, a) if full else '', 38)


D6 = lambda: (NAME + '大問6', sheet(NAME + '大問6', '大問6', '本番 大問6 ⑴〜⑶ と同じ型', [
    K('⑴', '立方体にぴったり入る球', '球', '直径＝立方体の1辺', z1, (6,), (5,), (4, False), ['× 半径 4 → ○ 4 は直径。半径はその半分']),
    K('⑵', '球の体積', '球の体積', '公式に入れる', z2, (3,), (Fr(3, 2),), (2, False), [r'× 表面積の公式 \(4\pi r^{2}\) を使う → ○ 体積は \(\frac43\pi r^{3}\)']),
    K('⑶', '四角すいの体積と、面のまん中を結んだ立体', '角すいの体積', '上下2つの四角すいに分ける', lambda *p: z3s(*p) if len(p) == 2 and p[1] is not False else z3(*p), (6, 5), (2,), (4, False), ['× まん中の正方形の面積を 16 とする → ○ 対角線が 4 なので面積は 8']),
], '大問6 全3問。時間のめやす 15分', (QB(4) + '次の各問いに答えなさい。', fig_cu(0, 4), 42)))
D = {1: D1, 2: D2, 3: D3, 4: D4, 5: D5, 6: D6}
TITLES = {1: '小問集合（式の計算・平方根・連立方程式・中央値・平行線と角・円すい）', 2: 'f(x)（式の置きかえと2次方程式）', 3: '2枚のカードと確率', 4: '2つの放物線と長方形', 5: '平行線と線分の比・面積の比', 6: '立方体に入る球と、面のまん中を結んだ立体'}
