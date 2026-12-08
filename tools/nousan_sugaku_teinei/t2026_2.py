# -*- coding: utf-8 -*-
"""東京農業大学第三高校 2026年度 第2回 数学 とてもていねいな解説"""
from tl import *
from common import ladder_pair, pairs, fig_sanhei  # noqa
import n2026_2 as OLD


def TOP(st):
    return OLD.top(st).replace('viewBox="10 -10 170 130"', 'viewBox="0 -16 200 142"')

TITLE = '東京農業大学第三高校 2026年度 第2回 数学 とてもていねいな解説'
COVER = ''

CHO11 = [r'\frac13', r'-\frac13', r'\frac19', r'-\frac19', '3', '-3', '9', '-9']
CHO12 = [r'2\sqrt3', r'-2\sqrt3', r'2+\sqrt3', r'2-\sqrt3', r'6+2\sqrt3', r'6-2\sqrt3', '4', '6']
CHO13 = [r'\frac23ab', r'-\frac23ab', r'\frac38ab', r'-\frac38ab', r'\frac13ab', r'-\frac13ab', r'\frac12ab^2', r'-\frac12ab^2']
CHO14 = [r'\frac{a-44b}{12}', r'\frac{-a-34b}{12}', r'\frac{a-14b}{12}', r'\frac{a-34b}{12}', r'\frac{-a+34b}{12}', r'\frac{a+34b}{12}', r'\frac{a-46b}{12}', r'\frac{a-30b}{12}']
CHO15 = [r'12+10\sqrt3', r'12+8\sqrt3', '32', '36', r'12-10\sqrt3', r'12-8\sqrt3', '-4', '-8']

MINUS = dougu('マイナスの数と、累乗',
              tbl(['式', '意味', '答え'], [
                  [m('-3^2'), '3 を 2 回かけて、前に − をつける', m('-9')],
                  [m('(-3)^2'), '( ) ごと 2 回かける', m('+9')],
                  [m('(-3)^3'), '( ) ごと 3 回かける', m('-27')]])
              + p('<b>答えの符号</b>：かけ算・わり算だけの式は、マイナスの数を数える。<b class="r">偶数こ（2, 4, …）→ ＋</b>、<b class="b">奇数こ（1, 3, …）→ −</b>'))


# ====================== 大問1 ======================
def p11():
    h = daimon('大問1　計算') + head('大問1 (1)', '累乗のまじったかけ算・わり算')
    h += mondai(r'\(-3^{2}\times(-3)^{3}\div(-9)^{2}\) を計算せよ。', cho=CHO11)
    h += yaru('3 つの「累乗（小さい数字）」を先に計算してから、かけ算・わり算をする。')
    f = first(r'計算の順番は「累乗（2 乗・3 乗）」が先。とくに \(-3^2\) と \((-3)^3\) は形が似ていて、ここで間違える人が多い。',
              '×、÷ で区切って、3 つのかたまりに分ける。')
    s1 = step(1, '3 つのかたまりに分ける', calc([(r'\BA{-3^{2}}\ \times\ \BB{(-3)^{3}}\ \div\ \BC{(-9)^{2}}', '')], big=True))
    s2 = step(2, '<span class="b">青</span>　\\(-3^2\\)', calc([
        (r'-3^{2}=-(3\times3)', '2 乗するのは 3 だけ（( ) がない）'),
        (r'=\hl{-9}', '− は前に残る'),
    ]))
    s3 = step(3, '<span class="o">オレンジ</span>　\\((-3)^3\\)', calc([
        (r'(-3)^{3}=(-3)\times(-3)\times(-3)', '( ) ごと 3 回かける'),
        (r'=\hl{-27}', 'マイナスが 3 こ（奇数）→ −'),
    ]))
    s4 = step(4, '<span class="g"><b>緑</b></span>　\\((-9)^2\\)', calc([
        (r'(-9)^{2}=(-9)\times(-9)=\hl{81}', 'マイナスが 2 こ（偶数）→ ＋'),
    ]))
    s5 = step(5, '式にもどして、分数にする', calc([
        (r'\BA{-9}\times\BB{-27}\div\BC{81}', ''),
        (r'=+\dfrac{9\times27}{81}', 'マイナス 2 こ → ＋。÷81 は 81 を下へ'),
        (r'=\dfrac{9\times27}{9\times9}', '81＝9×9'),
        (r'=\dfrac{27}{9}=\hl{3}', '上下の 9 を消して、27 を 9 でわる'),
    ]))
    k = kotae(m('3'), CHO11, 4)
    x = machigai([(r'\(-3^2=+9\)', r'( ) がないので 3 だけ 2 乗 → \(-9\)'),
                  (r'\((-3)^3=-9\)（3 をかけた）', r'3 回かける → \(-27\)')])
    return problem([h, MINUS, f, s1, s2, s3, s4, s5, k, x])


def p12():
    h = head('大問1 (2)', '√ の計算（4 つのかたまり）')
    h += mondai(r'\(\sqrt{48}-\dfrac{6}{\sqrt{3}}+(1-\sqrt{3})^{2}+(\sqrt{3}+1)(\sqrt{3}-1)\) を計算せよ。', cho=CHO12)
    h += yaru(r'4 つのかたまりを、それぞれ「数」と「\(\square\sqrt3\)」にして、最後にまとめる。')
    f = first(r'このままでは √ の中の数がバラバラ（48 と 3）でまとめられない。かたまりごとに \(\sqrt3\) の形にそろえる。', '＋ と − で区切って、4 つのかたまりに分ける。')
    s1 = step(1, '4 つのかたまりに分ける', calc([(r'\BA{\sqrt{48}}-\BB{\dfrac{6}{\sqrt3}}+\BC{(1-\sqrt3)^{2}}+\BD{(\sqrt3+1)(\sqrt3-1)}', '')], big=True))
    s2 = step(2, '<span class="b">青</span>　\\(\\sqrt{48}\\)', row(ladder_pair(48, [2, 2, 2, 2]), calc([
        (r'48=2\times2\times2\times2\times3', ''),
        (r'\sqrt{48}=2\times2\times\sqrt3', 'きまり B：2 のペアが 2 つ → 2 と 2 が外へ'),
        (r'=\hl{4\sqrt3}', ''),
    ])))
    s3 = step(3, '<span class="o">オレンジ</span>　\\(\\dfrac{6}{\\sqrt3}\\)', calc([
        (r'\dfrac{6}{\sqrt3}=\dfrac{6\times\hl{\sqrt3}}{\sqrt3\times\hl{\sqrt3}}', 'きまり C'),
        (r'=\dfrac{6\sqrt3}{3}=\hl{2\sqrt3}', '√3×√3＝3、6 を 3 でわる'),
    ]))
    s4 = step(4, '<span class="g"><b>緑</b></span>　\\((1-\\sqrt3)^2\\) をかけ算の表で', row(
        tbl_mul(['1', r'-\sqrt3'], ['1', r'-\sqrt3'], [['1', r'-\sqrt3'], [r'-\sqrt3', '+3']]),
        calc([(r'1-\sqrt3-\sqrt3+3', '4 マスをたす'), (r'=\hl{4-2\sqrt3}', '1＋3＝4')])))
    s5 = step(5, '<span style="color:#6a1b9a"><b>紫</b></span>　\\((\\sqrt3+1)(\\sqrt3-1)\\) をかけ算の表で', row(
        tbl_mul([r'\sqrt3', '+1'], [r'\sqrt3', '-1'], [['3', r'-\sqrt3'], [r'+\sqrt3', '-1']]),
        calc([(r'3-\sqrt3+\sqrt3-1', '4 マスをたす'), (r'=\hl{2}', '−√3 と ＋√3 は消える')])))
    s6 = step(6, '式にもどして、まとめる', calc([
        (r'\BA{4\sqrt3}-\BB{2\sqrt3}+\BC{4-2\sqrt3}+\BD{2}', ''),
        (r'=\bc{4+2}\ \oc{+4\sqrt3-2\sqrt3-2\sqrt3}', '<span class="b">数</span> と <span class="o">√3</span> に分ける'),
        (r'=6+\hl{0\sqrt3}', '√3 の数：4−2−2＝0'),
        (r'=\hl{6}', '√3 は 0 こ → 消える'),
    ]))
    k = kotae(m('6'), CHO12, 7)
    x = machigai([(r'\(\sqrt{48}=2\sqrt{12}\) で止める', '2 のペアがなくなるまで分ける → \\(4\\sqrt3\\)'),
                  (r'\((\sqrt3+1)(\sqrt3-1)=3+1\)', '表の 4 マスを全部 → 3−1＝2')])
    return problem([h, d_sqrt(), f, s1, s2, s3, s4, s5, s6, k, x])


def p13():
    h = head('大問1 (3)', '累乗のまじった文字の式')
    h += mondai(r'\(\left(\dfrac{ab^{2}}{2}\right)^{3}\times\left(-\dfrac{3}{2ab}\right)^{2}\div\left(-\dfrac{3}{4}b\right)^{3}\) を計算せよ。', cho=CHO13)
    h += yaru('3 つの ( ) の累乗を計算して、<b>1 本の分数</b>にまとめ、上と下で同じものを消す。')
    d = dougu('4 つのきまり',
              p(r'<b>A</b>　3 乗は 3 回かける：\(\left(\dfrac{ab^2}{2}\right)^3=\dfrac{ab^2}{2}\times\dfrac{ab^2}{2}\times\dfrac{ab^2}{2}\)')
              + p('<b>B</b>　答えの符号は、マイナスの数で決まる（偶数こ → ＋、奇数こ → −）')
              + p(r'<b>C</b>　<span class="r">÷ は、うしろを上下ひっくり返して ×</span>')
              + p(r'<b>D</b>　文字は、上（分子）と下（分母）に何こずつあるか数えて、同じ数だけ消す'))
    f = first('累乗が 3 つもあるので、いっぺんにやると必ずまちがえる。1 つずつ計算してから、最後にまとめる。', '3 つのかたまりを、1 つずつ計算する。')
    s1 = step(1, '<span class="b">青</span>　\\(\\left(\\dfrac{ab^2}{2}\\right)^3\\)', calc([
        (r'\dfrac{ab^2\times ab^2\times ab^2}{2\times2\times2}', '3 回かける'),
        (r'=\hl{\dfrac{a^3b^6}{8}}', 'a が 3 こ、b が 2×3＝6 こ'),
    ]))
    s2 = step(2, '<span class="o">オレンジ</span>　\\(\\left(-\\dfrac{3}{2ab}\\right)^2\\)', calc([
        (r'\left(-\dfrac{3}{2ab}\right)\times\left(-\dfrac{3}{2ab}\right)=\hl{+\dfrac{9}{4a^2b^2}}', 'マイナス 2 こ → ＋'),
    ]))
    s3 = step(3, '<span class="g"><b>緑</b></span>　\\(\\left(-\\dfrac34b\\right)^3\\)', calc([
        (r'\left(-\dfrac{3b}{4}\right)\times\left(-\dfrac{3b}{4}\right)\times\left(-\dfrac{3b}{4}\right)=\hl{-\dfrac{27b^3}{64}}', 'マイナス 3 こ → −'),
    ]))
    s4 = step(4, '符号を決めて、1 本の分数にする', calc([
        (r'\dfrac{a^3b^6}{8}\times\dfrac{9}{4a^2b^2}\div\left(-\dfrac{27b^3}{64}\right)', 'マイナスは緑の 1 こだけ → 答えは −'),
        (r'=-\dfrac{a^3b^6}{8}\times\dfrac{9}{4a^2b^2}\hl{\times\dfrac{64}{27b^3}}', '÷ のうしろをひっくり返す'),
        (r'=-\dfrac{9\times64\times a^3b^6}{8\times4\times27\times a^2b^2\times b^3}', '上は上へ、下は下へ'),
    ]))
    s5 = step(5, '数を約分する', calc([
        (r'\dfrac{9\times64}{8\times4\times27}=\dfrac{9\times64}{32\times27}', '8×4＝32'),
        (r'=\dfrac{9\times\hl{2}}{\hl{1}\times27}', '64 と 32 を 32 でわる'),
        (r'=\dfrac{18}{27}=\hl{\dfrac{2}{3}}', '18 と 27 を 9 でわる'),
    ]))
    s6 = step(6, '文字を数えて約分する',
              tbl(['文字', '上（分子）', '下（分母）', '残り'], [
                  ['a', '3 こ（a³）', '2 こ（a²）', '<b class="r">上に 1 こ → a</b>'],
                  ['b', '6 こ（b⁶）', '2＋3＝5 こ（b²×b³）', '<b class="r">上に 1 こ → b</b>']], 13)
              + calc([(r'-\dfrac{2}{3}\times ab=\hl{-\dfrac{2}{3}ab}', '数と文字を合わせる')]))
    k = kotae(m(r'-\dfrac{2}{3}ab'), CHO13, 1)
    x = machigai([(r'\(\left(-\dfrac34b\right)^3\) の − を落とす', '3 回（奇数）かけるので − が残る'),
                  (r'\((b^2)^3=b^5\)', r'b が 2 こを 3 回 → 2×3＝6 こ → \(b^6\)')])
    return problem([h, d, f, s1, s2, s3, s4, s5, s6, k, x])


def p14():
    h = head('大問1 (4)', '分数の式のひき算（分母が 3 つ）')
    h += mondai(r'\(\dfrac{3a-4b}{2}-\dfrac{2a+4b}{3}-\dfrac{3a-2b}{4}\) を計算せよ。', cho=CHO14)
    h += yaru('分母 2・3・4 を同じ数にそろえて、1 本の分数にまとめる。')
    d = dougu('3 つのきまり',
              p(r'<b>A</b>　分母をそろえる（通分）：分母に × した数を、<b>分子にも同じだけ ×</b> する')
              + p(r'<b>B</b>　分子が式のときは、( ) をつけてからかける：\(6\times(3a-4b)\)')
              + p(r'<b>C</b>　<span class="r">−( ) をはずすと、中の符号が全部反対</span>：\(-4(2a+4b)=-8a-16b\)'))
    f = first('分母がちがう分数は、そのままではたしたりひいたりできない。まず分母を同じ数にする。', '2 の段・3 の段・4 の段で、はじめて同じになる数をさがす。')
    s1 = step(1, '分母を 12 にそろえる', dan([2, 3, 4], 12) + p('3 つともに出てくる、いちばん小さい数は <b class="r">12</b>。') + calc([
        (r'\dfrac{3a-4b}{2}=\dfrac{\hl{6\times}(3a-4b)}{12}', '2 を 12 にするには ×6'),
        (r'\dfrac{2a+4b}{3}=\dfrac{\hl{4\times}(2a+4b)}{12}', '3 を 12 にするには ×4'),
        (r'\dfrac{3a-2b}{4}=\dfrac{\hl{3\times}(3a-2b)}{12}', '4 を 12 にするには ×3'),
    ]))
    s2 = step(2, '1 本の分数にする', calc([(r'=\dfrac{6(3a-4b)-4(2a+4b)-3(3a-2b)}{12}', '分母が同じ → 分子だけ計算する')]))
    s3 = step(3, '分子のかっこを 1 つずつはずす', calc([
        (r'\BA{6(3a-4b)}=18a-24b', '6×3a、6×(−4b)'),
        (r'\BB{-4(2a+4b)}=-8a\ \hl{-16b}', '(−4)×2a、(−4)×4b'),
        (r'\BC{-3(3a-2b)}=-9a\ \hl{+6b}', '(−3)×(−2b)＝＋6b（− × − ＝ ＋）'),
    ]))
    s4 = step(4, 'a と b を分けて数える', calc([
        (r'\dfrac{\bc{18a}\ \oc{-24b}\ \bc{-8a}\ \oc{-16b}\ \bc{-9a}\ \oc{+6b}}{12}', '<span class="b">a</span> と <span class="o">b</span> に色分け'),
        (r'\bc{a\ \text{の数}：18-8-9=1}', ''),
        (r'\oc{b\ \text{の数}：-24-16+6=-34}', ''),
        (r'=\hl{\dfrac{a-34b}{12}}', ''),
    ]))
    k = kotae(m(r'\dfrac{a-34b}{12}'), CHO14, 3)
    x = machigai([(r'\(-3(3a-2b)=-9a-6b\)', r'\((-3)\times(-2b)=+6b\)'),
                  (r'\(-4(2a+4b)=-8a+16b\)', '− をかけるのは両方 → −16b')])
    return problem([h, d, f, s1, s2, s3, s4, k, x])


def p15():
    h = head('大問1 (5)', '式の値（√ の数を入れる）')
    h += mondai(r'\(x=2+\sqrt{3}\)，\(y=2-\sqrt{3}\) のとき，\(x^{2}-2xy+y^{2}-5x-5y\) の値を求めよ。', cho=CHO15)
    h += yaru('x と y をそのまま入れると計算が大変。式の形を変えてから入れる。')
    d = dougu('式の形を変える 2 つの道具',
              p(r'<b>A</b>　\(x^2-2xy+y^2=(x-y)^2\)（乗法公式を逆に使う）')
              + p(r'<b>B</b>　\(-5x-5y=-5(x+y)\)（共通な −5 を前に出す）'))
    f = first(r'x＋y と x−y を計算すると、√3 や 2 が消えて<b>かんたんな数</b>になる。だから式を「x＋y」と「x−y」でできた形に変える。',
              'x＋y と x−y を先に計算する。')
    s1 = step(1, 'x＋y と x−y を計算する', calc([
        (r'x+y=(2+\sqrt3)+(2-\sqrt3)', ''),
        (r'=2+2+\sqrt3-\sqrt3=\hl{4}', '＋√3 と −√3 が消える'),
        (r'x-y=(2+\sqrt3)-(2-\sqrt3)', ''),
        (r'=2+\sqrt3-2+\sqrt3=\hl{2\sqrt3}', '−( ) で符号が反対。2 が消える'),
    ]))
    s2 = step(2, '式の形を変える', calc([
        (r'\BA{x^{2}-2xy+y^{2}}\ \BB{-5x-5y}', '2 つのかたまりに分ける'),
        (r'=\BA{(x-y)^{2}}\ \BB{-5(x+y)}', '道具 A と道具 B'),
    ]))
    s3 = step(3, '数を入れる', calc([
        (r'=(\hl{2\sqrt3})^{2}-5\times\hl{4}', 'x−y＝2√3、x＋y＝4'),
        (r'(2\sqrt3)^2=2\sqrt3\times2\sqrt3=2\times2\times3=12', '数どうし、√3 どうしをかける'),
        (r'=12-20=\hl{-8}', ''),
    ]))
    k = kotae(m('-8'), CHO15, 7)
    x = machigai([(r'\((2\sqrt3)^2=2\times3=6\)', '2 も 2 乗する → 4×3＝12'),
                  (r'\(x-y=(2+\sqrt3)-(2-\sqrt3)=2+\sqrt3-2-\sqrt3=0\)', '−( ) で −√3 は ＋√3 になる → 2√3')])
    return problem([h, d, f, s1, s2, s3, k, x])


# ====================== 大問2 ======================
def p21():
    h = daimon('大問2　小問集合') + head('大問2 (1)', '解から a と b を求める')
    h += mondai(r'2次方程式 \(2x^{2}+ax+b=0\) が \(-3\) と \(2\) を解にもつとき，定数 \(a\)，\(b\) の値を求めよ。')
    h += yaru('x に −3 と 2 を入れて a と b の式を 2 本作り、a と b を求める。')
    d = dougu('解の意味と連立方程式', p('<b>解</b>とは、x に入れると<b>式が 0 になる数</b>。だから解を x に入れた式は「＝0」が成り立つ。')
              + p('式が 2 本あるときは、<b>上の式から下の式をひく</b>と、同じ文字（＋b と ＋b）が消える。'))
    f = first('a と b の 2 つがわからないので、式が 2 本いる。解が 2 つ（−3 と 2）あるので、1 つずつ入れれば 2 本できる。', 'x＝−3 を入れて、1 本目の式を作る。')
    s1 = step(1, 'x＝−3 を入れる', calc([
        (r'2\times(\hl{-3})^{2}+a\times(\hl{-3})+b=0', ''),
        (r'2\times9-3a+b=0', '(−3)×(−3)＝9'),
        (r'18-3a+b=0', ''),
        (r'-3a+b=-18\ \cdots①', '18 を右へ（−18）'),
    ]))
    s2 = step(2, 'x＝2 を入れる', calc([
        (r'2\times\hl{2}^{2}+a\times\hl{2}+b=0', ''),
        (r'8+2a+b=0', '2×4＝8'),
        (r'2a+b=-8\ \cdots②', '8 を右へ（−8）'),
    ]))
    s3 = step(3, '① から ② をひいて b を消す', tbl(['', 'a の部分', 'b の部分', '＝', '右の数'], [
        ['①', '−3a', '＋b', '＝', '−18'], ['②', '2a', '＋b', '＝', '−8'],
        ['①−②', '−3a−2a＝<b class="r">−5a</b>', 'b−b＝<b class="r">0</b>', '＝', '−18−(−8)＝<b class="r">−10</b>']], 13)
              + calc([(r'-5a=-10', ''), (r'a=\dfrac{-10}{-5}=\hl{2}', 'マイナスどうしのわり算 → ＋')]))
    s4 = step(4, 'a＝2 を②に入れて b', calc([(r'2\times\hl{2}+b=-8', ''), (r'4+b=-8', ''), (r'b=-8-4=\hl{-12}', '4 を右へ')]))
    k = kotae(m(r'a=2,\ b=-12'), marks=[('⑥', '2'), ('⑦', '1'), ('⑧', '2')])
    x = machigai([('−18−(−8)＝−26', '−(−8) は ＋8 → −18＋8＝−10'), ('(−3)²＝−9', '(−3)×(−3)＝＋9')])
    return problem([h, d, f, s1, s2, s3, s4, k, x])


def p22():
    h = head('大問2 (2)', '正方形と長方形の面積')
    h += mondai('ある正方形の縦の長さを 1cm 長くし，横の長さを 2cm 短くした長方形を作ったところ，長方形の面積がもとの正方形の面積の半分になった。このとき，もとの正方形の 1 辺の長さを求めよ。')
    h += yaru('もとの正方形の 1 辺を x cm として、「長方形 ＝ 正方形の半分」の式を作ってとく。')
    d = dougu('解の公式', p(r'\(ax^2+bx+c=0\) が「かけて c、たして b」の組で ( )( ) にできないときは、この公式に a, b, c を入れる。')
              + calc([(r'x=\dfrac{-b\pm\sqrt{b\times b-4\times a\times c}}{2\times a}', '')], big=True))
    f = first('わからない長さ（1 辺）を x にすると、長方形のたて・よこも x を使って書ける。面積の関係を式にできる。', '図をかいて、長方形のたて・よこを x で書く。')
    s1 = step(1, '図で長さを書く', p('正方形：たて x、よこ x') + p('長方形：たて <b class="r">x＋1</b>、よこ <b class="o">x−2</b>'), OLD.fig_sq(), 72)
    s2 = step(2, '式を作る', calc([(r'(x+1)(x-2)=\dfrac{1}{2}\times x\times x', '長方形 ＝ 正方形の半分')]) + row(
        tbl_mul(['x', '+1'], ['x', '-2'], [['x^2', '-2x'], ['+x', '-2']]),
        calc([(r'x^2-2x+x-2=\dfrac12x^2', '4 マスをたす'), (r'x^2-x-2=\dfrac12x^2', '−2x＋x＝−x')])))
    s3 = step(3, '分数をなくして、右を 0 にする', calc([
        (r'2x^2-2x-4=x^2', '全部に 2 をかける'),
        (r'x^2-2x-4=0', 'x² を左へ（−x²）'),
    ]))
    s4 = step(4, '( )( ) にできるか → できない → 解の公式', row(pairs(-4, -2, [(1, -4), (-1, 4), (2, -2)]), p('たして −2 になる組がない → 解の公式を使う。<br>a＝<b class="r">1</b>、b＝<b class="r">−2</b>、c＝<b class="r">−4</b>')) + calc([
        (r'x=\dfrac{-(-2)\pm\sqrt{(-2)\times(-2)-4\times1\times(-4)}}{2\times1}', 'a, b, c を入れる'),
        (r'=\dfrac{2\pm\sqrt{4+16}}{2}=\dfrac{2\pm\sqrt{20}}{2}', ''),
        (r'=\dfrac{2\pm2\sqrt5}{2}', '√20＝√(2×2×5)＝2√5'),
        (r'=\hl{1\pm\sqrt5}', '上の 2 つの数を両方 2 でわる'),
    ]))
    s5 = step(5, '長さとして使える方を選ぶ', tbl(['x', 'およその大きさ', 'よこ x−2', '使える？'], [
        [m(r'1+\sqrt5'), '1＋2.23…＝3.23…', '1.23…（＋）', '<b class="r">○</b>'],
        [m(r'1-\sqrt5'), '1−2.23…＝−1.23…', 'マイナス', '×（長さがマイナス）']], 13))
    k = kotae(m(r'1+\sqrt5') + ' cm', marks=[('⑨', '1'), ('⑩', '5')])
    x = machigai([(r'\(1\pm\sqrt5\) と 2 つ答える', '長さはプラスだけ → \\(1+\\sqrt5\\)'),
                  ('半分を忘れて (x＋1)(x−2)＝x² にする', '「半分」→ \\(\\dfrac12\\) をかける')])
    return problem([h, d, f, s1, s2, s3, s4, s5, k, x])


def tab35(op):
    h = '<table class="t2" style="font-size:12.5pt"><tr><th>A ＼ C</th><th>6</th><th>7</th><th>8</th></tr>'
    cnt = 0
    for a in range(1, 6):
        h += '<tr><th>%d</th>' % a
        for c in (6, 7, 8):
            v = a + c if op == '+' else a * c
            if v % 6 == 0:
                cnt += 1
                h += '<td><span style="display:inline-block;border:2.2px solid #c00000;border-radius:50%%;min-width:1.9em;color:#c00000;font-weight:bold">%d</span></td>' % v
            else:
                h += '<td style="color:#666">%d</td>' % v
        h += '</tr>'
    return h + '</table>', cnt


def p23():
    h = head('大問2 (3)', 'カードで式を作る確率')
    h += mondai('袋 A には 1 から 5 までの自然数，袋 B には加法と乗法，袋 C には 6 から 8 までの自然数が 1 つずつ書かれたカードが 1 枚ずつ入っている。3 つの袋から 1 枚ずつカードを取り出し，左から袋 A，袋 B，袋 C の順にカードを並べて式を作る。このとき，計算結果が 6 の倍数になる確率を求めよ。')
    h += yaru('「A ＋ C」と「A × C」の式を全部書き出して、答えが 6 の倍数になるものを数える。')
    d = dougu('確率と 6 の倍数', calc([(r'\text{確率}=\dfrac{\text{あてはまる数}}{\text{全部の数}}', '')], big=True)
              + p('6 の倍数：<b>6, 12, 18, 24, 30, 36, 42, 48</b>（6 の段の答え）')
              + p('全部の数：A は 5 通り、B は 2 通り（＋か×）、C は 3 通り → 5×2×3＝<b>30 通り</b>'))
    f = first('B が「＋」か「×」かで計算がまったくちがう。2 つの表に分けると、もれなく数えられる。', 'B が「＋」のときの表を作る。')
    t1, c1 = tab35('+')
    t2, c2 = tab35('*')
    s1 = step(1, 'B が「＋」のとき（A＋C）', row(t1, p('6 の倍数（赤○）は 12 の <b class="r">%d 通り</b>。<br>4＋8＝12、5＋7＝12' % c1)))
    s2 = step(2, 'B が「×」のとき（A×C）', row(t2, p('6 の倍数（赤○）は <b class="r">%d 通り</b>。<br>C が 6 なら全部 6 の倍数。3×8＝24 も見落とさない。' % c2)))
    s3 = step(3, '確率を出す', calc([
        (r'\text{あてはまる}=%d+%d=%d\ \text{通り}' % (c1, c2, c1 + c2), '＋の表と×の表をたす'),
        (r'\dfrac{8}{30}=\hl{\dfrac{4}{15}}', '8 と 30 を 2 でわる'),
    ]))
    k = kotae(m(r'\dfrac{4}{15}'), marks=[('⑪', '1'), ('⑫', '5'), ('⑬', '4')])
    x = machigai([('3×8＝24 を見落とす', 'C が 6 でなくても、かけ算で 6 の倍数になることがある'),
                  ('全部を 5×3＝15 通りにする', 'B（＋か×）の 2 通りもかける → 30 通り')])
    return problem([h, d, f, s1, s2, s3, k, x])


def p24():
    h = head('大問2 (4)', '内接円と影の部分の面積')
    h += mondai('右の図のように，△ABC に内接する円の中心を O，この円と辺 BC との接点を D とする。OD＝1，CD＝\\(\\sqrt3\\) のとき，辺 AC，辺 BC と円 O で囲まれた影のついた部分の面積を求めよ。', OLD.f24(0), 70)
    h += yaru('影の部分を「三角形 2 つ − おうぎ形」の<b>ひき算</b>で求める。')
    d = dougu('3 つの道具',
              row(p('<b>A　1：2：√3 の三角形</b>') + p('直角三角形で辺が 1 と √3 なら、斜辺は 2。角は 30°・60°・90°。') + center(OLD.fig_3060(), 34),
                  p('<b>B　接線と半径は直角</b>') + p('円に接する辺と、接点を通る半径は 90° で交わる。')
                  + p(r'<b>C　おうぎ形</b>') + p(r'円 × \(\dfrac{\text{中心角}}{360}\)'), gap=4))
    f = first('影の部分は曲がった線があるので直接は出せない。O と C を結ぶと、まっすぐな三角形とおうぎ形に分けられる。', 'O と C を線で結び、三角形 OCD を見る。')
    s1 = step(1, '△OCD は 1：2：√3 の三角形', calc([
        (r'OC\times OC=1\times1+\sqrt3\times\sqrt3', '三平方の定理（∠ODC＝90°、道具 B）'),
        (r'=1+3=4\ \to\ OC=\hl{2}', '2×2＝4'),
    ]) + p('辺が 1、√3、2 → 道具 A の三角形。√3 の向かいの角 → <b class="r">∠COD＝60°</b>'), OLD.f24(1), 60)
    s2 = step(2, 'AC 側にも同じ三角形がある', p('円と AC の接点を E とする。△OCE も OE＝1（半径）、OC＝2、直角 → △OCD と<b>同じ形・同じ大きさ</b>。')
              + calc([(r'\angle COE=60^\circ', ''), (r'\angle DOE=60^\circ+60^\circ=\hl{120^\circ}', '')]), OLD.f24(2), 60)
    s3 = step(3, '三角形 2 つ − おうぎ形', calc([
        (r'\triangle OCD=\dfrac{\sqrt3\times1}{2}', '底辺 CD＝√3、高さ OD＝1'),
        (r'\triangle OCD+\triangle OCE=\dfrac{\sqrt3}{2}\times2=\hl{\sqrt3}', '同じ三角形が 2 つ'),
        (r'\text{おうぎ形}=\pi\times1\times1\times\dfrac{120}{360}=\hl{\dfrac13\pi}', '120° は 360° の 3 分の 1'),
        (r'\text{影}=\sqrt3-\dfrac13\pi', '三角形 2 つ − おうぎ形'),
    ]) + center(OLD.f24(3), 90))
    k = kotae(m(r'\sqrt3-\dfrac13\pi'), marks=[('⑭', '3'), ('⑮', '3'), ('⑯', '1')])
    x = machigai([('△OCD 1 つだけから、おうぎ形をひく', '影は AC 側にも広がっている → △OCE も入れる'),
                  ('おうぎ形の中心角を 60° にする', '∠DOE は 60°＋60°＝120°')])
    return problem([h, d, f, s1, s2, s3, k, x])


def p25():
    h = head('大問2 (5)', 'ヒストグラムの平均値と割合')
    h += mondai('右の図は，あるクラスの生徒 20 人について 1 か月間に読んだ本の冊数を調査した結果をヒストグラムに表したものである。<br>（ア）1 か月間に読んだ本の冊数の平均値を求めよ。<br>（イ）1 か月間に読んだ本の冊数が 5 冊以上であった生徒の人数は全体の何％か求めよ。', OLD.fig_hist(), 60)
    h += yaru('グラフの棒の高さ（人数）を読みとって、（ア）平均、（イ）割合を出す。')
    d = dougu('平均と割合', calc([(r'\text{平均}=\dfrac{\text{全員の合計}}{\text{人数}}', ''), (r'\text{割合（％）}=\dfrac{\text{その人数}}{\text{全体の人数}}\times100', '')]))
    f = first('グラフのままでは計算できない。まず棒の高さを読んで、表に書き直す。', 'ヒストグラムを表にする。')
    v = [1, 5, 4, 0, 3, 5, 2]
    tb = ('<table class="t2" style="font-size:12.5pt"><tr><th>冊数</th>%s<th>合計</th></tr><tr><th>人数</th>%s<td>20</td></tr>'
          '<tr><th>冊数×人数</th>%s<td class="y">62</td></tr></table>') % (
        ''.join('<td>%d</td>' % i for i in range(7)), ''.join('<td>%d</td>' % n for n in v), ''.join('<td>%d×%d<br>＝%d</td>' % (i, n, i * n) for i, n in enumerate(v)))
    s1 = step(1, '（ア）表にして、読んだ本の合計を出す', tb + calc([
        (r'0+5+8+0+12+25+12=62', '全員が読んだ本の合計'),
        (r'\text{平均}=\dfrac{62}{20}=\hl{3.1}\ \text{冊}', '62 を 20 でわる'),
    ]))
    s2 = step(2, '（イ）5 冊以上の人数', p('「5 冊以上」＝ 5 冊と 6 冊（赤い棒）。') + calc([(r'5+2=\hl{7}\ \text{人}', '')]), OLD.fig_hist(True), 60)
    s3 = step(3, '（イ）割合にする', calc([
        (r'\dfrac{7}{20}\times100=\dfrac{700}{20}=\hl{35}\ \%', ''),
    ]) + p(r'目で見ると：20 人で 100％ → 1 人は \(\dfrac{100}{20}=5\)％。7 人なら 7×5＝35％。'))
    k = kotae('（ア）' + m('3.1') + ' 冊　（イ）' + m('35') + ' ％', marks=[('⑰', '3'), ('⑱', '1'), ('⑲', '3'), ('⑳', '5')])
    x = machigai([('平均を、冊数 0〜6 の平均 3 にする', '人数の多い冊数ほど重く数える → 冊数×人数 の合計で'),
                  ('5 冊以上に 4 冊の人も入れる', '「以上」はその数をふくむ → 5 冊と 6 冊')])
    return problem([h, d, f, s1, s2, s3, k, x])


# ====================== 大問3 ======================
Q3 = '右の図のように，放物線 \\(y=ax^{2}\\) 上に 2 点 A\\((-2,\\ 1)\\)，B\\((4,\\ b)\\) がある。'


def p31():
    h = daimon('大問3　放物線と三角形') + head('大問3 (1)', 'a と b を求める')
    h += mondai(Q3 + '<br>(1) \\(a\\)，\\(b\\) の値を求めよ。', OLD.f3(0), 56)
    h += yaru('点 A の座標を式に入れて a を出し、次に x＝4 を入れて b を出す。')
    d = dougu('グラフの上の点', p(r'点がグラフの上にある → その点の x と y を式に入れると、<b>＝ が成り立つ</b>。') + p(r'例：A(−2, 1) → x に −2、y に 1 を入れる。'))
    f = first('a がわからないと b も出せない。A は x も y もわかっているので、a だけがわからない式が作れる。', 'A(−2, 1) を \\(y=ax^2\\) に入れる。')
    s1 = step(1, 'A を入れて a', calc([
        (r'\hl{1}=a\times(\hl{-2})\times(\hl{-2})', 'y に 1、x に −2'),
        (r'1=4a', '(−2)×(−2)＝4'),
        (r'a=\hl{\dfrac14}', '両方を 4 でわる'),
    ]), OLD.f3(1), 62)
    s2 = step(2, 'x＝4 を入れて b', calc([
        (r'b=\dfrac14\times4\times4', '\\(y=\\dfrac14x^2\\) に x＝4'),
        (r'=\dfrac{16}{4}=\hl{4}', ''),
    ]))
    k = kotae(m(r'a=\dfrac14,\ b=4'), marks=[('㉑', '4'), ('㉒', '1'), ('㉓', '4')])
    x = machigai([('(−2)²＝−4', '(−2)×(−2)＝＋4'), ('a＝4 とする', '1＝4a → a は 4 でわって \\(\\dfrac14\\)')])
    return problem([h, d, f, s1, s2, k, x])


def p32():
    h = head('大問3 (2)', '△OAB の面積')
    h += mondai('(2) △OAB の面積を求めよ。', OLD.f3(1), 52)
    h += yaru('△OAB を y 軸で 2 つの三角形に切って、面積をたす。')
    d = d_line() + d_menseki()
    f = first('△OAB はななめの三角形で、そのままでは底辺も高さも見えない。y 軸で切ると、y 軸の上の辺 OD を底辺にでき、高さは「横の長さ」になる。',
              '直線 AB が y 軸とぶつかる点 D をさがす（＝直線 AB の切片）。')
    s1 = step(1, '直線 AB の式', calc([
        (r'a=\dfrac{\text{上へ進む数}}{\text{右へ進む数}}=\dfrac{4-1}{4-(-2)}=\dfrac{3}{6}=\hl{\dfrac12}', 'A→B：右へ 6、上へ 3'),
        (r'y=\dfrac12x+b\ \text{に A}(-2,\ 1)\ \text{を入れる}', ''),
        (r'1=\dfrac12\times(-2)+b\ \to\ 1=-1+b', ''),
        (r'b=\hl{2}', '−1 を右へ（＋1）'),
    ]) + p('切片が 2 → 直線は y 軸と <b class="r">D(0, 2)</b> でぶつかる。'))
    s2 = step(2, 'y 軸で 2 つに切って、たす', calc([
        (r'\triangle OAD=\dfrac{2\times2}{2}=2', '底辺 OD＝2、高さ＝A までの横の長さ 2'),
        (r'\triangle OBD=\dfrac{2\times4}{2}=4', '高さ＝B までの横の長さ 4'),
        (r'2+4=\hl{6}', ''),
    ]), OLD.f3(2), 64)
    k = kotae(m('6'), marks=[('㉔', '6')])
    x = machigai([('高さを −2 として計算する', '高さは長さ → いつもプラスの 2'), ('OD を A の y 座標 1 にする', 'OD は直線の切片 2')])
    return problem([h, d, f, s1, s2, k, x])


def p33():
    h = head('大問3 (3)', '面積が 4/3 倍になる点 C'.replace('4/3', '\\(\\dfrac43\\)'))
    h += mondai('(3) x 軸上に点 C をとり，△ABC をつくる。△ABC の面積が △OAB の面積の \\(\\dfrac{4}{3}\\) 倍となるときの点 C の座標を求めよ。ただし，点 C の x 座標は正とする。')
    h += yaru('△ABC の面積が 8 になるように、x 軸の上の点 C(t, 0) の t をさがす。')
    d = d_menseki() + dougu('大きい三角形 − 小さい三角形', p('直線 AB が x 軸とぶつかる点を E とすると、△ABC ＝ △EBC − △EAC。2 つとも<b>底辺が EC</b>（x 軸の上）で、高さは B と A の y 座標。'))
    f = first('△ABC はななめで底辺が見えない。x 軸の上の点 E を使うと、底辺 EC が x 軸に乗った三角形 2 つのひき算になる。', '面積の目標と、点 E を出す。')
    s1 = step(1, '目標の面積と、点 E', calc([
        (r'6\times\dfrac43=\dfrac{24}{3}=\hl{8}', '△OAB＝6 の \\(\\dfrac43\\) 倍'),
        (r'0=\dfrac12x+2', '直線 AB の式に y＝0（x 軸の上）'),
        (r'x=\hl{-4}\ \to\ E(-4,\ 0)', '−2 を左へ、2 をかける'),
    ]), OLD.f3(3), 62)
    s2 = step(2, '△ABC を t で書く', calc([
        (r'EC=t-(-4)=t+4', 'x の差'),
        (r'\triangle EBC=\dfrac{(t+4)\times4}{2}', '高さ 4（B の y）'),
        (r'\triangle EAC=\dfrac{(t+4)\times1}{2}', '高さ 1（A の y）'),
        (r'\triangle ABC=\dfrac{(t+4)\times\hl{3}}{2}', '高さの差 4−1＝3'),
    ]))
    s3 = step(3, '「＝8」をとく', calc([
        (r'\dfrac{(t+4)\times3}{2}=8', ''),
        (r'(t+4)\times3=16', '両方に 2 をかける'),
        (r't+4=\dfrac{16}{3}', '両方を 3 でわる'),
        (r't=\dfrac{16}{3}-\dfrac{12}{3}=\hl{\dfrac43}', '4＝\\(\\dfrac{12}{3}\\)'),
    ]))
    k = kotae(m(r'C\left(\dfrac43,\ 0\right)'), marks=[('㉕', '3'), ('㉖', '4')])
    x = machigai([('面積の目標を 6 のままにする', '\\(\\dfrac43\\) 倍 → 8'), ('EC を t だけにする', 'E は −4 → EC＝t＋4')])
    return problem([h, d, f, s1, s2, s3, k, x])


# ====================== 大問4 ======================
Q4 = '右の図のように，AB＝AD＝4cm，AE＝6cm の直方体があり，点 P は線分 AC の中点である。また，辺 CG 上に ∠EPQ＝90° となるように点 Q をとる。'


def p41():
    h = daimon('大問4　直方体と三角すい') + head('大問4 (1)', '線分 CP の長さ')
    h += mondai(Q4 + '<br>(1) 線分 CP の長さを求めよ。', OLD.cube(0), 40)
    h += yaru('上の面（正方形 ABCD）だけをぬき出して、対角線 AC の半分 CP を出す。')
    d = d_sanhei(fig_sanhei())
    f = first('立体のままでは長さが見にくい。CP は上の面の中にあるので、その面だけをぬき出すと、ふつうの平面の問題になる。', '上の面 ABCD をぬき出す。')
    s1 = step(1, '上の面をぬき出す', p('青い線 AC は、上の面（1 辺 4 の正方形）の対角線。P はそのまん中。'), OLD.cube(1), 40)
    s2 = step(2, '三平方の定理で AC', calc([
        (r'AC\times AC=4\times4+4\times4=32', '直角をはさむ 2 辺は 4 と 4'),
        (r'AC=\sqrt{32}=\sqrt{2\times2\times2\times2\times2}', ''),
        (r'=2\times2\times\sqrt2=\hl{4\sqrt2}', '2 のペアが 2 つ → 外へ'),
        (r'CP=\dfrac{4\sqrt2}{2}=\hl{2\sqrt2}', 'P はまん中 → 半分'),
    ]), TOP(1), 54)
    k = kotae(m(r'CP=2\sqrt2') + ' cm', marks=[('㉗', '2'), ('㉘', '2')])
    x = machigai([('AC＝4＋4＝8', '対角線は三平方の定理で → 4√2'), ('AC を答える', 'きかれているのは半分の CP')])
    return problem([h, d, f, s1, s2, k, x])


def p42():
    h = head('大問4 (2)', '線分 CQ の長さ')
    h += mondai('(2) 線分 CQ の長さを求めよ。', OLD.cube(2), 40)
    h += yaru('縦に切った面（長方形 AEGC）をぬき出し、<b>同じ形の三角形</b>を見つけて CQ を出す。')
    d = dougu('同じ形の三角形（相似）', p('角の大きさが 2 つ同じ三角形は、大きさがちがっても<b>同じ形</b>。同じ形なら、<b>辺の長さの比</b>が等しい。')
              + p('比の式 ●：■＝▲：◆ は、<b>外側どうしのかけ算 ＝ 内側どうしのかけ算</b>（●×◆＝■×▲）でとく。'))
    f = first('E・P・Q はたての面 AEGC の中にある。この面だけをぬき出すと、直角三角形が 2 つ見えてくる。', '長方形 AEGC をぬき出す（見取図と同じ向き）。')
    s1 = step(1, '面 AEGC をぬき出す', p('たて AE＝6、よこ AC＝4√2、P はよこのまん中 → AP＝CP＝2√2。') + p('∠EPQ＝90°（問題の条件）。'), OLD.rect(0), 62)
    s2 = step(2, '同じ形の三角形を見つける', p('△AEP（黄）と △CPQ（青）は、どちらも直角がある。') + p('さらに、赤い × の角が同じ大きさ（P のところで 一直線＝180° から 90° と ● をひいた残り）。')
              + p('→ 角が 2 つ同じなので、<b>△AEP と △CPQ は同じ形</b>。'), OLD.rect(1), 62)
    s3 = step(3, '同じ位置の辺で比を作る', tbl(['', '直角のとなりの たて', '直角のとなりの よこ'], [
        ['△AEP（黄）', 'AE＝6', 'AP＝2√2'], ['△CPQ（青）', 'CP＝2√2', 'CQ＝？']], 13) + calc([
        (r'6:2\sqrt2=2\sqrt2:CQ', '黄のたて：黄のよこ ＝ 青のたて：青のよこ'),
        (r'6\times CQ=2\sqrt2\times2\sqrt2', '外側どうし ＝ 内側どうし'),
        (r'6\times CQ=8', '2×2×√2×√2＝4×2＝8'),
        (r'CQ=\dfrac{8}{6}=\hl{\dfrac43}', '8 と 6 を 2 でわる'),
    ]))
    k = kotae(m(r'CQ=\dfrac43') + ' cm', marks=[('㉙', '3'), ('㉚', '4')])
    x = machigai([('6：2√2＝CQ：2√2 と組み合わせをまちがえる', '表で「同じ位置の辺」をそろえてから比を作る')])
    return problem([h, d, f, s1, s2, s3, k, x])


def p43():
    h = head('大問4 (3)', '△CPQ の面積')
    h += mondai('(3) △CPQ の面積を求めよ。', OLD.rect(0), 50)
    h += yaru('直角三角形 CPQ の面積を、底辺 × 高さ ÷ 2 で出す。'.replace(' ÷ 2', ' の半分'))
    d = d_menseki()
    f = first('∠PCQ は直方体の角なので 90°。直角をはさむ 2 辺（CP と CQ）が、そのまま底辺と高さになる。', '底辺 CP、高さ CQ にする。')
    s1 = step(1, '底辺 × 高さ の半分', calc([
        (r'\triangle CPQ=\dfrac{2\sqrt2\times\dfrac43}{2}', 'CP＝2√2、CQ＝\\(\\dfrac43\\)'),
        (r'=2\sqrt2\times\dfrac43\times\dfrac12', '÷2 は \\(\\times\\dfrac12\\)'),
        (r'=\dfrac{2\times4\times1}{3\times2}\sqrt2=\dfrac{8}{6}\sqrt2=\hl{\dfrac{4\sqrt2}{3}}', ''),
    ]))
    k = kotae(m(r'\dfrac{4\sqrt2}{3}') + ' cm²', marks=[('㉛', '3'), ('㉜', '4'), ('㉝', '2')])
    x = machigai([('PQ を底辺にする', '直角をはさむ CP と CQ を使う')])
    return problem([h, d, f, s1, k, x])


def p44():
    h = head('大問4 (4)', '三角すい F－CPQ の体積')
    h += mondai('(4) 三角すい F－CPQ の体積を求めよ。', OLD.cube(4), 42)
    h += yaru('底面を △CPQ にして、F からその面までの<b>高さ</b>を見つけ、体積を出す。')
    d = dougu('すい（とがった立体）の体積', calc([(r'\text{体積}=\text{底面積}\times\text{高さ}\times\dfrac13', '')], big=True))
    f = first('△CPQ の面積は (3) でわかっている。あとは F から面 AEGC までの<b>まっすぐの距離（高さ）</b>がわかればよい。', 'F から面 AEGC までの高さを、上から見た図で見つける。')
    s1 = step(1, '高さは BP', p('BF はたての面 AEGC と平行。だから F から面までの距離は、B から AC までの距離 <b class="r">BP</b> と同じ。'), OLD.cube(4), 42)
    s2 = step(2, '上から見て BP を出す', p('正方形の 2 本の対角線は、まん中で直角に交わる → BP は対角線 BD の半分。') + calc([
        (r'BD=AC=4\sqrt2', '(1) と同じ'), (r'BP=\dfrac{4\sqrt2}{2}=\hl{2\sqrt2}', '')]), TOP(2), 54)
    s3 = step(3, '体積を計算する', calc([
        (r'\dfrac{4\sqrt2}{3}\times2\sqrt2\times\dfrac13', '底面積 × 高さ × \\(\\dfrac13\\)'),
        (r'=\dfrac{4\times2\times\sqrt2\times\sqrt2}{3\times3}', ''),
        (r'=\dfrac{4\times2\times2}{9}=\hl{\dfrac{16}{9}}', '√2×√2＝2'),
    ]))
    k = kotae(m(r'\dfrac{16}{9}') + ' cm³', marks=[('㉞', '9'), ('㉟', '1'), ('㊱', '6')])
    x = machigai([('高さを BF＝6 にする', '高さは底面（面 AEGC）にまっすぐな長さ → BP'), (r'\(\dfrac13\) をかけ忘れる', 'すい（とがった立体）は × \\(\\dfrac13\\)')])
    return problem([h, d, f, s1, s2, s3, k, x])


PROBS = [p11(), p12(), p13(), p14(), p15(), p21(), p22(), p23(), p24(), p25(), p31(), p32(), p33(), p41(), p42(), p43(), p44()]
