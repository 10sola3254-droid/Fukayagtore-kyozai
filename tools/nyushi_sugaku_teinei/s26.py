# -*- coding: utf-8 -*-
"""2026 公立 数学（学校選択）とてもていねいな解説：学校選択だけの問題"""
from tk import *
from tk import kotae, ref, big, sqtable, tiles
import p_zukei as Z
import p_dai2 as D2
import p_dai345 as D
import p_rittai as R

D1 = '大問1　計算と小問'


def s1(no='⑴'):
    h = daimon(D1) + head('大問1 ' + no, '文字の式のかけ算・わり算（2乗つき）')
    h += mondai(r'\(8xy^2\div(-2x)^2\times(-xy)\) を計算しなさい。（4点）')
    h += yaru('2 乗を先に計算してから、<b>1 本の分数</b>にまとめて、上と下で同じものを消す。')
    d = dougu('3 つのきまり', p(r'<b>A</b>　\((-2x)^2\) は ( ) の中を<b>まるごと 2 回</b>かける：\((-2x)\times(-2x)\)')
              + p(r'<b>B</b>　答えの符号は −の数で決まる：奇数こ → −、偶数こ → ＋')
              + p(r'<b>C</b>　÷ のすぐうしろだけが分母（下）へ'))
    f = first('計算の順番は「2 乗」がいちばん先。2 乗を残したまま約分すると、まちがえる。', '\\((-2x)^2\\) を先に計算する。')
    s1_ = step(1, '2 乗を先に計算（きまり A）', calc([
        (r'(-2x)^2=(-2x)\times(-2x)', '( ) ごと 2 回かける'),
        (r'=\hl{+4x^2}', '−×− は ＋、2×2＝4、x×x＝x²'),
    ], big=True))
    s2_ = step(2, '− を数えて符号を決める（きまり B）', calc([(r'8xy^2\div4x^2\times(\ac{-}xy)', '− は赤い 1 こだけ')], big=True) + p('− が 1 こ（奇数）→ 答えは <b class="b">−</b>'))
    s3_ = step(3, '1 本の分数にして、ばらす（きまり C）', calc([
        (r'-\dfrac{8xy^2\times xy}{4x^2}', '4x² だけが下へ'),
        (r'=-\dfrac{8\times x\times y\times y\times x\times y}{4\times x\times x}', 'y² は y×y、x² は x×x'),
    ], big=True))
    s4_ = step(4, '数と文字を別々に約分', calc([
        (r'\text{数：}\dfrac{8}{4}=\hl{2}', ''),
        (r'\text{文字：}\dfrac{\cancel{x}\times y\times y\times\cancel{x}\times y}{\cancel{x}\times\cancel{x}}=\hl{y^3}', 'x は上下 2 こずつ消える。y が 3 こ残る'),
        (r'\text{答え：}-2y^3', ''),
    ], big=True))
    k = kotae(m('-2y^3'), [r'\(-2y^3\)'])
    x = machigai([(r'\((-2x)^2=-4x^2\)', r'( ) ごと 2 回かける → \(+4x^2\)'),
                  (r'\((-2x)^2=-2x^2\)（−2 を 2 乗しない）', r'\(-2\) も 2 回かける → 4')])
    return problem([h, d, f, s1_, s2_, s3_, s4_, k, x])


def s2(no='⑵'):
    h = head('大問1 ' + no, '式の値（因数分解してから入れる）')
    h += mondai(r'\(x=\sqrt5+1,\ y=\sqrt5-1\) のとき，\(x^2y-y^3\) の値を求めなさい。（4点）')
    h += yaru('式をかんたんな形（かけ算の形）にしてから、x と y の数を入れる。')
    d = dougu('2 つの道具', p(r'<b>A</b>　共通なものでくくる：\(x^2y-y^3=y\times(x^2-y^2)\)')
              + p(r'<b>B</b>　2乗−2乗：\(x^2-y^2=(x+y)(x-y)\)')
              + p(r'先に \(x+y\) と \(x-y\) を計算すると、√ が消えて数がかんたんになる。'))
    f = first(r'そのまま \(x^2y\) に入れると \((\sqrt5+1)^2(\sqrt5-1)\) のような大変な計算になる。かけ算の形にすれば、\(x+y\)、\(x-y\) のかんたんな数で計算できる。',
              '共通な y でくくる。')
    s1_ = step(1, 'かけ算の形にする', calc([
        (r'x^2y-y^3=\hl{y}(x^2-y^2)', 'どちらにも y がある → y でくくる（道具 A）'),
        (r'=y(x+y)(x-y)', '2乗−2乗（道具 B）'),
    ], big=True))
    s2_ = step(2, 'x＋y と x−y を計算する', calc([
        (r'x+y=(\sqrt5+1)+(\sqrt5-1)', ''),
        (r'=\sqrt5+\sqrt5+1-1=\hl{2\sqrt5}', '＋1 と −1 が消える'),
        (r'x-y=(\sqrt5+1)-(\sqrt5-1)', ''),
        (r'=\sqrt5+1-\sqrt5\hl{+1}=\hl{2}', '−( ) をはずすと中の符号が反対'),
    ]))
    s3_ = step(3, '入れて計算する', calc([
        (r'y\times(x+y)\times(x-y)=(\sqrt5-1)\times2\sqrt5\times2', ''),
        (r'=4\sqrt5\times(\sqrt5-1)', '2√5×2＝4√5'),
        (r'=4\sqrt5\times\sqrt5-4\sqrt5\times1', '( ) の中の 2 つに、それぞれかける'),
        (r'=\hl{20-4\sqrt5}', '4×√5×√5＝4×5＝20'),
    ], big=True))
    k = kotae(m(r'20-4\sqrt5'), [r'\(20-4\sqrt5\)'])
    x = machigai([(r'\(x-y=0\)（−1 の符号を変えわすれ）', r'\(-(\sqrt5-1)=-\sqrt5+1\)'),
                  (r'\(4\sqrt5\times\sqrt5=4\sqrt{25}\) で止める', r'\(\sqrt5\times\sqrt5=5\) → 20')])
    return problem([h, d, f, s1_, s2_, s3_, k, x])


def s3(no='⑶'):
    h = head('大問1 ' + no, '2次方程式（同じかたまりを A にする）')
    h += mondai(r'2次方程式 \(3(x+1)^2-5(x+1)-2=0\) を解きなさい。（4点）')
    h += yaru('2 回出てくる \\((x+1)\\) を <b>A</b> という 1 文字にして、かんたんな形で解く。')
    d = dougu('解の公式', calc([(r'aA^2+bA+c=0\ \to\ A=\dfrac{-b\pm\sqrt{b^2-4ac}}{2a}', '')], big=True))
    f = first('(x＋1) が 2 回出てくる。これを 1 文字に置きかえると、式がふつうの 2 次方程式になって、公式が使える。', '\\(x+1\\) を \\(A\\) にする。')
    s1_ = step(1, '(x＋1) を A にする', calc([(r'3\BA{(x+1)}^2-5\BA{(x+1)}-2=0', '青いかたまりが 2 回'), (r'3A^2-5A-2=0', '青を A に置きかえた')], big=True))
    tb = tbl(['', '<b class="r">a</b>', '<b class="b">b</b>', '<b class="g">c</b>'], [['\\(3A^2-5A-2=0\\)', '<b class="r">3</b>', '<b class="b">−5</b>', '<b class="g">−2</b>']], 13)
    s2_ = step(2, '解の公式で A を出す', tb + '<div class="sflex"><div class="stx">%s</div>%s</div>' % (calc([
        (r'b^2-4ac=(-5)^2-4\times3\times(-2)', ''),
        (r'=25+24=\hl{49}', ''),
        (r'A=\dfrac{5\pm\sqrt{49}}{6}=\dfrac{5\pm7}{6}', '√49＝7（右のはしご算）'),
        (r'A=\dfrac{12}{6}=\hl{2},\quad A=\dfrac{-2}{6}=\hl{-\dfrac13}', '＋のときと −のとき'),
    ]), rladder(49, eq=False)))
    s3_ = step(3, 'x にもどす（x＝A−1）', calc([
        (r'x+1=2\ \to\ x=2-1=\hl{1}', ''),
        (r'x+1=-\dfrac13\ \to\ x=-\dfrac13-\dfrac11', '1 は分母を 1 にする'),
        (r'=-\dfrac13-\dfrac33=\hl{-\dfrac43}', '分母を 3 にそろえる'),
    ], big=True))
    k = kotae(m(r'x=1,\ -\dfrac43'), [r'\(x=1,\ x=-\dfrac43\)'])
    x = machigai([(r'\(A=2,\ -\dfrac13\) のまま答える', '最後に x にもどす'),
                  ('(−5)²＝−25', '−×− は ＋ → 25')])
    return problem([h, d, f, s1_, s2_, s3_, k, x])


def s6(no='⑹'):
    h = head('大問1 ' + no, '関数 \\(y=ax^2\\) の変化の割合（文字が入る）')
    h += mondai(r'関数 \(y=\dfrac{2}{3}x^2\) について，\(x\) の値が \(a\) から \(a+3\) まで増加するときの変化の割合が \(-3\) となりました。このとき，\(a\) の値を求めなさい。（5点）')
    h += yaru('変化の割合の公式に、はじめの x（a）とおわりの x（a＋3）を入れて、a の方程式を解く。')
    d = dougu('変化の割合（\\(y=px^2\\) のとき）', calc([(r'\text{変化の割合}=p\times(\text{はじめの}x+\text{おわりの}x)', 'この問題の p は \\(\\dfrac23\\)')], big=True)
              + p('<span class="r">注意</span>：問題の a は「はじめの x」。式の前の数（\\(\\dfrac23\\)）と区別するため、ここでは前の数を p と書く。'))
    f = first('公式に入れれば、a だけの式（1 次方程式）が 1 本できる。', '公式に \\(p=\\dfrac23\\)、はじめ a、おわり a＋3 を入れる。')
    s1_ = step(1, '公式に入れる', calc([
        (r'\dfrac23\times\{\hl{a}+(\hl{a+3})\}=-3', ''),
        (r'\dfrac23\times(2a+3)=-3', 'a＋a＝2a'),
    ], big=True))
    s2_ = step(2, '分数をなくす', calc([
        (r'2\times(2a+3)=-9', '両方に 3 をかける（−3×3＝−9）'),
        (r'4a+6=-9', '2 を ( ) の 2 つにかける'),
    ], big=True))
    s3_ = step(3, 'a を出す', calc([
        (r'4a=-9-6=-15', '6 を右へ（＋→−）'),
        (r'a=\hl{-\dfrac{15}{4}}', '4 でわる'),
    ], big=True))
    k = kotae(m(r'a=-\dfrac{15}{4}'), [r'\(a=-\dfrac{15}{4}\)'])
    x = machigai([('前の数を 2 にする', '前の数は \\(\\dfrac23\\)'),
                  (r'右の −3 に 3 をかけわすれる', '両方に 3 → −9')])
    return problem([h, d, f, s1_, s2_, s3_, k, x])


def s7(no='⑺'):
    h = head('大問1 ' + no, '円の中の角度（中心角を使う）')
    h += mondai('右の図のように，円Oの周上に4点A，B，C，Dがあります。∠BAD＝74°，∠BOC＝82°のとき，∠CBD の大きさ \\(x\\) を求めなさい。（5点）', Z.figs7(0), 66)
    h += yaru('わかった角に<b>①②③</b>と番号をつけて図に書きこみ、x にたどりつく。')
    d = Z.ENSHU
    f = first('74° も x も円周上の角。円周角どうしは、いったん「中心の角（中心角）」にすると、ひき算でつなげられる。', '74° の円周角を、中心角 ∠BOD にする。')
    s1_ = step(1, '① 中心角 ∠BOD（74° の 2 倍）', calc([(r'\angle BOD=74^\circ\times2=\hl{148^\circ}', 'A の角と O の角は、同じ弧 BD の上')], big=True) + bigfig(Z.figs7(1), 105))
    s2_ = step(2, '② 中心角 ∠COD（ひき算）', calc([(r'\angle COD=148^\circ-82^\circ=\hl{66^\circ}', '① から ∠BOC をひく')], big=True) + bigfig(Z.figs7(2), 105))
    s3_ = step(3, '③ x は②の半分', calc([(r'x=66^\circ\div2=\hl{33^\circ}', 'B の角と O の角は、同じ弧 CD の上')], big=True) + bigfig(Z.figs7(3), 105))
    k = kotae('33°', ['33°'])
    x = machigai([('82°÷2＝41° を x とする', 'x は弧 CD の上の角。弧 BC ではない'),
                  ('148°−82°＝66° を答える', '66° は中心角。円周角はその半分')])
    return problem([h, d, f, s1_, s2_, s3_, k, x])


def s8(no='⑻'):
    cards = ['H1', 'H2', 'H3', 'H4', 'D1', 'D2', 'C1']
    tr, same, diff = Z.tree(cards)
    tot = same + diff
    h = head('大問1 ' + no, '確率（カードを 2 枚同時に取り出す）')
    h += mondai('ハート（♥）4枚，ダイヤ（♦）2枚，クラブ（♣）1枚の合計7枚のカードがあります。この7枚のカードを箱に入れて，そこから同時に2枚を取り出すとき，2枚が異なるマークのカードである確率を求めなさい。ただし，箱の中は見えず，どのカードの取り出し方も同様に確からしいものとします。（5点）')
    h += yaru('2 枚の組み合わせを<b>全部書き出して</b>、マークがちがう組を数える。')
    d = dougu('確率の出し方', calc([(r'\text{確率}=\dfrac{\text{あてはまる取り出し方}}{\text{全部の取り出し方}}', '')], big=True)
              + p('同じ ♥ でも別のカード → 番号で区別（♥1〜♥4）。「同時に 2 枚」は順番なし → 同じ組は 1 回だけ数える。'))
    f = first('番号をつけないと、全部の数がまちがう。', '7 枚のカードに名前をつける。')
    s1_ = step(1, 'カードに名前をつける', '<p style="font-size:16pt">%s</p>' % Z.cards_line(cards))
    s2_ = step(2, '樹形図を全部かく（○＝ちがうマーク）', p('左の札より右にある札とだけ結ぶ。') + center(tr, 150))
    s3_ = step(3, '数える', calc([
        (r'\text{全部}=6+5+4+3+2+1=\hl{%d}' % tot, ''),
        (r'\text{○}=\hl{%d}\ \text{通り}' % diff, '×（同じマーク）は %d 通り' % same),
    ], big=True))
    s4_ = step(4, '確率を出して約分', calc([(r'\dfrac{%d}{%d}=\hl{\dfrac{%d}{%d}}' % (diff, tot, diff // 7, tot // 7), '上と下を 7 でわる')], big=True))
    k = kotae(m(r'\dfrac{%d}{%d}' % (diff // 7, tot // 7)), [r'\(\dfrac{%d}{%d}\)' % (diff // 7, tot // 7)])
    x = machigai([('約分しないで \\(\\dfrac{14}{21}\\) と答える', '7 で約分 → \\(\\dfrac23\\)'),
                  ('順番もつけて 42 通りと数える', '同時に取り出す → 21 通り')])
    return problem([h, d, f, s1_, s2_, s3_, s4_, k, x])


def s9(no='⑼'):
    h = head('大問1 ' + no, '立方体を切った立体の体積')
    h += mondai('右の図のような，1辺の長さが6cmの立方体ABCD−EFGHがあり，辺AB，BC上にそれぞれ中点M，Nをとります。4点M，N，G，Eを通る平面でこの立方体を切ったとき，頂点Bを含む立体の体積を求めなさい。（5点）', Z.figs9(0), 48)
    h += yaru('B をふくむ立体は、三角すいの先を切った形。<b>大きい三角すい − 小さい三角すい</b> で求める。')
    d = dougu('三角すいの体積', calc([(r'\text{体積}=\text{底面積}\times\text{高さ}\times\dfrac13', '')], big=True)
              + p('先が切れた形の体積は、<b>切る前の大きいすい</b>から<b>切り取った小さいすい</b>をひく。'))
    f = first('この形には、すいの公式がそのままでは使えない。辺をのばして先をつけたすと、ふつうの三角すいになる。', '3 本の辺をのばして、1 点 P で交わらせる。')
    s1_ = step(1, 'B をふくむ立体の形', p('上の面 △MBN（直角の三角形、辺 3cm）、下の面 △EFG（直角の三角形、辺 6cm）。'), Z.figs9(1), 56)
    s2_ = step(2, '辺をのばして P をつくる', p('EM、GN、FB を上へのばすと、1 点 P で交わる。'), R.fig9x('ext'), 56)
    s3_ = step(3, '横から見て PB を出す', calc([
        (r'BM:FE=3:6=1:2', '小さい三角形と大きい三角形（同じ形）'),
        (r'PB:PF=1:2', '同じ比'),
        (r'PB=\hl{6},\ PF=\hl{12}', 'PB は PF の半分 → BF（6）と同じ'),
    ]), Z.figs9b(), 52)
    s4_ = step(4, '大きい三角すい P−EFG', calc([
        (r'\text{底面積}=\dfrac{6\times6}{2}=18', ''),
        (r'18\times12\times\dfrac13=\hl{72}', '高さ PF＝12'),
    ]), R.fig9x('big'), 56)
    s5_ = step(5, '小さい三角すい P−MBN', calc([
        (r'\text{底面積}=\dfrac{3\times3}{2}=\dfrac92', ''),
        (r'\dfrac92\times6\times\dfrac13=\hl{9}', '高さ PB＝6'),
    ]), R.fig9x('small'), 56)
    s6_ = step(6, '大 − 小', calc([(r'72-9=\hl{63}\ (\text{cm}^3)', '')], big=True) + bigfig(R.fig9minus(), 120))
    k = kotae(m(r'63\ \text{cm}^3'), [r'\(63\ \text{cm}^3\)'])
    x = machigai([('（上の面＋下の面）÷2×高さ で計算', '台形の公式は立体には使えない'),
                  ('小さいすいの高さを 12 にする', '小さいほうは PB＝6')])
    return problem([h, d, f, s1_, s2_, s3_, s4_, s5_, s6_, k, x])


def s21(no='⑴'):
    h = daimon('大問2　作図と証明') + head('大問2 ' + no, '作図（平行四辺形を半分にする垂直な線）')
    h += mondai('下の図の平行四辺形ABCDの面積を2等分する直線のうち，辺BCに垂直な直線をコンパスと定規を使って作図しなさい。ただし，作図するためにかいた線は，消さないでおきなさい。（6点）', D2.fig_s21(0), 62)
    h += yaru('平行四辺形のまん中の点 O を通って、BC に<b>直角</b>な線をかく。')
    d = dougu('2 つのきまり', p('<b>A</b>　平行四辺形の<b>対角線の交点 O</b> を通る直線は、どんな向きでも面積を半分にする。')
              + p('<b>B</b>　点 O から直線 BC に直角な線（垂線）：O を中心に円 → BC との 2 つの交点から同じ半径の弧 → 交点と O を結ぶ。'))
    f = first('「面積を半分」と「BC に直角」の 2 つを同時に満たすには、O を通る垂線をかけばよい。', '対角線をひいて O を見つける。')
    s1_ = step(1, '対角線をひいて O をとる', p('定規で AC と BD をひく。交わった点が O。'), D2.fig_s21(1), 72)
    s2_ = step(2, 'O を中心に円をかく', p('BC と 2 か所で交わる大きさで円（弧）をかく。交点を X、Y とする。'), D2.fig_s21(2), 72)
    s3_ = step(3, 'X と Y から同じ半径で弧をかく', p('コンパスの開きを変えずに、X と Y を中心に BC の下で弧をかく。'), D2.fig_s21(3), 72)
    s4_ = step(4, 'O と弧の交点を結ぶ（答え）', p('O と、ステップ 3 の交点を通る直線をひく。'), D2.fig_s21(4), 72)
    k = kotae('対角線の交点 O を通り、BC に垂直な直線', ['対角線 AC・BD、O を中心にした弧、X・Y を中心にした弧、答えの直線をかく', '作図の線は消さない'])
    x = machigai([('BC の垂直二等分線をかく', 'それでは O を通らない → 面積が半分にならない')])
    return problem([h, d, f, s1_, s2_, s3_, s4_, k, x])


def s22(no='⑵'):
    h = head('大問2 ' + no, '証明（三角形の相似）')
    h += mondai('下の図のような，AB＝AC である二等辺三角形ABCがあり，辺BC上に，BD＝CE となる2点D，Eをとります。辺AC上に，∠ABC＝∠ADF となる点Fをとるとき，△ABE と △ADF は相似であることを証明しなさい。（7点）', D2.fig_iso2(0), 58)
    h += yaru('△ABE と △ADF が<b>同じ形（相似）</b>であることを、テンプレで書く。<b>角が 2 組</b>等しいことを示せばよい。')
    d = Z.NITON + dougu('三角形の相似条件（いちばんよく使う）', p('<b class="r">2 組の角</b>がそれぞれ等しい → 相似（∽）'))
    f = first('角の 1 組は問題に書いてある（∠ABE＝∠ADF）。もう 1 組の角を作るために、合同な三角形 △ABD と △ACE を使う。', '2 つの三角形を色で見つけ、向きをそろえる。')
    s1_ = step(1, '2 つの三角形を見つける', p('<span class="o">黄：△ABE</span>　と　<span class="b">青：△ADF</span>'), D2.fig_iso2(1), 62)
    s2_ = step(2, '1 組目の角（問題に書いてある）', p('<b class="o">●</b> ∠ABE＝∠ADF（仮定）'))
    s3_ = step(3, '2 組目の角を作る（合同を使う）', tbl(['ステップ', 'わかること', '理由'], [
        ['ア', 'AB＝AC、BD＝CE', '仮定'], ['イ', '∠ABD＝∠ACE', '二等辺三角形の底角'],
        ['ウ', '△ABD≡△ACE', '2組の辺とその間の角'], ['エ', '∠BAD＝∠CAE', '合同な図形の対応する角'],
        ['オ', '∠BAE＝∠DAF', 'エの角に、同じ ∠DAE をたした']], 12))
    pf = ('<div class="pf">△ABE と △ADF において<br>'
          '∠ABE＝∠ADF　<span class="rs">（仮定）</span>　…<span class="no">①</span><br>'
          '△ABD と △ACE において，AB＝AC，BD＝CE　<span class="rs">（仮定）</span>，'
          '∠ABD＝∠ACE　<span class="rs">（二等辺三角形の底角は等しい）</span><br>'
          'よって　△ABD≡△ACE　<span class="rs">（2組の辺とその間の角がそれぞれ等しい）</span><br>'
          'したがって　∠BAD＝∠CAE　…<span class="no">②</span><br>'
          '∠BAE＝∠BAD＋∠DAE，∠DAF＝∠CAE＋∠DAE と②より　∠BAE＝∠DAF　…<span class="no">③</span><br>'
          '①，③より<span class="rs">（2組の角がそれぞれ等しい）</span>　△ABE∽△ADF</div>')
    s4_ = step(4, 'テンプレに入れて書く', pf + p('<span class="g">青い字＝理由。途中まででも、①と②が書ければ部分点。</span>'))
    k = kotae('上の「テンプレに入れて書く」のとおり', ['最後の行は「△ABE∽△ADF」（≡ ではなく ∽）'])
    x = machigai([('∠BAE＝∠DAF を「図を見ればわかる」とする', '合同を使って理由を書く'),
                  ('最後を ≡（合同）と書く', '形が同じで大きさがちがう → ∽（相似）')])
    return problem([h, d, f, s1_, s2_, s3_, s4_, k, x])


def s43(no='⑶'):
    h = head('大問4 ' + no, '9 番目の点数として考えられる数')
    h += mondai('図1の英語（最小値14，第1四分位数22，中央値30，第3四分位数34，最大値46）について，得点を小さい方から順に並べると，6番目の値が30となりました。このとき，小さい方から9番目の得点としてとりうる値をすべて求めなさい。（6点）', D.boxfig(True, None, '英語'), 70)
    h += yaru('12 人を小さい順に並べた<b>席</b>を考えて、9 番目の席に入れる数を全部さがす。')
    d = dougu('12 個のデータの四分位数', p('中央値＝<b>6 番目と 7 番目</b>の平均、第3四分位数＝<b>9 番目と 10 番目</b>の平均。') + p('小さい順なので、うしろの番目は前の番目と<b>同じか大きい</b>。'))
    f = first('9 番目と 10 番目の平均が 34。だから 9 番目が決まると 10 番目も決まる。あとは「小さい順」の決まりで、ありえるかどうか調べればよい。', '7 番目を出す。')
    s1_ = step(1, '7 番目を出す', calc([(r'\dfrac{30+(7\text{番目})}{2}=30', '中央値 30'), (r'7\text{番目}=\hl{30}', '')])
               + '<div style="width:150mm;margin:1mm auto 0">%s</div>' % D.qfig([14, '', '', '', '', 30, 30, '', '?', '', '', 46], box=False, hl=[6, 7, 9, 10]))
    s2_ = step(2, '9 番目と 10 番目の合計', calc([(r'(9\text{番目})+(10\text{番目})=34\times2=\hl{68}', '')], big=True))
    rows = []
    for v in range(29, 36):
        w = 68 - v
        ok = 30 <= v <= w
        why_ = '7 番目（30）より小さい' if v < 30 else ('10 番目（%d）より大きくなる' % w if v > w else '○')
        rows.append(['<b>%d</b>' % v, str(w), '<b class="r">○</b>' if ok else '<span style="color:#999">×</span>', why_])
    s3_ = step(3, '9 番目に入れてみる（表）', tbl(['9 番目', '10 番目（68−9番目）', 'ありえる？', 'わけ'], rows, 12.5, hl=[1, 2, 3, 4, 5]))
    k = kotae('30，31，32，33，34', ['30，31，32，33，34'])
    x = machigai([('34 をぬかす', '9 番目と 10 番目が両方 34 でもよい'),
                  ('30 をぬかす', '7・8・9 番目が全部 30 でもよい')])
    return problem([h, d, f, s1_, s2_, s3_, k, x])


def s51(no='⑴'):
    h = daimon('大問5　空間図形') + head('大問5 ' + no, '直方体の中の三角形の面積')
    h += mondai('図1のような，1辺の長さが3cmの正方形を底面とし，高さが12cmの直方体ABCD−EFGHがあります。対角線AGをひきます。頂点Eから対角線AGに垂線をひき，AGとの交点をMとするとき，△AEMの面積を求めなさい。（6点）', R.box5('M'), 32)
    h += yaru('立体の中の長方形 AEGC を<b>平らにかき出して</b>、△AEM の 2 つの辺 AM と EM を求める。')
    d = Z.SANHEI
    f = first('立体のままでは長さが見えない。△AEM は長方形 AEGC の中にあるので、その長方形だけを平面にかけば、三平方の定理が使える。', '長方形 AEGC をとり出す。')
    s1_ = step(1, '長方形 AEGC を平らにかく', R.row((30, R.box5('AEGC')), (12, svg(40, 40, text((20, 20), '→', 30, '#000', 'middle', 'bold'))), (48, R.aeg('rect'))))
    s2_ = step(2, '底の対角線 EG（真上から見る）', calc([
        (r'EG^2=3\times3+3\times3=18', '三平方の定理'),
        (r'EG=\sqrt{18}=\hl{3\sqrt2}', '18＝3×3×2'),
    ]) + R.row((30, R.box5('EFG')), (40, R.sq3())))
    s3_ = step(3, 'AG を求める', '<div class="sflex"><div class="stx">%s</div>%s</div>' % (calc([
        (r'AG^2=12\times12+(3\sqrt2)^2', '直角三角形 AEG'),
        (r'=144+18=162', '(3√2)²＝9×2＝18'),
        (r'AG=\sqrt{162}=\hl{9\sqrt2}', '右のはしご算：3 のペア 2 組'),
    ]), rladder(162, eq=False)) + R.row((56, R.aeg('AG'))))
    s4_ = step(4, '面積を 2 通りで表して EM を出す', R.row((56, R.aeg('area1')), (12, svg(40, 40, text((20, 20), '＝', 30, '#000', 'middle', 'bold'))), (56, R.aeg('area2'))) + calc([
        (r'\dfrac{3\sqrt2\times12}{2}=\dfrac{9\sqrt2\times EM}{2}', '同じ △AEG の面積'),
        (r'36\sqrt2=9\sqrt2\times EM', '両方を 2 倍'),
        (r'EM=\hl{4}', '36÷9＝4（√2 は消える）'),
    ]))
    s5_ = step(5, 'AM を出す', '<div class="sflex"><div class="stx">%s</div>%s</div>' % (calc([
        (r'AM^2=12\times12-4\times4=128', '直角三角形 AEM（斜辺 AE）'),
        (r'AM=\sqrt{128}=\hl{8\sqrt2}', '右のはしご算：2 のペア 3 組'),
    ]), rladder(128, eq=False)) + R.row((56, R.aeg('AM'))))
    s6_ = step(6, '△AEM の面積', calc([(r'\dfrac{8\sqrt2\times4}{2}=\hl{16\sqrt2}\ (\text{cm}^2)', '直角をはさむ 2 辺')], big=True) + R.row((26, R.box5('AEM')), (46, R.aeg('ans'))))
    k = kotae(m(r'16\sqrt2\ \text{cm}^2'), [r'\(16\sqrt2\ \text{cm}^2\)'])
    x = machigai([('EG＝3 にする', '正方形の対角線は 3√2'),
                  ('△AEG の面積を答える', '聞かれているのは △AEM')])
    return problem([h, d, f, s1_, s2_, s3_, s4_, s5_, s6_, k, x])


def s52(no='⑵'):
    h = head('大問5 ' + no, '回してできる円すいの体積')
    h += mondai('図3のように，対角線AGの中点をOとします。Oから辺BFに垂線をひき，BFとの交点をPとするとき，△OGPを対角線AGを軸として1回転させてできる立体の体積を求めなさい。（6点）', R.box5('OP'), 32)
    h += yaru('△OGP を回すと<b>円すい</b>になる。半径（OP）と高さ（OG）を出して体積を計算する。')
    d = dougu('円すいの体積', calc([(r'\text{体積}=\pi\times\text{半径}\times\text{半径}\times\text{高さ}\times\dfrac13', '')], big=True) + center(R.cone(), 95))
    f = first('回したときに、軸（AG）の上にある辺が「高さ」、軸から直角にのびる辺が「半径」になる。', 'O と P がある高さ 6cm の断面を見つける。')
    s1_ = step(1, '高さ 6cm の断面を見る', p('O も P も、ちょうど高さ 6cm。そこで水平に切ると、1 辺 3cm の正方形（黄色）。O は中心、P はかど。')
               + R.row((30, R.box5('sec')), (12, svg(40, 40, text((20, 20), '→', 30, '#000', 'middle', 'bold'))), (48, R.sec())))
    s2_ = step(2, '半径 OP', calc([(r'OP=3\sqrt2\times\dfrac12=\hl{\dfrac{3\sqrt2}{2}}', 'O は中心 → 対角線（3√2）の半分')], big=True))
    s3_ = step(3, '高さ OG', calc([(r'OG=9\sqrt2\times\dfrac12=\hl{\dfrac{9\sqrt2}{2}}', 'O は AG のまん中。AG＝9√2（⑴）')], big=True) + R.row((90, R.agline())))
    s4_ = step(4, '体積を計算する', calc([
        (r'\pi\times\dfrac{3\sqrt2}{2}\times\dfrac{3\sqrt2}{2}\times\dfrac{9\sqrt2}{2}\times\dfrac13', ''),
        (r'=\pi\times\dfrac{18}{4}\times\dfrac{9\sqrt2}{2}\times\dfrac13', '3√2×3√2＝9×2＝18'),
        (r'=\dfrac{18\times9\sqrt2}{4\times2\times3}\pi=\dfrac{162\sqrt2}{24}\pi', '上どうし、下どうし'),
        (r'=\hl{\dfrac{27\sqrt2}{4}\pi}\ (\text{cm}^3)', '6 で約分'),
    ]) + R.row((90, R.cone(True))))
    k = kotae(m(r'\dfrac{27\sqrt2}{4}\pi\ \text{cm}^3'), [r'\(\dfrac{27\sqrt2}{4}\pi\ \text{cm}^3\)'])
    x = machigai([(r'\(\dfrac13\) をかけわすれる', '円すいは ×\\(\\dfrac13\\)'),
                  ('半径と高さを逆にする', '軸（AG）の上の OG が高さ')])
    return problem([h, d, f, s1_, s2_, s3_, s4_, k, x])
