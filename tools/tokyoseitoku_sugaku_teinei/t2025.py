# -*- coding: utf-8 -*-
"""東京成徳大深谷高校 2025年度 数学 とてもていねいな解説（図はくわしい解説 ny2025.py / v3_y2025.py のものも使う）"""
from tl import *
from ys import load, Q
from common import ladder_pair, pair, pf, pairs  # noqa
import ny2025 as OLD

TITLE = '東京成徳大深谷高校 2025年度 数学 とてもていねいな解説'
COVER = ''
QS, V = load(2025)


def mq(no, figw=56, fig=None):
    q, f = Q(QS, no)
    return mondai(q, fig if fig is not None else f, figw)


# ====================== 大問1 ======================
def p11():
    h = daimon('大問1　小問集合（計算・方程式・図形）') + head('大問1 (1)', '数の計算（わり算とたし算）')
    h += mq('1（1）')
    h += yaru('式を計算して、<b>1 つの数</b>にする。')
    d = d_order((2,))
    f = first('「＋」より「÷」が先。', '「＋」で区切って、2 つのかたまりに分ける。')
    s1 = step(1, '「＋」で区切る', calc([(r'\BA{-54\div(-9)}\ \ac{+}\ \BB{3}', '')], big=True))
    s2 = step(2, '<span class="b">青</span>　\\(-54\\div(-9)\\)', calc([
        (r'54\div9=\hl{6}', 'まず符号をとって数だけ（9×6＝54）'),
        (r'(-)\div(-)=\hl{+}', 'マイナス 2 つ → プラス'),
        (r'-54\div(-9)=\hl{+6}', ''),
    ]))
    s3 = step(3, '式にもどして、たす', calc([(r'\BA{6}+\BB{3}=\hl{9}', '')], big=True) + jumps(6, [3], 0, 10, 470, 1))
    k = kotae(m('9'))
    x = machigai([(r'\(-54\div(-9)=-6\)', 'マイナス ÷ マイナス は プラス → ＋6'), (r'\((-9)+3\) を先に計算する', '÷ が先。＋ はあと')])
    return problem([h, d, f, s1, s2, s3, k, x])


def p12():
    h = head('大問1 (2)', '√ の計算（かけ算・ひき算）')
    h += mq('1（2）')
    h += yaru(r'全部を「\(\square\sqrt3\)」の形にそろえて、√3 の数をひく。')
    d = d_sqrt() + dougu('√ のかけ算', p(r'ちがう √ のかけ算は、中の数をかける：\(\sqrt2\times\sqrt6=\sqrt{12}\)'))
    f = first(r'\(\sqrt{27}\) と \(\sqrt{12}\) はそのままではひけない。両方 \(\square\sqrt3\) にすると「りんご 3 こ − りんご 2 こ」のようにひける。', '「−」で区切って、うしろのかけ算を先にする。')
    s1 = step(1, 'かけ算を先に', calc([(r'\BA{\sqrt{27}}\ -\ \BB{\sqrt2\times\sqrt6}', ''), (r'=\BA{\sqrt{27}}-\BB{\sqrt{12}}', '2×6＝12')]))
    s2 = step(2, 'はしご算で √ を小さくする（きまり B）', row(ladder_pair(27, [3, 3, 3]), calc([(r'\sqrt{27}=\sqrt{\ac{3\times3}\times3}=\hl{3\sqrt3}', '')]))
                                                     + row(ladder_pair(12, [2, 2, 3]), calc([(r'\sqrt{12}=\sqrt{\ac{2\times2}\times3}=\hl{2\sqrt3}', '')])) + LADDER_NOTE)
    s3 = step(3, '√3 の数をひく', calc([(r'3\sqrt3-2\sqrt3=\hl{1\sqrt3}=\sqrt3', '√3 が 3 こ − 2 こ ＝ 1 こ。1 は書かない')], big=True))
    k = kotae(m(r'\sqrt3'))
    x = machigai([(r'\(\sqrt{27}-\sqrt{12}=\sqrt{15}\)', '√ の中どうしはひけない。先に □√3 にそろえる'), (r'\(3\sqrt3-2\sqrt3=1\)', '√3 は残る → √3')])
    return problem([h, d, f, s1, s2, s3, k, x])


def p13():
    h = head('大問1 (3)', '文字の式のかけ算・わり算（2 乗つき）')
    h += mq('1（3）')
    h += yaru('2 乗を先に計算し、1 本の分数にして約分する。')
    d = dougu('3 つのきまり', p(r'<b>A</b>　\((-2a)^2=(-2a)\times(-2a)=4a^2\)（( ) ごと 2 回かける。マイナス 2 こ → ＋）')
              + p(r'<b>B</b>　<span class="r">÷ のすぐうしろのものだけ、分母（下）へ</span>')
              + p(r'<b>C</b>　\(a^3=a\times a\times a\)。上と下に同じ文字があれば 1 こずつ消せる'))
    f = first('計算の順番は「2 乗」が先。÷ が残っていると約分できない。', r'\((-2a)^2\) を計算する。')
    s1 = step(1, '2 乗を計算する（きまり A）', calc([(r'(-2a)^2=(-2a)\times(-2a)', '( ) ごと 2 回'), (r'=\hl{4a^2}', '(−2)×(−2)＝4、a×a＝a²')]))
    s2 = step(2, '1 本の分数にする（きまり B）', calc([(r'12a^3b\div\BA{4a^2}\times b', ''), (r'=\dfrac{12a^3b\times b}{\BA{4a^2}}', '4a² を下へ')]))
    s3 = step(3, '全部ばらして約分する', calc([
        (r'=\dfrac{12\times a\times a\times a\times b\times b}{4\times a\times a}', 'ばらして書く'),
        (r'=\dfrac{\overset{3}{\cancel{12}}\times\cancel{a}\times\cancel{a}\times a\times b\times b}{\cancel{4}\times\cancel{a}\times\cancel{a}}', '12÷4＝3、a を 2 こずつ消す'),
        (r'=3\times a\times b\times b=\hl{3ab^2}', ''),
    ]))
    k = kotae(m('3ab^2'))
    x = machigai([(r'\((-2a)^2=-4a^2\)', 'マイナス 2 こ → ＋4a²'), (r'\((-2a)^2=-2a^2\)', '−2 も 2 回かける → 4a²')])
    return problem([h, d, f, s1, s2, s3, k, x])


def p14():
    h = head('大問1 (4)', '文字の式（−( ) をはずす）')
    h += mq('1（4）')
    h += yaru(r'かっこをはずして、<span class="b">\(x\) のなかま</span>と <span class="o">数</span>に分けてまとめる。')
    d = dougu('−( ) のはずし方', p(r'<span class="r">−( ) をはずすと、中の符号が全部反対</span>') + calc([(r'-(\ac{-}7x\ \ac{+}5)=\ac{+}7x\ \ac{-}5', '−7x は ＋7x、＋5 は −5')]))
    f = first('かっこの前が − なので、中の 2 つとも符号が変わる。1 つだけ変えるまちがいが多い。', 'かっこの中の 2 つに、それぞれ「反対」の印をつける。')
    s1 = step(1, 'かっこをはずす', calc([(r'7x+11-(-7x+5)', ''), (r'=7x+11\hl{+7x-5}', '中の符号が 2 つとも反対')]))
    s2 = step(2, '色分けして、なかまを集める', calc([(r'\bc{7x}\ \oc{+11}\ \bc{+7x}\ \oc{-5}', ''), (r'=\bc{7x+7x}\ \oc{+11-5}', ''), (r'=\hl{14x+6}', 'x：7＋7＝14、数：11−5＝6')]))
    k = kotae(m('14x+6'))
    x = machigai([(r'\(-(-7x+5)=+7x+5\)', '＋5 も反対 → −5'), (r'\(7x+7x=14x^2\)', 'たし算では x² にならない → 14x')])
    return problem([h, d, f, s1, s2, k, x])


def p15():
    h = head('大問1 (5)', '√ のわり算')
    h += mq('1（5）')
    h += yaru('1 つの分数にまとめて、約分し、最後に分母の √ をなくす。')
    d = d_sqrt() + dougu('√ のわり算', p(r'\(\sqrt{\square}\div\sqrt{\triangle}=\sqrt{\dfrac{\square}{\triangle}}\)（1 つの √ にまとめてよい）'))
    f = first('÷ が 2 回あるので、1 本の分数にすると約分しやすい。', '÷ のうしろの √30 と √3 を下へ。')
    s1 = step(1, '1 本の分数にする', calc([(r'\sqrt{45}\div\BA{\sqrt{30}}\div\BB{\sqrt3}', ''), (r'=\sqrt{\dfrac{45}{\BA{30}\times\BB{3}}}', '÷ のうしろはどちらも下へ'), (r'=\sqrt{\dfrac{45}{90}}', '30×3＝90')]))
    s2 = step(2, '約分する', calc([(r'\dfrac{45}{90}=\hl{\dfrac12}', '45 でわる（90 は 45 の 2 倍）'), (r'\sqrt{\dfrac12}=\dfrac{1}{\sqrt2}', '上と下に分ける')]))
    s3 = step(3, '分母の √ をなくす（きまり C）', calc([(r'\dfrac{1}{\sqrt2}=\dfrac{1\times\hl{\sqrt2}}{\sqrt2\times\hl{\sqrt2}}', '上と下に √2 をかける'), (r'=\hl{\dfrac{\sqrt2}{2}}', '√2×√2＝2')], big=True))
    k = kotae(m(r'\dfrac{\sqrt2}{2}'))
    x = machigai([(r'\(\dfrac{1}{\sqrt2}\) で終わる', '分母に √ を残さない → \\(\\dfrac{\\sqrt2}{2}\\)'), (r'\(\sqrt{45}\div\sqrt{30}\times\sqrt3\)', '÷√3 も下へ')])
    return problem([h, d, f, s1, s2, s3, k, x])


def p16():
    h = head('大問1 (6)', '2次方程式（解の公式）')
    h += mq('1（6）')
    h += yaru(r'解の公式に \(a,\ b,\ c\) の数を入れる。')
    d = dougu('解の公式', p(r'\(\bc{a}x^2+\oc{b}x+\gc{c}=0\) のとき') + calc([(r'x=\dfrac{-\oc{b}\pm\sqrt{\oc{b}^2-4\bc{a}\gc{c}}}{2\bc{a}}', '')], big=True))
    f = first('x² の前が 3 なので、( )( ) にしにくい。解の公式なら必ず解ける。', 'a、b、c を書き出す。')
    s1 = step(1, 'a、b、c を書き出す', calc([(r'\bc{3}x^2\ \oc{-5}x\ \gc{+1}=0', ''), (r'\bc{a=3},\ \oc{b=-5},\ \gc{c=1}', '符号もいっしょに')]))
    s2 = step(2, '√ の中だけ先に計算する', calc([(r'\oc{b}^2=(-5)\times(-5)=\hl{25}', ''), (r'4\bc{a}\gc{c}=4\times3\times1=\hl{12}', ''), (r'25-12=\hl{13}', '')]))
    s3 = step(3, '公式に入れる', calc([(r'x=\dfrac{-(-5)\pm\sqrt{13}}{2\times3}', ''), (r'=\hl{\dfrac{5\pm\sqrt{13}}{6}}', '−(−5)＝5、2×3＝6')], big=True)
              + p('13 は同じ数 2 つに分けられない → √13 のまま。5 と 6 も約分できない。', 'g'))
    k = kotae(m(r'x=\dfrac{5\pm\sqrt{13}}{6}'))
    x = machigai([('分母を 2 にする', '分母は 2a＝2×3＝6'), (r'\(-b=-5\)', 'b＝−5 なので −b＝＋5')])
    return problem([h, d, f, s1, s2, s3, k, x])


def p17():
    h = head('大問1 (7)', '回転体の体積（段ごとに分ける）')
    h += mq('1（7）', 58)
    h += yaru('横 1 段ずつ回して、円柱（またはドーナツ形）の体積を 4 つ出してたす。')
    d = dougu('円柱の体積', calc([(r'\text{体積}=\text{半径}\times\text{半径}\times\pi\times\text{高さ}', '')]) + p('<b>ドーナツ形</b>（まん中に穴）＝ 外の円柱 − 穴の円柱'))
    f = first('いっぺんに考えると形がわからない。1 段ずつなら、どれも円柱。', '段ごとに、軸 ℓ から何 cm はなれているかを見る。')
    s1 = step(1, '回すと、こんな形', p('同じ色の段どうしが対応。赤い点線は穴。どの段も高さ 2cm。') + center(OLD.fig_rot(), 120))
    s2 = step(2, '段ごとに、軸からの長さを表にする', tbl(['段', '軸からの長さ', '形', '体積'], [
        ['1 段', '0〜2', '円柱', r'\(2\times2\times\pi\times2=8\pi\)'],
        ['2 段', '0〜4', '円柱', r'\(4\times4\times\pi\times2=32\pi\)'],
        ['3 段', '2〜6', 'ドーナツ', r'\(6\times6\times\pi\times2-2\times2\times\pi\times2=64\pi\)'],
        ['4 段', '4〜8', 'ドーナツ', r'\(8\times8\times\pi\times2-4\times4\times\pi\times2=96\pi\)'],
    ], 11.5))
    s3 = step(3, '3 段目をくわしく（ドーナツ形）', calc([(r'6\times6\times\pi\times2=72\pi', '外の円柱（半径 6）'), (r'2\times2\times\pi\times2=8\pi', '穴（半径 2）'), (r'72\pi-8\pi=\hl{64\pi}', '')]), OLD.fig_rot((3,), False), 70)
    s4 = step(4, '合計する', calc([(r'8\pi+32\pi+64\pi+96\pi=\hl{200\pi}', '8＋32＋64＋96＝200')], big=True))
    k = kotae(m(r'200\pi\ \text{cm}^3'))
    x = machigai([('3 段目を半径 6 の円柱（72π）にする', '軸のとなりが空いている → 穴をひく'), ('高さを 1 にする', '正方形の 1 辺は 2cm → 高さ 2')])
    return problem([h, d, f, s1, s2, s3, s4, k, x])


def p18():
    h = head('大問1 (8)', '円と角（二等辺三角形）')
    h += mq('1（8）', 50, OLD.fig_c(0))
    h += yaru('角を 1 つずつ求めて、∠ABC から ∠OBC をひく。')
    d = dougu('3 つのきまり', p('<b>A</b>　OB＝OC（どちらも半径）→ 二等辺三角形。<b>下の 2 つの角は同じ</b>')
              + p('<b>B</b>　円周角 ＝ 中心角の <b class="r">半分</b>') + p('<b>C</b>　三角形の 3 つの角をたすと 180°'))
    f = first('x は直接出せない。わかる角からとなりの角へ、1 つずつ進む。', '△OBC の角を出す。')
    s1 = step(1, '△OBC（きまり A・C）', calc([(r'\angle OCB=\angle OBC=54^\circ', 'OB＝OC'), (r'\angle BOC=180^\circ-54^\circ-54^\circ=\hl{72^\circ}', '')]), OLD.fig_c(1), 56)
    s2 = step(2, '∠BAC（きまり B）', calc([(r'\angle BAC=72^\circ\div2=\hl{36^\circ}', '中心角 72° の半分')]))
    s3 = step(3, '△ABC（AB＝AC）', calc([(r'\angle ABC=\angle ACB', 'AB＝AC → 下の 2 つの角は同じ'), (r'\angle ABC=(180^\circ-36^\circ)\div2=144^\circ\div2=\hl{72^\circ}', '')]))
    s4 = step(4, 'x ＝ ∠ABC − ∠OBC', calc([(r'x=72^\circ-54^\circ=\hl{18^\circ}', '')], big=True))
    k = kotae(m(r'18^\circ'))
    x = machigai([('円周角を 72°×2＝144° にする', '円周角は中心角の半分 → 36°'), ('∠ABC＝72° を答える', 'x は ∠ABO。∠OBC をひく')])
    return problem([h, d, f, s1, s2, s3, s4, k, x])


# ====================== 大問2 ======================
def bike_tbl(hl=None):
    return tbl(['', '男子', '女子', '合計'], [['自転車を利用する', r'\(x\)', '100', r'\(x+100\)'], ['利用しない', '70', r'\(y\)', r'\(70+y\)']], 13, hl=hl or ())


def p21():
    h = daimon('大問2　連立方程式（自転車を利用する生徒）') + head('大問2 (1)', '表から人数を式で書く')
    h += mq('2（1）')
    h += yaru('「自転車を利用する」の行の人数をたす。')
    d = dougu('表の見方', p('横の行の人数をたすと、その行の合計になる。'))
    f = first('表の行と列をまちがえないように、合計の列をつくる。', '「自転車を利用する」の行を見る。')
    s1 = step(1, '合計の列をつくる', bike_tbl((0,)))
    s2 = step(2, '行をたす', calc([(r'x+100', '男子 x 人 ＋ 女子 100 人')], big=True))
    k = kotae(m(r'x+100') + '（人）')
    x = machigai([('x＋70 にする', '70 は「利用しない」男子。行を見る')])
    return problem([h, d, f, s1, s2, k, x])


def p22():
    h = head('大問2 (2)', '連立方程式をつくる（ア・イ）')
    h += mq('2（2）')
    h += yaru('ア：全校の人数の式。イ：「3 倍は 4 倍より 50 多い」の式。')
    d = dougu('「より 50 多い」の式', calc([(r'A\ \text{は}\ B\ \text{より 50 多い}\ \Rightarrow\ A-B=50', '大きい方 − 小さい方 ＝ 50')]))
    f = first('文章のままでは式にできない。表の合計を使って、言葉の式 → 数の式 の順に書く。', '4 つのマスを全部たす。')
    s1 = step(1, 'ア：全員をたす', bike_tbl() + calc([(r'x+100+70+y=600', '4 つのマスの合計が全校'), (r'\hl{x+y+170}=600', '100＋70＝170')]))
    s2 = step(2, 'イ：言葉の式', p('（利用する人数）×3 は （利用しない人数）×4 より 50 多い') + calc([(r'\BA{(x+100)}\times3-\BB{(70+y)}\times4=50', '大きい方 − 小さい方 ＝ 50')]))
    s3 = step(3, 'イ：かっこをはずして整理', calc([
        (r'3x+300-280-4y=50', '3×100＝300、4×70＝280、4×y＝4y'),
        (r'\hl{3x-4y+20}=50', '300−280＝20'),
    ]))
    k = kotae('ア　' + m('x+y+170') + '　　イ　' + m('3x-4y+20'))
    x = machigai([(r'\(3(x+100)-4(70+y)\) で \(-4y\) を \(+4y\) にする', '−4×y＝−4y'), ('4 倍 − 3 倍 にする', '3 倍の方が 50 多い → 3 倍 − 4 倍')])
    return problem([h, d, f, s1, s2, s3, k, x])


def p23():
    h = head('大問2 (3)', '連立方程式を解く（加減法）')
    h += mq('2（3）')
    h += yaru('(2) の 2 本の式から、x（利用する男子）と y（利用しない女子）を求める。')
    d = dougu('加減法', p('2 本の式の y の数を、<b>4 と −4</b> にそろえて<b>たてにたす</b>と y が消える。') + p('式に数をかけるときは、<b class="r">全部の項</b>（右の数も）にかける。'))
    f = first('式をすっきりさせてから、y を消す。', '数を右へ移して、2 本の式を整理する。')
    s1 = step(1, '式を整理する', calc([(r'x+y+170=600\ \Rightarrow\ \hl{x+y=430}', '170 を右へ（600−170）…①'), (r'3x-4y+20=50\ \Rightarrow\ \hl{3x-4y=30}', '20 を右へ（50−20）…②')]))
    s2 = step(2, '①を 4 倍する', hissan([dict(lab='①', t=['x', '+y', '=', '430']), dict(mul=True, t=[r'\times4', r'\times4', '', r'\times4']), dict(lab='①×4', t=['4x', '+4y', '=', '1720'])]))
    s3 = step(3, 'たてにならべてたす', hissan([dict(lab='①×4', t=['4x', '+4y', '=', '1720']), dict(lab='②', op='+)', t=['3x', '-4y', '=', '30']), dict(line=True, t=['7x', '', '=', '1750'])])
              + p('＋4y と −4y で 0（y が消えた）', 'g') + calc([(r'x=\dfrac{1750}{7}=\hl{250}', '両辺を 7 でわる')]))
    s4 = step(4, 'x＝250 を①に入れる', calc([(r'\fcolorbox{#c00000}{#ffebee}{$250$}+y=430', ''), (r'y=430-250=\hl{180}', '')]))
    s5 = step(5, '確かめる', p('利用する 250＋100＝350 人、利用しない 70＋180＝250 人。合計 600 人 ○') + calc([(r'350\times3-250\times4=1050-1000=50', '○')]))
    k = kotae('利用する男子 250 人，利用しない女子 180 人')
    x = machigai([('①×4 で 430 に 4 をかけ忘れる', '右の 430 にもかける → 1720'), ('答えを 350 人・250 人にする', '聞かれているのは「利用する男子」と「利用しない女子」')])
    return problem([h, d, f, s1, s2, s3, s4, s5, k, x])


# ====================== 大問3 ======================
LAB = {'A': '4、8', 'B': '1、5', 'C': '2、6', 'D': '3、7'}


def p31():
    h = daimon('大問3　確率（円形に並んだマス）') + head('大問3 (1)', '何マス進むと、どこに止まる？')
    h += mq('3（1）', 46)
    h += yaru('進んだ数ごとに止まるマスを図に書き、ア・イを読む。ウは 6×6 の表で数える。')
    d = dougu('2 つのきまり', p('<b>A</b>　4 マスで 1 周。4 進むごとに同じマスにもどる。') + p(r'<b>B</b>　\(\text{確率}=\dfrac{\text{○ の数}}{\text{全部の数}}\)。さいころ 2 回 → 6×6＝36 通り'))
    f = first('「1 周したらどこ？」を頭で考えるとまちがえる。マスのとなりに、進んだ数を書いておく。', 'A を 0 として、B＝1、C＝2、D＝3、A＝4 と書く。')
    s1 = step(1, '1 周目の数を書く', p('右回りに 1 マスずつ。B＝1、C＝2、D＝3、A＝4'), OLD.fig_ring2({'A': '4', 'B': '1', 'C': '2', 'D': '3'}), 72)
    s2 = step(2, 'ア：2 周目も書く（4 ずつ大きく）', p('B は 1 と <b class="r">5</b>。さいころで B に止まる目は 1 と <b class="r">5</b> → ア＝5'), OLD.fig_ring2(LAB, hi='B'), 72)
    s3 = step(3, 'イ：ちょうど 2 周で A', p('A は 4（1 周）、<b class="r">8</b>（2 周）→ 2 回の目の和が <b class="r">8</b> → イ＝8'), OLD.fig_ring2(LAB, hi='A'), 72)
    tb, cnt = OLD.ring_val('1回目＼2回目', 0, lambda a, b: a + b, lambda a, b: a + b == 8)
    assert cnt == 5
    s4 = step(4, 'ウ：表に「和」を書き、8 に赤○', row(tb, calc([(r'\text{赤○}=\hl{5}\ \text{通り}', ''), (r'\text{全部}=6\times6=36', ''), (r'\text{ウ}=\hl{\dfrac{5}{36}}', '')]))
              + p('左が 1 回目、上が 2 回目。マスの数 ＝ 2 つの目の和。', 'g'))
    k = kotae('ア　5　　イ　8　　ウ　' + m(r'\dfrac{5}{36}'))
    x = machigai([('(2, 6) と (6, 2) を 1 つと数える', '1 回目と 2 回目がちがう → 別々に数える'), ('イ を 4 にする', '4 は 1 周。「2 周」は 8')])
    return problem([h, d, f, s1, s2, s3, s4, k, x])


def p32():
    h = head('大問3 (2)', '右へ進んで、左へもどる')
    h += mq('3（2）')
    h += yaru('「右へ a、左へ b」は「a−b マス右へ」と同じ。a−b が 0、4、−4 なら A。')
    d = dougu('右と左', p('右へ進むと ＋、左へ進むと −。<b>右へ 5、左へ 1 → 5−1＝4 マス右へ</b>（同じ場所に止まる）'))
    f = first('2 回の動きを 1 つにまとめると、表で数えやすい。', 'A に止まる「進んだ数」をさがす。')
    s1 = step(1, 'A に止まる数', p('A は 0（動かない）、4（1 周）、−4（左に 1 周）。'), OLD.fig_ring2({'A': '0、4、−4', 'B': '1、5、−3', 'C': '2、−2', 'D': '3、−1'}, hi='A', arrows=False), 72)
    tb, cnt = OLD.ring_val('a＼b', 0, lambda a, b: str(a - b).replace('-', '−'), lambda a, b: (a - b) % 4 == 0)
    assert cnt == 10
    s2 = step(2, '表に a−b を書き、0・4・−4 に赤○', row(tb, calc([(r'0\ \text{が}\ 6\ \text{通り}', '同じ目'), (r'4,\ -4\ \text{が}\ 4\ \text{通り}', ''), (r'\text{赤○}=\hl{10}\ \text{通り}', '')]))
              + p('左が 1 回目（右へ a）、上が 2 回目（左へ b）。', 'g'))
    s3 = step(3, '確率にする', calc([(r'\dfrac{10}{36}=\hl{\dfrac{5}{18}}', '2 で約分')], big=True))
    k = kotae(m(r'\dfrac{5}{18}'))
    x = machigai([('0 の 6 通りだけ数える', '4 と −4 も A（1 周してもどる）'), (r'\(\dfrac{10}{36}\) のまま', '2 で約分 → \\(\\dfrac{5}{18}\\)')])
    return problem([h, d, f, s1, s2, s3, k, x])


# ====================== 大問4 ======================
def p41():
    h = daimon('大問4　相似（2 つの三角形）') + head('大問4 (1)', '相似の証明（空らんをうめる）')
    h += mq('4（1）', 52, OLD.fig_s(0))
    h += yaru('ア：辺の名前。イ・ウ・エ：角の名前。')
    d = dougu('2 つのきまり', p('<b>A</b>　△ABD∽△ACE は、<b>書いた順に対応</b>：A↔A、B↔C、D↔E') + p('<b>B</b>　大きい角 ＝ 小さい角 ＋ 小さい角（角を 2 つに分ける）'))
    f = first('記号の順番が対応を教えてくれる。図だけを見て考えると、まちがえやすい。', '△ABD と △ACE の文字を上下に並べて書く。')
    s1 = step(1, '対応を表にする（きまり A）', tbl(['△ABD', 'A', 'B', 'D'], [['△ACE', 'A', 'C', 'E']], 14)
              + p('辺の対応：AB↔AC、<b>AD↔AE</b>') + calc([(r'AB:AC=AD:\hl{AE}', '→ ア＝AE')]))
    s2 = step(2, '角を 2 つに分ける（きまり B）', calc([(r'\angle BAC=\hl{\angle BAD}+\hl{\angle DAC}', '→ イ、ウ'), (r'\angle DAE=\hl{\angle CAE}+\angle DAC', '→ エ')])
              + p('∠BAD＝∠CAE（相似で対応する角）に、同じ ∠DAC をたしている → ∠BAC＝∠DAE'), OLD.fig_s(1), 56)
    k = kotae('ア　AE　　イ　∠BAD　　ウ　∠DAC　　エ　∠CAE')
    x = machigai([('ア を AD にする', 'AD に対応するのは AE'), ('ウ を ∠BAC にする', '2 つの角に共通な小さい角は ∠DAC')])
    return problem([h, d, f, s1, s2, k, x])


def p42():
    h = head('大問4 (2)', '相似と外角で角度を出す')
    h += mq('4（2）', 52, OLD.fig_s(2))
    h += yaru('∠ADC を 2 通りの式で書いて、くらべる。')
    d = dougu('2 つのきまり', p('<b>A</b>　外角 ＝ となりにない 2 つの角の和') + p('<b>B</b>　△ABC∽△ADE（(1) より）→ ∠ABC＝∠ADE（●）'))
    f = first('∠BAD を直接は出せない。同じ角 ∠ADC を 2 通りで書くと、● が消える。', '● の印をつける。')
    s1 = step(1, '● と 35° に印', p('∠ABC＝∠ADE＝<span class="o">●</span>、∠EDC＝<span class="r">35°</span>'), OLD.fig_s(2), 56)
    s2 = step(2, '∠ADC を外角で（きまり A）', calc([(r'\angle ADC=\bullet+\ac{?}', '△ABD の外角。? が ∠BAD')]), OLD.fig_s(3), 56)
    s3 = step(3, '∠ADC を D で分ける', calc([(r'\angle ADC=\bullet+35^\circ', '∠ADE ＋ ∠EDC')]), OLD.fig_s(4), 56)
    s4 = step(4, 'くらべる', calc([(r'\bullet+\ac{?}=\bullet+35^\circ', ''), (r'\ac{?}=\hl{35^\circ}', '両方の ● をとる')], big=True), OLD.fig_s(5), 56)
    k = kotae(m(r'35^\circ'))
    x = machigai([('180°−35°＝145° にする', '一直線ではない。外角と ● を使う')])
    return problem([h, d, f, s1, s2, s3, s4, k, x])


# ====================== 大問5 ======================
def p51():
    h = daimon(r'大問5　関数 \(y=ax^2\) と正方形') + head('大問5 (1)', '点を入れて a を求める')
    h += mq('5（1）', 46, V.fig_sq(0, 0.8))
    h += yaru(r'A の x と y を \(y=ax^2\) に入れる。')
    d = dougu('グラフ上の点', p('点がグラフの上にある ⇔ その点の x と y を式に入れると、= が成り立つ。'))
    f = first('a がわからないので、わかっている点を入れる。', 'A(−3, 3) の x と y を読む。')
    s1 = step(1, 'x と y を読む', p('A(<span class="b">−3</span>, <span class="r">3</span>) → <span class="b">x＝−3</span>、<span class="r">y＝3</span>'), OLD.fig_q('a'), 52)
    s2 = step(2, '式に入れる', calc([(r'\ac{3}=a\times(\bc{-3})^2', ''), (r'3=a\times9', '(−3)×(−3)＝9'), (r'a=\dfrac{3}{9}=\hl{\dfrac13}', '3 で約分')], big=True))
    k = kotae(m(r'a=\dfrac13'))
    x = machigai([(r'\((-3)^2=-9\)', 'マイナス 2 こ → ＋9'), (r'\(a=\dfrac93=3\)', '3＝9a → a＝3÷9')])
    return problem([h, d, f, s1, s2, k, x])


def p52():
    h = head('大問5 (2)', '正方形の頂点 C の座標')
    h += mq('5（2）')
    h += yaru('C の x 座標を t として、正方形の「たて＝横」で式を作る。')
    d = dougu('2 つのきまり', p('<b>A</b>　横の長さ ＝ 右の x − 左の x、たての長さ ＝ 上の y − 下の y') + p('<b>B</b>　正方形は、たてと横が同じ長さ'))
    f = first('C の場所がわからないので、文字 t で書いておく。', 'B を t で書く。')
    s1 = step(1, 'B と AB', p('B は A と同じ高さ（y＝3）、C の真下（x＝t）→ <b>B(t, 3)</b>') + calc([(r'AB=t-(-3)=\hl{t+3}', '')]), OLD.fig_q(1), 54)
    s2 = step(2, 'C（きまり B）', calc([(r'BC=AB=t+3', 'たて ＝ 横'), (r'C\ \text{の}\ y=3+(t+3)=\hl{t+6}', '')]) + p('→ <b class="r">C(t, t＋6)</b>'), OLD.fig_q(2), 54)
    s3 = step(3, 't に数を入れて試す', p(r'C はグラフ \(y=\dfrac13x^2\) の上 → \(t+6\) と \(\dfrac13t^2\) が同じになる t をさがす') + tbl(['t', 'C の y（t＋6）', r'グラフの y（\(\frac13t^2\)）', '同じ？'], [
        ['3', '9', '3', '×'], ['6', '12', '12', '<b class="r">○ 同じ！</b>']], 12.5, hl=(1,)))
    s4 = step(4, '式でも確かめる', calc([(r't+6=\dfrac13t^2', ''), (r't^2-3t-18=0', '3 倍して左へ'), (r'(t-6)(t+3)=0', 'かけて −18、たして −3'), (r't=6\ \ (t>0)', '')]) + p('C(6, 6＋6)＝<b class="r">C(6, 12)</b>'), OLD.fig_q(4), 54)
    k = kotae('C(6, 12)')
    x = machigai([('BC を 3 にする', 'BC＝AB＝t＋3（正方形）'), ('t＝−3 も答える', 'C の x 座標は正 → t＝6')])
    return problem([h, d, f, s1, s2, s3, s4, k, x])


PROBS = [p11(), p12(), p13(), p14(), p15(), p16(), p17(), p18(), p21(), p22(), p23(), p31(), p32(), p41(), p42(), p51(), p52()]
