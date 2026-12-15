# -*- coding: utf-8 -*-
"""2021 学力検査 大問1 ⑴〜⑻（計算）"""
from kit2 import *


def p1(no='⑴'):
    h = head('文字式の計算', U1 + no, '同じ文字の項をまとめる')
    h += mondai(r'\(4x-9x\) を計算しなさい。（4点）') + answer(m('-5x'))
    h += junban(['係数（数の部分）どうしを計算する', '文字 x はそのままつける'])
    s = step(1, '係数どうしを計算する', calc([
        (r'4x-9x', ''),
        (r'=(4-9)x', '係数どうしをひく'),
        (r'=-5x', '4−9＝−5（9 の方が大きいので −）'),
    ]))
    return problem([h, s + miss([r'× \(5x\) → ○ 4 から 9 はひけないので答えは −', r'× \(-5\)（x を落とした） → ○ x はそのまま残す'])], pack=True)


def p2(no='⑵'):
    h = head('正負の数', U1 + no, 'かけ算を先に計算する')
    h += mondai(r'\(-3+(-4)\times5\) を計算しなさい。（4点）') + answer(m('-23'))
    h += junban(['かけ算（×）を先に計算', 'たし算をする'])
    s = step(1, 'かけ算 → たし算', calc([
        (r'-3+(-4)\times5', ''),
        (r'=-3+\colorbox{#fff59d}{$(-20)$}', '− × ＋ は −。4×5＝20'),
        (r'=-3-20', '＋(−20) は −20'),
        (r'=-23', '同じ符号（−と−）は たして − をつける'),
    ]))
    return problem([h, s + miss([r'× \(-35\)（先に −3＋(−4)＝−7 を計算した） → ○ × が先', r'× \(17\) → ○ −3−20 は 3＋20＝23 に − をつける'])], pack=True)


def p3(no='⑶'):
    h = head('式の計算', U1 + no, '単項式の乗除')
    h += mondai(r'\(4xy\div8x\times6y\) を計算しなさい。（4点）') + answer(m('3y^2'))
    h += junban(['÷8x は分母へ、×6y は分子へ入れて 1 本の分数にする', '数どうし・文字どうしを約分する'])
    s = step(1, '1 本の分数にして約分', calc([
        (r'4xy\div8x\times6y', ''),
        (r'=\dfrac{4xy\times6y}{8x}', '÷8x は分母、×6y は分子'),
        (r'=\dfrac{4\times6\times x\times y\times y}{8\times x}', 'かけ算の形にばらす'),
        (r'=\dfrac{\overset{3}{\cancel{24}}\times\cancel{x}\times y\times y}{\underset{1}{\cancel{8}}\times\cancel{x}}', '4×6＝24、24÷8＝3、x を消す'),
        (r'=3y^2', '残りは y が 2 つ'),
    ]))
    return problem([h, s + miss([r'× \(\dfrac{1}{12}\)…（8x×6y を先に計算して分母に入れた） → ○ 左から順に。×6y は分子', r'× \(3y\) → ○ y×y＝y²'])], pack=True)


def p4(no='⑷'):
    h = head('1次方程式', U1 + no, '移項して解く')
    h += mondai(r'方程式 \(3x+2=5x-6\) を解きなさい。（4点）') + answer(m('x=4'))
    h += junban(['x の項を左、数を右に移項する（符号を変える）', 'まとめる', 'x の係数でわる'])
    s = step(1, '移項 → まとめる → わる', calc([
        (r'3x+2=5x-6', ''),
        (r'3x-5x=-6-2', '5x を左へ（＋→−）、2 を右へ（＋→−）'),
        (r'-2x=-8', '3−5＝−2、−6−2＝−8'),
        (r'x=\dfrac{-8}{-2}=4', '両辺を −2 でわる（− どうしで ＋）'),
    ]))
    return problem([h, s + miss([r'× \(x=-4\) → ○ −8÷(−2) は ＋4', '× 移項で符号を変えない → ○ 反対の辺へ移すときは ＋⇔− を入れかえる'])], pack=True)


def p5(no='⑸'):
    h = head('平方根', U1 + no, '分母の有理化')
    h += mondai(r'\(2\sqrt3-\dfrac{15}{\sqrt3}\) を計算しなさい。（4点）') + answer(m(r'-3\sqrt3'))
    h += junban([r'\(\dfrac{15}{\sqrt3}\) は分母と分子に \(\sqrt3\) をかけて、分母から √ をなくす', r'\(\sqrt3\) の数どうしをひく'])
    s1 = step(1, r'\(\dfrac{15}{\sqrt3}\) の分母の √ をなくす', calc([
        (r'\dfrac{15}{\sqrt3}=\dfrac{15\times\sqrt3}{\sqrt3\times\sqrt3}', '分母と分子に √3 をかける'),
        (r'=\dfrac{15\sqrt3}{3}', '√3×√3＝3'),
        (r'=5\sqrt3', '15÷3＝5'),
    ]))
    s2 = step(2, 'ひく', calc([
        (r'2\sqrt3-5\sqrt3', ''),
        (r'=(2-5)\sqrt3', '√3 を文字のように考える'),
        (r'=-3\sqrt3', ''),
    ]))
    return problem([h, s1, s2 + miss([r'× \(\dfrac{15\sqrt3}{3}\) のまま → ○ 15÷3＝5 まで約分', r'× \(3\sqrt3\) → ○ 2−5＝−3 なので −'])], pack=True)


def p6(no='⑹'):
    h = head('因数分解', U1 + no, 'かけて −18、たして ＋7')
    h += mondai(r'\(x^2+7x-18\) を因数分解しなさい。（4点）') + answer(m('(x+9)(x-2)'))
    h += junban(['かけて −18、たして ＋7 になる 2 つの数をさがす', '18 を 1×〇、2×〇… と順に組にする（かけて − → 符号は ＋ と − が 1 つずつ）', '4回かけて、もとにもどるか確かめる'])
    st1 = step(1, '組をさがす', '<p>かけて −18 → 片方が ＋、片方が −。まず、ひいて 7 になる組をさがす。</p>'
               + '<div style="display:flex;gap:8mm;align-items:center">%s%s</div>' % (ladder(18, [2, 3]), pairs_table(18, [(1, 18, 17), (2, 9, 7), (3, 6, 3)], '2 数の差', (2, 9)))
               + calc([(r'(+9)\times(-2)=-18,\quad(+9)+(-2)=+7', '大きい方（9）を ＋ にすると、たして ＋7'), (r'x^2+7x-18=(x+9)(x-2)', '')]))
    st2 = step(2, '4回かけて確かめる', calc([
        (r'(x+9)(x-2)=x\times x+x\times(-2)+9\times x+9\times(-2)', '①x×x ②x×(−2) ③9×x ④9×(−2)'),
        (r'=x^2-2x+9x-18', ''),
        (r'=x^2+7x-18', 'もとの式にもどった'),
    ]))
    return problem([h, st1, st2 + miss([r'× \((x-9)(x+2)\) → 4回かけると \(-7x\) になってしまう。＋7x にするには 9 の方を ＋'])])


def p7(no='⑺'):
    h = head('連立方程式', U1 + no, '加減法で y を消す')
    h += mondai(r'連立方程式 \(\begin{cases}5x-4y=9\\ 2x-3y=5\end{cases}\) を解きなさい。（4点）') + answer(m(r'x=1,\ y=-1'))
    h += junban(['上の式を①、下の式を②とする', 'y の係数を −12 にそろえる（①×3、②×4）', '縦に並べて、ひいて y を消し、x を求める', 'x を②に代入して y を求める'])
    st1 = step(1, '①を3倍、②を4倍して y の係数をそろえる', '<p class="g">全部の項に同じ数をかける</p>' + '<div style="display:flex;gap:8mm;flex-wrap:wrap">' + hissan([
        dict(lab='①', t=['5x', '-4y', '=', '9']),
        dict(mul=True, t=[r'\times3', r'\times3', '', r'\times3']),
        dict(lab='①×3', t=['15x', '-12y', '=', '27']),
    ]) + hissan([
        dict(lab='②', t=['2x', '-3y', '=', '5']),
        dict(mul=True, t=[r'\times4', r'\times4', '', r'\times4']),
        dict(lab='②×4', t=['8x', '-12y', '=', '20']),
    ]) + '</div>')
    st2 = step(2, '縦に並べてひく（y が消える）', hissan([
        dict(lab='①×3', t=['15x', '-12y', '=', '27']),
        dict(lab='②×4', op='-)', t=['8x', '-12y', '=', '20']),
        dict(line=True, t=['7x', '', '=', '7']),
    ]) + '<p class="g">縦にひく：15x−8x＝7x、−12y−(−12y)＝0（y が消える）、27−20＝7</p>' + calc([(r'x=\dfrac{7}{7}=1', '両辺を 7 でわる')]))
    st3 = step(3, 'x＝1 を②に代入する', calc([
        (r'2\textcolor{#c00000}{x}-3y=5', '②'),
        (r'2\times\fcolorbox{#c00000}{#ffebee}{$1$}-3y=5', 'x のところに 1 を入れる'),
        (r'2-3y=5', '2×1＝2'),
        (r'-3y=5-2', '2 を右へ移項'),
        (r'-3y=3', ''),
        (r'y=\dfrac{3}{-3}=-1', '両辺を −3 でわる'),
    ]))
    return problem([h, st1, st2, st3 + miss(['× 符号が同じ（−12y と −12y）のに、たしてしまう → ○ 符号が同じときは ひく', '× y＝1 → ○ 3÷(−3)＝−1'])])


def p8(no='⑻'):
    h = head('2次方程式', U1 + no, '解の公式を使う')
    h += mondai(r'2次方程式 \(2x^2-5x+1=0\) を解きなさい。（4点）') + answer(m(r'x=\dfrac{5\pm\sqrt{17}}{4}'))
    h += junban([r'\(a,\ b,\ c\) を読みとる（\(ax^2+bx+c=0\)）', '解の公式に代入する', '√ の中を計算し、簡単にできるか調べる'])
    s1 = step(1, 'a, b, c を読みとる', '<p>\\(2x^2-5x+1=0\\) → \\(a=2,\\ b=-5,\\ c=1\\)</p>'
              '<p>解の公式　\\(x=\\dfrac{-b\\pm\\sqrt{b^2-4ac}}{2a}\\)</p>')
    s2 = step(2, '代入して計算する', calc([
        (r'x=\dfrac{-(-5)\pm\sqrt{(-5)^2-4\times2\times1}}{2\times2}', 'b＝−5 は（ ）をつけて入れる'),
        (r'=\dfrac{5\pm\sqrt{25-8}}{4}', '−(−5)＝5、(−5)²＝25、4×2×1＝8'),
        (r'=\dfrac{5\pm\sqrt{17}}{4}', '17 は素数 → これ以上簡単にできない'),
    ]))
    return problem([h, s1, s2 + miss([r'× \(-5\pm\)… → ○ \(-b\) は \(-(-5)=+5\)', r'× 分母を 2 にする → ○ 分母は \(2a=2\times2=4\)'])])
