# -*- coding: utf-8 -*-
from yearbase import *
from common import *
import v3_y2025 as V


def o12(d, pr):
    h = H(d, pr) + junban(['かけ算を先にする（√2×√6＝√12）', '√27、√12 をはしご算で a√3 の形にする', '√3 の数どうしをひく'])
    s1 = step(1, 'かけ算をする', calc([(r'\sqrt{27}-\sqrt2\times\sqrt6=\sqrt{27}-\sqrt{12}', '√2×√6＝√(2×6)＝√12')]))
    s2 = step(2, 'はしご算で √ の中を小さくする', '<div class="sflex"><div>%s</div><div class="stx">%s</div><div>%s</div><div class="stx">%s</div></div>' % (
        ladder(27, [3, 3]), calc([(r'27=3\times3\times3', ''), (r'\sqrt{27}=3\sqrt3', '3 が 2 つで外に 3')]),
        ladder(12, [2, 2]), calc([(r'12=2\times2\times3', ''), (r'\sqrt{12}=2\sqrt3', '2 が 2 つで外に 2')])))
    s3 = step(3, 'ひく', calc([(r'3\sqrt3-2\sqrt3', ''), (r'=(3-2)\sqrt3=\sqrt3', '√3 を文字のように考える。1√3 は √3')]))
    return problem([h, s1, s2, s3 + miss([r'× \(\sqrt{27}-\sqrt{12}=\sqrt{15}\) → ○ √ の中どうしはひけない'])], pack=True)


def fig_c(stage=0):
    cx, cy, r = 120, 118, 92
    O = (cx, cy)
    A, B, C = circ_pts(cx, cy, r, 90), circ_pts(cx, cy, r, 234), circ_pts(cx, cy, r, 306)
    s = circle(O, r)
    if stage:
        s += poly([O, B, C], '#bbdefb', 'none', 0, 0.8)
    s += poly([A, B, C]) + line(O, B) + line(O, C) + dot(O)
    s += text((A[0], A[1] - 13), 'A', 16, '#000', 'middle', 'bold') + text((B[0] - 12, B[1] + 8), 'B', 16, '#000', 'middle', 'bold')
    s += text((C[0] + 12, C[1] + 8), 'C', 16, '#000', 'middle', 'bold') + text((O[0] + 12, O[1] - 6), 'O', 16, '#000', 'middle', 'bold')
    s += angmark(B, O, C, 26, BLU, 1.8, label='54°', at=(B[0] + 30, B[1] + 34), lcolor=BLU)
    s += angmark(B, A, O, 34, RED, 2, label='x', at=(B[0] - 34, B[1] - 46), lcolor=RED)
    if stage:
        s += angmark(C, B, O, 26, BLU, 1.8, label='54°', at=(C[0] - 30, C[1] + 34), lcolor=BLU)
        s += angmark(O, B, C, 16, ORG, 1.8, label='72°', at=(O[0] + 50, O[1] + 4), lcolor=ORG)
        s += angmark(A, B, C, 26, ORG, 1.8, label='36°', at=(A[0] + 44, A[1] + 30), lcolor=ORG)
    return svg(240, 250, s)


def o18(d, pr):
    h = H(d, pr, fig=fig_c(0), figw=52) + ENSHU + NITON
    h += kata(['OB と OC はどちらも半径 → △OBC は二等辺三角形', '中心角 ∠BOC の半分が円周角 ∠BAC', 'AB＝AC から ∠ABC を出して、∠OBC をひく'])
    s1 = step(1, '△OBC の角を求める（二等辺三角形の底角）', calc([
        (r'\angle OCB=\angle OBC=54^\circ', 'OB＝OC（半径）'),
        (r'\angle BOC=180^\circ-54^\circ\times2=72^\circ', '三角形の内角の和は 180°'),
    ]), fig_c(1), 56)
    s2 = step(2, '円周角 ∠BAC を求める（円周角の定理）', calc([(r'\angle BAC=\dfrac{72^\circ}{2}=36^\circ', '弧 BC の中心角の半分')]))
    s3 = step(3, '△ABC の底角 ∠ABC を求める', calc([
        (r'\angle ABC=\angle ACB', 'AB＝AC（二等辺三角形の底角）'),
        (r'\angle ABC=\dfrac{180^\circ-36^\circ}{2}=\dfrac{144^\circ}{2}=72^\circ', ''),
    ]))
    s4 = step(4, 'x を求める', calc([(r'x=\angle ABC-\angle OBC=72^\circ-54^\circ=18^\circ', '')]))
    return problem([h, s1, s2, s3, s4 + miss(['× 円周角を 72°×2＝144° とする → ○ 円周角は中心角の半分'])])


def o23(d, pr):
    h = H(d, pr) + junban(['(2) の式を整理する', 'y の係数を 4 と −4 にそろえる（①×4）', '縦に並べてたし、y を消して x を求める', 'x を①に代入して y を求める'])
    s1 = step(1, '式を整理する', calc([
        (r'x+y+170=600\ \to\ x+y=430', '170 を移項 …①'),
        (r'3(x+100)=4(70+y)+50\ \to\ 3x-4y=30', 'かっこをはずして移項 …②'),
    ]))
    s2 = step(2, '①を 4 倍する', hissan([
        dict(lab='①', t=['x', '+y', '=', '430']),
        dict(mul=True, t=[r'\times4', r'\times4', '', r'\times4']),
        dict(lab='①×4', t=['4x', '+4y', '=', '1720']),
    ]))
    s3 = step(3, '縦に並べてたす（y が消える）', hissan([
        dict(lab='①×4', t=['4x', '+4y', '=', '1720']),
        dict(lab='②', op='+)', t=['3x', '-4y', '=', '30']),
        dict(line=True, t=['7x', '', '=', '1750']),
    ]) + '<p class="g">縦にたす：4x＋3x＝7x、＋4y−4y＝0（y が消える）、1720＋30＝1750</p>' + calc([(r'x=\dfrac{1750}{7}=250', '両辺を 7 でわる')]))
    s4 = step(4, 'x＝250 を①に代入する', calc([
        (r'\textcolor{#c00000}{x}+y=430', '①'),
        (r'\fcolorbox{#c00000}{#ffebee}{$250$}+y=430', 'x のところに 250 を入れる'),
        (r'y=430-250=180', '250 を右へ移項'),
    ]) + why('確かめ：利用する 250＋100＝350 人、利用しない 70＋180＝250 人。3×350−4×250＝50 → OK'))
    return problem([h, s1, s2, s3, s4 + miss(['× ①×4 で右辺の 430 に 4 をかけ忘れる → ○ 全部の項にかける'])])


def o31(d, pr):
    h = H(d, pr, fig=V.fig_ring(), figw=50)
    h += kata(['4 マス進むと 1 周して同じマスにもどる', '「進んだマスの数」で考える', 'さいころ 2 回は 6×6 の表で数える'])
    s1 = step(1, 'ア：B に止まる進み方', '<p>B は 1 マス目。1 周（4 マス）してからさらに 1 マス → 5 マス目も B。→ <b>ア＝5</b></p>')
    s2 = step(2, 'イ：ちょうど 2 周', calc([(r'4\times2=8', '8 マス進めば A にもどる → イ＝8')]))
    tb, tot = dice_table(lambda a, b: a + b == 8)
    assert tot == 5
    s3 = step(3, 'ウ：和が 8 になる目を表で数える', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (tb, calc([
        (r'\text{○}=5\ \text{通り}', '(2,6)(3,5)(4,4)(5,3)(6,2)'),
        (r'\text{全部}=6\times6=36\ \text{通り}', ''),
        (r'\text{ウ}=\dfrac{5}{36}', ''),
    ])) + '<p class="g">表の左が 1 回目の目 m、上が 2 回目の目 n。</p>')
    return problem([h, s1, s2, s3 + miss(['× 和が 8 の組を (2,6) と (6,2) で 1 つと数える → ○ 1 回目と 2 回目はちがう出方'])], nocol=True)


def o32(d, pr):
    h = H(d, pr) + kata(['右に a マス、左に b マス → 結局 a−b マスだけ右に進む', 'a−b が 0、4、−4 なら A にもどる', '6×6 の表で数える'])
    tb, tot = dice_table(lambda a, b: (a - b) % 4 == 0)
    assert tot == 10
    s1 = step(1, 'A にもどる条件', '<p>4 マスで 1 周。右に進んだ分と左に進んだ分の<b>差が 0 か 4 か −4</b> なら A。</p>')
    s2 = step(2, '6×6 の表で ○ をつける', '<div class="sflex"><div>%s</div><div class="stx"><p class="g">差 0：(1,1)〜(6,6) の 6 通り</p><p class="g">差 4：(5,1)(6,2)</p><p class="g">差 −4：(1,5)(2,6)</p></div></div>' % tb)
    s3 = step(3, '確率', calc([(r'\dfrac{6+4}{36}=\dfrac{10}{36}=\dfrac{5}{18}', '2 で約分')]))
    return problem([h, s1, s2, s3 + miss(['× 同じ目の 6 通りだけを数える → ○ 差が 4 のときも 1 周して A にもどる'])], nocol=True)


SA, SB, SC, SD, SE = (95, 25), (25, 180), (205, 180), (85, 180), (245, 125)


def fig_s(stage=0):
    A, B, C, D, E = SA, SB, SC, SD, SE
    s = ''
    if stage == 1:
        s += poly([A, B, C], '#ffe082', 'none', 0, 0.6) + poly([A, D, E], '#bbdefb', 'none', 0, 0.6)
    s += poly([A, B, C]) + line(A, D) + line(A, E) + line(D, E) + line(C, E)
    for p, nm, dx, dy in [(A, 'A', 0, -13), (B, 'B', -10, 10), (C, 'C', 4, 15), (D, 'D', 0, 15), (E, 'E', 12, 0)]:
        s += text((p[0] + dx, p[1] + dy), nm, 16, '#000', 'middle', 'bold')
    if stage == 2:
        s += angmark(D, E, C, 22, RED, 2, label='35°', at=(D[0] + 70, D[1] - 70), lcolor=RED)
        s += angmark(B, A, C, 22, ORG, 1.8, fill='#ffcc80') + angmark(D, A, E, 22, ORG, 1.8, fill='#ffcc80')
        s += text((B[0] + 30, B[1] - 12), '●', 10, ORG) + text((D[0] + 12, D[1] - 32), '●', 10, ORG)
    return svg(270, 205, s)


def o41(d, pr):
    h = H(d, pr, fig=fig_s(0), figw=56)
    h += kata(['△ABD∽△ACE の対応（A↔A、B↔C、D↔E）から、等しい比を書く', '∠BAC と ∠DAE に共通な ∠DAC を見つける', '2 つの三角形を向きをそろえて並べ、証明のテンプレに入れる。理由は（ ）'])
    s1 = step(1, 'ア：対応する辺', '<p>△ABD∽△ACE は A↔A、B↔C、D↔E。→ AB↔AC、AD↔AE</p>' + calc([
        (r'AB:AC=AD:AE', '→ ア＝AE'),
        (r'AB:AD=AC:AE', '内側の 2 つを入れかえても比の式は成り立つ …①'),
    ]))
    s2 = step(2, 'イ・ウ・エ：角を 2 つに分ける', '<p>∠BAC ＝ ∠BAD ＋ ∠DAC</p><p>∠DAE ＝ ∠CAE ＋ ∠DAC</p><p>∠BAD＝∠CAE（仮定）に、共通な ∠DAC をたす → ∠BAC＝∠DAE …②</p><p>→ イ ∠BAD　ウ ∠DAC　エ ∠CAE</p>', fig_s(1), 56)
    s3 = step(3, '向きをそろえて並べる', '<p>A を上、B と D を左下、C と E を右下にそろえる。● が等しい角。</p><div style="width:120mm;margin:0 auto">%s</div>' % pair(
        [SA, SB, SC], [SA, SD, SE], 'ABC', 'ADE', angs=[(0, ORG, '#ffcc80', None)]))
    s4 = step(4, '証明のテンプレに入れる', pf([
        ('△ABC と △ADE において',),
        ('AB：AD＝AC：<span class="r">AE</span>', '△ABD∽△ACE で対応する辺の比は等しい', '①'),
        ('∠BAC＝<span class="r">∠BAD</span>＋<span class="r">∠DAC</span>、∠DAE＝<span class="r">∠CAE</span>＋<span class="r">∠DAC</span>',),
        ('∠BAD＝∠CAE', '△ABD∽△ACE で対応する角は等しい'),
        ('よって　∠BAC＝∠DAE', '等しい角に共通な ∠DAC をたした', '②'),
        ('①，②より', '2 組の辺の比とその間の角がそれぞれ等しい'),
        ('△ABC∽△ADE',),
    ]))
    return problem([h, s1, s2, s3, s4 + miss(['× ア に AD と書く → ○ 対応の順（A↔A、D↔E）で AD に対応するのは AE'])])


def o42(d, pr):
    h = H(d, pr) + kata(['△ABC∽△ADE から ∠ABC＝∠ADE（●）', '∠ADC を 2 通りで表す', '同じ ● を消す'])
    s1 = step(1, '等しい角に印をつける', '<p>△ABC∽△ADE で B と D が対応 → ∠ABC＝∠ADE（●）</p><p>∠EDC＝35°（矢印の角）</p>', fig_s(2), 62)
    s2 = step(2, '∠ADC を 2 通りで表す', calc([
        (r'\angle ADC=\angle ABD+\angle BAD', '△ABD の外角 ＝ となりにない 2 つの内角の和'),
        (r'\angle ADC=\angle ADE+\angle EDC', 'D のところで 2 つに分ける'),
    ]))
    s3 = step(3, '● を消して ∠BAD を求める', calc([
        (r'\bullet+\angle BAD=\bullet+35^\circ', '∠ABD と ∠ADE は同じ ●'),
        (r'\angle BAD=35^\circ', '両方から ● をひく'),
    ]))
    return problem([h, s1, s2, s3 + miss(['× ∠BAD＝180°−35° とする → ○ 外角の性質と相似の角を組み合わせる'])])


def o52(d, pr):
    return convert(pr, d, extra={3: '<p>( )( ) の組さがし（かけて −18、たして −3）</p>' + pairs(-18, -3, [(1, -18), (2, -9), (3, -6)])})


def o11(d, pr):
    h = H(d, pr) + junban(['わり算を先にする（分数にする）', 'マイナス ÷ マイナス ＝ プラス', 'たす'])
    s1 = step(1, 'わり算を分数にして計算する', calc([
        (r'\hl{-54\div(-9)}+3=\hl{\dfrac{-54}{-9}}+3', '÷(−9) は分母へ'),
        (r'=\hl{6}+3', '54 と 9 を約分。− と − でプラス'),
    ]))
    s2 = step(2, 'たす', calc([(r'=9', '')]))
    return problem([h, s1, s2 + miss(['× −54÷(−9)＝−6 とする → ○ マイナス ÷ マイナス はプラス'])], pack=True)


OV = {'1（1）': o11, '5（2）': o52, '1（2）': o12, '1（8）': o18, '2（3）': o23, '3（1）': o31, '3（2）': o32, '4（1）': o41, '4（2）': o42}
TITLE, PROBS, COVER = make(2025, OV)
