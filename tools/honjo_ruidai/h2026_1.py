# -*- coding: utf-8 -*-
"""本庄東 2026年度 第1回 数学 類題プリント（大問1〜6）"""
from hc import *   # noqa
from itertools import combinations
NAME = '本庄東 2026 第1回 数学 類題プリント　'


# ---------- 大問1 ----------
def t1(p, r, q, c):
    """−(−p³)×(−√r)²−{(−q)³＋c}"""
    ans = p ** 3 * r - (-q ** 3 + c); ck(-(-p ** 3) * r - ((-q) ** 3 + c) == ans)
    v = -q ** 3 + c
    return X(r'\(-(-%d^{3})\times(-\sqrt{%d})^{2}-\{(-%d)^{3}+%d\}\) を計算しなさい。' % (p, r, q, c), m(str(ans)), [
        S('累乗を先に計算する', [(r'-%d^{3}=-%d' % (p, p ** 3), '3乗は %d だけにつく' % p), (r'(-\sqrt{%d})^{2}=%d' % (r, r), '− どうしで ＋'), (r'(-%d)^{3}=-%d' % (q, q ** 3), '− が3個で −')]),
        S('もとの式にもどす', [(r'-(-%d)\times%d-\{-%d+%d\}' % (p ** 3, r, q ** 3, c), ''), (r'=%d-(%d)' % (p ** 3 * r, v), '−(−%d)＝＋%d' % (p ** 3, p ** 3)), (r'=%d+%d=%d' % (p ** 3 * r, -v, ans), '')])], 22)


def t2(a, b, n1, c, n2):
    """(ax+b)/n1 − (x−c)/n2、n2＝k·n1"""
    k = n2 // n1; A_, B_ = k * a - 1, k * b + c
    for x in (3, 7): ck(Fr(a * x + b, n1) - Fr(x - c, n2) == Fr(A_ * x + B_, n2))
    return X(r'\(\dfrac{%s}{%d}-\dfrac{x-%d}{%d}\) を計算しなさい。' % (lin(a, b), n1, c, n2), m(r'\dfrac{%s}{%d}' % (lin(A_, B_), n2)), [
        S('分母を %d にそろえて1本の分数にする' % n2, [(r'=\dfrac{%d(%s)-(x-%d)}{%d}' % (k, lin(a, b), c, n2), 'うしろの分子に ( )'), (r'=\dfrac{%s-x+%d}{%d}' % (lin(k * a, k * b), c, n2), '−(x−%d)＝−x＋%d' % (c, c)), (r'=\dfrac{%s}{%d}' % (lin(A_, B_), n2), '')])], 26)


def t3(g_, p, q):
    """g(x−p)(x−q)＝0"""
    s, t = -(p + q), p * q
    f = lambda v: '(x%s%d)' % ('-' if v > 0 else '+', abs(v))
    sg = lambda v, z='': ('+' if v > 0 else '-') + ('' if abs(v) == 1 and z else str(abs(v))) + z
    return X(r'2次方程式 \(%dx^{2}%s%s=0\) を解きなさい。' % (g_, sg(g_ * s, 'x'), sg(g_ * t)), m('x=%d,\\ %d' % (min(p, q), max(p, q))), [
        S('両辺を %d でわる' % g_, [(r'x^{2}%s%s=0' % (sg(s, 'x'), sg(t)), '全部の項を %d でわる' % g_)]),
        S('因数分解する', [(r'%s%s=0' % (f(p), f(q)), 'かけて %s、たして %s' % (str(t).replace('-', '−'), ('＋%d' % s if s > 0 else '−%d' % -s))), (r'x=%d,\ %d' % (min(p, q), max(p, q)), '符号が反対になる')])], 24)


def t4(c, x0, y0):
    k = (x0 + c) * y0; ds = [d for d in range(1, k + 1) if k % d == 0]; ok = [d for d in ds if d > c]
    ck(len(ok) == len([1 for x in range(1, k + 1) if k % (x + c) == 0]))
    return X(r'\(y\) は \(x+%d\) に反比例し，\(x=%d\) のとき \(y=%d\) である。\(x\) と \(y\) がともに自然数となる組はいくつありますか。' % (c, x0, y0), '%d つ' % len(ok), [
        S('かけた数（一定）を求める', [(r'y\times(x+%d)=(%d)\times(%d)=%d' % (c, y0, x0 + c, k), '反比例はかけると一定')]),
        S('かけて %d になる組を書く' % k, None, '<p>%s は %d の約数で、%s が自然数だから <b>%d 以上</b>。</p>' % (m('x+%d' % c), k, m('x'), c + 1) +
          tbl([m('x+%d' % c)] + [str(d) for d in ok], [[m('x')] + [str(d - c) for d in ok], [m('y')] + [str(k // d) for d in ok]], fs=10))], 28)


def t5(p1, x, y, a, b, form):
    """form＝(a の係数1, b の係数1, 2つ目の a, b)。x, y が解"""
    c1, d1, c2, d2 = form
    r1, r2 = c1 * a * x + d1 * b * y, c2 * a * x + d2 * b * y
    co = lambda c, z, lead=False: ('' if lead and c > 0 else '+' if c > 0 else '-') + ('' if abs(c) == 1 else str(abs(c))) + z
    e = [(c1 * x, d1 * y, r1), (c2 * x, d2 * y, r2)]
    k = -Fr(e[0][1], e[1][1]); ck(k > 0 and k.denominator == 1); k = int(k)
    A_ = e[0][0] + k * e[1][0]; Rr = e[0][2] + k * e[1][2]; ck(A_ * a == Rr)
    st1 = [(r'%s%s=%d\ \cdots\text{①}' % (co(e[0][0], 'a', 1), co(e[0][1], 'b'), r1), '1つ目に代入'), (r'%s%s=%d\ \cdots\text{②}' % (co(e[1][0], 'a', 1), co(e[1][1], 'b'), r2), '2つ目に代入')]
    v = r1 - e[0][0] * a
    return X(r'連立方程式 \(\begin{cases}%s%s=%d\\%s%s=%d\end{cases}\) の解が \(x=%d,\ y=%d\) であるとき，\(a,\ b\) の値を求めなさい。' % (co(c1, 'ax', 1), co(d1, 'by'), r1, co(c2, 'ax', 1), co(d2, 'by'), r2, x, y), m('a=%d,\\ b=%d' % (a, b)), [
        S('x＝%d、y＝%s を代入する' % (x, str(y).replace('-', '−')), st1),
        S('b を消して a を求める', [(r'\text{①}+\text{②}\times%d' % k if k > 1 else r'\text{①}+\text{②}', 'b が消える'), (r'%da=%d' % (A_, Rr), ''), (r'a=\dfrac{%d}{%d}=%d' % (Rr, A_, a), '')]),
        S('①に入れて b を求める', [(r'%d%s=%d' % (e[0][0] * a, co(e[0][1], 'b'), r1), 'a＝%d を代入' % a), (r'b=\dfrac{%d}{%d}=%d' % (v, e[0][1], b), '')])], 34)


def t6(who, thing, price, n1, n2, r1, r2, cnt='個'):
    a, b = price * n1, price * n2
    x = Fr(r2 * a - r1 * b, r2 - r1); ck(x.denominator == 1 and (x - a) / (x - b) == Fr(r1, r2) and x > a); x = int(x)
    return X('%sと%sは同じ金額のお金を持って，1%s%d円の%sを買いに行きました。%sは%d%s，%sは%d%s買ったところ，残った金額の比が %d：%d になりました。はじめに持っていた金額はいくらですか。' % (who[0], who[1], cnt, price, thing, who[0], n1, cnt, who[1], n2, cnt, r1, r2), '%d 円' % x, [
        S('はじめの金額を x 円として、残りを表す', [(r'\text{%s}\quad x-%d' % (who[0], a), '%d×%d＝%d 円使った' % (price, n1, a)), (r'\text{%s}\quad x-%d' % (who[1], b), '%d×%d＝%d 円使った' % (price, n2, b))]),
        S('比例式を解く', [(r'(x-%d):(x-%d)=%d:%d' % (a, b, r1, r2), '残りの比'), (r'%d(x-%d)=%s(x-%d)' % (r2, a, r1 if r1 > 1 else '', b), '外側どうし＝内側どうし'), (r'%dx-%d=%sx-%d' % (r2, r2 * a, r1 if r1 > 1 else '', r1 * b), ''),
                    (r'%dx=%d' % (r2 - r1, r2 * a - r1 * b) if r2 - r1 > 1 else r'x=%d' % x, 'x を左、数を右へ')] + ([(r'x=\dfrac{%d}{%d}=%d' % (r2 * a - r1 * b, r2 - r1, x), '')] if r2 - r1 > 1 else []))], 34)


def t7(thing, n, lo, cnt):
    ws = [(a, n - a) for a in range(lo, n - 2 * lo + 1)]
    ct = [r - 2 * lo + 1 for _, r in ws]; tot = sum(ct)
    ck(tot == sum(1 for a in range(lo, n + 1) for b in range(lo, n + 1) for c in range(lo, n + 1) if a + b + c == n))
    return X('同じ%s%d%sを A，B，C の3人で分けます。分け方は何通りありますか。ただし，%s。' % (thing, n, cnt, '1%sももらわない人がいてもよい' % cnt if lo == 0 else 'どの人も1%s以上もらう' % cnt), '%d 通り' % tot, [
        S('A の数を決めて、残りを B と C で分ける', None, tbl(['A'] + [str(a) for a, _ in ws], [['残り'] + [str(r) for _, r in ws], ['B と C の分け方'] + ['<b>%d</b>' % c for c in ct]], fs=9.5) +
          ('<p class="g">残りが n なら、B は 0〜n の (n＋1) 通り。</p>' if lo == 0 else '<p class="g">残りが n なら、B は 1〜(n−1) の (n−1) 通り。</p>')),
        S('全部たす', [('+'.join(map(str, ct)) + '=%d' % tot, '')])], 26)


def t8(A, B):
    a, b = Fr(B[1] - A[1], B[0] + A[0]), None; b = A[1] + a * A[0]; ck(b == B[1] - a * B[0])
    return X(r'2点 A(%d, %d)，B(%d, %d) があります。AP＋BP が最小になるような \(y\) 軸上の点Pの座標を求めなさい。' % (*A, *B), m(r'(0,\ %d)' % b if b.denominator == 1 else r'\left(0,\ %s\right)' % F(b)), [
        S('A を y 軸で折り返して A′(−%d, %d) とする' % A, None, '<p>AP＝A′P なので、A′ と B を<b>まっすぐ</b>結ぶときがいちばん短い。</p>', fig_reflect(A, B, float(b)), 54),
        S('直線 A′B の切片を求める', [(r'\text{傾き}=\dfrac{%d-%d}{%d-(-%d)}=%s' % (B[1], A[1], B[0], A[0], F(a)), 'A′ → B'), (r'%d=%s\times%d+b' % (B[1], F(a), B[0]), 'B の座標を入れる'), (r'b=%s' % F(b), 'P は x＝0 なので y＝b')])], 34, fig_reflect(A, B), 46)


def t9(a, rev=False):
    x = 2 * a
    q = '図は長方形の紙を折り曲げたものです。' + m('x') + ' の値を求めなさい。'
    if rev:
        return X(q, m('x=%d' % a), [S('折り目の両はしの角は等しい', None, '<p>錯角と、折り返した角が等しいので、黄色の三角形の2つの角はどちらも ' + m('x°') + '。</p>', fig_fold(a, 'x°', '%d°' % x, True), 56),
                                    S('外角の式をつくる', [(r'x+x=%d' % x, '外角＝となり合わない2つの内角の和'), (r'x=\dfrac{%d}{2}=%d' % (x, a), '')])], 26, fig_fold(a, 'x°', '%d°' % x), 44)
    return X(q, m('x=%d' % x), [S('折り目の両はしに %d° を見つける' % a, None, '<p>平行線の<b>錯角</b>と、<b>折り返した角</b>が等しいので、黄色の三角形の2つの角はどちらも %d°。</p>' % a, fig_fold(a, '%d°' % a, 'x°', True), 56),
                                S('外角を求める', [(r'x=%d+%d=%d' % (a, a, x), '外角＝となり合わない2つの内角の和')])], 26, fig_fold(a, '%d°' % a, 'x°'), 44)


def t10(l, r):
    d = Fr(360 * r, l); ck(d.denominator == 1)
    f = Fr(r, l)
    return X('母線の長さが %d cm，底面の半径が %d cm の円錐があります。側面を展開したときにできるおうぎ形の中心角を求めなさい。' % (l, r), '%d°' % d, [
        S('弧の長さ＝底面の円周', [(r'2\pi\times%d=%d\pi' % (r, 2 * r), '底面の円周（赤）'), (r'2\pi\times%d=%d\pi' % (l, 2 * l), '半径 %d cm の円の円周' % l)], fig=fig_cone_net(l, r), fw=40),
        S('中心角を求める', [(r'360°\times\dfrac{%d\pi}{%d\pi}=360°\times%s' % (2 * r, 2 * l, F(f)), ''), (r'=%d°' % d, '')])], 26)


W2 = ('兄', '弟')
D1 = lambda: (NAME + '大問1', sheet(NAME + '大問1', '大問1', '本番 大問1 ⑴〜⑽ と同じ型', [
    K('⑴', '累乗のある計算', '正負の数・平方根', '累乗 → かけ算 → ひき算', t1, (2, 3, 2, 5), (5, 2, 4, 1), (10, 3, 3, 2), [r'× \((-\sqrt3)^2=-3\) → ○ − × − ＝ ＋ なので \(+3\)']),
    K('⑵', '分数の式のひき算', '式の計算', '通分して1本の分数に', t2, (3, 1, 2, 5, 4), (2, -3, 3, 4, 6), (3, 2, 4, 9, 8), ['× −(x−9)＝−x−9 → ○ −x＋9（両方の符号が変わる）']),
    K('⑶', '2次方程式（全体をわってから因数分解）', '2次方程式', 'わってから因数分解', t3, (3, 2, -5), (2, 6, -4), (5, 3, -6), [r'× \((x-3)(x+6)=0\) から \(x=-3,\ 6\) → ○ 符号は反対になる']),
    K('⑷', '反比例の式をつくって、自然数の組を数える', '反比例', 'かけると一定 → 約数', t4, (2, -5, -4), (1, -3, -9), (2, -6, -6), [r'× \(x\times y=24\) の約数を全部数える → ○ \(x+2\) は 3 以上の約数だけ']),
    K('⑸', '解を代入して a，b を求める', '連立方程式', '解を代入 → a, b の連立方程式', t5, (0, 3, -1, 2, 5, (1, -2, 4, 1)), (0, 1, -2, 3, 4, (1, -3, 2, 1)), (0, 3, -2, 5, 4, (1, -3, 4, 1)), [r'× \(-3b\times(-2)=-6b\) → ○ \(+6b\)']),
    K('⑹', '残った金額の比から方程式をつくる', '方程式の利用', '残りを x で表して比例式', t6, (W2, 'ガム', 80, 6, 4, 1, 3), (('姉', '妹'), 'ジュース', 120, 5, 3, 3, 5, '本'), (W2, 'パン', 70, 8, 5, 4, 7), ['× 買った個数の比 8：5 を使う → ○ 4：7 は「残ったお金」の比']),
    K('⑺', '同じものを3人で分ける', '場合の数', 'A の数で場合分け', t7, ('みかん', 4, 0, '個'), ('えんぴつ', 6, 1, '本'), ('クッキー', 6, 0, '枚'), ['× クッキーを1枚ずつ区別して数える → ○ 同じものなので「何枚もらうか」だけを数える']),
    K('⑻', 'AP＋BP を最小にする点', '1次関数', 'y 軸で折り返して一直線にする', t8, ((2, 5), (4, 2)), ((1, 4), (5, 1)), ((2, 5), (8, 1)), ['× 直線 AB と y 軸の交点を答える → ○ A を折り返した A′ と B を結ぶ']),
    K('⑼', '折り返した角', '平行線と角', '錯角・折り返した角・外角', t9, (65,), (62, True), (72,), ['× 180−72＝108 → ○ 72° は2つある。72＋72＝144']),
    K('⑽', '円錐の展開図の中心角', '空間図形', '弧の長さ＝底面の円周', t10, (8, 2), (9, 6), (10, 4), [r'× \(360°\times\dfrac{10}{4}\) と逆にする → ○ 小さい方（底面の半径）が分子']),
], '大問1 全10問。時間のめやす 20分'))


# ---------- 大問2 ----------
N_ = r'\([\,n\,]\) は \(n\) の整数部分を表すものとします。例えば \([\,2.25\,]=2\) です。'


def u1(a, b):
    n = a * a * b; s = math.isqrt(n)
    return X(r'\([\,%d\sqrt{%d}\,]\) の値を答えなさい。' % (a, b), m(str(s)), [S('√ の中に入れる', [(r'%d\sqrt{%d}=\sqrt{%d\times%d}=\sqrt{%d}' % (a, b, a * a, b, n), '外の %d は2乗して中へ' % a)]),
                                                                        S('2乗の数ではさむ', [(r'%d<%d<%d' % (s * s, n, (s + 1) ** 2), '%d²＝%d、%d²＝%d' % (s, s * s, s + 1, (s + 1) ** 2)), (r'%d<\sqrt{%d}<%d' % (s, n, s + 1), '整数部分は %d' % s)])], 26)


def u2(b, c):
    """x²−bx−c＝0（c は負もある）"""
    d = b * b + 4 * c; s = math.isqrt(d); v = (b + math.sqrt(d)) / 2; n = int(v)
    lo, hi = Fr(b + s, 2), Fr(b + s + 1, 2); ck(n <= lo and hi <= n + 1)
    sg = '-%d' % c if c > 0 else '+%d' % -c
    dec = lambda q: '%g' % float(q)
    return X(r'方程式 \(x^{2}-%dx%s=0\) の解のうち，大きい方を \(\alpha\) とするとき，\([\,\alpha\,]\) の値を答えなさい。' % (b, sg), m(str(n)), [
        S('解の公式で解く', [(r'x=\dfrac{%d\pm\sqrt{(-%d)^{2}-4\times1\times(%d)}}{2}' % (b, b, -c), ''), (r'\alpha=\dfrac{%d+\sqrt{%d}}{2}' % (b, d), '大きい方は ＋')]),
        S('√%d をはさむ' % d, [(r'%d<\sqrt{%d}<%d' % (s, d, s + 1), '%d＜%d＜%d' % (s * s, d, (s + 1) ** 2)), (r'%d<%d+\sqrt{%d}<%d' % (b + s, b, d, b + s + 1), '%d をたす' % b), (r'%s<\alpha<%s' % (dec(lo), dec(hi)), '2でわる。整数部分は %d' % n)])], 34)


def u3(p, k, r):
    """[p − k√m]＝r"""
    ms = [z for z in range(1, 400) if math.floor(p - k * math.sqrt(z) + 1e-12) == r]
    lo, hi = p - r - 1, p - r
    ck(ms == [z for z in range(1, 400) if lo * lo < k * k * z <= hi * hi])
    return X(r'\([\,%d-%d\sqrt{m}\,]=%d\) となる整数 \(m\) をすべて答えなさい。' % (p, k, r), m('m=' + ',\\ '.join(map(str, ms))), [
        S('%d√m の範囲になおす' % k, [(r'%d\leqq %d-%d\sqrt{m}<%d' % (r, p, k, r + 1), '整数部分が %d' % r), (r'%d<%d\sqrt{m}\leqq%d' % (lo, k, hi), '%d からひく数の範囲' % p)]),
        S('2乗してくらべる', [(r'%d<%dm\leqq%d' % (lo * lo, k * k, hi * hi), '%d²、%d²m、%d²' % (lo, k, hi))], '<p>%d より大きく %d 以下の %d の倍数は %s。%d でわって %s</p>' % (lo * lo, hi * hi, k * k, '、'.join(str(k * k * z) for z in ms), k * k, m('m=' + ',\\ '.join(map(str, ms)))))], 36)


D2 = lambda: (NAME + '大問2', sheet(NAME + '大問2', '大問2', '本番 大問2 ⑴〜⑶ と同じ型', [
    K('⑴', '√ のついた数の整数部分', '平方根', '√ の中に入れて2乗の数ではさむ', u1, (3, 5), (5, 2), (3, 7), [r'× \(\sqrt7\) の整数部分 2 を3倍して 6 → ○ 3 を √ の中に入れてから調べる']),
    K('⑵', '2次方程式の解の整数部分', '2次方程式・平方根', '解の公式 → はさむ', u2, (3, 1), (7, -4), (5, 2), ['× 小さい方の解で考える → ○ 大きい方は ＋ の方']),
    K('⑶', '整数部分が決まっている式', '平方根', '「○以上○未満」の形にする', u3, (9, 2, 3), (8, 3, 1), (12, 3, 2), ['× 1つ見つけて終わりにする → ○ 「すべて」なので、範囲に入る数を全部さがす']),
], '大問2 全3問。時間のめやす 10分', (N_ + '次の各問いに答えなさい。', '', 0)))


# ---------- 大問3 ----------
def _bagq(ct, pt, k):
    cs = list(ct); balls = [c for c in cs for _ in range(ct[c])]
    al = list(combinations(range(len(balls)), k)); d = {}
    for t in al: d.setdefault(tuple(sorted((balls[i] for i in t), key=cs.index)), []).append(t)
    rows = [(kk, sum(pt[c] for c in kk), len(v)) for kk, v in d.items()]
    return balls, len(al), sorted(rows, key=lambda r: r[1])


def _qb(ct, pt, k):
    return '袋の中に%s入っています。この袋から%d個同時に取り出し，%sもらえます。' % ('，'.join('%s玉が%d個' % (c, n) for c, n in ct.items()), k, '，'.join('%s玉1個につき%d点' % (c, pt[c]) for c in ct))


def _tb(rows, hl=()):
    return tbl(['取り出す玉'] + ['・'.join(r[0]) for r in rows], [['得点'] + ['<b>%d</b>' % r[1] for r in rows], ['取り出し方'] + [str(r[2]) for r in rows]], fs=9 if len(rows) > 5 else 9.5)


B1 = ({'赤': 1, '白': 1, '黒': 2}, {'赤': 50, '白': 20, '黒': 10}, 2)
B2 = ({'赤': 1, '白': 2, '黒': 2}, {'赤': 100, '白': 20, '黒': 10}, 2)
B3 = ({'赤': 1, '白': 3, '黒': 2}, {'赤': 100, '白': 30, '黒': 10}, 3)


def _al(n, k):
    return (r'\dfrac{%s}{%s}=%d' % (r'\times'.join(str(n - i) for i in range(k)), r'\times'.join(str(k - i) for i in range(k)), math.comb(n, k)), '%d個から%d個（順番は関係ない）' % (n, k))


def v1(ct, pt, k, full=True):
    balls, N, rows = _bagq(ct, pt, k); n = len({r[1] for r in rows})
    return X((_qb(ct, pt, k) if full else '') + '合計得点は全部で何通りありますか。', '%d 通り' % n, [S('組み合わせを全部書いて、得点を出す', None, tbl(['取り出す玉', '合計得点'], [['・'.join(r[0]), '<b>%d 点</b>' % r[1]] for r in rows], fs=9.5) + '<p>得点はすべてちがうので %d 通り。</p>' % n)], 28, bag(balls) if full else '', 28)


def v2(ct, pt, k, s, full=True):
    balls, N, rows = _bagq(ct, pt, k); r = [z for z in rows if z[1] == s]; ck(len(r) == 1); r = r[0]; p = Fr(r[2], N)
    how = '×'.join('%d' % math.comb(ct[c], r[0].count(c)) for c in ct if r[0].count(c))
    return X((_qb(ct, pt, k) if full else '') + '合計得点が%d点となる確率を求めなさい。' % s, m(F(p)), [
        S('全部の取り出し方を数える', [_al(len(balls), k)], '<p class="g">同じ色の玉も、白1・白2 のように区別して数える。</p>'),
        S('%d点になる取り出し方を数える' % s, None, '<p>%d点＝%s（%s）。取り出し方は %s <b>%d 通り</b>。</p>' % (s, '＋'.join(str(pt[c]) for c in r[0]), '・'.join(r[0]), ('%s＝' % how if '×' in how else ''), r[2]) + calc([(r'\dfrac{%d}{%d}' % (r[2], N) + ('=' + F(p) if p.denominator != N else ''), '')], 'sm'))], 28)


def v3(ct, pt, k, s, full=True):
    balls, N, rows = _bagq(ct, pt, k); ok = [z for z in rows if z[1] >= s]; c = sum(z[2] for z in ok); p = Fr(c, N)
    return X((_qb(ct, pt, k) if full else '') + '合計得点が%d点以上となる確率を求めなさい。' % s, m(F(p)), [
        S('得点ごとに取り出し方を数える', None, _tb(rows) + '<p>%s 通り。</p>' % ('＋'.join(str(z[2]) for z in ok) + '＝<b>%d</b>' % c if len(ok) > 1 else '<b>%d</b>' % c)),
        S('確率を求める', [(r'\dfrac{%d}{%d}' % (c, N) + ('=' + F(p) if p.denominator != N else ''), '全部で %d 通り' % N)])], 30)


D3 = lambda: (NAME + '大問3', sheet(NAME + '大問3', '大問3', '本番 大問3 ⑴〜⑶ と同じ型', [
    K('⑴', '合計得点は何通りか', '場合の数', '取り出す玉の組み合わせを全部書く', v1, B1, B2, B3 + (False,), ['× 赤を2個取る組み合わせを入れる → ○ 赤玉は1個しかない']),
    K('⑵', '合計得点が○点になる確率', '確率', '玉を区別して全部を数える', v2, B1 + (30,), B2 + (30,), B3 + (50, False), [r'× ⑴ の 6 通りを使って \(\dfrac16\) → ○ 得点によって出やすさがちがう。20 通りで考える']),
    K('⑶', '合計得点が○点以上になる確率', '確率', '得点ごとの表をつくる', v3, B1 + (50,), B2 + (100,), B3 + (90, False), ['× 「90点以上」に 90点 を入れ忘れる → ○ 白玉3個の 90点 も入る']),
], '大問3 全3問。時間のめやす 12分', (_qb(*B3) + '次の各問いに答えなさい。', bag(['白', '白', '赤', '白', '黒', '黒']), 32)))


# ---------- 大問4 ----------
def _kx(k): return ('' if k == 1 else F(k)) + 'x^{2}'


def w1(k, full=True):
    k = Fr(k); t = 1 / k; ck(k * t * t == t)
    e = lambda v: F(v)
    q = r'放物線 \(y=%s\) 上に点Eがあり，四角形 ODEF は正方形です（点Dは \(y\) 軸上，点Fは \(x\) 軸の負の部分）。点Eの座標を求めなさい。' % _kx(k) if full else '点Eの座標を求めなさい。'
    if k > 1 or k == 1: rows = [(r't=%st^{2}' % ('' if k == 1 else F(k)), '(−t)²＝t²'), (r'%st^{2}-t=0' % ('' if k == 1 else F(k)), ''), (r't(%s-1)=0' % ('t' if k == 1 else F(k) + 't'), ''), (r't=0,\ %s' % F(t), 't＞0')]
    else: rows = [(r't=%st^{2}' % F(k), '(−t)²＝t²'), (r'%dt=t^{2}' % t, '両辺に %d をかける' % t), (r't(t-%d)=0' % t, ''), (r't=0,\ %d' % t, 't＞0 だから t＝%d' % t)]
    return X(q, m(r'\left(-%s,\ %s\right)' % (F(t), F(t)) if t.denominator > 1 else '(-%d,\\ %d)' % (t, t)), [
        S('1辺を t とおくと E(−t, t)', None, '<p>正方形なので OF＝FE＝' + m('t') + '。F は左側なので ' + m('x') + ' 座標は ' + m('-t') + '。</p>', fig_para_rect(k, float(t), 1, W=150, H_=130), 36),
        S('放物線の式に入れる', rows)], 30, fig_para_rect(k, float(t), 1, W=150, H_=130) if full else '', 34)


def w2(k, L, full=True):
    k = Fr(k); n = int(1 / k); a = next(z for z in range(1, 60) if 2 * (z + k * z * z) == L); hf = L // 2 * n
    ka = ('' if k == 1 else F(k)) + 'a^{2}'
    ck(a * a + n * a == hf); o_ = a + n
    q = (r'放物線 \(y=%s\) 上に点B，\(x\) 軸上に点A\((a,\ 0)\)（\(a>0\)），\(y\) 軸上に点Cをとり，長方形 OABC をつくります。' % _kx(k) if full else '四角形 ') + ('周の長さが %d のとき，\\(a\\) の値を求めなさい。' % L if full else 'OABC の周の長さが %d となるとき，\\(a\\) の値を求めなさい。' % L)
    rows = [(r'2\left(a+%s\right)=%d' % (ka, L), '（横＋縦）×2'), (r'a+%s=%d' % (ka, L // 2), '2でわる')]
    if n > 1: rows.append((r'%da+a^{2}=%d' % (n, hf), '両辺に %d をかける' % n))
    rows += [(r'a^{2}+%sa-%d=0' % (n if n > 1 else '', hf), ''), (r'(a+%d)(a-%d)=0' % (o_, a), ''), (r'a=%d' % a, 'a＞0')]
    return X(q, m('a=%d' % a), [S('横と縦を a で表す', None, '<p>横 OA＝%s、縦 AB＝%s（B の ' % (m('a'), m(ka)) + m('y') + ' 座標）</p>'), S('方程式をつくって解く', rows)], 32, fig_para_rect(k, a, 2, W=150, H_=150, sq=False) if full else '', 32)


def w3(t, A, B, k=None):
    """正方形の1辺 t、長方形 A(A,0) B(A,B)"""
    Gp, M = (Fr(-t, 2), Fr(t, 2)), (Fr(A, 2), Fr(B, 2)); a = (M[1] - Gp[1]) / (M[0] - Gp[0]); b = M[1] - a * M[0]
    full = k is None
    fs = fig_para_rect(Fr(1, t), A, 3, rect=(A, B), W=165, H_=170, para=not full)
    q = ('O(0, 0)，D(0, %d)，E(−%d, %d)，F(−%d, 0) の正方形 ODEF と，A(%d, 0)，B(%d, %d)，C(0, %d) の長方形 OABC があります。正方形の対角線の交点Gを通り，六角形 ABCDEF の面積を2等分する直線の式を求めなさい。' % (t, t, t, t, A, A, B, B)
         if full else '⑵のとき，点Gを通り，六角形 ABCDEF の面積を2等分する直線の式を求めなさい。')
    p = lambda z: '%s,\\ %s' % (F(z[0]), F(z[1]))
    return X(q, m('y=' + lin(a, b)), [
        S('通る点をさがす', None, '<p>正方形も長方形も、<b>対角線の交点</b>を通る直線で半分に分かれる。→ G と、長方形のまん中 M を通る直線。</p>', fs, 42),
        S('G と M の座標', [(r'\text{G}\left(%s\right)' % p(Gp), 'O と E のまん中'), (r'\text{M}\left(%s\right)' % p(M), 'O と B(%d, %d) のまん中' % (A, B))]),
        S('直線 GM の式', [(r'\text{傾き}=%s' % F(a), '%s 進んで %s 上がる' % (str(M[0] - Gp[0]), str(M[1] - Gp[1])) if (M[0] - Gp[0]).denominator == 1 else ''), (r'y=%s' % lin(a, b), 'M の座標を入れて切片を出す')])], 34, '' if not full else fig_para_rect(Fr(1, t), A, 0, rect=(A, B), W=150, H_=150, para=False), 34)


Q4 = r'図のように，放物線 \(y=\dfrac{1}{4}x^{2}\) 上に2点B，Eがあります。四角形 OABC は長方形，四角形 ODEF は正方形で，正方形の対角線の交点をGとします。点Aの \(x\) 座標 \(a\) は正，点Fの \(x\) 座標は負です。次の各問いに答えなさい。'
D4 = lambda: (NAME + '大問4', sheet(NAME + '大問4', '大問4', '本番 大問4 ⑴〜⑶ と同じ型', [
    K('⑴', '正方形の頂点の座標（1辺を t とおく）', '関数 y＝ax²', '1辺を文字でおく', w1, (Fr(1, 3),), (2,), (Fr(1, 4), False), ['× E(4, 4) → ○ E は左側にあるので x 座標は −4']),
    K('⑵', '長方形の周の長さから a を求める', '関数 y＝ax²・2次方程式', '横と縦を a で表す', w2, (1, 24), (Fr(1, 3), 36), (Fr(1, 4), 48, False), [r'× \(a=-12\) も答えに書く → ○ \(a\) は正なので 8 だけ']),
    K('⑶', '面積を2等分する直線', '1次関数', 'まん中の点を2つ通る直線', w3, (2, 6, 18), (4, 8, 10), (4, 8, 16, 1), ['× G と B を結ぶ → ○ 長方形のまん中 M を通す']),
], '大問4 全3問。時間のめやす 15分', (Q4, fig_para_rect(Fr(1, 4), 8, 0), 46)))


# ---------- 大問5 ----------
def rt(n):
    """√n を LaTeX に（外に出せるだけ出す）"""
    o = max(i for i in range(1, int(math.sqrt(n)) + 1) if n % (i * i) == 0); r = n // (o * o)
    return (str(o) if r == 1 else ('' if o == 1 else str(o)) + r'\sqrt{%d}' % r)


def dec(x): return F(x)


def y1(ab, qd, full=True):
    c = math.isqrt(ab * ab + qd * qd); ck(c * c == ab * ab + qd * qd)
    return X(('長方形 ABCD を CP を折り目として，頂点Bが辺AD上の点Qに重なるように折り返しました。AB＝%d cm，QD＝%d cm のとき，' % (ab, qd) if full else '') + 'CQ の長さを求めなさい。', '%d cm' % c, [
        S('直角三角形 CDQ を見つける', None, '<p>CD＝AB＝%d cm、∠D＝90°。CQ は斜辺。</p>' % ab, fig_foldrect(ab, qd, 1), 42),
        S('三平方の定理', [(r'\text{CQ}^{2}=%d^{2}+%d^{2}=%d' % (qd, ab, c * c), '底辺²＋高さ²＝斜辺²'), (r'\text{CQ}=%d' % c, 'CQ＞0')])], 26, fig_foldrect(ab, qd) if full else '', 36)


def y2(ab, qd, full=True):
    c = math.isqrt(ab * ab + qd * qd); aq = c - qd; x = Fr(aq * aq + ab * ab, 2 * ab); ck(aq ** 2 + (ab - x) ** 2 == x * x)
    return X(('⑴ と同じように折り返しました。AB＝%d cm，QD＝%d cm，BC＝%d cm のとき，' % (ab, qd, c) if full else '') + 'PQ の長さを求めなさい。', m(F(x)) + ' cm', [
        S('PQ＝x とおいて、△APQ の3辺を表す', [(r'\text{AQ}=%d-%d=%d' % (c, qd, aq), 'AD＝BC＝CQ＝%d' % c), (r'\text{PB}=\text{PQ}=x', '折り返した辺'), (r'\text{AP}=%d-x' % ab, '')], fig=fig_foldrect(ab, qd, 2), fw=42),
        S('三平方の定理の式をつくる', [(r'%d^{2}+(%d-x)^{2}=x^{2}' % (aq, ab), '底辺²＋高さ²＝斜辺²'), (r'%d+%d-%dx+x^{2}=x^{2}' % (aq * aq, ab * ab, 2 * ab), 'x² が消える'), (r'%dx=%d' % (2 * ab, aq * aq + ab * ab), ''), (r'x=\dfrac{%d}{%d}' % (aq * aq + ab * ab, 2 * ab) + '=' + F(x), '')])], 34, fig_foldrect(ab, qd) if full else '', 36)


def y3(p, q, full=True):
    n = p * p + q * q; r = rt(n); v2_ = Fr(p * p * q * q, n)       # QH²
    s = p * q
    if '\\' not in r: ans = F(Fr(s, int(r))); last = []
    else:
        o = max(i for i in range(1, int(math.sqrt(n)) + 1) if n % (i * i) == 0); z = n // (o * o); c = Fr(s, o * z)
        ans = (r'\dfrac{%s\sqrt{%d}}{%d}' % (c.numerator if c.numerator > 1 else '', z, c.denominator) if c.denominator > 1 else '%s\\sqrt{%d}' % (c.numerator if c.numerator > 1 else '', z))
        ck(c * c * z == v2_); last = [(r'=%s' % ans, '分母と分子に √%d をかける' % z)]
    return X('∠PQC＝90°，PQ＝%d cm，QC＝%d cm の直角三角形 PQC があります。点Qから辺PCにひいた垂線の長さを求めなさい。' % (p, q) if full else '点Qから辺PCにひいた垂線の長さを求めなさい。', m(ans) + ' cm', [
        S('PC を求める' if full else '△PQC は ∠Q＝90° の直角三角形', [(r'\text{PC}=\sqrt{%d^{2}+%d^{2}}=%s' % (p, q, r if '\\' not in r or r.startswith('\\') else r'\sqrt{%d}=%s' % (n, r)), 'PQ＝%d、QC＝%d' % (p, q))], fig=fig_rtri(p, q, str(p), str(q), perp=True) if full else fig_foldrect(9, 12, 3), fw=38 if full else 46),
        S('面積を2通りに表す', [(r'\dfrac{1}{2}\times%s\times\text{QH}=\dfrac{1}{2}\times%d\times%d' % (r, p, q), ''), (r'\text{QH}=\dfrac{%d}{%s}' % (s, r), '')] + last)], 34, fig_rtri(p, q, str(p), str(q)) if full else '', 34)


D5 = lambda: (NAME + '大問5', sheet(NAME + '大問5', '大問5', '本番 大問5 ⑴〜⑶ と同じ型', [
    K('⑴', '折り返した辺と直角三角形', '三平方の定理', '直角三角形 CDQ を見つける', y1, (12, 5), (15, 8), (9, 12, False), ['× CQ＝AB＝9 cm → ○ CQ と等しいのは、折る前の辺 CB']),
    K('⑵', '折り返した辺を x とおく', '三平方の定理・方程式', '△APQ で式をつくる', y2, (12, 9), (4, 3), (9, 12, False), [r'× \((9-x)^2=81-x^2\) → ○ \(81-18x+x^2\)']),
    K('⑶', '直角三角形の垂線の長さ', '三平方の定理・面積', '面積を2通りに表す', y3, (3, 4), (4, 8), (5, 15, False), [r'× 分母に √ を残したまま答える → ○ 有理化する']),
], '大問5 全3問。時間のめやす 15分', ('図のように，長方形 ABCD を CP を折り目として，頂点Bが辺AD上の点Qに重なるように折り返しました。AB＝9 cm，QD＝12 cm です。次の各問いに答えなさい。', fig_foldrect(9, 12), 52)))


# ---------- 大問6 ----------
def z1(a, full=True):
    r = Fr(a, 2)
    return X(('1辺が %d cm の立方体の中に，すべての面に接する球が入っています。' % a if full else '') + '球の表面積を求めなさい。', m(r'%d\pi' % (a * a)) + ' cm²', [
        S('球の半径', [(r'\text{半径}=\dfrac{%d}{2}=%d' % (a, r), '直径＝立方体の1辺')], fig=fig_cube_ball('%d' % a), fw=36), S('表面積の公式', [(r'4\pi r^{2}=4\pi\times%d^{2}=%d\pi' % (r, a * a), '')])], 22, fig_cube_ball('%d' % a) if full else '', 32)


def z2(a, b, c, full=True):
    n = a * a + b * b + c * c; cube = a == b == c
    f = lambda st: fig_boxdiag('%d' % a, '%d' % b, '%d' % c, st=st, **({} if cube else dict(w=40 + 12 * a, h=24 + 14 * c, dx=14 + 8 * b, dy=-(8 + 7 * b))))
    r = rt(n)
    return X(('1辺が %d cm の立方体の' % a if cube else '縦 %d cm，横 %d cm，高さ %d cm の直方体の' % (b, a, c)) + '対角線の長さを求めなさい。' if full else '立方体の対角線の長さを求めなさい。', m(r) + ' cm', [
        S('√（縦²＋横²＋高さ²）', [(r'\sqrt{%d^{2}+%d^{2}+%d^{2}}' % (b, a, c), '三平方の定理を2回'), (r'=\sqrt{%d}=%s' % (n, r), '')], fig=f(1), fw=38)], 24, f(0) if full else '', 32)


def z3a(R_, h, r):
    x = Fr(h * (R_ - r), R_); ck(x.denominator == 1); g_ = math.gcd(r, R_)
    return X('底面の半径が %d cm，高さが %d cm の円錐の中に，底面の半径が %d cm の円柱が図のように入っています。円柱の高さを求めなさい。' % (R_, h, r), '%d cm' % x, [
        S('断面で相似を見つける', None, '<p>黄色の三角形と全体の三角形は相似。相似比は %d：%d＝%d：%d。</p>' % (r, R_, r // g_, R_ // g_), fig_cone_cut(r, float(x), h, R_, str(r), str(R_), 'x', str(h)), 46),
        S('高さの比', [(r'(%d-x):%d=%d:%d' % (h, h, r // g_, R_ // g_), '小さい方の高さは %d−x' % h), (r'%d(%d-x)=%d' % (R_ // g_, h, h * r // g_), ''), (r'x=%d' % x, '')])], 28, fig_cone_cut(r, float(x), h, R_, str(r), str(R_), 'x', str(h)), 40)


def z3b(a, c):
    """立方体の1辺 a、円錐の底面の半径 c√2。高さ"""
    hw = Fr(a, 2); k = Fr(hw, c); h = Fr(a) / (1 - k); ck(h.denominator == 1)
    s2 = lambda v: ('' if v == 1 else str(v)) + r'√2'
    fg = fig_cone_cut(a / math.sqrt(2), a, float(h), c * math.sqrt(2), s2(int(hw)), s2(c), str(a), 'h')
    return X('底面の半径が ' + m(r'%d\sqrt{2}' % c) + ' cm の円錐の中に，1辺 %d cm の立方体が，上の面の4つの頂点が側面に接し，底面が円錐の底面に重なるように入っています。円錐の高さを求めなさい。' % a, '%d cm' % h, [
        S('立方体の対角の頂点を通る断面', None, '<p>上の面の対角線は ' + m(r'%d\sqrt{2}' % a) + '。半分は ' + m(r'%d\sqrt{2}' % hw) + '。</p>', fg, 46),
        S('相似', [(r'%s:%s=%d:%d' % (r'%d\sqrt2' % hw, r'%d\sqrt2' % c, k.numerator, k.denominator), '相似比'), (r'(h-%d):h=%d:%d' % (a, k.numerator, k.denominator), ''), (r'%dh-%d=%sh' % (k.denominator, k.denominator * a, k.numerator if k.numerator > 1 else ''), ''), (r'h=%d' % h, '')])], 28)


def z3(kind, *p):
    if kind == 'a': return z3a(*p)
    if kind == 'b': return z3b(*p)
    a, c = p; hw = a // 2; k = Fr(hw, c); h = Fr(a) / (1 - k); r = Fr(a, 2)
    vc, vb = Fr(1, 3) * 2 * c * c * h, Fr(4, 3) * r ** 3; q = vc / vb
    fg = fig_cone_cut(a / math.sqrt(2), a, float(h), c * math.sqrt(2), '%d√2' % hw, '%d√2' % c, str(a), 'h')
    return X('円錐と球の体積の比を求めなさい。', '%d：%d' % (q.numerator, q.denominator), [
        S('立方体の対角の頂点と円錐の頂点を通る面で切る', None, '<p>上の面の対角線は ' + m(r'%d\sqrt{2}' % a) + ' cm。まん中から頂点までは ' + m(r'%d\sqrt{2}' % hw) + ' cm。</p>', fg, 60),
        S('相似で円錐の高さ h を求める', [(r'%d\sqrt2:%d\sqrt2=%d:%d' % (hw, c, k.numerator, k.denominator), '底辺の半分どうしの比'), (r'(h-%d):h=%d:%d' % (a, k.numerator, k.denominator), '高さの比も同じ'), (r'%dh-%d=%sh' % (k.denominator, k.denominator * a, k.numerator if k.numerator > 1 else ''), ''), (r'h=%d' % h, '')]),
        S('体積の比', [(r'\text{円錐}=\dfrac{1}{3}\times\pi\times(%d\sqrt2)^{2}\times%d=%s\pi' % (c, h, F(vc)), '(%d√2)²＝%d' % (c, 2 * c * c)), (r'\text{球}=\dfrac{4}{3}\pi\times%d^{3}=%s\pi' % (r, F(vb)), ''), (r'%s\pi:%s\pi=%d:%d' % (F(vc), F(vb), q.numerator, q.denominator), '')])], 40)


def fig6():
    f = HFig(230, 190); a, dx, dy = 52, 20, -13; x0, y0 = 79, 160
    fr_, b = _cube_(f, x0, y0, a, dx, dy)
    cx, cy = x0 + a / 2 + dx / 2, y0 + dy / 2
    f.path('M%d,%.1f A88,20 0 0 0 %d,%.1f' % (cx - 88, cy, cx + 88, cy), '#111', 2); f.path('M%d,%.1f A88,20 0 0 1 %d,%.1f' % (cx - 88, cy, cx + 88, cy), '#777', 1.3, 'none', '4 3')
    f.line(cx, 14, cx - 88, cy, '#111', 2); f.line(cx, 14, cx + 88, cy, '#111', 2)
    f.circle(cx, y0 - a / 2 + dy / 2, a / 2, RED, 1.8, 'none')
    return f.svg()


def _cube_(f, x0, y0, a, dx, dy):
    from hc import _cube
    return _cube(f, x0, y0, a, a, dx, dy)


D6 = lambda: (NAME + '大問6', sheet(NAME + '大問6', '大問6', '本番 大問6 ⑴〜⑶ と同じ型', [
    K('⑴', '立方体にぴったり入る球の表面積', '球', '球の直径＝立方体の1辺', z1, (6,), (10,), (4, False), ['× 半径を 4 cm にする → ○ 4 cm は直径。半径は 2 cm']),
    K('⑵', '立方体・直方体の対角線', '三平方の定理（空間）', '√（縦²＋横²＋高さ²）', z2, (3, 3, 3), (3, 2, 6), (4, 4, 4, False), [r'× 面の対角線 \(4\sqrt2\) を答える → ○ 立方体の中を通る線']),
    K('⑶', '円錐の中に入った立体（断面と相似）', '相似・体積', '断面の図をかいて相似を使う', z3, ('a', 6, 12, 2), ('b', 6, 9), ('c', 4, 4), [r'× 断面の長方形の横を 4 cm にする → ○ 対角の頂点を通るので \(4\sqrt2\) cm']),
], '大問6 全3問。時間のめやす 15分', ('図のように，円錐の中に立方体が，上の面の4つの頂点が円錐の側面に接し，底面が円錐の底面に接するように入っています。また，立方体の中に，すべての面に接する球が入っています。立方体の1辺は 4 cm，円錐の底面の半径は \\(4\\sqrt{2}\\) cm です。次の各問いに答えなさい。', fig6(), 44)))

D = {1: D1, 2: D2, 3: D3, 4: D4, 5: D5, 6: D6}
TITLES = {1: '小問集合（計算・方程式・反比例・場合の数・折り返しの角・円錐の展開図）', 2: '整数部分を表す記号［n］', 3: '玉を取り出す確率（合計得点）', 4: '放物線と長方形・正方形（周の長さ・面積の2等分）', 5: '長方形の折り返し（三平方の定理）', 6: '円錐の中の立方体と球（対角線・断面の相似・体積の比）'}
