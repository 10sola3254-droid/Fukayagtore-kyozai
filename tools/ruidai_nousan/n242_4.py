# -*- coding: utf-8 -*-
"""農三 2024 第2回 数学 大問4 の類題（正四角すい、底面の中点を結ぶ PQ、体積、OP の中点 R の四面体 R−PBQ）"""
from nc import *   # noqa

U = '大問4'
T = '農三 2024 第2回 数学 類題プリント　大問4'

A = [
    ('⑴', '中点連結定理：PQ は対角線 AC の半分',
     [('1辺6cm の正方形ABCDで，辺AB，BC の中点をそれぞれP，Qとします。PQ の長さを求めなさい。', 16, fig_sqpyr(1, 200, 190, R_=False), 32),
      ('1辺10cm の正方形ABCDで，辺AB，BC の中点をP，Qとします。PQ の長さを求めなさい。', 16)]),
    ('⑵', '正四角すいの高さ OH（△OAH で三平方）→ 体積',
     [('底面が1辺2cm の正方形で，側面の辺がすべて3cm の正四角すい O−ABCD の体積を求めなさい。', 24, fig_sqpyr(2, 200, 190, R_=False), 32),
      ('底面が1辺6cm の正方形で，側面の辺がすべて5cm の正四角すい O−ABCD の体積を求めなさい。', 24)]),
    ('⑶', 'OP の中点 R の高さは OH の半分 → 四面体 R−PBQ',
     [('⑵-1 の正四角すいで，P，Q は辺AB，BC の中点，R は OP の中点です。四面体 R−PBQ の体積を求めなさい。', 24, fig_sqpyr(3, 200, 190), 32),
      ('⑵-2 の正四角すいで，同じように四面体 R−PBQ の体積を求めなさい。', 24)]),
]


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', 'AC＝1辺×√2。PQ＝AC の半分')]
    o.append(apair(ac('⑴-1', Q['⑴-1'], m(r'3\sqrt2') + ' cm', calc([(r'AC=6\sqrt2', ''), (r'PQ=\dfrac{6\sqrt2}{2}=3\sqrt2', '')], 'sm')),
                   ac('⑴-2', Q['⑴-2'], m(r'5\sqrt2') + ' cm', calc([(r'PQ=\dfrac{10\sqrt2}{2}=5\sqrt2', '')], 'sm'))))
    o.append(akh('⑵', 'AH＝AC の半分。OH²＝OA²−AH²。体積＝⅓×底面積×OH'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], m(r'\dfrac{4\sqrt7}{3}') + ' cm³', calc([(r'AH=\dfrac{2\sqrt2}{2}=\sqrt2', ''), (r'OH=\sqrt{9-2}=\sqrt7', ''), (r'\dfrac{1}{3}\times4\times\sqrt7=\dfrac{4\sqrt7}{3}', '')], 'sm')),
                   ac('⑵-2', Q['⑵-2'], m(r'12\sqrt7') + ' cm³', calc([(r'AH=3\sqrt2', ''), (r'OH=\sqrt{25-18}=\sqrt7', ''), (r'\dfrac{1}{3}\times36\times\sqrt7=12\sqrt7', '')], 'sm'))))
    o.append(akh('⑶', '底面 △PBQ＝½×(1辺の半分)²。R の高さ＝OH の半分'))
    o.append(apair(ac('⑶-1', Q['⑶-1'], m(r'\dfrac{\sqrt7}{12}') + ' cm³', calc([(r'\triangle PBQ=\dfrac{1}{2}\times1\times1=\dfrac{1}{2}', ''), (r'\text{高さ}=\dfrac{\sqrt7}{2}', ''), (r'\dfrac{1}{3}\times\dfrac{1}{2}\times\dfrac{\sqrt7}{2}=\dfrac{\sqrt7}{12}', '')], 'sm')),
                   ac('⑶-2', Q['⑶-2'], m(r'\dfrac{3\sqrt7}{4}') + ' cm³', calc([(r'\triangle PBQ=\dfrac{1}{2}\times3\times3=\dfrac{9}{2}', ''), (r'\text{高さ}=\dfrac{\sqrt7}{2}', ''), (r'\dfrac{1}{3}\times\dfrac{9}{2}\times\dfrac{\sqrt7}{2}=\dfrac{3\sqrt7}{4}', '')], 'sm'))))
    return o


FB = lambda st=0: fig_sqpyr(st, 220, 210)
B = [
    ('右の図のように，1辺の長さが6cmの正方形ABCDを底面とし，OA＝OB＝OC＝OD＝9cmの正四角すいO−ABCDがある。辺AB，BCの中点をそれぞれP，Qとする。また，線分OPの中点をRとする。このとき，次の各問いに答えよ。<br><b>⑴</b> 線分PQの長さを求めよ。', 14, FB(), 42),
    ('正四角すいO−ABCDの体積を求めよ。', 22),
    ('四面体R−PBQの体積を求めよ。', 24),
]


def b_answers():
    o = []
    QQ = '1辺6cm の正方形 ABCD が底面、OA＝OB＝OC＝OD＝9cm の正四角すい。P，Q は AB，BC の中点、R は OP の中点。'

    def blk(no, ttl, ans, *parts, kt=None, q=''):
        return bk(U, no, ttl, QQ + q, ans, *parts, fig=FB(), fw=34, kt=kt)
    o += blk('⑴', ('空間図形', '中点連結定理'), m(r'3\sqrt2') + ' cm',
             step(1, 'PQ は AC の半分', calc([(r'AC=6\sqrt2', '正方形の対角線'), (r'PQ=\dfrac{6\sqrt2}{2}=3\sqrt2', '△BAC で中点連結定理')]), FB(1), 36), q='⑴ PQ を求めよ。')
    o += blk('⑵', ('空間図形', '正四角すいの体積'), m(r'36\sqrt7') + ' cm³',
             step(1, '高さ OH（H は底面の中心）', calc([(r'AH=\dfrac{6\sqrt2}{2}=3\sqrt2', 'AC の半分'), (r'OH=\sqrt{9^2-(3\sqrt2)^2}=\sqrt{81-18}=\sqrt{63}=3\sqrt7', '△OAH で三平方')]), FB(2), 36),
             step(2, '体積', calc([(r'\dfrac{1}{3}\times6\times6\times3\sqrt7=36\sqrt7', '')])),
             miss(['× 側面の辺 9 を高さに使う → ○ 高さは底面に垂直な OH']), q='⑵ 体積を求めよ。')
    o += blk('⑶', ('空間図形', '四面体の体積'), m(r'\dfrac{9\sqrt7}{4}') + ' cm³',
             step(1, '底面 △PBQ', calc([(r'PB=BQ=3,\ \angle PBQ=90^\circ', ''), (r'\triangle PBQ=\dfrac{1}{2}\times3\times3=\dfrac{9}{2}', '')])),
             step(2, 'R の高さ', calc([(r'\dfrac{1}{2}\times3\sqrt7=\dfrac{3\sqrt7}{2}', 'R は OP の中点 → 高さは OH の半分')]), FB(3), 36),
             step(3, '体積', calc([(r'\dfrac{1}{3}\times\dfrac{9}{2}\times\dfrac{3\sqrt7}{2}=\dfrac{9\sqrt7}{4}', '')])),
             miss(['× 高さを OH のまま使う → ○ R は OP のまん中なので高さも半分']), q='⑶ 四面体 R−PBQ の体積を求めよ。')
    return o


def blocks():
    return page(T, '本番 大問4 ⑴〜⑶ と同じ型', A, a_answers(), B, b_answers(), '大問4 全3問。時間のめやす 12分')
