# -*- coding: utf-8 -*-
"""本庄東 2024年度 推薦第1回 数学 類題プリント（大問1〜6）"""
from hc import *   # noqa
from itertools import product
from h2026_1 import rt
from h2026_2 import sgn, ja
NAME = '本庄東 2024 推薦第1回 数学 類題プリント　'
rad = math.radians
co = lambda a, v: ('' if a == 1 else '-' if a == -1 else str(a)) + v


# ---------- 大問1 ----------
def t1(a, n, d, p, q):
    v = Fr(n, d) / Fr(p, q) ** 2; ck(v.denominator == 1); v = int(v); g = lambda x, y: r'\dfrac{%d}{%d}' % (x, y)
    return X(r'\((-%d)^{2}-%d^{2}-\left(-%s\right)\div\left(%s\right)^{2}\) を計算しなさい。' % (a, a, g(n, d), g(p, q)), str(v), [
        S('累乗を計算する', [(r'(-%d)^{2}=%d,\quad %d^{2}=%d' % (a, a * a, a, a * a), ''), (r'\left(%s\right)^{2}=%s' % (g(p, q), g(p * p, q * q)), '分子も分母も2乗')]),
        S('わり算を逆数のかけ算にする', [(r'\left(-%s\right)\times%s=-%d' % (g(n, d), g(q * q, p * p), v), '約分する')]), S('たし算・ひき算', [(r'%d-%d-(-%d)=%d' % (a * a, a * a, v, v), '−(−%d)＝＋%d' % (v, v))])], 28)


def t2(a, b, m1, c, d, m2):
    """(ax+by)/m1 − (cx+dy)/m2"""
    L = math.lcm(m1, m2); p, q = L // m1, L // m2; x, y = a * p - c * q, b * p - d * q; ck(math.gcd(math.gcd(x, y), L) == 1); e = lambda u, v: co(u, 'x') + sgn(v, 'y')
    return X(r'\(\dfrac{%s}{%d}-\dfrac{%s}{%d}\) を計算しなさい。' % (e(a, b), m1, e(c, d), m2), m(r'\dfrac{%s}{%d}' % (e(x, y), L)), [
        S('分母を %d にそろえる' % L, [(r'\dfrac{%d(%s)-%d(%s)}{%d}' % (p, e(a, b), q, e(c, d), L), '分子に ( ) をつける')]),
        S('( ) をはずしてまとめる', [(r'=\dfrac{%s%s%s}{%d}' % (e(a * p, b * p), sgn(-c * q, 'x'), sgn(-d * q, 'y'), L), '−%d×(%s) は符号に注意' % (q, ('−' if d < 0 else '') + ('%dy' % abs(d) if abs(d) > 1 else 'y'))), (r'=\dfrac{%s}{%d}' % (e(x, y), L), '')])], 28)


def t3(r, k, a, b, c):
    """k√a − √b ＋ √c"""
    f = lambda n: math.isqrt(n // r); x, y, z = f(a), f(b), f(c); ck(all(u * u * r == n for u, n in ((x, a), (y, b), (z, c)))); s = k * x - y + z
    g = lambda u, w: '%d\\sqrt{%d}' % (u, w)
    return X(r'\(%d\sqrt{%d}-\sqrt{%d}+\sqrt{%d}\) を計算しなさい。' % (k, a, b, c), m(g(s, r)), [
        S('それぞれ ○√%d の形にする' % r, [(r'%d\sqrt{%d}=%d\times%s=%s' % (k, a, k, g(x, r), g(k * x, r)), ''), (r'\sqrt{%d}=\sqrt{%d\times%d}=%s' % (b, y * y, r, g(y, r)), ''), (r'\sqrt{%d}=\sqrt{%d\times%d}=%s' % (c, z * z, r, g(z, r)), '')]),
        S('√ の外の数をまとめる', [('%s-%s+%s=%s' % (g(k * x, r), g(y, r), g(z, r), g(s, r)), '%d−%d＋%d＝%d' % (k * x, y, z, s))])], 26)


def t4(a, c, d, e, f):
    """ax−y＝c，dx+ey＝f"""
    x = Fr(c * e + f, a * e + d); y = a * x - c; ck(x.denominator == 1 and d * x + e * y == f); x, y = int(x), int(y)
    return X(r'連立方程式 \(\begin{cases}%dx-y=%d\\%dx+%dy=%d\end{cases}\) を解きなさい。' % (a, c, d, e, f), m('x=%d,\\ y=%d' % (x, y)), [
        S('上の式を %d倍して y をそろえる' % e, [(r'%dx-%dy=%d\ \cdots\text{①}' % (a * e, e, c * e), '上の式×%d' % e), (r'%dx+%dy=%d\ \cdots\text{②}' % (d, e, f), '')]),
        S('①＋② で y を消す', [(r'%dx=%d\ \to\ x=%d' % (a * e + d, c * e + f, x), ''), (r'%d\times%d-y=%d\ \to\ y=%d' % (a, x, c, y), '上の式に x＝%d' % x)])], 32)


def t5(p, q):
    """x²+px＝q"""
    r = math.isqrt(p * p + 4 * q); ck(r * r == p * p + 4 * q); a, b = (-p - r) // 2, (-p + r) // 2; u, v = -a, -b
    return X(r'方程式 \(x^{2}%s=%d\) を解きなさい。' % (sgn(p, 'x'), q), m('x=%d,\\ %d' % (a, b)), [S('%d を左へ移して因数分解する' % q, [(r'x^{2}%s-%d=0' % (sgn(p, 'x'), q), '右辺を 0 にする'), (r'(x%s)(x%s)=0' % (sgn(u), sgn(v)), 'かけて −%d、たして %s' % (q, ja(p) if p < 0 else '＋%d' % p)), (r'x=%d,\ %d' % (a, b), '')])], 24)


def t6(l, r):
    f = max(-l, r); M = f * f; a = Fr(M, r - l); b = -l * a; ck(a * r + b == M and l < 0 < r)
    pl = Plane(205, 185, l - 1.3, r + 1.3, -M * .16, M * 1.36, pad=10, ticks=False); e = math.sqrt(M * 1.12); pl.curve(lambda x: x * x, max(-e, l - 1.1), min(e, r + 1.1), '#999', 1.4); pl.curve(lambda x: x * x, l, r, BLU, 3)
    pl.seg((l, 0), (r, M), RED, 3); pl.seg((l, M), (r, M), '#555', 1, '4 3'); pl.seg((l, 0), (l, M), '#555', 1, '4 3'); pl.seg((r, 0), (r, M), '#555', 1, '4 3')
    for p, c in (((l if -l == f else r, M), BLU), ((0, 0), BLU), ((l, 0), RED), ((r, M), RED)): pl.pt(p, '', c=c)
    pl.lab((l, 0), ja(l), dy=13, size=12); pl.lab((r, 0), str(r), dy=13, size=12); pl.lab((0, M), str(M), dx=11, dy=-8, size=12)
    return X(r'\(x\) の変域が \(%d\leqq x\leqq%d\) のとき，2つの関数 \(y=x^{2}\) と \(y=ax+b\)\((a>0)\)の \(y\) の変域が同じになります。\(a,\ b\) の値を求めなさい。' % (l, r), m(r'a=%s,\ b=%s' % (F(a), F(b))), [
        S('y＝x² の y の変域', None, '<p>変域に 0 が入る → 最小は <b>0</b>。0 から遠い x＝%s のとき最大 <b>%d</b>。</p>' % (ja(l if -l == f else r), M), pl.svg(), 46),
        S('直線も 0 から %d まで' % M, [(r'%s+b=0\ \cdots\text{①}' % co(l, 'a'), '右上がり。x＝%s のとき 0' % ja(l)), (r'%s+b=%d\ \cdots\text{②}' % (co(r, 'a'), M), 'x＝%d のとき %d' % (r, M)), (r'%da=%d\ \to\ a=%s' % (r - l, M, F(a)), '②−①'), (r'b=%s' % F(b), '①に入れる')])], 40)


def t7(n, k):
    P_ = list(product('○×', repeat=n)); ok = [z for z in P_ if z.count('○') == k]; p = Fr(len(ok), len(P_)); w = '%d枚とも裏' % n if k == 0 else '%d枚は表，%d枚は裏' % (k, n - k)
    R_ = lambda s, z: '<b style="color:#c00000">%s</b>' % s if z in ok else s
    return X('%d枚の硬貨を同時に投げるとき，%sとなる確率を求めなさい。' % (n, w), m(F(p)), [
        S('出方を全部書く（表○・裏×）', None, tbl(['硬貨'] + [str(i + 1) for i in range(len(P_))], [['ABC'[j]] + [R_(z[j], z) for z in P_] for j in range(n)], fs=9.5) + '<p>%sは、赤の <b>%d通り</b>。</p>' % (w, len(ok))),
        S('確率', [(r'\dfrac{%d}{%d}' % (len(ok), len(P_)) + ('=' + F(p) if p.denominator != len(P_) else ''), '全部で %s＝%d 通り' % ('×'.join(['2'] * n), len(P_)))])], 28)


def t8(*d):
    n = len(d); s = sorted(d); h = n // 2; lo, hi = s[:h], s[n - h:]; md = lambda a: Fr(a[(h - 1) // 2] + a[h // 2], 2); q1, q3 = md(lo), md(hi); g = lambda z: '%g' % z
    im = {(h - 1) // 2, h // 2}; im |= {n - h + i for i in im}; col = lambda i: '#d6ecff' if i < h else '#ffd6d6' if i >= n - h else YEL
    t = '<table style="border-collapse:collapse;margin:1mm 0;font-size:11pt"><tr>%s</tr></table>' % ''.join('<td style="border:1px solid #888;padding:.5mm 1.7mm;background:%s">%s</td>' % (col(i), '<b>%d</b>' % v if i in im else v) for i, v in enumerate(s))
    how = 'まん中の%d番目' % (h // 2 + 1) if h % 2 else 'まん中2つの平均'
    return X('%d人の数学のテスト（10点満点）の得点は，次のとおりです。<br>「%s」<br>四分位範囲を求めなさい。' % (n, '，'.join(map(str, d))), '%s 点' % g(q3 - q1), [
        S('小さい順にならべて半分に分ける', None, t + '<p>前半（青）%d人、後半（赤）%d人。%s</p>' % (h, h, 'まん中の1人（黄）は、どちらにも入れない。' if n % 2 else '')),
        S('四分位数を求めてひく', None, tbl(['', 'データ', how], [['前半', '，'.join(map(str, lo)), '第1四分位数 <b>%s</b>' % g(q1)], ['後半', '，'.join(map(str, hi)), '第3四分位数 <b>%s</b>' % g(q3)]], fs=10) + calc([(r'%s-%s=%s' % (g(q3), g(q1), g(q3 - q1)), '第3−第1')]))], 28)


def fig_trap(a, b, ex=False):
    k = 16 / b; w = a * k; x0 = (16 - w) * .45; g = G(-1.2, 17.2, -2.4, 10, 215, pad=6); A, B, C, D = (x0, 8), (0, 0), (16, 0), (x0 + w, 8); M = (x0 / 2, 4); N = ((16 + D[0]) / 2, 4); Pm = ((A[0] + 16) / 2, 4); s = ''
    if ex: s += poly([g(A), g(B), g(C)], '#d6ecff', 'none', 0) + poly([g(A), g(C), g(D)], YEL, 'none', 0)
    s += poly([g(A), g(B), g(C), g(D)], 'none', '#000', 1.8) + line(g(M), g(N), RED if ex else '#000', 2.2 if ex else 1.6)
    if ex: s += line(g(A), g(C), '#555', 1.4, '5 3') + text((g(Pm)[0] + 5, g(Pm)[1] - 9), 'P', 13, RED) + sunpo(g(Pm), g(M), '%g' % (b / 2), 13, BLU, 12) + sunpo(g(N), g(Pm), '%g' % (a / 2), 13, '#c07000', 12)
    s += sunpo(g(A), g(D), '%dcm' % a, 13, '#333', 12) + sunpo(g(C), g(B), '%dcm' % b, 15, '#333', 12)
    for p, n, dx, dy in ((A, 'A', -9, -4), (D, 'D', 9, -4), (B, 'B', -9, 6), (C, 'C', 9, 6), (M, 'M', -11, 2), (N, 'N', 11, 2)): s += text((g(p)[0] + dx, g(p)[1] + dy), n, 13)
    return g.svg(s)


def t9(a, b):
    v = Fr(a + b, 2)
    return X('図のような AD∥BC の台形ABCDがあり，AD＝%d cm，BC＝%d cm です。辺AB，CDの中点をそれぞれM，Nとするとき，線分MNの長さを求めなさい。' % (a, b), '%g cm' % v, [
        S('対角線AC で2つの三角形に分ける', [(r'\text{MP}=\dfrac{1}{2}\times%d=%g' % (b, b / 2), '△ABC（青）で中点連結定理'), (r'\text{PN}=\dfrac{1}{2}\times%d=%g' % (a, a / 2), '△ACD（黄）で中点連結定理')], fig=fig_trap(a, b, True), fw=46), S('たす', [(r'\text{MN}=%g+%g=%g' % (b / 2, a / 2, v), 'MP＋PN')])], 28, fig_trap(a, b), 42)


def stair(hs, w):
    p = [(0, 0), (len(hs) * w, 0)]
    for i in range(len(hs) - 1, -1, -1): p += [((i + 1) * w, hs[i]), (i * w, hs[i])]
    return p


def fig_proj(hs, w, d):
    n = len(hs); W, H_ = n * w, hs[-1]; u = 102 / W; x0, yb = 44, 26 + H_ * u; y1 = yb + 40; f = HFig(196, y1 + d * u + 36)
    f.poly([(x0 + x * u, yb - y * u) for x, y in stair(hs, w)], '#111', 2, 'none'); f.line(8, yb + 20, 188, yb + 20, '#555', 1.2)
    f.poly([(x0, y1), (x0 + W * u, y1), (x0 + W * u, y1 + d * u), (x0, y1 + d * u)], '#111', 2, 'none')
    for k in range(1, n): f.line(x0 + k * w * u, y1, x0 + k * w * u, y1 + d * u, '#111', 1.6)
    for k in range(n + 1): f.line(x0 + k * w * u, yb, x0 + k * w * u, y1, '#777', 1, '3 3')
    f.add(sunpo((x0 + W * u, yb), (x0 + W * u, yb - H_ * u), '%dcm' % H_, -15, '#333', 11) + sunpo((x0 + W * u, y1 + d * u), (x0 + W * u, y1), '%dcm' % d, -15, '#333', 11))
    for i in range(n - 1): f.add(sunpo((x0 + i * w * u, yb - (hs[i - 1] if i else 0) * u), (x0 + i * w * u, yb - hs[i] * u), '%dcm' % (hs[i] - (hs[i - 1] if i else 0)), 13, '#333', 10.5))
    for i in range(n): f.add(sunpo((x0 + (i + 1) * w * u, y1 + d * u), (x0 + i * w * u, y1 + d * u), '%dcm' % w, 11, '#333', 10.5))
    f.text(20, 12, '立面図', 11, '#555'); f.text(20, y1 + 6, '平面図', 11, '#555')
    return f.svg()


def fig_solid(hs, w, d):
    n = len(hs); W, H_ = n * w, hs[-1]; u = min(118 / W, 100 / H_); dx, dy = d * u * .5, -d * u * .36; f = HFig(W * u + dx + 56, H_ * u - dy + 40); x0, yb = 20, H_ * u - dy + 14
    Q_ = lambda x, y, b=False: (x0 + x * u + (dx if b else 0), yb - y * u + (dy if b else 0)); f.poly([Q_(*p) for p in stair(hs, w)], '#111', 2, '#d6ecff')
    for i, h_ in enumerate(hs): f.poly([Q_(i * w, h_), Q_((i + 1) * w, h_), Q_((i + 1) * w, h_, True), Q_(i * w, h_, True)], '#111', 1.8, YEL)
    f.poly([Q_(W, 0), Q_(W, 0, True), Q_(W, H_, True), Q_(W, H_)], '#111', 1.8, '#ffd6d6')
    f.add(sunpo(Q_(W, 0), Q_(0, 0), str(W), 12, '#333', 12) + sunpo(Q_(W, 0, True), Q_(W, 0), str(d), 13, '#333', 12) + sunpo(Q_(W, H_, True), Q_(W, 0, True), str(H_), 13, '#333', 12))
    return f.svg()


def t10(hs, w, d):
    n = len(hs); W, H_ = n * w, hs[-1]; f, t, s = w * sum(hs), W * d, H_ * d; ans = 2 * (f + t + s)
    area = 2 * f + t + W * d + H_ * d + sum((hs[i] - (hs[i - 1] if i else 0)) * d for i in range(n)); ck(area == ans)
    return X('図の投影図で表された立体の表面積を求めなさい。', '%d cm²' % ans, [
        S('立体の形をつかむ', None, '<p>%d段の階段の形。高さは左から %s、奥行きは %d。</p>' % (n, '・'.join(map(str, hs)), d), fig_solid(hs, w, d), 50),
        S('3方向から見た面積を2倍ずつ', None, tbl(['見る向き', '面積', '2枚分'], [['前・後ろ（階段）', '＋'.join('%d×%d' % (w, h_) for h_ in hs) + '＝%d' % f, 2 * f], ['上・下', '%d×%d＝%d' % (W, d, t), 2 * t], ['左・右', '%d×%d＝%d' % (H_, d, s), 2 * s]], fs=10) + calc([(r'%d+%d+%d=%d' % (2 * f, 2 * t, 2 * s, ans), '')]))], 36, fig_proj(hs, w, d), 38)


D1 = lambda: (NAME + '大問1', sheet(NAME + '大問1', '大問1', '本番 ⑴〜⑽ と同じ型', [
    K('⑴', '累乗と分数のわり算', '正負の数', '累乗 → わり算 → たし算・ひき算', t1, (3, 12, 25, 2, 5), (5, 9, 8, 3, 4), (4, 45, 49, 3, 7), [r'× \(4^{2}\) を \((-4)^{2}\) とまちがえて − にする → ○ どちらも 16。ひくと 0']),
    K('⑵', '分数の形の式のひき算', '式の計算', '通分して1つの分数に', t2, (5, -2, 3, 3, -1, 4), (5, 1, 2, 4, -3, 5), (5, -3, 4, 2, -7, 3), [r'× \(-4\times(-7y)=-28y\) → ○ \(+28y\)。うしろの項の符号も変わる']),
    K('⑶', '√ の計算', '平方根', '√ の中を小さくしてからまとめる', t3, (2, 3, 8, 50, 18), (3, 2, 27, 12, 48), (5, 4, 20, 45, 125), [r'× \(4\sqrt{20}=6\sqrt5\)（4＋2）→ ○ 4×2＝8 なので \(8\sqrt5\)']),
    K('⑷', '連立方程式', '連立方程式', '加減法（y をそろえる）', t4, (2, 8, 3, 2, 5), (5, 13, 2, 4, 14), (4, 10, 3, 5, -4), ['× 右辺を 5 倍し忘れる → ○ 両辺の全部の項にかける']),
    K('⑸', '右辺が 0 でない2次方程式', '2次方程式', '右辺を 0 にしてから因数分解', t5, (2, 15), (-4, 12), (5, 24), [r'× \(x(x+5)=24\) のまま解く → ○ 右辺を 0 にしてから因数分解']),
    K('⑹', '2つの関数の変域が同じ', '関数と変域', '変域のはしの点をくらべる', t6, (-2, 1), (-1, 3), (-4, 2), ['× y＝x² の変域を 4≦y≦16 とする → ○ x の変域に 0 が入るので最小は 0']),
    K('⑺', '硬貨を投げる確率', '確率', '硬貨を区別して全部書く', t7, (2, 1), (3, 0), (3, 1), ['× 「表3・表2・表1・表0」の4通りで 4分の1 → ○ 3枚を区別して8通り']),
    K('⑻', '四分位範囲', 'データの活用', '第3四分位数 − 第1四分位数', t8, (6, 3, 8, 5, 9, 4, 7), (2, 9, 5, 7, 4, 8, 6, 10), (3, 10, 6, 8, 2, 7, 9, 5, 3, 7, 10), ['× 最大−最小＝8 → ○ それは「範囲」']),
    K('⑼', '台形の中点を結ぶ線分', '中点連結定理', '対角線で2つの三角形に分ける', t9, (3, 11), (6, 12), (8, 20), ['× BC の半分の 10 だけ答える → ○ AD の半分もたす']),
    K('⑽', '投影図と表面積', '投影図・表面積', '3方向から見た形でまとめる', t10, ([2, 4], 3, 4), ([1, 2, 3], 2, 3), ([2, 3, 5], 3, 4), ['× 段のたての面を数え忘れる → ○ 左から見た長方形 5×4 にまとめて数える']),
], '大問1 全10問。時間のめやす 20分'))


# ---------- 大問2 ----------
DN = r'1 から \(n\) までの自然数をすべてかけた積を \(n!\) と表します。'


def u1(n, full=True):
    r = [('=' + r'\times'.join(map(str, range(1, n + 1))), '')]; v = 1; nt = []
    for i in range(2, n + 1): v *= i; nt.append(v)
    return X((DN if full else '') + r'\(%d!\) の値を求めなさい。' % n, str(v), [S('1 から %d まで順にかける' % n, [(r'%d!=%s' % (n, r'\times'.join(map(str, range(1, n + 1)))), ''), (r'2\to' + r'\to'.join(map(str, nt[1:])), '×3、×4…と順にかける')])], 22)


def u2(n, full=True):
    s = max(3, n - 4); f = math.factorial
    return X((DN if full else '') + r'\(x!=%d\) となる \(x\) の値を求めなさい。' % f(n), m('x=%d' % n), [S('続きをかけて表にする', None, tbl(['x', 'x! の値'], [['<b>%d</b>' % i if i == n else i, m(r'%d\times%d=%d' % (f(i - 1), i, f(i)))] for i in range(s, n + 1)], fs=10.5))], 26)


def u3(n, full=True):
    rows, tot, k, c = [], 0, 5, []
    while k <= n: q = n // k; rows.append(['%d の倍数' % k, '', '%d 個' % q]); c.append(q); tot += q; k *= 5
    rows = [[a, m(r'\dfrac{%d}{%d}' % (n, 5 ** (i + 1))) + (' → %d' % q if n % 5 ** (i + 1) else '＝%d' % q), '1個ずつ' if i == 0 else 'もう1個'] for i, ((a, _, _), q) in enumerate(zip(rows, c))]
    v = math.factorial(n); z = len(str(v)) - len(str(v).rstrip('0')); ck(z == tot)
    ex = '%s なので、5 をもう1個ずつもっている。' % ('25＝5×5' + ('、125＝5×5×5' if len(c) > 2 else ''))
    return X((DN if full else '') + r'\(%d!\) を計算したとき，末尾に 0 は連続して何個並びますか。' % n, '%d 個' % tot, [
        S('5 が何個ふくまれるか数える', None, '<p>10＝2×5。2 はたくさんあるので、<b>5 の個数</b>だけ 0 が並ぶ。</p>' + tbl(['', '個数', '5 の数え方'], rows, fs=10) + ('<p>%s</p>' % ex if len(c) > 1 else '<p>25 以上の数はないので、5 を2個もつ数はない。</p>')),
        S('合計する', [('%s=%d' % ('+'.join(map(str, c)), tot), '')] if len(c) > 1 else [(r'%d' % tot, '5 が%d個 → 0 も%d個' % (tot, tot))])], 36)


D2 = lambda: (NAME + '大問2', sheet(NAME + '大問2', '大問2', '本番 ⑴〜⑶ と同じ型', [
    K('⑴', 'n! の値', '数の計算', '1 から順にかける', u1, 4, 6, (7, False), ['× 7×7＝49 → ○ 1 から 7 まで全部かける']),
    K('⑵', 'x! の値から x を求める', '数の計算', '続きをかけていく', u2, 5, 7, (9, False), ['× わり算の順番をまちがえる → ○ 1!、2!、3!…と続きを作れば確実']),
    K('⑶', '末尾の 0 の個数', '数の性質', '5 の個数を数える', u3, 20, 50, (150, False), ['× 30＋6＝36 → ○ 125＝5×5×5 は 5 を3個もつ。もう1個たす']),
], '大問2 全3問。時間のめやす 10分', (DN + '例えば，3!＝1×2×3＝6 です。次の各問いに答えなさい。', '', 0)))


# ---------- 大問3 ----------
QC = lambda n: '1 から %d までの数字を1つずつ書いた%d枚のカードから，同時に2枚を取り出し，大きい数字を十の位，小さい数字を一の位として2けたの整数をつくります。' % (n, n)
NS = lambda n: [(a, b) for a in range(2, n + 1) for b in range(1, a)]


def ntb(n, ok=None):
    f = lambda a, b: '' if b >= a else '<b style="color:#c00000;background:#fff6b3">%d%d</b>' % (a, b) if ok and ok(a, b) else '%d%d' % (a, b)
    return tbl(['十＼一'] + list(range(1, n)), [['<b>%d</b>' % a] + [f(a, b) for b in range(1, n)] for a in range(2, n + 1)], fs=10)


def pf(k, t): p = Fr(k, t); return m(F(p)), r'\dfrac{%d}{%d}' % (k, t) + ('=' + F(p) if p.denominator != t else '')


def v1(n, full=True):
    c = len(NS(n)); return X((QC(n) if full else '') + '整数は何種類できますか。', '%d 種類' % c, [S('表に書き出して数える', [('%s=%d' % ('+'.join(map(str, range(1, n))), c), '上の段から順に数える')], ntb(n))], 28)


def v2(n, full=True):
    ok = lambda a, b: (10 * a + b) % 3 == 0; z = [10 * a + b for a, b in NS(n) if ok(a, b)]; t = len(NS(n)); a, r = pf(len(z), t)
    return X((QC(n) if full else '') + '整数が3の倍数になる確率を求めなさい。', a, [S('3の倍数に色をつける', None, '<p>位の数の和が3の倍数 → その数も3の倍数。</p>' + ntb(n, ok)), S('確率', [(r, '%s の%d個' % ('・'.join(map(str, z)), len(z)))])], 30)


def v3(n, full=True):
    N_ = NS(n); t = len(N_); rows, tot = [], 0
    for b in range(1, n):
        al = [10 * a + b for a, c in N_ if c == b]; ok = [z for z in al if z % b == 0]; tot += len(ok); rows.append([b, '・'.join('<b style="color:#c00000">%d</b>' % z if z in ok else str(z) for z in al), len(ok)])
    a, r = pf(tot, t)
    return X((QC(n) if full else '') + '整数が，その一の位の数でわりきれる確率を求めなさい。', a, [S('一の位ごとに調べる', None, tbl(['一の位', '整数（赤＝わりきれる）', '個数'], rows, fs=10)), S('確率', [('+'.join(str(x[2]) for x in rows) + '=%d' % tot, ''), (r, '全部で%d種類' % t)])], 38)


D3 = lambda: (NAME + '大問3', sheet(NAME + '大問3', '大問3', '本番 ⑴〜⑶ と同じ型', [
    K('⑴', '2けたの整数の数', '場合の数', '大きい数が十の位', v1, 4, 5, (7, False), ['× 7×6＝42 → ○ 並べ方は大きい順に決まっているので半分']),
    K('⑵', '3の倍数になる確率', '確率', '3の倍数は位の数の和で見分ける', v2, 4, 5, (7, False), ['× 一の位が 3・6 の数だけ数える → ○ 位の数の和で見分ける']),
    K('⑶', '一の位の数でわりきれる確率', '確率', '一の位ごとに調べる', v3, 4, 5, (7, False), ['× 一の位が 1 の数を忘れる → ○ 1 ではどんな整数もわりきれる']),
], '大問3 全3問。時間のめやす 15分', (QC(7) + '次の各問いに答えなさい。', '', 0)))


# ---------- 大問4 ----------
def fig_p(a, p, q, r, mode=0, P_=None):
    """0＝問題（A・B・C）、2＝等積、3＝最短"""
    a = float(a); A, B, C = (p, a * p * p), (q, a * q * q), (-r, a * r * r); top = max(B[1], P_ or 0) * 1.17; wd = q + r; lf = -r - wd * .2 if r else -p * 1.7
    pl = Plane(200, 220, lf, q + wd * .2, -top * .1, top, pad=10, ticks=False); lim = math.sqrt(top * .98 / a)
    if mode == 2: pl.poly([(pl.X(z[0]), pl.Y(z[1])) for z in (A, B, C)], 'none', 0, '#d6ecff'); pl.poly([(pl.X(z[0]), pl.Y(z[1])) for z in (A, B, (0, P_))], 'none', 0, YEL)
    pl.curve(lambda x: a * x * x, max(-lim, lf * .95), min(lim, q + wd * .18)); s = a * (p + q)
    if mode == 2:
        pl.seg(A, B, RED, 2.2); x2 = min(.22 * wd, (top - P_) / s); pl.seg((-r - .12 * wd, C[1] - s * .12 * wd), (x2, P_ + s * x2), RED, 2.2, '6 3')
        for u, v in ((A, C), (B, C), (A, (0, P_)), (B, (0, P_))): pl.seg(u, v, '#111', 1.3)
    if mode == 3:
        A2 = (-p, A[1]); pl.seg(A2, B, RED, 2.2); pl.seg(A, (0, P_), BLU, 2, '5 3'); pl.seg(A2, A, '#777', 1, '3 3'); pl.pt(A2, 'A′', dx=-12, dy=-6, c=RED, size=13)
    if mode: pl.pt((0, P_), 'P', dx=-11, dy=-6, c=RED, size=13)
    if mode == 0:
        for x in (p, q) + ((-r,) if r else ()): pl.seg((x, 0), (x, a * x * x), '#777', 1, '3 3'); pl.lab((x, 0), ja(x), dy=12, size=12)
    pl.pt(A, 'A', dx=11, dy=7 if mode != 3 else -5, size=13); pl.pt(B, 'B', dx=11, dy=3, size=13)
    if mode != 3 and r: pl.pt(C, 'C', dx=-11, dy=0, size=13)
    return pl.svg()


kx = lambda k: ('' if Fr(k) == 1 else F(k)) + 'x^{2}'
XS = lambda p, q, r=None: r'3点A，B，Cがあり，\(x\) 座標はそれぞれ %d，%d，\(%d\) です。' % (p, q, -r) if r else r'2点A，Bがあり，\(x\) 座標はそれぞれ %d，%d です。' % (p, q)
Q4 = lambda p, q, r: r'関数 \(y=ax^{2}\)\((a>0)\)のグラフ上に' + XS(p, q, r) + r'点Pは \(y\) 軸上の，\(y\) 座標が正の点です。'


def w1(k, x, full=True):
    k = Fr(k); y = k * x * x; n = r'(%d)' % x if x < 0 else str(x)
    return X((r'関数 \(y=ax^{2}\) のグラフ上に，\(x\) 座標が \(%d\) の点Aがあります。' % x if full else '') + r'\(a=%s\) のとき，点Aの座標を求めなさい。' % F(k), m('(%d,\\ %s)' % (x, F(y))), [S('x＝%s を入れる' % ja(x), [(r'y=%s%s^{2}=%s' % ('' if k == 1 else F(k) + r'\times', n, F(y)), '')])], 20)


def w2(k, p, q, r, full=True):
    k = Fr(k); s = k * (p + q); yA, yB, yC = k * p * p, k * q * q, k * r * r; b = yC + s * r; ck(all(z.denominator == 1 for z in (s, yA, yB, yC)))
    ar = lambda P3: abs((q - p) * (P3[1] - yA) - (P3[0] - p) * (yB - yA)); ck(ar((-r, yC)) == ar((0, b)) and 2 * (yA - s * p) - b < 0)
    return X((r'関数 \(y=%s\) のグラフ上に' % kx(k) + XS(p, q, r) if full else r'\(a=%s\) のとき，' % F(k)) + r'\(y\) 軸上の \(y\) 座標が正の点Pについて，△ABC と △ABP の面積が等しくなるとき，点Pの \(y\) 座標を求めなさい。', F(b), [
        S('座標と AB の傾き', [(r'\text{A}(%d,%s)\ \ \text{B}(%d,%s)\ \ \text{C}(-%d,%s)' % (p, F(yA), q, F(yB), r, F(yC)), ''), (r'\dfrac{%s-%s}{%d-%d}=%s' % (F(yB), F(yA), q, p, F(s)), 'AB の傾き')], fig=fig_p(k, p, q, r, 2, float(b)), fw=44),
        S('C を通り AB に平行な直線の切片', None, '<p>底辺 AB が同じなので、AB に平行な直線の上なら高さも同じ。</p>' + calc([(r'%s=%s\times(-%d)+b' % (F(yC), F(s), r), 'y＝%sx＋b に C を入れる' % F(s)), (r'b=%s' % F(b), 'P の y 座標')]))], 40, fig_p(k, p, q, r) if full else '', 38)


def w3(p, q, y, full=True):
    a = Fr(y, p * q); ck(a * p * p + a * (q - p) * p == y)
    return X((r'関数 \(y=ax^{2}\)\((a>0)\)のグラフ上に' + XS(p, q) if full else '') + r'\(y\) 軸上の点Pについて，AP＋BP がもっとも短くなるとき，Pの \(y\) 座標は %d でした。\(a\) の値を求めなさい。' % y, m('a=' + F(a)), [
        S('y 軸で折り返した点 A′ をとる', None, '<p>AP＝A′P なので、A′・P・B が一直線のとき最短。</p><p>A′(−%d, %s)、B(%d, %s)</p>' % (p, m(co(p * p, 'a')), q, m(co(q * q, 'a'))), fig_p(a, p, q, 0, 3, y), 44),
        S('直線 A′B の切片を a で表す', [(r'\dfrac{%s-%s}{%d-(-%d)}=%s' % (co(q * q, 'a'), co(p * p, 'a'), q, p, co(q - p, 'a')), '傾き'), (r'%s+%s=%s' % (co(p * p, 'a'), (co(q - p, 'a') + (r'\times%d' % p if p > 1 else '')), co(p * q, 'a')), 'A′ から右へ %d 進むと切片' % p), (r'%s=%d\ \to\ a=%s' % (co(p * q, 'a'), y, F(a)), 'P の y 座標')])], 40, fig_p(a, p, q, 0) if full else '', 36)


D4 = lambda: (NAME + '大問4', sheet(NAME + '大問4', '大問4', '本番 ⑴〜⑶ と同じ型', [
    K('⑴', 'グラフ上の点の座標', '関数 y＝ax²', '式に x 座標を入れる', w1, (2, 3), (Fr(1, 2), -4), (3, 1, False), [r'× \((3\times1)^{2}=9\) → ○ 2乗するのは x だけ']),
    K('⑵', '面積が等しくなる点', '関数と面積', '底辺が同じ → 平行線（等積変形）', w2, (1, 1, 3, 2), (Fr(1, 2), 2, 4, 2), (1, 1, 4, 2, False), ['× AB の切片を答える → ○ C を通る平行線の切片']),
    K('⑶', '折れ線が最短になるとき', '最短の長さ', 'y 軸で折り返した点をとる', w3, (1, 3, 2), (2, 4, 6), (1, 4, 6, False), ['× A と B をそのまま結ぶ → ○ y 軸で折り返した A′ と B を結ぶ']),
], '大問4 全3問。時間のめやす 15分', (Q4(1, 4, 2) + '次の各問いに答えなさい。', fig_p(1, 1, 4, 2), 42)))


# ---------- 大問5 ----------
def fig_c(e, c, mode=0):
    """∠A＝60°、AE＝e、AB＝2e、AC＝c（BC が直径の円）"""
    r3 = math.sqrt(3); A0, B0, C0 = (0, 0), (e, e * r3), (c, 0)          # まず A を原点に → BC を水平に
    L = math.hypot(C0[0] - B0[0], C0[1] - B0[1]); ux, uy = (C0[0] - B0[0]) / L, (C0[1] - B0[1]) / L; tr = lambda p: (((p[0] - B0[0]) * ux + (p[1] - B0[1]) * uy) / L * 5.3, -(-(p[0] - B0[0]) * uy + (p[1] - B0[1]) * ux) / L * 5.3)
    D0 = (c / 4, c / 4 * r3); E0 = (e, 0); t = (D0[0] - e) / (D0[0] - c); F0 = (e, D0[1] + (0 - D0[1]) * ((e - D0[0]) / (c - D0[0])))
    A, B, C, D, E_, F_ = map(tr, (A0, B0, C0, D0, E0, F0)); O = (2.65, 0); g = G(-.9, 6.2, -2.95, A[1] + .7, 210, pad=6); r = g(C)[0] - g(O)[0]; s = ''
    if mode == 1: s += poly([g(A), g(B), g(E_)], YEL, 'none', 0)
    if mode == 2: s += poly([g(A), g(D), g(C)], '#d6ecff', 'none', 0)
    if mode == 3: s += poly([g(B), g(C), g(F_)], '#ffd6d6', 'none', 0) + poly([g(B), g(D), g(F_)], YEL, 'none', 0)
    s += circle(g(O), r, '#000', 1.6) + poly([g(A), g(B), g(C)], 'none', '#000', 1.8) + line(g(C), g(D), '#000', 1.4) + line(g(B), g(E_), '#000', 1.4)
    if mode == 1: s += rightmark(g(E_), g(B), g(C), 8, RED) + sunpo(g(B), g(A), str(2 * e), 14, BLU, 12) + sunpo(g(A), g(E_), str(e), 14, BLU, 12)
    if mode == 2: s += rightmark(g(D), g(C), g(A), 8, RED) + sunpo(g(A), g(C), str(c), 14, BLU, 12) + angmark(g(A), g(B), g(E_), 16, RED, 1.5, label='60°', lsize=11, lcolor=RED, ldist=30)
    if mode == 3: s += rightmark(g(D), g(C), g(B), 7, RED) + sunpo(g(B), g(D), '%g' % (2 * e - c / 2), 13, BLU, 12)
    if mode == 0: s += sunpo(g(B), g(A), '%dcm' % (2 * e), 14, BLU, 11.5) + sunpo(g(A), g(E_), '%dcm' % e, 14, BLU, 11.5) + sunpo(g(E_), g(C), '%dcm' % (c - e), 14, BLU, 11.5)
    for p, n, dx, dy in ((A, 'A', 0, -9), (B, 'B', -10, 6), (C, 'C', 10, 6), (D, 'D', 10, -5) if mode in (0, 1, 3) else (D, 'D', -10, -3), (E_, 'E', 3, -10) if mode == 3 else (E_, 'E', 11, 4) if mode == 1 else (E_, 'E', -2, 13), (F_, 'F', 3, 13)): s += text((g(p)[0] + dx, g(p)[1] + dy), n, 13)
    return g.svg(s)


Q5 = lambda e, c: '△ABCと，辺BCを直径とする円があり，円と辺AB，ACの交点をそれぞれD，E，線分CDとBEの交点をFとします。AE＝%d cm，AB＝%d cm，CE＝%d cm です。' % (e, 2 * e, c - e)


def tr3(x):
    """x√3 を LaTeX に"""
    x = Fr(x); n = '' if x.numerator == 1 else str(x.numerator)
    return r'%s\sqrt{3}' % n if x.denominator == 1 else r'\dfrac{%s\sqrt{3}}{%d}' % (n, x.denominator)


def y1(e, c, full=True):
    b2 = 3 * e * e; ck(4 * e * e - e * e == b2)
    return X((Q5(e, c) if full else '') + '線分BEの長さを求めなさい。', m(tr3(e)) + ' cm', [
        S('∠AEB＝90° を見つける', None, '<p>BC は直径 → ∠BEC＝90°。だから ∠AEB も 90°。</p>', fig_c(e, c, 1), 44),
        S('三平方の定理', [(r'%d^{2}+\text{BE}^{2}=%d^{2}' % (e, 2 * e), '底辺²＋高さ²＝斜辺²'), (r'\text{BE}^{2}=%d-%d=%d' % (4 * e * e, e * e, b2), ''), (r'\text{BE}=\sqrt{%d}=%s' % (b2, tr3(e)), '')])], 30, fig_c(e, c) if full else '', 38)


def y2(e, c, full=True):
    return X((Q5(e, c) if full else '') + '線分CDの長さを求めなさい。', m(tr3(Fr(c, 2))) + ' cm', [
        S('∠A＝60° を見つける', None, '<p>△ABE は AE：AB＝%d：%d＝1：2 の直角三角形 → <b>∠A＝60°</b>。</p>' % (e, 2 * e)),
        S('△ACD も 1：2：√3 の三角形', [(r'\text{AC}=%d+%d=%d' % (e, c - e, c), '斜辺'), (r'\text{CD}=%d\times\dfrac{\sqrt{3}}{2}=%s' % (c, tr3(Fr(c, 2))), 'AC：CD＝2：√3')], '<p>BC は直径 → ∠CDB＝90° → ∠ADC＝90°。</p>', fig_c(e, c, 2), 44)], 34, fig_c(e, c) if full else '', 38)


def y3(e, c, full=True):
    AD = Fr(c, 2); BD = 2 * e - AD; DF = BD / 3; CD = Fr(c, 2); CF = CD - DF; ar = CF * BD / 2; ck(BD > 0 and BD.denominator == 1); BD = int(BD)
    ck(abs(float(ar) - (c * math.sqrt(3) / 2 - BD / math.sqrt(3)) * BD / 2 / math.sqrt(3)) < 1e-9)
    n3 = DF.denominator
    return X((Q5(e, c) if full else '') + '△BCFの面積を求めなさい。', m(tr3(ar)) + ' cm²', [
        S('BD と DF を求める', [(r'\text{AD}=\dfrac{%d}{2}=%s' % (c, F(AD)), 'AC の半分（1：2：√3）'), (r'\text{BD}=%d-%s=%d' % (2 * e, F(AD), BD), 'AB−AD'), (r'\text{DF}=\dfrac{%d}{\sqrt{3}}=%s' % (BD, tr3(DF)), '△BDF は ∠B＝30° の直角三角形')], '', fig_c(e, c, 3), 44),
        S('CF を底辺、BD を高さにする', [(r'\text{CF}=%s-%s=%s' % (tr3(CD), tr3(DF), tr3(CF)), 'CD−DF'), (r'\dfrac{1}{2}\times%s\times%d=%s' % (tr3(CF), BD, tr3(ar)), '½×底辺×高さ')])], 42, fig_c(e, c) if full else '', 38)


D5 = lambda: (NAME + '大問5', sheet(NAME + '大問5', '大問5', '本番 ⑴〜⑶ と同じ型', [
    K('⑴', '直径と直角 → 三平方の定理', '円周角・三平方の定理', '直径 → 90°', y1, (4, 10), (5, 12), (3, 8, False), ['× BE を斜辺にする → ○ 斜辺は直角の向かいの AB']),
    K('⑵', '1：2：√3 の三角形を使う', '特別な直角三角形', '∠A＝60° を使う', y2, (4, 10), (5, 12), (3, 8, False), ['× 斜辺を CE の 5 とする → ○ 斜辺は AC 全体で 3＋5＝8']),
    K('⑶', '円の中の三角形の面積', '三角形の面積', '底辺 CF、高さ BD', y3, (4, 10), (5, 12), (3, 8, False), ['× BC を底辺にして高さが出せない → ○ ∠BDC＝90° なので CF を底辺、BD を高さに']),
], '大問5 全3問。時間のめやす 18分', (Q5(3, 8) + '次の各問いに答えなさい。', fig_c(3, 8), 42)))


# ---------- 大問6 ----------
V6 = {'A': (122, 16), 'F': (122, 206), 'B': (18, 116), 'C': (150, 134), 'D': (228, 104), 'E': (96, 88)}
HID = ('AE', 'BE', 'ED', 'FE'); ALL = ('AB', 'AC', 'AD', 'AE', 'FB', 'FC', 'FD', 'FE', 'BC', 'CD', 'ED', 'BE'); OPP = dict(zip('AFBDCE', 'FADBEC'))


def fig_oct(mode=0, s=None, e0=None, par=None):
    f = HFig(246, 222); v = V6
    if mode == 2: f.poly([v[k] for k in 'BCDE'], 'none', 0, YEL)
    if mode == 3: f.poly([v['A'], v['B'], v['C']], 'none', 0, '#d6ecff'); f.poly([v['A'], v['C'], v['D']], 'none', 0, YEL)
    for e in ALL:
        p, q = v[e[0]], v[e[1]]; hid = e in HID
        if mode == 1 and e == e0: f.line(*p, *q, BLU, 3.6, '6 3' if hid else None)
        elif mode == 1 and e != par and not set(e) & set(e0): f.line(*p, *q, RED, 3, '6 3' if hid else None)
        else: f.line(*p, *q, '#777' if hid else '#111', 1.3 if hid else 2, '4 3' if hid else None)
    if mode == 2:
        O = ((v['B'][0] + v['D'][0]) / 2, (v['B'][1] + v['D'][1]) / 2); f.line(*v['B'], *v['D'], BLU, 1.5, '4 3'); f.line(*v['C'], *v['E'], BLU, 1.5, '4 3'); f.line(*v['A'], *O, RED, 2.4); f.dot(*O, r=3, c=RED); f.text(O[0] + 10, O[1] + 12, 'O', 13, RED)
    if mode in (3, 4):
        M = ((v['C'][0] + v['D'][0]) / 2, (v['C'][1] + v['D'][1]) / 2); Pp = (v['A'][0] + (v['C'][0] - v['A'][0]) * .6, v['A'][1] + (v['C'][1] - v['A'][1]) * .6); f.line(*v['B'], *Pp, RED, 2.4); f.line(*Pp, *M, RED, 2.4)
        f.dot(*M, r=3.4, c=RED); f.dot(*Pp, r=3.4, c=RED); f.text(M[0] + 6, M[1] + 13, 'M', 13, RED); f.text(Pp[0] + 11, Pp[1] - 4, 'P', 13, RED)
    if s: f.add(sunpo(v['B'], v['A'], '%dcm' % s, 14, '#333', 12))
    for n, (dx, dy) in dict(A=(0, -9), F=(0, 13), B=(-10, 4), C=(4, 14), D=(11, 2), E=(-11, -6)).items(): f.text(v[n][0] + dx, v[n][1] + dy, n, 14)
    return f.svg()


def z1(e, full=True):
    p = next(x for x in ALL if set(x) == {OPP[e[0]], OPP[e[1]]}); cr = [x for x in ALL if x != e and set(x) & set(e)]; sk = [x for x in ALL if x not in cr and x not in (e, p)]; ck(len(cr) == 6 and len(sk) == 4)
    return X(('図の正八面体で，' if full else '') + '辺%sとねじれの位置にある辺をすべて答えなさい。' % e, '、'.join('辺' + x for x in sk), [
        S('交わる辺・平行な辺を消す', None, tbl(['', '辺'], [['交わる（%sか%sを通る）' % tuple(e), '、'.join(cr)], ['平行', p], ['<b>ねじれの位置</b>', '<b>%s</b>' % '、'.join(sk)]], hl=(2,), fs=10) + '<p>確かめ：1＋6＋1＋4＝12本。</p>', fig_oct(1, None, e, p), 46)], 24, fig_oct() if full else '', 38)


def z2(s, full=True):
    h2 = s * s // 2; ck(s % 2 == 0); h = s // 2; r2 = '' if h == 1 else str(h); one = Fr(s * s * h, 3); f = lambda x: r'%s\sqrt{2}' % F(x) if Fr(x).denominator == 1 else r'\dfrac{%d\sqrt{2}}{%d}' % (Fr(x).numerator, Fr(x).denominator)
    ck(abs(2 * float(one) * math.sqrt(2) - math.sqrt(2) / 3 * s ** 3) < 1e-9)
    return X(('1辺の長さが %d cm の正八面体の体積を求めなさい。' % s) if full else '正八面体の体積を求めなさい。', m(f(2 * one)) + ' cm³', [
        S('高さ AO を求める', [(r'\text{BO}=%d\sqrt{2}\times\dfrac{1}{2}=%s\sqrt{2}' % (s, r2), '正方形の対角線の半分'), (r'\text{AO}^{2}=%d-%d=%d' % (s * s, h2, h2), '△ABO：斜辺²−底辺²'), (r'\text{AO}=\sqrt{%d}=%s\sqrt{2}' % (h2, r2) if h > 1 else r'\text{AO}=\sqrt{2}', '')], fig=fig_oct(2, s), fw=46),
        S('四角すい2つ分の体積', [(r'\dfrac{1}{3}\times(%d\times%d)\times%s\sqrt{2}=%s' % (s, s, r2, f(one)), '⅓×底面積×高さ'), (r'%s\times2=%s' % (f(one), f(2 * one)), '上下2つ')])], 38, fig_oct(0, s) if full else '', 38)


def fig_unf(s):
    g = G(-.8, 6.0, -4.3, 4.2, 225, pad=6); r3 = math.sqrt(3); A, C, B, D = (0, 0), (4, 0), (2, 2 * r3), (2, -2 * r3); M = (3, -r3); Hh = (C[0] + (C[0] - B[0]) / 4, C[1] + (C[1] - B[1]) / 4)
    t = poly([g(A), g(B), g(C)], '#d6ecff', '#000', 1.8) + poly([g(A), g(C), g(D)], YEL, '#000', 1.8) + line(g(C), g(Hh), GRN, 1.6, '5 3') + line(g(M), g(Hh), GRN, 1.6, '5 3') + rightmark(g(Hh), g(M), g(B), 7, GRN)
    t += line(g(B), g(M), RED, 2.6) + sunpo(g(C), g(B), str(s), 13, BLU, 12) + sunpo(g(C), g(M), str(s // 2), -12, BLU, 12) + angmark(g(C), g(M), g(Hh), 15, GRN, 1.4, label='60°', lsize=10, lcolor=GRN, ldist=25)
    for p, n, dx, dy in ((A, 'A', -10, 0), (B, 'B', 0, -9), (C, 'C', 10, -6), (D, 'D', 0, 14), (M, 'M', 9, 11), (Hh, 'H', 11, 4)): t += text((g(p)[0] + dx, g(p)[1] + dy), n, 13, GRN if n == 'H' else '#c00000' if n == 'M' else '#000')
    return g.svg(t)


def z3(s, full=True):
    c = Fr(s, 2); ch = c / 2; bh = s + ch; mh2 = 3 * ch * ch; b2 = bh * bh + mh2; ck(b2.denominator == 1); b2 = int(b2); mh = tr3(ch); B_ = r'\left(%s\right)^{2}' % F(bh) if bh.denominator > 1 else '%d^{2}' % bh
    return X(('1辺の長さが %d cm の正八面体があり，' % s if full else '') + '辺CDの中点をMとします。辺AC上に点Pを，BP＋PM がもっとも短くなるようにとるとき，BP＋PM の長さを求めなさい。', m(rt(b2)) + ' cm', [
        S('面 ABC と面 ACD をひらく', None, '<p>BP＋PM が最短 → ひらいた図で <b>B と M を直線で結ぶ</b>。</p>', fig_unf(s), 50),
        S('△MCH（30°・60°・90°）', [(r'\text{CH}=%s,\ \text{MH}=%s' % (F(ch), mh), 'CM＝%s、1：2：√3' % ja(int(c))), (r'\text{BH}=%d+%s=%s' % (s, F(ch), F(bh)), '')]),
        S('三平方の定理', [(r'\text{BM}^{2}=%s+\left(%s\right)^{2}' % (B_, mh), '底辺²＋高さ²＝斜辺²'), (r'\text{BM}^{2}=%s+%s=%d' % (F(bh * bh), F(mh2), b2), ''), (r'\text{BM}=\sqrt{%d}' % b2 + ('=' + rt(b2) if rt(b2) != r'\sqrt{%d}' % b2 else ''), '')])], 44, fig_oct(4, s) if full else '', 38)


D6 = lambda: (NAME + '大問6', sheet(NAME + '大問6', '大問6', '本番 ⑴〜⑶ と同じ型', [
    K('⑴', 'ねじれの位置', '空間図形', '平行でもなく、交わりもしない辺', z1, ('AB',), ('CD',), ('AC', False), ['× 平行な FE も答える → ○ ねじれは「平行でない・交わらない」']),
    K('⑵', '正八面体の体積', '角すいの体積', '正四角すい2つ分', z2, (2,), (8,), (6, False), ['× 四角すい1つ分で答える → ○ 上下に2つある']),
    K('⑶', '展開図と最短の長さ', '最短の長さ・展開図', '2つの面をひらいて一直線に', z3, (2,), (8,), (6, False), ['× BC＋CM＝9 → ○ ひらいた図で B と M を一直線に結ぶ']),
], '大問6 全3問。時間のめやす 18分', ('図は，1辺の長さが 6 cm の正八面体です。次の各問いに答えなさい。', fig_oct(0, 6), 42)))


D = {1: D1, 2: D2, 3: D3, 4: D4, 5: D5, 6: D6}
TITLES = {1: '小問集合（分数の計算・変域・四分位範囲・台形・投影図）', 2: 'n!（階乗）と末尾の 0', 3: 'カードでつくる2けたの整数と確率', 4: '放物線と等しい面積・最短の長さ', 5: '直径と円周角・三平方の定理', 6: '正八面体（ねじれ・体積・最短の長さ）'}
