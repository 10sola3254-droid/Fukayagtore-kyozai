# -*- coding: utf-8 -*-
"""農三 2026 第2回 数学 大問3 の類題（放物線 y＝ax² 上の2点 A, B、△OAB、x 軸上の点 C で面積を何倍かにする）"""
from nc import *   # noqa

U = '大問3'
T = '農三 2026 第2回 数学 類題プリント　大問3'


def F(a_, A_, B_, st=0, C_=None, w=250, h=230):
    """st1=直線AB と切片、2=△OAB を y 軸で2つに、3=△ABC（P は直線と x 軸の交点）"""
    k = A_[1] - (B_[1] - A_[1]) / (B_[0] - A_[0]) * A_[0]
    m_ = (B_[1] - A_[1]) / (B_[0] - A_[0])
    px = -k / m_
    xs = [A_[0], B_[0], 0] + ([px, C_[0]] if st >= 3 else [])
    xr = (min(xs) - 1.2, max(xs) + 1.2)
    yr = (-0.15 * B_[1] - 0.5, B_[1] * 1.12 + 0.5)
    polys, segs, pts, lines = [], [], [(A_[0], A_[1], 'A', -12, -2), (B_[0], B_[1], 'B', 12, 0)], []
    if st in (0, 1, 2):
        polys.append(([(0, 0), A_, B_], '#fff59d'))
    if st == 2:
        polys.append(([(0, 0), A_, (0, k)], '#bbdefb'))
        polys.append(([(0, 0), (0, k), B_], '#ffe0b2'))
    if st >= 1:
        lines.append((m_, k, BLU, ''))
        pts.append((0, k, '', 0, 0))
    if st >= 3:
        polys.append(([A_, B_, C_], '#ffcc80'))
        pts += [(C_[0], 0, 'C', 6, 16), (px, 0, 'P', -4, 16)]
    segs += [((0, 0), A_, '#000', 1.4), ((0, 0), B_, '#000', 1.4), (A_, B_, '#000', 1.6)]
    if st >= 3:
        segs += [(A_, C_, '#000', 1.4), (B_, C_, '#000', 1.4)]
    w = max(170, int(50 + (xr[1] - xr[0]) * (h - 40) / (yr[1] - yr[0]) * 1.0)) if w == 0 else w
    return fig_par(a_, xr, yr, pts, segs, polys, lines, w, h)


A = [
    ('⑴', '放物線上の点 → a を求める → もう1点の y 座標',
     [(r'放物線 \(y=ax^2\) が点 (3, 3) を通るとき \(a\) の値を求めなさい。また，この放物線上の点 B(−6, \(b\)) の \(b\) を求めなさい。', 22),
      (r'放物線 \(y=ax^2\) が点 (−4, 2) を通るとき \(a\) の値を求めなさい。また，この放物線上の点 B(2, \(b\)) の \(b\) を求めなさい。', 22)]),
    ('⑵', '△OAB の面積 ＝ y 軸で2つに分ける',
     [(r'放物線 \(y=\dfrac{1}{2}x^2\) 上に A(−2, 2)，B(4, 8) があります。△OAB の面積を求めなさい。', 28, F(0.5, (-2, 2), (4, 8)), 36),
      (r'放物線 \(y=\dfrac{1}{3}x^2\) 上に A(−3, 3)，B(6, 12) があります。△OAB の面積を求めなさい。', 28, F(1 / 3, (-3, 3), (6, 12)), 36)]),
    ('⑶', 'x 軸上の点 C：△ABC を直線 AB と x 軸の交点 P で分けて考える',
     [('⑵-1 の A，B で，x 軸上に点 C（x 座標は正）をとります。△ABC の面積が △OAB の 2 倍になるとき，C の座標を求めなさい。', 30),
      ('⑵-2 の A，B で，x 軸上に点 C（x 座標は正）をとります。△ABC の面積が △OAB の \\(\\dfrac{4}{3}\\) 倍になるとき，C の座標を求めなさい。', 30)]),
]


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', '通る点の x, y を y＝ax² に代入')]
    o.append(apair(ac('⑴-1', Q['⑴-1'], m(r'a=\dfrac{1}{3},\ b=12'), calc([(r'3=a\times3^2\quad a=\dfrac{3}{9}=\dfrac{1}{3}', ''), (r'b=\dfrac{1}{3}\times(-6)^2=12', '')], 'sm')),
                   ac('⑴-2', Q['⑴-2'], m(r'a=\dfrac{1}{8},\ b=\dfrac{1}{2}'), calc([(r'2=a\times16\quad a=\dfrac{1}{8}', ''), (r'b=\dfrac{1}{8}\times2^2=\dfrac{1}{2}', '')], 'sm'))))
    o.append(akh('⑵', '直線 AB の切片を底辺、A・B の x 座標の差を高さ'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], '12', calc([(r'\text{傾き}=\dfrac{8-2}{4-(-2)}=1', ''), (r'y=x+4', '切片 4'), (r'\dfrac{1}{2}\times4\times\{4-(-2)\}=12', '')], 'sm'), F(0.5, (-2, 2), (4, 8), 2), 34),
                   ac('⑵-2', Q['⑵-2'], '27', calc([(r'\text{傾き}=\dfrac{12-3}{6-(-3)}=1', ''), (r'y=x+6', ''), (r'\dfrac{1}{2}\times6\times9=27', '')], 'sm'), F(1 / 3, (-3, 3), (6, 12), 2), 34)))
    o.append(akh('⑶', r'△ABC ＝ △PBC − △PAC ＝ \(\dfrac{1}{2}\times PC\times\)（B と A の高さの差）'))
    o.append(apair(ac('⑶-1', Q['⑶-1'], 'C(4, 0)', calc([(r'P(-4,\ 0)', 'y＝x＋4 で y＝0'), (r'\text{C}(c,\ 0)\ \text{とおく}', ''), (r'\dfrac{1}{2}(c+4)\times(8-2)=24', '12 の2倍'), (r'3(c+4)=24\quad c=4', '')], 'sm'), F(0.5, (-2, 2), (4, 8), 3, (4, 0)), 36),
                   ac('⑶-2', Q['⑶-2'], 'C(2, 0)', calc([(r'P(-6,\ 0)', ''), (r'\dfrac{1}{2}(c+6)\times(12-3)=36', '27×4/3＝36'.replace('27×4/3＝36', '27 の 4/3 倍').replace('4/3', '3分の4')), (r'\dfrac{9}{2}(c+6)=36\quad c=2', '')], 'sm'), F(1 / 3, (-3, 3), (6, 12), 3, (2, 0)), 36)))
    return o


AB_ = (-4, 2)
BB_ = (6, 4.5)
B = [
    (r'右の図のように，放物線 \(y=ax^2\) 上に2点 A(−4, 2)，B(6, \(b\)) がある。このとき，次の各問いに答えよ。<br><b>⑴</b> \(a\)，\(b\) の値を求めよ。', 20, F(1 / 8, AB_, BB_), 48),
    ('△OAB の面積を求めよ。', 22),
    (r'\(x\) 軸上に点Cをとり，△ABC をつくる。△ABC の面積が △OAB の面積の \(\dfrac{4}{3}\) 倍となるときの点Cの座標を求めよ。ただし，点Cの \(x\) 座標は正とする。', 28),
]


def b_answers():
    o = []
    QQ = r'放物線 \(y=ax^2\) 上に A(−4, 2)，B(6, \(b\))。'

    def blk(no, ttl, ans, *parts, kt=None, q=''):
        return bk(U, no, ttl, QQ + q, ans, *parts, fig=F(1 / 8, AB_, BB_), fw=44, kt=kt)
    o += blk('⑴', ('関数 y＝ax²', 'a と b'), m(r'a=\dfrac{1}{8},\ b=\dfrac{9}{2}'),
             step(1, 'A を代入して a', calc([(r'2=a\times(-4)^2', ''), (r'16a=2\quad a=\dfrac{2}{16}=\dfrac{1}{8}', '')])),
             step(2, 'B の y 座標', calc([(r'b=\dfrac{1}{8}\times6^2=\dfrac{36}{8}=\dfrac{9}{2}', '')])), q='⑴ a，b の値を求めよ。')
    o += blk('⑵', ('関数 y＝ax²', '△OAB の面積'), '15',
             step(1, '直線 AB の式', calc([(r'\text{傾き}=\dfrac{\dfrac{9}{2}-2}{6-(-4)}=\dfrac{\dfrac{5}{2}}{10}=\dfrac{1}{4}', ''), (r'2=\dfrac{1}{4}\times(-4)+k\quad k=3', '切片を k'), (r'y=\dfrac{1}{4}x+3', '')])),
             step(2, 'y 軸で2つに分ける', calc([(r'\dfrac{1}{2}\times3\times4+\dfrac{1}{2}\times3\times6', '左は高さ 4、右は高さ 6'), (r'=\dfrac{1}{2}\times3\times10=15', '')]), F(1 / 8, AB_, BB_, 2), 50),
             q='⑵ △OAB の面積を求めよ。')
    o += blk('⑶', ('関数 y＝ax²', 'x 軸上の点で面積'), 'C(4, 0)',
             step(1, '目標の面積', calc([(r'15\times\dfrac{4}{3}=20', '')])),
             step(2, '直線 AB と x 軸の交点 P', calc([(r'0=\dfrac{1}{4}x+3\quad x=-12', ''), (r'P(-12,\ 0)', '')]), F(1 / 8, AB_, BB_, 3, (4, 0)), 50),
             step(3, '△ABC ＝ △PBC − △PAC', calc([(r'\text{C}(c,\ 0)\ \text{とおく。}\ PC=c+12', ''), (r'\dfrac{1}{2}(c+12)\times\dfrac{9}{2}-\dfrac{1}{2}(c+12)\times2=\dfrac{5}{4}(c+12)', 'B の高さ 9/2、A の高さ 2'.replace('9/2', '4.5')),
                                                     (r'\dfrac{5}{4}(c+12)=20\quad c+12=16\quad c=4', '')])),
             miss(['× △ABC を「1/2×OC×高さ」とする → ○ C は O ではないので、P を使って大きい三角形 − 小さい三角形'.replace('1/2×OC×高さ', 'OC を底辺にした三角形')]),
             q=r'⑶ x 軸上の点C（x 座標は正）で、△ABC の面積が △OAB の \(\dfrac{4}{3}\) 倍となるときの C の座標を求めよ。')
    return o


def blocks():
    return page(T, '本番 大問3 ⑴〜⑶ と同じ型', A, a_answers(), B, b_answers(), '大問3 全3問。時間のめやす 12分')
