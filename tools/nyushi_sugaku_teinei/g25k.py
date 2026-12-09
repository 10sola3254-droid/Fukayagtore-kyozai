# -*- coding: utf-8 -*-
"""2025 公立 数学 とてもていねいな解説：大問1 ⑴〜⑼（計算）"""
from tk import *
from tk import tiles, sqtable, ikou_fig, kotae, ref, big

D1 = '大問1　計算と小問'


def g1(no='⑴'):
    h = daimon(D1) + head('大問1 ' + no, '文字の式のたし算（マイナスつき）')
    h += mondai(r'\(-4x+7x\) を計算しなさい。（4点）')
    h += yaru('\\(x\\) の前の数だけを計算して、最後に \\(x\\) をつける。')
    d = dougu('文字の式の読み方', p(r'\(7x\) は「\(x\) が 7 こ」、\(-4x\) は「\(x\) が 4 こ<b>へる</b>」という意味。')
              + p('数直線で考えると：−4 から右へ 7 進む。'))
    f = first('x はたし算・ひき算では変わらない。前の数（−4 と ＋7）だけを計算すればよい。', '前の数だけを取り出す。')
    s1 = step(1, '前の数だけを取り出す', calc([(r'\ac{-4}x\ \bc{+7}x=(\ac{-4}\bc{+7})x', 'x はあとでつける')], big=True))
    s2 = step(2, '−4＋7 を数直線で', center(jumps(-4, [7], -5, 4, 470, 1, BLU), 120) + calc([(r'-4+7=\hl{3}', '−4 から右へ 7 進むと 3')], big=True))
    s3 = step(3, 'x をつける', calc([(r'\hl{3}x', '')], big=True))
    k = kotae(m('3x'), [r'\(3x\)'])
    x = machigai([(r'\(-11x\)（−4−7 とした）', '＋7 は右へ 7 進む → 3'),
                  (r'\(3x^2\)', 'たし算では x は x のまま')])
    return problem([h, d, f, s1, s2, s3, k, x])


def g2(no='⑵'):
    h = head('大問1 ' + no, '正負の数（かけ算とひき算）')
    h += mondai(r'\((-2)\times(-5)-6\) を計算しなさい。（4点）')
    h += yaru('かけ算を先にして、そのあと ひき算をする。')
    d = dougu('計算の順番と、マイナスのかけ算', order_card((2, 3)) + sign_card())
    f = first('「×」は「−」より先に計算するきまり。−5−6 を先にするとまちがい。', '(−2)×(−5) を先に計算する。')
    s1 = step(1, 'かけ算を先に', calc([(r'\BA{(-2)\times(-5)}-6', '青いところを先に'), (r'=\hl{+10}-6', 'マイナスが 2 つ → プラス。2×5＝10')], big=True))
    s2 = step(2, 'ひき算は、数直線で左へ', center(jumps(10, [-6], 0, 12, 470, 1, BLU), 120) + calc([(r'10-6=\hl{4}', '10 から左へ 6')], big=True))
    k = kotae(m('4'), ['4'])
    x = machigai([('−10−6＝−16', '−×− は ＋ → ＋10'), ('(−2)×(−11)（先に −5−6）', '× が先')])
    return problem([h, d, f, s1, s2, k, x])


def g3(no='⑶'):
    h = head('大問1 ' + no, '文字の式のわり算')
    h += mondai(r'\(48xy^2\div3x\div8y\) を計算しなさい。（4点）')
    h += yaru('÷ のうしろを全部<b>下（分母）</b>に入れて 1 本の分数にし、上と下で同じものを消す。')
    d = dougu('わり算は分数にする', p(r'\(\square\div\triangle\div\bigcirc=\dfrac{\square}{\triangle\times\bigcirc}\)　（÷ のうしろは<b>どれも下</b>へ）')
              + p(r'\(y^2=y\times y\)。上と下に同じものがあれば 1 こずつ消せる。'))
    f = first('÷ が 2 つ続くと、順番に計算するのが大変。1 本の分数にすれば、約分だけで終わる。', '÷3x と ÷8y を、両方とも下へ入れる。')
    s1 = step(1, '1 本の分数にする', calc([(r'\dfrac{48xy^2}{\hl{3x}\times\hl{8y}}', '÷ のうしろ 2 つが下へ')], big=True))
    s2 = step(2, 'ばらす', calc([(r'\dfrac{48\times x\times y\times y}{3\times8\times x\times y}', '')], big=True))
    s3 = step(3, '数と文字を別々に約分', calc([
        (r'\text{数：}\dfrac{48}{3\times8}=\dfrac{48}{24}=\hl{2}', ''),
        (r'\text{文字：}\dfrac{\cancel{x}\times\cancel{y}\times y}{\cancel{x}\times\cancel{y}}=\hl{y}', 'x と y を 1 こずつ消す'),
        (r'\text{答え：}2y', ''),
    ], big=True))
    k = kotae(m('2y'), [r'\(2y\)'])
    x = machigai([('8y を上（分子）にかける', '÷ のうしろはどれも下へ'), (r'\(2y^2\)（y を消しわすれ）', '上の y 2 こ − 下の y 1 こ → y 1 こ')])
    return problem([h, d, f, s1, s2, s3, k, x])


def g4(no='⑷'):
    h = head('大問1 ' + no, '1次方程式（x をさがす）')
    h += mondai(r'方程式 \(2x+12=-3x-8\) を解きなさい。（4点）')
    h += yaru('<span class="b">x のつく項は左</span>へ、<span class="o">数だけの項は右</span>へ集めて、「x＝いくつ」にする。')
    d = dougu('移項（＝ の橋をわたる）', p('＝ の反対側へうつすと、<b>符号が反対</b>になる。') + ikou_fig('2x + 12', '−3x − 8', [('R', '−3x', '+3x'), ('L', '+12', '−12')]))
    f = first('x を左にまとめれば、x 1 つの式になる。', '−3x を左へ、12 を右へ移項する。')
    s1 = step(1, '移項する', calc([(r'\bc{2x}\ \oc{+12}=\bc{-3x}\ \oc{-8}', ''), (r'\bc{2x}\ \hl{+3x}=\oc{-8}\ \hl{-12}', '−3x が左へ（−→＋）、12 が右へ（＋→−）')], big=True))
    s2 = step(2, 'まとめる', calc([(r'\hl{5x}=\hl{-20}', '2＋3＝5、−8−12＝−20')], big=True))
    s3 = step(3, '5 でわる', calc([(r'x=\dfrac{-20}{5}=\hl{-4}', '−÷＋ は −')], big=True))
    s4 = step(4, '確かめ', calc([(r'\text{左：}2\times(-4)+12=4', ''), (r'\text{右：}-3\times(-4)-8=4', '同じ → 正しい')]))
    k = kotae(m('x=-4'), [r'\(x=-4\)'])
    x = machigai([('移項で符号を変えない（2x−3x など）', '＝ をこえたら符号は反対'), (r'\(x=4\)', '−20÷5＝−4')])
    return problem([h, d, f, s1, s2, s3, s4, k, x])


def g5(no='⑸'):
    h = head('大問1 ' + no, '√ の計算（分母の √ をなくす・√ を小さく）')
    h += mondai(r'\(\dfrac{21}{\sqrt7}-\sqrt{28}\) を計算しなさい。（4点）')
    h += yaru(r'2 つのかたまりを「\(\square\sqrt7\)」の形にそろえて、\(\sqrt7\) の数をひく。')
    d = d_sqrt()
    f = first('形がちがうと、ひき算できない。同じ「√7 が何こ」の形にそろえる。', '− で区切って 2 つのかたまりに分ける。')
    s1 = step(1, '2 つのかたまりに分ける', calc([(r'\BA{\dfrac{21}{\sqrt7}}\ \ac{-}\ \BB{\sqrt{28}}', '')], big=True))
    s2 = step(2, '<span class="b">青</span>　分母の √ を消す（きまり C）', calc([
        (r'\dfrac{21\times\hl{\sqrt7}}{\sqrt7\times\hl{\sqrt7}}=\dfrac{21\sqrt7}{7}', '上と下に √7。下は 7'),
        (r'=\hl{3}\sqrt7', '21÷7＝3'),
    ]))
    s3 = step(3, '<span class="o">オレンジ</span>　√28 を小さく（きまり B）', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (
        rladder(28, eq=False), calc([(r'28=2\times2\times7', 'はしご算'), (r'\sqrt{28}=\hl{2}\sqrt7', 'ペアの 2 が 1 つ外へ')])))
    s4 = step(4, 'ひく', calc([(r'3\sqrt7-2\sqrt7=\hl{\sqrt7}', '√7 が 3 こ − 2 こ ＝ 1 こ')], big=True))
    k = kotae(m(r'\sqrt7'), [r'\(\sqrt7\)'])
    x = machigai([(r'\(\sqrt{21}\div\sqrt7\) のように √ の中で計算', '分母の √7 は、上と下に √7 をかけて消す'), (r'\(\sqrt{28}=4\sqrt7\)', 'ペア 1 組から出るのは 1 つ → 2√7')])
    return problem([h, d, f, s1, s2, s3, s4, k, x])


def g6(no='⑹'):
    h = head('大問1 ' + no, '因数分解（かけて 40、たして −13）')
    h += mondai(r'\(x^2-13x+40\) を因数分解しなさい。（4点）')
    h += yaru('「かけて ＋40、たして −13」になる 2 つの数をさがして、( )( ) の形にする。')
    d = dougu('因数分解の形', calc([(r'x^2+\bc{(\text{たして})}x+\oc{(\text{かけて})}=(x+\square)(x+\triangle)', '')], big=True)
              + p('かけて ＋（プラス）、たして −（マイナス）→ <b>2 つとも −</b>の数。'))
    f = first('40 は「1×40、2×20…」と組が少ないので、表で全部書き出せば必ず見つかる。', '40 になるかけ算を、1×〇 から順に書き出す。')
    prs = tbl(['かけて 40', 'たすと', ''], [['1 × 40', '41', '×'], ['2 × 20', '22', '×'], ['4 × 10', '14', '×'], ['<b>5 × 8</b>', '<b>13</b>', '<b class="r">○</b>']], 13, hl=[3])
    s1 = step(1, 'かけて 40 の組を書き出す', row(prs, p('たして 13 になるのは <b>5 と 8</b>。') + p('たして <b>−13</b> にするため、2 つとも − にする：<b class="r">−5 と −8</b>')))
    s2 = step(2, '( )( ) にする', calc([(r'x^2-13x+40=(x\hl{-5})(x\hl{-8})', '')], big=True))
    s3 = step(3, '確かめ：4回かける', tbl_mul(['x', '-5'], ['x', '-8'], [['x^2', '-8x'], ['-5x', '+40']]) + calc([(r'x^2-8x-5x+40=x^2-13x+40', 'もとの式にもどった')]))
    k = kotae(m('(x-5)(x-8)'), [r'\((x-5)(x-8)\)'])
    x = machigai([(r'\((x+5)(x+8)\)', '4回かけると ＋13x になってしまう'), (r'\((x-4)(x-10)\)', '−4−10＝−14。−13 にならない')])
    return problem([h, d, f, s1, s2, s3, k, x])


def g7(no='⑺'):
    h = head('大問1 ' + no, '連立方程式（y を消す）')
    h += mondai(r'連立方程式 \(\begin{cases}3x-7y=5\\ 5x-2y=-11\end{cases}\) を解きなさい。（4点）')
    h += yaru('y の前の数をそろえてから<b>ひいて y を消し</b>、x を出す。そのあと y を出す。')
    d = dougu('加減法（ひいて消す）', p('上の式を<b>①</b>、下の式を<b>②</b>とする。') + p('y の前の数が <b>同じ −14 どうし</b>なら、ひくと y が消える（−14−(−14)＝0）。') + dan([7, 2], 14))
    f = first('y の前の数は −7 と −2。7 と 2 の段で、はじめて同じになるのは 14。①を 2 倍、②を 7 倍すれば両方 −14 になる。', '①を 2 倍、②を 7 倍する。')
    s1 = step(1, '①を 2 倍、②を 7 倍', '<div style="display:flex;gap:8mm;flex-wrap:wrap">' + hissan([
        dict(lab='①', t=['3x', '-7y', '=', '5']), dict(mul=True, t=[r'\times2', r'\times2', '', r'\times2']), dict(lab='①×2', t=['6x', '-14y', '=', '10'])]) + hissan([
        dict(lab='②', t=['5x', '-2y', '=', '-11']), dict(mul=True, t=[r'\times7', r'\times7', '', r'\times7']), dict(lab='②×7', t=['35x', '-14y', '=', '-77'])]) + '</div>')
    s2 = step(2, '縦に並べて、ひく（y が消える）', hissan([
        dict(lab='②×7', t=['35x', '-14y', '=', '-77']), dict(lab='①×2', op='-)', t=['6x', '-14y', '=', '10']),
        dict(line=True, t=['29x', '', '=', '-87'], n='35−6＝29、−14−(−14)＝0、−77−10＝−87')]) + calc([(r'x=\dfrac{-87}{29}=\hl{-3}', '29 でわる')], big=True))
    s3 = step(3, 'x＝−3 を①に入れて y を出す', calc([
        (r'3\times\fcolorbox{#c00000}{#ffebee}{$(-3)$}-7y=5', '( ) をつけて入れる'),
        (r'-9-7y=5', ''), (r'-7y=5+9=14', '−9 を右へ'), (r'y=\dfrac{14}{-7}=\hl{-2}', ''),
    ]))
    s4 = step(4, '確かめ（②に入れる）', calc([(r'5\times(-3)-2\times(-2)=-15+4=-11', '②の右と同じ → 正しい')]))
    k = kotae(m(r'x=-3,\ y=-2'), [r'\(x=-3,\ y=-2\)'])
    x = machigai([('−14y−(−14y)＝−28y', '同じものをひくと 0'), ('−77−10＝−67', '−77 から さらに 10 へる → −87')])
    return problem([h, d, f, s1, s2, s3, s4, k, x])


def g8(no='⑻'):
    h = head('大問1 ' + no, '2次方程式（解の公式）')
    h += mondai(r'2次方程式 \(2x^2-x-9=0\) を解きなさい。（4点）')
    h += yaru('a・b・c を見つけて、<b>解の公式に入れるだけ</b>。')
    d = dougu('解の公式（そのまま覚える）', calc([(r'x=\dfrac{-b\pm\sqrt{b^2-4ac}}{2a}', '')], big=True)
              + p('<b class="r">a</b>＝x² の前、<b class="b">b</b>＝x の前、<b class="g">c</b>＝数だけ。− もいっしょに読む。'))
    f = first('かけて −18、たして −1 の整数の組はない。だから解の公式を使う。', 'a・b・c を表に書き出す。')
    tb = tbl(['', '<b class="r">a</b>', '<b class="b">b</b>', '<b class="g">c</b>'], [['\\(2x^2\\hl{-1}x-9=0\\)', '<b class="r">2</b>', '<b class="b">−1</b>', '<b class="g">−9</b>']], 13)
    s1 = step(1, 'a・b・c を見つける', tb + p('−x は「−1x」。b＝<b>−1</b>'))
    s2 = step(2, '部品を 1 つずつ計算', calc([
        (r'-b=-(-1)=\hl{1}', '−(−1) は ＋1'),
        (r'b^2=(-1)\times(-1)=1', ''),
        (r'4ac=4\times2\times(-9)=-72', ''),
        (r'b^2-4ac=1-(-72)=\hl{73}', 'ひく −72 は ＋72'),
        (r'2a=2\times2=\hl{4}', ''),
    ]))
    s3 = step(3, '公式に入れる', calc([(r'x=\hl{\dfrac{1\pm\sqrt{73}}{4}}', '73 は 2,3,5,7 でわれない → √ はそのまま')], big=True))
    k = kotae(m(r'x=\dfrac{1\pm\sqrt{73}}{4}'), [r'\(x=\dfrac{1\pm\sqrt{73}}{4}\)'])
    x = machigai([(r'\(\dfrac{-1\pm\sqrt{73}}{4}\)', '−b は −(−1)＝＋1'), ('1−72＝−71', '−4×2×(−9) は ＋72')])
    return problem([h, d, f, s1, s2, s3, k, x])


def g9(no='⑼'):
    h = head('大問1 ' + no, '反比例の式')
    h += mondai(r'\(y\) は \(x\) に反比例し，\(x=3\) のとき \(y=4\) です。このとき，\(y\) を \(x\) の式で表しなさい。（4点）')
    h += yaru('反比例の式 \\(y=\\dfrac{a}{x}\\) の、<b>a の数</b>を見つける。')
    tb = tbl(['x', '1', '2', '3', '4', '6', '12'], [['y', '12', '6', '<b class="r">4</b>', '3', '2', '1'], ['x × y', '12', '12', '<b class="r">12</b>', '12', '12', '12']], 12.5)
    d = dougu('反比例', calc([(r'y=\dfrac{a}{x}\quad(a=x\times y)', '')], big=True) + p('反比例では、<b>x × y がいつも同じ数（a）</b>になる。') + tb)
    f = first('反比例では x×y が必ず a になる。x＝3、y＝4 がわかっているので、かけるだけで a が出る。', 'x と y をかける。')
    s1 = step(1, 'a を出す', calc([(r'a=x\times y=3\times4=\hl{12}', '')], big=True))
    s2 = step(2, '式に入れる', calc([(r'y=\dfrac{\hl{12}}{x}', '')], big=True))
    k = kotae(m(r'y=\dfrac{12}{x}'), [r'\(y=\dfrac{12}{x}\)'])
    x = machigai([(r'\(y=\dfrac43x\)（比例の式にした）', r'反比例は \(y=\dfrac{a}{x}\)'), (r'\(y=\dfrac{x}{12}\)', 'x は下（分母）')])
    return problem([h, d, f, s1, s2, k, x])
