# -*- coding: utf-8 -*-
"""本庄東 2023年度 推薦第2回 数学 類題プリント（大問1〜6）"""
from hc import *   # noqa
from itertools import product, permutations
from collections import Counter
from h2026_1 import rt
from h2026_2 import sgn, ja
from h2023_1 import two, pf
NAME = '本庄東 2023 推薦第2回 数学 類題プリント　'
rad = math.radians; NAVY = '#1f4e79'
co = lambda a, v: ('' if a == 1 else '-' if a == -1 else str(a)) + v
dg = lambda x: '%g' % x


# ---------- 大問1 ----------
def t1(a, b, p, q):
    v = Fr(a ** 3, b) * Fr(p, q)
    return X(r'\((-%d)^{3}\div%d\times\left(-\dfrac{%d}{%d}\right)\) を計算しなさい。' % (a, b, p, q), m(F(v)), [
        S('累乗を計算し、かけ算だけの式にする', [(r'(-%d)^{3}=-%d' % (a, a ** 3), '−を3回かけると −'), (r'(-%d)\times\dfrac{1}{%d}\times\left(-\dfrac{%d}{%d}\right)' % (a ** 3, b, p, q), '%d でわる＝%d分の1をかける' % (b, b))]),
        S('符号を決めて約分する', [(r'=+\dfrac{%d\times%d}{%d\times%d}=%s' % (a ** 3, p, b, q, F(v)), '−が2個 → ＋')])], 26)


def t2(a, b):
    o = max(i for i in range(1, 60) if a * b % (i * i) == 0); r = a * b // (o * o); ck(abs((math.sqrt(a) - math.sqrt(b)) ** 2 - (a + b - 2 * o * math.sqrt(r))) < 1e-9); ck(o > 1)
    return X(r'\((\sqrt{%d}-\sqrt{%d})^{2}\) を計算しなさい。' % (a, b), m(r'%d-%d\sqrt{%d}' % (a + b, 2 * o, r)), [
        S('(a−b)² の公式にあてはめる', [(r'%d-2\sqrt{%d}+%d' % (a, a * b, b), 'まん中は 2×√%d×√%d' % (a, b)), (r'\sqrt{%d}=\sqrt{%d\times%d}=%d\sqrt{%d}' % (a * b, o * o, r, o, r), ''), (r'=%d-%d\sqrt{%d}' % (a + b, 2 * o, r), '%d＋%d＝%d' % (a, b, a + b))])], 24)


def t3(a, u, b, v, c):
    """(au+b)²−(v+c)²"""
    A, B = co(a, u) + sgn(b), v + sgn(c); f = lambda w, s: co(a, u) + s + v + (sgn(w) if w else '')
    for x, y in ((2, 5), (3, -1)): ck((a * x + b) ** 2 - (y + c) ** 2 == (a * x + y + b + c) * (a * x - y + b - c))
    return X(r'\((%s)^{2}-(%s)^{2}\) を因数分解しなさい。' % (A, B), m('(%s)(%s)' % (f(b + c, '+'), f(b - c, '-'))), [
        S('A²−B² とみる', [(r'A=%s,\ B=%s' % (A, B), ''), (r'(A+B)(A-B)', '')]), S('もとにもどして整理する', [(r'A+B=%s' % f(b + c, '+'), ''), (r'A-B=%s-%s%s' % (A, v, sgn(-c)), '−( ) は符号が全部変わる'), (r'\phantom{A-B}=%s' % f(b - c, '-'), '')])], 26)


def t4(a, u, terms, n, w):
    """(a·u ＋ terms)/n ＝ w を u について解く。terms＝[(係数, 文字)]"""
    lhs = co(a, u) + ''.join(sgn(k, z) for k, z in terms); rhs = co(n, w) + ''.join(sgn(-k, z) for k, z in terms)
    return X(r'\(\dfrac{%s}{%d}=%s\) を \(%s\) について解きなさい。' % (lhs, n, w, u), m(r'%s=\dfrac{%s}{%d}' % (u, rhs, a)), [S('%s だけを左に残す' % u, [('%s=%s' % (lhs, co(n, w)), '両辺に %d をかける' % n), ('%s=%s' % (co(a, u), rhs), '移項すると符号が変わる'), (r'%s=\dfrac{%s}{%d}' % (u, rhs, a), '両辺を %d でわる' % a)])], 24)


def t5(a, b, c, d, mm, n):
    """(x+a)/b＝(y+c)/d、x：(mm)y＝1：n"""
    k = Fr(n, mm); ck(k.denominator == 1); k = int(k); x = Fr(b * c - d * a, d - b * k); y = k * x; ck(x.denominator == 1 and Fr(x + a, b) == Fr(y + c, d) and Fr(x, mm * y) == Fr(1, n)); x, y = int(x), int(y)
    K_ = b * c - d * a
    return X(r'連立方程式 \(\begin{cases}\dfrac{x%s}{%d}=\dfrac{y%s}{%d}\\x:%s=1:%d\end{cases}\) を解きなさい。' % (sgn(a), b, sgn(c), d, co(mm, 'y'), n), m('x=%d,\\ y=%d' % (x, y)), [
        S('ふつうの式に直す', [(r'%d(x%s)=%d(y%s)' % (d, sgn(a), b, sgn(c)), '両辺に %d をかける' % (b * d)), (r'%dx-%dy=%d\ \cdots\text{①}' % (d, b, K_), ''), (r'%dx=%s\ \to\ y=%dx\ \cdots\text{②}' % (n, co(mm, 'y'), k) if mm > 1 else r'y=%dx\ \cdots\text{②}' % k, '外側の積＝内側の積')]),
        S('②を①に代入する', [(r'%dx-%d\times%dx=%d' % (d, b, k, K_), ''), (r'%s=%d\ \to\ x=%d' % (co(d - b * k, 'x'), K_, x), ''), (r'y=%d\times%d=%d' % (k, x, y), '')])], 38)


def t6(p, e, u, ad):
    need = u - e; n = Fr(need, ad); ck(n.denominator == 1); n = int(n); T = (p + ad) * n; ck(p * n - e + u == T)
    return X('行事の費用を集めるのに，全体で%d円余る予定で，1人%d円ずつ集めました。ところが，予定より%d円多く費用がかかったので，1人%d円ずつ追加して集めると，ちょうど支払えました。かかった費用は全部で何円ですか。' % (e, p, u, ad), '%d 円' % T, [
        S('足りなくなったお金を考える', [(r'%d-%d=%d' % (u, e, need), '余りの%d円では足りない分' % e)]), S('人数 → 費用の順に求める', [(r'%dx=%d\ \to\ x=%d' % (ad, need, n), '人数を x 人とする'), (r'(%d+%d)\times%d=%d' % (p, ad, n, T), '1人%d円ずつで、ちょうど' % (p + ad))])], 34)


def t7(x, y, x2):
    a = x * y; y2 = Fr(a, x2); ck(y2.denominator == 1); pn = lambda z: '(%d)' % z if z < 0 else str(z)
    return X(r'\(y\) は \(x\) に反比例し，\(x=%d\) のとき \(y=%d\) です。\(x=%d\) のときの \(y\) の値を求めなさい。' % (x, y, x2), m('y=%d' % y2), [S('a＝xy を求めて、x＝%s を入れる' % ja(x2), [(r'a=%s\times%s=%d' % (pn(x), pn(y), a), '積 xy はいつも同じ'), (r'y=\dfrac{%d}{%d}=%d' % (a, x2, y2), '')])], 22)


def t8(ds, L):
    A = [100 * a + 10 * b + c for a, b, c in permutations(ds, 3)]; ans = sum(z < L for z in A); h = L // 100; k = len(ds); low = [d for d in ds if d < h]; ck(h in ds); per = (k - 1) * (k - 2); rows, cn = [], []
    for t in ds:
        if t == h: continue
        z = sorted(v for v in A if v // 10 == h * 10 + t); ok = [v for v in z if v < L]
        if ok: rows.append(['%d' % t, '・'.join(map(str, ok)), len(ok)]); cn.append(len(ok))
    ck(per * len(low) + sum(cn) == ans)
    return X('%s の%d個の数字から異なる3個を取り出して，3けたの整数をつくります。%dより小さい数は何個できますか。' % ('，'.join(map(str, ds)), k, L), '%d 個' % ans, [
        S('百の位が %s のとき' % 'か'.join(map(str, low)), [(r'%d\times%d=%d' % (k - 1, k - 2, per), '十の位×一の位（1つの百の位で）')] + ([(r'%d\times%d=%d' % (per, len(low), per * len(low)), '百の位は%d通り' % len(low))] if len(low) > 1 else []), '<p>必ず %d より小さい。</p>' % L),
        S('百の位が %d のとき' % h, None, tbl(['十の位', '%d より小さい数' % L, '個数'], rows, fs=10) + calc([('%s=%d' % ('+'.join(map(str, [per * len(low)] + cn)), ans), '')]))], 32)


def fig_semi(p, q, mode=0):
    f = HFig(235, 152); O, r = (117, 126), 92; pt = lambda d, k=1: (O[0] + k * r * math.cos(rad(d)), O[1] - k * r * math.sin(rad(d))); ag = Fr(180 * p, p + q); a = float(ag); A, B, C = pt(180), pt(0), pt(180 - a)
    arc = lambda s, e, c, w: f.path('M%.1f,%.1f A%d,%d 0 0 0 %.1f,%.1f' % (pt(s) + (r, r) + pt(e)), c, w)
    if mode: f.poly([A, O, C], 'none', 0, YEL)
    arc(0, 180, '#000', 1.8); f.line(*A, *B, '#000', 1.8); f.line(*A, *C, '#000', 1.6); f.line(*C, *O, '#000', 1.6)
    if mode:
        arc(180 - a, 180, RED, 3.2); arc(0, 180 - a, BLU, 3.2); f.add(angmark(O, C, A, 20, RED, 2, label='%d°' % ag, lsize=12.5, lcolor=RED, ldist=38)); f.add(angmark(A, C, O, 17, GRN, 2) + angmark(C, A, O, 17, GRN, 2))
        for z, t, c in ((180 - a / 2, str(p), RED), ((180 - a) / 2, str(q), BLU)): x, y = pt(z, 1.13); f.text(x, y + 4, t, 14, c, bold=True)
    else: f.add(angmark(C, A, O, 20, '#000', 1.6, fill='#cfd8dc'))
    f.dot(*O, r=3.2); x, y = pt(180 - a, 1.1)
    for z, n in (((A[0] - 10, A[1] + 6), 'A'), ((B[0] + 10, B[1] + 6), 'B'), ((x, y + 3), 'C'), ((O[0], O[1] + 16), 'O')): f.text(*z, n, 13)
    return f.svg()


def t9(p, q):
    a = Fr(180 * p, p + q); b = (180 - a) / 2; ck(a.denominator == 1 and b.denominator == 1)
    return X('線分ABを直径とする半円Oがあり，弧AB上の点Cについて，弧AC：弧CB＝%d：%d です。∠OCAの大きさを求めなさい。' % (p, q), '%d°' % b, [
        S('中心角 → 底角の順に求める', [(r'\angle\text{AOC}=180\times\dfrac{%d}{%d}=%d' % (p, p + q, a), '弧の比＝中心角の比'), (r'180-%d=%d' % (a, 180 - a), '残り2つの角の和'), (r'\angle\text{OCA}=\dfrac{%d}{2}=%d' % (180 - a, b), 'OA＝OC → 底角は等しい')], '', fig_semi(p, q, 1), 42)], 26, fig_semi(p, q), 38)


def fig_dome(rr, h, mode=0):
    f = HFig(200, 100 + 14 * h + 42); cx, r, ry, y1 = 86, 66, 17, 78; y2 = y1 + max(38, 14 * h); L, R_ = cx - r, cx + r; c1, c2, c3 = ('#ffd6d6', '#d6ecff', YEL) if mode else ('none',) * 3
    f.path('M%d,%d L%d,%d A%d,%d 0 0 0 %d,%d L%d,%d A%d,%d 0 0 1 %d,%d Z' % (L, y1, L, y2, r, ry, R_, y2, R_, y1, r, ry, L, y1), '#111', 1.8, c2)
    if mode: f.add('<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="%s"/>' % (cx, y2, r, ry, c3))
    f.path('M%d,%d A%d,%d 0 0 1 %d,%d A%d,%d 0 0 1 %d,%d Z' % (L, y1, r, r, R_, y1, r, ry, L, y1), '#111', 1.8, c1); f.path('M%d,%d A%d,%d 0 0 1 %d,%d' % (L, y1, r, ry, R_, y1), '#777', 1.2, 'none', '4 3'); f.path('M%d,%d A%d,%d 0 0 1 %d,%d' % (L, y2, r, ry, R_, y2), '#777', 1.2, 'none', '4 3'); f.path('M%d,%d A%d,%d 0 0 0 %d,%d' % (L, y2, r, ry, R_, y2), '#111', 1.8)
    if mode: f.text(cx, 46, '①', 16, RED); f.text(cx, (y1 + y2) / 2 + 14, '②', 16, BLU); f.text(cx, y2 + 5, '③', 16, '#8a6d00')
    else: f.line(cx, y2, R_, y2, '#111', 1.8); f.dot(cx, y2, 2.5); f.add(sunpo((R_, y2 + ry), (cx, y2 + ry), '%dcm' % rr, 9, '#333', 12))
    f.add(sunpo((R_, y2), (R_, y1), '%dcm' % h, -16, '#333', 12))
    return f.svg()


def t10(r, h):
    a, b, c = 2 * r * r, 2 * r * h, r * r
    return X('図は，半径 %d cm の半球と，高さ %d cm の円柱を組み合わせた立体です。表面積を求めなさい。' % (r, h), m(r'%d\pi' % (a + b + c)) + ' cm²', [
        S('①半球 ②側面 ③下の円 をたす', [(r'\text{①}\ 4\pi\times%d^{2}\times\dfrac{1}{2}=%d\pi' % (r, a), '球の表面積の半分'), (r'\text{②}\ 2\pi\times%d\times%d=%d\pi' % (r, h, b), '円周×高さ'), (r'\text{③}\ \pi\times%d^{2}=%d\pi' % (r, c), '下の円'), (r'%d\pi+%d\pi+%d\pi=%d\pi' % (a, b, c, a + b + c), '')], '', fig_dome(r, h, 1), 31)], 30, fig_dome(r, h), 30)


D1 = lambda: (NAME + '大問1', sheet(NAME + '大問1', '大問1', '本番 ⑴〜⑽ と同じ型', [
    K('⑴', '累乗・わり算・かけ算', '正負の数', 'わり算を逆数のかけ算に', t1, (2, 12, 9, 4), (4, 24, 3, 10), (6, 27, 5, 12), ['× 27×12分の5 を先に計算する → ○ 左から順に。わり算は逆数のかけ算に']),
    K('⑵', '√ の2乗の展開', '平方根', '乗法公式で展開する', t2, (6, 2), (8, 3), (12, 5), [r'× \(12-5=7\) → ○ まん中の \(-2\sqrt{60}\) を忘れない。＋5 になる']),
    K('⑶', '2乗−2乗 の因数分解', '因数分解', 'かっこを1つの文字とみる', t3, (1, 'x', 3, 'y', -1), (2, 'a', 1, 'b', 3), (3, 'k', 2, 'x', -4), ['× −(x−4)＝−x−4 → ○ −x＋4']),
    K('⑷', '等式の変形', '等式の変形', 'まず分母をはらう', t4, (2, 'x', [(1, 'y')], 5, 'z'), (4, 'x', [(-3, 'y'), (1, 'z')], 2, 'w'), (5, 'x', [(3, 'y'), (-2, 'z')], 4, 'w'), ['× 移項で符号を変え忘れる → ○ ＋3y は −3y、−2z は ＋2z']),
    K('⑸', '分数と比の連立方程式', '連立方程式', 'ふつうの式に直してから', t5, (2, 3, 1, 5, 1, 2), (-1, 2, -5, 4, 1, 3), (4, 2, 1, 5, 3, 12), ['× x：3y＝1：12 を 3x＝12y とする → ○ 外側どうし 12x＝内側どうし 3y']),
    K('⑹', '集めたお金と費用', '1次方程式の利用', '足りない分 → 人数 → 費用', t6, (300, 500, 1000, 20), (400, 300, 1500, 30), (600, 800, 2050, 50), ['× 2050円を 50円でわる → ○ 余る予定だった 800円をひいた 1250円']),
    K('⑺', '反比例の値', '反比例', '積 xy はいつも同じ', t7, (-4, 3, 6), (8, -2, -4), (-9, 4, 6)),
    K('⑻', '3けたの整数の個数', '場合の数', '百の位で分けて数える', t8, ((1, 2, 3, 4), 320), ((1, 2, 3, 4, 5), 342), ((3, 4, 5, 6, 7), 564), ['× 百の位が 3・4・5 を全部数える → ○ 5 のときは十の位も調べる']),
    K('⑼', '半円と弧の比', '円と角', '弧の比＝中心角の比', t9, (4, 5), (1, 5), (5, 4), ['× 中心角の 100° を答える → ○ 聞かれているのは二等辺三角形の底角']),
    K('⑽', '半球と円柱の表面積', '表面積', '外から見える面を3つに分ける', t10, (3, 5), (5, 4), (6, 3), ['× 半球と円柱の境目の円もたす → ○ 外から見えない面はたさない']),
], '大問1 全10問。時間のめやす 25分'))


# ---------- 大問2 ----------
class Fn:
    def __init__(self, p, q, r): self.p, self.q, self.r = p, q, r; self.fx, self.gx = lin(p, q, 'a'), 'b^{2}' + sgn(r); self.rule = r'数 \(a,\ b\) に対して，\(F\{a\}=%s\)，\(G(b)=%s\) と約束します。' % (self.fx, self.gx)
    F = lambda s, a: s.p * a + s.q
    G = lambda s, b: b * b + s.r
    def fw(s): return ('%d倍して ' % s.p if s.p != 1 else '') + ('%d をたす' % s.q if s.q > 0 else '%d をひく' % -s.q)
    def gw(s): return '2乗して ' + ('%d をたす' % s.r if s.r > 0 else '%d をひく' % -s.r)


def mach(its):
    x = 6; s = ''
    for i, it in enumerate(its):
        if i: s += line((x, 32), (x + 20, 32), '#555', 2) + pline([(x + 14, 26), (x + 21, 32), (x + 14, 38)], '#555', 2); x += 26
        if isinstance(it, tuple): s += poly([(x, 8), (x + 112, 8), (x + 112, 56), (x, 56)], it[2], NAVY, 1.6) + text((x + 56, 22), it[0], 15, NAVY, weight='bold') + text((x + 56, 42), it[1], 11.5); x += 116
        else: w = 34 if len(it) < 4 else 58; s += text((x + w / 2, 32), it, 16, RED, weight='bold'); x += w + 2
    return '<svg width="%d" height="64" viewBox="0 0 %d 64" xmlns="http://www.w3.org/2000/svg">%s</svg>' % (x + 4, x + 4, s)


wd = lambda sv, w: '<div style="max-width:%dmm;width:100%%;margin:1mm 0">%s</div>' % (w, fit(sv))


def u1(R_, k, full=True):
    v = R_.G(k); return X((R_.rule if full else '') + r'\(G(%d)\) の値を求めなさい。' % k, str(v), [S('b に %d を入れる' % k, [(r'G(%d)=%d^{2}%s=%d' % (k, k, sgn(R_.r), v), '')], wd(mach([str(k), ('G', R_.gw(), YEL), str(v)]), 62))], 20)


def u2(R_, k, full=True):
    g = R_.G(k); v = R_.F(g)
    return X((R_.rule if full else '') + r'\(F\{G(%d)\}\) の値を求めなさい。' % k, str(v), [S('内側の G → 外側の F の順', [(r'G(%d)=%d^{2}%s=%d' % (k, k, sgn(R_.r), g), '内側が先'), (r'F\{%d\}=%s%s=%d' % (g, '%d\\times%d' % (R_.p, g) if R_.p != 1 else str(g), sgn(R_.q), v), '%d を F に入れる' % g)], wd(mach([str(k), ('G', R_.gw(), YEL), str(g), ('F', R_.fw(), '#d6ecff'), str(v)]), 104))], 24)


def u3(R_, c, full=True):
    d = c - R_.r; r = math.isqrt(d); ck(r * r == d and r); xs = [Fr(r - R_.q, R_.p), Fr(-r - R_.q, R_.p)]; ck(all(R_.G(R_.F(x)) == c for x in xs)); f = lin(R_.p, R_.q)
    return X((R_.rule if full else '') + r'\(G(F\{x\})=%d\) のとき，\(x\) の値を求めなさい。' % c, m('x=%s,\\ %s' % (F(xs[0]), F(xs[1]))), [
        S('方程式をつくる', [(r'F\{x\}=%s' % f, '内側が先'), (r'(%s)^{2}%s=%d' % (f, sgn(R_.r), c), 'まるごと2乗する')], wd(mach(['x', ('F', R_.fw(), '#d6ecff'), lin(R_.p, R_.q).replace('+', '＋').replace('-', '−'), ('G', R_.gw(), YEL), str(c)]), 112)),
        S('2乗の形のまま解く', [(r'(%s)^{2}=%d' % (f, d), ''), (r'%s=\pm%d' % (f, r), '')] + [(r'%s=%d\ \to\ x=%s' % (f, s, F(x)), '') for s, x in zip((r, -r), xs)])], 36)


FA, FB_, FC_ = Fn(1, 4, -4), Fn(2, -5, 2), Fn(3, -2, -5)
D2 = lambda: (NAME + '大問2', sheet(NAME + '大問2', '大問2', '本番 ⑴〜⑶ と同じ型', [
    K('⑴', '約束の式に入れる', '約束記号', 'そのまま入れるだけ', u1, (FA, 7), (FB_, 9), (FC_, 12, False), ['× 12×2−5 → ○ 2乗は 12×12']),
    K('⑵', '2つの約束を続けて使う', '約束記号', '内側のかっこから計算する', u2, (FA, 3), (FB_, 4), (FC_, 6, False), ['× F を先に計算する → ○ 内側の G(6) から']),
    K('⑶', '約束記号と方程式', '約束記号・2次方程式', '式のまま内側から入れる', u3, (FA, 21), (FB_, 11), (FC_, 11, False), ['× 3x−2＝4 だけ解く → ○ 2乗して 16 になる数は 4 と −4']),
], '大問2 全3問。時間のめやす 10分', (FC_.rule + '次の各問いに答えなさい。', '', 0)))


# ---------- 大問3 ----------
class Mv:
    def __init__(self, tx, mp): self.tx, self.mp = tx, mp; self.c = Counter(mp[d] for d in range(1, 7))      # mp：目 → 動く長さ
    def q(self): return '1辺の長さが1の正方形ABCDがあり，点Pは頂点Aを出発します。さいころを1回投げるごとに，点Pは辺の上を A→B→C→D→A… の向きに，次のように動きます。<br>' + self.tx
    def rows(self): return [['・'.join(str(d) for d in range(1, 7) if self.mp[d] == k), k, '%d通り' % n] for k, n in sorted(self.c.items())]


def fig_sq(goal=None):
    f = HFig(170, 165); a, b, c, d = (42, 34), (42, 126), (134, 126), (134, 34); f.poly([a, b, c, d], '#111', 2)
    for z in ((24, 50, 24, 110), (58, 144, 118, 144), (152, 110, 152, 50), (118, 17, 62, 17)): f.arrow(*z, NAVY)
    for p, n, dx, dy in ((a, 'A', -10, -5), (b, 'B', -10, 14), (c, 'C', 11, 14), (d, 'D', 11, -5)):
        if n == goal: f.circle(*p, 8, RED, 2, YEL)
        f.text(p[0] + dx, p[1] + dy, n, 14, RED if n == goal else '#111')
    if goal:
        for p, t, dx, dy in ((a, '0・4', 24, 18), (b, '1', 18, -12), (c, '2', -18, -12), (d, '3', -18, 18)): f.text(p[0] + dx, p[1] + dy, t, 13, BLU)
    f.dot(*a)
    if not goal: f.text(a[0] + 12, a[1] + 16, 'P', 13)
    return f.svg()


def v(M, n, g, full=True, pre=''):
    al = 6 ** n; tg = 'ABCD'.index(g); W = sum(1 for t in product(range(1, 7), repeat=n) if sum(M.mp[d] for d in t) % 4 == tg); P_ = Fr(W, al); rows, cn = [], []
    for ms in sorted({tuple(sorted(t, reverse=True)) for t in product(M.c, repeat=n)}, key=lambda t: (sum(t), t)):
        if sum(ms) % 4 != tg: continue
        od = len(set(permutations(ms))); w = od; ex = []
        for k in ms: w *= M.c[k]; ex.append(str(M.c[k]))
        rows.append([sum(ms), '、'.join(map(str, ms)), od, m(r'%s%s=%d' % ('%d\\times' % od if od > 1 else '', r'\times'.join(ex), w))]); cn.append(w)
    ck(sum(cn) == W); sums = sorted({r[0] for r in rows})
    return X((M.q() + '<br>' if full else '') + pre + 'さいころを%d回投げたとき，点Pが頂点%sにある確率を求めなさい。' % (n, g), m(F(P_)), [
        S('1回で動く長さを整理する', None, tbl(['目', '動く長さ', ''], M.rows(), fs=10) + '<p>%s にいるのは、合計が %s のとき。</p>' % (g, 'か'.join(map(str, sums))), fig_sq(g), 28),
        S('合計が %s になる動き方を数える' % '・'.join(map(str, sums)), None, tbl(['合計', '動き', '順番', '目の出方'], rows, fs=10) + calc([(r'\dfrac{%s}{%d}' % ('+'.join(map(str, cn)), al) + ('=\\dfrac{%d}{%d}' % (W, al) if len(cn) > 1 else '') + ('=' + F(P_) if P_.denominator != al else ''), '全部で %s＝%d 通り' % ('×'.join(['6'] * n), al))]))], 34, fig_sq() if full else '', 30)


MA = Mv('・偶数の目が出たら 1 動く<br>・奇数の目が出たら 2 動く', {1: 2, 2: 1, 3: 2, 4: 1, 5: 2, 6: 1})
MB = Mv('・1，2 の目が出たら 1 動く<br>・3，4，5，6 の目が出たら 2 動く', {1: 1, 2: 1, 3: 2, 4: 2, 5: 2, 6: 2})
MZ = Mv('・1 の目が出たら動かない<br>・2，3 の目が出たら 1 動く<br>・4，5，6 の目が出たら 2 動く', {1: 0, 2: 1, 3: 1, 4: 2, 5: 2, 6: 2})
MC = Mv('・4 以下の目が出たら 1 動く<br>・5，6 の目が出たら 3 動く', {1: 1, 2: 1, 3: 1, 4: 1, 5: 3, 6: 3})
MD = Mv('', {1: 0, 2: 1, 3: 1, 4: 1, 5: 3, 6: 3})
D3 = lambda: (NAME + '大問3', sheet(NAME + '大問3', '大問3', '本番 ⑴〜⑶ と同じ型', [
    K('⑴', '2回投げたときの位置', '確率', '動いた長さの合計で考える', v, (MA, 2, 'D'), (MB, 2, 'A'), (MC, 2, 'C', False), ['× 合計 2 だけ数える → ○ 合計 6 も C（1周＋2）']),
    K('⑵', '何回も投げたときの位置', '確率', '合計が 4・8・12 のとき A にいる', v, (MA, 3, 'A'), (MB, 3, 'C'), (MC, 4, 'A', False), ['× 3、3、1、1 を1通りと数える → ○ 順番が6通りある']),
    K('⑶', '動かない目があるとき', '確率', '順番もふくめて数える', v, (MZ, 2, 'C'), (MZ, 3, 'D'), (MD, 4, 'B', False, '1 の目が出たら動かないことにします（2，3，4 の目では 1，5，6 の目では 3 動きます）。このとき，'), ['× 0 の目の出方を 0通りとする → ○ 1 の目の 1通り']),
], '大問3 全3問。時間のめやす 20分', (MC.q() + '<br>次の各問いに答えなさい。', fig_sq(), 32)))


# ---------- 大問4 ----------
def fig_q(a, p, mode=0):
    """A(−a, a²)、P(p, p²)、Q(0, ap)"""
    p = float(p); q = a * p; top = max(a * a, p * p) * 1.2; w = a + p; pl = Plane(200, 210, -a - w * .16, p + w * .2, -top * .17, top, pad=11, ticks=False); A, Pp, Q_, O = (-a, a * a), (p, p * p), (0, q), (0, 0); xy = lambda z: (pl.X(z[0]), pl.Y(z[1]))
    if mode in (2, 3): pl.poly([xy(A), xy(O), xy(Q_)], 'none', 0, '#ffd6d6')
    if mode == 2: pl.poly([xy(Q_), xy(O), xy(Pp)], 'none', 0, '#d6ecff')
    r = math.sqrt(top) * .985; pl.curve(lambda x: x * x, max(-r, -a - w * .14), min(r, p + w * .17)); pl.seg(A, Pp, BLU if mode else '#111', 2); y = pl.Y(0) + 5
    if mode in (2, 3): pl.seg(O, A, '#111', 1.6); pl.seg(O, Q_, RED, 3); pl.seg((-a, 0), A, '#777', 1, '3 3'); pl.add(sunpo((pl.X(0), y), (pl.X(-a), y), str(a), 10, RED, 12))
    if mode == 2: pl.seg(O, Pp, '#111', 1.6); pl.seg((p, 0), Pp, '#777', 1, '3 3'); pl.add(sunpo((pl.X(p), y), (pl.X(0), y), 'p', 10, BLU, 12))
    if mode == 0: pl.seg((-a, 0), A, '#777', 1.2, '4 3'); pl.lab((-a, 0), '−%d' % a, dy=13, size=12)
    pl.pt(A, 'A', dx=-11, dy=2, size=13); pl.pt(Pp, 'P', dx=12, dy=4, size=13); pl.pt(Q_, 'Q', dx=11, dy=-8 if a * a > p * p else 9, size=13, c=RED if mode else '#111')
    return pl.svg()


Q4 = lambda a: r'放物線 \(y=x^{2}\) 上に，\(x\) 座標が \(-%d\) の点Aと，\(y\) 軸より右側を動く点Pがあります。線分APと \(y\) 軸の交点をQ，原点をOとします。' % a


def w1(a, p, full=True):
    k = p - a; ck(-a * k + a * p == a * a)
    return X((Q4(a) if full else '') + r'点Pの \(x\) 座標が %d のとき，点Qの座標を求めなさい。' % p, 'Q(0, %d)' % (a * p), [S('直線 AP の切片を求める', [(r'\text{A}(-%d,\ %d),\ \text{P}(%d,\ %d)' % (a, a * a, p, p * p), 'y＝x² に入れる'), (r'\dfrac{%d-%d}{%d-(-%d)}=%d' % (p * p, a * a, p, a, k), '傾き'), (r'%d=%d\times%d+b\ \to\ b=%d' % (p * p, k, p, a * p) if k >= 0 else r'%d=(%d)\times%d+b\ \to\ b=%d' % (p * p, k, p, a * p), 'P を入れる。b が切片')], '', fig_q(a, p, 1), 42)], 28, fig_q(a, p) if full else '', 36)


def w2(a, mm, n, full=True):
    p = Fr(a * n, mm); pt = m(r'\left(%s,\ %s\right)' % (F(p), F(p * p)) if p.denominator > 1 else '(%s,\\ %s)' % (F(p), F(p * p)))
    return X((Q4(a) if full else '') + '△AOQと△QOPの面積の比が %d：%d となるとき，点Pの座標を求めなさい。' % (mm, n), pt, [S('高さの比＝面積の比', [(r'%d:p=%d:%d' % (a, mm, n), 'P の x 座標を p とする'), (r'%dp=%d\ \to\ p=%s' % (mm, a * n, F(p)) if mm > 1 else 'p=%s' % F(p), ''), (r'y=%s=%s' % (r'\left(%s\right)^{2}' % F(p) if p.denominator > 1 else '%s^{2}' % F(p), F(p * p)), 'y＝x² に入れる')], '<p>底辺 OQ は共通。高さは y 軸から A・P までの横の長さ。</p>', fig_q(a, p, 2), 44)], 30, fig_q(a, a * .8) if full else '', 36)


def w3(a, T, full=True):
    oq = Fr(2 * T, a); p = oq / a; ck(oq.denominator == 1 and p.denominator == 1); oq, p = int(oq), int(p); k = p - a
    return X((Q4(a) if full else '') + '△AOQの面積が %d のとき，点Pの座標を求めなさい。' % T, 'P(%d, %d)' % (p, p * p), [
        S('Q の座標を求める', [(r'\dfrac{1}{2}\times\text{OQ}\times%d=%d' % (a, T), '高さは A の横の長さ'), (r'\text{OQ}=%d' % oq, 'Q(0, %d)' % oq)], '', fig_q(a, p, 3), 40),
        S('直線 AQ と放物線の交点', [(r'\dfrac{%d-%d}{0-(-%d)}=%d\ \to\ y=%s' % (oq, a * a, a, k, lin(k, oq)), 'A と Q を通る直線'), (r'x^{2}%s-%d=0' % (sgn(-k, 'x') if k else '', oq), 'x²＝%s を左へ集める' % m(lin(k, oq))), (r'(x+%d)(x-%d)=0\ \to\ x=%d' % (a, p, p), 'x＝−%d は点 A' % a)])], 38, fig_q(a, a * .8) if full else '', 36)


D4 = lambda: (NAME + '大問4', sheet(NAME + '大問4', '大問4', '本番 ⑴〜⑶ と同じ型', [
    K('⑴', '直線の切片', '関数', '直線 AP の式を求める', w1, (1, 4), (4, 2), (3, 2, False), ['× A の y 座標を −9 とする → ○ (−3)²＝9']),
    K('⑵', '面積の比と点の座標', '関数と面積', '底辺が共通 → 高さの比', w2, (1, 1, 2), (4, 4, 3), (3, 6, 5, False), ['× p＝5 とする → ○ 比 3：p＝6：5 を解く']),
    K('⑶', '面積から点の座標を求める', '関数と面積', '面積 → OQ → 直線 → P', w3, (1, 1), (4, 8), (3, 18, False), ['× x＝−3 も答える → ○ それは点 A。P は右側']),
], '大問4 全3問。時間のめやす 18分', (Q4(3) + '次の各問いに答えなさい。', fig_q(3, 2.4), 40)))


# ---------- 大問5 ----------
class Lp:
    def __init__(s, hA, hB, sh, t1, t2):
        g = math.gcd(t1, t2); s.hA, s.hB, s.s, s.t1, s.t2, s.m, s.n = Fr(hA), Fr(hB), sh, t1, t2, t1 // g, t2 // g; r = s.hA / s.hB; s.p, s.q_ = r.numerator, r.denominator
        s.a = Fr(sh * (s.p - s.q_), s.m * s.q_ - s.n * s.p); ck(s.a > 0 and s.a.denominator == 1); s.a = int(s.a); s.AC, s.CB = s.m * s.a, s.n * s.a; s.AD, s.BE = s.AC + sh, s.CB + sh; s.f = s.hB * sh / s.BE; ck(s.f == s.hA * sh / s.AD)
    def q(s): return '地点A，Bに，高さ %s m，%s m の街灯が立っています。ひろきさんがAからBに向かって一定の速さでまっすぐ歩くと，%d秒後に地点Cで，前後にできた2つの影CD，CEの長さがどちらも %d m になりました。その後，同じ速さで%d秒歩くとBに着きました。' % (dg(float(s.hA)), dg(float(s.hB)), s.t1, s.s, s.t2)


def fig_lp(L, mode=0, W=330):
    AB = L.AC + L.CB; k = 15 / AB; vs = 6.5 / float(L.hA); h = lambda y: float(y) * vs; X_ = lambda v_: v_ * k; g = G(-1.6 if W > 250 else -2.3, 16.6 if W > 250 else 17.2, -2.7, 7.3, W, pad=6)
    A, B, C, Dd, E_, F_, Sg, T_ = (0, 0), (15, 0), (X_(L.AC), 0), (X_(L.AC + L.s), 0), (X_(L.AC - L.s), 0), (X_(L.AC), h(L.f)), (0, h(L.hA)), (15, h(L.hB)); s = ''
    if mode == 1: s += poly([g(Sg), g(A), g(Dd)], '#ffd6d6', 'none', 0) + '<g opacity=".75">%s</g>' % poly([g(T_), g(B), g(E_)], '#d6ecff', 'none', 0)
    if mode == 3: s += poly([g(T_), g(B), g(E_)], '#d6ecff', 'none', 0) + poly([g(F_), g(C), g(E_)], YEL, 'none', 0)
    s += line(g((-1, 0)), g((16.2, 0)), '#000', 1.6) + line(g(A), g(Sg), '#000', 3) + line(g(B), g(T_), '#000', 3) + line(g(Sg), g(Dd), RED if mode else '#555', 1.6) + line(g(T_), g(E_), BLU if mode else '#555', 1.6) + line(g(C), g(F_), '#000', 2.6)
    for z, r in ((F_, 4), (Sg, 5), (T_, 5)): s += '<circle cx="%.1f" cy="%.1f" r="%d"/>' % (g(z) + (r,))
    s += sunpo(g(A), g(Sg), dg(float(L.hA)) + 'm', 13, '#333', 12) + sunpo(g(T_), g(B), dg(float(L.hB)) + 'm', 13, '#333', 12)
    d = 23
    if mode in (0, 1, 3): s += sunpo(g(C), g(E_), '%dm' % L.s, d, '#333', 12)
    if mode in (0, 1): s += sunpo(g(Dd), g(C), '%dm' % L.s, d, '#333', 12)
    if mode == 2: s += sunpo(g(C), g(A), co(L.m, 'a'), d, RED, 13) + sunpo(g(B), g(C), co(L.n, 'a'), d, BLU, 13)
    if mode == 3: s += sunpo(g(B), g(C), '%dm' % L.CB, d, '#333', 12)
    for p, n in ((A, 'A'), (B, 'B'), (C, 'C'), (Dd, 'D'), (E_, 'E')): s += text((g(p)[0], g(p)[1] + 11), n, 13)
    s += text((g(F_)[0], g(F_)[1] - 13), 'F', 13)
    if mode in (1, 3): s += text((g(Sg)[0] + 12, g(Sg)[1] - 5), 'S', 13, NAVY) + text((g(T_)[0], g(T_)[1] - 14), 'T', 13, NAVY)
    return g.svg(s)


def y1(L, full=True):
    a, b = dg(float(L.hA)), dg(float(L.hB))
    return X((L.q() if full else '') + 'AD：BEを求めなさい。', '%d：%d' % (L.p, L.q_), [S('FC を2通りの比で表す', [(r'\text{FC}:%s=%d:\text{AD}' % (a, L.s), '△DFC∽△DSA'), (r'\text{FC}:%s=%d:\text{BE}' % (b, L.s), '△EFC∽△ETB'), (r'\text{FC}\times\text{AD}=%s\times%d' % (a, L.s), '積の形にする'), (r'\text{FC}\times\text{BE}=%s\times%d' % (b, L.s), 'FC と %d は共通' % L.s), (r'\text{AD}:\text{BE}=%s:%s=%d:%d' % (a, b, L.p, L.q_), '')], '', fig_lp(L, 1), 60)], 30, fig_lp(L, 0, 212) if full else '', 40)


def y2(L, full=True):
    mm, n, s, p, q = L.m, L.n, L.s, L.p, L.q_; c1, c0 = q * mm - p * n, p * s - q * s
    return X((L.q() if full else '') + 'AB間の距離を求めなさい。', '%d m' % (L.AC + L.CB), [S('AD と BE を a で表して比に入れる', [(r'\text{AC}:\text{CB}=%d:%d=%d:%d' % (L.t1, L.t2, mm, n), '時間の比＝道のりの比'), (r'(%s+%d):(%s+%d)=%d:%d' % (co(mm, 'a'), s, co(n, 'a'), s, p, q), 'AD：BE＝街灯の高さの比'), (r'%d(%s+%d)=%d(%s+%d)' % (q, co(mm, 'a'), s, p, co(n, 'a'), s), '外側の積＝内側の積'), (r'%s=%d\ \to\ a=%d' % (co(c1, 'a'), c0, L.a) if c1 > 1 else 'a=%d' % L.a, '( ) をはずして整理する'), (r'\text{AB}=%d+%d=%d' % (L.AC, L.CB, L.AC + L.CB), '%s＋%s' % (co(mm, 'a'), co(n, 'a')))], '', fig_lp(L, 2), 60)], 34, fig_lp(L, 0, 212) if full else '', 40)


def y3(L, full=True):
    b = dg(float(L.hB))
    return X((L.q() if full else '') + 'ひろきさんの身長を求めなさい。', '%s m' % dg(float(L.f)), [S('△EFC∽△ETB を使う', ([(r'\text{AB}=%d,\ \text{CB}=%d' % (L.AC + L.CB, L.CB), '⑵のように求める')]) + [(r'\text{BE}=%d+%d=%d' % (L.CB, L.s, L.BE), 'CB＋EC'), (r'\text{FC}:%s=%d:%d' % (b, L.s, L.BE), 'FC：TB＝EC：EB'), (r'\text{FC}=\dfrac{%s\times%d}{%d}=%s' % (b, L.s, L.BE, dg(float(L.f))), '')], '', fig_lp(L, 3), 60)], 30, fig_lp(L, 0, 212) if full else '', 40)


L1, L2, L3 = Lp('7.5', '4.5', 2, 6, 3), Lp(6, 4, 3, 9, 5), Lp('6.4', '4.8', 2, 6, 4)
D5 = lambda: (NAME + '大問5', sheet(NAME + '大問5', '大問5', '本番 ⑴〜⑶ と同じ型', [
    K('⑴', '2組の相似から比を求める', '相似', 'FC を2通りの比で表す', y1, (L1,), (L2,), (L3, False), ['× 3：4 と逆にする → ○ 高い街灯の方が遠い']),
    K('⑵', '時間の比と道のり', '相似と方程式', '時間の比＝道のりの比', y2, (L1,), (L2,), (L3, False), ['× AC：CB＝4：3 とする → ○ 4：3 は影の先までの AD：BE']),
    K('⑶', '身長を求める', '相似', '⑵の長さを相似の比に入れる', y3, (L1,), (L2,), (L3, False), ['× EC：CB を使う → ○ 三角形の底辺どうし EC：EB']),
], '大問5 全3問。時間のめやす 18分', (L3.q() + '次の各問いに答えなさい。', fig_lp(L3), 62)))


# ---------- 大問6 ----------
def fig_cub(n, ap, mode=0, qq=None):
    f = HFig(230, 210); a, dx, dy = 108, 58, -52; x0, y0 = 28, 182; E_, F_, B, A = (x0, y0), (x0 + a, y0), (x0 + a, y0 - a), (x0, y0 - a); Hh, Gp, C, D = [(p[0] + dx, p[1] + dy) for p in (E_, F_, B, A)]; Pp = (A[0] + a * float(ap) / n, A[1]); Qp = (C[0] - a * float(ap) / n, C[1])
    if mode == 1: f.poly([D, Pp, E_], 'none', 0, YEL)
    f.poly([E_, F_, B, A], '#111', 2); f.poly([F_, Gp, C, B], '#111', 2); f.poly([A, B, C, D], '#111', 2)
    for p, q in ((E_, Hh), (Hh, Gp), (Hh, D)): f.line(*p, *q, '#777', 1.2, '4 3')
    if mode == 1: f.line(*D, *Pp, RED, 2.4); f.line(*Pp, *E_, RED, 2.4); f.line(*D, *E_, RED, 2.4, '6 3'); f.add(sunpo(Pp, A, 't' if qq == 't' else str(ap), 11, BLU, 12) + sunpo(A, E_, str(n), 13, BLU, 12) if ap < n else sunpo(A, E_, str(n), 13, BLU, 12))
    if mode == 0: f.arrow(Pp[0] + 5, Pp[1] - 9, Pp[0] + 24, Pp[1] - 9, NAVY, 1.6); f.add(sunpo(F_, E_, str(n), 14, '#333', 12))
    if mode == 3: f.line(*F_, *Pp, RED, 2.4); f.line(*Pp, *Qp, RED, 2.4); f.line(*Qp, *Hh, RED, 2.4, '6 3'); f.dot(*Qp, r=3.6); f.text(Qp[0], Qp[1] - 9, 'Q', 13); f.add(sunpo(F_, E_, str(n), 14, '#333', 12))
    f.dot(*Pp, r=3.6); nm = [(A, 'A', -10, -4), (B, 'B', 11, 13), (C, 'C', 10, -2), (D, 'D', -6, -7), (E_, 'E', -10, 4), (F_, 'F', 9, 9), (Gp, 'G', 11, 4), (Hh, 'H', 9, 13)]
    if ap >= n: nm[1] = (B, 'B(P)', 20, 13)
    else: nm.append((Pp, 'P', 4 if mode == 1 else -6, -9))
    for p, k, ddx, ddy in nm: f.text(p[0] + ddx, p[1] + ddy, k, 13)
    return f.svg()


def fig_ten(n):
    f = HFig(190, 342); u = 25; x0, y0 = 46, 16; X_ = lambda x: x0 + x * u; Y_ = lambda y: y0 + y * u
    for i, c in enumerate(('#eef6ff', '#fffbe0', '#eef6ff')): f.poly([(X_(0), Y_(4 * i)), (X_(4), Y_(4 * i)), (X_(4), Y_(4 * i + 4)), (X_(0), Y_(4 * i + 4))], '#111', 1.8, c)
    f.text(X_(2.8), Y_(1.6), '後ろの面', 11, '#666'); f.text(X_(3), Y_(5), '上の面', 11, '#666'); f.text(X_(1), Y_(10), '前の面', 11, '#666'); f.line(X_(4), Y_(12), X_(0), Y_(0), RED, 2.6); f.dot(X_(8 / 3), Y_(8), 3.8); f.dot(X_(4 / 3), Y_(4), 3.8); f.text(X_(8 / 3) - 9, Y_(8) - 7, 'P', 13, RED); f.text(X_(4 / 3) + 13, Y_(4) - 7, 'Q', 13, RED)
    for x, y, k, dx, dy in ((0, 0, 'H', -10, 3), (4, 0, 'G', 10, 3), (0, 4, 'D', -10, 5), (4, 4, 'C', 10, 5), (0, 8, 'A', -10, 5), (4, 8, 'B', 10, 5), (0, 12, 'E', -10, 3), (4, 12, 'F', 10, 3)): f.text(X_(x) + dx, Y_(y) + dy, k, 13)
    f.add(sunpo((X_(4), Y_(12)), (X_(4), Y_(0)), str(3 * n), -28, BLU, 13) + sunpo((X_(4), Y_(12)), (X_(0), Y_(12)), str(n), 13, BLU, 13))
    return f.svg()


Q6 = lambda n, v_: '1辺が %d の立方体ABCD−EFGHがあります。点Pは頂点Aを出発し，辺AB上を秒速 %d で頂点Bまで動きます。' % (n, v_)


def z1(n, v_, t, full=True):
    a = v_ * t; ck(a < n); d = a * a + n * n; e = 2 * n * n
    return X((Q6(n, v_) if full else '') + r'点Pが出発してから%d秒後の \(\text{DP}^{2}+\text{PE}^{2}+\text{DE}^{2}\) の値を求めなさい。' % t, str(2 * d + e), [S('底辺²＋高さ²＝斜辺² で2乗を求める', [(r'\text{AP}=%d\times%d=%d' % (v_, t, a), '秒速×時間'), (r'\text{DP}^{2}=%d^{2}+%d^{2}=%d' % (a, n, d), '△APD'), (r'\text{PE}^{2}=%d^{2}+%d^{2}=%d' % (a, n, d), '△APE'), (r'\text{DE}^{2}=%d^{2}+%d^{2}=%d' % (n, n, e), '△ADE'), (r'%d+%d+%d=%d' % (d, d, e, 2 * d + e), '')], '', fig_cub(n, a, 1), 44)], 28, fig_cub(n, n * .4) if full else '', 38)


def z2(n, v_, full=True):
    t = Fr(n, v_); vt = co(v_, 't'); ck(t.denominator == 1)
    return X((Q6(n, v_) if full else '') + '△PDEが正三角形になるのは，点Pが出発してから何秒後ですか。', '%d 秒後' % t, [S('3辺の2乗が等しいことを式にする', [(r'\text{AP}=%s' % vt, 't 秒後とする'), (r'\text{DP}^{2}=\text{PE}^{2}=%s+%d^{2}' % ('t^{2}' if v_ == 1 else '(%s)^{2}' % vt, n), 'DP と PE はいつも等しい'), (r'\text{DE}^{2}=%d^{2}+%d^{2}=%d' % (n, n, 2 * n * n), ''), (r'%s+%d=%d\ \to\ t^{2}=%d' % (co(v_ * v_, 't^{2}'), n * n, 2 * n * n, t * t), ''), (r't=%d' % t, 't は正の数')], '<p>P が B に着いたとき。3辺とも正方形の対角線になる。</p>', fig_cub(n, n, 1), 44)], 30, fig_cub(n, n * .4) if full else '', 38)


def z3(n, v_, full=True):
    ap = Fr(2 * n, 3); t = ap / v_; L2_ = 10 * n * n; ck(ap.denominator == 1 and t.denominator == 1); best = min((2 * math.hypot(n - v_ * s / 100, n) + math.hypot(n - 2 * v_ * s / 100, n), s / 100) for s in range(0, int(100 * n / v_) + 1)); ck(abs(best[0] - math.sqrt(L2_)) < 1e-3 and abs(best[1] - float(t)) < .02)
    return X((Q6(n, v_) if full else '') + '点Qは点Pと同時に頂点Cを出発し，辺CD上を秒速 %d で頂点Dまで動きます。FP＋PQ＋QH がもっとも短くなるのは何秒後ですか。また，そのときの長さを求めなさい。' % v_, '%d 秒後、長さ %s' % (t, m(rt(L2_))), [
        S('3つの面をひらいて FH を結ぶ', [(r'\text{FH}^{2}=%d^{2}+%d^{2}=%d' % (n, 3 * n, L2_), 'たては %d×3＝%d' % (n, 3 * n)), (r'\text{FH}=\sqrt{%d}=%s' % (L2_, rt(L2_)), '')], '<p>F と H をまっすぐ結んだときが最短。</p>', fig_ten(n), 42),
        S('何秒後か（AP の長さ）', [(r'\text{BP}=%d\times\dfrac{1}{3}=%d' % (n, n - ap), '△FBP∽△FGH（1：3）'), (r'\text{AP}=%d-%d=%d' % (n, n - ap, ap), ''), (r'\dfrac{%d}{%d}=%d' % (ap, v_, t), '秒速 %d でわる' % v_)], '<p>CQ も同じ %d なので、Q も同時に直線の上にいる。</p>' % ap)], 42, fig_cub(n, float(ap) * .8, 3) if full else '', 38)


D6 = lambda: (NAME + '大問6', sheet(NAME + '大問6', '大問6', '本番 ⑴〜⑶ と同じ型', [
    K('⑴', '長さの2乗の和', '三平方の定理', '3つの直角三角形で2乗を求める', z1, (5, 1, 2), (3, 1, 1), (6, 2, 2, False), ['× AP＝2 とする → ○ 秒速 2 で 2秒 → AP＝4']),
    K('⑵', '正三角形になるとき', '三平方の定理', '正三角形＝3辺が等しい', z2, (5, 1), (8, 2), (6, 2, False), [r'× \((2t)^{2}=2t^{2}\) → ○ \(4t^{2}\)']),
    K('⑶', '最短の長さと時間', '最短の長さ', '3つの面をひらいて一直線に', z3, (3, 1), (9, 2), (6, 2, False), ['× 4 秒後と答える → ○ AP＝4 で秒速 2 なので 2 秒後']),
], '大問6 全3問。時間のめやす 20分', (Q6(6, 2) + '次の各問いに答えなさい。', fig_cub(6, 2.4), 40)))


D = {1: D1, 2: D2, 3: D3, 4: D4, 5: D5, 6: D6}
TITLES = {1: '小問集合（√ の展開・等式の変形・場合の数・半円と角・表面積）', 2: '約束記号 F{a} と G(b)', 3: '正方形の辺上を動く点と確率', 4: '放物線上を動く点と三角形の面積', 5: '街灯と影（相似）', 6: '立方体の辺上を動く点・最短の長さ'}
