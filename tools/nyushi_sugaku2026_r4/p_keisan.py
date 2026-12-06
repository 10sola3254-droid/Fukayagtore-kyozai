# -*- coding: utf-8 -*-
"""大問1 基礎計算（学力検査⑴〜⑼、学校選択⑴〜⑶・⑹）"""
from lib import *

U1 = '大問1'


def p1(no='⑴'):
    h = head('文字式の計算', U1 + no, '同じ文字の項をまとめる')
    h += mondai(r'\(x+7x\) を計算しなさい。（4点）') + answer(m('8x'))
    h += junban([r'\(x\) は \(1x\) のこと。係数の 1 を書く', r'係数（数の部分）どうしをたす'])
    s = step(1, '係数をそろえて、たす', calc([
        (r'x+7x', ''),
        (r'=1x+7x', 'x は 1x（1 を書く）'),
        (r'=(1+7)x', '係数どうしをたす'),
        (r'=8x', '1+7=8'),
    ]))
    return problem([h, s + miss([r'× \(7x^2\) → ○ たし算では文字の数は変わらない。\(x\) は \(x\) のまま', r'× \(7x\)（\(x\) の 1 を数え忘れ）'])], pack=True)


def p2(no='⑵'):
    h = head('正負の数', U1 + no, 'わり算を先に計算する')
    h += mondai(r'\(-9\div3+2\) を計算しなさい。（4点）') + answer(m('-1'))
    h += junban(['わり算（÷）を先に計算', 'そのあと、たし算'])
    s = step(1, 'わり算 → たし算', calc([
        (r'-9\div3+2', ''),
        (r'=\colorbox{#fff59d}{$-3$}+2', '−9÷3＝−3（− ÷ ＋ は −）'),
        (r'=-1', '−3＋2：ちがう符号は ひき算。3−2＝1、大きい方の − をつける'),
    ]))
    return problem([h, s + miss([r'× \(-9\div5=-\frac{9}{5}\)（先に 3＋2 を計算した） → ○ ×÷ が先、＋− があと'])], pack=True)


def p3(no='⑶'):
    h = head('式の計算', U1 + no, '単項式の乗法・除法')
    h += mondai(r'\(18xy^2\div(-6x^2y)\times4x\) を計算しなさい。（4点）') + answer(m('-12y'))
    h += junban(['答えの符号を先に決める（− の数を数える）', '÷ のうしろの式を分母に入れて、1 本の分数にする',
                 '数どうし・文字どうしを約分する'])
    s1 = step(1, '符号を決める', '<p>− は \\((-6x^2y)\\) の 1 個（奇数）→ 答えは <span class="r">−</span></p>')
    s2 = step(2, '1 本の分数にして約分', calc([
        (r'18xy^2\div(-6x^2y)\times4x', ''),
        (r'=-\dfrac{18xy^2\times4x}{6x^2y}', '÷ のうしろ（6x²y）だけ分母へ'),
        (r'=-\dfrac{\overset{3}{\cancel{18}}\times x\times y\times y\times4\times x}{\cancel{6}\times x\times x\times y}', 'かけ算の形にばらす。18÷6＝3'),
        (r'=-\dfrac{3\times\cancel{x}\times\cancel{y}\times y\times4\times\cancel{x}}{\cancel{x}\times\cancel{x}\times\cancel{y}}', '上と下の x, y を 1 つずつ消す'),
        (r'=-3\times4\times y', '残ったもの'),
        (r'=-12y', '3×4＝12'),
    ]))
    return problem([h, s1, s2 + miss([r'× \(-\dfrac{3y\times 4x}{x}\) のように 4x まで分母に入れる → ○ 分母に入るのは ÷ のすぐうしろだけ'])])


def p4(no='⑷'):
    h = head('1次方程式', U1 + no, '移項して x を求める')
    h += mondai(r'方程式 \(4x-5=8x+7\) を解きなさい。（4点）') + answer(m('x=-3'))
    h += junban(['x の項を左、数を右に移項する（符号を変える）', '両辺をまとめる', 'x の係数でわる'])
    s = step(1, '移項 → まとめる → わる', calc([
        (r'4x-5=8x+7', ''),
        (r'4x-8x=7+5', '8x を左へ（＋→−）、−5 を右へ（−→＋）'),
        (r'-4x=12', '4−8＝−4、7＋5＝12'),
        (r'x=\dfrac{12}{-4}', '両辺を −4 でわる'),
        (r'x=-3', '12÷(−4)＝−3'),
    ]))
    return problem([h, s + miss(['× 移項したのに符号を変えない（4x＋8x など）', r'× \(x=3\)（−4 でわるとき − を落とした）'])], pack=True)


def p5(no='⑸'):
    h = head('平方根', U1 + no, '分母の有理化と √ の簡単化')
    h += mondai(r'\(\dfrac{15}{\sqrt5}-\sqrt{20}\) を計算しなさい。（4点）') + answer(m(r'\sqrt5'))
    h += junban([r'\(\dfrac{15}{\sqrt5}\) は分母と分子に \(\sqrt5\) をかけて、分母から √ をなくす',
                 r'\(\sqrt{20}\) は 20 を素因数分解して、2 が 2 つあるから √ の外へ出す', r'\(\sqrt5\) の数どうしをひく'])
    s1 = step(1, r'\(\dfrac{15}{\sqrt5}\) の分母の √ をなくす', calc([
        (r'\dfrac{15}{\sqrt5}=\dfrac{15\times\sqrt5}{\sqrt5\times\sqrt5}', '分母と分子に √5 をかける'),
        (r'=\dfrac{15\sqrt5}{5}', '√5×√5＝5'),
        (r'=3\sqrt5', '15÷5＝3'),
    ]))
    s2 = step(2, r'\(\sqrt{20}\) を簡単にする', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (
        rladder(20, eq=False), calc([
            (r'20=2\times2\times5', '左のはしご算（割り算の逆）'),
            (r'\sqrt{20}=\sqrt{2\times2\times5}', ''),
            (r'=2\sqrt5', '2 が 2 つで、√ の外に 2 が 1 つ出る'),
        ])))
    s3 = step(3, 'ひく', calc([
        (r'3\sqrt5-2\sqrt5', ''),
        (r'=(3-2)\sqrt5', '√5 を文字のように考える'),
        (r'=\sqrt5', '1√5 は √5 と書く'),
    ]))
    return problem([h, s1, s2, s3 + miss([r'× \(\sqrt{15}-\sqrt{20}\) のように √ の中どうしで計算する → ○ √ の中はひけない'])])


def p6(no='⑹'):
    h = head('因数分解', U1 + no, '2乗 − 2乗 の形')
    h += mondai(r'\(x^2-16\) を因数分解しなさい。（4点）') + answer(m('(x+4)(x-4)'))
    h += junban([r'16 を「何かの 2 乗」にする（\(16=4\times4\)）', r'\(x^2-4^2\) → \((x+4)(x-4)\)', '4回かけて、もとにもどるか確かめる'])
    s1 = step(1, '因数分解する', calc([
        (r'x^2-16', ''),
        (r'=x^2-4^2', '16＝4×4＝4²'),
        (r'=(x+4)(x-4)', '（たす）×（ひく）の形'),
    ]))
    s2 = step(2, '4回かけて確かめる', calc([
        (r'(x+4)(x-4)', ''),
        (r'=x\times x+x\times(-4)+4\times x+4\times(-4)', '①x×x ②x×(−4) ③4×x ④4×(−4)'),
        (r'=x^2-4x+4x-16', ''),
        (r'=x^2-16', '−4x と ＋4x が消える。もとの式にもどった'),
    ]))
    return problem([h, s1, s2 + miss([r'× \((x-4)^2\) → 4回かけると \(x^2-8x+16\) になって、もとにもどらない'])], pack=True)


def p7(no='⑺'):
    h = head('連立方程式', U1 + no, '加減法で y を消す')
    h += mondai(r'連立方程式 \(\begin{cases}-7x+2y=-10\\ 8x-3y=5\end{cases}\) を解きなさい。（4点）') + answer(m(r'x=4,\ y=9'))
    h += junban(['上の式を①、下の式を②とする', 'y の係数を ＋6 と −6 にそろえる（①×3、②×2）', '縦に並べて、たして y を消し、x を求める', 'x を②に代入して y を求める'])
    st1 = step(1, '①を3倍、②を2倍して y の係数をそろえる', '<p class="g">全部の項に同じ数をかける</p>' + '<div style="display:flex;gap:8mm;flex-wrap:wrap">' + hissan([
        dict(lab='①', t=['-7x', '+2y', '=', '-10']),
        dict(mul=True, t=[r'\times3', r'\times3', '', r'\times3']),
        dict(lab='①×3', t=['-21x', '+6y', '=', '-30']),
    ]) + hissan([
        dict(lab='②', t=['8x', '-3y', '=', '5']),
        dict(mul=True, t=[r'\times2', r'\times2', '', r'\times2']),
        dict(lab='②×2', t=['16x', '-6y', '=', '10']),
    ]) + '</div>')
    st2 = step(2, '縦に並べてたす（y が消える）', hissan([
        dict(lab='①×3', t=['-21x', '+6y', '=', '-30']),
        dict(lab='②×2', op='+)', t=['16x', '-6y', '=', '10']),
        dict(line=True, t=['-5x', '', '=', '-20']),
    ]) + '<p class="g">縦にたす：−21＋16＝−5、＋6−6＝0（y が消える）、−30＋10＝−20</p>' + calc([(r'x=\dfrac{-20}{-5}=4', '両辺を −5 でわる')]))
    st3 = step(3, 'x＝4 を②に代入する', calc([
        (r'8\textcolor{#c00000}{x}-3y=5', '②'),
        (r'8\times\fcolorbox{#c00000}{#ffebee}{$4$}-3y=5', 'x のところに 4 を入れる'),
        (r'32-3y=5', '8×4＝32'),
        (r'-3y=5-32', '32 を右へ移項'),
        (r'-3y=-27', ''),
        (r'y=\dfrac{-27}{-3}=9', '両辺を −3 でわる'),
    ]))
    return problem([h, st1, st2, st3 + miss(['× ①×3 のとき右辺の −10 に 3 をかけ忘れる → ○ 全部の項にかける', '× y の係数が ＋6 と ＋6 のままたす → ○ 符号がちがう（＋6 と −6）からたすと消える'])])


def p8(no='⑻'):
    h = head('2次方程式', U1 + no, '解の公式を使う')
    h += mondai(r'2次方程式 \(3x^2+x-5=0\) を解きなさい。（4点）') + answer(m(r'x=\dfrac{-1\pm\sqrt{61}}{6}'))
    h += junban([r'\(a,\ b,\ c\) を読みとる（\(ax^2+bx+c=0\)）', '解の公式に代入する', '√ の中を計算し、簡単にできるか調べる'])
    s1 = step(1, 'a, b, c を読みとる', '<p>\\(3x^2+1x-5=0\\) → \\(a=3,\\ b=1,\\ c=-5\\)</p>'
              '<p>解の公式　\\(x=\\dfrac{-b\\pm\\sqrt{b^2-4ac}}{2a}\\)</p>')
    s2 = step(2, '代入して計算する', calc([
        (r'x=\dfrac{-1\pm\sqrt{1^2-4\times3\times(-5)}}{2\times3}', 'b=1, a=3, c=−5 を入れる'),
        (r'=\dfrac{-1\pm\sqrt{1+60}}{6}', '−4×3×(−5)＝＋60'),
        (r'=\dfrac{-1\pm\sqrt{61}}{6}', '61 は素数（2, 3, 5, 7 でわれない）→ これ以上簡単にできない'),
    ]))
    return problem([h, s1, s2 + miss(['× 1−60＝−59 → ○ −4×3×(−5) は − が 2 個なので ＋60'])])


HENKA = (r'変化の割合（\(y=ax^2\)）',
         r'<p>\(x\) が \(x_1\) から \(x_2\) まで増えるとき</p><p style="font-size:14pt">変化の割合 ＝ \(a\times(x_1+x_2)\)</p>'
         r'<p class="g">（はじめの x と おわりの x をたして、a をかける）</p>')


def p9(no='⑼'):
    h = head(r'関数 \(y=ax^2\)', U1 + no, '変化の割合から a を求める')
    h += mondai(r'関数 \(y=ax^2\) について，\(x\) の値が 2 から 4 まで増加するときの変化の割合が 2 となりました。このとき，\(a\) の値を求めなさい。（4点）') + answer(m(r'a=\dfrac{1}{3}'))
    h += koushiki(*HENKA)
    h += junban([r'\(x_1=2,\ x_2=4\) を公式に入れる', '＝2 の方程式を解く'])
    s2 = step(1, '公式に入れて解く', calc([
        (r'a\times(2+4)=2', 'はじめの x（2）＋おわりの x（4）'),
        (r'a\times6=2', '2＋4＝6'),
        (r'6a=2', ''),
        (r'a=\dfrac{2}{6}=\dfrac{1}{3}', '両辺を 6 でわって約分'),
    ]))
    return problem([h, s2 + miss([r'× \(a\times(4-2)=2\)（ひいてしまう） → ○ \(y=ax^2\) の公式は x を<b>たす</b>'])], pack=True)


# ---------- 学校選択 ----------
def s1(no='⑴'):
    h = head('式の計算', U1 + no, '累乗をふくむ乗法・除法')
    h += mondai(r'\(8xy^2\div(-2x)^2\times(-xy)\) を計算しなさい。（4点）') + answer(m('-2y^3'))
    h += junban([r'累乗 \((-2x)^2\) を先に計算する', '答えの符号を決める', '÷ のうしろを分母に入れて約分する'])
    st1 = step(1, '累乗を計算する', calc([
        (r'(-2x)^2=(-2x)\times(-2x)', '2 回かける'),
        (r'=4x^2', '−×−＝＋、2×2＝4'),
    ]))
    st2 = step(2, '符号を決めて、1 本の分数にする', '<p>− は \\((-xy)\\) の 1 個 → 答えは <span class="r">−</span></p>' + calc([
        (r'8xy^2\div4x^2\times(-xy)', ''),
        (r'=-\dfrac{8xy^2\times xy}{4x^2}', '4x² だけ分母へ'),
        (r'=-\dfrac{\overset{2}{\cancel{8}}\times\cancel{x}\times y\times y\times\cancel{x}\times y}{\cancel{4}\times\cancel{x}\times\cancel{x}}', '8÷4＝2。x を 2 つずつ消す'),
        (r'=-2y^3', 'y が 3 つ残る'),
    ]))
    return problem([h, st1, st2 + miss([r'× \((-2x)^2=-4x^2\) → ○ かっこごと 2 回かけるので ＋4x²'])], pack=True)


def s2(no='⑵'):
    h = head('式の値', U1 + no, '因数分解してから代入する')
    h += mondai(r'\(x=\sqrt5+1,\ y=\sqrt5-1\) のとき，\(x^2y-y^3\) の値を求めなさい。（4点）') + answer(m(r'20-4\sqrt5'))
    h += junban([r'共通の \(y\) でくくる', r'\(x^2-y^2=(x+y)(x-y)\) と因数分解', r'\(x+y,\ x-y\) を先に計算して代入'])
    st1 = step(1, '因数分解する', calc([
        (r'x^2y-y^3=y(x^2-y^2)', 'y でくくる'),
        (r'=y(x+y)(x-y)', '2乗−2乗'),
    ]))
    st2 = step(2, 'x＋y と x−y を計算する', calc([
        (r'x+y=(\sqrt5+1)+(\sqrt5-1)=2\sqrt5', '＋1 と −1 が消える'),
        (r'x-y=(\sqrt5+1)-(\sqrt5-1)=\sqrt5+1-\sqrt5+1=2', 'かっこの前が − なので符号が変わる'),
    ]))
    st3 = step(3, '代入する', calc([
        (r'y(x+y)(x-y)=(\sqrt5-1)\times2\sqrt5\times2', ''),
        (r'=4\sqrt5(\sqrt5-1)', '2√5×2＝4√5'),
        (r'=4\sqrt5\times\sqrt5-4\sqrt5\times1', '分配法則（2 回かける）'),
        (r'=20-4\sqrt5', '4×5＝20'),
    ]))
    return problem([h, st1, st2, st3 + miss([r'× \(x-y=0\)（\(-(\sqrt5-1)\) の −1 の符号を変え忘れ） → ○ \(-(-1)=+1\)'])])


def s3(no='⑶'):
    h = head('2次方程式', U1 + no, '同じかたまりを A に置きかえる')
    h += mondai(r'2次方程式 \(3(x+1)^2-5(x+1)-2=0\) を解きなさい。（4点）') + answer(m(r'x=1,\ x=-\dfrac{4}{3}'))
    h += junban([r'\(x+1=A\) と置きかえる', r'\(3A^2-5A-2=0\) を解の公式で解く', r'\(x=A-1\) にもどす（分数は分母を 1 にして通分）'])
    st1 = step(1, '置きかえる', calc([(r'x+1=A\ \text{とすると}\quad 3A^2-5A-2=0', '(x＋1) が 2 回出てくる')]))
    st2 = step(2, '解の公式で A を求める', '<div class="sflex"><div class="stx">%s</div><div>%s</div></div>' % (calc([
        (r'A=\dfrac{5\pm\sqrt{(-5)^2-4\times3\times(-2)}}{2\times3}', 'a=3, b=−5, c=−2'),
        (r'=\dfrac{5\pm\sqrt{25+24}}{6}', ''),
        (r'=\dfrac{5\pm\sqrt{49}}{6}=\dfrac{5\pm7}{6}', '右のはしご算で 49＝7×7'),
        (r'A=\dfrac{12}{6}=2,\quad A=\dfrac{-2}{6}=-\dfrac{1}{3}', '＋のときと −のとき'),
    ]), rladder(49, eq=False)))
    st3 = step(3, 'x にもどす', calc([
        (r'x+1=2\ \text{より}\ x=2-1=1', ''),
        (r'x+1=-\dfrac{1}{3}\ \text{より}\ x=-\dfrac{1}{3}-1', '1 を右へ移項'),
        (r'=-\dfrac{1}{3}-\dfrac{1}{1}', '1 は分母を 1 にする'),
        (r'=-\dfrac{1}{3}-\dfrac{3}{3}', '分母を 3 に通分'),
        (r'=-\dfrac{4}{3}', ''),
    ]))
    return problem([h, st1, st2, st3 + miss([r'× \(A=2,\ -\dfrac{1}{3}\) のまま答える → ○ 最後に x にもどす'])])


def s6(no='⑹'):
    h = head(r'関数 \(y=ax^2\)', U1 + no, '変化の割合から a を求める')
    h += mondai(r'関数 \(y=\dfrac{2}{3}x^2\) について，\(x\) の値が \(a\) から \(a+3\) まで増加するときの変化の割合が \(-3\) となりました。このとき，\(a\) の値を求めなさい。（5点）') + answer(m(r'a=-\dfrac{15}{4}'))
    h += koushiki(*HENKA)
    h += junban([r'比例定数は \(\dfrac{2}{3}\)、\(x_1=a,\ x_2=a+3\) を公式に入れる', '分母をはらって方程式を解く'])
    st1 = step(1, '公式に入れる', calc([
        (r'\dfrac{2}{3}\times\{a+(a+3)\}=-3', 'はじめの x（a）＋おわりの x（a＋3）'),
        (r'\dfrac{2}{3}\times(2a+3)=-3', 'a＋a＝2a'),
    ]))
    st2 = step(2, '方程式を解く', calc([
        (r'2(2a+3)=-9', '両辺に 3 をかけて分母をはらう'),
        (r'4a+6=-9', '分配法則'),
        (r'4a=-9-6', '6 を移項'),
        (r'4a=-15', ''),
        (r'a=-\dfrac{15}{4}', '両辺を 4 でわる'),
    ]))
    return problem([h, st1, st2 + miss([r'× 比例定数を 2 にしてしまう → ○ \(a\) にあたるのは \(\dfrac{2}{3}\)', r'× \(\dfrac{2}{3}\times(2a+3)=-3\) で、右辺に 3 をかけ忘れる → ○ 両辺に 3'])])
