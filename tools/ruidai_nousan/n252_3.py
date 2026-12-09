# -*- coding: utf-8 -*-
"""農三 2025 第2回 数学 大問3 の類題（放物線上の A, B, C、△OAB＝△ABC から C、O を通り四角形 OBAC を2等分する直線）"""
from nc import *   # noqa
from fractions import Fraction as Fr

U = '大問3'
T = '農三 2025 第2回 数学 類題プリント　大問3'


def F(a_, A_, B_, C_=None, P_=None, st=0, w=250, h=240):
    """st0=A, B と直線 AB、1=C と OC（AB に平行）、2=四角形 OBAC に色と直線 OP"""
    m_ = (B_[1] - A_[1]) / (B_[0] - A_[0])
    k = A_[1] - m_ * A_[0]
    xr = (A_[0] - 1.2, B_[0] + 1.2)
    yr = (-0.12 * A_[1] - 0.5, A_[1] * 1.12 + 0.5)
    polys, segs, lines = [], [], []
    pts = [(A_[0], A_[1], 'A', -12, -2), (B_[0], B_[1], 'B', 12, 0)]
    segs.append((A_, B_, '#000', 1.6))
    if st >= 1 and C_:
        pts.append((C_[0], C_[1], 'C', -12, 10))
        segs.append(((0, 0), C_, BLU if st == 1 else '#000', 2 if st == 1 else 1.4))
        segs.append(((0, 0), B_, '#000', 1.4))
        if st == 1:
            segs.append(((0, 0), A_, '#888', 1))
            polys += [([(0, 0), A_, B_], '#ffe0b2'), ([C_, A_, B_], '#bbdefb')]
        else:
            segs.append((A_, C_, '#000', 1.4))
    if st == 2 and P_:
        polys += [([(0, 0), B_, P_], '#ffe0b2'), ([(0, 0), P_, A_, C_], '#c8e6c9')]
        segs.append(((0, 0), P_, RED, 2.2))
        pts.append((P_[0], P_[1], 'P', 4, -8))
    return fig_par(a_, xr, yr, pts, segs, polys, lines, w, h)


F1 = lambda st=0: F(0.5, (-4, 8), (2, 2), (-2, 2), (-2, 6), st)
F2 = lambda st=0: F(1 / 3, (-6, 12), (3, 3), (-3, 3), (-3, 9), st)
FB = lambda st=0: F(0.25, (-8, 16), (6, 9), (-2, 1), (-2, 13), st)

A = [
    ('⑴', '点 A を y＝ax² に代入して a',
     [(r'放物線 \(y=ax^2\) が点 A(−4, 8) を通ります。\(a\) の値を求めなさい。', 12),
      (r'放物線 \(y=ax^2\) が点 A(−6, 12) を通ります。\(a\) の値を求めなさい。', 12)]),
    ('⑵', '放物線上の2点を通る直線の式',
     [(r'放物線 \(y=\dfrac{1}{2}x^2\) 上に A(−4, 8) と，\(x\) 座標が2の点Bがあります。直線 AB の式を求めなさい。', 18),
      (r'放物線 \(y=\dfrac{1}{3}x^2\) 上に A(−6, 12) と，\(x\) 座標が3の点Bがあります。直線 AB の式を求めなさい。', 18)]),
    ('⑶', '△OAB＝△ABC → OC ∥ AB（等積変形）',
     [(r'⑵-1 で，放物線上の点C（\(x\) 座標は −4 より大きく2未満）が △OAB＝△ABC となるとき，Cの座標を求めなさい。', 22, F1(1), 34),
      (r'⑵-2 で，放物線上の点C（\(x\) 座標は −6 より大きく3未満）が △OAB＝△ABC となるとき，Cの座標を求めなさい。', 22, F2(1), 34)]),
    ('⑷', 'O を通り四角形を2等分 → 直線 AB 上の点 P で △OBP＝半分',
     [('⑶-1 のとき，点Oを通り四角形 OBAC の面積を2等分する直線の式を求めなさい。', 22, F1(2), 34),
      ('⑶-2 のとき，点Oを通り四角形 OBAC の面積を2等分する直線の式を求めなさい。', 22)]),
]


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', 'y＝ax² に x, y を代入')]
    o.append(apair(ac('⑴-1', Q['⑴-1'], m(r'a=\dfrac{1}{2}'), calc([(r'8=a\times16\quad a=\dfrac{8}{16}=\dfrac{1}{2}', '')], 'sm')),
                   ac('⑴-2', Q['⑴-2'], m(r'a=\dfrac{1}{3}'), calc([(r'12=a\times36\quad a=\dfrac{12}{36}=\dfrac{1}{3}', '')], 'sm'))))
    o.append(akh('⑵', 'B の y 座標 → 傾き（y の増加量を x の増加量でわる・分数で）→ 切片'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], m('y=-x+4'), calc([(r'B(2,\ 2)', ''), (r'\text{傾き}=\dfrac{2-8}{2-(-4)}=\dfrac{-6}{6}=-1', ''), (r'2=-2+b\quad b=4', 'B を代入')], 'sm')),
                   ac('⑵-2', Q['⑵-2'], m('y=-x+6'), calc([(r'B(3,\ 3)', ''), (r'\text{傾き}=\dfrac{3-12}{3-(-6)}=-1', ''), (r'3=-3+b\quad b=6', '')], 'sm'))))
    o.append(akh('⑶', '底辺 AB が共通で面積が同じ → 高さが同じ → C は O を通り AB に平行な直線の上'))
    o.append(apair(ac('⑶-1', Q['⑶-1'], 'C(−2, 2)', calc([(r'y=-x', 'O を通り傾き −1'), (r'\dfrac{1}{2}x^2=-x\quad x(x+2)=0', ''), (r'x=-2,\ y=2', 'x＝0 は O')], 'sm')),
                   ac('⑶-2', Q['⑶-2'], 'C(−3, 3)', calc([(r'y=-x', ''), (r'\dfrac{1}{3}x^2=-x\quad x(x+3)=0', ''), (r'x=-3,\ y=3', '')], 'sm'))))
    o.append(akh('⑷', '四角形 ＝ △OAB＋△OAC。△OBP ＝ 半分 となる P を AB 上にとる'))
    o.append(apair(ac('⑷-1', Q['⑷-1'], m('y=-3x'), calc([(r'\triangle OAB=\dfrac{1}{2}\times4\times\{2-(-4)\}=12', '切片4で分ける'), (r'\triangle OAC=\dfrac{1}{2}\times4\times\{-2-(-4)\}=4', '直線 AC：y＝−3x−4'), (r'\text{半分}=\dfrac{12+4}{2}=8', ''), (r'\triangle OBP=\dfrac{1}{2}\times4\times(2-p)=8\quad p=-2', ''), (r'P(-2,\ 6)\quad y=-3x', '')], 'sm') ),
                   ac('⑷-2', Q['⑷-2'], m('y=-3x'), calc([(r'\triangle OAB=\dfrac{1}{2}\times6\times9=27', ''), (r'\triangle OAC=\dfrac{1}{2}\times6\times\{-3-(-6)\}=9', '直線 AC：y＝−3x−6'), (r'\text{半分}=\dfrac{27+9}{2}=18', ''), (r'\dfrac{1}{2}\times6\times(3-p)=18\quad p=-3', ''), (r'P(-3,\ 9)\quad y=-3x', '')], 'sm'))))
    return o


B = [
    (r'右の図のように，放物線 \(y=ax^2\ (a>0)\) 上に3点A(−8, 16)，B，Cがある。点Bの \(x\) 座標は6，点Cの \(x\) 座標は −8 より大きく6未満である。このとき，次の各問いに答えよ。<br><b>⑴</b> \(a\) の値を求めよ。', 12, FB(), 46),
    ('直線ABの方程式を求めよ。', 16),
    ('△OABの面積と△ABCの面積の比が1：1となるとき，点Cの座標を求めよ。', 20),
    ('⑶のとき，点Oを通り四角形OBACの面積を二等分する直線の方程式を求めよ。', 26),
]


def b_answers():
    o = []
    QQ = r'放物線 \(y=ax^2\) 上に A(−8, 16)，B（x 座標 6），C（x 座標は −8 より大きく 6 未満）。'

    def blk(no, ttl, ans, *parts, kt=None, q=''):
        return bk(U, no, ttl, QQ + q, ans, *parts, fig=FB(), fw=40, kt=kt)
    o += blk('⑴', ('関数 y＝ax²', '点を代入して a'), m(r'a=\dfrac{1}{4}'),
             step(1, 'A を代入', calc([(r'16=a\times(-8)^2=64a', ''), (r'a=\dfrac{16}{64}=\dfrac{1}{4}', '')])), q='⑴ a を求めよ。')
    o += blk('⑵', ('関数 y＝ax²', '2点を通る直線'), m(r'y=-\dfrac{1}{2}x+12'),
             step(1, 'B の座標', calc([(r'y=\dfrac{1}{4}\times36=9\quad B(6,\ 9)', '')])),
             step(2, '傾き', calc([(r'\dfrac{9-16}{6-(-8)}=\dfrac{-7}{14}=-\dfrac{1}{2}', '')])),
             step(3, '切片', calc([(r'9=-\dfrac{1}{2}\times6+b=-3+b\quad b=12', 'B を代入')])), q='⑵ 直線 AB の式を求めよ。')
    o += blk('⑶', ('関数 y＝ax²', '等積変形'), 'C(−2, 1)',
             step(1, '底辺 AB が共通 → 高さが同じ → OC ∥ AB', '<p>△OAB と △ABC は底辺 AB が同じ。面積が同じなら高さも同じなので、C は <b class="r">O を通り AB に平行な直線</b> の上にある。</p>' + calc([(r'y=-\dfrac{1}{2}x', '傾きは AB と同じ')]), FB(1), 46),
             step(2, '放物線との交点', calc([(r'\dfrac{1}{4}x^2=-\dfrac{1}{2}x', ''), (r'x^2+2x=0\quad x(x+2)=0', '4倍して移項'), (r'x=-2,\ y=\dfrac{1}{4}\times4=1', 'x＝0 は O')])),
             miss(['× AB の反対側（右上）に C をとる → ○ C は −8＜x＜6 で O の側']), q='⑶ △OAB：△ABC＝1：1 となる C を求めよ。')
    o += blk('⑷', ('関数 y＝ax²', '面積を2等分する直線'), m(r'y=-\dfrac{13}{2}x'),
             step(1, '△OAB（y 軸で2つに分ける）', calc([(r'\dfrac{1}{2}\times12\times\{6-(-8)\}=84', '切片 12 が共通の底辺')])),
             step(2, '△OAC', calc([(r'\text{直線 AC}：\text{傾き}=\dfrac{1-16}{-2-(-8)}=-\dfrac{5}{2},\ \text{切片}=-4', ''), (r'\triangle OAC=\dfrac{1}{2}\times4\times\{-2-(-8)\}=12', '')])),
             step(3, '半分を △OBP でつくる（P は AB 上）', calc([(r'\dfrac{84+12}{2}=48', '四角形の半分'), (r'\triangle OBP=\dfrac{1}{2}\times12\times(6-p)=48', 'P の x 座標を p'), (r'6-p=8\quad p=-2', ''), (r'P\left(-2,\ -\dfrac{1}{2}\times(-2)+12\right)=(-2,\ 13)', '')]), FB(2), 46),
             step(4, 'O と P を通る直線', calc([(r'\text{傾き}=\dfrac{13}{-2}=-\dfrac{13}{2}\quad y=-\dfrac{13}{2}x', '')])),
             miss(['× AB の中点を通る直線にする → ○ それは △OAB の2等分。四角形なので △OAC の分も入れる']), q='⑷ O を通り四角形 OBAC を2等分する直線を求めよ。')
    return o


def blocks():
    return page(T, '本番 大問3 ⑴〜⑷ と同じ型', A, a_answers(), B, b_answers(), '大問3 全4問。時間のめやす 15分')
