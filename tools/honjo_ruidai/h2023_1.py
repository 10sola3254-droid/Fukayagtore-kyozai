# -*- coding: utf-8 -*-
"""本庄東 2023年度 推薦第1回 数学 類題プリント（大問1〜6）"""
from hc import *   # noqa
from itertools import combinations
from h2026_1 import rt
from h2026_2 import sgn, ja
NAME = '本庄東 2023 推薦第1回 数学 類題プリント　'
co = lambda a, v: ('' if a == 1 else '-' if a == -1 else str(a)) + v
pf = lambda x: (r'%d\pi' % x if x != 1 else r'\pi') if Fr(x).denominator == 1 else r'\dfrac{%d}{%d}\pi' % (Fr(x).numerator, Fr(x).denominator)


# ---------- 大問1 ----------
def t1(a, n, d, p, q):
    v = Fr(n, d) / Fr(p, q) ** 2; ck(v.denominator == 1); g = lambda x, y: r'\dfrac{%d}{%d}' % (x, y)
    return X(r'\(%d-\left(-%s\right)\div\left(%s\right)^{2}\) を計算しなさい。' % (a, g(n, d), g(p, q)), str(a + v), [
        S('累乗 → 逆数のかけ算', [(r'\left(%s\right)^{2}=%s' % (g(p, q), g(p * p, q * q)), '分子も分母も2乗'), (r'\left(-%s\right)\times%s=-%d' % (g(n, d), g(q * q, p * p), v), '約分する')]), S('ひき算', [(r'%d-(-%d)=%d' % (a, v, a + v), '−(−%d)＝＋%d' % (v, v))])], 26)


def t2(r, a, b, k, c):
    x, y, z = [math.isqrt(n // r) for n in (a, b, c)]; ck(all(u * u * r == n for u, n in ((x, a), (y, b), (z, c)))); s = x - y + k * z; g = lambda u: r'%d\sqrt{%d}' % (u, r)
    return X(r'\(\sqrt{%d}-\sqrt{%d}+%d\sqrt{%d}\) を計算しなさい。' % (a, b, k, c), m(g(s)), [
        S('それぞれ ○√%d の形にする' % r, [(r'\sqrt{%d}=\sqrt{%d\times%d}=%s' % (a, x * x, r, g(x)), ''), (r'\sqrt{%d}=\sqrt{%d\times%d}=%s' % (b, y * y, r, g(y)), ''), (r'%d\sqrt{%d}=%d\times%s=%s' % (k, c, k, g(z), g(k * z)), '')]),
        S('√ の外の数をまとめる', [('%s-%s+%s=%s' % (g(x), g(y), g(k * z), g(s)), '%d−%d＋%d＝%d' % (x, y, k * z, s))])], 26)


def t3(a, b):
    s, p = a + b, a * b
    return X(r'方程式 \(x^{2}=%dx-%d\) を解きなさい。' % (s, p), m(r'x=%d,\ %d' % (a, b)), [S('全部を左へ移して因数分解する', [(r'x^{2}-%dx+%d=0' % (s, p), '右辺を 0 にする'), (r'(x-%d)(x-%d)=0' % (a, b), 'かけて ＋%d、たして −%d' % (p, s)), (r'x=%d,\ %d' % (a, b), '')])], 22)


def t4(a, b, c):
    n = a + b - c * c; r = r'2\sqrt{%d}' % (a * b); ck(abs((math.sqrt(a) + math.sqrt(b)) ** 2 - c * c - n - 2 * math.sqrt(a * b)) < 1e-9)
    return X(r'\(x=\sqrt{%d}+\sqrt{%d}\) のとき，\((x-%d)(x+%d)\) の値を求めなさい。' % (a, b, c, c), m('%d+%s' % (n, r)), [
        S('先に式を展開する', [(r'(x-%d)(x+%d)=x^{2}-%d' % (c, c, c * c), '和と差の積')]), S('x² を求めて入れる', [(r'(\sqrt{%d}+\sqrt{%d})^{2}=%d+%s+%d' % (a, b, a, r, b), 'まん中は 2×√%d×√%d' % (a, b)), (r'=%d+%s' % (a + b, r), ''), (r'%d+%s-%d=%d+%s' % (a + b, r, c * c, n, r), '')])], 26)


def t5(a, c, d, e, f):
    """ax+y＝c，dx−ey＝f"""
    x = Fr(c * e + f, a * e + d); y = c - a * x; ck(x.denominator == 1 and d * x - e * y == f); x, y = int(x), int(y)
    return X(r'連立方程式 \(\begin{cases}%dx+y=%d\\%dx-%dy=%d\end{cases}\) を解きなさい。' % (a, c, d, e, f), m('x=%d,\\ y=%d' % (x, y)), [
        S('上の式を %d倍して、2つの式をたす' % e, [(r'%dx+%dy=%d\ \cdots\text{①}' % (a * e, e, c * e), '上の式×%d' % e), (r'%dx-%dy=%d\ \cdots\text{②}' % (d, e, f), ''), (r'%dx=%d\ \to\ x=%d' % (a * e + d, c * e + f, x), '①＋②')]), S('y を求める', [(r'%d\times%d+y=%d\ \to\ y=%d' % (a, x, c, y), '上の式に x＝%d' % x)])], 30)


def t6(a, p, q):
    k, b = a * (p + q), -a * p * q; yy = lambda x: a * x * x; ck(all(yy(x) == k * x + b for x in (p, q))); pn = lambda x: '(%d)' % x if x < 0 else str(x)
    return X(r'放物線 \(y=%s\) と直線 \(y=%s\) の交点の座標をすべて求めなさい。' % (co(a, 'x^{2}'), lin(k, b)), m(r'(%d,\ %d),\ (%d,\ %d)' % (p, yy(p), q, yy(q))), [
        S('2つの式を＝でつなぐ', [(r'%s=%s' % (co(a, 'x^{2}'), lin(k, b)), ''), (r'x^{2}%s%s=0' % (sgn(-(p + q), 'x'), sgn(p * q)), '左へ集める' + ('（%s でわる）' % ja(a) if a != 1 else '')), (r'(x%s)(x%s)=0' % (sgn(-p), sgn(-q)), ''), (r'x=%d,\ %d' % (p, q), '')]),
        S('y 座標を求める', [(r'%s%s^{2}=%d' % ('' if a == 1 else '%d\\times' % a, pn(x), yy(x)), 'x＝%s' % ja(x)) for x in (p, q)])], 30)


def t7(n):
    ok = [(a, b) for a in range(1, 7) for b in range(1, 7) if (a + b) % n == 0]; P_ = Fr(len(ok), 36); ml = [i for i in range(2, 13) if i % n == 0]
    t = tbl(['大＼小'] + list('123456'), [['<b>%d</b>' % a] + ['<b style="color:#c00000;background:#fff6b3">%d</b>' % (a + b) if (a, b) in ok else str(a + b) for b in range(1, 7)] for a in range(1, 7)], fs=9.5)
    return X('大小2個のさいころを同時に投げるとき，目の数の和が%dの倍数になる確率を求めなさい。' % n, m(F(P_)), [S('和の表をつくる', None, t + '<p>和が %s のマスは <b>%d通り</b>。</p>' % ('・'.join(map(str, ml)), len(ok))), S('確率', [(r'\dfrac{%d}{36}' % len(ok) + ('=' + F(P_) if P_.denominator != 36 else ''), '')])], 26)


def t8(w, a, b, c):
    x = Fr(a * b, c); ck(x.denominator == 1)
    return X('池にいる%sの数を調べるために，%d匹をつかまえて印をつけ，池に戻しました。1週間後に%d匹をつかまえると，印のついた%sが%d匹いました。池にいる%sはおよそ何匹と考えられますか。' % (w, a, b, w, c, w), 'およそ %d 匹' % x, [
        S('印のついた割合は同じと考える', None, tbl(['', '全体', '印つき'], [['池', m('x'), a], ['つかまえた分', b, c]], fs=10.5)), S('比の式を解く', [(r'x:%d=%d:%d' % (a, b, c), '全体：印つき'), (r'%dx=%d\ \to\ x=%d' % (c, a * b, x), '内側どうし・外側どうし')])], 28)


def fig_t9(d, mm, nn, mode=0):
    g = G(-1, 13, -1.6, 9.4, 214, pad=6); B, C, D, A = (0, 0), (12, 0), (6, 0), (2.6, 8.6); u = mm / (mm + nn); F_ = (A[0] + u * (D[0] - A[0]), A[1] * (1 - u)); k = A[1] / A[0]; t = k * 12 / (F_[1] - k * (F_[0] - 12)); Gp = (12 + t * (F_[0] - 12), t * F_[1]); E_ = (Gp[0] / 2, Gp[1] / 2)
    s = poly([g(B), g(C), g(Gp)], '#d6ecff', 'none', 0) if mode == 1 else poly([g(A), g(E_), g(D)], YEL, 'none', 0) if mode == 2 else ''
    s += poly([g(A), g(B), g(C)], 'none', '#000', 1.8) + line(g(A), g(D), '#000', 1.4) + line(g(C), g(Gp), '#000', 1.4) + line(g(D), g(E_), '#000', 1.4)
    if mode == 0: s += sunpo(g(F_), g(A), '%dcm' % mm, -16, '#333', 11) + sunpo(g(D), g(F_), '%dcm' % nn, -16, '#333', 11) + sunpo(g(D), g(E_), '%dcm' % d, 12, '#333', 11) + sunpo(g(F_), g(C), 'x cm', 13, '#333', 11)
    if mode == 1: s += line(g(D), g(E_), RED, 2.4) + line(g(C), g(Gp), RED, 2.4) + sunpo(g(D), g(E_), str(d), 12, RED, 12) + sunpo(g(Gp), g(C), str(2 * d), -13, RED, 12)
    if mode == 2: s += line(g(D), g(E_), RED, 2.4) + line(g(F_), g(Gp), RED, 2.4) + sunpo(g(D), g(E_), str(d), 12, RED, 12) + sunpo(g(F_), g(A), str(mm), -16, BLU, 12) + sunpo(g(D), g(F_), str(nn), -16, BLU, 12)
    for p, n, dx, dy in ((A, 'A', 0, -9), (B, 'B', -9, 6), (C, 'C', 9, 6), (D, 'D', 8, 13), (E_, 'E', -10, -2), (F_, 'F', -4, 12) if mode == 0 else (F_, 'F', 0, 13), (Gp, 'G', -10, -4)): s += text((g(p)[0] + dx, g(p)[1] + dy), n, 13)
    return g.svg(s)


def t9(d, mm, nn):
    gf = Fr(d * mm, mm + nn); ck(gf.denominator == 1); gf = int(gf); x = 2 * d - gf
    return X(r'図で，点Dは辺BCの中点，DE∥CG です。\(x\) の値を求めなさい。', m('x=%d' % x), [
        S('△BCG で CG を求める', [(r'\text{CG}=%d\times2=%d' % (d, 2 * d), 'DE は CG の半分')], '', fig_t9(d, mm, nn, 1), 52), S('△AED で GF を求める', [(r'\text{GF}=%d\times\dfrac{%d}{%d}=%d' % (d, mm, mm + nn, gf), 'AF：AD＝%d：%d' % (mm, mm + nn)), (r'x=%d-%d=%d' % (2 * d, gf, x), 'CG−GF')], '', fig_t9(d, mm, nn, 2), 52)], 30, fig_t9(d, mm, nn), 48)


def fig_10(n, mode=0):
    f = HFig(215, 216); a, dx, dy = 108, 50, -40; x0, y0 = 28, 186; B, A, E_, F_ = (x0, y0), (x0 + a, y0), (x0 + a, y0 - a), (x0, y0 - a); C, D, Hh, Gp = [(p[0] + dx, p[1] + dy) for p in (B, A, E_, F_)]
    if mode == 0: f.poly([E_, B, D], 'none', 0, '#d6ecff')
    if mode == 1: f.poly([A, B, D], 'none', 0, '#d6ecff'); f.poly([E_, B, D], 'none', 0, YEL)
    if mode == 2: h = a / 6; f.poly([B, A, D, (D[0], D[1] - h), (C[0], C[1] - h), (B[0], B[1] - h)], 'none', 0, '#d6ecff'); f.poly([(p[0], p[1] - h) for p in (B, A, D, C)], BLU, 1.4, '#bfe0ff')
    f.poly([B, A, E_, F_], '#111', 2); f.poly([A, D, Hh, E_], '#111', 2); f.poly([F_, E_, Hh, Gp], '#111', 2)
    for p, q in ((B, C), (C, D), (C, Gp)): f.line(*p, *q, '#777', 1.2, '4 3')
    if mode < 2:
        c = RED if mode else BLU; f.line(*E_, *B, c, 2.4); f.line(*E_, *D, c, 2.4); f.line(*B, *D, c, 2.4, '6 3'); f.add(sunpo(A, B, '%d' % n + ('' if mode else 'cm'), 23, BLU if mode else '#333', 12))
    if mode == 1: f.add(sunpo(D, A, str(n), 22, BLU, 12) + sunpo(E_, A, str(n), -14, BLU, 12))
    if mode == 2: f.add(sunpo(A, (A[0], A[1] - h), 'h', -16, RED, 13))
    for p, nm, ddx, ddy in ((B, 'B', -9, 8), (A, 'A', 2, 13), (E_, 'E', -9, -6), (F_, 'F', -10, -2), (C, 'C', 9, 10), (D, 'D', 11, 4), (Hh, 'H', 10, -4), (Gp, 'G', -4, -9)): f.text(p[0] + ddx, p[1] + ddy, nm, 13)
    return f.svg()


def t10(n):
    v = Fr(n ** 3, 6); h = v / (n * n); ck(v.denominator == 1)
    return X('1辺 %d cm の立方体の水そうに水をいっぱいに入れてから傾け，水面が図の△EBDになるまで水をこぼしました。水そうを平らに戻すと，水面の高さは何cmになりますか。' % n, m(F(h)) + ' cm', [
        S('残った水の体積', [(r'\dfrac{1}{3}\times\left(\dfrac{1}{2}\times%d\times%d\right)\times%d=%d' % (n, n, n, v), '⅓×底面積×高さ')], '<p>残った水は三角すい A−EBD。</p>', fig_10(n, 1), 44), S('平らにしたときの高さ h', [(r'%d\times%d\times h=%d' % (n, n, v), '底面積×高さ＝体積'), (r'h=\dfrac{%d}{%d}=%s' % (v, n * n, F(h)), '')], '', fig_10(n, 2), 38)], 32, fig_10(n), 38)


D1 = lambda: (NAME + '大問1', sheet(NAME + '大問1', '大問1', '本番 ⑴〜⑽ と同じ型', [
    K('⑴', '累乗と分数のわり算', '正負の数', '累乗 → わり算 → ひき算', t1, (3, 8, 3, 2, 3), (5, 12, 5, 2, 5), (2, 27, 4, 3, 8), ['× 2−48＝−46 → ○ −（−48）は ＋48']),
    K('⑵', '√ の計算', '平方根', '√ の中を小さくしてからまとめる', t2, (2, 50, 8, 2, 18), (5, 80, 20, 3, 45), (3, 108, 27, 2, 48), [r'× \(2\sqrt{48}=6\sqrt3\)（2＋4）→ ○ 2×4＝8 なので \(8\sqrt3\)']),
    K('⑶', '移項してから解く2次方程式', '2次方程式', '右辺を 0 にしてから因数分解', t3, (5, 6), (7, 8), (9, 10), ['× 移すときに符号を変え忘れる → ○ 19x は −19x、−90 は ＋90']),
    K('⑷', '√ の入った式の値', '式の値', '先に式をかんたんにする', t4, (2, 5, 2), (3, 7, 3), (3, 5, 2), [r'× \((\sqrt3+\sqrt5)^{2}=8\) → ○ まん中の \(2\sqrt{15}\) を忘れない']),
    K('⑸', '連立方程式', '連立方程式', '加減法（y をそろえる）', t5, (3, 11, 2, 5, -4), (2, 7, 3, 2, 14), (4, 18, 3, 2, 8), ['× 右辺の 18 を 2 倍し忘れる → ○ 両辺の全部の項にかける']),
    K('⑹', '放物線と直線の交点', '関数', '2つの式を＝でつなぐ', t6, (1, -1, 2), (2, -3, 2), (-3, 1, 3), ['× x の値だけ答える → ○ 座標なので y も求める']),
    K('⑺', '2つのさいころの和', '確率', '和の表をつくる', t7, 3, 5, 6, ['× 和が 6 だけ数える → ○ 12 も 6 の倍数']),
    K('⑻', '標本調査', '標本調査', '印のついた割合は同じ', t8, ('フナ', 30, 80, 6), ('コイ', 25, 60, 5), ('メダカ', 40, 120, 8), ['× x：40＝8：120 → ○ 「全体：印つき」の順をそろえる']),
    K('⑼', '平行線と線分の長さ', '中点連結定理・相似', 'CG の長さを2つの三角形から', t9, (6, 2, 1), (8, 3, 1), (10, 4, 1), ['× AF：FD＝4：1 をそのまま使って GF を求める → ○ AF：AD＝4：5']),
    K('⑽', '傾けた水そう', '立体の体積', '残った水＝三角すい', t10, 12, 24, 18, ['× 残った水を立方体の半分とする → ○ 三角すいは立方体の6分の1']),
], '大問1 全10問。時間のめやす 22分'))


# ---------- 大問2 ----------
class Cy:
    def __init__(self, rule, f, how, row): self.rule, self.f, self.how, self.row = rule, f, how, row; self.s = [f(i) for i in (1, 2, 3, 4)]; ck(all(f(i) == self.s[(i - 1) % 4] for i in range(1, 60)))

    def tab(self): return tbl(['a', *range(1, 9), '…'], [['〈a〉'] + ['<b>%d</b>' % z for z in self.s] + self.s + ['…']], fs=10)


R3 = Cy('〈a〉は，3を a 個かけた数（3のa乗）の一の位の数とします。例えば，3の4乗は81なので 〈4〉＝1 です。', lambda a: pow(3, a, 10), '一の位に 3 をかけていく。3 → 9 → 27 → 21 → 3…', '')
R7 = Cy('〈a〉は，7を a 個かけた数（7のa乗）の一の位の数とします。例えば，7の2乗は49なので 〈2〉＝9 です。', lambda a: pow(7, a, 10), '一の位に 7 をかけていく。7 → 49 → 63 → 21 → 7…', '')
RB = Cy('〈a〉を次のように決めます。<br>ルール1：a が偶数のとき，〈a〉は \\(3^{a}\\) を5でわった余り<br>ルール2：a が奇数のとき，〈a〉は \\(2^{a}\\) を5でわった余り<br>例えば，\\(3^{2}=9\\) なので 〈2〉＝4，\\(2^{3}=8\\) なので 〈3〉＝3 です。', lambda a: pow(3 if a % 2 == 0 else 2, a, 5), '\\(2^{1}=2,\\ 3^{2}=9,\\ 2^{3}=8,\\ 3^{4}=81,\\ 2^{5}=32\\cdots\\) を 5 でわった余り', '')
at = lambda a: (r'%d=4\times%d' % (a, a // 4) + ('+%d' % (a % 4) if a % 4 else ''))


def u(R_, a, b, op, full=True):
    v = R_.f(a) + R_.f(b) if op == '+' else R_.f(a) - R_.f(b); w = lambda z: '余り %d → 〈%d〉と同じ' % (z % 4, z % 4) if z % 4 else 'わりきれる → 〈4〉と同じ'
    return X((R_.rule if full else '') + '〈%d〉%s〈%d〉の値を求めなさい。' % (a, '＋' if op == '+' else '−', b), str(v), [
        S('くり返しを表にする', None, '<p>%s</p>' % R_.how + R_.tab() + '<p><b>%s</b> の4つをくり返す。</p>' % '・'.join(map(str, R_.s))), S('4 でわった余りで場所を決める', [(at(a), w(a)), (at(b), w(b)), ('%d%s%d=%d' % (R_.f(a), op, R_.f(b), v), '')])], 32)


def u3(R_, N, full=True):
    ok, rows = [], []
    for r in (1, 2, 3, 0):
        a = r or 4; x, y, z = R_.f(a), R_.f(R_.f(a)), R_.f(a + 1); rows.append([('<b style="color:#c00000">%s</b>' if y == z else '%s') % str(c) for c in (r, x, '<span style="white-space:nowrap">〈%d〉＝%d</span>' % (x, y), z, '○' if y == z else '×')])
        if y == z: ok.append(r)
    cnt = {r: sum(1 for i in range(1, N + 1) if i % 4 == r) for r in ok}; tot = sum(1 for i in range(1, N + 1) if R_.f(R_.f(i)) == R_.f(i + 1)); ck(tot == sum(cnt.values()))
    rw = [(at(N), '')] + [(r'%d\ \text{個}' % cnt[r], '余り %d の数' % r if r else '4 の倍数') for r in ok] + ([('+'.join(str(cnt[r]) for r in ok) + '=%d' % tot, '')] if len(ok) > 1 else [])
    return X((R_.rule if full else '') + 'a を %d 以下の自然数とするとき，〈〈a〉〉＝〈a＋1〉を満たす a は何個ありますか。' % N, '%d 個' % tot, [S('4つの場合を全部調べる', None, '<p>a を4でわった余りごとに調べる。</p>' + tbl(['余り', '〈a〉', '〈〈a〉〉', '〈a＋1〉', '同じ？'], rows, fs=9)), S('%d 以下の個数を数える' % N, rw)], 38)


D2 = lambda: (NAME + '大問2', sheet(NAME + '大問2', '大問2', '本番 ⑴〜⑶ と同じ型', [
    K('⑴', 'くり返しを見つける', '数の性質', '余りのくり返しを表にする', u, (R3, 5, 6, '+'), (R7, 7, 8, '+'), (RB, 13, 15, '+', False), ['× \\(2^{13}\\) をそのまま計算する → ○ 4つごとのくり返しを使う']),
    K('⑵', '大きな数のとき', '数の性質', '4でわった余りで場所を決める', u, (R3, 50, 51, '-'), (R7, 102, 103, '-'), (RB, 2026, 2027, '-', False), ['× 余り 2 なのに3番目を見る → ○ 余りの数＝表の何番目か']),
    K('⑶', '条件に合う個数', '数の性質', '4つの場合を全部調べる', u3, (R3, 50), (R7, 100), (RB, 2026, False), ['× 4の倍数だけ数える → ○ 余り 1 の場合も成り立つ']),
], '大問2 全3問。時間のめやす 15分', (RB.rule + '次の各問いに答えなさい。', '', 0)))


# ---------- 大問3 ----------
def bl(c): return [k + ('①②③④⑤'[i] if n > 1 else '') for k, n in c for i in range(n)]
QB = lambda c: '%sの合計%d個の玉が入った袋から，同時に2個の玉を取り出します。' % ('，'.join('%s玉%d個' % z for z in c), sum(n for _, n in c))


def v(c, x, y, full=True):
    B_ = bl(c); N = len(B_); ok = lambda a, b: {a[0], b[0]} == {x, y} if x != y else a[0] == b[0] == x; k = sum(1 for a, b in combinations(B_, 2) if ok(a, b)); al = N * (N - 1) // 2; P_ = Fr(k, al)
    t = tbl([''] + B_[1:], [['<b>%s</b>' % B_[i]] + ['' if j <= i else '<b style="color:#c00000;background:#fff6b3">○</b>' if ok(B_[i], B_[j]) else '・' for j in range(1, N)] for i in range(N - 1)], fs=9.5)
    q = '%s玉1個，%s玉1個を取り出す' % (x, y) if x != y else '%s玉を2個取り出す' % x
    return X((QB(c) if full else '') + q + '確率を求めなさい。', m(F(P_)), [S('同じ色の玉も区別して表に書く', None, t + '<p>○は <b>%d通り</b>。</p>' % k), S('確率', [('%s=%d' % ('+'.join(map(str, range(N - 1, 0, -1))), al), '全部の組み合わせ'), (r'\dfrac{%d}{%d}' % (k, al) + ('=' + F(P_) if P_.denominator != al else ''), '')])], 30)


C1, C2, C3, CB = (('黒', 3), ('白', 1), ('青', 1)), (('黒', 2), ('白', 2), ('青', 1)), (('黒', 5), ('白', 1)), (('黒', 4), ('白', 2), ('青', 1))
D3 = lambda: (NAME + '大問3', sheet(NAME + '大問3', '大問3', '本番 ⑴〜⑶ と同じ型', [
    K('⑴', 'ちがう色を1個ずつ', '確率', '同じ色の玉も区別する', v, (C1, '白', '青'), (C2, '白', '青'), (CB, '白', '青', False), ['× 白と青は1通り → ○ 白玉は2個あるので2通り']),
    K('⑵', '個数が多い色と1個ずつ', '確率', 'かけ算で数えてもよい', v, (C1, '黒', '白'), (C2, '黒', '白'), (CB, '黒', '白', False), ['× 4＋2＝6通り → ○ 黒4通り×白2通り＝8通り']),
    K('⑶', '同じ色を2個', '確率', '同じ色の玉から2個', v, (C1, '黒', '黒'), (C3, '黒', '黒'), (CB, '黒', '黒', False), ['× 4×3＝12通り → ○ 順番は関係ないので半分の6通り']),
], '大問3 全3問。時間のめやす 12分', (QB(CB) + '次の各問いに答えなさい。', '', 0)))


# ---------- 大問4 ----------
def fig_g(p, q, mode=0):
    b, k = -p * q, p + q; top = q * q * 1.24; wl = max(-p, q) if mode == 3 else -p; pl = Plane(205, 225, -wl * 1.35 - .35, q * 1.35, -top * .13, top, pad=11, ticks=False); A, B, O, Dd = (p, p * p), (q, q * q), (0, 0), (0, b); pt = lambda z: (pl.X(z[0]), pl.Y(z[1])); Bm = (-q, q * q)
    if mode == 2: pl.poly([pt(O), pt(A), pt(Dd)], 'none', 0, '#ffd6d6'); pl.poly([pt(O), pt(B), pt(Dd)], 'none', 0, '#d6ecff')
    if mode == 3: pl.poly([pt(O), pt(B), pt(Dd)], 'none', 0, YEL); pl.poly([pt(O), pt(Bm), pt(Dd)], 'none', 0, '#fffbdc')
    r = math.sqrt(top) * .985; pl.curve(lambda x: x * x, max(-r, -wl * 1.3 - .3), min(r, q * 1.33)); x0, x1 = max(p * 1.25 - .2, (-top * .1 - b) / k), min(q * 1.15, (top - b) / k); pl.seg((x0, k * x0 + b), (x1, k * x1 + b), BLU, 2); pl.seg(O, A, '#111', 1.6); pl.seg(O, B, '#111', 1.6)
    if mode == 2:
        pl.seg(O, Dd, RED, 3); y = pl.Y(0) + 5; pl.add(sunpo((pl.X(0), y), (pl.X(p), y), str(-p), 9, RED, 12) + sunpo((pl.X(q), y), (pl.X(0), y), str(q), 9, BLU, 12)); pl.seg((p, 0), A, '#777', 1, '3 3'); pl.seg((q, 0), B, '#777', 1, '3 3')
    if mode == 3:
        pl.seg(B, Bm, RED, 1.6, '5 3'); pl.seg(O, Bm, '#777', 1.2, '4 3'); pl.seg(Dd, Bm, '#777', 1.2, '4 3'); pl.seg(Dd, (0, q * q), RED, 2.2); pl.pt((0, q * q), 'H', dx=-10, dy=-8, c=RED, size=13); pl.add(sunpo(pt((0, q * q)), pt(B), str(q), 10, RED, 12))
    pl.pt(A, 'A', dx=-11, dy=-4, size=13); pl.pt(B, 'B', dx=12, dy=4, size=13)
    if mode: pl.pt(Dd, 'D', dx=-10 if mode == 2 else 11, dy=-9 if mode == 2 else 7, size=13)
    return pl.svg()


Q4 = lambda p, q: r'放物線 \(y=x^{2}\) と直線 \(y=%s\) の2つの交点を，左からA，Bとします。' % lin(p + q, -p * q)


def w1(p, q, full=True):
    return X((Q4(p, q) if full else '') + '点A，Bの座標を求めなさい。', 'A(−%d, %d)、B(%d, %d)' % (-p, p * p, q, q * q), [
        S('2つの式を＝でつなぐ', [(r'x^{2}=%s' % lin(p + q, -p * q), ''), (r'x^{2}%s%s=0' % (sgn(-(p + q), 'x'), sgn(p * q)), '左へ集める'), (r'(x+%d)(x-%d)=0\ \to\ x=%d,\ %d' % (-p, q, p, q), '')]), S('y 座標を求める', [(r'(%d)^{2}=%d,\quad%d^{2}=%d' % (p, p * p, q, q * q), 'y＝x² に入れる')])], 28, fig_g(p, q) if full else '', 34)


def w2(p, q, full=True):
    b = -p * q; l, r = Fr(b * -p, 2), Fr(b * q, 2)
    return X((Q4(p, q) if full else '') + '△OABの面積を求めなさい。', F(l + r), [S('y 軸で左右に分ける', [(r'\dfrac{1}{2}\times%d\times%d=%s' % (b, -p, F(l)), '左（赤）'), (r'\dfrac{1}{2}\times%d\times%d=%s' % (b, q, F(r)), '右（青）'), (r'%s+%s=%s' % (F(l), F(r), F(l + r)), '')], '<p>底辺は OD＝%d（切片）。A(−%d, %d)、B(%d, %d)。</p>' % (b, -p, p * p, q, q * q), fig_g(p, q, 2), 44)], 30, fig_g(p, q) if full else '', 34)


def w3(p, q, full=True):
    b, h = -p * q, q * q; V, U_ = Fr(q * q * h, 3), Fr(q * q * (h - b), 3); ck(h > b); a = V - U_; ck(a == Fr(q * q * b, 3))
    return X((Q4(p, q) if full else '') + r'直線ABと \(y\) 軸の交点をDとします。△OBDを \(y\) 軸のまわりに1回転させてできる立体の体積を求めなさい。', m(pf(a)), [
        S('立体の形をつかむ', None, '<p>B から y 軸に垂線 BH をひく。</p><p>△OBH の円すい（高さ %d）から、△DBH の円すい（高さ %d−%d＝%d）をくりぬいた形。</p>' % (h, h, b, h - b), fig_g(p, q, 3), 46),
        S('大きい円すい − 小さい円すい', [(r'\dfrac{1}{3}\times\pi\times%d^{2}\times%d=%s' % (q, h, pf(V)), '大きい円すい'), (r'\dfrac{1}{3}\times\pi\times%d^{2}\times%d=%s' % (q, h - b, pf(U_)), '小さい円すい'), (r'%s-%s=%s' % (pf(V), pf(U_), pf(a)), '')])], 38, fig_g(p, q) if full else '', 34)


D4 = lambda: (NAME + '大問4', sheet(NAME + '大問4', '大問4', '本番 ⑴〜⑶ と同じ型', [
    K('⑴', '放物線と直線の交点', '関数', '2つの式を＝でつなぐ', w1, (-1, 2), (-1, 4), (-1, 3, False), ['× A の y 座標を −1 とする → ○ (−1)²＝1']),
    K('⑵', '原点と交点でできる三角形', '関数と面積', 'y 軸で2つの三角形に分ける', w2, (-1, 2), (-1, 4), (-1, 3, False), ['× 高さを 3−1＝2 とする → ○ A と B は y 軸の反対側なので 1＋3＝4']),
    K('⑶', '回転体の体積', '回転体の体積', '大きい円すい − 小さい円すい', w3, (-1, 2), (-1, 4), (-1, 3, False), ['× 大きい円すい 27π だけ答える → ○ 上のくぼみをひく']),
], '大問4 全3問。時間のめやす 15分', (Q4(-1, 3) + '次の各問いに答えなさい。', fig_g(-1, 3), 38)))


# ---------- 大問5 ----------
def fig_in(a, c, mode=0):
    """∠B＝90°。AB＝a（たて）、AC＝c、BC＝b。内接円と、中心 O を通り AC に平行な線 DE"""
    b = math.isqrt(c * c - a * a); r = (a + b - c) // 2; k = 12 / a; A, B, C, O, r_ = (0, 12), (0, 0), (b * k, 0), (r * k, r * k), r * k; Dd = (0, r_ + r_ * a / b); E_ = (r_ + r_ * b / a, 0); W = C[0]; g = G(-3, W + 1.6, -2.8, 13, 190, pad=6); s = ''
    if mode == 2:
        for t, col in (((O, A, B), '#ffd6d6'), ((O, B, C), '#d6ecff'), ((O, C, A), YEL)): s += poly([g(p) for p in t], col, '#999', .8)
    if mode == 3: s += poly([g(A), g(Dd), g(E_), g(C)], YEL, 'none', 0) + poly([g(Dd), g((0, r_)), g(O)], '#ffd6d6', 'none', 0)
    s += poly([g(A), g(B), g(C)], 'none', '#000', 1.8) + rightmark(g(B), g(A), g(C), 8) + circle(g(O), r_ * g.k, '#000', 1.6) + '<circle cx="%.1f" cy="%.1f" r="3"/>' % g(O)
    if mode in (0, 3): s += line(g(Dd), g(E_), '#000', 1.5)
    if mode in (0, 1): s += sunpo(g(B), g(A), str(a), 25, '#333', 12) + sunpo(g(A), g(C), str(c), 14, '#333', 12)
    if mode == 1: s += sunpo(g(C), g(B), str(b), 22, RED, 12)
    if mode == 2:
        n = math.hypot(a, b)
        for q in ((0, r_), (r_, 0), (r_ + r_ * a / n, r_ + r_ * b / n)): s += line(g(O), g(q), RED, 2) + text(((g(O)[0] + g(q)[0]) / 2 + 5, (g(O)[1] + g(q)[1]) / 2 - 6), 'r', 13, RED, weight='bold')
    if mode == 3:
        Sq = (0, r_); s += line(g(O), g(Sq), RED, 2) + rightmark(g(Sq), g(O), g(A), 6, RED) + text((g(Sq)[0] - 9, g(Sq)[1]), 'S', 12, RED) + sunpo(g(B), g(Sq), str(r), 24, BLU, 12) + text(((g(O)[0] + g(Sq)[0]) / 2, g(Sq)[1] + 11), str(r), 12, RED, weight='bold')
    for p, n, dx, dy in ((A, 'A', 0, -8), (B, 'B', -8, 10), (C, 'C', 9, 8), (O, 'O', 10, -6)) + (((Dd, 'D', -10, -4), (E_, 'E', 0, 12)) if mode in (0, 3) else ()): s += text((g(p)[0] + dx, g(p)[1] + dy), n, 13)
    return g.svg(s)


Q5 = lambda a, c: '∠B＝90°，AB＝%d，AC＝%d の直角三角形ABCに円Oが内接しています。Oを通り辺ACに平行な直線と辺AB，BCの交点をそれぞれD，Eとします。' % (a, c)


def y1(a, c, full=True):
    b = math.isqrt(c * c - a * a); ck(a * a + b * b == c * c)
    return X((Q5(a, c) if full else '') + '△ABCの面積を求めなさい。', str(a * b // 2), [S('BC を求めて面積を計算する', [(r'\text{BC}^{2}=%d^{2}-%d^{2}=%d' % (c, a, b * b), '斜辺²−高さ²＝底辺²'), (r'\text{BC}=%d' % b, ''), (r'\dfrac{1}{2}\times%d\times%d=%d' % (b, a, a * b // 2), '')], '', fig_in(a, c, 1), 38)], 24, fig_in(a, c) if full else '', 34)


def y2(a, c, full=True):
    b = math.isqrt(c * c - a * a); T = a * b // 2; h = (a + b + c) // 2; r = Fr(T, h); ck(r == Fr(a + b - c, 2) and r.denominator == 1)
    return X((Q5(a, c) if full else '') + '円Oの半径を求めなさい。', str(r), [
        S('半径を r として、3つの三角形に分ける', [(r'\dfrac{1}{2}\times(%d+%d+%d)\times r=%d' % (a, b, c, T), '3つの面積の和＝△ABC'), (r'%dr=%d\ \to\ r=%d' % (h, T, r), '')], '<p>底辺は AB＝%d・BC＝%d・CA＝%d、高さはどれも r。△ABC の面積は %d。</p>' % (a, b, c, T), fig_in(a, c, 2), 38)], 30, fig_in(a, c) if full else '', 34)


def y3(a, c, full=True):
    b = math.isqrt(c * c - a * a); T = a * b // 2; r = (a + b - c) // 2; ds = Fr(r * a, b); bd = r + ds; t = bd / a; U_ = T * t * t; p, q = Fr(a, b).numerator, Fr(a, b).denominator
    return X((Q5(a, c) if full else '') + '四角形ADECの面積を求めなさい。', m(F(T - U_)), [
        S('BD を求める', [(r'\text{DS}=%d\times\dfrac{%d}{%d}=%s' % (r, p, q, F(ds)), 'DS：SO＝AB：BC＝%d：%d' % (p, q)), (r'\text{BD}=%d+%s=%s' % (r, F(ds), F(bd)), 'BS は半径と同じ %d' % r)], '<p>円と AB の接点を S とする。△DSO（赤）は △ABC と相似。半径は %d、BC＝%d。</p>' % (r, b), fig_in(a, c, 3), 40),
        S('△DBE をひく', [(r'\text{BD}:\text{BA}=%s:%d=%d:%d' % (F(bd), a, t.numerator, t.denominator), '相似比'), (r'%d\times\dfrac{%d}{%d}=%s' % (T, t.numerator ** 2, t.denominator ** 2, F(U_)), '△DBE（面積の比は2乗）'), (r'%d-%s=%s' % (T, F(U_), F(T - U_)), '')])], 42, fig_in(a, c) if full else '', 34)


D5 = lambda: (NAME + '大問5', sheet(NAME + '大問5', '大問5', '本番 ⑴〜⑶ と同じ型', [
    K('⑴', '直角三角形の面積', '三平方の定理', 'BC を求めてから面積', y1, (8, 10), (18, 30), (16, 20, False), ['× 16×20 の半分 → ○ 20 は斜辺。直角をはさむ BC を使う']),
    K('⑵', '内接円の半径', '内接円', '3つの三角形に分けて式をつくる', y2, (8, 10), (18, 30), (16, 20, False), ['× r＝12 の半分とする → ○ 3つの三角形の面積の和で式をつくる']),
    K('⑶', '平行線で切った四角形の面積', '相似と面積の比', '△ABC から △DBE をひく', y3, (8, 10), (18, 30), (16, 20, False), ['× 面積の比も 7：12 とする → ○ 面積の比は 49：144']),
], '大問5 全3問。時間のめやす 18分', (Q5(16, 20) + '次の各問いに答えなさい。', fig_in(16, 20), 36)))


# ---------- 大問6 ----------
INK = '#c3ced4'
SH = {'pqge': [('ABCD', 'PBQ'), ('ABFE', 'PBFE'), ('BCGF', 'QBFG'), ('EFGH', 'EFG')], 'acf': [('ABCD', 'ABC'), ('ABFE', 'ABF'), ('BCGF', 'BCF')], 'pqf': [('ABCD', 'PBQ'), ('ABFE', 'PBF'), ('BCGF', 'QBF')]}


def fig_cb(n, kind='pqge', mode=0):
    up = 96 if mode == 3 else 0; f = HFig(235, 222 + up); a, dx, dy = 112, 56, -44; x0, y0 = 28, 194 + up; E_, F_, B, A = (x0, y0), (x0 + a, y0), (x0 + a, y0 - a), (x0, y0 - a); Hh, Gp, C, D = [(p[0] + dx, p[1] + dy) for p in (E_, F_, B, A)]
    mid = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2); V = dict(A=A, B=B, C=C, D=D, E=E_, F=F_, G=Gp, H=Hh, P=mid(A, B), Q=mid(B, C)); ink = INK if mode == 0 else YEL
    for fc, sh in SH[kind]:
        if fc != 'EFGH': f.poly([V[z] for z in sh], 'none', 0, ink)
    f.poly([E_, F_, B, A], '#111', 2); f.poly([F_, Gp, C, B], '#111', 2); f.poly([A, B, C, D], '#111', 2)
    for p, q in ((E_, Hh), (Hh, Gp), (Hh, D)): f.line(*p, *q, '#777', 1.2, '4 3')
    c = '#111' if mode == 0 else RED
    for e in {'pqge': ('PE', 'QG', 'PQ'), 'acf': ('AC', 'AF', 'CF'), 'pqf': ('PQ', 'PF', 'QF')}[kind]: f.line(*V[e[0]], *V[e[1]], c, 2.2)
    if kind == 'pqge': f.line(*E_, *Gp, '#777' if mode == 0 else RED, 1.4, '5 3')
    if mode == 0: f.add(sunpo(F_, E_, str(n), 14, '#333', 12))
    if mode == 1: f.add(sunpo(V['P'], B, str(n // 2), -13, BLU, 12) + sunpo(B, V['Q'], str(n // 2), 13, BLU, 12))
    if mode == 3:
        O = (B[0], B[1] - a)
        for p in (B, V['P'], V['Q']): f.line(*p, *O, BLU, 1.6, '5 3')
        f.dot(*O, r=3, c=BLU); f.text(O[0] + 10, O[1] + 2, 'O', 13, BLU)
    nm = [('A', -10, -2), ('B', 10, 12), ('C', 10, -2), ('D', -4, -9), ('E', -10, 4), ('F', 9, 9), ('G', 10, 4), ('H', 9, 11)] + ([('P', 0, -9), ('Q', 9, -8)] if 'p' in kind and mode != 1 else [])
    if 'p' in kind: f.dot(*V['P'], r=3.2); f.dot(*V['Q'], r=3.2)
    if mode == 1: nm += [('P', -9, -9), ('Q', -10, -5)]
    for z, ddx, ddy in nm: f.text(V[z][0] + ddx, V[z][1] + ddy, z, 13)
    return f.svg()


NF = {'ABCD': dict(D=(2, 1), C=(3, 1), A=(2, 2), B=(3, 2)), 'ABFE': dict(A=(2, 2), B=(3, 2), F=(3, 3), E=(2, 3)), 'BCGF': dict(B=(3, 2), C=(3, 1), G=(4, 1), F=(4, 2)), 'EFGH': dict(E=(1, 2), F=(0, 2), G=(0, 1), H=(1, 1))}
for _f in NF.values():
    if 'A' in _f and 'B' in _f: _f['P'] = tuple((_f['A'][i] + _f['B'][i]) / 2 for i in (0, 1))
    if 'C' in _f and 'B' in _f: _f['Q'] = tuple((_f['C'][i] + _f['B'][i]) / 2 for i in (0, 1))


def net(kind=None):
    u = 50; f = HFig(4 * u + 44, 3 * u + 34); X_ = lambda p: (22 + p[0] * u, 14 + p[1] * u)
    if kind:
        for fc, sh in SH[kind]: f.poly([X_(NF[fc][z]) for z in sh], RED, 1.6, INK)
    f.poly([X_(p) for p in ((0, 1), (2, 1), (2, 0), (3, 0), (3, 1), (4, 1), (4, 2), (3, 2), (3, 3), (2, 3), (2, 2), (0, 2))], '#111', 2, 'none')
    for p, q in (((1, 1), (1, 2)), ((2, 1), (2, 2)), ((3, 1), (3, 2)), ((2, 1), (3, 1)), ((2, 2), (3, 2))): f.line(*X_(p), *X_(q), '#555', 1.2, '4 3')
    T_ = lambda p, n, dx, dy, c='#111': f.text(X_(p)[0] + dx, X_(p)[1] + dy, n, 13, c)
    T_((2, 1), 'D', -8, -7); T_((3, 1), 'C', 9, -7); T_((2, 2), 'A', -8, 10); T_((3, 2), 'B', 9, 10)
    if kind:
        for p, n, dx, dy in ((2, 3), 'E', -9, 3), ((3, 3), 'F', 9, 3), ((4, 2), 'F', 9, 6), ((4, 1), 'G', 9, -5), ((1, 2), 'E', 0, 11), ((0, 2), 'F', -9, 6), ((0, 1), 'G', -9, -4), ((1, 1), 'H', 0, -8): T_(p, n, dx, dy, BLU)
        if 'p' in kind: T_((2.5, 2), 'P', -7, -8, RED); T_((3, 1.5), 'Q', -9, -5, RED)
    return f.svg()


Q6 = lambda n: '1辺が %d の立方体ABCD−EFGHを，頂点Fを下にしてインクにつけて引き上げると，かげをつけた部分にインクがつきました。P，Qはそれぞれ辺AB，BCの中点で，つけたときの水面は4点P，Q，E，Gを通ります。' % n
NM = {'ABCD': '上の面 ABCD', 'ABFE': '面 ABFE', 'BCGF': '面 BCGF', 'EFGH': '下の面 EFGH'}
two = lambda a, b: '<div>%s</div><div style="margin-top:1.5mm">%s</div>' % (fit(a), fit(b))


def z1(n, full=True):
    h = n // 2
    return X((Q6(n) if full else '') + 'PQの長さを求めなさい。', m(rt(2 * h * h)), [S('上の面の △PBQ で考える', [(r'\text{PQ}=%d\times\sqrt{2}=%d\sqrt{2}' % (h, h), '直角二等辺三角形は 1：1：√2')], '<p>P、Q は中点 → BP＝BQ＝%d、∠PBQ＝90°。</p>' % h, fig_cb(n, 'pqge', 1), 44)], 22, fig_cb(n) if full else '', 38)


def z2(kind, n=0):
    tx = {'acf': '図の立方体は，3点A，C，Fを通る平面までインクにつけたものです。', 'pqf': '図の立方体は，辺AB，BCの中点P，Qと頂点Fを通る平面までインクにつけたものです。', 'pqge': ''}[kind]
    q = tx + '立方体の展開図に，インクがついた部分をかき入れなさい。'; rows = [[NM[a], ('△' if len(b) == 3 else '四角形') + b] for a, b in SH[kind]]
    if kind == 'pqge': q += '<div style="width:58mm;margin:1mm 0">%s</div>' % fit(net())
    return X(q, '下の図（色の部分）', [S('面ごとに、インクの形を調べる', None, tbl(['面', 'インクの形'], rows, fs=10.5)), S('頂点の名前を書いてからぬる', None, '<p>%s</p>' % ('中点 P・Q も印をつける。' if 'p' in kind else '展開図に頂点の名前を全部書く。'), net(kind), 60)], 12 if kind == 'pqge' else 14, two(fig_cb(n or 6, kind), net()) if kind != 'pqge' else '', 40)


def z3(n, full=True):
    h = n // 2; B1, B2 = Fr(n * n, 2), Fr(h * h, 2); V1, V2 = B1 * 2 * n / 3, B2 * n / 3; ck(V1 == 8 * V2 and V1 - V2 == Fr(7 * n ** 3, 24))
    return X((Q6(n) if full else '') + 'この立方体を4点P，Q，E，Gを通る平面で切ったとき，頂点Bをふくむ方の立体の体積を求めなさい。', m(F(V1 - V2)), [
        S('のばして三角すいをつくる', None, '<p>EP、GQ、FB をのばすと1点 O で交わる。PB：EF＝1：2 → OB：OF＝1：2 → OB＝%d、OF＝%d。</p>' % (n, 2 * n), fig_cb(n, 'pqge', 3), 44),
        S('大きい三角すい − 小さい三角すい', [(r'\dfrac{1}{3}\times\left(\dfrac{1}{2}\times%d\times%d\right)\times%d=%s' % (n, n, 2 * n, F(V1)), '大きい O−EFG'), (r'\dfrac{1}{3}\times\left(\dfrac{1}{2}\times%d\times%d\right)\times%d=%s' % (h, h, n, F(V2)), '小さい O−PBQ'), (r'%s-%s=%s' % (F(V1), F(V2), F(V1 - V2)), '')])], 40, fig_cb(n) if full else '', 38)


D6 = lambda: (NAME + '大問6', sheet(NAME + '大問6', '大問6', '本番 ⑴〜⑶ と同じ型', [
    K('⑴', '中点を結んだ長さ', '三平方の定理', '直角二等辺三角形', z1, (4,), (8,), (12, False), ['× 6＋6＝12 → ○ 直角二等辺三角形の斜辺は √2 倍']),
    K('⑵', '展開図にかき入れる', '展開図', '面ごとに形を写す', z2, ('acf',), ('pqf',), ('pqge',), ['× 下の面 EFGH を忘れる → ○ 対角線 EG で半分の △EFG にもインクがつく']),
    K('⑶', '切り口と体積', '角すいの体積', '大きい三角すい − 小さい三角すい', z3, (4,), (8,), (12, False), ['× 立方体の半分とする → ○ 三角すいをつくってひき算']),
], '大問6 全3問。時間のめやす 20分', (Q6(12) + '次の各問いに答えなさい。', fig_cb(12), 42)))


D = {1: D1, 2: D2, 3: D3, 4: D4, 5: D5, 6: D6}
TITLES = {1: '小問集合（√ の式の値・標本調査・平行線と比・傾けた水そう）', 2: '記号〈a〉と余りのくり返し', 3: '玉を2個取り出す確率', 4: '放物線と直線・回転体', 5: '直角三角形と内接円', 6: '立方体の切り口・展開図・体積'}
