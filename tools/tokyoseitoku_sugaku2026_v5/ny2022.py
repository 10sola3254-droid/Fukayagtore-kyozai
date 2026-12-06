# -*- coding: utf-8 -*-
from yearbase import *
from common import *
import v3_y2022 as V


def o12(d, pr):
    h = H(d, pr) + junban(['かけ算を先にする（√6×√12＝√72）', '√72、√18 をはしご算で a√2 の形にする', '√2 の数どうしをひく'])
    s1 = step(1, 'かけ算をする', calc([(r'\sqrt6\times\sqrt{12}-\sqrt{18}=\sqrt{72}-\sqrt{18}', '6×12＝72')]))
    s2 = step(2, 'はしご算で √ の中を小さくする', '<div class="sflex"><div>%s</div><div class="stx">%s</div><div>%s</div><div class="stx">%s</div></div>' % (
        ladder(72, [2, 2, 3, 3]), calc([(r'72=2\times2\times3\times3\times2', ''), (r'\sqrt{72}=2\times3\sqrt2=6\sqrt2', '')]),
        ladder(18, [3, 3]), calc([(r'18=3\times3\times2', ''), (r'\sqrt{18}=3\sqrt2', '')])) + '<p class="g">同じ数が 2 つで 1 つ外に出る（2×2 → 外に 2、3×3 → 外に 3）</p>')
    s3 = step(3, 'ひく', calc([(r'6\sqrt2-3\sqrt2=(6-3)\sqrt2=3\sqrt2', '√2 を文字のように考える')]))
    return problem([h, s1, s2, s3 + miss([r'× \(\sqrt{72}-\sqrt{18}=\sqrt{54}\) → ○ √ の中どうしはひけない'])], pack=True)


def o13(d, pr):
    h = H(d, pr, ans=r'$-\dfrac{1}{6}a-\dfrac{5}{6}b$　または　$\dfrac{-a-5b}{6}$') + junban([r'\(\dfrac13(a-b)\) を \(\dfrac{a-b}{3}\)、\(\dfrac12(a+b)\) を \(\dfrac{a+b}{2}\) と書きかえる', '分母を 6 にそろえる（通分）', '分子のかっこをはずす（−3 は 2 つの項にかける）', '分子をまとめる'])
    s1 = step(1, '1 つずつの分数に書きかえる', calc([
        (r'\dfrac{1}{3}(a-b)-\dfrac{1}{2}(a+b)=\dfrac{a-b}{3}-\dfrac{a+b}{2}', r'\(\dfrac13\times(a-b)=\dfrac{1\times(a-b)}{3}\)'),
    ]))
    s2 = step(2, '分母を 6 にそろえる（通分）', calc([
        (r'=\dfrac{(a-b)\times\hl{2}}{3\times\hl{2}}-\dfrac{(a+b)\times\hl{3}}{2\times\hl{3}}', '分母と分子に同じ数をかける'),
        (r'=\dfrac{2(a-b)}{6}-\dfrac{3(a+b)}{6}', ''),
        (r'=\dfrac{2(a-b)-3(a+b)}{6}', '分母が同じなので 1 つにまとめる'),
    ]))
    s3 = step(3, '分子のかっこをはずしてまとめる', calc([
        (r'=\dfrac{2a-2b\textcolor{#c00000}{-3a-3b}}{6}', '−3 を a にも b にもかける'),
        (r'=\dfrac{-a-5b}{6}', '2a−3a＝−a、−2b−3b＝−5b'),
    ]))
    return problem([h, s1, s2, s3 + miss(['× −3(a＋b) を −3a＋3b とする → ○ −3 から 2 本矢印をかいてかける'])])


def o14(d, pr):
    return convert(pr, d, extra={0: pairs(-28, -3, [(1, -28), (2, -14), (4, -7), (7, -4)])})


def o15(d, pr):
    h = H(d, pr) + junban(['上の式を①、下の式を②とする', 'y の係数を 3 と −3 にそろえる（②×3）', '縦に並べてたし、y を消して x を求める', 'x を②に代入して y を求める'])
    s1 = step(1, '②を 3 倍する', '<p class="g">全部の項に 3 をかける</p>' + hissan([
        dict(lab='②', t=['2x', '-y', '=', '4']),
        dict(mul=True, t=[r'\times3', r'\times3', '', r'\times3']),
        dict(lab='②×3', t=['6x', '-3y', '=', '12']),
    ]))
    s2 = step(2, '縦に並べてたす（y が消える）', hissan([
        dict(lab='①', t=['5x', '+3y', '=', '-1']),
        dict(lab='②×3', op='+)', t=['6x', '-3y', '=', '12']),
        dict(line=True, t=['11x', '', '=', '11']),
    ]) + '<p class="g">縦にたす：5x＋6x＝11x、＋3y−3y＝0（y が消える）、−1＋12＝11</p>' + calc([(r'x=\dfrac{11}{11}=1', '両辺を 11 でわる')]))
    s3 = step(3, 'x＝1 を②に代入する', calc([
        (r'2\textcolor{#c00000}{x}-y=4', '②'),
        (r'2\times\fcolorbox{#c00000}{#ffebee}{$1$}-y=4', 'x のところに 1 を入れる'),
        (r'2-y=4', ''),
        (r'-y=4-2=2', '2 を右へ移項'),
        (r'y=-2', '両辺に −1 をかける'),
    ]) + why('確かめ：①に入れると 5×1＋3×(−2)＝5−6＝−1 → OK'))
    return problem([h, s1, s2, s3 + miss(['× ②×3 で右辺の 4 に 3 をかけ忘れる → ○ 全部の項にかける'])])


def o16(d, pr):
    return convert(pr, d, extra={0: '<p>( )( ) にできるか：かけて 3、たして −5 の組</p>' + pairs(3, -5, [(1, 3), (-1, -3)]) + '<p>→ ない → 解の公式</p>'})


def o32(d, pr):
    h = H(d, pr) + kata(['AB と BA は同じ直線（同時に 2 枚なので順番なし）', 'アルファベット順に、自分より後ろの文字とだけ組む樹形図をかく'])
    L = 'ABCDEF'
    tr, cnt, tot = tree(list('ABCDE'), lambda a: list(L[L.index(a) + 1:]), lambda a, b: False, cols=3, rh=21, leaf=lambda a, b: a + b, lab=('1枚目', '2枚目'))
    assert tot == 15
    s1 = step(1, '樹形図を全部かく（後ろの文字とだけ組む）', tr)
    s2 = step(2, '数える', calc([(r'5+4+3+2+1=15\ \text{本}', 'A から 5 本、B から 4 本 …')]))
    return problem([h, s1, s2 + miss(['× 6×5＝30 本とする → ○ AB と BA を 2 回数えている'])], nocol=True)


def o41(d, pr):
    A_, B_, C_ = (3, 0), (0, 5.196), (6, 5.196)
    D_ = (5, 3.464)
    F_ = (7, 0)
    h = H(d, pr, fig=V.fig_rhombus(0), figw=50)
    h += kata(['△ABD と △ACF を同じ向きにそろえて並べる', '辺 2 組はひし形・正三角形から、間の角は平行線の錯角から', '証明のテンプレに入れる。理由は（ ）の中に書く'])
    s1 = step(1, '向きをそろえて並べ、印をつける', '<div style="width:110mm;margin:0 auto">%s</div>' % pair(
        [A_, B_, D_], [A_, C_, F_], 'ABD', 'ACF', angs=[(0, ORG, '#ffcc80', None)], sides=[(0, 1, '／', '／', RED), (0, 2, '〃', '〃', BLU)], sym='≡')
        + '<p><span class="r">AB＝AC</span>（正三角形）、<span class="b">AD＝AF</span>（ひし形）、● ∠BAD＝∠CAF → 2 辺とその<b>間の角</b></p>')
    s2 = step(2, '証明のテンプレに入れる', pf([
        ('△ABD と △ACF において',),
        ('<span class="r">AD＝AF</span>（ア）', 'ひし形の 4 つの辺は等しい', '①'),
        ('<span class="r">AB＝AC</span>（イ）', '正三角形の 3 つの辺は等しい', '②'),
        ('∠BAD＝∠ACB', '正三角形の角はどれも 60°', '③'),
        ('<span class="r">∠ACB＝∠CAF</span>（ウ）', 'AF∥BC で、平行線の錯角は等しい', '④'),
        ('<span class="r">∠BAD＝∠CAF</span>（エ）', '③、④より', '⑤'),
        ('①，②，⑤より', '<span class="r">2 組の辺とその間の角がそれぞれ等しい</span>（オ）'),
        ('△ABD≡△ACF',),
    ]))
    return problem([h, s1, s2 + miss(['× エ を ∠ABD＝∠ACF とする → ○ 等しい 2 辺 AB・AD がつくる角（頂点 A の角）を選ぶ'])])


OV = {'1（2）': o12, '1（3）': o13, '1（4）': o14, '1（5）': o15, '1（6）': o16, '3（2）': o32, '4（1）': o41}
TITLE, PROBS, COVER = make(2022, OV)
