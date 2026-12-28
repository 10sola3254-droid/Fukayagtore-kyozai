# -*- coding: utf-8 -*-
"""本庄東 2026年度 第2回 数学 類題プリント（大問1〜6）"""
from hc import *   # noqa
from itertools import product
from h2026_1 import rt
NAME = '本庄東 2026 第2回 数学 類題プリント　'
sgn = lambda v, z='': ('+' if v > 0 else '-') + ('' if abs(v) == 1 and z else str(abs(v))) + z
ja = lambda v: str(v).replace('-', '−')


# ---------- 大問1 ----------
def t1(a, b, c, p, d, q):
    u, v = (b - c) ** p, (-d) ** q; f = Fr(u, v); ans = a * a - f; ck(ans == a * a - Fr((b - c) ** p, (-d) ** q))
    return X(r'\(%d^{2}-(%d-%d)^{%d}\div(-%d)^{%d}\) を計算しなさい。' % (a, b, c, p, d, q), m(F(ans)), [
        S('( ) の中と累乗を先に計算する', [(r'%d^{2}=%d' % (a, a * a), ''), (r'(%d-%d)^{%d}=%d^{%d}=%d' % (b, c, p, b - c, p, u), '( ) の中が先'), (r'(-%d)^{%d}=%d' % (d, q, v), '− が%d個で %s' % (q, '＋' if v > 0 else '−'))]),
        S('わり算を分数にして、ひく', [(r'%d-%s' % (a * a, r'\dfrac{%d}{%d}' % (u, v) if v > 0 else r'\left(-\dfrac{%d}{%d}\right)' % (u, -v)), 'わり算はひき算より先'), (r'=%d%s%s' % (a * a, '-' if f > 0 else '+', F(abs(f))), '約分'), (r'=\dfrac{%d}{%d}%s%s=%s' % (a * a * f.denominator, f.denominator, '-' if f > 0 else '+', F(abs(f)), F(ans)), '通分')])], 26)


def t2(p, q, r, s, t):
    """x−py＝q、x−(y−r)/s＝t"""
    k = s * t - r; y = Fr(k - s * q, s * p - 1); x = p * y + q; ck(x - Fr(y - r, 1) / s == t)
    return X(r'連立方程式 \(\begin{cases}x-%dy=%d\\x-\dfrac{y-%d}{%d}=%d\end{cases}\) を解きなさい。' % (p, q, r, s, t), m('x=%s,\\ y=%s' % (F(x), F(y))), [
        S('下の式の分母をはらう', [(r'%dx-(y-%d)=%d' % (s, r, s * t), '両辺に %d をかける' % s), (r'%dx-y=%d\ \cdots\text{②}' % (s, k), '−(y−%d)＝−y＋%d' % (r, r))]),
        S('上の式を x＝ にして代入する', [(r'x=%dy+%d\ \cdots\text{①}' % (p, q), ''), (r'%d(%dy+%d)-y=%d' % (s, p, q, k), '②の x に入れる'), (r'%dy=%d' % (s * p - 1, k - s * q), ''), (r'y=%s' % F(y), '')]),
        S('①に入れて x を求める', [(r'x=%d\times%s+%d=%s' % (p, F(y) if y > 0 else r'\left(%s\right)' % F(y), q, F(x)), '')])], 38)


def t3(g_, a, b):
    s, t = a + b, a * b; f = lambda v: '(x%s)' % sgn(v)
    return X(r'\(%dx^{2}%s%s\) を因数分解しなさい。' % (g_, sgn(g_ * s, 'x'), sgn(g_ * t)), m('%d%s%s' % (g_, f(a), f(b))), [
        S('%d でくくってから公式を使う' % g_, [(r'%d(x^{2}%s%s)' % (g_, sgn(s, 'x'), sgn(t)), '共通な数 %d でくくる' % g_), (r'=%d%s%s' % (g_, f(a), f(b)), 'かけて %s、たして %s' % (ja(t), ja(s)))])], 22)


def t4(v):
    r = round(math.sqrt(v), 4); ck(abs(r * r - v) < 1e-9)
    return X('%g の平方根を求めなさい。' % v, m(r'\pm%g' % r), [S('2乗して %g になる数をさがす' % v, [(r'%g\times%g=%g' % (r, r, v), '%d²＝%d、小数点は2けた' % (round(r * 10), round(v * 100))), (r'(-%g)\times(-%g)=%g' % (r, r, v), '− の数も2乗すると ＋')])], 18)


def t5(p, W, s, w):
    a = Fr(W * p, 100); tot = W + s + w; c = Fr(a + s, tot) * 100; ck(a.denominator == 1 and c.denominator == 1)
    return X('濃度が %d％の食塩水 %d g に，食塩 %d g と水 %d g を入れてよく混ぜました。できた食塩水の濃度を求めなさい。' % (p, W, s, w), '%d％' % c, [
        S('食塩と全体の重さを出す', [(r'\text{食塩}\quad %d\times\dfrac{%d}{100}+%d=%d' % (W, p, s, a + s), 'はじめの %d g と 入れた %d g' % (a, s)), (r'\text{全体}\quad %d+%d+%d=%d' % (W, s, w, tot), '食塩も全体に入る')]),
        S('濃度の公式', [(r'\dfrac{%d}{%d}\times100=%d' % (a + s, tot, c), r'食塩÷全体×100 の形'.replace('食塩÷全体×100 の形', '食塩が全体のどれだけか'))])], 28)


def t6(data, lo):
    n = len(data) + 1; b = sorted(data)
    med = lambda z: Fr(sorted(z)[n // 2]) if n % 2 else Fr(sorted(z)[n // 2 - 1] + sorted(z)[n // 2], 2)
    M = med(data + [lo]); ck(all(med(data + [z]) == M for z in range(lo, 60))); a = M * n - sum(data)
    ck(a >= lo and a.denominator == 1); d = lambda q: '%g' % float(q)
    mid = '%d番目の %d' % (n // 2 + 1, b[n // 2]) if n % 2 else '%d番目と%d番目の平均' % (n // 2, n // 2 + 1)
    return X('次の%dつのデータは，平均値と中央値が等しい。\\(a\\) の値を求めなさい。ただし，\\(a\\geqq%d\\) とする。<br>%s, \\(a\\)' % (n, lo, ', '.join(map(str, data))), m('a=%d' % a), [
        S('小さい順にならべて中央値を決める', [(r'%s,\ (a)' % ',\\ '.join(map(str, b)), 'a は %d 以上なので右の方' % lo), (r'\text{中央値}=%s' % (d(M) if n % 2 else r'\dfrac{%d+%d}{2}=%s' % (b[n // 2 - 1], b[n // 2], d(M))), mid)]),
        S('平均値＝%s の式をつくる' % d(M), [(r'\dfrac{%d+a}{%d}=%s' % (sum(data), n, d(M)), 'a 以外の合計は %d' % sum(data)), (r'%d+a=%d' % (sum(data), M * n), '両辺に %d をかける' % n), (r'a=%d' % a, '')])], 30)


def t7(k):
    ks = '' if k == 1 else str(k); d = {}
    for a, b in product(range(1, 7), repeat=2):
        if math.isqrt(k * a * b) ** 2 == k * a * b: d.setdefault(a * b, []).append((a, b))
    n = sum(map(len, d.values())); p = Fr(n, 36)
    return X(r'さいころを2回ふり，1回目に出た目を \(a\)，2回目に出た目を \(b\) とします。\(\sqrt{%sab}\) が整数となる確率を求めなさい。' % ks, m(F(p)), [
        S('√ がはずれる ab をさがす', None, tbl([m('ab'), m('%sab' % ks), '(a, b)', '通り'] if k > 1 else [m('ab'), '(a, b)', '通り'], [([str(z)] + (['%d＝%d²' % (k * z, math.isqrt(k * z))] if k > 1 else []) + ['、'.join('(%d, %d)' % t for t in v), str(len(v))]) for z, v in sorted(d.items())], fs=9.5)),
        S('確率', [(r'\dfrac{%d}{36}=%s' % (n, F(p)), '全部で 6×6＝36 通り')])], 30)


def t8(mm, n):
    r = [x for x in range(-20, 21) if x * x == mm * x + n]; ck(len(r) == 2)
    p = '%s,\\ %s' % tuple('(%d,\\ %d)' % (x, x * x) for x in r); f = lambda v: '(x%s)' % sgn(-v)
    ymax = max(x * x for x in r) * 1.2; w = max(abs(r[0]), abs(r[1])) * 2.4 + .8
    pl = Plane(170, 170, -w, w, -ymax * .12, ymax, pad=8); pl.curve(lambda x: x * x, -math.sqrt(ymax), math.sqrt(ymax))
    xs = [x for x in (-w * .95, w * .95)]; ys = [min(max(mm * x + n, -ymax * .1), ymax) for x in xs]; xs = [(y - n) / mm for y in ys]
    pl.seg((xs[0], ys[0]), (xs[1], ys[1]), BLU, 2)
    for x in r: pl.pt((x, x * x), '(%s, %d)' % (ja(x), x * x), dx=26 if x > 0 else -26, dy=4, c=RED, size=12)
    return X(r'直線 \(y=%s\) と放物線 \(y=x^{2}\) の交点の座標をすべて求めなさい。' % lin(mm, n), m(p), [
        S('y を等しいとおく', [(r'x^{2}=%s' % lin(mm, n), ''), (r'x^{2}%s%s=0' % (sgn(-mm, 'x'), sgn(-n)), '左辺に集める'), (r'%s%s=0' % (f(r[0]), f(r[1])), ''), (r'x=%d,\ %d' % tuple(r), '')], fig=pl.svg(), fw=42),
        S('y 座標を求める', [(r'x=%d\ \to\ y=%d' % (x, x * x), 'y＝x² に入れる' if i == 0 else '') for i, x in enumerate(r)])], 30)


def fig_chord(r, c, ex=False):
    g = G(-1.15, 1.15, -1.25, 1.15, 160, pad=5); k = c / 2 / r; hh = math.sqrt(1 - k * k)
    A, B, Hh = (-k, -hh), (k, -hh), (0, -hh)
    s = circle(g((0, 0)), g.k, '#000', 1.8) + line(g(A), g(B), '#000', 1.8)
    s += text((g((0, 0))[0] + 10, g((0, 0))[1] - 8), 'O', 13) + '<circle cx="%.1f" cy="%.1f" r="2.6"/>' % g((0, 0))
    s += text((g(A)[0] - 9, g(A)[1] + 6), 'A', 13) + text((g(B)[0] + 9, g(B)[1] + 6), 'B', 13)
    if ex:
        s += line(g((0, 0)), g(A), BLU, 1.8) + line(g((0, 0)), g(Hh), RED, 2.6) + rightmark(g(Hh), g((0, 0)), g(B), 7, RED)
        s += text((g(Hh)[0] + 10, g(Hh)[1] + 10), 'H', 12, RED) + sunpo(g(A), g((0, 0)), '%d' % r, 10, BLU, 12) + sunpo(g(Hh), g(A), '%d' % (c // 2), 11, BLU, 12)
    else: s += sunpo(g(B), g(A), '%d' % c, 12, '#333', 12)
    return g.svg(s)


def t9(r, c):
    h2 = r * r - (c // 2) ** 2
    return X('半径 %d cm の円Oで，弦ABの長さは %d cm です。中心Oから弦ABまでの距離を求めなさい。' % (r, c), m(rt(h2)) + ' cm', [
        S('O から垂線 OH をひく', None, '<p>垂線は弦を2等分するので AH＝%d cm。OA は半径で %d cm。</p>' % (c // 2, r), fig_chord(r, c, True), 40),
        S('三平方の定理', [(r'%d^{2}+\text{OH}^{2}=%d^{2}' % (c // 2, r), '底辺²＋高さ²＝斜辺²'), (r'\text{OH}^{2}=%d-%d=%d' % (r * r, (c // 2) ** 2, h2), ''), (r'\text{OH}=\sqrt{%d}=%s' % (h2, rt(h2)) if rt(h2) != r'\sqrt{%d}' % h2 else r'\text{OH}=%s' % rt(h2), '')])], 28, fig_chord(r, c), 38)


def fig_c10(b, c, lb, lc, lx, ex=False):
    """円周上の A, B, C。∠OBA＝b、∠OCA＝c、∠OBC＝x"""
    x = 90 - b - c; g = G(-1.2, 1.2, -1.2, 1.25, 230, pad=5)
    pt = lambda t: (math.cos(math.radians(t)), math.sin(math.radians(t)))
    aB, aC = 270 - (b + c), 270 + (b + c); O, B, C = (0, 0), pt(aB), pt(aC); A = pt(aC + 180 - 2 * c)
    s = circle(g(O), g.k, '#000', 1.8) + line(g(A), g(B), '#000', 1.8) + line(g(A), g(C), '#000', 1.8) + line(g(O), g(B), '#000', 1.8) + line(g(O), g(C), '#000', 1.8) + line(g(B), g(C), '#000', 1.8)
    s += angmark(g(B), g(A), g(O), 26, RED, 1.5) + angmark(g(C), g(A), g(O), 26, RED, 1.5) + angmark(g(B), g(O), g(C), 20, BLU, 1.5)
    def tx(v, u1_, u2_, d, t, c_, sz=11.5):
        """頂点 v の角の中（向き u1_ と u2_ のまん中）に字を置く"""
        n = lambda p: (lambda q: (q[0] / math.hypot(*q), q[1] / math.hypot(*q)))((g(p)[0] - g(v)[0], g(p)[1] - g(v)[1]))
        a_, b_ = n(u1_), n(u2_); m_ = (a_[0] + b_[0], a_[1] + b_[1]); L = math.hypot(*m_); q = (g(v)[0] + m_[0] / L * d, g(v)[1] + m_[1] / L * d)
        return text(q, t, sz, c_, weight='bold')
    s += tx(B, A, O, 39, lb, RED) + tx(C, A, O, 39, lc, RED) + tx(B, O, C, 34, lx, BLU)
    if ex: s += line(g(O), g(A), GRN, 2, '5 3')
    for p, n in ((A, 'A'), (B, 'B'), (C, 'C')): s += text((g(p)[0] + 10 * p[0], g(p)[1] - 10 * p[1]), n, 13)
    return g.svg(s + text((g(O)[0], g(O)[1] - 11), 'O', 12))


def t10(b, c, ask='x'):
    x = 90 - b - c
    if ask == 'x':
        fg = lambda e=False: fig_c10(b, c, '%d°' % b, '%d°' % c, 'x°', e); ans = x
        rows = [(r'(%d+%d)+(%d+x)+(%d+x)=180' % (b, c, b, c), '△ABC の内角の和'), (r'%d+2x=180' % (2 * (b + c)), ''), (r'x=\dfrac{%d}{2}=%d' % (180 - 2 * (b + c), x), '')]
        t = '∠OAB＝%d°、∠OAC＝%d°、∠OCB＝x°' % (b, c)
    else:
        fg = lambda e=False: fig_c10(b, c, '%d°' % b, 'x°', '%d°' % x, e); ans = c
        rows = [(r'(%d+x)+(%d+%d)+(x+%d)=180' % (b, b, x, x), '△ABC の内角の和'), (r'%d+2x=180' % (2 * (b + x)), ''), (r'x=\dfrac{%d}{2}=%d' % (180 - 2 * (b + x), c), '')]
        t = '∠OAB＝%d°、∠OAC＝x°、∠OCB＝%d°' % (b, x)
    return X(r'図の円Oについて，\(x\) の値を求めなさい。', m('x=%d' % ans), [S('OA をひいて、二等辺三角形を3つつくる', None, '<p>半径は等しいので OA＝OB＝OC。底角が等しいから、%s。</p>' % t, fg(True), 46), S('内角の和の式', rows)], 28, fg(), 42)


D1 = lambda: (NAME + '大問1', sheet(NAME + '大問1', '大問1', '本番 大問1 ⑴〜⑽ と同じ型', [
    K('⑴', '累乗とわり算のある計算', '正負の数', '累乗 → わり算 → ひき算', t1, (5, 4, 2, 3, 2, 4), (3, 5, 2, 2, 3, 3), (6, 7, 4, 3, 3, 4), [r'× 先に \(36-27\) を計算する → ○ わり算が先', r'× \((-3)^4=-81\) → ○ − が4個なので \(+81\)']),
    K('⑵', '分数のある連立方程式', '連立方程式', '分母をはらってから代入', t2, (2, 1, 1, 2, 2), (3, 1, 4, 3, 3), (2, 4, 5, 3, 2), [r'× \(3x-y-5=6\) → ○ \(-(y-5)=-y+5\)']),
    K('⑶', '共通な数でくくってから因数分解', '因数分解', '共通因数 → 公式', t3, (3, 2, 5), (2, 2, -5), (3, 2, 7), ['× (x＋2)(x＋7) と答えて 3 を忘れる → ○ くくり出した 3 を前に残す']),
    K('⑷', '小数の平方根', '平方根', '2乗してその数になる数', t4, .49, .04, 1.44, ['× 1.2 だけ答える → ○ 平方根は ± の2つ']),
    K('⑸', '食塩水に食塩と水を入れる', '方程式の利用（食塩水）', '食塩の重さと全体の重さ', t5, (5, 200, 10, 40), (4, 250, 10, 140), (2, 400, 22, 78), ['× 全体を 400＋78 にする → ○ 入れた食塩 22 g も全体に入る']),
    K('⑹', '平均値と中央値が等しいデータ', 'データの活用', '中央値を先に決める', t6, ([2, 5, 3, 4], 5), ([5, 1, 8, 3, 6], 6), ([7, 2, 8, 3, 6], 7), ['× a をまん中に入れてしまう → ○ a は 7 以上なので 5番目か6番目']),
    K('⑺', '√ が整数になるさいころの目', '確率・平方根', '√ の中を「2乗の数」にする', t7, 1, 10, 6, ['× (1, 6) だけ数えて (6, 1) を忘れる → ○ 1回目と2回目は区別する']),
    K('⑻', '直線と放物線の交点', '関数 y＝ax²', '2つの式を「＝」でつなぐ', t8, (1, 6), (-1, 12), (-2, 3), ['× x の値だけ答える → ○ 「座標」なので (x, y) の形で2つ書く']),
    K('⑼', '円の中心から弦までの距離', '円・三平方の定理', '中心から弦に垂線をひく', t9, (5, 8), (6, 4), (9, 6), ['× 底辺を 6 cm のまま使う → ○ 垂線は弦を半分に分けるので 3 cm']),
    K('⑽', '円の半径でできる二等辺三角形', '円の性質', '半径をもう1本ひく', t10, (35, 25), (30, 25, 'c'), (34, 21), ['× x＝34＋21 → ○ 55° は ∠BAC。x は △OBC の底角']),
], '大問1 全10問。時間のめやす 20分'))


# ---------- 大問2 ----------
def kk(a): return a * (a - 1) if a % 2 else a * (a + 1)


L_ = lambda s: r'\langle %s\rangle' % s
DEF = r'\(%s\) を，\(a\) が奇数なら \(a\times(a-1)\)，偶数なら \(a\times(a+1)\) とする。' % L_('a')


def u1(a, full=True):
    b = a - 1 if a % 2 else a + 1
    return X((DEF if full else '') + r'\(%s\) を求めなさい。' % L_(a), m(str(kk(a))), [S('奇数か偶数かを見る', [(r'%s=%d\times%d=%d' % (L_(a), a, b, a * b), '%d は%s → 1%sい数' % (a, '奇数' if a % 2 else '偶数', '小さ' if a % 2 else '大き'))])], 20)


def _ev(N):
    r = [x for x in range(-200, 200) if x * (x + 1) == N]; return r


def u2(N, full=True):
    e, o = [x for x in range(-200, 200) if x * (x + 1) == N], [x for x in range(-200, 200) if x * (x - 1) == N]
    ea, oa = [x for x in e if x % 2 == 0], [x for x in o if x % 2]; al = sorted(ea + oa); ck(al == [x for x in range(-200, 200) if kk(x) == N] and len(al) == 2)
    f = lambda v: '(x%s)' % sgn(-v)
    return X((DEF if full else '') + r'\(%s=%d\) となるような \(x\) をすべて求めなさい。' % (L_('x'), N), m('x=%d,\\ %d' % tuple(al)), [
        S('x が偶数の場合', [(r'x(x+1)=%d' % N, ''), (r'x^{2}+x-%d=0' % N, ''), (r'%s%s=0\quad x=%d,\ %d' % (f(e[0]), f(e[1]), *e), '偶数は %s だけ' % ja(ea[0]))]),
        S('x が奇数の場合', [(r'x(x-1)=%d' % N, ''), (r'x^{2}-x-%d=0' % N, ''), (r'%s%s=0\quad x=%d,\ %d' % (f(o[0]), f(o[1]), *o), '奇数は %s だけ' % ja(oa[0]))])], 36)


def u3(N, full=True):
    al = [x for x in range(-200, 200) if kk(x) + kk(x + 1) == N]; ck(len(al) == 1); h = N // 2
    e = [x for x in range(-200, 200) if x * (x + 1) == h]; f = lambda v: '(x%s)' % sgn(-v)
    ck(not [x for x in range(-200, 200) if 2 * x * x + 2 * x + 2 == N])
    return X((DEF if full else '') + r'\(%s+%s=%d\) となるような整数 \(x\) を求めなさい。' % (L_('x'), L_('x+1'), N), m('x=%d' % al[0]), [
        S('x が偶数（x＋1 は奇数）の場合', [(r'x(x+1)+(x+1)x=%d' % N, 'x＋1 より1小さい数は x'), (r'x(x+1)=%d' % h, '両辺を2でわる'), (r'%s%s=0' % (f(e[0]), f(e[1])), ''), (r'x=%d,\ %d' % tuple(e), '偶数は %s だけ' % ja(al[0]))]),
        S('x が奇数（x＋1 は偶数）の場合', [(r'x(x-1)+(x+1)(x+2)=%d' % N, 'x＋1 より1大きい数は x＋2'), (r'2x^{2}+2x+2=%d' % N, ''), (r'x^{2}+x-%d=0' % (h - 1), '整数の x はない')])], 40)


Q2 = r'記号 \(%s\) を，\(a\) が奇数のときは \(a\) と \(a\) より1小さい数との積，偶数のときは \(a\) と \(a\) より1大きい数との積とします。例えば，\(%s=5\times4=20\)，\(%s=8\times9=72\) です。\(a\) は整数で，負の数にも奇数・偶数があるものとします。次の各問いに答えなさい。' % (L_('a'), L_(5), L_(8))
D2 = lambda: (NAME + '大問2', sheet(NAME + '大問2', '大問2', '本番 大問2 ⑴〜⑶ と同じ型', [
    K('⑴', '記号のきまりどおりに計算する', '式の値', '奇数か偶数かを先に見る', u1, 50, 21, (200, False), [r'× \(200\times199\) → ○ 偶数は「1<b>大きい</b>数」とかける']),
    K('⑵', '記号の方程式（場合分け）', '2次方程式', '偶数の場合・奇数の場合', u2, 12, 42, (56, False), ['× 4つとも答える → ○ 場合分けの条件（偶数・奇数）に合うものだけ']),
    K('⑶', 'x と x＋1 の記号の和', '2次方程式', 'x と x＋1 は一方が偶数、一方が奇数', u3, 12, 40, (24, False), ['× x＝3 も答える → ○ 3 は奇数なので、偶数の場合の答えにならない']),
], '大問2 全3問。時間のめやす 12分', (Q2, '', 0)))


# ---------- 大問3 ----------
RUL = {'odd': ('奇数の目が出たら', '偶数の目が出たら', 3), 'le4': ('4以下の目が出たら', '5以上の目が出たら', 4), 'one': ('1の目が出たら', '2以上の目が出たら', 1)}


def _qr(r): return '数直線上の原点に点Aがあります。さいころを1回投げて，%s右に1，%s左に1だけ進みます。' % RUL[r][:2]


def _first(n):
    out = []
    for sq in product('右左', repeat=n):
        p = 0; ok = True
        for i, c in enumerate(sq):
            p += 1 if c == '右' else -1
            if p == 0 and i < n - 1: ok = False
        if ok and p == 0: out.append(sq)
    return out


def _st(r, n, seqs, note):
    a = RUL[r][2]; b = 6 - a; k = n // 2; one = a ** k * b ** k; tot = one * len(seqs); p = Fr(tot, 6 ** n)
    ck(p == sum(math.prod(Fr(a if c == '右' else b, 6) for c in s) for s in seqs))
    return p, S('目の出方を数える', [(r'%s=%d' % (r'\times'.join([str(a)] * k + [str(b)] * k), one), '右は%d通り、左は%d通り' % (a, b)), (r'%d\times%d=%d' % (one, len(seqs), tot), 'ならび方が%d通り' % len(seqs)), (r'\dfrac{%d}{%d}=%s' % (tot, 6 ** n, F(p)), '全部で ' + '×'.join(['6'] * n) + ' 通り')])


def v(r, n, first_=False, full=True):
    sq = _first(n) if first_ else [s for s in product('右左', repeat=n) if s.count('右') == n // 2]
    p, st = _st(r, n, sq, '')
    q = 'さいころを%d回投げて，点Aが%s確率を求めなさい。' % (n, '%d回目に初めて原点にもどってくる' % n if first_ else '原点にいる')
    t = '<p>右と左が<b>同じ回数</b>なら原点にもどる。%s</p>' % ('途中で一度も原点を通らないものだけを書く。' if first_ else '')
    fig = _walks([list(z) for z in sq]) if first_ else ''
    body = t + ('' if first_ else '<p>' + '、'.join('<b>%s</b>' % ''.join(z) for z in sq) + ' の %d 通り。</p>' % len(sq))
    return X((_qr(r) if full else '') + q, m(F(p)), [S('右・左のならび方を全部書く', None, body, fig, 100 if n == 6 else 56), st], 26 if n == 2 else 34)


def _walks(seqs, w=92, hgt=92):
    f = HFig(w * len(seqs) + 6, hgt + 26)
    for i, sq in enumerate(seqs):
        x0, ym = 12 + i * w, hgt / 2 + 6; dx, dy = (w - 26) / len(sq), 11
        for k in range(-3, 4): f.line(x0, ym - k * dy, x0 + dx * len(sq), ym - k * dy, '#ddd' if k else '#555', 1 if k else 1.4)
        pts = [(x0, ym)]; pos = 0
        for j, c in enumerate(sq):
            pos += 1 if c == '右' else -1; pts.append((x0 + dx * (j + 1), ym - pos * dy))
        f.add(pline(pts, RED, 2.4))
        for p in pts: f.dot(p[0], p[1], 2.6, RED)
        f.text(x0 + dx * len(sq) / 2, hgt + 16, ''.join(sq), 11.5, '#222', bold=True)
    return f.svg()


D3 = lambda: (NAME + '大問3', sheet(NAME + '大問3', '大問3', '本番 大問3 ⑴〜⑶ と同じ型', [
    K('⑴', '2回投げて原点にいる', '確率', '右1回・左1回', v, ('odd', 2), ('le4', 2), ('one', 2, False, False), [r'× 右と左が同じ出やすさだと考えて \(\dfrac12\) → ○ 右は1通り、左は5通り']),
    K('⑵', '4回投げて原点にいる', '確率', '右2回・左2回のならび方', v, ('odd', 4), ('le4', 4), ('one', 4, False, False), ['× ならび方を 4通りと数える → ○ 右を入れる場所を4つから2つ選ぶので 6通り']),
    K('⑶', '○回目に初めて原点にもどる', '確率', '途中で原点を通らないものだけ', v, ('odd', 4, True), ('le4', 4, True), ('one', 6, True, False), ['× 右左…のように途中でもどるものも数える → ○ 「初めて」なので入れない']),
], '大問3 全3問。時間のめやす 15分', (_qr('one') + '次の各問いに答えなさい。', '', 0)))


# ---------- 大問4 ----------
def fig_mv(w, h, x=None, lab=None):
    k = 8 / max(w, h * 1.1); g = G(-1.7, w * k + 2.6, -1.5, h * k + 1.4, 200, pad=4)
    z = lambda a, b: g((a * k, b * k)); A, B, C, Dd = z(0, 0), z(w, 0), z(w, h), z(0, h); s = ''
    if x is not None:
        Pp = z(x, 0) if x <= w else z(w, x - w); Q_ = z(w, min(x, h)); s += poly([A, Pp, Q_], YEL, RED, 2)
    s += poly([A, B, C, Dd], 'none', '#000', 1.8)
    for p, n, dx, dy in ((A, 'A', -8, 8), (B, 'B', 8, 9), (C, 'C', 9, -7), (Dd, 'D', -8, -7)): s += text((p[0] + dx, p[1] + dy), n, 13)
    dt = lambda p, c='#000': '<circle cx="%.1f" cy="%.1f" r="3.2" fill="%s"/>' % (p[0], p[1], c)
    if x is None:
        s += sunpo(Dd, C, '%d' % w, 14, '#333', 12) + sunpo(A, Dd, '%d' % h, 14, '#333', 12)
        a, b = z(w * .25, 0), z(w, h * .33); s += dt(a) + dt(b) + text((a[0] + 6, a[1] + 12), 'P→', 12) + text((b[0] + 13, b[1]), 'Q↑', 12)
    else:
        s += dt(Pp, RED) + dt(Q_, RED)
        if x <= w:
            s += text((Pp[0], Pp[1] + 12), 'P', 13, RED) + text((Q_[0] - 11, Q_[1] - 8), 'Q', 13, RED) + sunpo(Pp, A, lab or 'x', 22, BLU, 13) + sunpo(Q_, B, (lab or 'x') if x < h else '%d' % h, 20, BLU, 13)
        else: s += text((Pp[0] - 10, Pp[1]), 'P', 13, RED) + text((Q_[0] - 11, Q_[1] - 8), 'Q', 13, RED) + sunpo(C, Pp, '%d−x' % (w + h), 22, BLU, 12) + sunpo(B, A, '%d' % w, 20, BLU, 13)
    return g.svg(s)


Q4 = lambda w, h: 'AB＝%d cm，BC＝%d cm の長方形 ABCD があります。点Pは A→B→C，点Qは B→C と，どちらも毎秒 1 cm で同時に出発し，Cで止まります。' % (w, h)


def ar(w, h, x):
    x = Fr(x); P_ = (x, 0) if x <= w else (w, min(x - w, h)); Q_ = (w, min(x, h)); return abs(P_[0] * Q_[1] - P_[1] * Q_[0]) / 2


def w1(w, h, t, full=True):
    a = ar(w, h, t); ck(a == Fr(t * t, 2))
    return X((Q4(w, h) if full else '') + '%d秒後の △APQ の面積を求めなさい。' % t, m(F(a)) + ' cm²', [S('点の場所をかく', None, '<p>%d秒で %d cm 進むので AP＝BQ＝%d cm。底辺 AP、高さ BQ。</p>' % (t, t, t), fig_mv(w, h, t, str(t)), 44), S('面積', [(r'\dfrac{1}{2}\times%d\times%d=%s' % (t, t, F(a)), '')])], 24, fig_mv(w, h) if full else '', 36)


def w2(w, h, full=True):
    T = w + h; a, b = Fr(-w, 2), Fr(w * T, 2)
    for x in (w, w + 1, T): ck(ar(w, h, x) == a * x + b)
    return X((Q4(w, h) if full else '') + r'\(x\) 秒後の △APQ の面積を \(y\) cm² とします。' * full + r'\(%d\leqq x\leqq%d\) のとき，\(y\) を \(x\) の式で表しなさい。' % (w, T), m('y=' + lin(a, b)), [
        S('P と Q の場所', [(r'\text{PC}=(%d+%d)-x=%d-x' % (w, h, T), 'Q は C で止まっている')], fig=fig_mv(w, h, w + h * .4), fw=44),
        S('底辺 PC、高さ AB の三角形', [(r'y=\dfrac{1}{2}\times(%d-x)\times%d' % (T, w), ''), (r'y=%s' % lin(a, b), '')])], 30, fig_mv(w, h) if full else '', 36)


def w3(w, h, y, full=True):
    T = w + h; rows = []; al = []
    x1 = math.isqrt(2 * y); e1 = x1 * x1 == 2 * y and x1 <= h
    x2 = Fr(2 * y, h); e2 = h <= x2 <= w; x3 = T - Fr(2 * y, w); e3 = w <= x3 <= T
    sq = m('x=%s' % rt(2 * y))
    al = sorted({z for z, e in ((Fr(x1), e1), (x2, e2), (x3, e3)) if e}); ck(all(ar(w, h, z) == y for z in al) and len(al) == 2)
    ck(sum(1 for i in range(1, 2000) if (ar(w, h, Fr(i * T, 2000)) - y) * (ar(w, h, Fr((i - 1) * T, 2000)) - y) < 0 or ar(w, h, Fr(i * T, 2000)) == y) <= 2)
    ok = lambda e: '<b>○</b>' if e else '×'
    t = tbl(['x の範囲', 'y の式', 'y＝%d のとき' % y, ''], [[m(r'0\leqq x\leqq%d' % h), m(r'y=\dfrac{1}{2}x^{2}'), sq, ok(e1)], [m(r'%d\leqq x\leqq%d' % (h, w)), m('y=%s' % lin(Fr(h, 2), 0)), m('x=%s' % F(x2)), ok(e2)], [m(r'%d\leqq x\leqq%d' % (w, T)), m('y=%s' % lin(Fr(-w, 2), Fr(w * T, 2))), m('x=%s' % F(x3)), ok(e3)]], fs=9)
    return X((Q4(w, h) + r'\(x\) 秒後の △APQ の面積を \(y\) cm² とするとき，' if full else '') + r'\(y=%d\) となる \(x\) の値をすべて求めなさい。' % y, m('x=' + ',\\ '.join(F(z) for z in al)), [
        S('3つの場合の式に y＝%d を入れる' % y, None, '<p>Q は%d秒後に C で止まる。P は%d秒後に B、%d秒後に C。</p>' % (h, w, T) + t + '<p>求めた x が<b>範囲に入っているもの</b>だけが答え。</p>')], 40, fig_mv(w, h) if full else '', 36)


D4 = lambda: (NAME + '大問4', sheet(NAME + '大問4', '大問4', '本番 大問4 ⑴〜⑶ と同じ型', [
    K('⑴', '○秒後の三角形の面積', '動点と面積', '点の場所を図にかく', w1, (10, 6, 3), (8, 6, 5), (12, 8, 4, False), ['× 高さを AQ にする → ○ 高さは底辺 AP に垂直な BQ']),
    K('⑵', 'P が BC 上にあるときの式', '動点と面積（式）', '底辺 PC・高さ AB', w2, (10, 4), (6, 4), (12, 8, False), [r'× 底辺を BP＝\(x-12\) にする → ○ 三角形の辺は PC＝\(20-x\)']),
    K('⑶', '面積が決まった値になる時間', '動点と面積（方程式）', '3つの場合の式を全部使う', w3, (10, 4, 10), (6, 4, 9), (12, 8, 18, False), ['× x＝6 だけ答える → ○ 面積は増えてから減るので、同じ面積が2回ある']),
], '大問4 全3問。時間のめやす 15分', (Q4(12, 8) + r'出発してから \(x\) 秒後の △APQ の面積を \(y\) cm² とします。次の各問いに答えなさい。', fig_mv(12, 8), 50)))


# ---------- 大問5 ----------
def fig_pr(p, q, mode=0):
    W = 5.0; e = W * p / (p + q); g = G(-e - .7, 7.0, -1.6, 4.4, 235, pad=6)
    A, Dd, B, C = (1.5, 3), (6.5, 3), (0, 0), (5, 0); E, Fp, Hh = (1.5 + e, 3), (.75, 1.5), (-e, 0)
    t = p / (3 * p + q); Gp = (1.5 + 3.5 * t, 3 - 3 * t); s = ''
    if mode in (1, 2): s += poly([g(A), g(E), g(Gp)], YEL, 'none', 0) + poly([g(C), g(Hh), g(Gp)], '#e3f2fd', 'none', 0)
    if mode == 3: s += poly([g(A), g(Fp), g(Gp)], '#ffd6d6', 'none', 0) + poly([g(C), g(Dd), g(E), g(Gp)], '#d6ecff', 'none', 0)
    s += poly([g(A), g(B), g(C), g(Dd)], 'none', '#000', 1.8) + line(g(A), g(C), '#000', 1.5) + line(g(E), g(Fp), '#000', 1.5)
    M_ = '⓪①②③④⑤⑥⑦⑧⑨'
    if mode in (1, 2):
        s += line(g(Fp), g(Hh), RED, 1.8, '5 3') + line(g(Hh), g(B), RED, 1.8, '5 3') + text((g(Hh)[0] - 2, g(Hh)[1] + 12), 'H', 13, RED)
        s += sunpo(g(A), g(E), M_[p], 22, BLU, 12) + sunpo(g(E), g(Dd), M_[q], 22, BLU, 12) + sunpo(g(B), g(Hh), M_[p], 25, RED, 12) + sunpo(g(C), g(B), M_[p + q], 25, BLU, 12)
    for z, n, dx, dy in ((A, 'A', -8, -8), (Dd, 'D', 9, -6), (B, 'B', -2, 12), (C, 'C', 8, 10), (E, 'E', 0, -10), (Fp, 'F', -10, 0), (Gp, 'G', 11, 3)): s += text((g(z)[0] + dx, g(z)[1] + dy), n, 13)
    return g.svg(s)


Q5 = lambda p, q: '平行四辺形 ABCD の辺AD上に AE：DE＝%d：%d となる点Eをとり，辺ABの中点をFとします。ACとEFの交点をGとします。' % (p, q)


def rat(a, b): r = Fr(a) / Fr(b); return r.numerator, r.denominator


def y1(p, q, full=True):
    a, b = rat(p, 2 * p + q)
    return X((Q5(p, q) if full else '') + 'AG：CG を最も簡単な整数の比で答えなさい。', '%d：%d' % (a, b), [
        S('EF をのばして、CB をのばした線との交点を H とする', None, '<p>△AEF≡△BHF（AF＝BF、対頂角、錯角）だから BH＝AE。</p>', fig_pr(p, q, 1), 56),
        S('△AEG∽△CHG', [(r'\text{HC}=%d+%d=%d' % (p, p + q, 2 * p + q), 'HB＋BC'), (r'\text{AG}:\text{CG}=%d:%d' % (p, 2 * p + q) + ('=%d:%d' % (a, b) if a != p else ''), 'AE：CH と同じ')])], 30, fig_pr(p, q) if full else '', 40)


def y2(p, q, full=True):
    a, b = rat(2 * p, p + q); T = 3 * p + q; d = lambda z: '%g' % (z / 2)
    return X((Q5(p, q) if full else '') + 'EG：FG を最も簡単な整数の比で答えなさい。', '%d：%d' % (a, b), [
        S('⑴ と同じように H をとり、EH を %d とする' % T, None, '<p>△AEG∽△CHG より EG：GH＝%d：%d。EG＝%d、EH＝%d とする。</p>' % (p, 2 * p + q, p, T), fig_pr(p, q, 2), 56),
        S('F は EH のまん中', [(r'\text{EF}=\dfrac{%d}{2}=%s' % (T, d(T)), '△AEF≡△BHF'), (r'\text{FG}=%s-%d=%s' % (d(T), p, d(T - 2 * p)), 'EF−EG'), (r'\text{EG}:\text{FG}=%d:%s' % (p, d(T - 2 * p)) + ('=%d:%d' % (a, b) if d(T - 2 * p) != str(b) or p != a else ''), '')])], 30, fig_pr(p, q) if full else '', 40)


def y3(p, q, full=True):
    n, w = p + q, 3 * p + q; g_ = Fr(p, w); L = 1
    while any((L * z).denominator > 1 for z in (Fr(1, 2), Fr(1, 2) * g_, Fr(p, n), Fr(p, n) * g_)): L += 1
    af, ae = L * Fr(1, 2) * g_, L * Fr(p, n) * g_; a, b = rat(af, L - ae); c, e = g_.numerator, g_.denominator
    return X((Q5(p, q) if full else '') + ('AG：CG＝%d：%d です。' % rat(p, 2 * p + q) if full else '') + '△AFG と四角形 CDEG の面積の比を最も簡単な整数の比で答えなさい。', '%d：%d' % (a, b), [
        S('△ABC と △ACD の面積をどちらも %d とおく' % L, None, '<p>平行四辺形は対角線で半分。AG は AC の ' + m(F(g_)) + '。</p>', fig_pr(p, q, 3), 50),
        S('△AFG と △AEG', [(r'\triangle\text{AFG}=%d\times\dfrac{1}{2}\times%s=%d' % (L, F(g_), af), 'AF は AB の半分'), (r'\triangle\text{AEG}=%d\times%s\times%s=%d' % (L, F(Fr(p, n)), F(g_), ae), 'AE は AD の %d分の%d' % (n, p))]),
        S('四角形 CDEG と比', [(r'%d-%d=%d' % (L, ae, L - ae), '△ACD−△AEG'), (r'%d:%d' % (af, L - ae) + ('=%d:%d' % (a, b) if a != af else ''), '')])], 36, fig_pr(p, q) if full else '', 40)


D5 = lambda: (NAME + '大問5', sheet(NAME + '大問5', '大問5', '本番 大問5 ⑴〜⑶ と同じ型', [
    K('⑴', '線をのばして相似をつくる', '相似', 'EF をのばして砂時計形', y1, (1, 3), (3, 1), (1, 2, False), ['× AE：BC＝1：3 を答える → ○ 相似な三角形の辺は AE と <b>HC</b>']),
    K('⑵', '同じ線の上の比', '相似', 'F は EH のまん中', y2, (1, 3), (3, 1), (1, 2, False), ['× EG：GH＝1：4 をそのまま答える → ○ 聞かれているのは FG']),
    K('⑶', '面積の比（底辺の比でくらべる）', '面積の比', '△ACD から △AEG をひく', y3, (1, 3), (3, 1), (1, 2, False), ['× 四角形 CDEG を △ACD と同じ面積と考える → ○ △AEG をひく']),
], '大問5 全3問。時間のめやす 15分', ('図のような' + Q5(1, 2) + '次の各問いに答えなさい。', fig_pr(1, 2), 54)))


# ---------- 大問6 ----------
def fig_cb(a, mode=0, am=None, cut=None, la=True):
    """立方体。mode 1＝前の面の △AME、cut＝切り口の点の名前（順に）"""
    f = HFig(226, 206); s_, dx, dy = 104, 46, -36; x0, y0 = 34, 176
    E, F_, B, A = (x0, y0), (x0 + s_, y0), (x0 + s_, y0 - s_), (x0, y0 - s_); Hh, Gp, C, Dd = [(p[0] + dx, p[1] + dy) for p in (E, F_, B, A)]
    r = .5 if am is None else am; M = (A[0] + s_ * r, A[1]); N = ((B[0] + C[0]) / 2, (B[1] + C[1]) / 2); Kk = ((Gp[0] + Hh[0]) / 2, Gp[1])
    pt = dict(A=A, B=B, C=C, D=Dd, E=E, F=F_, G=Gp, H=Hh, M=M, N=N, K=Kk)
    if cut: f.poly([pt[c] for c in cut], 'none', 0, YEL)
    if mode == 1: f.poly([A, M, E], 'none', 0, YEL)
    f.poly([E, F_, B, A], '#111', 2); f.poly([F_, Gp, C, B], '#111', 2); f.poly([A, B, C, Dd], '#111', 2)
    for q in (E, Gp, Dd): f.line(*Hh, *q, '#777', 1.2, '4 3')
    if cut:
        hid = {frozenset('EG'), frozenset('EK'), frozenset('CK')}
        for i in range(len(cut)):
            u, v_ = cut[i], cut[(i + 1) % len(cut)]; f.line(*pt[u], *pt[v_], RED, 2.5, '6 3' if frozenset((u, v_)) in hid else None)
    if mode == 1: f.line(*M, *E, RED, 2.6)
    if la: f.add(sunpo(F_, E, str(a), 17, '#333', 13))
    if mode == 1: f.add(sunpo(A, M, '%g' % (a * r), 12, BLU, 12))
    names = 'ABCDEFGH' + ''.join(z for z in 'MNK' if (cut and z in cut) or (z in 'MN' and mode in (0, 1) and not (z == 'N' and mode == 1)))
    off = dict(A=(-10, -2), B=(10, 9), C=(10, -4), D=(-4, -9), E=(-10, 4), F=(10, 5), G=(10, 2), H=(10, -8), M=(4, 13), N=(12, 4), K=(0, 12))
    for z in names:
        if z in 'MNK': f.dot(*pt[z], r=3.2)
        f.text(pt[z][0] + off[z][0], pt[z][1] + off[z][1], z, 13)
    return f.svg()


def z1(a, am, full=True):
    b = a * am; ck(b.denominator == 1); n = int(b * b + a * a)
    t = '辺ABの中点をM' if am == Fr(1, 2) else '辺AB上に AM＝%d cm となる点Mをとる' % b
    return X(('1辺が %d cm の立方体で，%sとします。' % (a, t) if am == Fr(1, 2) else '1辺が %d cm の立方体の%s。' % (a, t.replace('とる', 'とります'))) * full + '線分 ME の長さを求めなさい。', m(rt(n)) + ' cm', [
        S('直角三角形 AME を見つける', None, '<p>AM＝%d cm、AE＝%d cm、∠MAE＝90°。</p>' % (b, a), fig_cb(a, 1, float(am)), 42), S('三平方の定理', [(r'\text{ME}=\sqrt{%d^{2}+%d^{2}}=\sqrt{%d}=%s' % (b, a, n, rt(n)), '底辺²＋高さ²＝斜辺²')])], 24, fig_cb(a, 1, float(am)).replace(YEL, '#fff') if full else '', 38)


SEL = '<br><span style="border:1px solid #555;padding:0.5mm 1.5mm;display:inline-block;font-size:10pt">直角三角形　二等辺三角形　正三角形<br>平行四辺形　ひし形　等脚台形　五角形</span>'


def z2(kind):
    if kind == 'tri': return X('立方体を3点 A，C，F を通る平面で切ります。切り口の図形の名前を選びなさい。' + SEL, '正三角形', [S('同じ面の上の点を結ぶ', None, '<p>AC・CF・FA は、どれも正方形の<b>対角線</b>。3辺が等しいので正三角形。</p>', fig_cb(6, 2, cut='ACF', la=False), 42)], 14, fig_cb(6, 3, la=False), 38)
    if kind == 'rh': return X('立方体を，頂点 C，E と辺ABの中点Mを通る平面で切ります。切り口の図形の名前を選びなさい。' + SEL, 'ひし形', [S('平行な面には、平行な切り口', None, '<p>上の面に CM、前の面に ME。下の面は CM に平行な EK（K は GH の中点）、うしろの面に KC。</p><p>CM・ME・EK・KC はどれも「1辺と、その半分」の直角三角形の斜辺で<b>等しい</b>。CE と MK の長さはちがうので正方形ではない。</p>', fig_cb(6, 2, cut='CMEK', la=False), 42)], 14, fig_cb(6, 3, la=False), 38)
    return X('切り口の図形の名前を，次の中から1つ選びなさい。' + SEL, '等脚台形', [
        S('切り口の線をかく', None, '<p>上の面に MN。下の面は上の面と平行なので、E を通って MN に平行な線＝<b>EG</b>。前の面に ME、右の面に NG。</p>', fig_cb(4, 2, cut='MNGE'), 48),
        S('四角形 MNGE の形', None, '<p>MN∥EG で、長さは MN が EG の半分 → <b>台形</b>。ME＝NG（どちらも ' + m(r'\sqrt{2^2+4^2}') + '）→ <b>等脚台形</b>。</p>')], 22)


def fig_tz(u, d, l, h, lab):
    k = 6 / float(d); u, d, h = float(u) * k, 6.0, float(h) * k; e = (d - u) / 2; g = G(-.9, 6.9, -1.1, h + .9, 190, pad=4)
    M, N, G_, E, K_ = (e, h), (e + u, h), (d, 0), (0, 0), (e, 0)
    s = poly([g(M), g(N), g(G_), g(E)], YEL, '#000', 1.8) + line(g(M), g(K_), RED, 2.2, '5 3') + rightmark(g(K_), g(M), g(G_), 7, RED)
    s += sunpo(g(M), g(N), lab[0], 13, '#333', 12) + sunpo(g(G_), g(E), lab[1], 13, '#333', 12) + sunpo(g(E), g(M), lab[2], 13, '#333', 12)
    return g.svg(s + text((g(((e), h / 2))[0] + 8, g((e, h / 2))[1]), 'h', 13, RED))


def z3(u, d, l2, a=None):
    """上底 u・下底 d・脚²＝l2。a があれば立方体（B）"""
    if a is None:
        e = Fr(d - u, 2); h2 = l2 - e * e; h = math.isqrt(int(h2)); ck(h * h == h2); A_ = Fr((u + d) * h, 2)
        l = rt(l2).replace(r'\sqrt{', '√').replace('}', '')
        return X('上底 %d cm，下底 %d cm，残りの2辺がどちらも ' % (u, d) + m(rt(l2)) + ' cm の等脚台形の面積を求めなさい。', '%d cm²' % A_, [
            S('垂線をひいて高さ h を求める', [(r'\dfrac{%d-%d}{2}=%d' % (d, u, e), '左右のはみ出しは同じ'), (r'h^{2}=%s-%d^{2}=%d' % ((r'(%s)^{2}' % rt(l2)) if '\\' in rt(l2) else '%s^{2}' % rt(l2), e, h2), '斜辺²−底辺²'), (r'h=%d' % h, '')], fig=fig_tz(u, d, 0, h, (str(u), str(d), l)), fw=46),
            S('台形の面積', [(r'\dfrac{1}{2}\times(%d+%d)\times%d=%d' % (u, d, h, A_), '')])], 28)
    b = a // 2; l2 = b * b + a * a; h2 = l2 - Fr(2 * b * b, 4); h = rt(int(h2)); A_ = Fr(9 * a * a, 8); ck(abs(.5 * (a + b) * math.sqrt(2) * math.sqrt(h2) - A_) < 1e-9 and A_.denominator == 1)
    q = b // 2
    return X('切り口の図形の面積を求めなさい。', '%d cm²' % A_, [
        S('台形の辺の長さをそろえる', [(r'\text{EG}=%d\sqrt2' % a, '1辺 %d の正方形の対角線' % a), (r'\text{MN}=%d\sqrt2' % b, 'BM＝BN＝%d' % b), (r'\text{ME}=\text{NG}=%s' % rt(l2), '⑴ より')], fig=fig_tz(b * 1.41421, a * 1.41421, 0, math.sqrt(h2), ('%d√2' % b, '%d√2' % a, rt(l2).replace(r'\sqrt{', '√').replace('}', ''))), fw=52),
        S('高さ h を求める', [(r'\dfrac{%d\sqrt2-%d\sqrt2}{2}=%s\sqrt2' % (a, b, q if q > 1 else ''), '左右のはみ出し'), (r'h^{2}=(%s)^{2}-(%s\sqrt2)^{2}=%d-%d=%d' % (rt(l2), q if q > 1 else '', l2, 2 * q * q, h2), '斜辺²−底辺²'), (r'h=%s' % h, '')]),
        S('台形の面積', [(r'\dfrac{1}{2}\times(%d\sqrt2+%d\sqrt2)\times%s' % (b, a, h), ''), (r'=\dfrac{1}{2}\times%d\sqrt2\times%s=%d' % (a + b, h, A_), '√2×√2＝2')])], 40)


D6 = lambda: (NAME + '大問6', sheet(NAME + '大問6', '大問6', '本番 大問6 ⑴〜⑶ と同じ型', [
    K('⑴', '立方体の面の上の線分', '三平方の定理（空間）', '同じ面の直角三角形を見つける', z1, (8, Fr(1, 2)), (6, Fr(1, 3)), (4, Fr(1, 2), False), ['× AM を 4 cm にする → ○ M は中点なので 2 cm']),
    K('⑵', '立方体の切り口の形', '立体の切り口', '平行な面には平行な切り口', z2, 'tri', 'rh', 'B', ['× M・N・E を直接結んで三角形にする → ○ E と N は同じ面にないので結べない']),
    K('⑶', '等脚台形の面積', '三平方の定理・台形の面積', '垂線をひいて高さを出す', z3, (4, 10, 25), (6, 12, 45), (0, 0, 0, 4), ['× 高さを 4 cm（立方体の1辺）にする → ○ 切り口はななめ']),
], '大問6 全3問。時間のめやす 15分', ('図のような，1辺が 4 cm の立方体があります。2点 M，N は，それぞれ辺AB，辺BCの中点です。3点 M，N，E を通る平面でこの立方体を切るとき，次の各問いに答えなさい。', fig_cb(4), 44)))

D = {1: D1, 2: D2, 3: D3, 4: D4, 5: D5, 6: D6}
TITLES = {1: '小問集合（計算・連立方程式・食塩水・中央値・確率・円）', 2: '記号〈a〉のきまり（場合分け）', 3: '数直線上を動く点と確率', 4: '長方形の辺の上を動く2点と面積', 5: '平行四辺形と線分の比・面積の比', 6: '立方体の切り口（等脚台形の面積）'}
