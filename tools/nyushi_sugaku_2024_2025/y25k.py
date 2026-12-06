# -*- coding: utf-8 -*-
"""2025 学力検査 大問1 ⑴〜⑼（計算）"""
from kit import *


def p1(no='⑴'):
    h = head('文字式の計算', U1 + no, '同じ文字の項をまとめる')
    h += mondai(r'\(-4x+7x\) を計算しなさい。（4点）') + answer(m('3x'))
    h += junban(['係数（数の部分）どうしを計算する', '文字 x はそのままつける'])
    s = step(1, '係数どうしを計算する', calc([
        (r'-4x+7x', ''),
        (r'=(-4+7)x', '係数どうしをたす'),
        (r'=3x', '−4＋7＝3（ちがう符号は ひき算。7−4＝3、大きい方の ＋）'),
    ]))
    return problem([h, s + miss([r'× \(3x^2\) → ○ たし算では x は x のまま', r'× \(-11x\)（−4−7 とした） → ○ ＋7 をたす'])], pack=True)


def p2(no='⑵'):
    h = head('正負の数', U1 + no, 'かけ算を先に計算する')
    h += mondai(r'\((-2)\times(-5)-6\) を計算しなさい。（4点）') + answer(m('4'))
    h += junban(['かけ算（×）を先に計算', 'そのあと、ひき算'])
    s = step(1, 'かけ算 → ひき算', calc([
        (r'(-2)\times(-5)-6', ''),
        (r'=\colorbox{#fff59d}{$+10$}-6', '− × − は ＋。2×5＝10'),
        (r'=4', '10−6＝4'),
    ]))
    return problem([h, s + miss([r'× \(-10-6=-16\) → ○ − × − は ＋10', r'× \((-2)\times(-11)\)（先に −5−6 をした） → ○ × が先'])], pack=True)


def p3(no='⑶'):
    h = head('式の計算', U1 + no, '単項式の除法')
    h += mondai(r'\(48xy^2\div3x\div8y\) を計算しなさい。（4点）') + answer(m('2y'))
    h += junban(['÷ のうしろの式を、2 つとも分母に入れて 1 本の分数にする', '数どうし・文字どうしを約分する'])
    s = step(1, '1 本の分数にして約分', calc([
        (r'48xy^2\div3x\div8y', ''),
        (r'=\dfrac{48xy^2}{3x\times8y}', '÷3x と ÷8y は、どちらも分母へ'),
        (r'=\dfrac{48\times x\times y\times y}{3\times8\times x\times y}', 'かけ算の形にばらす'),
        (r'=\dfrac{\overset{2}{\cancel{48}}\times\cancel{x}\times\cancel{y}\times y}{\cancel{24}\times\cancel{x}\times\cancel{y}}', '3×8＝24、48÷24＝2。x と y を 1 つずつ消す'),
        (r'=2y', '残ったもの'),
    ]))
    return problem([h, s + miss([r'× \(128y^2\)（48÷3 のあと ×8y とした） → ○ ÷8y も分母へ。÷ のうしろはどれも分母'])], pack=True)


def p4(no='⑷'):
    h = head('1次方程式', U1 + no, '移項して x を求める')
    h += mondai(r'方程式 \(2x+12=-3x-8\) を解きなさい。（4点）') + answer(m('x=-4'))
    h += junban(['x の項を左、数を右に移項する（符号を変える）', '両辺をまとめる', 'x の係数でわる'])
    s = step(1, '移項 → まとめる → わる', calc([
        (r'2x+12=-3x-8', ''),
        (r'2x+3x=-8-12', '−3x を左へ（−→＋）、12 を右へ（＋→−）'),
        (r'5x=-20', '2＋3＝5、−8−12＝−20'),
        (r'x=\dfrac{-20}{5}', '両辺を 5 でわる'),
        (r'x=-4', '−20÷5＝−4'),
    ]))
    return problem([h, s + miss(['× 移項したのに符号を変えない（2x−3x など）', r'× \(x=4\)（− を落とした）'])], pack=True)


def p5(no='⑸'):
    h = head('平方根', U1 + no, '分母の有理化と √ の簡単化')
    h += mondai(r'\(\dfrac{21}{\sqrt7}-\sqrt{28}\) を計算しなさい。（4点）') + answer(m(r'\sqrt7'))
    h += junban([r'\(\dfrac{21}{\sqrt7}\) は分母と分子に \(\sqrt7\) をかけて、分母から √ をなくす',
                 r'\(\sqrt{28}\) は 28 をはしご算で素因数分解。2 が 2 つあるから √ の外へ出す', r'\(\sqrt7\) の数どうしをひく'])
    s1 = step(1, r'\(\dfrac{21}{\sqrt7}\) の分母の √ をなくす', calc([
        (r'\dfrac{21}{\sqrt7}=\dfrac{21\times\sqrt7}{\sqrt7\times\sqrt7}', '分母と分子に √7 をかける'),
        (r'=\dfrac{21\sqrt7}{7}', '√7×√7＝7'),
        (r'=3\sqrt7', '21÷7＝3'),
    ]))
    s2 = step(2, r'\(\sqrt{28}\) を簡単にする', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (
        rladder(28, eq=False), calc([
            (r'28=2\times2\times7', '左のはしご算（割り算の逆）'),
            (r'\sqrt{28}=\sqrt{2\times2\times7}', ''),
            (r'=2\sqrt7', '2 が 2 つで、√ の外に 2 が 1 つ出る'),
        ])))
    s3 = step(3, 'ひく', calc([
        (r'3\sqrt7-2\sqrt7', ''),
        (r'=(3-2)\sqrt7', '√7 を文字のように考える'),
        (r'=\sqrt7', '1√7 は √7 と書く'),
    ]))
    return problem([h, s1, s2, s3 + miss([r'× \(\sqrt{21}\div\sqrt7\) のように √ の中で計算する → ○ 分母の √7 は、分母と分子に √7 をかけて消す'])])


def pairs_table(n, rows, target_label, hit):
    """かけて n になる組の表。rows: [(a,b,値)]"""
    t = '<table class="grid"><tr><th>かけて %d</th><th>%s</th></tr>' % (n, target_label)
    for a, b, v in rows:
        y = 'y' if (a, b) == hit else ''
        t += '<tr><td class="%s">%d × %d</td><td class="%s">%s</td></tr>' % (y, a, b, y, ('%s ← これ！' % v) if y else v)
    return t + '</table>'


def p6(no='⑹'):
    h = head('因数分解', U1 + no, 'かけて 40、たして −13')
    h += mondai(r'\(x^2-13x+40\) を因数分解しなさい。（4点）') + answer(m('(x-5)(x-8)'))
    h += junban(['かけて ＋40、たして −13 になる 2 つの数をさがす', '40 を 1×〇、2×〇… と順に組にする（たして −13 → 2 つとも −）', '4回かけて、もとにもどるか確かめる'])
    st1 = step(1, '組をさがす', '<p>かけて ＋40 で、たして −13 → 2 つとも − の数。まず、たして 13 になる組をさがす。</p>'
               + '<div style="display:flex;gap:8mm;align-items:center">%s%s</div>' % (ladder(40, [2, 2, 2]), pairs_table(40, [(1, 40, 41), (2, 20, 22), (4, 10, 14), (5, 8, 13)], '2 数の和', (5, 8)))
               + calc([(r'(-5)\times(-8)=40,\quad(-5)+(-8)=-13', '2 つとも − にする'), (r'x^2-13x+40=(x-5)(x-8)', '')]))
    st2 = step(2, '4回かけて確かめる', calc([
        (r'(x-5)(x-8)=x\times x+x\times(-8)-5\times x-5\times(-8)', '①x×x ②x×(−8) ③(−5)×x ④(−5)×(−8)'),
        (r'=x^2-8x-5x+40', ''),
        (r'=x^2-13x+40', 'もとの式にもどった'),
    ]))
    return problem([h, st1, st2 + miss([r'× \((x+5)(x+8)\) → 4回かけると \(+13x\) になってしまう'])])


def p7(no='⑺'):
    h = head('連立方程式', U1 + no, '加減法で y を消す')
    h += mondai(r'連立方程式 \(\begin{cases}3x-7y=5\\ 5x-2y=-11\end{cases}\) を解きなさい。（4点）') + answer(m(r'x=-3,\ y=-2'))
    h += junban(['上の式を①、下の式を②とする', 'y の係数を −14 にそろえる（①×2、②×7）', '縦に並べて、ひいて y を消し、x を求める', 'x を①に代入して y を求める'])
    st1 = step(1, '①を2倍、②を7倍して y の係数をそろえる', '<p class="g">全部の項に同じ数をかける</p>' + '<div style="display:flex;gap:8mm;flex-wrap:wrap">' + hissan([
        dict(lab='①', t=['3x', '-7y', '=', '5']),
        dict(mul=True, t=[r'\times2', r'\times2', '', r'\times2']),
        dict(lab='①×2', t=['6x', '-14y', '=', '10']),
    ]) + hissan([
        dict(lab='②', t=['5x', '-2y', '=', '-11']),
        dict(mul=True, t=[r'\times7', r'\times7', '', r'\times7']),
        dict(lab='②×7', t=['35x', '-14y', '=', '-77']),
    ]) + '</div>')
    st2 = step(2, '縦に並べてひく（y が消える）', hissan([
        dict(lab='②×7', t=['35x', '-14y', '=', '-77']),
        dict(lab='①×2', op='-)', t=['6x', '-14y', '=', '10']),
        dict(line=True, t=['29x', '', '=', '-87']),
    ]) + '<p class="g">縦にひく：35−6＝29、−14y−(−14y)＝0（y が消える）、−77−10＝−87</p>' + calc([(r'x=\dfrac{-87}{29}=-3', '両辺を 29 でわる')]))
    st3 = step(3, 'x＝−3 を①に代入する', calc([
        (r'3\textcolor{#c00000}{x}-7y=5', '①'),
        (r'3\times\fcolorbox{#c00000}{#ffebee}{$(-3)$}-7y=5', 'x のところに −3 を（かっこをつけて）入れる'),
        (r'-9-7y=5', '3×(−3)＝−9'),
        (r'-7y=5+9', '−9 を右へ移項'),
        (r'-7y=14', ''),
        (r'y=\dfrac{14}{-7}=-2', '両辺を −7 でわる'),
    ]))
    return problem([h, st1, st2, st3 + miss(['× ひくときに −14y−(−14y) を −28y にする → ○ 同じ数をひくと 0', '× −77−10＝−67 → ○ −87'])])


def p8(no='⑻'):
    h = head('2次方程式', U1 + no, '解の公式を使う')
    h += mondai(r'2次方程式 \(2x^2-x-9=0\) を解きなさい。（4点）') + answer(m(r'x=\dfrac{1\pm\sqrt{73}}{4}'))
    h += junban([r'\(a,\ b,\ c\) を読みとる（\(ax^2+bx+c=0\)）', '解の公式に代入する', '√ の中を計算し、簡単にできるか調べる'])
    s1 = step(1, 'a, b, c を読みとる', '<p>\\(2x^2-1x-9=0\\) → \\(a=2,\\ b=-1,\\ c=-9\\)</p>'
              '<p>解の公式　\\(x=\\dfrac{-b\\pm\\sqrt{b^2-4ac}}{2a}\\)</p>')
    s2 = step(2, '代入して計算する', calc([
        (r'x=\dfrac{-(-1)\pm\sqrt{(-1)^2-4\times2\times(-9)}}{2\times2}', 'b＝−1 は（ ）をつけて入れる'),
        (r'=\dfrac{1\pm\sqrt{1+72}}{4}', '−(−1)＝1、(−1)²＝1、−4×2×(−9)＝＋72'),
        (r'=\dfrac{1\pm\sqrt{73}}{4}', '73 は素数（2, 3, 5, 7 でわれない）→ これ以上簡単にできない'),
    ]))
    return problem([h, s1, s2 + miss([r'× \(-1\pm\)… → ○ \(-b\) は \(-(-1)=+1\)', '× 1−72＝−71 → ○ −4×2×(−9) は − が 2 個なので ＋72'])])


def p9(no='⑼'):
    h = head('反比例', U1 + no, '比例定数を求める')
    h += mondai(r'\(y\) は \(x\) に反比例し，\(x=3\) のとき \(y=4\) です。このとき，\(y\) を \(x\) の式で表しなさい。（4点）') + answer(m(r'y=\dfrac{12}{x}'))
    h += junban([r'反比例の式は \(y=\dfrac{a}{x}\)（\(a\) は比例定数）', r'\(a=x\times y\) で求める', '式に入れる'])
    s = step(1, 'a を求めて式にする', calc([
        (r'y=\dfrac{a}{x}', '反比例の形'),
        (r'4=\dfrac{a}{3}', 'x＝3, y＝4 を代入'),
        (r'a=4\times3=12', '両辺に 3 をかける（a＝x×y）'),
        (r'y=\dfrac{12}{x}', ''),
    ]))
    return problem([h, s + miss([r'× \(y=\dfrac{4}{3}x\)（比例の式にした） → ○ 反比例は \(y=\dfrac{a}{x}\)'])], pack=True)
