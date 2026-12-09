# -*- coding: utf-8 -*-
"""東京成徳大深谷高校 2024年度 数学 とてもていねいな解説（図はくわしい解説 ny2024.py / v3_y2024.py のものも使う）"""
from tl import *
from ys import load, Q
from common import ladder_pair, pair, pf, val_table  # noqa
import ny2024 as OLD

TITLE = '東京成徳大深谷高校 2024年度 数学 とてもていねいな解説'
COVER = ''
QS, V = load(2024)


def mq(no, figw=56, fig=None):
    q, f = Q(QS, no)
    return mondai(q, fig if fig is not None else f, figw)


# ====================== 大問1 ======================
def p11():
    h = daimon('大問1　小問集合（計算・方程式・図形）') + head('大問1 (1)', '数の計算（ひき算とわり算）')
    h += mq('1（1）')
    h += yaru('式を計算して、<b>1 つの数</b>にする。')
    d = d_order((2,))
    f = first('「−」より「÷」が先。左から 2−(−16) とすると、まちがえる。', '「−」で区切って、2 つのかたまりに分ける。')
    s1 = step(1, '「−」で区切る', calc([(r'\BA{2}\ \ac{-}\ \BB{(-16)\div4\div2}', '')], big=True))
    s2 = step(2, '<span class="o">オレンジ</span>　左から順にわる', calc([(r'(-16)\div4=\hl{-4}', '16÷4＝4、マイナス 1 こ → −'), (r'(-4)\div2=\hl{-2}', '')]))
    s3 = step(3, '式にもどす', calc([(r'\BA{2}-\BB{(-2)}', ''), (r'=2\hl{+2}', '−(−) は ＋'), (r'=\hl{4}', '')], big=True) + jumps(2, [2], -1, 6, 470, 1))
    k = kotae(m('4'))
    x = machigai([(r'\(2-(-2)=0\)', '−(−2) は ＋2 → 2＋2＝4'), (r'\(2-(-16)=18\) を先に計算', '÷ が先')])
    return problem([h, d, f, s1, s2, s3, k, x])


def p12():
    h = head('大問1 (2)', '√ の計算（かけ算・たし算）')
    h += mq('1（2）')
    h += yaru(r'全部を「\(\square\sqrt2\)」の形にそろえて、√2 の数をたす。')
    d = d_sqrt() + dougu('√ のかけ算', p(r'ちがう √ のかけ算は、中の数をかける：\(\sqrt6\times\sqrt3=\sqrt{18}\)'))
    f = first(r'\(\sqrt{32}\) と \(\sqrt{18}\) はそのままではたせない。両方 \(\square\sqrt2\) にする。', 'うしろのかけ算を先にする。')
    s1 = step(1, 'かけ算を先に', calc([(r'\sqrt{32}+\sqrt6\times\sqrt3=\sqrt{32}+\hl{\sqrt{18}}', '6×3＝18')]))
    s2 = step(2, 'はしご算で √ を小さくする', row(ladder_pair(32, [2, 2, 2, 2, 2]), calc([(r'\sqrt{32}=\sqrt{\ac{2\times2}\times\ac{2\times2}\times2}', '2 のペアが 2 組'), (r'=2\times2\sqrt2=\hl{4\sqrt2}', '外に出た 2 と 2 をかける')]))
              + row(ladder_pair(18, [2, 3, 3]), calc([(r'\sqrt{18}=\sqrt{2\times\ac{3\times3}}=\hl{3\sqrt2}', '')])) + LADDER_NOTE)
    s3 = step(3, '√2 の数をたす', calc([(r'4\sqrt2+3\sqrt2=\hl{7\sqrt2}', '√2 が 4 こ ＋ 3 こ')], big=True))
    k = kotae(m(r'7\sqrt2'))
    x = machigai([(r'\(\sqrt{32}+\sqrt{18}=\sqrt{50}\)', '√ の中どうしはたせない'), (r'\(\sqrt{32}=2\sqrt8\) で止める', '8 の中にまだ 2×2 がある → 4√2')])
    return problem([h, d, f, s1, s2, s3, k, x])


def p13():
    h = head('大問1 (3)', '分数でわる（文字の式）')
    h += mq('1（3）')
    h += yaru('わる分数をひっくり返してかけ算にし、約分する。')
    d = dougu('2 つのきまり', p(r'<b>A</b>　<span class="r">÷ 分数 は、分数を上下ひっくり返して ×</span>：\(\div\dfrac{2}{21}=\times\dfrac{21}{2}\)')
              + p('<b>B</b>　マイナスが 1 こ → 答えは −'))
    f = first('わり算のままでは約分できない。かけ算に直す。', '符号を先に決める。')
    s1 = step(1, '符号を決める', p('マイナスは 1 こ → 答えは <b class="r">−</b>'))
    s2 = step(2, 'ひっくり返して × にする', calc([(r'\dfrac47a\div\dfrac{2}{21}=\dfrac47a\hl{\times\dfrac{21}{2}}', '2 と 21 を上下入れかえる')]))
    s3 = step(3, '1 本の分数にして約分', calc([
        (r'=\dfrac{4\times21}{7\times2}a', ''),
        (r'=\dfrac{\overset{2}{\cancel{4}}\times\overset{3}{\cancel{21}}}{\underset{1}{\cancel{7}}\times\underset{1}{\cancel{2}}}a', '4 と 2 を 2 でわる、21 と 7 を 7 でわる'),
        (r'=2\times3\,a=\hl{6a}', ''),
    ]))
    s4 = step(4, '符号をつける', calc([(r'\hl{-6a}', '')], big=True))
    k = kotae(m('-6a'))
    x = machigai([(r'\(\dfrac47\times\dfrac{2}{21}\) とかける', 'わるときは、ひっくり返してからかける'), ('答えを ＋ にする', 'マイナス 1 こ → −')])
    return problem([h, d, f, s1, s2, s3, s4, k, x])


def p14():
    h = head('大問1 (4)', '文字の式（かっこをはずす）')
    h += mq('1（4）')
    h += yaru(r'2 つのかっこをはずして、<span class="b">\(a\)</span> と <span class="o">\(b\)</span> に分けてまとめる。')
    d = dougu('かっこのはずし方', p('かっこの前の数は、<b>中の全部</b>にかける。<span class="r">前が −5 なら、−5 をかける</span>（符号が変わる）'))
    f = first('−5 を中の 2 つにかけるとき、うしろの −b の符号をまちがえやすい。', 'かけ算の表を使って、1 つずつかける。')
    s1 = step(1, '1 つ目のかっこ', row(tbl_mul(['4'], ['2a', '+b'], [['8a', '+4b']]), calc([(r'4(2a+b)=\hl{8a+4b}', '')])))
    s2 = step(2, '2 つ目のかっこ（−5 をかける）', row(tbl_mul(['-5'], ['3a', '-b'], [['-15a', '+5b']]), calc([(r'-5(3a-b)=\hl{-15a+5b}', '−5×(−b)＝＋5b')])))
    s3 = step(3, '色分けしてまとめる', calc([(r'\bc{8a}\ \oc{+4b}\ \bc{-15a}\ \oc{+5b}', ''), (r'\bc{8a-15a}=\hl{-7a}', '8−15＝−7'), (r'\oc{4b+5b}=\hl{9b}', ''), (r'=\hl{-7a+9b}', '')]))
    k = kotae(m('-7a+9b'))
    x = machigai([(r'\(-5(3a-b)=-15a-5b\)', '−5×(−b)＝＋5b'), (r'\(8a-15a=7a\)', '8 から 15 ひくと −7')])
    return problem([h, d, f, s1, s2, s3, k, x])


def p15():
    h = head('大問1 (5)', '√ の計算（分母の √ をなくす）')
    h += mq('1（5）')
    h += yaru(r'全部を「\(\square\sqrt3\)」にそろえて、ひく。')
    d = d_sqrt()
    f = first('分母に √ があるとひけない。先に √ を小さくして、分母の √ をなくす。', '√27 と √12 をはしご算で小さくする。')
    s1 = step(1, 'はしご算', row(ladder_pair(27, [3, 3, 3]), calc([(r'\sqrt{27}=\hl{3\sqrt3}', '')]))
              + row(ladder_pair(12, [2, 2, 3]), calc([(r'\sqrt{12}=\hl{2\sqrt3}', '')])) + LADDER_NOTE)
    s2 = step(2, 'うしろの分数', calc([
        (r'\dfrac{6}{\sqrt{12}}=\dfrac{6}{2\sqrt3}=\dfrac{\hl{3}}{\sqrt3}', '6÷2＝3'),
        (r'=\dfrac{3\times\sqrt3}{\sqrt3\times\sqrt3}=\dfrac{3\sqrt3}{3}=\hl{\sqrt3}', 'きまり C：上と下に √3'),
    ]))
    s3 = step(3, 'ひく', calc([(r'3\sqrt3-\sqrt3=\hl{2\sqrt3}', '√3 が 3 こ − 1 こ')], big=True))
    k = kotae(m(r'2\sqrt3'))
    x = machigai([(r'\(\dfrac{6}{\sqrt{12}}=\sqrt{\dfrac{36}{12}}\) とせず、6÷12 などにする', '先に √12＝2√3 にすると楽'), (r'\(3\sqrt3-\sqrt3=3\)', '√3 は残る → 2√3')])
    return problem([h, d, f, s1, s2, s3, k, x])


def p16():
    h = head('大問1 (6)', '2次方程式（解の公式）')
    h += mq('1（6）')
    h += yaru(r'( )( ) にできないので、解の公式に \(a,\ b,\ c\) を入れる。')
    d = dougu('解の公式', p(r'\(\bc{a}x^2+\oc{b}x+\gc{c}=0\) のとき') + calc([(r'x=\dfrac{-\oc{b}\pm\sqrt{\oc{b}^2-4\bc{a}\gc{c}}}{2\bc{a}}', '')], big=True))
    f = first('かけて 3、たして −5 の 2 つの数はない（−1 と −3 は たして −4）。', 'a、b、c を書き出す。')
    s1 = step(1, 'a、b、c', calc([(r'\bc{1}x^2\ \oc{-5}x\ \gc{+3}=0', ''), (r'\bc{a=1},\ \oc{b=-5},\ \gc{c=3}', '')]))
    s2 = step(2, '√ の中', calc([(r'(-5)\times(-5)=\hl{25}', ''), (r'4\times1\times3=\hl{12}', ''), (r'25-12=\hl{13}', '')]))
    s3 = step(3, '公式に入れる', calc([(r'x=\dfrac{-(-5)\pm\sqrt{13}}{2\times1}=\hl{\dfrac{5\pm\sqrt{13}}{2}}', '')], big=True))
    k = kotae(m(r'x=\dfrac{5\pm\sqrt{13}}{2}'))
    x = machigai([(r'\(-b=-5\)', 'b＝−5 → −b＝＋5'), ('√ の中を 25＋12＝37', 'b²−4ac：25−12＝13')])
    return problem([h, d, f, s1, s2, s3, k, x])


def p17():
    h = head('大問1 (7)', '展開図（向かい合う面）')
    h += mq('1（7）', 44, V.fig_net(0))
    h += yaru('組み立てたとき、ア と向かい合う面（平行な面）をさがす。')
    d = dougu('展開図のきまり', p('<b>A</b>　辺でくっついている面は、となり（平行ではない）') + p('<b>B</b>　階段のように並ぶとき、<b class="r">1 つとばした面</b>が向かい合う'))
    f = first('頭の中で組み立てるのはむずかしい。となりの面を消していくと、残りがわかる。', 'ア のとなりの面に × をつける。')
    s1 = step(1, 'となりの面を消す', p('イ と ウ は ア のとなり → ×'), OLD.fig_net2(1), 46)
    s2 = step(2, '1 つとばし', p('ア → イ → ウ と階段のように進んで、その次の <b class="r">エ</b> が ア と向かい合う（赤い点線）。'), OLD.fig_net2(2), 46)
    s3 = step(3, '向かい合う面に色をぬる', p('同じ色どうしが向かい合う：<span style="background:#ffcc80">ア と エ</span>、<span style="background:#bbdefb">イ と オ</span>、<span style="background:#c8e6c9">ウ と カ</span>'), OLD.fig_net2(3), 46)
    s4 = step(4, '組み立てて確かめる', p('ア を下にすると、<b class="r">エ が上</b>。上と下は平行。'), OLD.fig_cube(), 60)
    k = kotae('エ')
    x = machigai([('イ を答える', 'イ は ア と辺でくっつく → となり')])
    return problem([h, d, f, s1, s2, s3, s4, k, x])


def p18():
    h = head('大問1 (8)', '平行線と角（折れ線）')
    h += mq('1（8）', 58, OLD.fig_z(0))
    h += yaru('折れ目に、A・B と平行な線（補助線）を引いて、角を写していく。')
    d = dougu('錯角（Z の形）', p('平行な 2 本の線に 1 本の線がまたがると、<b>Z の形</b>の内側の角は等しい。'), zfig(), 50)
    f = first('折れ線のままでは角がつながらない。平行線を足すと、Z の形がたくさんできる。', '2 つの折れ目に、横の点線を引く。')
    s1 = step(1, '補助線を引いて、21° と 30° を写す', p('上の折れ目：A との Z → <span class="r">21°</span>。下の折れ目：B との Z → <span class="b">30°</span>'), OLD.fig_z(1), 70)
    s2 = step(2, '57° を 2 つに分ける', calc([(r'57^\circ=\ac{21^\circ}+\oc{\square}', ''), (r'\oc{\square}=57^\circ-21^\circ=\hl{36^\circ}', '')]))
    s3 = step(3, 'x を 2 つの角の和で出す', calc([(r'x=\oc{36^\circ}+\bc{30^\circ}=\hl{66^\circ}', '36° は補助線どうしの Z、30° は B との Z')], big=True))
    k = kotae(m(r'66^\circ'))
    x = machigai([('x＝57°＋30°＝87°', '57° の中に 21° が入っている。36° を使う')])
    return problem([h, d, f, s1, s2, s3, k, x])


# ====================== 大問2 ======================
def fig_road():
    s = line((20, 60), (420, 60), '#000', 3)
    for x, t in ((20, '家'), (180, '自転車置き場'), (420, '図書館')):
        s += dot((x, 60), 6) + text((x, 88), t, 15, '#000', 'middle', 'bold')
    s += text((100, 48), '歩く x km', 16, BLU, 'middle', 'bold') + text((100, 28), '時速 4km', 14, BLU)
    s += text((300, 48), '自転車 y km', 16, ORG, 'middle', 'bold') + text((300, 28), '時速 8km', 14, ORG)
    s += line((20, 112), (420, 112), NAVY, 1.6) + text((220, 128), '全部で 6km、1 時間', 15, NAVY, 'middle', 'bold')
    return svg(440, 136, s)


def p21():
    h = daimon('大問2　連立方程式（道のり・速さ・時間）') + head('大問2 (1)', '連立方程式をつくる')
    h += mq('2（1）')
    h += yaru('「道のりの合計」と「時間の合計」の 2 本の式を作る。')
    d = dougu('時間の出し方', calc([(r'\text{時間}=\dfrac{\text{道のり}}{\text{速さ}}', '')], big=True) + p(r'例：時速 4km で 8km 歩く → \(\dfrac84=2\) 時間'))
    f = first('文章だけだと、どれが道のりで、どれが時間かわからなくなる。図と表にする。', '家から図書館までを 1 本の線にかく。')
    s1 = step(1, '図にする', center(fig_road(), 120))
    s2 = step(2, '表にする', tbl(['', '歩く', '自転車', '合計'], [['道のり', r'\(x\)', r'\(y\)', '6'], ['速さ', '4', '8', ''], ['時間', r'\(\dfrac{x}{4}\)', r'\(\dfrac{y}{8}\)', '1']], 13, hl=(0, 2)))
    s3 = step(3, '黄色の行を式にする', calc([(r'\bc{x+y=6}', '道のりの行'), (r'\oc{\dfrac{x}{4}+\dfrac{y}{8}=1}', '時間の行')], big=True))
    k = kotae(m(r'\begin{cases}x+y=6\\\dfrac{x}{4}+\dfrac{y}{8}=1\end{cases}'))
    x = machigai([(r'\(4x+8y=1\)', '時間 ＝ 道のり ÷ 速さ'), (r'\(\dfrac{x}{4}+\dfrac{y}{8}=6\)', '時間の合計は 1')])
    return problem([h, d, f, s1, s2, s3, k, x])


def p22():
    h = head('大問2 (2)', '連立方程式を解く（分数をなくす）')
    h += mq('2（2）')
    h += yaru('分数の式を 8 倍して分数をなくし、x を求める。')
    d = dougu('分母をはらう', p('式の<b class="r">全部の項</b>に同じ数をかけてよい。分母の数をかけると分数が消える。') + calc([(r'\dfrac{x}{4}\times8=2x,\quad \dfrac{y}{8}\times8=y', '')]))
    f = first('分数のままだと計算しにくい。分母 4 と 8 の両方で約分できる 8 をかける。', '2 本目の式を 8 倍する。')
    s1 = step(1, '2 本目を 8 倍する', hissan([dict(lab='②', t=[r'\dfrac{x}{4}', r'+\dfrac{y}{8}', '=', '1']), dict(mul=True, t=[r'\times8', r'\times8', '', r'\times8']), dict(lab='②×8', t=['2x', '+y', '=', '8'])]))
    s2 = step(2, 'たてにならべてひく', hissan([dict(lab='②×8', t=['2x', '+y', '=', '8']), dict(lab='①', op='-)', t=['x', '+y', '=', '6']), dict(line=True, t=['x', '', '=', '2'])])
              + p('y−y＝0（y が消えた）、2x−x＝x、8−6＝2', 'g'))
    s3 = step(3, 'x＝2 を①に入れる', calc([(r'\fcolorbox{#c00000}{#ffebee}{$2$}+y=6', ''), (r'y=6-2=\hl{4}', '')]))
    s4 = step(4, '確かめる', calc([(r'\dfrac24+\dfrac48=\dfrac12+\dfrac12=1', '時間の合計が 1 時間 ○')]))
    k = kotae('歩いた道のり 2km，自転車で走った道のり 4km')
    x = machigai([('8 倍で右の 1 にかけ忘れる', '右の 1 にもかける → 8'), (r'\(\dfrac{x}{4}\times8=8x\)', '8÷4＝2 → 2x')])
    return problem([h, d, f, s1, s2, s3, s4, k, x])


# ====================== 大問3 ======================
RULE = dougu('すごろくのきまり', p('<b>A</b>　［5］に<b>止まった</b>ら S にもどる（通るだけならもどらない）') + p('<b>B</b>　G をこえたら、こえた分だけ<b>もどる</b>（折り返す）'))


def p31():
    h = daimon('大問3　確率（すごろく）') + head('大問3 (1)', 'ルールどおりに動かす')
    h += mq('3（1）')
    h += yaru('5 → 4 → 6 の順に、1 回ずつコマを動かす。')
    d = RULE
    f = first('まとめて 5＋4＋6 とすると、ルールを使いわすれる。1 回ずつ図で動かす。', '1 回目の 5 を動かす。')
    s1 = step(1, '1 回目：5', p('［5］に止まる → <b class="r">S にもどる</b>（きまり A）') + OLD.bd([(0, 5, BLU, '5 進む'), (5, 0, RED, 'S にもどる', True)], 0))
    s2 = step(2, '2 回目：4', p('S から 4 → ［4］') + OLD.bd([(0, 4, BLU, '4 進む')], 4))
    s3 = step(3, '3 回目：6', p('［4］から G まで 3。6 は 3 多い → G から <b class="r">3 もどる</b>（きまり B）→ ［4］') + OLD.bd([(4, 7, BLU, '3 進む'), (7, 4, RED, '3 もどる', True)], 4))
    k = kotae('4')
    x = machigai([('3 回目に［5］を通ったから S にもどる', 'もどるのは［5］に「止まった」ときだけ'), ('4＋6＝10 で G をこえたから G', 'こえた分だけもどる')])
    return problem([h, d, f, s1, s2, s3, k, x])


def p32():
    h = head('大問3 (2)', '2 回でちょうどゴール')
    h += mq('3（2）')
    h += yaru('6×6 の表に「2 回目のあとの場所」を書き、G に赤○をつけて数える。')
    d = RULE + dougu('確率', calc([(r'\text{確率}=\dfrac{\text{赤○ の数}}{36}', 'さいころ 2 回 → 6×6＝36 通り')]))
    f = first('1 回目が 5 のときだけ、S にもどる。そこだけ気をつければ、あとはたし算。', 'ゴールできる例・できない例を図で見る。')
    s1 = step(1, '例を図で見る', p('（1, 6）：1＋6＝7 → <b class="r">G</b> ○') + OLD.bd([(0, 1, BLU, '1'), (1, 7, BLU, '6 進む')], 7)
              + p('（5, 2）：［5］で S にもどる → ［2］ ×') + OLD.bd([(0, 5, BLU, '5'), (5, 0, RED, 'S にもどる', True), (0, 2, ORG, '2', False, 30)], 2))
    tb, cnt = val_table('1回目＼2回目', lambda a, b: OLD._lb(OLD.sim([a, b])), lambda a, b: OLD.sim([a, b]) == 7)
    assert cnt == 5
    s2 = step(2, '表をうめて、G に赤○', row(tb, calc([(r'\text{赤○}=\hl{5}', ''), (r'\dfrac{5}{36}', '')])) + p('1 回目が 5 の行は、S から 2 回目を進める。', 'g'))
    k = kotae(m(r'\dfrac{5}{36}'))
    x = machigai([('（5, 2）も数えて 6 通り', '［5］で S にもどる')])
    return problem([h, d, f, s1, s2, k, x])


def p33():
    h = head('大問3 (3)', '3 回目の 1 でゴール')
    h += mq('3（3）')
    h += yaru('3 回目に 1 でゴール → 2 回目のあとに［6］にいればよい。表で［6］を数える。')
    d = RULE
    f = first('3 回分を全部考えると 216 通り。「2 回目のあとに［6］」に言いかえると、6×6 の表で数えられる。', '［6］から 1 で G を確かめる。')
    s1 = step(1, '［6］にいればよい', OLD.bd([(6, 7, BLU, '3 回目 1')], 6))
    s2 = step(2, '折り返し・もどるの例', p('（2, 6）：2＋6＝8 → G を 1 こえる → 1 もどって［6］ ○') + OLD.bd([(0, 2, BLU, '2'), (2, 7, BLU, '5 進む'), (7, 6, RED, '1 もどる', True)], 6)
              + p('（5, 6）：［5］で S → 6 進んで［6］ ○') + OLD.bd([(0, 5, BLU, '5'), (5, 0, RED, 'S にもどる', True), (0, 6, ORG, '6 進む', False, 34)], 6))
    tb, cnt = val_table('1回目＼2回目', lambda a, b: OLD._lb(OLD.sim([a, b])), lambda a, b: OLD.sim([a, b]) == 6)
    assert cnt == 9
    s3 = step(3, '表をうめて、6 に赤○', row(tb, calc([(r'\text{赤○}=\hl{9}\ \text{通り}', '')])) + p('（5, 1）（5, 3）は［5］に止まって S にもどる。', 'g'))
    k = kotae('9 通り')
    x = machigai([('（5, 6）を数え忘れる', 'S にもどったあとも進める'), ('確率で答える', '聞かれているのは「何通り」')])
    return problem([h, d, f, s1, s2, s3, k, x])


# ====================== 大問4 ======================
def p4():
    h = daimon('大問4　合同から平行を示す（証明）') + head('大問4', '証明の空らん（Ⅰ・Ⅱ・Ⅲ）')
    h += mq('4', 44, OLD.fig_x2(0))
    h += yaru('Ⅰ：等しい角の名前。Ⅱ：合同の理由。Ⅲ：平行になる理由。')
    d = dougu('3 つのきまり', p('<b>A</b>　<b>対頂角</b>：×の形で向かい合う角は等しい')
              + p('<b>B</b>　<b>2 組の辺とその間の角</b>がそれぞれ等しい → 合同')
              + p('<b>C</b>　<b>錯角</b>（Z の形）が等しい → 2 直線は平行'))
    f = first('証明は「何と何が等しいか」を図に印でかくと、理由が見える。', '△AOC と △BOD に色をぬる。')
    s1 = step(1, 'Ⅰ：O で向かい合う角', p('●の 2 つの角は × の形で向かい合う → <b class="r">対頂角</b> → Ⅰ＝ウ'), OLD.fig_x2(1), 52)
    s2 = step(2, 'Ⅱ：等しいものを表に', tbl(['△AOC', '△BOD', '理由'], [['AO', 'BO', '仮定'], ['CO', 'DO', '仮定'], ['∠AOC', '∠BOD', '対頂角']], 13)
              + p('辺 2 組と、その 2 辺にはさまれた角 → <b class="r">2 組の辺とその間の角</b> → Ⅱ＝オ'))
    s3 = step(3, 'Ⅲ：Z の形', p('合同なので ∠ACO＝∠BDO（青）。CD をはさんで Z の形 → <b class="r">錯角</b> → Ⅲ＝イ'), OLD.fig_x2(2), 52)
    k = kotae('Ⅰ　ウ　　Ⅱ　オ　　Ⅲ　イ')
    x = machigai([('Ⅱ を カ（2 組の辺と 1 組の角）', '角は 2 辺の「間」でないと合同と言えない'), ('Ⅲ を ア（同位角）', 'Z の形は錯角。同位角は F の形')])
    return problem([h, d, f, s1, s2, s3, k, x])


# ====================== 大問5 ======================
def p51():
    h = daimon(r'大問5　関数 \(y=ax^2\) と直線') + head('大問5 (1)', '点を入れて a を求める')
    h += mq('5（1）', 50)
    h += yaru(r'A の x と y を \(y=ax^2\) に入れる。')
    d = dougu('グラフ上の点', p('点がグラフの上にある ⇔ x と y を式に入れると、= が成り立つ。'))
    f = first('a がわからないので、わかっている点を入れる。', 'A(−2, 2) を読む。')
    s1 = step(1, 'x と y を読む', p('A(<span class="b">−2</span>, <span class="r">2</span>)'), OLD.fig_g('1'), 56)
    s2 = step(2, '式に入れる', calc([(r'\ac{2}=a\times(\bc{-2})^2', ''), (r'2=a\times4', '(−2)×(−2)＝4'), (r'a=\dfrac24=\hl{\dfrac12}', '')], big=True))
    k = kotae(m(r'a=\dfrac12'))
    x = machigai([(r'\((-2)^2=-4\)', 'マイナス 2 こ → ＋4')])
    return problem([h, d, f, s1, s2, k, x])


def p52():
    h = head('大問5 (2)', '直線 AB の式')
    h += mq('5（2）')
    h += yaru(r'傾き a と切片 b を求めて、\(y=ax+b\) にする。')
    d = d_line()
    f = first('A から B へ「右へいくつ、上へいくつ」進むかを見ると、傾きが出る。', 'A と B の間に直角三角形をかく。')
    s1 = step(1, '傾き', calc([(r'\text{右へ}\ 4-(-2)=6', ''), (r'\text{上へ}\ 8-2=6', ''), (r'a=\dfrac66=\hl{1}', '')]), OLD.fig_g('2a'), 58)
    s2 = step(2, '切片（A を入れる）', calc([(r'2=1\times(-2)+b', 'y＝x＋b に A(−2, 2)'), (r'2=-2+b', ''), (r'b=\hl{4}', '−2 を右へ')]), OLD.fig_g('2b'), 58)
    k = kotae(m('y=x+4'))
    x = machigai([(r'傾きを \(\dfrac{6}{6}\) でなく 8÷4＝2', '「増えた分」どうしでわる'), ('b を 0 にする', 'A を入れて求める')])
    return problem([h, d, f, s1, s2, k, x])


def p53():
    h = head('大問5 (3)', '三角形の面積（たての辺を底辺に）')
    h += mq('5（3）')
    h += yaru('P と Q の座標を出し、たての PQ を底辺、A から ℓ までの横の長さを高さにする。')
    d = d_menseki()
    f = first('PQ はたて。たての辺を底辺にすると、高さは横の長さになる。', 'P の座標を出す。')
    s1 = step(1, 'P（y＝2 のところ）', calc([(r'2=\dfrac12x^2', ''), (r'x^2=4,\ x=2\ \ (\text{−2 は A})', '2×2＝4')]) + p('→ <b class="r">P(2, 2)</b>'), OLD.fig_g('3a'), 56)
    s2 = step(2, 'Q と PQ', calc([(r'Q:\ y=2+4=\hl{6}', 'y＝x＋4 に x＝2'), (r'PQ=6-2=\hl{4}', '')]))
    s3 = step(3, '面積', calc([(r'\text{高さ}=2-(-2)=\hl{4}', 'A から ℓ まで横に'), (r'\dfrac{4\times4}{2}=\hl{8}', '')], big=True), OLD.fig_g('3c'), 56)
    k = kotae('8')
    x = machigai([('高さを 2（A の y）にする', 'たての底辺には、横の長さが高さ')])
    return problem([h, d, f, s1, s2, s3, k, x])


def p54():
    h = head('大問5 (4)', '面積を 2 等分する直線')
    h += mq('5（4）')
    h += yaru('ℓ が AB のまん中（中点）M を通るときを考える。')
    d = dougu('2 等分のきまり', p('頂点 P から、向かいの辺 AB の<b class="r">まん中</b>に線を引くと、面積が半分ずつになる（底辺が同じ・高さが同じ）。') + calc([(r'\text{まん中}=\left(\dfrac{x\ \text{の和}}{2},\ \dfrac{y\ \text{の和}}{2}\right)', '')]))
    f = first('面積を計算しなくても、「まん中」を通ればよい。', 'AB のまん中 M を出す。')
    s1 = step(1, 'なぜまん中？', p('オレンジと青は、底辺 AM＝MB（〇）、高さが同じ → 同じ面積。'), OLD.fig_g('4a'), 56)
    s2 = step(2, 'M を求める', calc([(r'x:\ \dfrac{-2+4}{2}=\hl{1}', ''), (r'y:\ \dfrac{2+8}{2}=\hl{5}', '')]) + p('M(1, 5)'))
    s3 = step(3, 'ℓ の式', p('ℓ はたての直線。たての直線は「x＝□」。M を通る → <b class="r">x＝1</b>'), OLD.fig_g('4c'), 56)
    k = kotae(m('x=1'))
    x = machigai([('y＝5 と答える', 'たての直線は x＝□')])
    return problem([h, d, f, s1, s2, s3, k, x])


PROBS = [p11(), p12(), p13(), p14(), p15(), p16(), p17(), p18(), p21(), p22(), p31(), p32(), p33(), p4(), p51(), p52(), p53(), p54()]
