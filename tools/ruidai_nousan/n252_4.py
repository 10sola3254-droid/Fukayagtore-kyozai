# -*- coding: utf-8 -*-
"""農三 2025 第2回 数学 大問4 の類題（∠ABC＝90° の三角柱、CG＋GD の最小（展開図）、三角すい G−DEF の体積）"""
from nc import *   # noqa

U = '大問4'
T = '農三 2025 第2回 数学 類題プリント　大問4'
bg = lambda ab, bc, ad: ad * bc / (ab + bc)
PR = lambda ab, bc, ad, st=0, g=True, w=200, h=200: fig_tri_prism(ab, bc, ad, bg(ab, bc, ad) if g else None, st, w, h)

A = [
    ('⑴', '三角柱の体積 ＝ 底面積（直角三角形）× 高さ',
     [('∠ABC＝90°，AB＝3，BC＝4，AD＝5 の三角柱 ABC−DEF の体積を求めなさい。', 14, PR(3, 4, 5, g=False), 30),
      ('∠ABC＝90°，AB＝6，BC＝5，AD＝8 の三角柱 ABC−DEF の体積を求めなさい。', 14)]),
    ('⑵', '側面を通る最短の線 → 展開図で一直線（三平方）',
     [('∠ABC＝90°，AB＝2，BC＝4，AD＝8 の三角柱 ABC−DEF で，辺 BE 上に点 G をとります。CG＋GD の長さが最小になるとき，その値を求めなさい。', 26, PR(2, 4, 8), 30),
      ('∠ABC＝90°，AB＝3，BC＝6，AD＝9 の三角柱 ABC−DEF で，同じように CG＋GD の最小の値を求めなさい。', 26)]),
    ('⑶', '最短のときの G の位置（相似）→ 三角すい G−DEF の体積',
     [('⑵-1 のとき，三角すい G−DEF の体積を求めなさい。', 26), ('⑵-2 のとき，三角すい G−DEF の体積を求めなさい。', 26)]),
]


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', '底面 △ABC は直角三角形 → ½×AB×BC。それに高さ AD をかける')]
    o.append(apair(ac('⑴-1', Q['⑴-1'], '30', calc([(r'\dfrac{1}{2}\times3\times4\times5=30', '')], 'sm')),
                   ac('⑴-2', Q['⑴-2'], '120', calc([(r'\dfrac{1}{2}\times6\times5\times8=120', '')], 'sm'))))
    o.append(akh('⑵', '面 ABED と面 BCFE を BE で開いて、C と D を直線で結ぶ'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], '10', calc([(r'\text{横}=AB+BC=2+4=6', ''), (r'\text{縦}=AD=8', ''), (r'\sqrt{6^2+8^2}=\sqrt{100}=10', '')], 'sm') + '<div style="width:34mm;margin:1mm auto 0">%s</div>' % fig_net(2, 4, 8, 1, 200, 200)),
                   ac('⑵-2', Q['⑵-2'], m(r'9\sqrt2'), calc([(r'\text{横}=3+6=9,\ \text{縦}=9', ''), (r'\sqrt{9^2+9^2}=\sqrt{162}=9\sqrt2', '')], 'sm') + '<div style="width:34mm;margin:1mm auto 0">%s</div>' % fig_net(3, 6, 9, 1, 200, 200))))
    o.append(akh('⑶', '展開図で △GBC ∽ △GED → BG：GE＝BC：ED。体積は ⅓×△DEF×GE'))
    o.append(apair(ac('⑶-1', Q['⑶-1'], m(r'\dfrac{32}{9}'), calc([(r'BG:GE=4:2=2:1', ''), (r'GE=8\times\dfrac{1}{3}=\dfrac{8}{3}', ''), (r'\dfrac{1}{3}\times\left(\dfrac{1}{2}\times2\times4\right)\times\dfrac{8}{3}=\dfrac{32}{9}', '')], 'sm')),
                   ac('⑶-2', Q['⑶-2'], '9', calc([(r'BG:GE=6:3=2:1', ''), (r'GE=9\times\dfrac{1}{3}=3', ''), (r'\dfrac{1}{3}\times\left(\dfrac{1}{2}\times3\times6\right)\times3=9', '')], 'sm'))))
    return o


FB = lambda st=0: PR(6, 9, 10, st, w=210, h=210)
B = [
    ('右の図のように，AB＝6，BC＝9，AD＝10，∠ABC＝90°の三角柱ABC−DEFがある。辺BE上に点Gをとるとき，次の各問いに答えよ。<br><b>⑴</b> 三角柱ABC−DEFの体積を求めよ。', 16, FB(), 46),
    ('CG＋GDの長さが最小になるとき，その値を求めよ。', 26),
    ('⑵のとき，三角すいG−DEFの体積を求めよ。', 26),
]


def b_answers():
    o = []
    QQ = 'AB＝6，BC＝9，AD＝10，∠ABC＝90° の三角柱 ABC−DEF。辺 BE 上に点 G。'

    def blk(no, ttl, ans, *parts, kt=None, q=''):
        return bk(U, no, ttl, QQ + q, ans, *parts, fig=FB(), fw=40, kt=kt)
    o += blk('⑴', ('空間図形', '三角柱の体積'), '270',
             step(1, '底面積 × 高さ', calc([(r'\triangle ABC=\dfrac{1}{2}\times6\times9=27', '∠ABC＝90°'), (r'27\times10=270', '')])),
             miss(['× ½ を忘れて 540 → ○ 底面は三角形']), q='⑴ 体積を求めよ。')
    o += blk('⑵', ('空間図形', '展開図で最短'), m(r'5\sqrt{13}'),
             step(1, '面 ABED と面 BCFE を開く', '<p>C から BE を通って D へ行く線は、2つの側面を1枚に開くと <b class="r">C と D を結ぶ直線</b> のとき最短。</p>', fig_net(6, 9, 10, 1, 230, 150), 52),
             step(2, '三平方', calc([(r'\text{横}=AB+BC=6+9=15', ''), (r'\text{縦}=AD=10', ''), (r'\sqrt{15^2+10^2}=\sqrt{325}=5\sqrt{13}', '325＝25×13')])),
             miss(['× 立体のまま CE＋ED などを足す → ○ 展開図で一直線']), q='⑵ CG＋GD の最小の値を求めよ。')
    o += blk('⑶', ('空間図形', '相似と三角すいの体積'), '36',
             step(1, '展開図で △GBC ∽ △GED', calc([(r'BG:GE=BC:ED=9:6=3:2', '錯角が等しい・対頂角'), (r'GE=10\times\dfrac{2}{5}=4', '')]), fig_net(6, 9, 10, 1, 230, 150), 52),
             step(2, '三角すい G−DEF', calc([(r'\triangle DEF=\triangle ABC=27', ''), (r'\dfrac{1}{3}\times27\times4=36', '底面 △DEF、高さ GE')]), FB(2), 40),
             miss(['× GE を BG（＝6）にする → ○ 高さは底面 DEF から G までの GE']), q='⑶ 三角すい G−DEF の体積を求めよ。')
    return o


def blocks():
    return page(T, '本番 大問4 ⑴〜⑶ と同じ型', A, a_answers(), B, b_answers(), '大問4 全3問。時間のめやす 12分')
