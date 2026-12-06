# -*- coding: utf-8 -*-
"""2026 学校選択 大問5 の類題（本番：直方体の対角線　⑴△AEMの面積 ⑵回転体の体積）"""
from figs import *   # noqa
from p_rittai import rtri   # noqa

U = '大問5'
T = '2026 数学（学校選択）類題プリント　大問5'


def fig_tri345(stage=0):
    """直角三角形 AEG（AE=4, EG=3）と垂線 EM"""
    return fig_aeg(4, '3', 3, 'AG＝5' if stage else '', 'EM' if stage else '')


A = [
    ('⑴', '直角三角形の斜辺への垂線（面積を2通りに表す）', [
        ('∠E＝90°，AE＝4cm，EG＝3cm の直角三角形AEGで，Eから辺AGに垂線EMをひきます。EMの長さと△AEMの面積を求めなさい。', 30, fig_tri345(), 40),
        ('1辺2cmの立方体ABCD−EFGHで，対角線AGに頂点Eから垂線をひき，交点をMとします。△AEMの面積を求めなさい。', 30, fig_box5(2, 2), 36)]),
    ('⑵', '回転させてできる円すいの体積', [
        ('直角をはさむ2辺が3cm，4cmの直角三角形を，4cmの辺を軸として1回転させてできる立体の体積を求めなさい。', 24),
        ('1辺2cmの立方体ABCD−EFGHで，対角線AGの中点をO，辺BFの中点をPとします。△OGPをAGを軸として1回転させてできる立体の体積を求めなさい（OP⊥AG です）。', 28, fig_box5(2, 2, 'OP'), 36)]),
]


def a_answers():
    AQ = {'%s-%d' % (no, i + 1): c[0] for no, _, cs in A for i, c in enumerate(cs)}
    o = [akh('⑴', '面積を2通りに表して EM を出す')]
    o.append(apair(ac('⑴-1', AQ['⑴-1'], r'EM＝\(\dfrac{12}{5}\)cm、面積 \(\dfrac{96}{25}\ \text{cm}^2\)',
                      calc([(r'AG=\sqrt{4^2+3^2}=5', '三平方の定理'), (r'\dfrac{1}{2}\times4\times3=\dfrac{1}{2}\times5\times EM', '△AEG の面積を2通りに'), (r'EM=\dfrac{12}{5}', ''),
                            (r'AM^2=4^2-\left(\dfrac{12}{5}\right)^2=\dfrac{256}{25}\quad AM=\dfrac{16}{5}', '△AEM で三平方'), (r'\dfrac{1}{2}\times\dfrac{16}{5}\times\dfrac{12}{5}=\dfrac{96}{25}', '')], 'sm')),
                   ac('⑴-2', AQ['⑴-2'], m(r'\dfrac{2\sqrt2}{3}\ \text{cm}^2'),
                      calc([(r'EG=2\sqrt2,\ AG=2\sqrt3', '面の対角線・立体の対角線'), (r'2\times2\sqrt2=2\sqrt3\times EM', '面積を2通り（×1/2 は両方にあるので消す）'), (r'EM=\dfrac{2\sqrt2}{\sqrt3}=\dfrac{2\sqrt6}{3}', '有理化'),
                            (r'AM=\dfrac{AE^2}{AG}=\dfrac{4}{2\sqrt3}=\dfrac{2\sqrt3}{3}', '△AEM∽△AGE'), (r'\dfrac{1}{2}\times\dfrac{2\sqrt3}{3}\times\dfrac{2\sqrt6}{3}=\dfrac{2\sqrt{18}}{9}=\dfrac{2\sqrt2}{3}', r'\(\sqrt{18}\) ははしご算で \(3\sqrt2\)')], 'sm'))))
    o.append(akh('⑵', r'円すいの体積 ＝ \(\dfrac{1}{3}\times\pi\times(\text{半径})^2\times\text{高さ}\)'))
    o.append(apair(ac('⑵-1', AQ['⑵-1'], m(r'12\pi\ \text{cm}^3'), calc([(r'\text{半径}3,\ \text{高さ}4', '軸にした 4cm の辺が高さ'), (r'\dfrac{1}{3}\times\pi\times3^2\times4=12\pi', '')], 'sm'), fig_cone('3', '4'), 30),
                   ac('⑵-2', AQ['⑵-2'], m(r'\dfrac{2\sqrt3}{3}\pi\ \text{cm}^3'), calc([(r'OP=\sqrt2', 'O は高さ 1 の断面（正方形）の中心、P はその角 → 対角線の半分'), (r'OG=\dfrac{2\sqrt3}{2}=\sqrt3', 'AG の半分'), (r'\dfrac{1}{3}\times\pi\times(\sqrt2)^2\times\sqrt3=\dfrac{2\sqrt3}{3}\pi', '')], 'sm'), fig_cone('OP', 'OG'), 30)))
    return o


BQ1 = ('図1のような，1辺の長さが2cmの正方形を底面とし，高さが4cmの直方体ABCD−EFGHがあります。対角線AGをひきます。頂点Eから対角線AGに垂線をひき，AGとの交点をMとするとき，△AEMの面積を求めなさい。（6点）')
BQ2 = ('図2のように，対角線AGの中点をOとします。Oから辺BFに垂線をひき，BFとの交点をPとするとき，△OGPを対角線AGを軸として1回転させてできる立体の体積を求めなさい。（6点）')


def b_answers():
    o = []
    o.append(wrap(head('空間図形', U + '⑴', '直方体の対角線と三角形の面積'), mondai(BQ1, fig_box5(2, 4), 40), answer(m(r'\dfrac{8\sqrt2}{3}\ \text{cm}^2')), SANHEI,
                  kata(['長方形 AEGC をぬき出して、平面の図にする', '△AEG の面積を2通りに表して EM を出す', '△AEM で三平方の定理 → AM、最後に面積'])))
    o.append(wrap(step(1, 'EG と AG を出す', calc([(r'EG^2=2^2+2^2=8\quad EG=2\sqrt2', '底面の正方形の対角線'), (r'AG^2=4^2+(2\sqrt2)^2=24', '△AEG で三平方'), (r'AG=\sqrt{24}=2\sqrt6', 'はしご算')]) + rladder(24, note=False))))
    o.append(wrap(step(2, '平面の図で EM を出す', calc([(r'\dfrac{1}{2}\times AE\times EG=\dfrac{1}{2}\times AG\times EM', '△AEG の面積を2通りに'), (r'4\times2\sqrt2=2\sqrt6\times EM', '両辺に 2 をかける'),
                                                      (r'EM=\dfrac{8\sqrt2}{2\sqrt6}=\dfrac{4}{\sqrt3}=\dfrac{4\sqrt3}{3}', r'\(\sqrt2\) で約分して有理化')]), fig_aeg(4, 'EG', 2.83, 'AG', 'EM'), 62)))
    o.append(wrap(step(3, 'AM を出して面積', calc([(r'AM^2=4^2-\left(\dfrac{4\sqrt3}{3}\right)^2=16-\dfrac{16}{3}=\dfrac{32}{3}', '△AEM で三平方（16 は分母を1にして通分）'), (r'AM=\dfrac{4\sqrt2}{\sqrt3}=\dfrac{4\sqrt6}{3}', ''),
                                                   (r'\dfrac{1}{2}\times\dfrac{4\sqrt6}{3}\times\dfrac{4\sqrt3}{3}=\dfrac{16\sqrt{18}}{18}', ''), (r'=\dfrac{16\times3\sqrt2}{18}=\dfrac{8\sqrt2}{3}', r'\(\sqrt{18}=3\sqrt2\)')])),
                  miss(['× △AEM の底辺を AE にする → ○ 直角は M。底辺 AM、高さ EM'])))
    o.append(wrap(head('空間図形', U + '⑵', '回転体（円すい）の体積'), mondai(BQ2, fig_box5(2, 4, 'OP'), 40), answer(m(r'\dfrac{2\sqrt6}{3}\pi\ \text{cm}^3')),
                  kata(['OP が軸 AG に垂直なら、△OGP を回すと「半径 OP、高さ OG の円すい」', 'O と同じ高さの断面（正方形）で OP を出す'])))
    o.append(wrap(step(1, 'OP⊥AG を確かめる', '<p>P は BF の中点（O と同じ高さ 2cm）。PA と PG はどちらも \\(\\sqrt{2^2+2^2}=2\\sqrt2\\) で等しい → △PAG は二等辺三角形で、O は AG の中点だから OP⊥AG。</p>')))
    o.append(wrap(step(2, '半径 OP と高さ OG', calc([(r'OP=\dfrac{1}{2}\times(\text{正方形の対角線})=\dfrac{1}{2}\times2\sqrt2=\sqrt2', 'O は正方形の断面の中心、P は角'), (r'OG=\dfrac{1}{2}\times AG=\sqrt6', '')]), fig_cone('OP', 'OG'), 40)))
    o.append(wrap(step(3, '円すいの体積', calc([(r'\dfrac{1}{3}\times\pi\times(\sqrt2)^2\times\sqrt6', ''), (r'=\dfrac{2\sqrt6}{3}\pi\ (\text{cm}^3)', '')])),
                  miss(['× 高さを AG（全部）にする → ○ 回すのは △OGP。高さは OG（半分）'])))
    return o


def blocks():
    o = [wrap(title(T, '本番 大問5（空間図形）と同じ型')), sec('a', 'A　型の確認', '1つの型につき2問')]
    for no, name, cs in A:
        o.append(kgroup(no, name, cs))
    o += [BRK, wrap(sec('ans', 'A の答えと解説', '○△×に印をつけよう'))]
    o += a_answers()
    o += [BRK, wrap(sec('b', 'B　本番と同じ形の類題', '大問5 全2問（12点）。時間のめやす 15分'))]
    o.append(bq('⑴', BQ1, 70, fig_box5(2, 4), 46))
    o.append(bq('⑵', BQ2, 60, fig_box5(2, 4, 'OP'), 46))
    o += [BRK, wrap(sec('ans', 'B の答えと解説'))]
    o += b_answers()
    return o
