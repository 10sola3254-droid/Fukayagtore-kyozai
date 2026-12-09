# -*- coding: utf-8 -*-
"""農三 2026 第2回 数学 大問4 の類題（直方体、AC の中点 P、CG 上の Q で ∠EPQ＝90°、△CPQ、三角すい F-CPQ）"""
from nc import *   # noqa

U = '大問4'
T = '農三 2026 第2回 数学 類題プリント　大問4'
R2 = 2 ** 0.5

A = [
    ('⑴', '底面の対角線 AC と、その半分 CP',
     [('直方体 ABCD−EFGH で AB＝AD＝6cm です。AC の中点を P とするとき，CP の長さを求めなさい。', 18, fig_box(6, 6, 7), 34),
      ('直方体 ABCD−EFGH で AB＝6cm，AD＝8cm です。AC の中点を P とするとき，CP の長さを求めなさい。', 18, fig_box(6, 8, 7), 34)]),
    ('⑵', '∠EPQ＝90° → △EAP ∽ △PCQ（断面の長方形 AEGC で考える）',
     [('AB＝AD＝4cm，AE＝8cm の直方体で，P は AC の中点，Q は辺 CG 上で ∠EPQ＝90° です。CQ の長さを求めなさい。', 30, fig_sect(2 * R2, 8, 1), 36),
      ('AB＝AD＝6cm，AE＝9cm の直方体で，P は AC の中点，Q は辺 CG 上で ∠EPQ＝90° です。CQ の長さを求めなさい。', 30, fig_sect(3 * R2, 9, 2), 36)]),
    ('⑶', '直角三角形 CPQ の面積',
     [('⑵-1 の直方体で，△CPQ の面積を求めなさい。', 14), ('⑵-2 の直方体で，△CPQ の面積を求めなさい。', 14)]),
    ('⑷', '三角すい F−CPQ：底面 △CPQ、高さは F から面 AEGC までの距離',
     [('⑵-1 の直方体で，三角すい F−CPQ の体積を求めなさい。', 26, fig_box(4, 4, 8, 1, 4), 34),
      ('⑵-2 の直方体で，三角すい F−CPQ の体積を求めなさい。', 26, fig_box(6, 6, 9, 2, 4), 34)]),
]


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', '正方形の対角線は 1辺×√2、長方形は三平方')]
    o.append(apair(ac('⑴-1', Q['⑴-1'], m(r'3\sqrt2\ \text{cm}'), calc([(r'AC=6\sqrt2', '正方形の対角線'), (r'CP=\dfrac{6\sqrt2}{2}=3\sqrt2', '')], 'sm')),
                   ac('⑴-2', Q['⑴-2'], m(r'5\ \text{cm}'), calc([(r'AC=\sqrt{6^2+8^2}=10', ''), (r'CP=\dfrac{10}{2}=5', '')], 'sm'))))
    o.append(akh('⑵', 'AE：AP ＝ PC：CQ（相似な直角三角形）'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], m(r'1\ \text{cm}'), calc([(r'AP=PC=2\sqrt2', ''), (r'8:2\sqrt2=2\sqrt2:CQ', ''), (r'8\,CQ=8\quad CQ=1', '内側の積 ＝ 外側の積')], 'sm'), fig_sect(2 * R2, 8, 1, 1), 60),
                   ac('⑵-2', Q['⑵-2'], m(r'2\ \text{cm}'), calc([(r'AP=PC=3\sqrt2', ''), (r'9:3\sqrt2=3\sqrt2:CQ', ''), (r'9\,CQ=18\quad CQ=2', '')], 'sm'), fig_sect(3 * R2, 9, 2, 1), 60)))
    o.append(akh('⑶', '∠PCQ＝90° → 1/2 × CP × CQ'.replace('1/2 × ', '2分の1 × ')))
    o.append(apair(ac('⑶-1', Q['⑶-1'], m(r'\sqrt2\ \text{cm}^2'), calc([(r'\dfrac{1}{2}\times2\sqrt2\times1=\sqrt2', '')])),
                   ac('⑶-2', Q['⑶-2'], m(r'3\sqrt2\ \text{cm}^2'), calc([(r'\dfrac{1}{2}\times3\sqrt2\times2=3\sqrt2', '')]))))
    o.append(akh('⑷', 'F から面 AEGC への垂線は FM（M は EG の中点）。FM ＝ 対角線 FH の半分'))
    o.append(apair(ac('⑷-1', Q['⑷-1'], m(r'\dfrac{4}{3}\ \text{cm}^3'), calc([(r'FM=\dfrac{4\sqrt2}{2}=2\sqrt2', '底面の対角線の半分'), (r'\dfrac{1}{3}\times\sqrt2\times2\sqrt2=\dfrac{4}{3}', '')], 'sm')),
                   ac('⑷-2', Q['⑷-2'], m(r'6\ \text{cm}^3'), calc([(r'FM=\dfrac{6\sqrt2}{2}=3\sqrt2', ''), (r'\dfrac{1}{3}\times3\sqrt2\times3\sqrt2=6', '')], 'sm'))))
    return o


Q0 = '右の図のように，AB＝AD＝6cm，AE＝12cmの直方体があり，点Pは線分ACの中点である。また，辺CG上に∠EPQ＝90°となるように点Qをとる。このとき，次の各問いに答えよ。'
B = [
    (Q0 + '<br><b>⑴</b> 線分CPの長さを求めよ。', 16, fig_box(6, 6, 12), 44),
    ('線分CQの長さを求めよ。', 26),
    ('△CPQの面積を求めよ。', 16),
    ('三角すいF−CPQの体積を求めよ。', 24),
]


def b_answers():
    o = []
    QQ = '直方体 ABCD−EFGH，AB＝AD＝6cm，AE＝12cm，P は AC の中点，Q は辺 CG 上で ∠EPQ＝90°。'

    def blk(no, ttl, ans, *parts, kt=None, q=''):
        return bk(U, no, ttl, QQ + q, ans, *parts, fig=fig_box(6, 6, 12, 1.5, 0), fw=40, kt=kt)
    o += blk('⑴', ('空間図形', '底面の対角線'), m(r'3\sqrt2\ \text{cm}'),
             step(1, 'AC は1辺6cmの正方形の対角線', calc([(r'AC=6\sqrt2', '1：1：√2'), (r'CP=\dfrac{AC}{2}=3\sqrt2', '')]), fig_box(6, 6, 12, None, 1), 42), q='⑴ CP を求めよ。')
    o += blk('⑵', ('空間図形', '∠EPQ＝90° と相似'), m(r'\dfrac{3}{2}\ \text{cm}'),
             step(1, '長方形 AEGC を取り出す', '<p>E，P，Q はすべて面 AEGC の上。この面だけをかくと右の図。</p>', fig_sect(3 * R2, 12, 1.5), 50),
             step(2, '△EAP ∽ △PCQ', calc([(r'\angle EAP=\angle PCQ=90^\circ', ''), (r'\angle AEP=90^\circ-\angle APE=\angle CPQ', '∠EPQ＝90° なので'), ]), fig_sect(3 * R2, 12, 1.5, 1), 50),
             step(3, '比の式', calc([(r'AE:AP=PC:CQ', ''), (r'12:3\sqrt2=3\sqrt2:CQ', ''), (r'12\,CQ=18\quad CQ=\dfrac{3}{2}', '')])),
             q='⑵ CQ を求めよ。')
    o += blk('⑶', ('空間図形', '△CPQ の面積'), m(r'\dfrac{9\sqrt2}{4}\ \text{cm}^2'),
             step(1, '∠PCQ＝90°（CG は底面に垂直）', calc([(r'\dfrac{1}{2}\times CP\times CQ=\dfrac{1}{2}\times3\sqrt2\times\dfrac{3}{2}=\dfrac{9\sqrt2}{4}', '')]), fig_box(6, 6, 12, 1.5, 3), 42), q='⑶ △CPQ の面積を求めよ。')
    o += blk('⑷', ('空間図形', '三角すいの体積'), m(r'\dfrac{9}{2}\ \text{cm}^3'),
             step(1, '高さ ＝ F から面 AEGC までの距離 FM', '<p>FH は EG と垂直に交わり，M（EG の中点）で2等分される。FM は面 AEGC に垂直。</p>' + calc([(r'FM=\dfrac{FH}{2}=\dfrac{6\sqrt2}{2}=3\sqrt2', '')]), fig_box(6, 6, 12, 1.5, 4), 44),
             step(2, '体積', calc([(r'\dfrac{1}{3}\times\dfrac{9\sqrt2}{4}\times3\sqrt2=\dfrac{9\times3\times2}{12}=\dfrac{9}{2}', '')])),
             miss(['× 高さを FG（6cm）にする → ○ 面 AEGC に垂直な線分 FM を使う']),
             kt=['三角すいの体積 ＝ 底面積 × 高さ × 3分の1', '底面を「△CPQ」にすると、高さは F から面 AEGC への距離'], q='⑷ 三角すい F−CPQ の体積を求めよ。')
    return o


def blocks():
    return page(T, '本番 大問4 ⑴〜⑷ と同じ型', A, a_answers(), B, b_answers(), '大問4 全4問。時間のめやす 15分')
