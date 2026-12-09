# -*- coding: utf-8 -*-
"""東京成徳大深谷高校 2023年度 数学 とてもていねいな解説（図はくわしい解説 ny2023.py / v3_y2023.py のものも使う）"""
from tl import *
from ys import load, Q
from common import ladder_pair, grid_table, fig_bags, ratio  # noqa
import ny2023 as OLD

TITLE = '東京成徳大深谷高校 2023年度 数学 とてもていねいな解説'
COVER = ''
QS, V = load(2023)
ROAD_Q = '自動車の運転手が危険に気づいた地点を A、ブレーキをかけ始めた地点を B、止まった地点を C とします。A から B までは速さが変わらず、かかる時間はいつも 0.5 秒です。'


def mq(no, figw=56, fig=None):
    q, f = Q(QS, no)
    return mondai(q, fig if fig is not None else f, figw)


# ====================== 大問1 ======================
def p11():
    h = daimon('大問1　小問集合（計算・方程式・図形）') + head('大問1 (1)', '数の計算（マイナスをひく）')
    h += mq('1（1）')
    h += yaru('式を計算して、<b>1 つの数</b>にする。')
    d = dougu('マイナスをひく', p(r'<span class="r">−(−□) は ＋□</span>：「ひく」と「マイナス」で、2 回反対になる → たす') + p('数直線で、＋ は右へ、− は左へ進む。'))
    f = first('−(−9) のままでは計算しにくい。先に ＋9 に直す。', '−(−9) を ＋9 に書きかえる。')
    s1 = step(1, '−(−9) を ＋9 に', calc([(r'-3\hl{-(-9)}=-3\hl{+9}', 'マイナスが 2 つ → プラス')], big=True))
    s2 = step(2, '数直線でたす', calc([(r'-3+9=\hl{6}', '−3 から右へ 9')]) + jumps(-3, [9], -4, 7, 470, 1))
    k = kotae(m('6'))
    x = machigai([(r'\(-3-(-9)=-12\)', '−(−9) は ＋9 → −3＋9＝6'), (r'\(-3+9=-6\)', '右へ 9 進むと 0 をこえて 6')])
    return problem([h, d, f, s1, s2, k, x])


def p12():
    h = head('大問1 (2)', '√ の計算（かけ算・ひき算）')
    h += mq('1（2）')
    h += yaru(r'全部を「\(\square\sqrt6\)」の形にそろえて、ひく。')
    d = d_sqrt()
    f = first(r'√ の中が大きいと計算しにくい。先に \(\sqrt8\)、\(\sqrt{12}\)、\(\sqrt{24}\) を小さくする。', 'はしご算で 3 つの √ を小さくする。')
    s1 = step(1, 'はしご算', row(ladder_pair(8, [2, 2, 2]), calc([(r'\sqrt8=\hl{2\sqrt2}', '')]))
              + row(ladder_pair(12, [2, 2, 3]), calc([(r'\sqrt{12}=\hl{2\sqrt3}', '')]))
              + row(ladder_pair(24, [2, 2, 2, 3]), calc([(r'\sqrt{24}=\sqrt{\ac{2\times2}\times6}=\hl{2\sqrt6}', '')])) + LADDER_NOTE)
    s2 = step(2, 'かけ算', calc([(r'2\sqrt2\times2\sqrt3=(2\times2)\times\sqrt{2\times3}', '外どうし・中どうしをかける'), (r'=\hl{4\sqrt6}', '')]))
    s3 = step(3, 'ひく', calc([(r'4\sqrt6-2\sqrt6=\hl{2\sqrt6}', '√6 が 4 こ − 2 こ')], big=True))
    k = kotae(m(r'2\sqrt6'))
    x = machigai([(r'\(\sqrt{96}-\sqrt{24}=\sqrt{72}\)', '√ の中どうしはひけない'), (r'\(2\sqrt2\times2\sqrt3=4\sqrt5\)', '√ の中はかける：2×3＝6')])
    return problem([h, d, f, s1, s2, s3, k, x])


def p13():
    h = head('大問1 (3)', '分数でわる（文字の式）')
    h += mq('1（3）')
    h += yaru('わる式をひっくり返してかけ算にし、約分する。')
    d = dougu('÷ 分数', p(r'<span class="r">÷ 分数 は、上下ひっくり返して ×</span>：\(\div\dfrac43a=\div\dfrac{4a}{3}=\times\dfrac{3}{4a}\)') + p(r'\(\dfrac43a\) は \(\dfrac{4a}{3}\) と同じ（a は上に入れる）'))
    f = first('わり算のままでは約分できない。', r'\(\dfrac43a\) を \(\dfrac{4a}{3}\) と書きかえてから、ひっくり返す。')
    s1 = step(1, 'ひっくり返して × にする', calc([(r'12ab\div\dfrac{4a}{3}=12ab\hl{\times\dfrac{3}{4a}}', '')]))
    s2 = step(2, '1 本の分数にして約分', calc([
        (r'=\dfrac{12\times a\times b\times3}{4\times a}', ''),
        (r'=\dfrac{\overset{3}{\cancel{12}}\times\cancel{a}\times b\times3}{\cancel{4}\times\cancel{a}}', '12÷4＝3、a を消す'),
        (r'=3\times b\times3=\hl{9b}', ''),
    ]))
    k = kotae(m('9b'))
    x = machigai([(r'\(12ab\times\dfrac43a=16a^2b\)', 'わるときは、ひっくり返してからかける'), (r'\(\dfrac{3}{4}a\) にして a を上に残す', 'a も下へ → 約分で消える')])
    return problem([h, d, f, s1, s2, k, x])


def p14():
    h = head('大問1 (4)', '文字の式（かっこをはずす）')
    h += mq('1（4）')
    h += yaru(r'かっこをはずして、<span class="b">\(a\)</span> と <span class="o">\(b\)</span> に分けてまとめる。')
    d = dougu('かっこのはずし方', p('かっこの前の数は、<b>中の全部</b>にかける。<span class="r">前が −2 なら −2 をかける</span>'))
    f = first('−2×(−3b) の符号をまちがえやすい。かけ算の表で 1 つずつかける。', '1 つ目のかっこから。')
    s1 = step(1, '1 つ目', row(tbl_mul(['3'], ['2a', '-b'], [['6a', '-3b']]), calc([(r'3(2a-b)=\hl{6a-3b}', '')])))
    s2 = step(2, '2 つ目（−2 をかける）', row(tbl_mul(['-2'], ['a', '-3b'], [['-2a', '+6b']]), calc([(r'-2(a-3b)=\hl{-2a+6b}', '−2×(−3b)＝＋6b')])))
    s3 = step(3, 'まとめる', calc([(r'\bc{6a}\ \oc{-3b}\ \bc{-2a}\ \oc{+6b}', ''), (r'=\bc{4a}\ \oc{+3b}', 'a：6−2＝4、b：−3＋6＝3')], big=True))
    k = kotae(m('4a+3b'))
    x = machigai([(r'\(-2(a-3b)=-2a-6b\)', '−2×(−3b)＝＋6b')])
    return problem([h, d, f, s1, s2, s3, k, x])


def p15():
    h = head('大問1 (5)', '√ の計算（分母の √ をなくす）')
    h += mq('1（5）')
    h += yaru(r'全部を「\(\square\sqrt3\)」にそろえて、たす。')
    d = d_sqrt()
    f = first('分母に √ があるとたせない。√75 を小さくし、分母の √3 をなくす。', '√75 をはしご算で小さくする。')
    s1 = step(1, '√75（はしご算）', row(ladder_pair(75, [3, 5, 5]), calc([(r'\sqrt{75}=\sqrt{3\times\ac{5\times5}}=\hl{5\sqrt3}', '')])) + LADDER_NOTE)
    s2 = step(2, '分母の √ をなくす（きまり C）', calc([(r'\dfrac{9}{\sqrt3}=\dfrac{9\times\sqrt3}{\sqrt3\times\sqrt3}=\dfrac{9\sqrt3}{3}', '上と下に √3'), (r'=\hl{3\sqrt3}', '9÷3＝3')]))
    s3 = step(3, 'たす', calc([(r'5\sqrt3+3\sqrt3=\hl{8\sqrt3}', '√3 が 5 こ ＋ 3 こ')], big=True))
    k = kotae(m(r'8\sqrt3'))
    x = machigai([(r'\(\dfrac{9}{\sqrt3}=3\)', '9÷√3 は 3√3（√3 が残る）')])
    return problem([h, d, f, s1, s2, s3, k, x])


def p16():
    h = head('大問1 (6)', '連立方程式（両方を何倍かする）')
    h += mq('1（6）')
    h += yaru('y の数を ＋6 と −6 にそろえて、たてにたす。')
    d = dougu('加減法', p('<b>＋6y と −6y</b> をたてにたすと 0 になって消える。') + p('3y と −2y を 6 にそろえる：①を 2 倍、②を 3 倍。<b class="r">全部の項</b>にかける。'))
    f = first('y の数が 3 と 2 でそろっていない。3 と 2 の両方でわれる 6 にそろえる。', '①を 2 倍する。')
    s1 = step(1, '①×2、②×3', hissan([dict(lab='①×2', t=['10x', '+6y', '=', '8']), dict(lab='②×3', t=['9x', '-6y', '=', '30'])])
              + p('①：5x×2、3y×2、4×2　②：3x×3、−2y×3、10×3', 'g'))
    s2 = step(2, 'たてにたす', hissan([dict(lab='①×2', t=['10x', '+6y', '=', '8']), dict(lab='②×3', op='+)', t=['9x', '-6y', '=', '30']), dict(line=True, t=['19x', '', '=', '38'])])
              + calc([(r'x=\dfrac{38}{19}=\hl{2}', '')]))
    s3 = step(3, 'x＝2 を①に入れる', calc([(r'5\times\fcolorbox{#c00000}{#ffebee}{$2$}+3y=4', ''), (r'10+3y=4', ''), (r'3y=4-10=-6', '10 を右へ'), (r'y=\hl{-2}', '')]))
    s4 = step(4, '確かめる', calc([(r'3\times2-2\times(-2)=6+4=10', '②に合う ○')]))
    k = kotae(m(r'x=2,\ y=-2'))
    x = machigai([('②×3 で 10 に 3 をかけ忘れる', '右の数にもかける → 30'), (r'\(3y=-6\) で \(y=2\)', '−6÷3＝−2')])
    return problem([h, d, f, s1, s2, s3, s4, k, x])


def p17():
    h = head('大問1 (7)', '2次方程式（解の公式）')
    h += mq('1（7）')
    h += yaru(r'解の公式に \(a,\ b,\ c\) を入れる。')
    d = dougu('解の公式', p(r'\(\bc{a}x^2+\oc{b}x+\gc{c}=0\) のとき') + calc([(r'x=\dfrac{-\oc{b}\pm\sqrt{\oc{b}^2-4\bc{a}\gc{c}}}{2\bc{a}}', '')], big=True))
    f = first('かけて 5、たして −7 の 2 つの数がない → ( )( ) にできない。', 'a、b、c を書き出す。')
    s0 = step(1, '( )( ) にできるか', OLD.pairs(5, -7, [(1, 5), (-1, -5)]) + p('ない → 解の公式'))
    s1 = step(2, 'a、b、c', calc([(r'\bc{a=1},\ \oc{b=-7},\ \gc{c=5}', '')]))
    s2 = step(3, '√ の中', calc([(r'(-7)\times(-7)=\hl{49}', ''), (r'4\times1\times5=\hl{20}', ''), (r'49-20=\hl{29}', '')]))
    s3 = step(4, '公式に入れる', calc([(r'x=\dfrac{-(-7)\pm\sqrt{29}}{2\times1}=\hl{\dfrac{7\pm\sqrt{29}}{2}}', '')], big=True))
    k = kotae(m(r'x=\dfrac{7\pm\sqrt{29}}{2}'))
    x = machigai([(r'\(-b=-7\)', 'b＝−7 → −b＝＋7'), ('49＋20＝69', 'b²−4ac は ひき算 → 29')])
    return problem([h, d, f, s0, s1, s2, s3, k, x])


def p18():
    h = head('大問1 (8)', '三角形の角（外角）')
    h += mq('1（8）', 62, OLD.fig_e(0))
    h += yaru('x は △AED の角。E の角を出して、180° からひく。')
    d = dougu('2 つのきまり', p('<b>A</b>　三角形の 3 つの角をたすと 180°') + p('<b>B</b>　<b>外角 ＝ となりにない 2 つの角の和</b>'))
    f = first('x の三角形 △AED には、まだわからない角 ∠AED がある。それを △BCE から出す。', '△BCE に色をぬる。')
    s1 = step(1, '∠AED（きまり B）', calc([(r'\angle AED=80^\circ+25^\circ=\hl{105^\circ}', '△BCE の外角')]), OLD.fig_e(1), 62)
    s2 = step(2, 'x（きまり A）', calc([(r'x=180^\circ-30^\circ-105^\circ=\hl{45^\circ}', '△AED の 3 つの角')], big=True), OLD.fig_e(2), 62)
    k = kotae(m(r'45^\circ'))
    x = machigai([('∠AED を 180−80−25＝75° にする', 'それは ∠BEC。∠AED はその外側 → 105°')])
    return problem([h, d, f, s1, s2, k, x])


def p19():
    h = head('大問1 (9)', '影の長さ（相似）')
    h += mq('1（9）', 56)
    h += yaru('木の上の部分と、地面の影の長さ（きょり）で、人と同じ形の三角形をつくる。')
    d = dougu('同じ形の三角形', p('同じときの影は、<b>高さ：影 の比がどれも同じ</b>。') + calc([(r'\ac{A}:\bc{B}=\bc{C}:\ac{D}\Rightarrow \ac{A}\times\ac{D}=\bc{B}\times\bc{C}', '')]))
    f = first('壁に映った 2m 分は、地面の影にならない。木の上の 3m だけが、地面に影をつくる。', '木を 2m と 3m に分ける。')
    s1 = step(1, '木を 2m と 3m に分ける', p('5−2＝<b class="r">3m</b>。この 3m 分と、木から壁までのきょりで三角形ができる。'), V.fig_shadow(1), 64)
    s2 = step(2, '言葉の比の下に数の比', p('160cm＝<b>1.6m</b>（m にそろえる）') + ratio(['人の身長', '人の影', '木の上の部分', 'きょり'], ['1.6 m', '2.4 m', '3 m', '<span class="r">x m</span>']), V.fig_person(), 44)
    s3 = step(3, '比の式を解く', calc([(r'1.6:2.4=3:x', ''), (r'1.6\times x=2.4\times3=7.2', '外側 ＝ 内側'), (r'x=\dfrac{7.2}{1.6}=\dfrac{72}{16}=\hl{4.5}', '上と下を 10 倍')]))
    s4 = step(4, '倍でも確かめる', p('人は 影 が 身長 の 1.5 倍（2.4÷1.6＝1.5）。3m の 1.5 倍 ＝ <b class="r">4.5m</b>'))
    k = kotae('4.5 m')
    x = machigai([('5m のまま 1.6：2.4＝5：x', '壁の 2m 分をひいて 3m'), ('160 と 2.4 で比を作る', '単位を m にそろえる → 1.6')])
    return problem([h, d, f, s1, s2, s3, s4, k, x])


# ====================== 大問2 ======================
def p21():
    h = daimon('大問2　関数の利用（ブレーキと止まるまでのきょり）') + head('大問2 (1)', '式にしてからグラフを選ぶ')
    h += mq('2（1）')
    h += yaru('AB 間のきょりを、速さ x の式にする。式の形でグラフを選ぶ。')
    d = dougu('きょり', calc([(r'\text{きょり}=\text{速さ}\times\text{時間}', '')], big=True) + p(r'\(y=\square x\)（比例）のグラフは、<b>原点を通る直線</b>'))
    f = first('グラフの形は、式を作るとわかる。', 'AB 間を図で確かめる。')
    s1 = step(1, '図で見る', p('A で気づいて、B でブレーキまでの 0.5 秒に進むのが AB 間（赤）。') + center(OLD.fig_road('g'), 100))
    s2 = step(2, '式にする', calc([(r'y=x\times0.5=\hl{0.5x}', '速さ x、時間 0.5')], big=True) + tbl(['速さ x', '0', '2', '4', '6'], [['きょり y', '0', '1', '2', '3']], 12.5))
    s3 = step(3, 'グラフを選ぶ', p('x が 0 のとき y も 0（原点を通る）、x がふえると y もふえる（右上がり）→ <b class="r">イ</b>'), OLD.fig_y05(), 46)
    k = kotae('イ')
    x = machigai([('エ（曲線）を選ぶ', '曲線になるのは BC 間（2 乗）。AB 間は直線')])
    return problem([h, d, f, s1, s2, s3, k, x])


def p22():
    h = head('大問2 (2)', '2 乗に比例する式')
    h += mq('2（2）')
    h += yaru(r'\(y=ax^2\) に x＝5、y＝2.5 を入れて a を求める。')
    d = dougu('2 乗に比例', p(r'「y は x の 2 乗に比例」→ 式は <b class="r">\(y=ax^2\)</b>'))
    f = first('a がわからないので、わかっている 1 組（速さ 5、きょり 2.5）を入れる。', 'x と y を書き出す。')
    s1 = step(1, 'x と y', p('B の速さ <span class="b">x＝5</span>、BC 間 <span class="r">y＝2.5</span>'), OLD.fig_y10(1), 48)
    s2 = step(2, '入れて a を求める', calc([(r'\ac{2.5}=a\times\bc{5}^2', ''), (r'2.5=a\times25', '5×5＝25'), (r'a=\dfrac{2.5}{25}=\dfrac{25}{250}=\hl{\dfrac{1}{10}}', '上と下を 10 倍して小数をなくす')], big=True))
    k = kotae(m(r'y=\dfrac{1}{10}x^2'))
    x = machigai([(r'\(y=ax\) にして \(a=0.5\)', '「2 乗に比例」は \\(y=ax^2\\)')])
    return problem([h, d, f, s1, s2, k, x])


def p23():
    h = head('大問2 (3)', '2 つの区間に分けてきょりを出す')
    h += mq('2（3）')
    h += yaru('AB 間 と BC 間 を出して、11m からひく。')
    d = dougu('2 つの式', calc([(r'AB\ \text{間}=\text{速さ}\times0.5', '(1)'), (r'BC\ \text{間}=\dfrac{1}{10}\times\text{速さ}^2', '(2)')]))
    f = first('A から障害物までを 3 つに分けると、残りがわかる。', '図に 11m の全体をかく。')
    s1 = step(1, 'AB 間', calc([(r'8\times0.5=\hl{4}\ \text{m}', '')]) + center(OLD.fig_road(1), 100))
    s2 = step(2, 'BC 間', calc([(r'\dfrac{1}{10}\times8\times8=\dfrac{64}{10}=\hl{6.4}\ \text{m}', 'B の速さも 8')]) + center(OLD.fig_road(2), 100))
    s3 = step(3, '残り', calc([(r'11-(4+6.4)=11-10.4=\hl{0.6}\ \text{m}', '')], big=True) + center(OLD.fig_road(3), 100))
    k = kotae('0.6 m')
    x = machigai([('11−6.4＝4.6m', 'AB 間の 4m もひく')])
    return problem([h, d, f, s1, s2, s3, k, x])


# ====================== 大問3 ======================
def p31():
    h = daimon('大問3　確率（2 つの袋）') + head('大問3 (1)', '2 けたの整数（表で 15 通り）')
    h += mq('3（1）')
    h += yaru('表に 2 けたの整数を全部書き、3 の倍数に赤○。')
    d = dougu('2 つのきまり', p(r'<b>A</b>　\(\text{確率}=\dfrac{\text{赤○ の数}}{\text{全部の数}}\)') + p('<b>B</b>　3 の倍数：3 でわり切れる数（3、6、9、12、15、18、21、24、27、30、33…）'))
    f = first('全部書き出すと、もれなく数えられる。', '袋の中を図で見る。')
    s1 = step(1, '袋の中', center(fig_bags([1, 2, 3], [1, 2, 3, 4, 5], sa='十の位', sb='一の位'), 90))
    tb, cnt = grid_table([1, 2, 3], [1, 2, 3, 4, 5], 'A＼B', lambda a, b: 10 * a + b, lambda a, b: (10 * a + b) % 3 == 0)
    assert cnt == 5
    s2 = step(2, '表をうめて、3 の倍数に赤○', row(tb, calc([(r'\text{(ア)}\ 3\times5=\hl{15}\ \text{通り}', 'マスの数'), (r'\text{赤○}=\hl{5}', '12、15、21、24、33'), (r'\text{(イ)}\ \dfrac{5}{15}=\hl{\dfrac13}', '')])))
    k = kotae('(ア)　15 通り　　(イ)　' + m(r'\dfrac13'))
    x = machigai([('3＋5＝8 通り', '組み合わせは かけ算 3×5＝15'), ('13 を 3 の倍数にする', '13÷3 はわり切れない')])
    return problem([h, d, f, s1, s2, k, x])


def p32():
    h = head('大問3 (2)', '√(ab) が整数になる')
    h += mq('3（2）')
    h += yaru('表に a×b を書き、√ がはずれる数（1、4、9）に赤○。')
    d = dougu('√ がはずれる数', tbl(['数', '1', '4', '9', '16'], [['√', '1', '2', '3', '4'], ['わけ', '1×1', '2×2', '3×3', '4×4']], 12.5) + p('同じ数を 2 回かけた数だけ √ がはずれる。'))
    f = first('√ のままでは考えにくい。中の a×b を先に計算する。', '表に a×b を書く。')
    tb, cnt = grid_table([1, 2, 3], [1, 2, 3, 4, 5], 'a＼b', lambda a, b: a * b, lambda a, b: a * b in (1, 4, 9, 16))
    assert cnt == 4
    s1 = step(1, '表をうめて、1・4・9 に赤○', row(tb, calc([(r'\text{赤○}=\hl{4}\ \text{通り}', '')])))
    s2 = step(2, '確率', calc([(r'\dfrac{4}{15}', '全部は 3×5＝15 通り')], big=True))
    k = kotae(m(r'\dfrac{4}{15}'))
    x = machigai([('2 や 3 も入れる', '√2、√3 は整数ではない')])
    return problem([h, d, f, s1, s2, k, x])


# ====================== 大問4 ======================
def p4():
    h = daimon('大問4　二等辺三角形と角（証明）') + head('大問4', '証明の空らん（ア・イ）')
    h += mq('4', 44, V.fig_iso(0))
    h += yaru('ア：∠CAD を ∠x で書く。イ：△ACD の残り 2 つの角の和。')
    d = dougu('3 つのきまり', p('<b>A</b>　二等辺三角形の下の 2 つの角は等しい') + p('<b>B</b>　外角 ＝ となりにない 2 つの角の和') + p('<b>C</b>　三角形の 3 つの角をたすと 180°'))
    f = first('∠x を 1 つの「かたまり」と考えて、数のように計算する。', '∠ACB に ∠x の印をつける。')
    s1 = step(1, '∠ACB（きまり A）', p('AB＝AC → ∠ACB＝∠ABC＝<b class="r">∠x</b>'), V.fig_iso(1, 0.75), 46)
    s2 = step(2, 'ア：∠CAD（きまり B）', calc([(r'\angle CAD=\angle x+\angle x=\hl{2\angle x}', '△ABC の A の外角')]))
    s3 = step(3, 'イ：△ACD（きまり C）', calc([(r'\angle ACD+\angle ADC+2\angle x=180^\circ', ''), (r'\angle ACD+\angle ADC=\hl{180^\circ-2\angle x}', '')]))
    s4 = step(4, '最後まで読む', p('AC＝AD → ∠ACD＝∠ADC。半分ずつ → 90°−∠x。<br>∠BCD＝∠x＋(90°−∠x)＝<b class="r">90°</b>'))
    k = kotae('ア　2∠x　　イ　180°−2∠x')
    x = machigai([('ア を 180°−2∠x', 'それは ∠BAC。∠CAD はその外側 → 2∠x')])
    return problem([h, d, f, s1, s2, s3, s4, k, x])


# ====================== 大問5 ======================
def p51():
    h = daimon(r'大問5　関数 \(y=ax^2\) と平行四辺形') + head('大問5 (1)', '点を入れて a を求める')
    h += mq('5（1）', 48, V.fig_pg(0, 0.8))
    h += yaru(r'A の x と y を \(y=ax^2\) に入れる。')
    d = dougu('グラフ上の点', p('点がグラフの上にある ⇔ x と y を式に入れると、= が成り立つ。'))
    f = first('a がわからないので、わかっている点を入れる。', 'A(6, 12) を読む。')
    s1 = step(1, 'x と y', p('A(<span class="b">6</span>, <span class="r">12</span>)'), OLD.fig5('a'), 52)
    s2 = step(2, '入れる', calc([(r'\ac{12}=a\times\bc{6}^2', ''), (r'12=a\times36', ''), (r'a=\dfrac{12}{36}=\hl{\dfrac13}', '12 で約分')], big=True))
    k = kotae(m(r'a=\dfrac13'))
    x = machigai([(r'\(a=\dfrac{36}{12}=3\)', '12＝36a → a＝12÷36')])
    return problem([h, d, f, s1, s2, k, x])


def p52():
    h = head('大問5 (2)', '平行四辺形の頂点 C')
    h += mq('5（2）')
    h += yaru('A→D の動きと同じ動きで、B から C へ動かす。')
    d = dougu('平行四辺形', p('向かい合う辺は<b>平行で同じ長さ</b> → A→D と B→C は<b class="r">同じ矢印</b>（右へいくつ、上下へいくつ が同じ）'))
    f = first('長さや式を使わなくても、「矢印」を写すだけで C がわかる。', 'A から D へ、右へいくつ・下へいくつかを調べる。')
    s1 = step(1, 'A→D の矢印', calc([(r'x:\ 12-6=+6', '右へ 6'), (r'y:\ 9-12=-3', '下へ 3')]), OLD.fig5(1), 50)
    s2 = step(2, 'B から同じ矢印', calc([(r'C=(3+6,\ 3-3)=\hl{(9,\ 0)}', '')]) + p('y が 0 → x 軸の上。問題に合う。'), OLD.fig5(2), 50)
    k = kotae('C(9, 0)')
    x = machigai([('A→B の動きを D から動かす', '向かい合う辺 AD と BC の動きが同じ')])
    return problem([h, d, f, s1, s2, k, x])


def p53():
    h = head('大問5 (3)', '面積の比から点 P を決める')
    h += mq('5（3）')
    h += yaru('△ABP が平行四辺形の 6 分の 1 になる P を見つけ、y＝bx² に入れる。')
    d = dougu('2 つのきまり', p('<b>A</b>　平行四辺形は、対角線で<b>半分</b>ずつに分かれる') + p('<b>B</b>　高さが同じ三角形は、<b>底辺の比 ＝ 面積の比</b>'))
    f = first('6：1 を、平行四辺形の半分（3）と比べると 3：1。底辺 BC を 3 つに分ければよい。', '△ABC に色をぬる。')
    s1 = step(1, '△ABC は半分（きまり A）', tbl(['', '平行四辺形', '△ABC', '△ABP'], [['面積の比', '6', '3', '1']], 13), OLD.fig5(3), 52)
    s2 = step(2, 'BC を 3 等分（きまり B）', p('BP：BC＝1：3。B→C は右へ 6、下へ 3 → 1 つ分は<b>右へ 2、下へ 1</b>') + calc([(r'P=(3+2,\ 3-1)=\hl{(5,\ 2)}', '')]), OLD.fig5(4), 52)
    s3 = step(3, 'P を入れる', calc([(r'2=b\times5^2=b\times25', ''), (r'b=\hl{\dfrac{2}{25}}', '')], big=True), OLD.fig5(5), 52)
    k = kotae(m(r'b=\dfrac{2}{25}'))
    x = machigai([('BC を 6 等分する', '△ABC が 3 → 3 等分')])
    return problem([h, d, f, s1, s2, s3, k, x])


PROBS = [p11(), p12(), p13(), p14(), p15(), p16(), p17(), p18(), p19(), p21(), p22(), p23(), p31(), p32(), p4(), p51(), p52(), p53()]
