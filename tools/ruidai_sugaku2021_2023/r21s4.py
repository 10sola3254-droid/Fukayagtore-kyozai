# -*- coding: utf-8 -*-
"""2021 学校選択 大問4 の類題（本番：⑴ BE（学力⑵と共通）　⑵ △ADH∽△ACF の証明　⑶ △GFC の面積（学力⑶と共通））"""
from common import *   # noqa
import r21g4 as G

U = '大問4'
T = '2021 数学（学校選択）類題プリント　大問4'

A = G.A
INTRO = '右の図1のように，△ABC の辺 AB 上に，∠ABC＝∠ACD となる点 D をとります。また，∠BCD の二等分線と辺 AB との交点を E とします。AD＝3cm，AC＝6cm であるとき，'
B = [
    (INTRO + '線分 BE の長さを求めなさい。（5点）', 30, G.fig(0), 54),
    ('右の図2のように，∠BAC の二等分線と辺 BC との交点を F，線分 AF と線分 EC，DC との交点をそれぞれ G，H とします。このとき，△ADH と △ACF が相似であることを証明しなさい。（6点）', 56, G.fig(0, True, True), 54),
    ('図2において，△ABC の面積が 18cm² であるとき，△GFC の面積を求めなさい。（5点）', 40),
]


def b_answers():
    gb = G.b_answers()
    heads = [i for i, x in enumerate(gb) if 'class="hd"' in x]

    def shared(old, new):
        i = [k for k in heads if U + old in gb[k]][0]
        j = ([k for k in heads if k > i] + [len(gb)])[0]
        return [x.replace(U + old, U + new) for x in gb[i:j]]
    o = shared('⑵', '⑴')
    pf = ('<div class="pf">△ADH と △ACF において<br>'
          'AF は ∠BAC の二等分線だから　∠DAH＝∠CAF　…<span class="no">①</span><br>'
          '△ABC∽△ACD より，対応する角は等しいから　∠ACB＝∠ADC<br>'
          'よって　∠ADH＝∠ACF　…<span class="no">②</span><br>'
          '①，②より<span class="rs">（2 組の角がそれぞれ等しい）</span><br>'
          '△ADH∽△ACF</div>')
    o += bk(U, '⑵', ('証明', '三角形の相似（2組の角）'), B[1][0], '下の「証明」',
            step(1, '2つの三角形を見つける', '<p>△ADH（黄）と △ACF（青）。A の角はどちらも ∠BAC の半分（赤）。</p>', G.fig('adh', True, True), 56),
            step(2, 'もう1組の角は「⑴の相似」から', '<p>△ABC∽△ACD で，C（△ABC）と D（△ACD）が対応 → <b>∠ACB＝∠ADC</b>（緑）。<br>∠ADC は △ADH の ∠ADH，∠ACB は △ACF の ∠ACF。</p>' + G.sim_pair()),
            step(3, '証明のテンプレに入れる', pf + miss(['× ∠ADH＝∠ACF を「仮定から」と書く → ○ △ABC∽△ACD の対応する角だから', '× △ADH∽△AFC → ○ D と C，H と F が対応する順に'])),
            kt=['AF は角の二等分線 → A の角が等しい', '前の問題の相似から，対応する角が等しい', '2組の角がそれぞれ等しい'])
    s3 = shared('⑶', '⑶')
    s3 = [x.replace('width:54mm', 'width:42mm') for x in s3]
    o += s3
    return o


def blocks():
    return page(T, '本番 大問4（相似・平面図形。⑴⑶は学力検査⑵⑶と共通）と同じ型', A, G.a_answers(), B, b_answers(), '大問4 全3問（16点）。時間のめやす 15分')
