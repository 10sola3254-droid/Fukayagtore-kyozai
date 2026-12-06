# -*- coding: utf-8 -*-
from yearbase import *
from common import *
import v3_y2024 as V


def lad2(n1, d1, t1, n2, d2, t2):
    return '<div class="sflex"><div>%s</div><div class="stx">%s</div><div>%s</div><div class="stx">%s</div></div>' % (
        ladder(n1, d1), calc(t1), ladder(n2, d2), calc(t2))


def o12(d, pr):
    h = H(d, pr) + junban(['かけ算を先にする（√6×√3＝√18）', '√32、√18 をはしご算で a√2 の形にする', '√2 の数どうしをたす'])
    s1 = step(1, 'かけ算をする', calc([(r'\sqrt{32}+\sqrt6\times\sqrt3=\sqrt{32}+\sqrt{18}', '√6×√3＝√(6×3)＝√18')]))
    s2 = step(2, 'はしご算で √ の中を小さくする', lad2(32, [2, 2, 2, 2], [(r'32=2\times2\times2\times2\times2', ''), (r'\sqrt{32}=2\times2\sqrt2=4\sqrt2', '')],
                                                18, [3, 3], [(r'18=3\times3\times2', ''), (r'\sqrt{18}=3\sqrt2', '')]) + '<p class="g">同じ数が 2 つで 1 つ外に出る（2×2 → 外に 2、3×3 → 外に 3）</p>')
    s3 = step(3, 'たす', calc([(r'4\sqrt2+3\sqrt2=(4+3)\sqrt2=7\sqrt2', '√2 を文字のように考える')]))
    return problem([h, s1, s2, s3 + miss([r'× \(\sqrt{32}+\sqrt{18}=\sqrt{50}\) → ○ √ の中どうしはたせない'])], pack=True)


def o15(d, pr):
    h = H(d, pr) + junban(['√27、√12 をはしご算で小さくする', r'\(\dfrac{6}{2\sqrt3}\) を約分してから、分母と分子に √3 をかける', '√3 の数どうしをひく'])
    s1 = step(1, 'はしご算で √ の中を小さくする', lad2(27, [3, 3], [(r'27=3\times3\times3', ''), (r'\sqrt{27}=3\sqrt3', '')],
                                                12, [2, 2], [(r'12=2\times2\times3', ''), (r'\sqrt{12}=2\sqrt3', '')]))
    s2 = step(2, '約分してから有理化する', calc([
        (r'\dfrac{6}{\sqrt{12}}=\dfrac{6}{2\sqrt3}', '√12＝2√3'),
        (r'=\dfrac{3}{\sqrt3}', '6 と 2 を約分'),
        (r'=\dfrac{3\times\sqrt3}{\sqrt3\times\sqrt3}', '分母と分子に √3 をかける'),
        (r'=\dfrac{3\sqrt3}{3}=\sqrt3', '√3×√3＝3、3 で約分'),
    ]))
    s3 = step(3, 'ひく', calc([(r'3\sqrt3-\sqrt3=(3-1)\sqrt3=2\sqrt3', '√3 は 1√3')]))
    return problem([h, s1, s2, s3 + miss([r'× \(3\sqrt3-\sqrt3=3\) → ○ √3 は 1√3。前の数だけ 3−1'])])


def fig_z(stage=0):
    def go(p, ang, L):
        return (p[0] + L * math.cos(math.radians(ang)), p[1] + L * math.sin(math.radians(ang)))
    T1 = (50, 0)
    P = go(T1, -21, 230)
    Q = go(P, 216, 175)
    R = go(Q, -30, 150)
    yb = R[1]
    T = lambda p: (p[0] + 20, 30 - p[1])
    s = line(T((0, 0)), T((320, 0)), '#000', 2) + line(T((0, yb)), T((320, yb)), '#000', 2)
    s += text((T((320, 0))[0] + 14, T((0, 0))[1]), 'A', 16, '#000', 'middle', 'bold') + text((T((320, 0))[0] + 14, T((0, yb))[1]), 'B', 16, '#000', 'middle', 'bold')
    if stage:
        s += line(T((0, P[1])), T((320, P[1])), BLU, 1.4, '6,4') + line(T((0, Q[1])), T((320, Q[1])), BLU, 1.4, '6,4')
    s += pline([T(T1), T(P), T(Q), T(R)], '#000', 2.2)
    t1, p, q, r = T(T1), T(P), T(Q), T(R)
    s += angmark(t1, (t1[0] + 50, t1[1]), p, 34, BLU, 1.8, label='21°', at=(t1[0] + 30, t1[1] - 22), lcolor=BLU)
    s += angmark(r, (r[0] - 50, r[1]), q, 34, BLU, 1.8, label='30°', at=(r[0] - 40, r[1] + 22), lcolor=BLU)
    if not stage:
        s += angmark(p, t1, q, 24, BLU, 1.8, label='57°', at=(p[0] + 42, p[1] - 26), lcolor=BLU)
        s += angmark(q, p, r, 24, RED, 2, label='x', at=(q[0] - 44, q[1] - 26), lcolor=RED)
    else:
        pl = (p[0] - 60, p[1])
        s += angmark(p, t1, pl, 30, RED, 2, label='21°', at=(p[0] - 80, p[1] - 26), lcolor=RED)
        s += angmark(p, pl, q, 30, ORG, 2, label='36°', at=(p[0] - 80, p[1] + 26), lcolor=ORG)
        qr = (q[0] + 60, q[1])
        s += angmark(q, p, qr, 30, ORG, 2, label='36°', at=(q[0] + 80, q[1] - 26), lcolor=ORG)
        s += angmark(q, qr, r, 30, BLU, 2, label='30°', at=(q[0] + 80, q[1] + 26), lcolor=BLU)
    return svg(380, int(30 - yb + 40), s)


def o18(d, pr):
    h = H(d, pr, fig=fig_z(0), figw=58) + kata(['折れ目を通る、A・B に平行な補助線（点線）を引く', '平行線の錯角（Z の形）で、角を折れ目へ移す', '折れ目の角を 2 つに分けて考える'])
    s1 = step(1, '補助線を引いて、錯角で角を移す', '<p>上の折れ目では、A との錯角で <span class="r">21°</span> が移る。</p><p>下の折れ目では、B との錯角で 30° が移る。</p>', fig_z(1), 72)
    s2 = step(2, '57° を 2 つに分けて、x を求める', calc([(r'57^\circ-21^\circ=36^\circ', '57° ＝ 21°（A との錯角）＋ 36°'), (r'x=36^\circ+30^\circ=66^\circ', '36° は補助線どうしの錯角、30° は B との錯角')]))
    return problem([h, s1, s2 + miss(['× x＝57°＋30° とする → ○ 57° の中には A との錯角 21° がふくまれている'])], nocol=True)


def o22(d, pr):
    h = H(d, pr) + junban(['分数の式は両辺に 8 をかけて分数をなくす', 'y の係数が同じ 1 → 縦に並べてひく', 'x を代入して y を求める'])
    s1 = step(1, '2 つ目の式の両辺に 8 をかける', calc([
        (r'\dfrac{x}{4}\times8+\dfrac{y}{8}\times8=1\times8', '分母 4 と 8 の最小公倍数 8'),
        (r'2x+y=8', r'\(\dfrac{8}{4}=2,\ \dfrac{8}{8}=1\) …③'),
    ]))
    s2 = step(2, '縦に並べてひく（y が消える）', hissan([
        dict(lab='③', t=['2x', '+y', '=', '8']),
        dict(lab='①', op='-)', t=['x', '+y', '=', '6']),
        dict(line=True, t=['x', '', '=', '2']),
    ]) + '<p class="g">縦にひく：2x−x＝x、y−y＝0（y が消える）、8−6＝2</p>')
    s3 = step(3, 'x＝2 を①に代入する', calc([
        (r'\textcolor{#c00000}{x}+y=6', '①'),
        (r'\fcolorbox{#c00000}{#ffebee}{$2$}+y=6', 'x のところに 2 を入れる'),
        (r'y=6-2=4', ''),
    ]) + why('確かめ：歩き 2km は 2÷4＝½ 時間、自転車 4km は 4÷8＝½ 時間。合わせて 1 時間 → OK'.replace('2÷4＝½ 時間', '\\(\\dfrac{2}{4}=\\dfrac{1}{2}\\) 時間').replace('4÷8＝½ 時間', '\\(\\dfrac{4}{8}=\\dfrac{1}{2}\\) 時間')))
    return problem([h, s1, s2, s3 + miss(['× 両辺に 8 をかけるとき、右辺の 1 に 8 をかけ忘れる → ○ 全部の項にかける'])])


def sim(rolls):
    pos = 0
    for r in rolls:
        pos += r
        if pos > 7:
            pos = 14 - pos
        if pos == 5:
            pos = 0
    return pos


def o32(d, pr):
    h = H(d, pr) + kata(['S から G までは 7 マス', '6×6 の表で、1 回ずつコマを動かして確かめる', '1 回目に［5］に止まると S にもどる'])
    tb, tot = dice_table(lambda a, b: sim([a, b]) == 7)
    assert tot == 5
    s1 = step(1, '6×6 の表で、ちょうどゴールに ○', '<div class="sflex"><div>%s</div><div class="stx"><p class="g">和が 7 の組は 6 つ。</p><p class="g">そのうち (5, 2) は 1 回目で［5］→ S にもどり、2 回目の 2 で［2］。ゴールではない → ×</p></div></div>' % tb)
    s2 = step(2, '確率', calc([(r'\text{○}=5\ \text{通り},\quad\text{全部}=6\times6=36\ \text{通り}', ''), (r'\dfrac{5}{36}', '')]))
    return problem([h, s1, s2 + miss(['× (5, 2) も数えて 6 通りにする → ○［5］でスタートにもどるルールを使う'])], nocol=True)


def o33(d, pr):
    h = H(d, pr) + kata(['3 回目の 1 でゴール → 2 回目が終わったとき［6］にいればよい', '6×6 の表で、2 回動かして［6］にいる出方に ○', '［5］で S にもどる・G で折り返すルールを 1 つずつ確かめる'])
    tb, tot = dice_table(lambda a, b: sim([a, b]) == 6)
    assert tot == 9
    s1 = step(1, '6×6 の表で、2 回目が終わって［6］にいる出方に ○', '<div class="sflex"><div>%s</div><div class="stx"><p class="g">和が 6：(1,5)(2,4)(3,3)(4,2)</p><p class="g">和が 8（G で 1 もどる）：(2,6)(3,5)(4,4)(6,2)</p><p class="g">(5,6)：［5］→ S → 6 進んで［6］</p><p class="g">(5,1)(5,3) は S にもどるので ×</p></div></div>' % tb)
    s2 = step(2, '数える', calc([(r'4+4+1=9\ \text{通り}', '表の ○ の数')]))
    return problem([h, s1, s2 + miss(['× (5, 6) を数え忘れる → ○ S にもどったあとも進める'])], nocol=True)


XA, XD, XC, XB, XO = (30, 25), (190, 25), (30, 135), (190, 135), (110, 80)


def o4(d, pr):
    h = H(d, pr) + kata(['証明する 2 つの三角形（△AOC と △BOD）をぬき出し、向きをそろえて並べる', '等しい辺・角に同じ印をつける', '証明のテンプレに入れる。理由は（ ）の中に書く'])
    s1 = step(1, '2 つの三角形を見つける', '<p>△AOC（黄）と △BOD（青）。O で向かい合う角（●）は<b>対頂角</b> → Ⅰ＝ウ</p>', V.fig_x(1), 56)
    s2 = step(2, '向きをそろえて並べ、印をつける', '<p>O を上、A と B を左下、C と D を右下にそろえる。</p><div style="width:110mm;margin:0 auto">%s</div>' % pair(
        [XO, XA, XC], [XO, XB, XD], 'OAC', 'OBD', angs=[(0, ORG, '#ffcc80', None)], sym='≡')
        + '<p><span class="r">AO＝BO</span>（仮定）、<span class="b">CO＝DO</span>（仮定）、● ∠AOC＝∠BOD（対頂角）→ 2 辺とその<b>間の角</b> → Ⅱ＝オ</p>')
    s3 = step(3, '証明のテンプレに入れる', pf([
        ('△AOC と △BOD において',),
        ('AO＝BO', '仮定', '①'),
        ('CO＝DO', '仮定', '②'),
        ('∠AOC＝∠BOD', '<span class="r">対頂角</span>は等しい', '③'),
        ('①，②，③より', '<span class="r">2 組の辺とその間の角</span>がそれぞれ等しい'),
        ('△AOC≡△BOD',),
        ('よって　∠ACO＝∠BDO', '合同な図形の対応する角は等しい'),
        ('<span class="r">錯角</span>が等しいので　AC∥DB', '錯角が等しければ 2 直線は平行'),
    ]) + '<p>→ Ⅲ＝イ（錯角）</p>')
    return problem([h, s1, s2, s3 + miss(['× Ⅱ を「カ 2 組の辺と 1 組の角」とする → ○ 2 辺がはさむ「間の角」でないと合同とはいえない'])])


def o11(d, pr):
    h = H(d, pr) + junban(['わり算を先にする（÷ は分数にして、左から順に）', '− (−2) を ＋2 に直してたす'])
    s1 = step(1, 'わり算の部分を分数にして計算する', calc([
        (r'2-\hl{(-16)\div4\div2}', 'わり算の部分に色'),
        (r'=2-\hl{\dfrac{-16}{4\times2}}', '÷4、÷2 は分母へ'),
        (r'=2-\hl{\dfrac{-16}{8}}=2-(-2)', '16 と 8 を約分。符号はマイナス'),
    ]))
    s2 = step(2, 'ひき算をたし算に直す', calc([(r'=2+2=4', '−(−2)＝＋2')]))
    return problem([h, s1, s2 + miss(['× 2−(−16)＝18 を先に計算する → ○ ÷ が先、＋− はあと'])], pack=True)


OV = {'1（1）': o11, '1（2）': o12, '1（5）': o15, '1（8）': o18, '2（2）': o22, '3（2）': o32, '3（3）': o33, '4': o4}
TITLE, PROBS, COVER = make(2024, OV)
