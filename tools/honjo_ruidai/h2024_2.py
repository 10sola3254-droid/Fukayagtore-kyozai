# -*- coding: utf-8 -*-
"""本庄東 2024年度 推薦第2回 数学 類題プリント（大問1〜6）"""
from hc import *   # noqa
from itertools import product
from h2026_1 import rt
from h2026_2 import sgn, ja
from h2024_1 import tr3
NAME = '本庄東 2024 推薦第2回 数学 類題プリント　'
rad = math.radians
co = lambda a, v: ('' if a == 1 else '-' if a == -1 else str(a)) + v


# ---------- 大問1 ----------
def t1(a, b, c, d):
    v = a * a - b * b; ck(v % c == 0); q = v // c
    return X(r'\(\{%d^{2}-(-%d)^{2}\}\div%d+%d\) を計算しなさい。' % (a, b, c, d), str(q + d), [
        S('{ } の中を計算する', [(r'%d^{2}=%d,\quad(-%d)^{2}=%d' % (a, a * a, b, b * b), '−が2個なので ＋%d' % (b * b)), (r'%d-%d=%d' % (a * a, b * b, v), '')]), S('わり算 → たし算', [(r'\dfrac{%d}{%d}+%d=%d+%d=%d' % (v, c, d, q, d, q + d), '')])], 24)


def t2(a, b, m1, c, n):
    """(ax−b)/m1 − (x−c)/n"""
    L = m1 * n; ck(math.gcd(m1, n) == 1); x, y = a * n - m1, -b * n + c * m1
    return X(r'\(\dfrac{%dx-%d}{%d}-\dfrac{x-%d}{%d}\) を計算しなさい。' % (a, b, m1, c, n), m(r'\dfrac{%dx%s}{%d}' % (x, sgn(y), L)), [
        S('分母を %d にそろえる' % L, [(r'\dfrac{%d(%dx-%d)-%d(x-%d)}{%d}' % (n, a, b, m1, c, L), '分子に ( ) をつける')]),
        S('( ) をはずしてまとめる', [(r'=\dfrac{%dx-%d-%dx+%d}{%d}' % (a * n, b * n, m1, c * m1, L), '−%d×(−%d)＝＋%d' % (m1, c, c * m1)), (r'=\dfrac{%dx%s}{%d}' % (x, sgn(y), L), '')])], 26)


def t3(a, b, c):
    n = a * b; k = math.isqrt(c // n); ck(k * k * n == c); r = r'\sqrt{%d}' % n
    return X(r'\(\sqrt{%d}\times\sqrt{%d}+\sqrt{%d}\) を計算しなさい。' % (a, b, c), m('%d%s' % (k + 1, r)), [
        S('同じ √ にそろえてたす', [(r'\sqrt{%d}\times\sqrt{%d}=%s' % (a, b, r), '√ の中どうしをかける'), (r'\sqrt{%d}=\sqrt{%d\times%d}=%d%s' % (c, k * k, n, k, r), ''), (r'%s+%d%s=%d%s' % (r, k, r, k + 1, r), '√%d が 1個＋%d個' % (n, k))])], 22)


def t4(f1, f2, c, k1, d1, d2, e, k2):
    """f1 x+f2 y＝c（×k1）、d1 x+d2 y＝e（×k2）→ x の係数がそろう"""
    p, q, r = [int(z * k1) for z in (Fr(*f1), Fr(*f2), Fr(c))]; s, t, u = [Fr(z) * k2 for z in (d1, d2, e)]; ck(all(z.denominator == 1 for z in (s, t, u)) and p == s and Fr(*f1) * k1 == p and Fr(*f2) * k1 == q); s, t, u = map(int, (s, t, u))
    y = Fr(r - u, q - t); x = Fr(r - q * y, p); ck(x.denominator == 1 and y.denominator == 1 and s * x + t * y == u); x, y = int(x), int(y)
    fr = lambda z, v: r'\dfrac{%s}{%d}%s' % (z[0], z[1], v); dd = ('+' if not d2.startswith('-') else '') + d2 + 'y'
    return X(r'連立方程式 \(\begin{cases}%s+%s=%d\\[1mm]%sx%s=%s\end{cases}\) を解きなさい。' % (fr(f1, 'x'), fr(f2, 'y'), c, d1, dd, e), m('x=%d,\\ y=%d' % (x, y)), [
        S('整数の式に直す', [(r'%s+%dy=%d\ \cdots\text{①}' % (co(p, 'x'), q, r), '上の式×%d' % k1), (r'%s%s=%d\ \cdots\text{②}' % (co(s, 'x'), sgn(t, 'y'), u), '下の式×%d' % k2)]),
        S('①−② で x を消す', [(r'%dy=%d\ \to\ y=%d' % (q - t, r - u, y), ''), (r'%s%s=%d\ \to\ x=%d' % (co(s, 'x'), sgn(t * y), u, x), '②に y＝%d' % y)])], 36)


def t5(n, tot, odd=False):
    h = n // 2; x = tot // n; ck(x * n == tot and x % 2 == (1 if odd else 0)); w = '奇数' if odd else '偶数'; tm = lambda i: 'x' if i == 0 else '(x%s)' % sgn(2 * i)
    return X('連続する%d個の%sの和が %d のとき，もっとも小さい数を求めなさい。' % (n, w, tot), str(x - 2 * h), [
        S('まん中の数を x とおく', pre='<p>%s</p>' % (' ＋ '.join(m(tm(i)) for i in range(-h, h + 1)) + ' ＝ %d' % tot), rows=[(r'%dx=%d\ \to\ x=%d' % (n, tot, x), '−と＋は消える')]), S('最小の数を出す', [(r'%d-%d=%d' % (x, 2 * h, x - 2 * h), '確かめ：%s＝%d' % ('＋'.join(str(x + 2 * i) for i in range(-h, h + 1)), tot))])], 30)


def t6(a, b):
    n = b * b - a * a - 1; ck(n == sum(1 for i in range(1, 400) if a < math.sqrt(i) < b))
    return X(r'\(%d\lt\sqrt{n}\lt%d\) を満たす自然数 \(n\) は何個ありますか。' % (a, b), '%d 個' % n, [
        S('全部を2乗する', [(r'%d\lt n\lt%d' % (a * a, b * b), '%d²＝%d、%d²＝%d' % (a, a * a, b, b * b))]), S('個数を数える', [(r'%d-%d+1=%d' % (b * b - 1, a * a + 1, n), 'n は %d から %d まで' % (a * a + 1, b * b - 1))])], 24)


def t7(a, p, q):
    y1, y2 = a * p * p, a * q * q; v = Fr(y2 - y1, q - p); ck(v == a * (p + q))
    return X(r'関数 \(y=%sx^{2}\) で，\(x\) の値が %d から %d まで増加するときの変化の割合を求めなさい。' % ('-' if a == -1 else a, p, q), str(v).replace('-', '−'), [
        S('増加量を求めてわる', [(r'x=%d\to y=%d' % (p, y1), ''), (r'x=%d\to y=%d' % (q, y2), ''), (r'\dfrac{%d-%s}{%d-%d}=\dfrac{%d}{%d}=%d' % (y2, '(%d)' % y1 if y1 < 0 else y1, q, p, y2 - y1, q - p, v), 'y の増加量 ÷ x の増加量'.replace('÷', '／') if False else '分子が y の増加量')], '<p>速い方法：a(p＋q)＝%s×(%d＋%d)＝%s</p>' % (ja(a), p, q, ja(int(v))))], 26)


def t8(N, p, k):
    """N 個のうち p%。青玉 x 個を足して 全体の 1/k にする"""
    b = N * p // 100; x = Fr(N - k * b, k - 1); ck(x.denominator == 1 and x > 0 and (b + x) * k == N + x); x = int(x); pc = 100 // k
    return X('箱に %d 個の玉があり，そのうち %d%% が青玉です。青玉を何個か追加して，青玉が全体の %d%% になるようにします。何個追加すればよいですか。' % (N, p, pc), '%d 個' % x, [
        S('追加する青玉を x 個とする', None, tbl(['', 'はじめ', '追加後'], [['青玉', '%d個' % b, m('%d+x' % b)], ['全体', '%d個' % N, m('%d+x' % N)]], fs=10.5)),
        S('青玉＝全体の %d分の1' % k, [(r'%d+x=(%d+x)\times\dfrac{1}{%d}' % (b, N, k), '%d%%＝%d分の1' % (pc, k)), (r'%d(%d+x)=%d+x' % (k, b, N), '両辺に %d をかける' % k), (r'%s=%d\ \to\ x=%d' % (co(k - 1, 'x'), N - k * b, x), '')])], 34)


def t9(c):
    h = c // 2; ck(c % 2 == 0)
    return X('円周の長さが %d cm の円の面積を求めなさい。円周率は \\(\\pi\\) とします。' % c, m(r'\dfrac{%d}{\pi}' % (h * h)) + ' cm²', [
        S('半径 r を求める', [(r'2\pi r=%d\ \to\ r=\dfrac{%d}{\pi}' % (c, h), '両辺を 2π でわる')]), S('面積を求める', [(r'\pi\times\left(\dfrac{%d}{\pi}\right)^{2}=\pi\times\dfrac{%d}{\pi^{2}}' % (h, h * h), ''), (r'=\dfrac{%d}{\pi}' % (h * h), 'π を1つ約分')])], 26)


BX = {'A': (22, 58), 'B': (142, 58), 'C': (192, 22), 'D': (72, 22)}
BX.update({k2: (BX[k][0], BX[k][1] + 88) for k, k2 in zip('ABCD', 'EFGH')})
GR = [('AB', 'DC', 'EF', 'HG'), ('AD', 'BC', 'EH', 'FG'), ('AE', 'BF', 'CG', 'DH')]


def fig_box(e=None):
    f = HFig(216, 170); red = () if not e else [x for x in next(g for g in GR if e in g) if x != e]
    for g in GR:
        for x in g:
            hid = 'H' in x; c, w = (BLU, 3.6) if x == e else (RED, 3.2) if x in red else ('#777' if hid else '#111', 1.3 if hid else 2); f.line(*BX[x[0]], *BX[x[1]], c, w, '5 3' if hid else None)
    for n, (dx, dy) in dict(A=(-10, 0), B=(-9, -9), C=(10, -2), D=(-2, -10), E=(-10, 6), F=(2, 13), G=(10, 4), H=(-9, -7)).items(): f.text(BX[n][0] + dx, BX[n][1] + dy, n, 14)
    return f.svg()


def t10(e):
    r = [x for x in next(g for g in GR if e in g) if x != e]
    return X('図の直方体ABCD−EFGHで，辺%sと平行な辺をすべて答えなさい。' % e, '、'.join('辺' + x for x in r), [S('同じ向きの辺に色をつける', None, '<p>辺%s（青）と同じ向きの辺は、あと3本（赤）。</p>' % e, fig_box(e), 46)], 20, fig_box(), 40)


D1 = lambda: (NAME + '大問1', sheet(NAME + '大問1', '大問1', '本番 ⑴〜⑽ と同じ型', [
    K('⑴', '{ } のある計算', '正負の数', '{ } の中 → わり算 → たし算', t1, (6, 2, 4, 1), (9, 3, 8, 2), (8, 4, 6, 5), [r'× \((-4)^{2}=-16\) → ○ \(+16\)。だから 64−16']),
    K('⑵', '分数の形の式のひき算', '式の計算', '通分して1つの分数に', t2, (2, 1, 3, 2, 4), (4, 3, 5, 1, 2), (5, 2, 3, 3, 5), [r'× \(-3(x-3)=-3x-9\) → ○ \(-3x+9\)']),
    K('⑶', '√ のかけ算とたし算', '平方根', '同じ √ にそろえる', t3, (2, 5, 40), (3, 5, 135), (2, 7, 126), [r'× \(\sqrt{14}+\sqrt{126}=\sqrt{140}\) → ○ √ の中どうしはたせない']),
    K('⑷', '分数・小数の連立方程式', '連立方程式', '整数に直してから', t4, ((1, 3), (1, 2), 1, 6, '0.2', '0.1', '-0.2', 10), ((1, 4), (1, 2), 2, 4, '0.1', '-0.3', '-0.2', 10), ((1, 4), (5, 6), 2, 12, '0.3', '0.4', '0.6', 10), ['× 右辺の 2 に 12 をかけ忘れる → ○ 両辺の全部の項にかける']),
    K('⑸', '連続する数の和', '方程式の利用', 'まん中の数を x とおく', t5, (3, 48), (5, 75, True), (5, 130), ['× まん中の 26 を答える → ○ 聞かれているのは最小の数']),
    K('⑹', '√n の範囲と個数', '平方根', '全部を2乗してくらべる', t6, (3, 5), (6, 8), (9, 11), ['× 121−81＝40 個 → ○ 81 と 121 は入らないので 39 個']),
    K('⑺', 'y＝ax² の変化の割合', '関数 y＝ax²', '増加量どうしでわる', t7, (2, 1, 3), (-1, 2, 5), (3, 2, 6), ['× 108−12＝96 を答える → ○ x の増加量 4 でわる']),
    K('⑻', '割合と方程式', '方程式の利用（割合）', '青玉の個数と全体の個数', t8, (600, 10, 4), (500, 20, 2), (800, 10, 5), ['× 800 の 20% で 160 個 → 80 個追加 → ○ 青玉を足すと全体もふえる']),
    K('⑼', '円周から面積を求める', '円', '円周 → 半径 → 面積', t9, 6, 8, 14, [r'× 半径を 7 として \(49\pi\) → ○ 14 は直径ではなく円周']),
    K('⑽', '直方体の平行な辺', '空間図形', '向きが同じ辺をさがす', t10, 'AE', 'AD', 'HG', ['× AB を忘れる → ○ はなれていても、向きが同じなら平行']),
], '大問1 全10問。時間のめやす 20分'))


# ---------- 大問2 ----------
QR = lambda k: r'自然数 \(x\) について，\(x\) が %d の倍数ならば \([x]=x-1\)，%d の倍数でなければ \([x]=x^{2}\) と約束します。' % (k, k)


def u1(k, a, b, full=True):
    ck(a % k and b % k == 0); v = a * a + b - 1
    return X((QR(k) if full else '') + r'\([%d]+[%d]\) の値を求めなさい。' % (a, b), str(v), [S('%d の倍数かどうかで分ける' % k, None, tbl(['数', '%dの倍数？' % k, '計算'], [[a, 'ちがう', m('%d^{2}=%d' % (a, a * a))], [b, '○', m('%d-1=%d' % (b, b - 1))]], fs=10.5) + calc([(r'%d+%d=%d' % (a * a, b - 1, v), '')]))], 24)


br = lambda k, x: x - 1 if x % k == 0 else x * x


def u2(k, c, full=True):
    sol = [x for x in range(1, 200) if br(k, x) + br(k, 2 * x) == c]; ck(len(sol) == 1); s = sol[0]; p, q = Fr(c + 2, 3), Fr(c, 5); g = lambda ok, x: '<b style="color:#c00000">合う</b>' if ok else '合わない'
    j1 = '%s は %s → %s' % (m(F(p)), '%d の倍数' % k if p.denominator == 1 and p % k == 0 else '自然数ではない' if p.denominator > 1 else '%d の倍数ではない' % k, g(p == s, p))
    r = math.isqrt(int(q)) if q.denominator == 1 else 0; sq = r * r == q
    j2 = ('x＝%d は %d の倍数ではない → %s' % (r, k, g(True, r))) if sq and r == s else '2乗して %s になる自然数はない → 合わない' % m(F(q))
    return X((QR(k) if full else '') + r'\([x]+[2x]=%d\) を満たす \(x\) を求めなさい。' % c, m('x=%d' % s), [
        S('x が %d の倍数の場合' % k, [('(x-1)+(2x-1)=%d' % c, ''), (r'3x=%d\ \to\ x=%s' % (c + 2, F(p)), '')], '<p>%s</p>' % j1), S('x が %d の倍数でない場合' % k, [('x^{2}+(2x)^{2}=%d' % c, '2x も %d の倍数でない' % k), (r'5x^{2}=%d\ \to\ x^{2}=%s' % (c, F(q)), '')], '<p>%s</p>' % j2)], 38)


def u3(k, n, c, full=True):
    """[x]+[2x]+[nx]＝c。n は k の倍数で 5 の倍数"""
    ck(n % k == 0 and n % 5 == 0); sol = [x for x in range(1, 300) if br(k, x) + br(k, 2 * x) + br(k, n * x) == c]; ck(len(sol) == 1); s = sol[0]; ck(s % k); b = n // 5; d = (c + 1) // 5; ck(5 * d == c + 1); o = -b - s; ck(o * s == -d); z = Fr(c + 3, 3 + n)
    return X((QR(k) if full else '') + r'\([x]+[2x]+[%dx]=%d\) を満たす \(x\) を求めなさい。' % (n, c), m('x=%d' % s), [
        S('x が %d の倍数でない場合' % k, [(r'x^{2}+4x^{2}+(%dx-1)=%d' % (n, c), '%dx は必ず %d の倍数' % (n, k)), (r'x^{2}%s-%d=0' % (sgn(b, 'x'), d), '整理して 5 でわる'), (r'(x%s)(x%s)=0\ \to\ x=%d,\ %d' % (sgn(-o), sgn(-s), o, s), '')], '<p>自然数は <b style="color:#c00000">x＝%d</b>。%d の倍数でないので合う。</p>' % (s, k)),
        S('x が %d の倍数の場合' % k, [(r'(x-1)+(2x-1)+(%dx-1)=%d' % (n, c), ''), (r'%dx=%d\ \to\ x=%s' % (n + 3, c + 3, F(z)), '')], '<p>%d の倍数にならない → 合わない。</p>' % k)], 44)


D2 = lambda: (NAME + '大問2', sheet(NAME + '大問2', '大問2', '本番 ⑴〜⑶ と同じ型', [
    K('⑴', '記号のきまりにあてはめる', '式の値', '倍数かどうかを先に見る', u1, (5, 4, 20), (5, 7, 45), (3, 5, 24, False), [r'× \([24]=24^{2}\) → ○ 24 は 3 の倍数なので 1 をひく']),
    K('⑵', '場合に分けて x を求める', '方程式', '倍数のとき・ちがうときに分ける', u2, (5, 43), (5, 45), (3, 34, False), [r'× \((2x)^{2}=2x^{2}\) → ○ \(4x^{2}\)']),
    K('⑶', '3つの記号の和', '2次方程式', '必ず倍数になるものを見つける', u3, (5, 5, 59), (5, 5, 99), (3, 15, 139, False), [r'× \([15x]=(15x)^{2}\) → ○ 15x はいつも 3 の倍数なので 1 をひく']),
], '大問2 全3問。時間のめやす 15分', (QR(3) + '次の各問いに答えなさい。', '', 0)))


# ---------- 大問3 ----------
CO = '赤白青黄緑'
QB = lambda n, p: '%sの玉が1個ずつ入った袋があります。この袋から玉を1個取り出し，色を確認して袋に戻す作業を，%sが1回ずつ順に行います。' % ('，'.join(CO[:n]), '，'.join('ABC'[:p]))
kind = lambda t: 1 if len(set(t)) == 1 else 2 if len(set(t)) == len(t) else 3
WD = {1: '全員が同じ色の玉を取り出す', 2: '全員がちがう色の玉を取り出す', 3: '2人だけが同じ色の玉を取り出す'}


def btab(n, p, kd):
    hi = lambda t: '<b style="color:#c00000;background:#fff6b3">%s</b>' % ''.join(t) if kind(t) == kd else ''.join(t)
    if p == 2: return tbl(['A＼B'] + list(CO[:n]), [['<b>%s</b>' % a] + [hi((a, b)) for b in CO[:n]] for a in CO[:n]], fs=10)
    return '<p>Aが赤のとき（A・B・C の順に色を書く）</p>' + tbl(['B＼C'] + list(CO[:n]), [['<b>%s</b>' % b] + [hi(('赤', b, c)) for c in CO[:n]] for b in CO[:n]], fs=9.5 if n < 5 else 7.6)


def v(kd, n, p, full=True):
    al = list(product(CO[:n], repeat=p)); ok = sum(1 for t in al if kind(t) == kd); P_ = Fr(ok, len(al)); one = sum(1 for t in al if t[0] == '赤' and kind(t) == kd); rows = []
    if p == 3: rows.append((r'%d\times%d=%d' % (one, n, ok), 'A がほかの色のときも同じ数'))
    rows += [(r'%s=%d' % (r'\times'.join([str(n)] * p), len(al)), '全部の出方'), (r'\dfrac{%d}{%d}' % (ok, len(al)) + ('=' + F(P_) if P_.denominator != len(al) else ''), '')]
    return X((QB(n, p) if full else '') + ('%s確率を求めなさい。' % WD[kd]), m(F(P_)), [S('表に書いて数える', None, btab(n, p, kd) + '<p>あてはまるのは <b>%d通り</b>。</p>' % (one if p == 3 else ok)), S('確率', rows)], 34)


D3 = lambda: (NAME + '大問3', sheet(NAME + '大問3', '大問3', '本番 ⑴〜⑶ と同じ型', [
    K('⑴', '全員が同じ色', '確率', '全部の出方はかけ算', v, (1, 2, 3), (1, 4, 2), (1, 4, 3, False), ['× 全部を 4＋4＋4＝12通り → ○ かけ算で 64通り']),
    K('⑵', '全員がちがう色', '確率', '表に色をつけて数える', v, (2, 3, 2), (2, 4, 2), (2, 4, 3, False), ['× だれが何色かを区別しない → ○ 4×3×2＝24通り']),
    K('⑶', '2人だけが同じ色', '確率', '全体から⑴・⑵をひいてもよい', v, (3, 2, 3), (3, 5, 3), (3, 4, 3, False), ['× 1−16分の1 → ○ 「全員ちがう」もひく。64−4−24＝36']),
], '大問3 全3問。時間のめやす 15分', (QB(4, 3) + '次の各問いに答えなさい。', '', 0)))


# ---------- 大問4 ----------
def fig_l(p, q, mode=0):
    """y＝x² と、交点の x 座標が p, q（どちらも正）の直線"""
    s, b = p + q, -p * q; top = q * q * 1.15; lo = b * 1.15 if mode == 2 else max(b * .9, -top * .42); pl = Plane(190, 220, -q * .55, q * 1.32, lo, top, pad=9, ticks=False); A, B = (p, p * p), (q, q * q); pt = lambda z: (pl.X(z[0]), pl.Y(z[1]))
    if mode == 0 or mode == 3: pl.poly([pt((0, 0)), pt(A), pt(B)], 'none', 0, '#d6ecff')
    if mode == 2: pl.poly([pt((0, 0)), pt((0, b)), pt(B)], 'none', 0, '#d6ecff'); pl.poly([pt((0, 0)), pt((0, b)), pt(A)], 'none', 0, '#ffb3b3')
    e = min(q * .52, math.sqrt(top)); pl.curve(lambda x: x * x, -e, math.sqrt(top) * .99); x0 = max((lo - b) / s, -q * .5 if mode != 2 else 0); x1 = min(q * 1.28, (top - b) / s); pl.seg((x0, s * x0 + b), (x1, s * x1 + b), '#111', 1.8)
    pl.seg((0, 0), A, '#111', 1.4); pl.seg((0, 0), B, '#111', 1.4)
    if mode == 2: pl.pt((0, b), 'D', dx=-10, dy=2, c=RED, size=13); pl.seg((0, 0), (0, b), RED, 3)
    if mode == 3:
        M = (q / 2, q * q / 2); k = (M[1] - A[1]) / (M[0] - A[0]); xs = sorted((M[0], A[0])); w = q * .22; u0, u1 = xs[0] - (w if k < 8 else w * .4), xs[1] + (w if k < 8 else w * .5); f = lambda x: A[1] + k * (x - A[0]); u0 = max(u0, min((lo - A[1]) / k + A[0], u0 + 99) if k > 0 else u0); pl.seg((u0, f(u0)), (u1, f(u1)), RED, 2.4); pl.pt(M, 'M', dx=-10, dy=-6, c=RED, size=13)
    pl.pt(A, 'A', dx=11, dy=7, size=13); pl.pt(B, 'B', dx=-10, dy=-5, size=13)
    return pl.svg()


L4 = lambda p, q: r'\(y=%s\)' % lin(p + q, -p * q)
Q4 = lambda p, q: r'放物線 \(y=x^{2}\) と直線 %s が2点で交わっています。\(x\) 座標が小さい方をA，大きい方をB，原点をOとします。' % L4(p, q)


def w1(p, q, full=True):
    s, b = p + q, p * q
    return X((Q4(p, q) if full else '') + '点A，Bの座標を求めなさい。', 'A(%d, %d)、B(%d, %d)' % (p, p * p, q, q * q), [
        S('2つの式を＝でつなぐ', [(r'x^{2}=%s' % lin(s, -b), ''), (r'x^{2}-%dx+%d=0' % (s, b), '左へ集める'), (r'(x-%d)(x-%d)=0\ \to\ x=%d,\ %d' % (p, q, p, q), '')]), S('y 座標を求める', [(r'%d^{2}=%d,\quad %d^{2}=%d' % (p, p * p, q, q * q), 'y＝x² に入れる')])], 30, fig_l(p, q) if full else '', 34)


def w2(p, q, full=True):
    b = p * q; T, U_ = Fr(b * q, 2), Fr(b * p, 2)
    return X((Q4(p, q) if full else '') + '△OABの面積を求めなさい。', F(T - U_), [
        S('底辺 OD＝%d の三角形2つ' % b, [(r'\triangle\text{ODB}=\dfrac{1}{2}\times%d\times%d=%s' % (b, q, F(T)), '高さは B の x 座標'), (r'\triangle\text{ODA}=\dfrac{1}{2}\times%d\times%d=%s' % (b, p, F(U_)), '高さは A の x 座標')], '<p>D は直線と y 軸の交点（切片 −%d）。A(%d, %d)、B(%d, %d)。</p>' % (b, p, p * p, q, q * q), fig_l(p, q, 2), 42),
        S('大きい三角形 − 小さい三角形', [(r'%s-%s=%s' % (F(T), F(U_), F(T - U_)), '')])], 34, fig_l(p, q) if full else '', 34)


def w3(p, q, full=True):
    M = (Fr(q, 2), Fr(q * q, 2)); k = (M[1] - p * p) / (M[0] - p); c = p * p - k * p; ck(k.denominator == 1 and c.denominator == 1)
    ar = lambda a, b_, c_: abs((b_[0] - a[0]) * (c_[1] - a[1]) - (c_[0] - a[0]) * (b_[1] - a[1])); ck(ar((p, p * p), (0, 0), M) == ar((p, p * p), (q, q * q), M))
    n = r'\dfrac{%s-%d}{%s-%d}' % (str(M[1]) if M[1].denominator == 1 else r'\frac{%d}{2}' % M[1].numerator, p * p, str(M[0]) if M[0].denominator == 1 else r'\frac{%d}{2}' % M[0].numerator, p)
    return X((Q4(p, q) if full else '') + '点Aを通り，△OABの面積を2等分する直線の式を求めなさい。', m('y=' + lin(k, c)), [
        S('辺 OB の中点 M を求める', [(r'\text{M}\left(%s,\ %s\right)' % (F(M[0]), F(M[1])), 'O(0, 0) と B(%d, %d) のまん中' % (q, q * q))], '<p>底辺を半分にすれば、面積も半分。</p>', fig_l(p, q, 3), 42),
        S('A と M を通る直線', [(n + '=%d' % k, '傾き。A(%d, %d)' % (p, p * p)), (r'%d=%s+b\ \to\ b=%d' % (p * p, '%d\\times%d' % (k, p) if k > 0 else '(%d)\\times%d' % (k, p), c), 'A を入れる')])], 38, fig_l(p, q) if full else '', 34)


D4 = lambda: (NAME + '大問4', sheet(NAME + '大問4', '大問4', '本番 ⑴〜⑶ と同じ型', [
    K('⑴', '放物線と直線の交点', '関数', '2つの式を＝でつなぐ', w1, (2, 3), (3, 4), (2, 6, False), ['× A と B を逆にする → ○ x 座標が小さい方が A']),
    K('⑵', '原点と交点でできる三角形', '関数と面積', '大きい三角形 − 小さい三角形', w2, (2, 3), (3, 4), (2, 6, False), [r'× \(\frac12\times12\times(6+2)\) → ○ A・B が y 軸の同じ側なので「差」']),
    K('⑶', '面積を2等分する直線', '関数と面積', '向かい合う辺の中点を通る', w3, (2, 3), (3, 4), (2, 6, False), ['× AB の中点を使う → ○ A の向かいの辺 OB の中点']),
], '大問4 全3問。時間のめやす 15分', (Q4(2, 6) + '次の各問いに答えなさい。', fig_l(2, 6), 38)))


# ---------- 大問5 ----------
def fig_ci(r, mode=0):
    g = G(-1.3, 1.3, -1.25, 1.28, 200, pad=6); h = math.sqrt(3) / 2; A, B, C, O, Hh = (0, 1), (-h, -.5), (h, -.5), (0, 0), (0, -.5); k = g.k; s = ''
    if mode == 1: s += '<path d="M%.1f,%.1f L%.1f,%.1f A%.1f,%.1f 0 0 0 %.1f,%.1f Z" fill="%s"/>' % (g(O) + g(A) + (k, k) + g(B) + (YEL,))
    if mode == 2: s += poly([g(O), g(A), g(B)], '#d6ecff', 'none', 0)
    if mode == 3: s += poly([g(A), g(B), g(C)], '#d6ecff', '#111', 1.6) + poly([g((z[0] / 2, z[1] / 2)) for z in (A, B, C)], '#ffd6d6', RED, 2)
    s += circle(g(O), k, '#000', 1.8) + line(g(A), g(Hh), '#000', 1.6) + line(g(B), g(C), '#000', 1.6) + line(g(O), g(B), '#000', 1.6) + line(g(O), g(C), '#000', 1.2 if mode != 3 else 1.6) + rightmark(g(Hh), g(O), g(C), 8)
    s += '<path d="M%.1f,%.1f A%.1f,%.1f 0 0 0 %.1f,%.1f" fill="none" stroke="%s" stroke-width="3.4"/>' % (g(A) + (k, k) + g(B) + (RED if mode != 3 else '#000',)) if mode != 3 else ''
    if mode in (1, 2): s += angmark(g(O), g(A), g(B), 18, RED, 1.6, label='120°' if mode == 1 else '', lsize=12, lcolor=RED, ldist=36)
    if mode == 2:
        M = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2); s += line(g(A), g(B), BLU, 2.4) + line(g(O), g(M), RED, 2) + rightmark(g(M), g(O), g(A), 7, RED) + text((g(M)[0] - 9, g(M)[1] - 6), 'M', 13, RED) + angmark(g(O), g(A), g(M), 24, RED, 1.4, label='60°', lsize=11, lcolor=RED, ldist=36)
    if mode in (0, 1, 2): s += sunpo(g(O), g(A), '%dcm' % r if mode == 0 else str(r), 13, BLU, 12)
    if mode == 3:
        for z, n, dx, dy in (((0, .5), 'P', 10, -4), ((-h / 2, -.25), 'Q', -6, -9), ((h / 2, -.25), 'R', 6, -9)): s += text((g(z)[0] + dx, g(z)[1] + dy), n, 13, RED)
        s += text((g(Hh)[0] - 2, g(Hh)[1] + 12), 'H', 12)
    for z, n, dx, dy in ((A, 'A', 0, -9), (B, 'B', -9, 9), (C, 'C', 9, 9), (O, 'O', 11, 3) if mode != 3 else (O, 'O', 10, -6)): s += text((g(z)[0] + dx, g(z)[1] + dy), n, 13)
    return g.svg(s)


pf = lambda x: (r'%d\pi' % x if x != 1 else r'\pi') if Fr(x).denominator == 1 else r'\dfrac{%d}{%d}\pi' % (Fr(x).numerator, Fr(x).denominator)
Q5 = lambda r: r'半径 %d cm の円Oの周上に，弧ABの長さ（赤）が \(%s\) cm となる2点A，Bがあります。点Bから直線AOに垂線をひき，円と交わるもう1つの点をCとします。' % (r, pf(Fr(2 * r, 3)))


def y1(r, full=True):
    a = Fr(2 * r, 3); s = a * r / 2; ck(s == Fr(r * r, 3))
    return X((Q5(r) if full else '') + 'おうぎ形OAB（小さい方）の面積を求めなさい。', m(pf(s)) + ' cm²', [
        S('½×弧の長さ×半径', [(r'\dfrac{1}{2}\times%s\times%d=%s' % (pf(a), r, pf(s)), '')], '<p>確かめ：円周は %s なので、弧はその3分の1 → 中心角 120°。</p>' % m(pf(2 * r)), fig_ci(r, 1), 40)], 28, fig_ci(r) if full else '', 36)


def y2(r, full=True):
    x = Fr(r, 2)
    return X((Q5(r) if full else '') + '弦ABの長さを求めなさい。', m(tr3(r)) + ' cm', [
        S('O から AB に垂線 OM をひく', None, '<p>弧は円周の3分の1 → ∠AOB＝120°。その半分で ∠AOM＝<b>60°</b>。</p>', fig_ci(r, 2), 42), S('1：2：√3 を使う', [(r'\text{AM}=%d\times\dfrac{\sqrt{3}}{2}=%s' % (r, tr3(x)), 'OA：AM＝2：√3'), (r'\text{AB}=%s\times2=%s' % (tr3(x), tr3(r)), 'M は AB のまん中')])], 32, fig_ci(r) if full else '', 36)


def y3(r, full=True):
    AH = Fr(3 * r, 2); T = r * AH / 2; ck(abs(float(T) * math.sqrt(3) - math.sqrt(3) / 4 * 3 * r * r) < 1e-9)
    return X((Q5(r) if full else '') + '線分OA，OB，OCの中点をそれぞれP，Q，Rとするとき，△PQRの面積を求めなさい。', m(tr3(T / 4)) + ' cm²', [
        S('△ABC の面積を求める', [(r'\text{OH}=%d\times\dfrac{1}{2}=%s' % (r, F(Fr(r, 2))), '∠BOH＝60°'), (r'\text{AH}=%d+%s=%s' % (r, F(Fr(r, 2)), F(AH)), '高さ'), (r'\text{BC}=%s' % tr3(r), '底辺（BH＝%s の2倍）' % m(tr3(Fr(r, 2)))), (r'\dfrac{1}{2}\times%s\times%s=%s' % (tr3(r), F(AH), tr3(T)), '')], '', fig_ci(r, 3), 42),
        S('4分の1にする', [(r'%s\times\dfrac{1}{4}=%s' % (tr3(T), tr3(T / 4)), '長さが半分 → 面積は4分の1')])], 38, fig_ci(r) if full else '', 36)


D5 = lambda: (NAME + '大問5', sheet(NAME + '大問5', '大問5', '本番 ⑴〜⑶ と同じ型', [
    K('⑴', 'おうぎ形の面積', 'おうぎ形', '½×弧の長さ×半径', y1, (6,), (3,), (4, False), ['× 弧の長さをそのまま面積にする → ○ 公式で計算する']),
    K('⑵', '弦の長さ', '三平方の定理', '二等辺三角形を半分にする', y2, (6,), (3,), (4, False), ['× AB＝4＋4＝8 → ○ それは OA＋OB。弦はまっすぐ結んだ長さ']),
    K('⑶', '中点を結んだ三角形の面積', '中点連結定理・相似', '長さが半分 → 面積は4分の1', y3, (6,), (3,), (4, False), [r'× 面積も半分で \(6\sqrt3\) → ○ 相似比 1：2 なら面積の比は 1：4']),
], '大問5 全3問。時間のめやす 18分', (Q5(4) + '次の各問いに答えなさい。', fig_ci(4), 40)))


# ---------- 大問6 ----------
def cone(h, R_):
    l = math.isqrt(h * h + R_ * R_); ck(l * l == h * h + R_ * R_); r = Fr(R_ * h, l + R_); h2 = h - 2 * r; return l, r, h2, r * h2 / h


def fig_co(h, R_, mode=0):
    l, r, h2, r2 = cone(h, R_); k = 7 / h; H_, W = 7, R_ * k; r, r2, h2 = float(r) * k, float(r2) * k, float(h2) * k; g = G(-W - 1.1, W + 1.4, -1.5, H_ + .8, 210 if W > 4 else 176, pad=5); A, B, C, Hh = (0, H_), (-W, 0), (W, 0), (0, 0); u = g.k; s = ''; O1, O2 = (0, r), (0, H_ - h2 + r2)
    if mode == 2: s += poly([g(A), g(Hh), g(C)], '#d6ecff', 'none', 0)
    if mode == 3: q = R_ * k * h2 / H_; s += poly([g(A), g((-q, H_ - h2)), g((q, H_ - h2))], YEL, 'none', 0)
    s += circle(g(O1), r * u, '#000', 1.6)
    if mode != 2: s += circle(g(O2), r2 * u, '#000', 1.6)
    if mode == 0:
        ry = .32; s += '<path d="M%.1f,%.1f A%.1f,%.1f 0 0 0 %.1f,%.1f" fill="none" stroke="#000" stroke-width="1.8"/>' % (g(B) + (W * u, ry * u * 1.6) + g(C)) + '<path d="M%.1f,%.1f A%.1f,%.1f 0 0 1 %.1f,%.1f" fill="none" stroke="#777" stroke-width="1.2" stroke-dasharray="4 3"/>' % (g(B) + (W * u, ry * u * 1.6) + g(C)) + line(g(A), g(B), '#000', 1.8) + line(g(A), g(C), '#000', 1.8)
        s += line(g(A), g(Hh), '#777', 1.1, '4 3') + sunpo((g(B)[0], g(A)[1]), g(B), '%dcm' % h, 0, '#333', 12) + sunpo((g(C)[0], g(C)[1] + ry * u * 1.6 + 9), (g(Hh)[0], g(C)[1] + ry * u * 1.6 + 9), '%dcm' % R_, 0, '#333', 12)
        return g.svg(s)
    s += poly([g(A), g(B), g(C)], 'none', '#000', 1.8) + line(g(A), g(Hh), '#000' if mode == 1 else '#777', 1.4, None if mode == 1 else '4 3')
    if mode == 1: s += poly([g(A), g(Hh), g(C)], YEL, '#000', 1.8) + rightmark(g(Hh), g(A), g(C), 9, RED) + sunpo(g(Hh), g(A), str(h), 13, BLU, 12) + sunpo(g(C), g(Hh), str(R_), 13, BLU, 12)
    if mode == 2:
        K_ = (r * h / l, r + r * R_ / l); s += poly([g(A), g(O1), g(K_)], YEL, RED, 2) + rightmark(g(K_), g(A), g(O1), 8, RED) + rightmark(g(Hh), g(A), g(C), 8) + line(g(O1), g(Hh), RED, 2) + sunpo(g(C), g(Hh), str(R_), 13, BLU, 12) + sunpo(g(A), g(C), str(l), 14, BLU, 12)
        s += text((g(K_)[0] + 9, g(K_)[1] - 5), 'K', 13, RED) + text((g(O1)[0] - 13, g(O1)[1]), 'O₁', 13, RED) + text((g(Hh)[0] - 8, (g(O1)[1] + g(Hh)[1]) / 2), 'r', 14, RED, weight='bold') + text(((g(O1)[0] + g(K_)[0]) / 2 + 3, (g(O1)[1] + g(K_)[1]) / 2 + 11), 'r', 14, RED, weight='bold')
    if mode == 3: s += sunpo(g((-W * .98, H_)), g((-W * .98, H_ - h2)), '残り', 0, RED, 11) + line(g((-W, H_ - h2)), g((W * .75, H_ - h2)), RED, 1.4, '5 3') + sunpo(g((-W * .98, H_ - h2)), g((-W * .98, 0)), '直径', 0, BLU, 11)
    for z, n, dx, dy in ((A, 'A', 0, -9), (B, 'B', -9, 6), (C, 'C', 9, 6), (Hh, 'H', 0, 13) if mode != 1 and mode != 2 else (Hh, 'H', -8, 10)): s += text((g(z)[0] + dx, g(z)[1] + dy), n, 13)
    return g.svg(s)


Q6 = lambda h, R_: '高さが %d cm，底面の半径が %d cm の円すいに，ちょうど入る大球があり，大球の上のすき間にちょうど入る小球があります。' % (h, R_)


def z1(h, R_, full=True):
    l = cone(h, R_)[0]
    return X(('高さが %d cm，底面の半径が %d cm の円すいがあります。' % (h, R_) if full else '') + '円すいの母線の長さを求めなさい。', '%d cm' % l, [S('頂点を通る面で切った図', [(r'\text{AC}^{2}=%d^{2}+%d^{2}=%d' % (R_, h, l * l), '底辺²＋高さ²＝斜辺²'), (r'\text{AC}=\sqrt{%d}=%d' % (l * l, l), '')], '<p>高さ AH、半径 HC、母線 AC で直角三角形。</p>', fig_co(h, R_, 1), 44)], 24)


def z2(h, R_, full=True):
    l, r, _, _ = cone(h, R_)
    return X((Q6(h, R_) if full else '') + ('母線の長さは %d cm です。' % l if full else '') + '大球の半径を求めなさい。', m(F(r)) + ' cm', [
        S('相似な直角三角形を見つける', None, '<p>大球の中心 O₁ から母線に垂線 O₁K をひく。</p><p>O₁H＝O₁K＝r、AO₁＝%d−r。△AO₁K（黄）と △ACH は相似。</p>' % h, fig_co(h, R_, 2), 44),
        S('比の式をつくる', [(r'r:(%d-r)=%d:%d' % (h, R_, l), 'O₁K：AO₁＝CH：AC'), (r'%dr=%d(%d-r)' % (l, R_, h), '内側どうし・外側どうし'), (r'%dr=%d\ \to\ r=%s' % (l + R_, R_ * h, F(r)), '')])], 36, fig_co(h, R_) if full else '', 36)


def z3(h, R_, full=True):
    l, r, h2, r2 = cone(h, R_); t = h2 / h
    return X((Q6(h, R_) if full else '') + ('大球の半径は %s cm です。' % m(F(r)) if full else '') + '小球の半径を求めなさい。', m(F(r2)) + ' cm', [
        S('上に残る小さい円すい', [(r'%d-%s\times2=%s' % (h, F(r), F(h2)), '残りの高さ'), (r'%s:%d=%d:%d' % (F(h2), h, t.numerator, t.denominator), 'もとの円すいとの相似比')] if True else [], '<p>大球の上の円すい（黄色）は、もとの円すいと相似。</p>', fig_co(h, R_, 3), 44),
        S('球の半径も同じ比', [(r'%s\times%s=%s' % (F(r), F(t), F(r2)), '大球の半径の %d分の%d' % (t.denominator, t.numerator))])], 36, fig_co(h, R_) if full else '', 36)


D6 = lambda: (NAME + '大問6', sheet(NAME + '大問6', '大問6', '本番 ⑴〜⑶ と同じ型', [
    K('⑴', '円すいの母線', '三平方の定理', '高さ・半径・母線で直角三角形', z1, (8, 6), (12, 9), (12, 5, False), ['× 12＋5＝17 → ○ 2乗してたし、√ をとる']),
    K('⑵', '円すいに入る球の半径', '相似', '半径を r として相似な三角形', z2, (8, 6), (12, 9), (12, 5, False), ['× r：12＝5：13 → ○ AO₁ は高さ 12 から r をひいた 12−r']),
    K('⑶', '小さい球の半径', '相似', '大球の上に残る小さい円すい', z3, (8, 6), (12, 9), (12, 5, False), ['× 残りの高さを小球の直径とする → ○ 小球は頂点まで届かない。相似で考える']),
], '大問6 全3問。時間のめやす 18分', (Q6(12, 5) + '次の各問いに答えなさい。', fig_co(12, 5), 36)))


D = {1: D1, 2: D2, 3: D3, 4: D4, 5: D5, 6: D6}
TITLES = {1: '小問集合（√n の範囲・変化の割合・割合・円・直方体）', 2: '記号 [x] のきまり', 3: '玉を取り出す確率（もどす）', 4: '放物線と直線・面積を2等分する直線', 5: '円とおうぎ形・弦・中点の三角形', 6: '円すいに入る大球と小球'}
