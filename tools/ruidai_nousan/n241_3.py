# -*- coding: utf-8 -*-
"""農三 2024 第1回 数学 大問3 の類題（上に開く①と下に開く②、直線 BO と①の交点 C、△AOC＝△BOP となる y 軸上の点 P）"""
from nc import *   # noqa

U = '大問3'
T = '農三 2024 第1回 数学 類題プリント　大問3'


def F(b_, s_, t_, st=0, w=240, h=250):
    """①y＝b x²、A・B は x＝s、C は x＝−t。st1=直線 AC と切片、2=△BOP"""
    C_ = (-t_, b_ * t_ * t_)
    m_ = -b_ * t_
    B_ = (s_, m_ * s_)
    a_ = m_ / s_
    A_ = (s_, b_ * s_ * s_)
    k = b_ * s_ * t_
    p = -k * (s_ + t_) * t_ / t_ if False else -b_ * t_ * (s_ + t_)
    xr = (-t_ - 1.2, s_ + 1.4)
    yr = (min(B_[1], p) - 1, max(C_[1], A_[1]) + 1)
    pts = [(A_[0], A_[1], 'A', 12, 0), (B_[0], B_[1], 'B', 12, 6), (C_[0], C_[1], 'C', -12, -2)]
    segs = [(C_, B_, '#000', 1.6), ((s_, 0), A_, '#888', 1), ((s_, 0), B_, '#888', 1), ((-t_, 0), C_, '#888', 1)]
    polys = []
    if st >= 1:
        polys.append(([(0, 0), A_, C_], '#bbdefb'))
        segs += [(A_, C_, BLU, 2), ((0, 0), A_, '#000', 1.2)]
        pts.append((0, k, '', 0, 0))
    if st >= 2:
        polys.append(([(0, 0), B_, (0, p)], '#ffe0b2'))
        segs += [(B_, (0, p), ORG, 2)]
        pts.append((0, p, 'P', -12, 4))
    return fig_par(b_, xr, yr, pts, segs, polys, [], w, h, extra_curves=(a_,))


F1 = lambda st=0: F(0.5, 2, 4, st)
F2 = lambda st=0: F(1 / 3, 3, 6, st)
FB = lambda st=0: F(0.5, 4, 2, st)

A = [
    ('⑴', '直線 OC の傾き → 同じ直線上の B の y 座標',
     [(r'放物線 \(y=\dfrac{1}{2}x^2\) 上の点Cの \(x\) 座標は −4 です。直線 OC 上で \(x\) 座標が2の点Bの \(y\) 座標を求めなさい。', 20, F1(), 34),
      (r'放物線 \(y=\dfrac{1}{3}x^2\) 上の点Cの \(x\) 座標は −6 です。直線 OC 上で \(x\) 座標が3の点Bの \(y\) 座標を求めなさい。', 20)]),
    ('⑵', 'B が ② y＝ax² の上 → a',
     [(r'⑴-1 の点Bが放物線 \(y=ax^2\) 上にあるとき，\(a\) の値を求めなさい。', 14), (r'⑴-2 の点Bが放物線 \(y=ax^2\) 上にあるとき，\(a\) の値を求めなさい。', 14)]),
    ('⑶', '△AOC の面積（y 軸で2つに分ける）＝ △BOP（底辺 OP、高さ B の x 座標）',
     [(r'⑴-1 で，\(y=\dfrac{1}{2}x^2\) 上の \(x\) 座標が2の点をAとします。\(y\) 軸上の負の部分に点Pをとり，△AOC＝△BOP となるとき，Pの \(y\) 座標を求めなさい。', 28, F1(2), 34),
      (r'⑴-2 で，\(y=\dfrac{1}{3}x^2\) 上の \(x\) 座標が3の点をAとします。同じように △AOC＝△BOP となる点Pの \(y\) 座標を求めなさい。', 28)]),
]


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', 'C の座標 → 原点を通る直線 y＝mx の傾き m → B の y')]
    o.append(apair(ac('⑴-1', Q['⑴-1'], '−4', calc([(r'C(-4,\ 8)', '1/2×16'), (r'm=\dfrac{8}{-4}=-2\quad y=-2x', ''), (r'y=-2\times2=-4', '')], 'sm')),
                   ac('⑴-2', Q['⑴-2'], '−6', calc([(r'C(-6,\ 12)', ''), (r'm=\dfrac{12}{-6}=-2', ''), (r'y=-2\times3=-6', '')], 'sm'))))
    o.append(akh('⑵', 'B(2, −4) を y＝ax² に代入'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], m('a=-1'), calc([(r'-4=a\times4\quad a=-1', '')], 'sm')),
                   ac('⑵-2', Q['⑵-2'], m(r'a=-\dfrac{2}{3}'), calc([(r'-6=a\times9\quad a=-\dfrac{6}{9}=-\dfrac{2}{3}', '')], 'sm'))))
    o.append(akh('⑶', '△AOC：直線 AC の切片を底辺に、左右の幅をたして高さに'))
    o.append(apair(ac('⑶-1', Q['⑶-1'], '−12', calc([(r'A(2,\ 2),\ C(-4,\ 8)', ''), (r'AC：y=-x+4', '傾き (2−8)/(2+4)'), (r'\triangle AOC=\dfrac{1}{2}\times4\times(2+4)=12', ''), (r'\triangle BOP=\dfrac{1}{2}\times OP\times2=12', ''), (r'OP=12\quad P(0,\ -12)', '')], 'sm')),
                   ac('⑶-2', Q['⑶-2'], '−18', calc([(r'A(3,\ 3),\ C(-6,\ 12)', ''), (r'AC：y=-x+6', ''), (r'\triangle AOC=\dfrac{1}{2}\times6\times9=27', ''), (r'\dfrac{1}{2}\times OP\times3=27\quad OP=18', '')], 'sm'))))
    return o


B = [
    (r'右の図のように，放物線 \(y=\dfrac{1}{2}x^2\)……①，\(y=ax^2\ (a<0)\)……②がある。①，②上の \(x\) 座標が4である点をそれぞれA，Bとする。点Bと原点を結んだ直線と，①との原点以外の交点をCとする。点Cの \(x\) 座標が −2 であるとき，次の各問いに答えよ。<br><b>⑴</b> 点Bの \(y\) 座標を求めよ。', 14, FB(), 46),
    (r'\(a\) の値を求めよ。', 14),
    (r'\(y\) 軸上に \(y\) 座標が負である点Pをとる。△AOCと△BOPの面積が等しくなるとき，点Pの \(y\) 座標を求めよ。', 24),
]


def b_answers():
    o = []
    QQ = r'①\(y=\dfrac{1}{2}x^2\)，②\(y=ax^2\ (a<0)\)。A，B は x 座標 4。直線 BO と①の交点 C の x 座標は −2。'

    def blk(no, ttl, ans, *parts, kt=None, q=''):
        return bk(U, no, ttl, QQ + q, ans, *parts, fig=FB(), fw=32, kt=kt)
    o += blk('⑴', ('関数 y＝ax²', '原点を通る直線'), '−4',
             step(1, 'C の座標', calc([(r'y=\dfrac{1}{2}\times(-2)^2=2\quad C(-2,\ 2)', '')])),
             step(2, '直線 OC（＝直線 OB）', calc([(r'\text{傾き}=\dfrac{2}{-2}=-1\quad y=-x', '')])),
             step(3, 'B は x＝4', calc([(r'y=-4', '')])),
             miss(['× B を①の上の点と考えて 8 → ○ B は②の上、そして直線 OC の上']), q='⑴ B の y 座標を求めよ。')
    o += blk('⑵', ('関数 y＝ax²', '点を代入'), m(r'a=-\dfrac{1}{4}'),
             step(1, 'B(4, −4) を②に代入', calc([(r'-4=a\times16\quad a=-\dfrac{4}{16}=-\dfrac{1}{4}', '')])), q='⑵ a を求めよ。')
    o += blk('⑶', ('関数 y＝ax²', '面積が等しい点'), '−6',
             step(1, 'A と直線 AC', calc([(r'A(4,\ 8)', '1/2×16'), (r'\text{傾き}=\dfrac{8-2}{4-(-2)}=1', ''), (r'8=4+b\quad b=4\quad AC：y=x+4', '')]), FB(1), 36),
             step(2, '△AOC（y 軸で2つに分ける）', calc([(r'\dfrac{1}{2}\times4\times\{4-(-2)\}=12', '底辺＝切片 4、高さ＝左右の幅 6')])),
             step(3, '△BOP＝12', calc([(r'\dfrac{1}{2}\times OP\times4=12', '底辺 OP、高さ＝B の x 座標 4'), (r'OP=6\quad P(0,\ -6)', '')]), FB(2), 36),
             miss(['× △BOP の高さを B の y 座標から考える → ○ 底辺 OP が y 軸の上なので、高さは B の x 座標 4']), q='⑶ △AOC＝△BOP となる P の y 座標を求めよ。')
    return o


def blocks():
    return page(T, '本番 大問3 ⑴〜⑶ と同じ型', A, a_answers(), B, b_answers(), '大問3 全3問。時間のめやす 12分')
