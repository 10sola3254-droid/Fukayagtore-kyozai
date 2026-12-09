# -*- coding: utf-8 -*-
"""農三 2024 第1回 数学 大問4 の類題（円周を12等分する点、接線と直線の交点 P、斜辺を軸に回転した立体、四角形 − おうぎ形）"""
from nc import *   # noqa

U = '大問4'
T = '農三 2024 第1回 数学 類題プリント　大問4'
R3 = 3 ** 0.5

A = [
    ('⑴', '円周を12等分 → 1つの弧の中心角30°、円周角15°',
     [('右の図の点A〜Lは円周を12等分する点です。∠KDJ の大きさを求めなさい。', 16, fig_12('K', 0, 220, 200, False), 34),
      ('円周を12等分する点A〜L（右の図と同じ並び）で，∠LDJ の大きさを求めなさい。', 16)]),
    ('⑵', '30°・60°・90° と 45°・45°・90° の直角三角形の辺の比',
     [('∠PJD＝90°，∠PDJ＝30°，DJ＝6 の直角三角形 PDJ で，PD の長さを求めなさい。', 18, fig_rot(2 * R3, 6, 0, ('6', '', '')), 34),
      ('∠PJD＝90°，∠PDJ＝45°，DJ＝8 の直角三角形 PDJ で，PD の長さを求めなさい。', 18)]),
    ('⑶', '斜辺を軸に回転 → 2つの円すい（底面の半径は J から斜辺への垂線）',
     [('∠PJD＝90°，DJ＝4，PJ＝3，PD＝5 の直角三角形 PDJ を，直線 PD を軸として1回転させてできる立体の体積を求めなさい。', 26, fig_rot(3, 4, 0, ('4', '3', '5')), 34),
      ('∠PJD＝90°，∠PDJ＝30°，DJ＝6 の直角三角形 PDJ を，直線 PD を軸として1回転させてできる立体の体積を求めなさい。', 26)]),
    ('⑷', 'かげの部分 ＝ 四角形 − おうぎ形',
     [('点Pから半径4の円Oに2本の接線をひき，接点をJ，Lとします。∠JOL＝90°のとき，線分PJ，PLと弧JLで囲まれたかげの部分の面積を求めなさい。', 22, fig_kite(90, 0, '4', 190, 170), 32),
      ('同じように半径3の円Oで ∠JOL＝120°のとき，かげの部分の面積を求めなさい。', 22, fig_kite(120, 0, '3', 190, 170), 32)]),
]


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', '中心角 ＝ 360°÷12 の分数でなく、30°×弧の数。円周角はその半分'.replace(' ＝ 360°÷12 の分数でなく、30°×弧の数', '：1つの弧は 30°'))]
    o.append(apair(ac('⑴-1', Q['⑴-1'], '15°', calc([(r'\text{弧 JK}：\text{1つ分}\to\text{中心角}\ 30^\circ', ''), (r'\angle KDJ=\dfrac{30^\circ}{2}=15^\circ', '円周角は中心角の半分')], 'sm')),
                   ac('⑴-2', Q['⑴-2'], '30°', calc([(r'\text{弧 JL}：\text{2つ分}\to60^\circ', ''), (r'\angle LDJ=\dfrac{60^\circ}{2}=30^\circ', '')], 'sm'))))
    o.append(akh('⑵', '30°の直角三角形 1：2：√3、45°の直角三角形 1：1：√2'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], m(r'4\sqrt3'), calc([(r'DJ:PD=\sqrt3:2', ''), (r'PD=6\times\dfrac{2}{\sqrt3}=\dfrac{12}{\sqrt3}=4\sqrt3', '有理化')], 'sm')),
                   ac('⑵-2', Q['⑵-2'], m(r'8\sqrt2'), calc([(r'DJ:PD=1:\sqrt2', ''), (r'PD=8\sqrt2', '')], 'sm'))))
    o.append(akh('⑶', 'JH＝DJ×PJ を PD でわる（面積2通り）。体積 ＝ ⅓×π×JH²×PD'))
    o.append(apair(ac('⑶-1', Q['⑶-1'], m(r'\dfrac{48}{5}\pi'), calc([(r'5\times JH=4\times3\quad JH=\dfrac{12}{5}', '△PDJ の面積×2'), (r'\dfrac{1}{3}\pi\times\dfrac{144}{25}\times5=\dfrac{48}{5}\pi', '2つの円すいの高さの和＝PD')], 'sm') + below(fig_rot(3, 4, 1), 36)),
                   ac('⑶-2', Q['⑶-2'], m(r'12\sqrt3\pi'), calc([(r'PJ=2\sqrt3,\ PD=4\sqrt3', ''), (r'JH=\dfrac{6\times2\sqrt3}{4\sqrt3}=3', ''), (r'\dfrac{1}{3}\pi\times9\times4\sqrt3=12\sqrt3\pi', '')], 'sm'))))
    o.append(akh('⑷', '接線 ⊥ 半径。四角形 OJPL の面積からおうぎ形 OJL をひく'))
    o.append(apair(ac('⑷-1', Q['⑷-1'], m(r'16-4\pi'), calc([(r'OJPL\ \text{は正方形}\quad4\times4=16', ''), (r'\pi\times4^2\times\dfrac{90}{360}=4\pi', ''), (r'16-4\pi', '')], 'sm') + below(fig_kite(90, 1, '4', 190, 170), 30)),
                   ac('⑷-2', Q['⑷-2'], m(r'9\sqrt3-3\pi'), calc([(r'\angle JOP=60^\circ\quad PJ=3\sqrt3', '1：2：√3'), (r'OJPL=2\times\dfrac{1}{2}\times3\times3\sqrt3=9\sqrt3', ''), (r'\pi\times9\times\dfrac{120}{360}=3\pi', '')], 'sm') + below(fig_kite(120, 1, '3', 190, 170), 30))))
    return o


FB = lambda st=0, w=240, h=250: fig_12('A', st, w, h)
B = [
    ('右の図の点AからLは，半径6の円の円周を12等分する点で，点Pは点Jにおける円の接線と直線DAの交点である。このとき，次の各問いに答えよ。<br><b>⑴</b> ∠PDJの大きさを求めよ。', 14, FB(), 42),
    ('線分PDの長さを求めよ。', 16),
    ('△PDJを直線PDを軸として1回転させてできる立体の体積を求めよ。', 22),
    ('線分PA，PJと弧JAで囲まれた影のついた部分の面積を求めよ。ただし，弧JA は点Kを通る弧とする。', 24),
]


def b_answers():
    o = []
    QQ = '点A〜Lは半径6の円の円周を12等分する点。点Pは J における接線と直線 DA の交点。'

    def blk(no, ttl, ans, *parts, kt=None, q=''):
        return bk(U, no, ttl, QQ + q, ans, *parts, fig=FB(), fw=36, kt=kt)
    o += blk('⑴', ('円', '円周角'), '45°',
             step(1, '弧 JA の中心角', calc([(r'J\to K\to L\to A：3\ \text{つ分}', ''), (r'30^\circ\times3=90^\circ', '1つ分は 30°')])),
             step(2, '円周角は半分', calc([(r'\angle PDJ=\angle ADJ=\dfrac{90^\circ}{2}=45^\circ', '')]), FB(1), 40), q='⑴ ∠PDJ を求めよ。')
    o += blk('⑵', ('三平方の定理', '直角二等辺三角形'), m(r'12\sqrt2'),
             step(1, '△PDJ の形', calc([(r'\angle PJD=90^\circ', '接線 ⊥ 半径（直径 DJ）'), (r'\angle PDJ=45^\circ', '⑴'), (r'DJ=12', '直径')])),
             step(2, '1：1：√2', calc([(r'PD=12\sqrt2', 'PJ＝DJ＝12')])), q='⑵ PD を求めよ。')
    o += blk('⑶', ('空間図形', '回転体の体積'), m(r'288\sqrt2\pi'),
             step(1, '2つの円すいができる', '<p>J から PD に垂線 JH をひく。JH が回転して底面の円になり、D 側と P 側の2つの円すいができる。高さの和は DH＋HP＝PD。</p>', fig_rot(12, 12, 1, ('12', '12', '')), 40),
             step(2, 'JH（面積を2通りに）', calc([(r'PD\times JH=DJ\times PJ', ''), (r'12\sqrt2\times JH=144\quad JH=\dfrac{144}{12\sqrt2}=6\sqrt2', '')])),
             step(3, '体積', calc([(r'\dfrac{1}{3}\pi\times(6\sqrt2)^2\times12\sqrt2', ''), (r'=\dfrac{1}{3}\pi\times72\times12\sqrt2=288\sqrt2\pi', '')])),
             miss(['× 底面の半径を DJ や PJ にする → ○ 軸 PD からいちばん遠い点 J までの距離 JH']), q='⑶ PD を軸に1回転した立体の体積を求めよ。')
    o += blk('⑷', ('円', '四角形 − おうぎ形'), m(r'54-9\pi'),
             step(1, '四角形 OJPA（台形）', calc([(r'OA=6,\ JP=12,\ OJ=6', 'OA ∥ JP（どちらも OJ に垂直）'), (r'\dfrac{(6+12)\times6}{2}=54', '')]), FB(2), 40),
             step(2, 'おうぎ形 OJA をひく', calc([(r'\pi\times6^2\times\dfrac{90}{360}=9\pi', ''), (r'54-9\pi', '')])),
             miss(['× 三角形 PDJ からひこうとして長くなる → ○ 中心 O を結んで 四角形 − おうぎ形']), q='⑷ かげの部分の面積を求めよ。')
    return o


def blocks():
    return page(T, '本番 大問4 ⑴〜⑷ と同じ型', A, a_answers(), B, b_answers(), '大問4 全4問。時間のめやす 15分')
