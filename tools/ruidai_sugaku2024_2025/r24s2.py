# -*- coding: utf-8 -*-
"""2024 学校選択 大問2 の類題（本番：⑴ 台形の頂点Pの作図（AB：PC＝2：3）　⑵ 角が90°になることの証明）"""
from common import *   # noqa
import kit
from kit import L, PURPLE
import r24g2 as G

U = '大問2'
T = '2024 数学（学校選択）類題プリント　大問2'
H_ = kit.inter(G.ED, G.EC, G.EA, G.EB)


def fig_f(stage=0):
    A, B, C, D, E, F = G.EA, G.EB, G.EC, G.ED, G.EE, G.EF
    s = ''
    if stage == 1:
        s += poly([A, D, C], '#bbdefb', BLU, 1.4, 0.5) + poly([A, B, E], '#ffe082', ORG, 1.4, 0.5)
    if stage == 2:
        s += poly([A, D, H_], '#bbdefb', BLU, 1.4, 0.7) + poly([F, B, H_], '#ffe082', ORG, 1.4, 0.8)
        s += angmark(D, A, H_, 22, PURPLE, 1.6) + angmark(B, H_, F, 22, PURPLE, 1.6)
        s += angmark(A, D, B, 20, RED, 1.8, fill='#ef9a9a', label='60°', lsize=12, lcolor=RED)
        s += angmark(F, B, D, 18, RED, 1.8, fill='#ef9a9a', label='?', lsize=12, lcolor=RED)
    s += poly([A, B, C]) + poly([A, B, D]) + poly([A, C, E]) + line(D, C, '#000', 1.3) + line(B, E, '#000', 1.3)
    s += dot(F, 3.5) + L(F, 'F', 0, 16, 13) + dot(H_, 3) + L(H_, 'H', -10, -8, 12)
    s += L(A, 'A', 0, -10) + L(B, 'B', -6, 14) + L(C, 'C', 8, 14) + L(D, 'D', -12, 0) + L(E, 'E', 12, 0)
    return svg(330, 280, s)


A = [
    ('⑴', '線分を4等分する・長さをつぎたす', [
        ('線分ABの中点Mを作図し，さらにMBの中点Nを作図しなさい。NBはABの何分のいくつですか。', 8),
        ('直線ℓ上の点Cから，ABと同じ長さのCQをとり，さらにQから NB と同じ長さをつぎたして点Pをとると，CPはABの何倍ですか（NBはABの ¼）。', 8)]),
    ('⑵', '合同 → 等しい角 → 対頂角で角を求める', [
        ('2つの三角形で，∠a＝∠b，∠c＝∠d（対頂角）のとき，残りの角 ∠e と ∠f の関係を説明しなさい。', 18),
        ('三角形の2つの角が 35° と 60° のとき，残りの角を求めなさい。また，もう1つの三角形の2つの角が 35° と 85° のとき，残りの角を求めなさい。', 14)]),
]


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', '垂直二等分線を2回 → ¼ の長さ')]
    o.append(apair(ac('⑴-1', Q['⑴-1'], m(r'\dfrac{1}{4}'), '<p>AB の垂直二等分線で M、MB の垂直二等分線で N。NB＝½×½AB＝¼AB。</p>'),
                   ac('⑴-2', Q['⑴-2'], m(r'\dfrac{5}{4}') + ' 倍', calc([(r'AB+\dfrac{1}{4}AB=\dfrac{5}{4}AB', 'AB：CP＝4：5')], 'sm'))))
    o.append(akh('⑵', '三角形の内角の和は 180°'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], '∠e＝∠f', '<p>どちらの三角形も 180° から等しい2つの角（∠a＝∠b、∠c＝∠d）をひくので、残りの角も等しい。</p>'),
                   ac('⑵-2', Q['⑵-2'], '85°，60°', calc([(r'180^\circ-35^\circ-60^\circ=85^\circ', ''), (r'180^\circ-35^\circ-85^\circ=60^\circ', '')], 'sm'))))
    return o


B = [
    ('下の図のように，∠ABC＝90° となる3点A，B，Cがあります。線分ACが対角線となり，AB∥PC，AB：PC＝4：5 であるような台形ABCPの頂点Pをコンパスと定規を使って作図しなさい。ただし，作図するためにかいた線は，消さないでおきなさい。（6点）', 4, G.fig_trap(0, AB=90, quarter=True), 62),
    ('右の図のように，△ABCの辺ABを1辺とする正三角形ABDと，辺ACを1辺とする正三角形ACEを，△ABCの外側につくります。線分DCと辺AB，線分BEとの交点をそれぞれH，Fとするとき，∠DFB＝60° であることを証明しなさい。（7点）', 80, fig_f(), 56),
]


def b_answers():
    o = []
    o += bk(U, '⑴', ('作図', '台形の頂点 P（PC は AB の 1.25 倍）'), B[0][0], 'C を通る BC の垂線上で，CP＝AB＋¼AB となる点 P', fig=G.fig_trap(0, AB=90, quarter=True), fw=46,
            kt=['P は C を通り BC に垂直な直線の上', 'AB：PC＝4：5 → PC＝AB＋¼AB', '¼AB は「中点の中点」で作る'])
    o.append(wrap(step(1, 'C を通り BC に垂直な直線、C から AB の長さで Q', '<p>垂線をかき、コンパスで AB の長さをとって C から上へうつし Q とする（CQ＝AB）。</p>', G.fig_trap(2, AB=90, quarter=True), 60)))
    o.append(wrap(step(2, 'AB の中点 M、MB の中点 N', '<p>AB の垂直二等分線で M、MB の垂直二等分線で N（NB＝¼AB）。</p>', G.fig_trap(3, AB=90, quarter=True), 60)))
    o.append(wrap(step(3, 'Q を中心に半径 NB → P（答え）', calc([(r'CP=AB+\dfrac{1}{4}AB=\dfrac{5}{4}AB', 'AB：PC＝4：5')]), G.fig_trap(5, AB=90, quarter=True), 60),
                  miss(['× PC を AB より短くする → ○ 4：5 なので PC の方が長い'])))
    o += bk(U, '⑵', ('証明', '角が 60° になることの証明'), B[1][0], '下の「証明」', fig=fig_f(), fw=50,
            kt=['△ADC≡△ABE（2組の辺とその間の角）', '合同な図形の対応する角 → ∠ADC＝∠ABE', '△ADH と △FBH で、∠DAH＝60° と ∠BFH が等しいことを示す'])
    o.append(wrap(step(1, 'まず △ADC≡△ABE', '<p>AD＝AB，AC＝AE（正三角形の辺），∠DAC＝∠BAE＝60°＋∠BAC → 2組の辺とその間の角がそれぞれ等しい。</p>', fig_f(1), 56)))
    o.append(wrap(step(2, '△ADH と △FBH の角をくらべる', calc([(r'\angle ADH=\angle FBH', '∠ADC＝∠ABE（合同）'), (r'\angle AHD=\angle FHB', '対頂角'), (r'\angle HFB=\angle HAD=60^\circ', '残りの角も等しい')]), fig_f(2), 56)))
    pf = ('<div class="pf">△ADC と △ABE において<br>'
          '正三角形の辺だから　AD＝AB　…<span class="no">①</span>，AC＝AE　…<span class="no">②</span><br>'
          '∠DAC＝60°＋∠BAC，∠BAE＝∠BAC＋60° だから　∠DAC＝∠BAE　…<span class="no">③</span><br>'
          '①，②，③より，<span class="rs">2組の辺とその間の角がそれぞれ等しい</span>から　△ADC≡△ABE<br>'
          '<span class="rs">合同な図形の対応する角は等しい</span>から　∠ADC＝∠ABE　…<span class="no">④</span><br>'
          '△ADH と △FBH において，④より　∠ADH＝∠FBH　…<span class="no">⑤</span><br>'
          '<span class="rs">対頂角は等しい</span>から　∠AHD＝∠FHB　…<span class="no">⑥</span><br>'
          '三角形の内角の和は 180° だから，⑤，⑥より　∠HFB＝∠HAD＝60°<br>'
          'よって　∠DFB＝60°</div>')
    o.append(wrap(step(3, '証明を書く', pf), miss(['× 合同を示さずに ∠ADC＝∠ABE を使う → ○ 先に合同を証明する', '× ∠HAD を 90° とする → ○ 正三角形の角は 60°'])))
    return o


def blocks():
    return page(T, '本番 大問2 ⑴作図・⑵証明 と同じ型', A, a_answers(), B, b_answers(), '大問2 全2問（13点）。時間のめやす 15分')
