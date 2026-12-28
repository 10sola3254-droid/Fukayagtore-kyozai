# -*- coding: utf-8 -*-
"""本庄東 2025年度 第1回 数学 類題プリント（大問1〜6）"""
from hc import *   # noqa
from itertools import product
from h2026_1 import rt
from h2026_2 import t3 as inbun, sgn, ja
NAME = '本庄東 2025 第1回 数学 類題プリント　'
rad = math.radians


# ---------- 大問1 ----------
def t1(a, b, c):
    ans = Fr(-a * a, b) + c; ck(ans.denominator == 1); q = -a * a // b
    return X(r'\((-%d^{2})\div%d-(-%d)\) を計算しなさい。' % (a, b, c), m(str(ans)), [
        S('累乗を計算する', [(r'-%d^{2}=-%d' % (a, a * a), '2乗するのは %d だけ' % a)]),
        S('わり算を分数にして、たし算', [(r'\dfrac{-%d}{%d}-(-%d)' % (a * a, b, c), ''), (r'=%d+%d=%d' % (q, c, ans), '−(−%d)＝＋%d' % (c, c))])], 20)


def pw(v, n): return '' if n == 0 else v if n == 1 else '%s^{%d}' % (v, n)


def t2(c, p, q, n, k, r):
    P_, Q_ = p * n - r, q * n + 1
    for x, y in ((2, 3), (3, 5)): ck(Fr((c * x ** p * y ** q) ** n * k * y, x ** r) == c ** n * k * x ** P_ * y ** Q_)
    return X(r'\((%d%s%s)^{%d}\times\dfrac{%dy}{%s}\) を計算しなさい。' % (c, pw('x', p), pw('y', q), n, k, pw('x', r)), m('%d%s%s' % (c ** n * k, pw('x', P_), pw('y', Q_))), [
        S('( ) の %d乗を先に' % n, [(r'(%d%s%s)^{%d}=%d%s%s' % (c, pw('x', p), pw('y', q), n, c ** n, pw('x', p * n), pw('y', q * n)), '数も文字も全部 %d乗' % n)]),
        S('分子にまとめて約分する', [(r'\dfrac{%d%s%s\times%dy}{%s}' % (c ** n, pw('x', p * n), pw('y', q * n), k, pw('x', r)), ''), (r'=%d%s%s' % (c ** n * k, pw('x', P_), pw('y', Q_)), 'x は %d−%d＝%d 個' % (p * n, r, P_))])], 26)


def t33(a, b, s):
    d = a - b; ans = abs(d) + s * d; o = '+' if s > 0 else '-'; ck(ans == math.isqrt(d * d) + s * d)
    return X(r'\(\sqrt{(%d-%d)^{2}}%s(%d-%d)\) を計算しなさい。' % (a, b, o, a, b), m(str(ans)), [
        S('( ) の中を計算して √ をはずす', [(r'\sqrt{(%d)^{2}}=\sqrt{%d}=%d' % (d, d * d, -d), '√ の値は 0 以上'), (r'%d%s(%d)=%d' % (-d, o, d, ans), '')])], 20)


def t5(p, q, r):
    a = Fr(r * r + q, p * r - 1); ck(a.denominator == 1); a = int(a); o = p * a - r; ck(r * o == a + q)
    return X(r'2次方程式 \(x^{2}-%dax+a+%d=0\) の解の1つが \(x=%d\) であるとき，他の解を求めなさい。' % (p, q, r), m('x=%d' % o), [
        S('x＝%d を代入して a を求める' % r, [(r'%d-%da+a+%d=0' % (r * r, p * r, q), ''), (r'-%sa=-%d' % (p * r - 1 if p * r > 2 else '', r * r + q), ''), (r'a=%d' % a, '')]),
        S('a＝%d を入れて解く' % a, [(r'x^{2}-%dx+%d=0' % (p * a, a + q), ''), (r'(x-%d)(x-%d)=0' % (min(r, o), max(r, o)), 'かけて %d、たして −%d' % (a + q, p * a)), (r'x=%d,\ %d' % (min(r, o), max(r, o)), '他の解は %d' % o)])], 32)


def t6(n1, p1, n2, p2, N, T, u='個'):
    x = Fr(p1 * N - T, p1 - p2); ck(x.denominator == 1 and 0 < x < N); x = int(x)
    return X('1%s%d円の%sと1%s%d円の%sを合わせて%d%s買ったら，合計金額が%d円になりました。買った%sは何%sですか。' % (u, p1, n1, u, p2, n2, N, u, T, n2, u), '%d %s' % (x, u), [
        S('%sを x %sとする' % (n2, u), [(r'\text{%s}\quad %d-x' % (n1, N), '残りの%s数' % u), (r'%d(%d-x)+%dx=%d' % (p1, N, p2, T), '代金の合計')]),
        S('方程式を解く', [(r'%d-%dx+%dx=%d' % (p1 * N, p1, p2, T), ''), (r'-%dx=%d' % (p1 - p2, T - p1 * N), ''), (r'x=\dfrac{%d}{%d}=%d' % (p1 * N - T, p1 - p2, x), '')])], 32)


def t7(a, b, c, d):
    L, g_ = math.lcm(b, d), math.gcd(a, c); f = Fr(L, g_)
    ck((f * Fr(a, b)).denominator == 1 and (f * Fr(c, d)).denominator == 1 and not any((Fr(i, j) * Fr(a, b)).denominator == 1 and (Fr(i, j) * Fr(c, d)).denominator == 1 for j in range(1, 60) for i in range(1, int(f * j) + 1) if Fr(i, j) < f))
    return X(r'\(\dfrac{%d}{%d}\)，\(\dfrac{%d}{%d}\) のどちらにかけても積が自然数になる数のうち，もっとも小さい数を求めなさい。' % (a, b, c, d), m(F(f)), [
        S('かける数の分子・分母を決める', None, '<p>分子：分母の %d と %d を約分で消す → <b>最小公倍数 %d</b></p><p>分母：分子の %d と %d をわり切る → <b>最大公約数 %d</b></p>' % (b, d, L, a, c, g_)),
        S('確かめる', [(r'\dfrac{%d}{%d}\times%s=%d' % (a, b, F(f), f * Fr(a, b)), '自然数'), (r'\dfrac{%d}{%d}\times%s=%d' % (c, d, F(f), f * Fr(c, d)), '自然数')])], 28)


def t8(l, r, M):
    """x の変域 l〜r、0 でない方の端の値 M"""
    f = max(abs(l), abs(r)); x = l if abs(l) == f else r; a = Fr(M, f * f); pos = M > 0
    ran = r'b\leqq y\leqq%d' % M if pos else r'%d\leqq y\leqq b' % M
    y1 = M * 1.35; pl = Plane(180, 140, -f * 1.4, f * 1.4, min(0, y1) - abs(M) * .18, max(0, y1) + abs(M) * .18, pad=8, ticks=False)
    fn = lambda t: float(a) * t * t; e = f * 1.16
    pl.curve(fn, -e, e); pl.curve(fn, l, r, RED, 3.2); pl.seg((x, 0), (x, M), BLU, 1.2, '4 3'); pl.seg((0, M), (x, M), BLU, 1.2, '4 3')
    for p in ((x, M), (0, 0), (l + r - x, fn(l + r - x))): pl.pt(p, '', c=RED)
    pl.lab((x, 0), ja(x), dy=12 if pos else -12, size=12); pl.lab((0, M), ja(M), dx=12 if x < 0 else -12, size=12)
    return X(r'関数 \(y=ax^{2}\) で，\(x\) の変域が \(%d\leqq x\leqq%d\) のとき，\(y\) の変域は \(%s\) です。\(a,\ b\) の値を求めなさい。' % (l, r, ran), m('a=%s,\\ b=0' % F(a)), [
        S('グラフの向きと b', None, '<p>y の値が%sになる → %sに開く。変域に 0 が入っているので、%sは頂点の <b>y＝0</b>。だから b＝0。</p>' % (('正の数', '上', '最小') if pos else ('負の数', '下', '最大')), pl.svg(), 44),
        S('0 から遠い方の x で a を求める', [(r'%d=a\times(%d)^{2}' % (M, x) if x < 0 else r'%d=a\times%d^{2}' % (M, x), 'x＝%s のとき y＝%s' % (ja(x), ja(M))), (r'a=%s' % F(a), '')])], 30)


def fig_tape(th, la, lx, ex=False):
    x = (180 - th) / 2; f = HFig(262, 176); w = 50; T = (200, 26); s_ = math.sin(rad(th))
    S0 = (T[0] + w / math.tan(rad(x)), T[1] + w); d = (-math.cos(rad(th)), s_); L = min(176, 92 / s_)
    U = (T[0] + d[0] * L, T[1] + d[1] * L); V = (S0[0] + d[0] * L, S0[1] + d[1] * L); K_ = (T[0] - w / math.tan(rad(th)), T[1] + w)
    f.poly([T, S0, V, U], '#111', 0, '#f3f3f3'); f.poly([(16, T[1]), T, S0, (16, S0[1])], '#111', 2, '#fff')
    f.line(*S0, *V, '#111', 2); f.line(*V, *U, '#111', 2); f.line(*U, *K_, '#111', 2); f.line(*K_, *T, '#111', 1.4, '5 3')
    f.line(*T, 258, T[1], '#555', 1.4, '5 3'); f.line(*S0, 258, S0[1], '#555', 1.4, '5 3')
    f.add(angmark(K_, (16, S0[1]), U, 24, '#111', 1.3, label=la, lsize=12, ldist=40))
    c = RED if ex else '#111'
    if ex:
        f.line(*T, *S0, RED, 3); f.add(angmark(T, (16, T[1]), K_, 30, BLU, 1.6, label=la, lsize=12, lcolor=BLU, ldist=48)); f.add(angmark(T, S0, (258, T[1]), 22, RED, 1.8, label=lx, lsize=12, lcolor=RED, ldist=36))
    f.add(angmark(T, K_, S0, 22, c, 1.6, label=lx, lsize=12, lcolor=c, ldist=36))
    return f.svg()


def t9(th, rev=False):
    x = Fr(180 - th, 2); ck(x.denominator == 1); x = int(x); la, lx = ('%d°' % th, '∠x') if not rev else ('∠x', '%d°' % x)
    rows = [(r'%d+x+x=180' % th, '上の辺は一直線'), (r'x=\dfrac{%d}{2}=%d' % (180 - th, x), '')] if not rev else [(r'x+%d+%d=180' % (x, x), '上の辺は一直線'), (r'x=%d' % th, '')]
    return X(r'幅が一定の紙テープを図のように折りました。\(\angle x\) の大きさを求めなさい。', '%d°' % (th if rev else x), [
        S('等しい角をかきこむ', None, '<p>折り返した角は等しい（赤が2つ）。上下の辺は平行なので、錯角で上にも %s（青）。</p>' % la, fig_tape(th, la, lx, True), 56), S('一直線の式', rows)], 26, fig_tape(th, la, lx), 46)


def fig_c10(p, lb, lx, ex=False):
    g = G(-1.2, 1.2, -1.2, 1.2, 215, pad=5); pt = lambda d: (math.cos(rad(d)), math.sin(rad(d)))
    A, B, D_, C = pt(108), pt(232), pt(52), pt(52 - 2 * p); s = circle(g((0, 0)), g.k, '#000', 1.8)
    if ex: s += poly([g(B), g(C), g(D_)], YEL, 'none', 0) + rightmark(g(C), g(B), g(D_), 8, RED) + angmark(g(D_), g(B), g(C), 24, RED, 1.6, label=lx if lx != '∠x' else '%d°' % (90 - p), lsize=11.5, lcolor=RED, ldist=38)
    for u, v in ((A, B), (A, C), (B, C), (B, D_), (C, D_)): s += line(g(u), g(v), '#000', 1.8)
    s += circle(g((0, 0)), g.k, '#000', 1.8) + angmark(g(B), g(C), g(D_), 24, '#111', 1.4, label=lb, lsize=11.5, ldist=39) + angmark(g(A), g(B), g(C), 24, RED if ex else '#111', 1.6, label=lx, lsize=11.5, lcolor=RED if ex else '#111', ldist=36)
    s += '<circle cx="%.1f" cy="%.1f" r="2.8"/>' % g((0, 0)) + text((g((0, 0))[0] + 11, g((0, 0))[1] + 8), 'O', 12)
    for q, n in ((A, 'A'), (B, 'B'), (C, 'C'), (D_, 'D')): s += text((g(q)[0] + 10 * q[0], g(q)[1] - 10 * q[1]), n, 13)
    return g.svg(s)


def t10(p, rev=False):
    x = 90 - p; lb, lx = ('%d°' % p, '∠x') if not rev else ('∠x', '%d°' % x)
    rows = [(r'\angle\text{BDC}=180-90-%d=%d' % (p, x), '三角形の内角の和')] if not rev else [(r'\angle x=180-90-%d=%d' % (x, p), '三角形の内角の和')]
    t = ['<p>BD は中心Oを通る<b>直径</b> → ∠BCD＝90°。</p>', '<p>∠BAC と ∠BDC は同じ弧BC の円周角 → <b>等しい</b>。</p>']
    st = [S('直径 → 90°', rows, t[0], fig_c10(p, lb, lx, True), 42), S('同じ弧の円周角', None, t[1] + '<p>だから ∠x＝%d°。</p>' % x)] if not rev else [S('同じ弧の円周角', None, t[1] + '<p>だから ∠BDC＝%d°。</p>' % x, fig_c10(p, lb, lx, True), 42), S('直径 → 90°', rows, t[0])]
    return X(r'図の円Oで，BD は直径です。\(\angle x\) の大きさを求めなさい。', '%d°' % (p if rev else x), st, 26, fig_c10(p, lb, lx), 42)


D1 = lambda: (NAME + '大問1', sheet(NAME + '大問1', '大問1', '本番 大問1 ⑴〜⑽ と同じ型', [
    K('⑴', '累乗とわり算のある計算', '正負の数', '累乗 → わり算 → たし算', t1, (4, 2, 3), (6, 9, 7), (8, 4, 9), [r'× \(-8^{2}=64\) → ○ \((-8)^2\) なら 64、\(-8^2\) は \(-64\)']),
    K('⑵', '累乗のある単項式の計算', '式の計算', '( ) の累乗を先に', t2, (2, 3, 1, 2, 3, 4), (2, 1, 2, 3, 3, 1), (2, 2, 1, 3, 5, 4), [r'× \((x^{2})^{3}=x^{5}\) → ○ \(x^{2}\) を3回かけて \(x^{6}\)']),
    K('⑶', '√ の中が（負の数）の2乗', '平方根', '√(○²) は必ず 0 以上', t33, (3, 10, 1), (5, 12, -1), (9, 26, 1), [r'× \(\sqrt{(-17)^{2}}=-17\) → ○ √ の値は負にならない。17']),
    K('⑷', '共通な数でくくってから因数分解', '因数分解', '共通因数 → 公式', inbun, (2, -4, -5), (5, -2, -5), (3, -4, -7), ['× (x−4)(x−7) と答えて 3 を忘れる → ○ くくり出した 3 を前に残す']),
    K('⑸', '1つの解から、他の解を求める', '2次方程式', '解を代入して a を求める', t5, (3, 6, 2), (2, 2, 1), (3, 17, 4), ['× a の値を答える → ○ 聞かれているのは「他の解」']),
    K('⑹', '個数と代金', '方程式の利用', '片方を x 個、もう片方を（合計−x）個', t6, ('りんご', 120, 'みかん', 50, 20, 1840), ('ジュース', 130, 'お茶', 100, 24, 2850, '本'), ('なし', 140, 'かき', 60, 25, 2380), ['× なしの個数を答える → ○ 聞かれているのは かき']),
    K('⑺', 'どちらにかけても自然数になる数', '数の性質', '分子は最小公倍数、分母は最大公約数', t7, (14, 3, 21, 4), (10, 9, 25, 6), (28, 9, 35, 6), ['× 18 と答える → ○ 分子の 28・35 を 7 でわると、もっと小さくできる']),
    K('⑻', 'y＝ax² の変域', '関数 y＝ax²', 'x の変域に 0 が入るとき', t8, (-2, 3, 3), (-4, 1, -8), (-3, 4, 8), [r'× \(x=-3\) のときを最小にする → ○ 変域に 0 があるので最小は 0']),
    K('⑼', '紙テープを折った角', '平行線と角', '折り返した角は等しい', t9, (30,), (44, True), (36,), ['× 90−36＝54 → ○ 折り目は辺に垂直ではない。等しい角を2つ使う']),
    K('⑽', '直径と円周角', '円周角', '直径 → 90°、同じ弧 → 同じ角', t10, (40,), (56, True), (48,), ['× x＝48° → ○ 48° は弧CD の角。x と同じ弧BC を見ている角は ∠BDC']),
], '大問1 全10問。時間のめやす 20分'))


# ---------- 大問2 ----------
def dg(n, b):
    o = []
    while n: o.append(n % b); n //= b
    return ''.join(map(str, o[::-1])) or '0'


DEF = lambda b: r'%d になると桁を1つ繰り上げる数の表し方を%d進法といい，\(n_{(%d)}\) と書きます。' % (b, b, b)


def ptab(s, b):
    s = s.zfill(3); return tbl(['%d の位' % (b * b), '%d の位' % b, '1 の位'], [[c if i or c != '0' else '' for i, c in enumerate(s)]], fs=11)


def u1(n, b, full=True):
    s = dg(n, b); ck(len(s) == 2 and int(s, b) == n)
    return X((DEF(b) if full else '') + r'%d を \(n_{(%d)}\) で表すとき，\(n\) の値を求めなさい。' % (n, b), m('n=%s' % s), [S('%d のまとまりに分ける' % b, [(r'%d=%d\times%s+%s' % (n, b, s[0], s[1]), '%d が%s個、あまり %s' % (b, s[0], s[1]))], ptab(s, b))], 24)


def u2(s, b, full=True):
    n = int(s, b)
    return X((DEF(b) if full else '') + r'\(%s_{(%d)}\) をふつうの数（10進法）で表しなさい。' % (s, b), str(n), [S('位の重さをかけてたす', [(r'%d\times%s+%d\times%s+1\times%s' % (b * b, s[0], b, s[1], s[2]), '%d の位・%d の位・1 の位' % (b * b, b)), (r'=%d+%d+%s=%d' % (b * b * int(s[0]), b * int(s[1]), s[2], n), '')], ptab(s, b))], 24)


WD = '日月火水木金土'


def u3(n, full=True):
    s = dg(n, 7); r = n % 7; ck(len(s) == 3); a = n // 49; k = n - 49 * a
    return X(('7進法の一の位 0, 1, 2, 3, 4, 5, 6 を，日, 月, 火, 水, 木, 金, 土 と考えます。' if full else '一の位の 0, 1, 2, 3, 4, 5, 6 を，日, 月, 火, 水, 木, 金, 土 と考えます。') + '今日が日曜日のとき，%d日後は何曜日ですか。' % n, WD[r] + '曜日', [
        S('%d を7進法で表す' % n, [(r'%d=49\times%d+%d' % (n, a, k), ''), (r'%d=7\times%d+%d' % (k, k // 7, r), '')], ptab(s, 7)),
        S('1 の位を曜日に直す', None, tbl(['1 の位'] + ['<b>%d</b>' % i if i == r else str(i) for i in range(7)], [['曜日'] + ['<b>%s</b>' % w if i == r else w for i, w in enumerate(WD)]], fs=10))], 30)


Q2 = r'0, 1, 2, 3, 4, 5, 6, 10, 11, 12, … のように，7 になると桁を1つ繰り上げていく数の表し方を7進法といいます。7進法で表した数を \(n_{(7)}\) と書くことにします。例えば，\(8=11_{(7)}\)，\(49=100_{(7)}\) です。次の各問いに答えなさい。'
D2 = lambda: (NAME + '大問2', sheet(NAME + '大問2', '大問2', '本番 大問2 ⑴〜⑶ と同じ型', [
    K('⑴', 'ふつうの数 → ○進法', '数の表し方', 'まとまりがいくつあるか', u1, (17, 5), (45, 7), (44, 7, False), ['× 44 のまま書く → ○ 7 が 6 個と、あまり 2']),
    K('⑵', '○進法 → ふつうの数', '数の表し方', '位ごとにもどす', u2, ('132', 5), ('205', 7), ('214', 7, False), ['× 200＋10＋4 → ○ 位は 49・7・1']),
    K('⑶', '○日後の曜日', '数の表し方の利用', '1 の位＝7 でわったあまり', u3, 50, 150, (200, False), ['× 百の位や十の位を見る → ○ 曜日は1 の位（7 でわったあまり）で決まる']),
], '大問2 全3問。時間のめやす 10分', (Q2, '', 0)))


# ---------- 大問3 ----------
class Mv:
    """頂点は反時計回りに A, B, C…。1〜k は時計回り、k＋1〜6 は反時計回り"""
    def __init__(self, n, k):
        self.n, self.k = n, k; self.N = 'ABCD'[:n]
        self.shape = {3: '正三角形 ABC', 4: '正方形 ABCD'}[n]

    def go(self, p, d): i = self.N.index(p); return self.N[(i - d) % self.n if d <= self.k else (i + d) % self.n]

    def q(self):
        r = 'その目の数だけ時計回りに' if self.k == 6 else ('%sの目が出たらその数だけ時計回りに，%d〜6の目が出たらその数だけ反時計回りに' % ('1，2' if self.k == 2 else '1〜%d' % self.k, self.k + 1))
        return '点Pは，はじめ%sの頂点Aにあります。さいころを投げ，%s頂点を1つずつ動きます。' % (self.shape, r)

    def fig(self):
        f = HFig(170, 150); pts = [(85, 26), (30, 116), (140, 116)] if self.n == 3 else [(40, 30), (40, 120), (130, 120), (130, 30)]
        f.poly(pts, '#111', 2); f.dot(*pts[0], r=4.5, c=RED); c = (85, 82 if self.n == 3 else 75)
        for p, t in zip(pts, self.N): L = math.hypot(p[0] - c[0], p[1] - c[1]); f.text(p[0] + (p[0] - c[0]) / L * 14, p[1] + (p[1] - c[1]) / L * 14, t, 15, RED if t == 'A' else '#111', bold=True)
        return f.svg()

    def tab(self, mk):
        e = [self.go('A', d) for d in range(1, 7)]
        return tbl(['目'] + list('123456'), [['向き'] + ['時計' if d <= self.k else '反時計' for d in range(1, 7)], ['止まる点'] + ['<b style="color:#c00000">%s</b>' % z if z == mk else z for z in e]], fs=9.5)


def v1(mv, pt, full=True):
    ds = [d for d in range(1, 7) if mv.go('A', d) == pt]; p = Fr(len(ds), 6)
    return X((mv.q() if full else '') + 'さいころを1回投げたとき，点Pが点%sにいる確率を求めなさい。' % pt, m(F(p)), [
        S('目ごとに止まる点を調べる', None, mv.tab(pt)), S('確率', [(r'\dfrac{%d}{6}' % len(ds) + ('=' + F(p) if p.denominator != 6 else ''), '%s の目の%d通り' % ('・'.join(map(str, ds)), len(ds)))])], 26, mv.fig() if full else '', 28)


def v3(mv, pt, full=True):
    g = {(a, b): mv.go(mv.go('A', a), b) for a in range(1, 7) for b in range(1, 7)}; c = sum(1 for z in g.values() if z == pt); p = Fr(c, 36)
    t = tbl(['1回目＼2回目'] + list('123456'), [['<b>%d</b>' % a] + ['<b style="color:#c00000;background:#fff6b3">%s</b>' % g[a, b] if g[a, b] == pt else g[a, b] for b in range(1, 7)] for a in range(1, 7)], fs=9.5)
    return X((mv.q() if full else '') + 'さいころを2回投げたとき，点Pが点%sにいる確率を求めなさい。' % pt, m(F(p)), [
        S('最後に止まる点の表をつくる', None, '<p>2回目は、1回目に止まった点から動く。</p>' + t), S('確率', [(r'\dfrac{%d}{36}=%s' % (c, F(p)), '%s は%dマス' % (pt, c))])], 40, mv.fig() if full else '', 28)


M1, M2, MB = Mv(3, 6), Mv(4, 3), Mv(4, 2)
D3 = lambda: (NAME + '大問3', sheet(NAME + '大問3', '大問3', '本番 大問3 ⑴〜⑶ と同じ型', [
    K('⑴', '1回投げて、もとの点にいる', '確率', '6つの目をすべて調べる', v1, (M1, 'A'), (M2, 'A'), (MB, 'A', False), ['× 3〜6 も時計回りに数える → ○ 3〜6 は反時計回り（A→B→C→D）']),
    K('⑵', '1回投げて、決まった点にいる', '確率', '目ごとの表を使う', v1, (M1, 'C'), (M2, 'D'), (MB, 'C', False), ['× 2 の目だけ数える → ○ 6 の目（反時計回りに6）も C に止まる']),
    K('⑶', '2回投げて、決まった点にいる', '確率', '36通りの表にする', v3, (M1, 'A'), (M2, 'C'), (MB, 'C', False), ['× 2回目も A から動かす → ○ 1回目に止まった点から動かす']),
], '大問3 全3問。時間のめやす 15分', (MB.q() + '次の各問いに答えなさい。', MB.fig(), 34)))


# ---------- 大問4 ----------
def fig_pl(k, p, q, mode=0, cs=(), big=False):
    k = Fr(k); a, b = k * (p + q), -k * p * q; fn = lambda x: float(k) * x * x; ln = lambda x: float(a) * x + float(b)
    xs = [p, q] + list(cs); lo, hi = min(xs), max(xs); w = hi - lo; ys = [ln(x) for x in xs] + [0]; y0, y1 = min(ys), max(ys)
    pl = Plane(230 if cs else 180, 190, lo - w * .16, hi + w * .18, y0 - (y1 - y0) * .12, y1 * 1.14, pad=8, ticks=False)
    A, B = (p, ln(p)), (q, ln(q)); pt = lambda z: (pl.X(z[0]), pl.Y(z[1]))
    if mode == 2:
        pl.poly([pt((0, 0)), pt(A), pt((0, float(b)))], 'none', 0, '#ffd6d6'); pl.poly([pt((0, 0)), pt(B), pt((0, float(b)))], 'none', 0, '#d6ecff')
    t = math.sqrt(y1 * 1.1 / float(k)); pl.curve(fn, max(-t, lo - w * .14), min(t, hi + w * .14))
    e = [lo - w * .12, hi + w * .12]; e = [x for x in e]; pl.seg((e[0], ln(e[0])), (e[1], ln(e[1])), '#111', 1.8)
    if mode in (0, 2): pl.seg((0, 0), A, '#111', 1.6); pl.seg((0, 0), B, '#111', 1.6)
    if mode == 2:
        pl.seg((0, 0), (0, float(b)), RED, 3)
        pl.add(sunpo(pt((0, 0)), pt((p, 0)), str(-p), 13, BLU, 12) + sunpo(pt((q, 0)), pt((0, 0)), str(q), 13, BLU, 12))
        pl.lab((0, float(b)), str(b), dx=9, dy=-9, size=12, c=RED)
    pl.pt(A, 'A', dx=-9, dy=-7, size=13); pl.pt(B, 'B', dx=-9, dy=-7, size=13)
    for c in cs: pl.pt((c, ln(c)), 'C', dx=4, dy=14, c=RED, size=13)
    return pl.svg()


kx = lambda k: ('' if Fr(k) == 1 else F(k)) + 'x^{2}'
Q4 = lambda k, b, q: r'直線 \(y=ax+%d\) と放物線 \(y=%s\) が2点 A，B で交わり，点Bの \(x\) 座標は %d です。' % (b, kx(k), q)


def pr(k, p, q): k = Fr(k); a, b = k * (p + q), -k * p * q; ck(b.denominator == 1); return k, a, int(b)


def w1(k, p, q, full=True):
    k, a, b = pr(k, p, q); y = k * q * q
    return X((Q4(k, b, q) if full else '') + r'\(a\) の値を求めなさい。', m('a=%s' % F(a)), [
        S('B の y 座標', [(r'y=%s\times%d^{2}=%s' % (F(k), q, F(y)) if k != 1 else r'y=%d^{2}=%s' % (q, F(y)), '放物線の式に x＝%d' % q)]), S('直線の式に B を入れる', [(r'%s=%da+%d' % (F(y), q, b), ''), (r'%da=%s' % (q, F(y - b)), ''), (r'a=%s' % F(a), '')])], 26, fig_pl(k, p, q) if full else '', 36)


def w2(k, p, q, full=True):
    k, a, b = pr(k, p, q); s = Fr(b * (q - p), 2); n = 1 / k; ck(s == abs(Fr(p) * k * q * q - Fr(q) * k * p * p) / 2)
    f = lambda v: '(x%s)' % sgn(-v)
    return X((r'直線 \(y=%s\) と放物線 \(y=%s\) の交点を A，B とします（点Bの \(x\) 座標は %d）。' % (lin(a, b), kx(k), q) if full else '') + '△OAB の面積を求めなさい。', m(F(s)), [
        S('A の x 座標', [(r'%s=%s' % (kx(k), lin(a, b)), 'y が等しい'), (r'x^{2}%s%s=0' % (sgn(-(p + q), 'x'), sgn(p * q)), '両辺に %s をかけて左へ' % F(n) if n != 1 else '左辺に集める'), (r'%s%s=0' % (f(p), f(q)), ''), (r'x=%d,\ %d' % (p, q), 'A は %s' % ja(p))]),
        S('y 軸で2つに分ける', [(r'\dfrac{1}{2}\times%d\times%d+\dfrac{1}{2}\times%d\times%d' % (b, -p, b, q), '底辺は切片 %d' % b), (r'=%s' % F(s), '')], fig=fig_pl(k, p, q, 2), fw=42)], 34, fig_pl(k, p, q) if full else '', 36)


def w3(k, p, q, u, v_, full=True):
    k, a, b = pr(k, p, q); d = Fr((q - p) * u, v_); ck(d.denominator == 1); d = int(d); c1, c2 = p + d, p - d; y = lambda x: a * x + b
    co = lambda x: '(%s,\\ %s)' % (x, F(y(x)))
    return X((r'放物線 \(y=%s\) と直線 \(y=%s\) が，A（\(x\) 座標 \(%d\)），B（\(x\) 座標 %d）で交わります。' % (kx(k), lin(a, b), p, q) if full else '') + '△OAC：△OAB＝%d：%d となる，直線AB上の点Cの座標をすべて求めなさい。' % (u, v_), m('%s,\\ %s' % (co(c1), co(c2))), [
        S('AC の横の長さを求める', None, '<p>高さが同じ三角形は、面積の比＝底辺の比。AC：AB＝%d：%d。</p><p>A から B まで x 座標は %d 進むので、A から C までは <b>%d</b>。C は A の右にも左にもとれる。</p>' % (u, v_, q - p, d), fig_pl(k, p, q, 3, (c1, c2)), 54),
        S('C の座標', [(r'%d+%d=%d\ \to\ y=%s' % (p, d, c1, F(y(c1))), 'A の右'), (r'%d-%d=%d\ \to\ y=%s' % (p, d, c2, F(y(c2))), 'A の左')])], 38)


D4 = lambda: (NAME + '大問4', sheet(NAME + '大問4', '大問4', '本番 大問4 ⑴〜⑶ と同じ型', [
    K('⑴', '交点から直線の式の a を求める', '関数', '点Bの座標を先に', w1, (1, -2, 3), (Fr(1, 2), -4, 2), (Fr(1, 3), -3, 6, False), [r'× \(\frac13\times6^2=2^2\) → ○ 先に 6²＝36、その3分の1で 12']),
    K('⑵', '放物線と直線でできる三角形の面積', '関数と面積', 'y 軸で2つに分ける', w2, (1, -2, 3), (Fr(1, 2), -4, 2), (Fr(1, 3), -3, 6, False), ['× 高さを y 座標にする → ○ 底辺が y 軸の上なので、高さは横の長さ']),
    K('⑶', '面積の比から点の座標を求める', '関数と面積の比', '底辺の比＝面積の比', w3, (1, -2, 3, 3, 5), (Fr(1, 2), -4, 2, 1, 2), (Fr(1, 3), -3, 6, 2, 3, False), ['× 右側の点だけ答える → ○ 「すべて」。A の反対側にもある']),
], '大問4 全3問。時間のめやす 15分', (Q4(Fr(1, 3), 6, 6) + '点Oは原点です。次の各問いに答えなさい。', fig_pl(Fr(1, 3), -3, 6), 46)))


# ---------- 大問5 ----------
def fig_oab(s, mode=0):
    """直角二等辺三角形 OAB（∠B＝90°）と、O 中心の弧 BC"""
    g = G(-.7, 5.9, -.9, 5.5, 200, pad=6); O, B, A = (0, 0), (5, 0), (5, 5); c = 5 / math.sqrt(2); C = (c, c); r = 5 * g.k
    arc = 'M%.1f,%.1f A%.1f,%.1f 0 0 0 %.1f,%.1f' % (g(B) + (r, r) + g(C)); s_ = ''
    if mode == 1: s_ += poly([g(O), g(B), g(A)], YEL, 'none', 0)
    if mode == 2: s_ += poly([g(O), g(B), g(C)], '#d6ecff', 'none', 0)
    if mode == 3: s_ += '<path d="M%.1f,%.1f L%.1f,%.1f A%.1f,%.1f 0 0 0 %.1f,%.1f Z" fill="#e8f5e9"/>' % (g(O) + g(B) + (r, r) + g(C))
    s_ += '<path d="%s Z" fill="%s"/>' % (arc, '#ffb3b3' if mode in (0, 3) else '#eee') + poly([g(O), g(B), g(A)], 'none', '#000', 1.8) + '<path d="%s" fill="none" stroke="#000" stroke-width="1.8"/>' % arc + line(g(B), g(C), '#000', 1.4)
    s_ += sunpo(g(B), g(O), str(s), 17, BLU, 13)
    if mode != 2: s_ += rightmark(g(B), g(O), g(A), 9)
    if mode in (0, 1): s_ += sunpo(g(A), g(B), str(s), 17, BLU, 13)
    if mode == 2: s_ += line(g(C), g((c, 0)), RED, 2.2) + rightmark(g((c, 0)), g(C), g(B), 8, RED) + text((g((c, 0))[0], g(O)[1] + 11), 'H', 12, RED) + sunpo(g(O), g(C), str(s), 15, BLU, 13)
    if mode in (2, 3): s_ += angmark(g(O), g(B), g(C), 22, '#333', 1.3, label='45°', lsize=11, ldist=38)
    for p, n, dx, dy in ((O, 'O', -9, 4), (B, 'B', 9, 9), (A, 'A', 8, -6), (C, 'C', -9, -8)): s_ += text((g(p)[0] + dx, g(p)[1] + dy), n, 13)
    return g.svg(s_)


def fig_sec(r0, th, mode=0):
    g = G(-.7, 5.8, -.9, 5 * math.sin(rad(th)) + .8, 190, pad=5); C = (5 * math.cos(rad(th)), 5 * math.sin(rad(th))); O, B, Hh = (0, 0), (5, 0), (C[0], 0); r = 5 * g.k
    s = '' if mode == 0 else '<path d="M%.1f,%.1f A%.1f,%.1f 0 0 0 %.1f,%.1f Z" fill="#ffb3b3"/>' % (g(B) + (r, r) + g(C))
    if mode: s += '<path d="M%.1f,%.1f A%.1f,%.1f 0 0 0 %.1f,%.1f" fill="none" stroke="#000" stroke-width="1.8"/>' % (g(B) + (r, r) + g(C))
    s += poly([g(O), g(B), g(C)], 'none', '#000', 1.8) + angmark(g(O), g(B), g(C), 22, '#333', 1.3, label='%d°' % th, lsize=11, ldist=38) + sunpo(g(B), g(O), str(r0), 16, BLU, 13) + sunpo(g(O), g(C), str(r0), 14, BLU, 13)
    if mode == 2 or mode == 3: s += line(g(C), g(Hh), RED, 2.2) + rightmark(g(Hh), g(C), g(B), 7, RED)
    for p, n, dx, dy in ((O, 'O', -9, 4), (B, 'B', 9, 6), (C, 'C', 4, -9)): s += text((g(p)[0] + dx, g(p)[1] + dy), n, 13)
    return g.svg(s)


def y1(a, full=True):
    return X(('AB＝OB＝%d，∠B＝90° の直角二等辺三角形 OAB の' % a if full else '△OAB の') + '面積を求めなさい。', m(F(Fr(a * a, 2))), [S('底辺 OB、高さ AB', [(r'\dfrac{1}{2}\times%d\times%d=%s' % (a, a, F(Fr(a * a, 2))), '')])], 16, '' if True else '')


HT = {45: (2, r'1:\sqrt2', '直角二等辺三角形'), 60: (3, r'\sqrt3:2', '30°・60°・90° の三角形')}


def _tri(r0, th):
    h2 = Fr(r0 * r0, 2) if th == 45 else Fr(3 * r0 * r0, 4); ck(h2.denominator == 1); h = rt(int(h2)); A2 = Fr(r0 * r0, 4) * h2; ar = rt(int(A2)) if A2.denominator == 1 else None
    ck(ar and abs(.5 * r0 * r0 * math.sin(rad(th)) - math.sqrt(A2)) < 1e-9); return h, ar


def y2(r0, th=45, full=True):
    h, ar = _tri(r0, th)
    return X('OB＝OC＝%d，∠BOC＝%d° の △OBC の面積を求めなさい。' % (r0, th) if full else '△OBC の面積を求めなさい。', m(ar), [
        S('C から OB に垂線 CH をひく', [(r'\text{CH}:\text{OC}=%s' % HT[th][1], '△OCH は' + HT[th][2]), (r'\text{CH}=%s' % h, 'OC＝%d' % r0)], '' if full else '', fig_sec(r0, th, 2).replace('#ffb3b3', 'none') if full else fig_oab(r0, 2), 40),
        S('面積', [(r'\dfrac{1}{2}\times%d\times%s=%s' % (r0, h, ar), '底辺 OB、高さ CH')])], 28, fig_sec(r0, th) if full else '', 34)


def y3(r0, th=45, full=True):
    h, ar = _tri(r0, th); S_ = Fr(r0 * r0 * th, 360); ps = ('' if S_ == 1 else F(S_)) + r'\pi'
    return X('半径%d，中心角%d° のおうぎ形 OBC から △OBC をのぞいた，赤い部分の面積を求めなさい。' % (r0, th) if full else '斜線部分（赤い部分）の面積を求めなさい。', m('%s-%s' % (ps, ar)), [
        S('おうぎ形の面積', [(r'\pi\times%d^{2}\times\dfrac{%d}{360}=%s' % (r0, th, ps), '%d は 360 の %d分の1' % (th, 360 // th))], fig=fig_oab(r0, 3) if not full else '', fw=40), S('△OBC をひく', ([(r'\triangle\text{OBC}=%s' % ar, '⑵ と同じように求める')] if full else []) + [(r'%s-%s' % (ps, ar), 'π と √ はまとめられない')])], 30, fig_sec(r0, th, 1) if full else '', 34)


D5 = lambda: (NAME + '大問5', sheet(NAME + '大問5', '大問5', '本番 大問5 ⑴〜⑶ と同じ型', [
    K('⑴', '直角二等辺三角形の面積', '図形の面積', '直角をはさむ2辺が底辺と高さ', y1, 3, 8, (4, False), ['× 4×4＝16 → ○ 三角形なので半分にする']),
    K('⑵', '2辺が半径の三角形の面積', '三平方の定理・面積', 'C から OB に垂線をひく', y2, (6, 45), (6, 60), (4, 45, False), ['× OC を OA の半分と考える → ○ OC は半径で 4']),
    K('⑶', 'おうぎ形から三角形をひく', 'おうぎ形の面積', 'おうぎ形 − 三角形', y3, (6, 45), (6, 60), (4, 45, False), ['× △OAB からおうぎ形をひく → ○ それは弧の外側の面積']),
], '大問5 全3問。時間のめやす 12分', ('図のような，AB＝OB＝4，∠B＝90° の直角二等辺三角形 OAB があります。弧BC は点Oを中心とする円の一部で，点Cは辺OA上にあります。次の各問いに答えなさい。', fig_oab(4), 46)))


# ---------- 大問6 ----------
def fig_pm(a, b, h, mode=0):
    P3 = lambda x, y, z: (98 + 36 * x - 22 * y, 122 + 11 * y - 38 * z); f = HFig(264, 182)
    B, C, A, E, F_, Dd = P3(0, 0, 2), P3(4, 0, 2), P3(0, 3, 2), P3(0, 0, 0), P3(4, 0, 0), P3(0, 3, 0)
    mid = lambda u, v: ((u[0] + v[0]) / 2, (u[1] + v[1]) / 2); Pm, Qm = mid(Dd, F_), mid(E, F_)
    if mode == 1: f.poly([Dd, E, F_], 'none', 0, YEL)
    if mode == 2: f.poly([C, F_, Qm], 'none', 0, YEL)
    if mode == 3: f.poly([F_, Pm, Qm], 'none', 0, '#d6ecff'); f.poly([C, Pm, Qm], 'none', 0, '#ffd6d6')
    f.poly([A, B, C], '#111', 2)
    for u, v in ((A, Dd), (C, F_), (Dd, F_)): f.line(*u, *v, '#111', 2)
    for u, v in ((B, E), (Dd, E), (E, F_)): f.line(*u, *v, '#777', 1.3, '4 3')
    r = (RED, 2.4, None) if mode else ('#555', 1.3, '4 3'); f.line(*Pm, *Qm, *r)
    if mode in (0, 2, 3): f.line(*C, *Qm, *r)
    if mode in (0, 3): f.line(*C, *Pm, RED if mode else '#111', 2.4 if mode else 1.5)
    if mode == 0: f.add(sunpo(B, C, str(b), 12, '#333', 12) + sunpo(A, B, str(a), 12, '#333', 12) + sunpo(C, F_, str(h), 13, '#333', 12) + rightmark(B, A, C, 8))
    if mode == 1: f.add(sunpo(E, Dd, str(a), 12, BLU, 12) + rightmark(E, Dd, F_, 8))
    if mode in (2, 3): f.add(sunpo(C, F_, str(h), 14, BLU, 12) + sunpo(F_, Qm, F2(b), 13, BLU, 12) + rightmark(F_, C, Qm, 8, RED))
    f.dot(*Pm, r=3.4); f.dot(*Qm, r=3.4)
    for p, n, dx, dy in ((A, 'A', -10, 2), (B, 'B', -8, -8), (C, 'C', 9, -6), (Dd, 'D', -8, 12), (E, 'E', -10, -7), (F_, 'F', 10, 6), (Pm, 'P', 4, 14), (Qm, 'Q', -2, -9)): f.text(p[0] + dx, p[1] + dy, n, 13)
    return f.svg()


F2 = lambda b: str(b // 2)
Q6 = lambda a, b, h: 'AB＝%d，BC＝%d，BE＝%d，∠ABC＝90° の三角柱があります。辺DF，EF の中点をそれぞれ P，Q とします。' % (a, b, h)


def z1(a, b, h, full=True):
    return X((Q6(a, b, h) if full else '') + 'PQ の長さを求めなさい。', m(F(Fr(a, 2))), [S('△DEF で中点連結定理', [(r'\text{PQ}=\dfrac{1}{2}\text{DE}=\dfrac{1}{2}\times%d=%s' % (a, F(Fr(a, 2))), 'P、Q は中点。DE は AB と等しい')], fig=fig_pm(a, b, h, 1), fw=46)], 20, fig_pm(a, b, h) if full else '', 40)


def z2(a, b, h, full=True):
    q = b // 2; n = q * q + h * h; r = rt(n)
    return X((Q6(a, b, h) if full else '') + 'CQ の長さを求めなさい。', m(r), [S('直角三角形 CFQ を見つける', None, '<p>側面は長方形なので ∠CFQ＝90°。CF＝%d、FQ＝%d（EF の半分）。</p>' % (h, q), fig_pm(a, b, h, 2), 46),
        S('三平方の定理', [(r'\text{CQ}^{2}=%d^{2}+%d^{2}=%d' % (q, h, n), '底辺²＋高さ²＝斜辺²'), (r'\text{CQ}=%s' % (r if '\\' not in r else r'\sqrt{%d}=%s' % (n, r) if r != r'\sqrt{%d}' % n else r), '')])], 24, fig_pm(a, b, h) if full else '', 40)


def z3(a, b, h, full=True):
    q, p = b // 2, Fr(a, 2); n = q * q + h * h; r = rt(n); A1 = p * q / 2; V = A1 * h / 3; d2 = Fr(q * q * h * h, n)
    o = max(i for i in range(1, 60) if n % (i * i) == 0); z = n // (o * o); c = Fr(q * h, o * z); ck(c * c * z == d2)
    sq = '' if z == 1 else r'\sqrt{%d}' % z; ans = F(c) if z == 1 else (('%d' % c if c != 1 else '') + sq if c.denominator == 1 else r'\dfrac{%s%s}{%d}' % (c.numerator if c.numerator > 1 else '', sq, c.denominator))
    A2 = p * o / 2; a2 = (F(A2) if A2 != 1 else '') + sq if z > 1 else F(A2)
    if z > 1 and A2.denominator > 1: a2 = r'\dfrac{%s%s}{%d}' % (A2.numerator if A2.numerator > 1 else '', sq, A2.denominator)
    return X((Q6(a, b, h) if full else '') + '点Fから △CPQ にひいた垂線の長さを求めなさい。', m(ans), [
        S('底面 △FPQ、高さ CF で体積', [(r'\triangle\text{FPQ}=\dfrac{1}{2}\times%d\times%s=%s' % (q, F(p), F(A1)), 'FQ＝%d、PQ⊥FQ' % q), (r'\text{体積}=\dfrac{1}{3}\times%s\times%d=%s' % (F(A1), h, F(V)), 'CF＝%d' % h)], fig=fig_pm(a, b, h, 3), fw=44),
        S('△CPQ の面積（∠PQC＝90°）', [(r'\text{CQ}=%s' % r, '⑵ と同じ'), (r'\dfrac{1}{2}\times%s\times%s=%s' % (F(p), r, a2), 'PQ×CQ の半分')]),
        S('垂線を h として体積の式', [(r'\dfrac{1}{3}\times%s\times h=%s' % (a2, F(V)), '体積は同じ'), (r'h=%s' % ans, '分母に √ を残さない' if z > 1 else '')])], 40, fig_pm(a, b, h) if full else '', 40)


D6 = lambda: (NAME + '大問6', sheet(NAME + '大問6', '大問6', '本番 大問6 ⑴〜⑶ と同じ型', [
    K('⑴', '中点を結んだ線分', '中点連結定理', '底面の △DEF で考える', z1, (6, 4, 4), (5, 6, 3), (6, 8, 3, False), ['× EF の半分で 4 → ○ PQ と平行な辺は DE']),
    K('⑵', '側面の上の線分', '三平方の定理（空間）', '同じ面の直角三角形', z2, (6, 4, 4), (5, 6, 3), (6, 8, 3, False), ['× FQ を 8 にする → ○ Q は EF の中点なので 4']),
    K('⑶', '点から面にひいた垂線', '立体の体積と垂線', '体積を2通りに表す', z3, (6, 4, 4), (5, 6, 3), (6, 8, 3, False), [r'× 体積の \(\dfrac13\) を忘れる → ○ 角すいは「底面積×高さ」の3分の1']),
], '大問6 全3問。時間のめやす 15分', ('図のような，' + Q6(6, 8, 3) + '次の各問いに答えなさい。', fig_pm(6, 8, 3), 54)))

D = {1: D1, 2: D2, 3: D3, 4: D4, 5: D5, 6: D6}
TITLES = {1: '小問集合（計算・2次方程式・最小公倍数・変域・折り返しの角・円周角）', 2: '7進法（数の表し方・曜日）', 3: '正方形の頂点を動く点と確率', 4: '放物線と直線・三角形の面積（面積の比）', 5: '直角二等辺三角形とおうぎ形', 6: '三角柱と垂線の長さ（体積を2通りに表す）'}
