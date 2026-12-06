# -*- coding: utf-8 -*-
"""2024 学力検査 大問1 ⑴〜⑼（計算）"""
from kit import *
from y25k import pairs_table


def p1(no='⑴'):
    h = head('文字式の計算', U1 + no, '同じ文字の項をまとめる')
    h += mondai(r'\(5x-3x\) を計算しなさい。（4点）') + answer(m('2x'))
    h += junban(['係数（数の部分）どうしを計算する', '文字 x はそのままつける'])
    s = step(1, '係数どうしを計算する', calc([
        (r'5x-3x', ''),
        (r'=(5-3)x', '係数どうしをひく'),
        (r'=2x', '5−3＝2'),
    ]))
    return problem([h, s + miss([r'× \(2\)（x を書き忘れ） → ○ 文字はそのまま残る', r'× \(2x^2\) → ○ たし算・ひき算では x は x のまま'])], pack=True)


def p2(no='⑵'):
    h = head('正負の数', U1 + no, 'かけ算を先に計算する')
    h += mondai(r'\(2\times(-4)-1\) を計算しなさい。（4点）') + answer(m('-9'))
    h += junban(['かけ算（×）を先に計算', 'そのあと、ひき算'])
    s = step(1, 'かけ算 → ひき算', calc([
        (r'2\times(-4)-1', ''),
        (r'=\colorbox{#fff59d}{$-8$}-1', '＋ × − は −。2×4＝8'),
        (r'=-9', '−8 からさらに 1 ひく'),
    ]))
    return problem([h, s + miss([r'× \(-7\)（−8＋1 とした） → ○ −8−1＝−9', r'× \(2\times(-5)=-10\)（先に −4−1 をした） → ○ × が先'])], pack=True)


def p3(no='⑶'):
    h = head('式の計算', U1 + no, '単項式の乗法・除法')
    h += mondai(r'\(6x^2y\times12y\div4x\) を計算しなさい。（4点）') + answer(m('18xy^2'))
    h += junban(['÷4x の 4x だけを分母に入れて、1 本の分数にする', 'かけ算の形にばらして、数どうし・文字どうしを約分する'])
    s = step(1, '1 本の分数にして約分', calc([
        (r'6x^2y\times12y\div4x', ''),
        (r'=\dfrac{6x^2y\times12y}{4x}', '÷4x だけ分母へ'),
        (r'=\dfrac{6\times12\times x\times x\times y\times y}{4\times x}', 'かけ算の形にばらす'),
        (r'=\dfrac{\overset{18}{\cancel{72}}\times\cancel{x}\times x\times y\times y}{\cancel{4}\times\cancel{x}}', '6×12＝72、72÷4＝18。x を 1 つ消す'),
        (r'=18xy^2', 'x が 1 つ、y が 2 つ残る'),
    ]))
    return problem([h, s + miss([r'× \(\dfrac{6x^2y}{12y\times4x}\) のように 12y まで分母に入れる → ○ 分母に入るのは ÷ のうしろだけ'])], pack=True)


def p4(no='⑷'):
    h = head('1次方程式', U1 + no, '移項して x を求める')
    h += mondai(r'方程式 \(5x-7=6x-3\) を解きなさい。（4点）') + answer(m('x=-4'))
    h += junban(['x の項を左、数を右に移項する（符号を変える）', '両辺をまとめる', 'x の係数（−1）でわる'])
    s = step(1, '移項 → まとめる → わる', calc([
        (r'5x-7=6x-3', ''),
        (r'5x-6x=-3+7', '6x を左へ（＋→−）、−7 を右へ（−→＋）'),
        (r'-x=4', '5−6＝−1、−3＋7＝4'),
        (r'x=-4', '両辺を −1 でわる（符号が変わる）'),
    ]))
    return problem([h, s + miss([r'× \(x=4\)（−x＝4 の − を落とした） → ○ 両辺に −1 をかける'])], pack=True)


def p5(no='⑸'):
    h = head('平方根', U1 + no, '√ を簡単にしてからたす')
    h += mondai(r'\(\sqrt{12}+\sqrt3\) を計算しなさい。（4点）') + answer(m(r'3\sqrt3'))
    h += junban([r'\(\sqrt{12}\) をはしご算で素因数分解。2 が 2 つあるから √ の外へ出す', r'\(\sqrt3\) の数どうしをたす'])
    s1 = step(1, r'\(\sqrt{12}\) を簡単にする', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (
        rladder(12, eq=False), calc([
            (r'12=2\times2\times3', '左のはしご算（割り算の逆）'),
            (r'\sqrt{12}=\sqrt{2\times2\times3}=2\sqrt3', '2 が 2 つで、√ の外に 2 が 1 つ出る'),
        ])))
    s2 = step(2, 'たす', calc([
        (r'2\sqrt3+\sqrt3', ''),
        (r'=(2+1)\sqrt3', '√3 は 1√3。√3 を文字のように考える'),
        (r'=3\sqrt3', ''),
    ]))
    return problem([h, s1, s2 + miss([r'× \(\sqrt{15}\)（√ の中どうしをたした） → ○ √ の中はたせない'])])


def p6(no='⑹'):
    h = head('因数分解', U1 + no, 'かけて −72、たして −1')
    h += mondai(r'\(x^2-x-72\) を因数分解しなさい。（4点）') + answer(m('(x+8)(x-9)'))
    h += junban(['かけて −72、たして −1 になる 2 つの数をさがす', '72 を 1×〇、2×〇… と順に組にする（かけて − → 符号がちがう。たして −1 → 差が 1、大きい方が −）', '4回かけて確かめる'])
    st1 = step(1, '組をさがす', '<p>かけて −72 → 片方が −。たして −1 → <b>差が 1</b> の組で、大きい方に −。</p>'
               + '<div style="display:flex;gap:8mm;align-items:center">%s%s</div>' % (ladder(72, [2, 2, 2, 3]), pairs_table(72, [(1, 72, 71), (2, 36, 34), (3, 24, 21), (4, 18, 14), (6, 12, 6), (8, 9, 1)], '2 数の差', (8, 9)))
               + calc([(r'8\times(-9)=-72,\quad8+(-9)=-1', '大きい 9 の方に −'), (r'x^2-x-72=(x+8)(x-9)', '')]))
    st2 = step(2, '4回かけて確かめる', calc([
        (r'(x+8)(x-9)=x\times x+x\times(-9)+8\times x+8\times(-9)', '①x×x ②x×(−9) ③8×x ④8×(−9)'),
        (r'=x^2-9x+8x-72', ''),
        (r'=x^2-x-72', 'もとの式にもどった'),
    ]))
    return problem([h, st1, st2 + miss([r'× \((x-8)(x+9)\) → 4回かけると \(+x\) になってしまう。大きい方に −'])])


def p7(no='⑺'):
    h = head('連立方程式', U1 + no, '加減法で y を消す')
    h += mondai(r'連立方程式 \(\begin{cases}6x-y=10\\ 4x+3y=-8\end{cases}\) を解きなさい。（4点）') + answer(m(r'x=1,\ y=-4'))
    h += junban(['上の式を①、下の式を②とする', 'y の係数を −3 と ＋3 にそろえる（①×3）', '縦に並べて、たして y を消し、x を求める', 'x を①に代入して y を求める'])
    st1 = step(1, '①を3倍して y の係数をそろえる', '<p class="g">全部の項に 3 をかける</p>' + hissan([
        dict(lab='①', t=['6x', '-y', '=', '10']),
        dict(mul=True, t=[r'\times3', r'\times3', '', r'\times3']),
        dict(lab='①×3', t=['18x', '-3y', '=', '30']),
    ]))
    st2 = step(2, '縦に並べてたす（y が消える）', hissan([
        dict(lab='①×3', t=['18x', '-3y', '=', '30']),
        dict(lab='②', op='+)', t=['4x', '+3y', '=', '-8']),
        dict(line=True, t=['22x', '', '=', '22']),
    ]) + '<p class="g">縦にたす：18＋4＝22、−3y＋3y＝0（y が消える）、30＋(−8)＝22</p>' + calc([(r'x=\dfrac{22}{22}=1', '両辺を 22 でわる')]))
    st3 = step(3, 'x＝1 を①に代入する', calc([
        (r'6\textcolor{#c00000}{x}-y=10', '①'),
        (r'6\times\fcolorbox{#c00000}{#ffebee}{$1$}-y=10', 'x のところに 1 を入れる'),
        (r'6-y=10', ''),
        (r'-y=10-6=4', '6 を右へ移項'),
        (r'y=-4', '両辺を −1 でわる'),
    ]))
    return problem([h, st1, st2, st3 + miss(['× ①×3 で右辺の 10 に 3 をかけ忘れる → ○ 全部の項にかける', '× y＝4（−y＝4 の − を落とした）'])])


def p8(no='⑻'):
    h = head('2次方程式', U1 + no, '解の公式を使う')
    h += mondai(r'2次方程式 \(2x^2+7x+1=0\) を解きなさい。（4点）') + answer(m(r'x=\dfrac{-7\pm\sqrt{41}}{4}'))
    h += junban([r'\(a,\ b,\ c\) を読みとる（\(ax^2+bx+c=0\)）', '解の公式に代入する', '√ の中を計算し、簡単にできるか調べる'])
    s1 = step(1, 'a, b, c を読みとる', '<p>\\(2x^2+7x+1=0\\) → \\(a=2,\\ b=7,\\ c=1\\)</p>'
              '<p>解の公式　\\(x=\\dfrac{-b\\pm\\sqrt{b^2-4ac}}{2a}\\)</p>')
    s2 = step(2, '代入して計算する', calc([
        (r'x=\dfrac{-7\pm\sqrt{7^2-4\times2\times1}}{2\times2}', 'b＝7, a＝2, c＝1 を入れる'),
        (r'=\dfrac{-7\pm\sqrt{49-8}}{4}', '7²＝49、4×2×1＝8'),
        (r'=\dfrac{-7\pm\sqrt{41}}{4}', '41 は素数 → これ以上簡単にできない'),
    ]))
    return problem([h, s1, s2 + miss(['× 49＋8＝57 → ○ b²−4ac なので 49−8', '× 分母を 2 にする → ○ 2a＝2×2＝4'])])


def p9(no='⑼'):
    h = head('1次関数', U1 + no, '傾きと 1 点から式を求める')
    h += mondai(r'\(y\) が \(x\) の一次関数で，そのグラフの傾きが 2 で，点 \((-3,\ -2)\) を通るとき，この一次関数の式を求めなさい。（4点）') + answer(m('y=2x+4'))
    h += junban([r'傾き 2 → \(y=2x+b\)', r'通る点の \(x,\ y\) を代入して \(b\) を求める'])
    s = step(1, '代入して b を求める', calc([
        (r'y=2x+b', '傾きは 2'),
        (r'-2=2\times(-3)+b', 'x＝−3, y＝−2 を代入'),
        (r'-2=-6+b', ''),
        (r'b=-2+6=4', '−6 を左へ移項'),
        (r'y=2x+4', ''),
    ]))
    return problem([h, s + miss([r'× x と y を逆に代入する（−3＝2×(−2)＋b） → ○ (x, y)＝(−3, −2)'])], pack=True)
