# -*- coding: utf-8 -*-
"""2024 公立 数学 とてもていねいな解説：大問1 ⑴〜⑼（計算）"""
from tk import *
from tk import tiles, sqtable, ikou_fig, kotae, ref, big

D1 = '大問1　計算と小問'


def g1(no='⑴'):
    h = daimon(D1) + head('大問1 ' + no, '文字の式のひき算')
    h += mondai(r'\(5x-3x\) を計算しなさい。（4点）')
    h += yaru('\\(x\\) の前の数だけを計算して、最後に \\(x\\) をつける。')
    d = dougu('文字の式の読み方', p(r'\(5x\) は「\(x\) が 5 こ」。\(-3x\) は「\(x\) が 3 こ<b>へる</b>」。')
              + tiles([(5, 'x', '#bbdefb', '5x（5 こ）'), '−', (3, 'x', '#ffcdd2', '3x（3 こ へる）')]) + p('5 こから 3 こ取ると、のこりは 2 こ。'))
    f = first('たし算・ひき算では x は変わらない。前の数（5 と −3）だけを計算する。', '前の数だけを取り出す。')
    s1 = step(1, '前の数だけを取り出す', calc([(r'\bc{5}x\ \ac{-3}x=(\bc{5}\ac{-3})x', 'x はあとでつける')], big=True))
    s2 = step(2, '5−3 を数直線で', center(jumps(5, [-3], 0, 6, 470, 1, BLU), 120) + calc([(r'5-3=\hl{2}', '5 から左へ 3')], big=True))
    s3 = step(3, 'x をつける', calc([(r'\hl{2}x', '')], big=True))
    k = kotae(m('2x'), [r'\(2x\)'])
    x = machigai([('2（x を書きわすれ）', 'x はそのまま残る'), (r'\(2x^2\)', 'ひき算では x は x のまま')])
    return problem([h, d, f, s1, s2, s3, k, x])


def g2(no='⑵'):
    h = head('大問1 ' + no, '正負の数（かけ算とひき算）')
    h += mondai(r'\(2\times(-4)-1\) を計算しなさい。（4点）')
    h += yaru('かけ算を先にして、そのあと ひき算をする。')
    d = dougu('計算の順番と、マイナスのかけ算', order_card((2, 3)) + sign_card())
    f = first('「×」は「−」より先。−4−1 を先にするとまちがい。', '2×(−4) を先に計算する。')
    s1 = step(1, 'かけ算を先に', calc([(r'\BA{2\times(-4)}-1', '青いところを先に'), (r'=\hl{-8}-1', '＋×− は −。2×4＝8')], big=True))
    s2 = step(2, 'ひき算は、数直線で左へ', center(jumps(-8, [-1], -10, 0, 470, 1, BLU), 120) + calc([(r'-8-1=\hl{-9}', '−8 から さらに左へ 1')], big=True))
    k = kotae(m('-9'), ['−9'])
    x = machigai([('−8＋1＝−7', '−1 は左へ → −9'), ('2×(−5)＝−10（先に −4−1）', '× が先')])
    return problem([h, d, f, s1, s2, k, x])


def g3(no='⑶'):
    h = head('大問1 ' + no, '文字の式のかけ算・わり算')
    h += mondai(r'\(6x^2y\times12y\div4x\) を計算しなさい。（4点）')
    h += yaru('÷ のうしろだけを<b>下（分母）</b>に入れて 1 本の分数にし、上と下で同じものを消す。')
    d = dougu('わり算は分数にする', p(r'\(\square\times\triangle\div\bigcirc=\dfrac{\square\times\triangle}{\bigcirc}\)　（÷ のすぐうしろだけ下へ）')
              + p(r'\(x^2=x\times x\)。上と下に同じものがあれば 1 こずつ消せる。'))
    f = first('× と ÷ がまざっていても、1 本の分数にすれば約分だけで終わる。', '÷4x の 4x を下に入れる。')
    s1 = step(1, '1 本の分数にする', calc([(r'\dfrac{6x^2y\times12y}{\hl{4x}}', '4x だけが下へ。12y は上')], big=True))
    s2 = step(2, 'ばらす', calc([(r'\dfrac{6\times12\times x\times x\times y\times y}{4\times x}', '')], big=True))
    s3 = step(3, '数と文字を別々に約分', calc([
        (r'\text{数：}\dfrac{6\times12}{4}=\dfrac{72}{4}=\hl{18}', ''),
        (r'\text{文字：}\dfrac{\cancel{x}\times x\times y\times y}{\cancel{x}}=\hl{xy^2}', 'x を 1 こ消す'),
        (r'\text{答え：}18xy^2', ''),
    ], big=True))
    k = kotae(m('18xy^2'), [r'\(18xy^2\)'])
    x = machigai([('12y も下に入れる', '下に入るのは ÷ のうしろだけ'), (r'\(18x^2y^2\)（x を消しわすれ）', '上の x 2 こ − 下の x 1 こ → x 1 こ')])
    return problem([h, d, f, s1, s2, s3, k, x])


def g4(no='⑷'):
    h = head('大問1 ' + no, '1次方程式（x をさがす）')
    h += mondai(r'方程式 \(5x-7=6x-3\) を解きなさい。（4点）')
    h += yaru('<span class="b">x のつく項は左</span>へ、<span class="o">数だけの項は右</span>へ集めて、「x＝いくつ」にする。')
    d = dougu('移項（＝ の橋をわたる）', p('＝ の反対側へうつすと、<b>符号が反対</b>になる。') + ikou_fig('5x − 7', '6x − 3', [('R', '6x', '−6x'), ('L', '−7', '+7')]))
    f = first('x を左にまとめれば、x 1 つの式になる。', '6x を左へ、−7 を右へ移項する。')
    s1 = step(1, '移項する', calc([(r'\bc{5x}\ \oc{-7}=\bc{6x}\ \oc{-3}', ''), (r'\bc{5x}\ \hl{-6x}=\oc{-3}\ \hl{+7}', '6x が左へ（＋→−）、−7 が右へ（−→＋）')], big=True))
    s2 = step(2, 'まとめる', calc([(r'\hl{-x}=\hl{4}', '5−6＝−1、−3＋7＝4')], big=True))
    s3 = step(3, '−1 でわる', calc([(r'x=\dfrac{4}{-1}=\hl{-4}', '−x は「−1x」')], big=True))
    s4 = step(4, '確かめ', calc([(r'\text{左：}5\times(-4)-7=-27', ''), (r'\text{右：}6\times(-4)-3=-27', '同じ → 正しい')]))
    k = kotae(m('x=-4'), [r'\(x=-4\)'])
    x = machigai([(r'\(x=4\)（−x の − を落とした）', '−x＝4 → x＝−4'), ('移項で符号を変えない', '＝ をこえたら符号は反対')])
    return problem([h, d, f, s1, s2, s3, s4, k, x])


def g5(no='⑸'):
    h = head('大問1 ' + no, '√ の計算（√ を小さくしてたす）')
    h += mondai(r'\(\sqrt{12}+\sqrt3\) を計算しなさい。（4点）')
    h += yaru(r'\(\sqrt{12}\) を「\(\square\sqrt3\)」の形にして、\(\sqrt3\) の数をたす。')
    d = d_sqrt()
    f = first('√12 と √3 は形がちがうのでたせない。√12 を小さくして √3 の形にそろえる。', '√12 をはしご算でわる。')
    s1 = step(1, '√12 を小さく（きまり B）', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (
        rladder(12, eq=False), calc([(r'12=2\times2\times3', 'はしご算'), (r'\sqrt{12}=\hl{2}\sqrt3', 'ペアの 2 が 1 つ外へ')])))
    s2 = step(2, 'たす', calc([(r'2\sqrt3+\sqrt3=\hl{3\sqrt3}', '√3 が 2 こ ＋ 1 こ ＝ 3 こ')], big=True))
    k = kotae(m(r'3\sqrt3'), [r'\(3\sqrt3\)'])
    x = machigai([(r'\(\sqrt{15}\)（中どうしをたした）', '√ の中はたせない'), (r'\(2\sqrt3+\sqrt3=2\sqrt6\)', '√3 の数だけをたす')])
    return problem([h, d, f, s1, s2, k, x])


def g6(no='⑹'):
    h = head('大問1 ' + no, '因数分解（かけて −72、たして −1）')
    h += mondai(r'\(x^2-x-72\) を因数分解しなさい。（4点）')
    h += yaru('「かけて −72、たして −1」になる 2 つの数をさがして、( )( ) の形にする。')
    d = dougu('因数分解の形', calc([(r'x^2+\bc{(\text{たして})}x+\oc{(\text{かけて})}=(x+\square)(x+\triangle)', '')], big=True)
              + p('かけて −（マイナス）→ <b>1 つが ＋、1 つが −</b>。たして −1 → <b>大きい方に −</b>、差は 1。'))
    f = first('72 の組を 1×〇 から書き出して、差が 1 の組をさがせば必ず見つかる。', '72 になるかけ算を順に書き出す。')
    prs = tbl(['かけて 72', '差', ''], [['1 × 72', '71', '×'], ['2 × 36', '34', '×'], ['3 × 24', '21', '×'], ['4 × 18', '14', '×'], ['6 × 12', '6', '×'], ['<b>8 × 9</b>', '<b>1</b>', '<b class="r">○</b>']], 13, hl=[5])
    s1 = step(1, 'かけて 72 の組を書き出す', row(prs, p('差が 1 になるのは <b>8 と 9</b>。') + p('たして <b>−1</b> にするため、大きい 9 に − をつける：<b class="r">＋8 と −9</b>')))
    s2 = step(2, '( )( ) にする', calc([(r'x^2-x-72=(x\hl{+8})(x\hl{-9})', '')], big=True))
    s3 = step(3, '確かめ：4回かける', tbl_mul(['x', '+8'], ['x', '-9'], [['x^2', '-9x'], ['+8x', '-72']]) + calc([(r'x^2-9x+8x-72=x^2-x-72', 'もとの式にもどった')]))
    k = kotae(m('(x+8)(x-9)'), [r'\((x+8)(x-9)\)'])
    x = machigai([(r'\((x-8)(x+9)\)', '4回かけると ＋x になる。大きい方に −'), (r'\((x-8)(x-9)\)', 'かけて ＋72 になってしまう')])
    return problem([h, d, f, s1, s2, s3, k, x])


def g7(no='⑺'):
    h = head('大問1 ' + no, '連立方程式（y を消す）')
    h += mondai(r'連立方程式 \(\begin{cases}6x-y=10\\ 4x+3y=-8\end{cases}\) を解きなさい。（4点）')
    h += yaru('y の前の数を <b>−3 と ＋3</b> にそろえてから<b>たして y を消し</b>、x を出す。そのあと y を出す。')
    d = dougu('加減法（たして消す）', p('上の式を<b>①</b>、下の式を<b>②</b>とする。') + p('y の前が <b>−3 と ＋3</b> なら、たすと y が消える（−3＋3＝0）。'))
    f = first('y の前の数は −1 と ＋3。①を 3 倍すれば −3 になり、②の ＋3 とたして消える。', '①を 3 倍する。')
    s1 = step(1, '①を 3 倍（全部の項に）', hissan([
        dict(lab='①', t=['6x', '-y', '=', '10']), dict(mul=True, t=[r'\times3', r'\times3', '', r'\times3']), dict(lab='①×3', t=['18x', '-3y', '=', '30'])]))
    s2 = step(2, '縦に並べて、たす（y が消える）', hissan([
        dict(lab='①×3', t=['18x', '-3y', '=', '30']), dict(lab='②', op='+)', t=['4x', '+3y', '=', '-8']),
        dict(line=True, t=['22x', '', '=', '22'], n='18＋4＝22、−3y＋3y＝0、30＋(−8)＝22')]) + calc([(r'x=\dfrac{22}{22}=\hl{1}', '22 でわる')], big=True))
    s3 = step(3, 'x＝1 を①に入れて y を出す', calc([
        (r'6\times\fcolorbox{#c00000}{#ffebee}{$1$}-y=10', 'x のところに 1'),
        (r'6-y=10', ''), (r'-y=10-6=4', '6 を右へ'), (r'y=\hl{-4}', '−y＝4 → y＝−4'),
    ]))
    s4 = step(4, '確かめ（②に入れる）', calc([(r'4\times1+3\times(-4)=4-12=-8', '②の右と同じ → 正しい')]))
    k = kotae(m(r'x=1,\ y=-4'), [r'\(x=1,\ y=-4\)'])
    x = machigai([('①×3 で 10 に 3 をかけわすれる', '＝ の右にもかける → 30'), ('y＝4', '−y＝4 なので y＝−4')])
    return problem([h, d, f, s1, s2, s3, s4, k, x])


def g8(no='⑻'):
    h = head('大問1 ' + no, '2次方程式（解の公式）')
    h += mondai(r'2次方程式 \(2x^2+7x+1=0\) を解きなさい。（4点）')
    h += yaru('a・b・c を見つけて、<b>解の公式に入れるだけ</b>。')
    d = dougu('解の公式（そのまま覚える）', calc([(r'x=\dfrac{-b\pm\sqrt{b^2-4ac}}{2a}', '')], big=True)
              + p('<b class="r">a</b>＝x² の前、<b class="b">b</b>＝x の前、<b class="g">c</b>＝数だけ。'))
    f = first('x² の前が 2 で、かけて・たしての組では解けない。だから解の公式を使う。', 'a・b・c を表に書き出す。')
    tb = tbl(['', '<b class="r">a</b>', '<b class="b">b</b>', '<b class="g">c</b>'], [['\\(2x^2+7x+1=0\\)', '<b class="r">2</b>', '<b class="b">7</b>', '<b class="g">1</b>']], 13)
    s1 = step(1, 'a・b・c を見つける', tb)
    s2 = step(2, '部品を 1 つずつ計算', calc([
        (r'-b=\hl{-7}', ''),
        (r'b^2=7\times7=49', ''),
        (r'4ac=4\times2\times1=8', ''),
        (r'b^2-4ac=49-8=\hl{41}', ''),
        (r'2a=2\times2=\hl{4}', ''),
    ]))
    s3 = step(3, '公式に入れる', calc([(r'x=\hl{\dfrac{-7\pm\sqrt{41}}{4}}', '41 は 2,3,5 でわれない → √ はそのまま')], big=True))
    k = kotae(m(r'x=\dfrac{-7\pm\sqrt{41}}{4}'), [r'\(x=\dfrac{-7\pm\sqrt{41}}{4}\)'])
    x = machigai([('49＋8＝57', 'b²−4ac なので 49−8'), ('分母を 2 にする', '2a＝2×2＝4')])
    return problem([h, d, f, s1, s2, s3, k, x])


def g9(no='⑼'):
    h = head('大問1 ' + no, '1次関数の式（傾きと 1 点）')
    h += mondai(r'\(y\) が \(x\) の一次関数で，そのグラフの傾きが 2 で，点 \((-3,\ -2)\) を通るとき，この一次関数の式を求めなさい。（4点）')
    h += yaru('\\(y=2x+b\\) の <b>b（切片）</b>を見つける。')
    d = d_line()
    f = first('傾きは 2 とわかっている。わからないのは b だけ。通る点の x と y を入れれば b が出る。', '\\(y=2x+b\\) に x＝−3、y＝−2 を入れる。')
    s1 = step(1, '点を入れる', calc([(r'\fcolorbox{#c00000}{#ffebee}{$-2$}=2\times\fcolorbox{#1565c0}{#e3f2fd}{$(-3)$}+b', 'y に −2、x に −3')], big=True))
    s2 = step(2, 'b を出す', calc([(r'-2=-6+b', '2×(−3)＝−6'), (r'b=-2+6=\hl{4}', '−6 を左へ（−→＋）')], big=True))
    s3 = step(3, '式にする', calc([(r'y=2x+\hl{4}', '')], big=True))
    k = kotae(m('y=2x+4'), [r'\(y=2x+4\)'])
    x = machigai([('x と y を逆に入れる', '(x, y)＝(−3, −2)。前が x'), ('b＝−8（−2−6）', '−6 を左へうつすと ＋6')])
    return problem([h, d, f, s1, s2, s3, k, x])
