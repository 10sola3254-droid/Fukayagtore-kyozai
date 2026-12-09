# -*- coding: utf-8 -*-
"""農三 2023 第1回 数学 大問3 の類題（OA の傾きから a、直線 AB、四角形 OBAD の面積から D、O を通る2等分線と AE：ED）"""
from nc import *   # noqa
from fractions import Fraction as Fr

U = '大問3'
T = '農三 2023 第1回 数学 類題プリント　大問3'


def F(a_, xa, xb, dx=None, st=0, w=250, h=220):
    """st1=△AOB（y 軸で分ける）、2=四角形 OBAD、3=O を通る2等分線と E"""
    A_, B_ = (xa, a_ * xa * xa), (xb, a_ * xb * xb)
    m_ = (B_[1] - A_[1]) / (xb - xa)
    k = A_[1] - m_ * xa
    xr = ((dx if dx else xa) - 1, xb + 1.5)
    yr = (-1.2, A_[1] + 1.2)
    pts = [(A_[0], A_[1], 'A', -12, -2), (B_[0], B_[1], 'B', 12, 0)]
    segs = [((0, 0), A_, '#000', 1.4), (A_, B_, '#000', 1.6)]
    polys = []
    if st == 1:
        polys += [([(0, 0), A_, (0, k)], '#bbdefb'), ([(0, 0), (0, k), B_], '#ffe0b2')]
        pts.append((0, k, '', 0, 0))
    if st >= 2 and dx is not None:
        D_ = (dx, 0)
        pts.append((dx, 0, 'D', 0, 14))
        segs += [(A_, D_, '#000', 1.6), ((0, 0), B_, '#000', 1.4)]
        if st == 2:
            polys += [([(0, 0), B_, A_], '#ffe0b2'), ([(0, 0), A_, D_], '#bbdefb')]
    if st == 3 and dx is not None:
        quad = Fr(1, 2) * Fr(k).limit_denominator() * (xb - xa) + Fr(1, 2) * (-dx) * A_[1]
        # E は AD 上で △EDO＝四角形の半分
        half = quad / 2
        eh = 2 * half / (-dx)
        t = eh / A_[1]
        E_ = (dx + t * (xa - dx), eh)
        polys += [([(0, 0), E_, (dx, 0)], '#c8e6c9'), ([(0, 0), B_, A_, E_], '#fff59d')]
        segs.append(((0, 0), E_, RED, 2.2))
        pts.append((E_[0], E_[1], 'E', -12, -2))
    return fig_par(a_, xr, yr, pts, segs, polys, [], w, h)


F1 = lambda st=0: F(2, -2, 1, -4, st)
F2 = lambda st=0: F(1 / 3, -6, 3, -9, st)
FB = lambda st=0: F(0.5, -4, 2, -12, st)

A = [
    ('⑴', '直線 OA の傾き → A の y 座標 → a',
     [(r'放物線 \(y=ax^2\) 上の点Aの \(x\) 座標は −2，直線 OA の傾きは −4 です。\(a\) の値を求めなさい。', 16),
      (r'放物線 \(y=ax^2\) 上の点Aの \(x\) 座標は −6，直線 OA の傾きは −2 です。\(a\) の値を求めなさい。', 16)]),
    ('⑵', '放物線上の2点を通る直線',
     [(r'⑴-1 の放物線上に \(x\) 座標が1の点Bをとります。直線 AB の式を求めなさい。', 18), (r'⑴-2 の放物線上に \(x\) 座標が3の点Bをとります。直線 AB の式を求めなさい。', 18)]),
    ('⑶', '四角形 OBAD ＝ △AOB ＋ △ADO（底辺 DO・高さ A の y）',
     [('⑵-1 で，x 軸上の負の部分に点Dをとります。四角形 OBAD の面積が22のとき，Dの x 座標を求めなさい。', 22, F1(2), 34),
      ('⑵-2 で，x 軸上の負の部分に点Dをとります。四角形 OBAD の面積が81のとき，Dの x 座標を求めなさい。', 22)]),
    ('⑷', 'O を通る2等分線と AD の交点 E → AE：ED ＝ △AEO：△EDO',
     [('⑶-1 のとき，点Oを通り四角形 OBAD の面積を2等分する直線と AD の交点をEとします。AE：ED を求めなさい。', 24, F1(3), 34),
      ('⑶-2 のとき，同じように AE：ED を求めなさい。', 24)]),
]


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', 'OA の式 y＝(傾き)x に A の x を入れる → y＝ax² に代入')]
    o.append(apair(ac('⑴-1', Q['⑴-1'], m('a=2'), calc([(r'y=-4\times(-2)=8\quad A(-2,\ 8)', ''), (r'8=a\times4\quad a=2', '')], 'sm')),
                   ac('⑴-2', Q['⑴-2'], m(r'a=\dfrac{1}{3}'), calc([(r'y=-2\times(-6)=12\quad A(-6,\ 12)', ''), (r'12=36a\quad a=\dfrac{1}{3}', '')], 'sm'))))
    o.append(akh('⑵', 'B の y → 傾き → 切片'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], m('y=-2x+4'), calc([(r'B(1,\ 2)', ''), (r'\text{傾き}=\dfrac{2-8}{1-(-2)}=-2', ''), (r'2=-2+b\quad b=4', '')], 'sm')),
                   ac('⑵-2', Q['⑵-2'], m('y=-x+6'), calc([(r'B(3,\ 3)', ''), (r'\text{傾き}=\dfrac{3-12}{3-(-6)}=-1', ''), (r'3=-3+b\quad b=6', '')], 'sm'))))
    o.append(akh('⑶', '△AOB は切片で2つに分ける。残りが △ADO'))
    o.append(apair(ac('⑶-1', Q['⑶-1'], '−4', calc([(r'\triangle AOB=\dfrac{1}{2}\times4\times\{1-(-2)\}=6', ''), (r'\triangle ADO=22-6=16', ''), (r'\dfrac{1}{2}\times DO\times8=16\quad DO=4', '')], 'sm')),
                   ac('⑶-2', Q['⑶-2'], '−9', calc([(r'\triangle AOB=\dfrac{1}{2}\times6\times9=27', ''), (r'\triangle ADO=81-27=54', ''), (r'\dfrac{1}{2}\times DO\times12=54\quad DO=9', '')], 'sm'))))
    o.append(akh('⑷', '△EDO＝半分。△AEO と △EDO は高さが同じ → 面積の比 ＝ AE：ED'))
    o.append(apair(ac('⑷-1', Q['⑷-1'], '5：11', calc([(r'\triangle EDO=\dfrac{22}{2}=11', ''), (r'\triangle AEO=16-11=5', ''), (r'AE:ED=5:11', '')], 'sm')),
                   ac('⑷-2', Q['⑷-2'], '1：3', calc([(r'\triangle EDO=\dfrac{81}{2}', ''), (r'\triangle AEO=54-\dfrac{81}{2}=\dfrac{27}{2}', ''), (r'\dfrac{27}{2}:\dfrac{81}{2}=27:81=1:3', '')], 'sm'))))
    return o


B = [
    (r'右の図のように，放物線 \(y=ax^2\) 上に2点A，Bがあり，A，Bの \(x\) 座標はそれぞれ −4，2 である。また，直線OAの傾きは −2 である。このとき，次の各問いに答えよ。<br><b>⑴</b> \(a\) の値を求めよ。', 12, F(0.5, -4, 2), 42),
    ('直線ABの方程式を求めよ。', 14),
    (r'\(x\) 軸上に \(x\) 座標が負となる点Dをとる。四角形OBADの面積が60のとき，点Dの \(x\) 座標を求めよ。', 18),
    ('⑶のとき，点Oを通り四角形OBADの面積を2等分する直線と線分ADの交点をEとする。このとき，AE：EDを最も簡単な整数の比で表せ。', 20),
]


def b_answers():
    o = []
    QQ = r'放物線 \(y=ax^2\) 上に A（x 座標 −4），B（x 座標 2）。直線 OA の傾きは −2。'

    def blk(no, ttl, ans, *parts, kt=None, q=''):
        return bk(U, no, ttl, QQ + q, ans, *parts, fig=F(0.5, -4, 2), fw=32, kt=kt)
    o += blk('⑴', ('関数 y＝ax²', '傾きから a'), m(r'a=\dfrac{1}{2}'),
             step(1, 'A の座標', calc([(r'y=-2\times(-4)=8\quad A(-4,\ 8)', 'OA：y＝−2x')])),
             step(2, 'y＝ax² に代入', calc([(r'8=a\times16\quad a=\dfrac{1}{2}', '')])), q='⑴ a を求めよ。')
    o += blk('⑵', ('関数 y＝ax²', '2点を通る直線'), m('y=-x+4'),
             step(1, 'B と傾き・切片', calc([(r'y=\dfrac{1}{2}\times4=2\quad B(2,\ 2)', ''), (r'\text{傾き}=\dfrac{2-8}{2-(-4)}=-1', ''), (r'2=-2+b\quad b=4', '')])), q='⑵ 直線 AB を求めよ。')
    o += blk('⑶', ('関数 y＝ax²', '四角形の面積'), '−12',
             step(1, '△AOB（y 軸で2つに分ける）', calc([(r'\dfrac{1}{2}\times4\times\{2-(-4)\}=12', '底辺＝切片 4')]), FB(1), 34),
             step(2, '△ADO', calc([(r'60-12=48', ''), (r'\dfrac{1}{2}\times DO\times8=48\quad DO=12', '高さ＝A の y 座標 8'), (r'D(-12,\ 0)', '')]), FB(2), 34),
             miss(['× 四角形の面積 60 をそのまま △ADO にする → ○ △AOB の分をひく']), q='⑶ D の x 座標を求めよ。')
    o += blk('⑷', ('関数 y＝ax²', '面積の比と線分の比'), '3：5',
             step(1, '△EDO が四角形の半分', calc([(r'\triangle EDO=\dfrac{60}{2}=30', ''), (r'\triangle AEO=48-30=18', '△ADO＝48 から')]), FB(3), 34),
             step(2, '高さが同じ → 底辺の比', calc([(r'AE:ED=18:30=3:5', 'O から AD までの高さは共通')])),
             miss(['× E の座標を出してから長さを計算する → ○ 面積の比で1行']), q='⑷ AE：ED を求めよ。')
    return o


def blocks():
    return page(T, '本番 大問3 ⑴〜⑷ と同じ型', A, a_answers(), B, b_answers(), '大問3 全4問。時間のめやす 15分')
