# -*- coding: utf-8 -*-
"""2022 公立 数学 とてもていねいな解説：大問1 ⑴〜⑻（計算）と、学校選択 大問1 ⑴〜⑶"""
from tk import *
from tk import tiles, sqtable, ikou_fig, kotae, ref, big

D1 = '大問1　計算と小問'


def g1(no='⑴', top=True):
    h = (daimon(D1) if top else '') + head('大問1 ' + no, '文字の式のひき算')
    h += mondai(r'\(7x-9x\) を計算しなさい。（4点）')
    h += yaru('\\(x\\) が<b>何こあるか</b>を数えて、ひき算で 1 つにまとめる。')
    d = dougu('文字の式の読み方', p(r'\(7x\) は「\(x\) が <b>7 こ</b>」、\(9x\) は「\(x\) が <b>9 こ</b>」という意味。')
              + tiles([(7, 'x', '#ffe0b2', '7x（7 こ）'), '−', (9, 'x', '#bbdefb', '9x（9 こ）')]))
    f = first('7 こから 9 こはとれない。とりすぎた分だけ「マイナス」になる。', '数だけ 7−9 を計算する。')
    s1 = step(1, '数どうしをひく（数直線で）', calc([(r'7-9=\hl{-2}', '7 から左へ 9 進む → 0 をこえて −2')], big=True)
              + center(jumps(7, [-9], -3, 8, 470, 1, BLU), 120))
    s2 = step(2, 'x をつける', calc([(r'7x-9x=(7-9)x=\hl{-2x}', 'x はそのまま残す')], big=True))
    k = kotae(m('-2x'), ['\\(-2x\\)（「−」と「x」をつけわすれない）'])
    x = machigai([('\\(2x\\)', '9 の方が大きいので、答えは −'), ('\\(-2\\)（x を落とした）', 'x はそのまま残す → \\(-2x\\)')])
    return problem([h, d, f, s1, s2, k, x])


def g2(no='⑵'):
    h = head('大問1 ' + no, '正負の数（かけ算とひき算）')
    h += mondai(r'\(5\times(-3)-(-2)\) を計算しなさい。（4点）')
    h += yaru('かけ算を先にして、そのあと「−(−2)」を「＋2」にかえて、<b>1 つの数</b>にする。')
    d = dougu('計算の順番と、符号のきまり', p('計算は、いつも<b>この順番</b>でする（左から右へ、ではない）。') + order_card((2, 3))
              + tbl(['形', 'かわると'], [['（＋）×（−）', '<b class="b">−</b>'], ['−（−2）', '<b class="r">＋2</b>（ひく マイナス は たす）']], 12))
    f = first('「×」は「−」より先に計算するきまりがある。', '5×(−3) を先に計算する。')
    s1 = step(1, 'かけ算を先にする', calc([
        (r'\BA{5\times(-3)}-(-2)', '青いところを先に'),
        (r'=\hl{-15}-(-2)', '5×3＝15、符号は（＋）×（−）＝ −'),
    ], big=True))
    s2 = step(2, '−(−2) は ＋2', calc([(r'-15\hl{+2}', 'ひく マイナス は たす')], big=True))
    s3 = step(3, 'たし算は、数直線で動く', calc([(r'-15+2=\hl{-13}', '−15 から右へ 2 進む')], big=True)
              + center(jumps(-15, [2], -17, -10, 470, 1, BLU), 120))
    k = kotae(m('-13'), ['\\(-13\\)'])
    x = machigai([('\\(-17\\)（−15−2 にした）', '−(−2) は ＋2'), ('\\(-5\\)（−3−(−2) を先にした）', '× が先')])
    return problem([h, d, f, s1, s2, s3, k, x])


def g3(no='⑶'):
    h = head('大問1 ' + no, '文字の式のかけ算・わり算')
    h += mondai(r'\(12x^2y\div3x\times2y\) を計算しなさい。（4点）')
    h += yaru('<b>1 本の分数</b>にまとめて、上と下で同じものを消す（約分）。')
    d = dougu('2 つのきまり',
              p(r'<b>A</b>　<b>÷ のうしろは分母（下）へ、× のうしろは分子（上）へ</b>：\(\square\div\triangle\times\bigcirc=\dfrac{\square\times\bigcirc}{\triangle}\)')
              + p(r'<b>B</b>　\(x^2=x\times x\)。上と下に同じものがあれば 1 こずつ消せる'))
    f = first('÷ と × がまざると、順番でまちがえやすい。1 本の分数にすれば、約分 1 回で終わる。', '÷3x は下、×2y は上に入れる。')
    s1 = step(1, '1 本の分数にする（きまり A）', calc([(r'\dfrac{12x^2y\times\hl{2y}}{\BA{3x}}', '÷3x は下、×2y は上')], big=True))
    s2 = step(2, '× を全部書いて、ばらす（きまり B）', calc([
        (r'\dfrac{12\times2\times x\times x\times y\times y}{3\times x}', 'x² は x×x'),
    ], big=True))
    s3 = step(3, '数と文字を、別々に約分する', calc([
        (r'\text{数：}\ \dfrac{12\times2}{3}=\dfrac{24}{3}=\hl{8}', ''),
        (r'\text{文字：}\ \dfrac{\cancel{x}\times x\times y\times y}{\cancel{x}}=\hl{xy^2}', 'x を 1 こずつ消す'),
        (r'\text{答え：}\ 8xy^2', '数（8）＋ 文字'),
    ], big=True))
    k = kotae(m('8xy^2'), ['\\(8xy^2\\)'])
    x = machigai([('\\(2x\\)（3x×2y を先にして下に入れた）', '×2y は上（分子）'), ('\\(8xy\\)', 'y×y＝y²')])
    return problem([h, d, f, s1, s2, s3, k, x])


def g4(no='⑷'):
    h = head('大問1 ' + no, '1次方程式')
    h += mondai(r'方程式 \(7x-2=x+1\) を解きなさい。（4点）')
    h += yaru('x を左、数を右に集めて、「\\(x=\\)いくつ」の形にする。')
    d = dougu('移項（＝ の橋をわたる）', p('項を ＝ の反対側へうつすと、<b>符号が反対</b>になる。') + ikou_fig('7x − 2', 'x + 1', [('R', '+x', '−x'), ('L', '−2', '+2')]))
    f = first('x が両側にあると計算できない。x を左に、数を右に集める。', 'x を左へ、−2 を右へ移項する。')
    s1 = step(1, 'x を左、数を右へ移項', calc([
        (r'7x\BA{-x}=1\BA{+2}', 'x は左へ（＋→−）、−2 は右へ（−→＋）'),
        (r'6x=3', '7−1＝6、1＋2＝3'),
    ], big=True))
    s2 = step(2, 'x の前の数でわる', calc([(r'x=\dfrac{3}{6}=\hl{\dfrac{1}{2}}', '両辺を 6 でわる。3 で約分')], big=True))
    k = kotae(m(r'x=\dfrac{1}{2}'), ['\\(x=\\dfrac{1}{2}\\)'])
    x = machigai([('\\(x=2\\)（6÷3 にした）', '「x の前の数」でわる → 3÷6'), ('\\(x=\\dfrac{3}{6}\\) のまま', '約分して \\(\\dfrac{1}{2}\\)')])
    return problem([h, d, f, s1, s2, k, x])


def g5(no='⑸'):
    h = head('大問1 ' + no, '平方根（分母の √ をなくす）')
    h += mondai(r'\(\dfrac{12}{\sqrt6}-3\sqrt6\) を計算しなさい。（4点）')
    h += yaru('分母の √ をなくして（有理化）、\\(\\sqrt6\\) が何こあるかでまとめる。')
    d = dougu('分母の √ のなくし方', p(r'分母と分子に<b>同じ √</b> をかける：\(\dfrac{12}{\sqrt6}=\dfrac{12\times\sqrt6}{\sqrt6\times\sqrt6}\)') + p(r'\(\sqrt6\times\sqrt6=6\)（√ がはずれる）'))
    f = first('分母に √ があると、\\(3\\sqrt6\\) とまとめられない。', '分母と分子に √6 をかける。')
    s1 = step(1, '分母の √ をなくす', calc([
        (r'\dfrac{12}{\sqrt6}=\dfrac{12\times\hl{\sqrt6}}{\sqrt6\times\hl{\sqrt6}}', '上と下に √6'),
        (r'=\dfrac{12\sqrt6}{6}=\hl{2\sqrt6}', '√6×√6＝6、12÷6＝2'),
    ], big=True))
    s2 = step(2, '√6 を文字のように見てひく', calc([
        (r'2\sqrt6-3\sqrt6=(2-3)\sqrt6=\hl{-\sqrt6}', '√6 が 2 こ − 3 こ ＝ −1 こ'),
    ], big=True))
    k = kotae(m(r'-\sqrt6'), ['\\(-\\sqrt6\\)（\\(-1\\sqrt6\\) とは書かない）'])
    x = machigai([('\\(\\dfrac{12\\sqrt6}{6}\\) のまま', '12÷6＝2 まで約分'), ('\\(\\sqrt6\\)', '2−3＝−1 なので −')])
    return problem([h, d, f, s1, s2, k, x])


def g6(no='⑹'):
    h = head('大問1 ' + no, '因数分解（かけて −20、たして −1）')
    h += mondai(r'\(x^2-x-20\) を因数分解しなさい。（4点）')
    h += yaru('\\((x+●)(x+▲)\\) の形にする。●と▲は「<b>かけて −20、たして −1</b>」の 2 つの数。')
    d = dougu('因数分解の形', p(r'\(x^2+\fcolorbox{#1f6fb5}{#e3f2fd}{たす数}x+\fcolorbox{#c00000}{#ffebee}{かける数}=(x+●)(x+▲)\)')
              + p('\\(-x\\) は \\(-1x\\)。かけて −（マイナス）→ ●と▲は<b>片方が ＋、片方が −</b>。'))
    f = first('かけて 20 になる組は少ないので、全部書き出せば必ず見つかる。', '20 を 1×〇、2×〇 … と組にしていく。')
    s1 = step(1, 'かけて 20 の組を全部書き、差を見る', tbl(['かけて 20', '大きい方 − 小さい方'], [['1 × 20', '19'], ['2 × 10', '8'], ['<b>4 × 5</b>', '<b class="r">1</b>']], 13, hl=[2])
              + p('片方が − なので、たすと「差」になる。差が 1 なのは <b>4 と 5</b>。たして −1 にしたいので、大きい方を −：<b class="r">＋4 と −5</b>。'))
    s2 = step(2, '形に入れる', calc([(r'x^2-x-20=(x\hl{+4})(x\hl{-5})', '(+4)×(−5)＝−20、(+4)＋(−5)＝−1')], big=True))
    s3 = step(3, '4 回かけて、もとにもどるか確かめる', tbl_mul(['x', '-5'], ['x', '+4'], [['x^2', '-5x'], ['+4x', '-20']])
              + calc([(r'x^2-5x+4x-20=x^2-x-20', 'もとの式にもどった ○')]))
    k = kotae(m('(x+4)(x-5)'), ['\\((x+4)(x-5)\\)（順番は \\((x-5)(x+4)\\) でもよい）'])
    x = machigai([('\\((x-4)(x+5)\\)', 'たすと ＋1 になる。−1 にするには 5 の方を −'), ('\\((x-2)(x+10)\\)', '差が 8。差が 1 なのは 4 と 5')])
    return problem([h, d, f, s1, s2, s3, k, x])


def g7(no='⑺'):
    h = head('大問1 ' + no, '連立方程式（加減法）')
    h += mondai(r'連立方程式 \(\begin{cases}4x-3y=10\\ 3x+2y=-1\end{cases}\) を解きなさい。（4点）')
    h += yaru('上の式を①、下を②とする。y の数を <b>−6 と ＋6</b> にそろえて、たして y を消す。')
    d = dougu('加減法', p('2 つの式を<b>縦にならべて たす（ひく）</b>と、1 つの文字が消える。') + p('符号が<b>ちがう</b>（−6y と ＋6y）ときは <b class="r">たす</b>。'))
    f = first('y の前の数は 3 と 2。3 と 2 の両方でわれる 6 にそろえれば消せる。', '①を 2 倍、②を 3 倍する。')
    s1 = step(1, '①×2、②×3', '<div style="display:flex;gap:8mm;flex-wrap:wrap">' + hissan([
        dict(lab='①', t=['4x', '-3y', '=', '10']),
        dict(mul=True, t=[r'\times2', r'\times2', '', r'\times2']),
        dict(lab='①×2', t=['8x', '-6y', '=', '20']),
    ]) + hissan([
        dict(lab='②', t=['3x', '+2y', '=', '-1']),
        dict(mul=True, t=[r'\times3', r'\times3', '', r'\times3']),
        dict(lab='②×3', t=['9x', '+6y', '=', '-3']),
    ]) + '</div>' + p('右の数（10 と −1）にも、忘れずにかける。'))
    s2 = step(2, '縦にならべて、たす', hissan([
        dict(lab='①×2', t=['8x', '-6y', '=', '20']),
        dict(lab='②×3', op='+)', t=['9x', '+6y', '=', '-3']),
        dict(line=True, t=['17x', '', '=', '17']),
    ]) + p('8x＋9x＝17x、−6y＋6y＝0（消える）、20＋(−3)＝17') + calc([(r'x=\dfrac{17}{17}=\hl{1}', '両辺を 17 でわる')], big=True))
    s3 = step(3, 'x＝1 を①に入れて y', calc([
        (r'4\times\fcolorbox{#c00000}{#ffebee}{$1$}-3y=10', 'x のところに 1'),
        (r'4-3y=10\ \to\ -3y=6', '4 を右へ移項'),
        (r'y=\dfrac{6}{-3}=\hl{-2}', '両辺を −3 でわる'),
    ], big=True))
    k = kotae(m(r'x=1,\ y=-2'), ['\\(x=1,\\ y=-2\\)'])
    x = machigai([('符号がちがうのに ひいてしまう', '−6y と ＋6y は たすと消える'), ('20＋(−3)＝23', '17'), ('y＝2', '6÷(−3)＝−2')])
    return problem([h, d, f, s1, s2, s3, k, x])


def g8(no='⑻'):
    h = head('大問1 ' + no, '2次方程式（解の公式）')
    h += mondai(r'2次方程式 \(2x^2-3x-3=0\) を解きなさい。（4点）')
    h += yaru('因数分解できないので、<b>解の公式</b>に a、b、c を入れる。')
    d = dougu('解の公式', big(r'\(ax^2+bx+c=0\ \ \to\ \ x=\dfrac{-b\pm\sqrt{b^2-4ac}}{2a}\)', 16)
              + p('ポイント：マイナスの数は<b>（ ）をつけて</b>入れる。'))
    f = first('x² の前が 2 で、かけて −3 の組もうまくいかない（因数分解できない）。そのときは公式にたよる。', 'a、b、c を、符号ごと読みとる。')
    s1 = step(1, 'a、b、c を読みとる', tbl(['', 'a', 'b', 'c'], [['2x² − 3x − 3', '<b>2</b>', '<b class="b">−3</b>', '<b class="b">−3</b>']], 14))
    s2 = step(2, '公式に入れる', calc([
        (r'x=\dfrac{-(\hl{-3})\pm\sqrt{(\hl{-3})^2-4\times2\times(\hl{-3})}}{2\times2}', 'b と c は（ ）をつけて'),
    ], big=True))
    s3 = step(3, '1 つずつ計算する', calc([
        (r'-(-3)=+3', '− が 2 こ → ＋'),
        (r'(-3)^2=9', '(−3)×(−3)'),
        (r'-4\times2\times(-3)=+24', '− が 2 こ → ＋'),
        (r'x=\dfrac{3\pm\sqrt{9+24}}{4}=\dfrac{3\pm\sqrt{\hl{33}}}{4}', '33＝3×11（同じ数 2 つがない）→ これ以上かんたんにならない'),
    ], big=True))
    k = kotae(m(r'x=\dfrac{3\pm\sqrt{33}}{4}'), ['\\(x=\\dfrac{3\\pm\\sqrt{33}}{4}\\)'])
    x = machigai([('分子を \\(-3\\pm\\)… にする', '\\(-b=-(-3)=+3\\)'), ('9−24 にする', '−4×2×(−3) は ＋24 → 9＋24＝33')])
    return problem([h, d, f, s1, s2, s3, k, x])


# ---------------- 学校選択 大問1 ⑴〜⑶ ----------------
def s1(no='⑴'):
    h = daimon(D1) + head('大問1 ' + no, '文字の式（分数・累乗のまじったわり算）')
    h += mondai(r'\(6xy^2\div\left(-\dfrac{3}{5}xy\right)\div(-2x)^3\) を計算しなさい。（4点）')
    h += yaru('① 累乗（3 乗）を先に ② ÷ は分母へ ③ 符号を決める ④ 約分、の順にする。')
    d = dougu('3 つのきまり', p(r'<b>A</b>　\((-2x)^3=(-2x)\times(-2x)\times(-2x)\)（3 回かける）')
              + p(r'<b>B</b>　\(\div\left(-\dfrac{3}{5}xy\right)\) は「\(\times\left(-\dfrac{5}{3xy}\right)\)」（ひっくり返してかける）')
              + p('<b>C</b>　マイナスが<b>偶数こ</b> → ＋、<b>奇数こ</b> → −'))
    f = first('累乗が残っていると、何で わるのかがわからない。', '(−2x)³ を先に計算する。')
    s1_ = step(1, '累乗を先に（きまり A）', calc([
        (r'(-2x)^3=(-2x)\times(-2x)\times(-2x)', '3 回かける'),
        (r'=\hl{-8x^3}', '− が 3 こ → −、2×2×2＝8'),
    ], big=True))
    s2 = step(2, 'ひっくり返してかける（きまり B）', calc([
        (r'6xy^2\times\left(-\dfrac{5}{3xy}\right)\times\left(-\dfrac{1}{8x^3}\right)', '2 つとも逆数にしてかける'),
    ], big=True))
    s3 = step(3, '符号を決めて、1 本の分数にする（きまり C）', calc([
        (r'\hl{+}\dfrac{6\times5\times x\times y\times y}{3\times8\times x\times y\times x\times x\times x}', '− が 2 こ → ＋'),
    ], big=True))
    s4 = step(4, '数と文字を約分', calc([
        (r'\text{数：}\ \dfrac{6\times5}{3\times8}=\dfrac{30}{24}=\hl{\dfrac{5}{4}}', '6 で約分'),
        (r'\text{文字：}\ \dfrac{\cancel{x}\times\cancel{y}\times y}{\cancel{x}\times\cancel{y}\times x\times x\times x}=\hl{\dfrac{y}{x^3}}', 'x と y を 1 こずつ消す'),
        (r'\text{答え：}\ \dfrac{5y}{4x^3}', ''),
    ], big=True))
    k = kotae(m(r'\dfrac{5y}{4x^3}'), ['\\(\\dfrac{5y}{4x^3}\\)'])
    x = machigai([('\\((-2x)^3=-6x^3\\)', '2×3 ではなく 2×2×2＝8'), ('答えを − にする', '− で 2 回わる → − が 2 こ → ＋')])
    return problem([h, d, f, s1_, s2, s3, s4, k, x])


def s2(no='⑵'):
    h = head('大問1 ' + no, '平方根の整数部分と小数部分')
    h += mondai(r'\(\sqrt{11}\) の整数部分を \(a\)，小数部分を \(b\) とするとき，\(a^2-b^2-6b\) の値を求めなさい。（4点）')
    h += yaru('√11 が「3.いくつ」かを調べて a と b を出し、式に入れる。')
    d = dougu('整数部分・小数部分', p('例：3.31… なら 整数部分 3、小数部分 0.31…') + p(r'<b>小数部分 ＝ もとの数 − 整数部分</b>（\(b=\sqrt{11}-3\)）') + sqtable(5, (3, 4)))
    f = first('√11 を小数で書くことはできない。だから小数部分は「√11−3」のまま使う。', '11 をはさむ 2 乗の数（9 と 16）をさがす。')
    s1_ = step(1, 'a と b を決める', calc([
        (r'9\lt 11\lt 16\ \to\ \sqrt9\lt\sqrt{11}\lt\sqrt{16}', '2 乗の表から'),
        (r'3\lt\sqrt{11}\lt 4', '√11 は 3.いくつ'),
        (r'a=\hl{3},\quad b=\hl{\sqrt{11}-3}', ''),
    ], big=True))
    s2_ = step(2, 'b² を 4 回かけて計算', tbl_mul([r'\sqrt{11}', '-3'], [r'\sqrt{11}', '-3'], [['11', r'-3\sqrt{11}'], [r'-3\sqrt{11}', '+9']])
               + calc([(r'b^2=11-6\sqrt{11}+9=\hl{20-6\sqrt{11}}', ''), (r'6b=6(\sqrt{11}-3)=\hl{6\sqrt{11}-18}', '')], big=True))
    s3_ = step(3, '式に入れる', calc([
        (r'9-(20-6\sqrt{11})-(6\sqrt{11}-18)', 'a²＝9。（ ）をつけて入れる'),
        (r'=9-20+6\sqrt{11}-6\sqrt{11}+18', '−（ ）は中の符号を全部かえる'),
        (r'=\hl{7}', '√11 は消える。9−20＋18＝7'),
    ], big=True))
    k = kotae('7', ['7'])
    x = machigai([('b＝0.31… と小数で計算する', '\\(b=\\sqrt{11}-3\\) のまま'), ('b²＝11−9＝2', '4 回かけると \\(-6\\sqrt{11}\\) が出る')])
    return problem([h, d, f, s1_, s2_, s3_, k, x])


def s3(no='⑶'):
    h = head('大問1 ' + no, '2次方程式（かたまりを 1 文字に）')
    h += mondai(r'2次方程式 \(2(x+3)^2-3(x+3)-3=0\) を解きなさい。（4点）')
    h += yaru('\\(x+3\\) を <b>X</b> とおくと、ふつうの 2 次方程式になる。解の公式で X を出して、最後に x にもどす。')
    d = dougu('おきかえ', p(r'\(2(\fcolorbox{#c00000}{#ffebee}{x+3})^2-3(\fcolorbox{#c00000}{#ffebee}{x+3})-3=0\ \to\ 2X^2-3X-3=0\)')
              + big(r'\(x=\dfrac{-b\pm\sqrt{b^2-4ac}}{2a}\)', 14))
    f = first('（ ）を全部ひらくと計算が長くなる。同じかたまり x＋3 が 2 回出ているので、まとめて 1 文字にする。', 'x＋3＝X とおく。')
    s1_ = step(1, 'X の方程式を解の公式で', calc([
        (r'2X^2-3X-3=0', 'a＝2、b＝−3、c＝−3'),
        (r'X=\dfrac{-(-3)\pm\sqrt{(-3)^2-4\times2\times(-3)}}{2\times2}', ''),
        (r'=\dfrac{3\pm\sqrt{9+24}}{4}=\hl{\dfrac{3\pm\sqrt{33}}{4}}', ''),
    ], big=True))
    s2_ = step(2, 'x にもどす', calc([
        (r'x+3=\dfrac{3\pm\sqrt{33}}{4}', 'X は x＋3'),
        (r'x=\dfrac{3\pm\sqrt{33}}{4}-\hl{\dfrac{12}{4}}', '3 を分母 4 にする（3＝12/4）'),
        (r'x=\hl{\dfrac{-9\pm\sqrt{33}}{4}}', '3−12＝−9'),
    ], big=True))
    k = kotae(m(r'x=\dfrac{-9\pm\sqrt{33}}{4}'), ['\\(x=\\dfrac{-9\\pm\\sqrt{33}}{4}\\)'])
    x = machigai([('X の答えで終わる', '最後に x＝X−3 にもどす'), ('\\(\\dfrac{\\pm\\sqrt{33}}{4}\\) にする', '3 は \\(\\dfrac{12}{4}\\) にしてひく')])
    return problem([h, d, f, s1_, s2_, k, x])
