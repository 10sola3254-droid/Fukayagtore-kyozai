# -*- coding: utf-8 -*-
"""東京農業大学第三高校 2026年度 第1回 数学 とてもていねいな解説"""
from tl import *
from common import ladder_pair, val_table, pairs  # noqa
import n2026_1 as OLD  # くわしい解説の図（円・座標・半円）を使う

TITLE = '東京農業大学第三高校 2026年度 第1回 数学 とてもていねいな解説'
COVER = ''
_COVER_UNUSED = ('東京農業大学第三高校　2026年度 第1回<br>数学　とてもていねいな解説',
              '「解き方をまだ知らない人」のための解説です。1 問ずつ、目で見て、1 つずつ進みます。')

CHO11 = ['3', '5', '26', '27', '44', '53', '75', '125']
CHO12 = [r'6+\sqrt5', r'6+3\sqrt5', r'6+4\sqrt5', r'6+7\sqrt5', r'6-\sqrt5', r'6-3\sqrt5', r'6-4\sqrt5', r'6-7\sqrt5']
CHO13 = [r'\frac{2}{45}y', r'\frac{2}{45x^4y^3}', r'\frac{2}{45}x^5y', r'\frac{2x^2}{45y^3}', r'\frac{9}{40}y', r'\frac{9}{40x^4y^3}', r'\frac{9}{40}x^5y^3', r'\frac{9x^2}{40y^3}']
CHO14 = [r'\frac{a+b}{3}', r'\frac{a-b}{3}', r'\frac{a}{3}', r'-\frac{a}{3}', r'\frac{2a+b}{6}', r'\frac{2a-b}{6}', r'\frac{a+2b}{6}', r'\frac{a-2b}{6}']
CHO15 = ['1', '22', '40', '160', '20', '25', '64', '320']


# ====================== 大問1 ======================
def p11():
    h = daimon('大問1　計算') + head('大問1 (1)', '数の計算（2 乗・かけ算・ひき算）')
    h += mondai(r'\(8^{2}-4\times(-3)^{2}-5^{2}\) を計算せよ。', cho=CHO11)
    h += yaru('式を計算して、<b>1 つの数</b>にする。答えは ①〜⑧ から選ぶ。')
    d = dougu('計算の順番と、マイナスのかけ算', p('計算は、いつも<b>この順番</b>でする（左から右へ、ではない）。') + order_card((1, 2, 3)) + sign_card())
    f = first('「×」や「2 乗」は「−」より先に計算するきまりがある。「−」で区切れば、先に計算するところが<b>かたまり</b>になって見える。',
              'ひき算の「−」で区切って、式を <b>3 つのかたまり</b>に分ける。')
    s1 = step(1, '「−」で区切って、3 つのかたまりに分ける', calc([
        (r'\BA{\,8^{2}\,}\ \ac{-}\ \BB{\,4\times(-3)^{2}\,}\ \ac{-}\ \BC{\,5^{2}\,}', '')], big=True)
        + p('<span class="b">青</span>・<span class="o">オレンジ</span>・<span class="g"><b>緑</b></span>の かたまりを、1 つずつ 1 つの数にする。'))
    s2 = step(2, '<span class="b">青</span>のかたまり　\\(8^2\\)', calc([
        (r'8^{2}=8\times8', '2 乗 ＝ 同じ数を 2 回かける'),
        (r'=\hl{64}', '8×8＝64（右の点の数）'),
    ]) + p('<span class="r">8×2＝16 ではない！</span>　小さい 2 は「2 回かける」の印。'), dotgrid(8), 34)
    s3 = step(3, '<span class="o">オレンジ</span>のかたまり　\\(4\\times(-3)^2\\)', calc([
        (r'(-3)^{2}=(-3)\times(-3)', '( ) ごと 2 回かける'),
        (r'=\hl{+9}', 'マイナスが 2 つ → プラス'),
        (r'4\times(-3)^{2}=4\times9', '2 乗を先に計算した'),
        (r'=\hl{36}', ''),
    ]))
    s4 = step(4, '<span class="g"><b>緑</b></span>のかたまり　\\(5^2\\)', calc([
        (r'5^{2}=5\times5=\hl{25}', '同じ数を 2 回かける'),
    ]))
    s5 = step(5, '式にもどして、左から順にひく', calc([
        (r'\BA{\,64\,}-\BB{\,36\,}-\BC{\,25\,}', 'かたまりを数に入れかえた'),
        (r'=\hl{28}-25', '64−36＝28'),
        (r'=\hl{3}', '28−25＝3'),
    ]) + p('数直線で見ると：64 から 36 もどって 28、さらに 25 もどって 3。') + jumps(64, [-36, -25], 0, 70, 470, 10))
    k = kotae(m('3'), CHO11, 0)
    x = machigai([
        (r'\(8^2=8\times2=16\)', r'\(8^2=8\times8=64\)（2 回かける）'),
        (r'\((-3)^2=-9\)', r'\((-3)\times(-3)=+9\)（マイナス × マイナス ＝ プラス）'),
        (r'\(64-36-25\) を \(64-(36-25)\) と計算して 53', '＋ と − だけの式は、左から順に計算する'),
    ])
    return problem([h, d, f, s1, s2, s3, s4, s5, k, x])


def tbl_mul(heads_r, heads_c, cells):
    """かけ算の表（展開を目で見る）。cells[i][j] は KaTeX"""
    h = '<table class="t2" style="font-size:13pt"><tr><th>×</th>%s</tr>' % ''.join('<th>%s</th>' % m(c) for c in heads_c)
    for i, r in enumerate(heads_r):
        h += '<tr><th>%s</th>%s</tr>' % (m(r), ''.join('<td class="y">%s</td>' % m(c) for c in cells[i]))
    return h + '</table>'


def p12():
    h = head('大問1 (2)', '√ の計算（展開・√ を小さく・分母の √ をなくす）')
    h += mondai(r'\((1-\sqrt{5})^{2}+\sqrt{45}-\dfrac{10}{\sqrt{5}}\) を計算せよ。', cho=CHO12)
    h += yaru(r'3 つのかたまりを、全部「\(\square\sqrt5\)」の形にそろえて、最後に \(\sqrt5\) の数を数える。')
    d = dougu('√ の 3 つのきまり',
              p(r'<b>A</b>　同じ √ を 2 回かけると √ がとれる：\(\sqrt5\times\sqrt5=5\)')
              + p(r'<b>B</b>　√ の中に同じ数が 2 つあれば、1 つにして外へ出す：\(\sqrt{3\times3\times5}=3\sqrt5\)')
              + p(r'<b>C</b>　分母に √ があるときは、分母と分子に同じ √ をかけて消す：\(\dfrac{\square}{\sqrt5}=\dfrac{\square\times\sqrt5}{\sqrt5\times\sqrt5}\)'))
    f = first(r'\(\sqrt5\) と \(\sqrt{45}\) は、このままでは まとめられない。全部を \(\sqrt5\) の形にそろえると、「りんご 2 こ＋りんご 3 こ」のように数えられる。',
              '＋ と − で区切って、3 つのかたまりに分ける。')
    s1 = step(1, '3 つのかたまりに分ける', calc([
        (r'\BA{(1-\sqrt5)^{2}}\ \ac{+}\ \BB{\sqrt{45}}\ \ac{-}\ \BC{\dfrac{10}{\sqrt5}}', '')], big=True))
    s2 = step(2, '<span class="b">青</span>　\\((1-\\sqrt5)^2\\) をかけ算の表でひらく',
              p(r'\((1-\sqrt5)^2=(1-\sqrt5)\times(1-\sqrt5)\)。表のたてと横に 1 と \(-\sqrt5\) を書き、<b>4 つのマス</b>を全部うめる。')
              + row(tbl_mul(['1', r'-\sqrt5'], ['1', r'-\sqrt5'], [['1', r'-\sqrt5'], [r'-\sqrt5', r'+5']]),
                    calc([(r'1\times1=1', ''), (r'1\times(-\sqrt5)=-\sqrt5', ''), (r'(-\sqrt5)\times(-\sqrt5)=+5', 'きまり A、− × − は ＋')]))
              + calc([(r'1-\sqrt5-\sqrt5+5', '4 つのマスを全部たす'),
                      (r'=\hl{6-2\sqrt5}', '1＋5＝6、\\(\\sqrt5\\) が 2 つ ひかれる')]))
    s3 = step(3, '<span class="o">オレンジ</span>　\\(\\sqrt{45}\\) を小さくする', row(
        ladder_pair(45, [3, 3]),
        calc([(r'45=3\times3\times5', '左のわり算（はしご算）で分ける'),
              (r'\sqrt{45}=\sqrt{3\times3\times5}', ''),
              (r'=\hl{3\sqrt5}', 'きまり B：3 が 2 つ → 1 つ外へ')])))
    s4 = step(4, '<span class="g"><b>緑</b></span>　\\(\\dfrac{10}{\\sqrt5}\\) の分母の √ を消す', calc([
        (r'\dfrac{10}{\sqrt5}=\dfrac{10\times\hl{\sqrt5}}{\sqrt5\times\hl{\sqrt5}}', 'きまり C：上と下に √5 をかける'),
        (r'=\dfrac{10\sqrt5}{\hl{5}}', 'きまり A：√5×√5＝5'),
        (r'=\hl{2\sqrt5}', '10 を 5 でわる（約分）'),
    ]))
    s5 = step(5, '式にもどして、\\(\\sqrt5\\) の数を数える', calc([
        (r'\BA{6-2\sqrt5}+\BB{3\sqrt5}-\BC{2\sqrt5}', 'かたまりを入れかえた'),
        (r'=6\ \bc{-2\sqrt5+3\sqrt5-2\sqrt5}', '数と √5 を分けて見る'),
        (r'=6\ \hl{-1\sqrt5}', '√5 の数：−2＋3−2＝−1'),
        (r'=6-\sqrt5', '1√5 は √5 と書く'),
    ]) + p(r'<span class="b">\(\sqrt5\) を「はこ」と思うと</span>：はこを 2 こ取られて、3 こもらって、2 こ取られる → 合計 1 こ取られた（−1 こ）。'))
    k = kotae(m(r'6-\sqrt5'), CHO12, 4)
    x = machigai([
        (r'\((1-\sqrt5)^2=1+5=6\)（2 つのマスだけ）', r'表の 4 つのマスを全部たす → \(-2\sqrt5\) も出る'),
        (r'\(\sqrt{45}=9\sqrt5\)', r'45＝9×5、\(\sqrt9=3\) なので \(3\sqrt5\)'),
    ])
    return problem([h, d, f, s1, s2, s3, s4, s5, k, x])


def p13():
    h = head('大問1 (3)', '文字の式のかけ算・わり算')
    h += mondai(r'\(\dfrac{4x}{15y}\div\left(\dfrac{3}{2}xy\right)^{2}\times\dfrac{3}{8}x^{3}\) を計算せよ。', cho=CHO13)
    h += yaru('バラバラの分数を<b>1 本の分数</b>にまとめて、上と下で同じものを消す（約分）。')
    d = dougu('3 つのきまり',
              p(r'<b>A</b>　2 乗は 2 回かける：\(\left(\dfrac32xy\right)^2=\dfrac32xy\times\dfrac32xy\)')
              + p(r'<b>B</b>　<span class="r">÷ は、うしろの分数を上下ひっくり返して ×</span>：\(\div\dfrac{9}{4}\ \to\ \times\dfrac{4}{9}\)')
              + p(r'<b>C</b>　\(x^3\) は \(x\times x\times x\)（x が 3 こ）。上と下に同じものがあれば 1 こずつ消せる。'))
    f = first('計算の順番は「2 乗」が先。そして ÷ が残っていると約分できないので、すぐに × に直す。',
              r'まず \(\left(\dfrac32xy\right)^2\) を計算する。')
    s1 = step(1, '2 乗を計算する（きまり A）', calc([
        (r'\left(\dfrac{3}{2}xy\right)^{2}=\dfrac{3}{2}xy\times\dfrac{3}{2}xy', '2 回かける'),
        (r'=\dfrac{3\times3}{2\times2}\times x\times x\times y\times y', '数と文字に分ける'),
        (r'=\hl{\dfrac{9x^{2}y^{2}}{4}}', '3×3＝9、2×2＝4'),
    ]))
    s2 = step(2, '÷ を × に直す（きまり B）', calc([
        (r'\dfrac{4x}{15y}\div\dfrac{9x^{2}y^{2}}{4}\times\dfrac{3x^{3}}{8}', '\\(\\dfrac38x^3\\) は \\(\\dfrac{3x^3}{8}\\) と同じ'),
        (r'=\dfrac{4x}{15y}\ \hl{\times\dfrac{4}{9x^{2}y^{2}}}\times\dfrac{3x^{3}}{8}', '÷ のうしろだけ ひっくり返す'),
    ]))
    s3 = step(3, '1 本の分数にする（上の段・下の段）', calc([
        (r'=\dfrac{\bc{4}\times x\times\bc{4}\times\bc{3}\times x\times x\times x}{\oc{15}\times y\times\oc{9}\times x\times x\times y\times y\times\oc{8}}', '分子は上へ、分母は下へ全部ならべる'),
    ]) + p('<span class="b">数</span>と<span class="o">数</span>、文字と文字を、分けて約分する。'))
    s4 = step(4, '数を約分する', calc([
        (r'\dfrac{4\times4\times3}{15\times9\times8}', '数だけ取り出す'),
        (r'=\dfrac{4\times4\times\hl{1}}{\hl{5}\times9\times8}', '3 と 15 を 3 でわる'),
        (r'=\dfrac{\hl{1}\times4\times1}{5\times9\times\hl{2}}', '4 と 8 を 4 でわる'),
        (r'=\dfrac{4}{90}=\hl{\dfrac{2}{45}}', '5×9×2＝90、4 と 90 を 2 でわる'),
    ]))
    s5 = step(5, '文字を約分する（きまり C）', calc([
        (r'\dfrac{x\times x\times x\times x}{x\times x\times y\times y\times y}', 'x は上に 4 こ、下に 2 こ'),
        (r'=\dfrac{\cancel{x}\times\cancel{x}\times x\times x}{\cancel{x}\times\cancel{x}\times y\times y\times y}', '上下の x を 2 こずつ消す'),
        (r'=\hl{\dfrac{x^{2}}{y^{3}}}', '上に x が 2 こ、下に y が 3 こ'),
    ]))
    s6 = step(6, '数と文字を合わせる', calc([
        (r'\dfrac{2}{45}\times\dfrac{x^{2}}{y^{3}}=\dfrac{2x^{2}}{45y^{3}}', '上どうし、下どうしをかける'),
    ]))
    k = kotae(m(r'\dfrac{2x^{2}}{45y^{3}}'), CHO13, 3)
    x = machigai([
        (r'÷ のあとも、そのまま \(\dfrac{9x^2y^2}{4}\) をかける', '÷ のうしろは、ひっくり返してからかける'),
        (r'\(\left(\dfrac32xy\right)^2=\dfrac32x^2y^2\)（数の 2 乗をわすれる）', r'\(\dfrac32\) も 2 回かける → \(\dfrac94\)'),
    ])
    return problem([h, d, f, s1, s2, s3, s4, s5, s6, k, x])


def p14():
    h = head('大問1 (4)', '分数の式のたし算・ひき算')
    h += mondai(r'\(\dfrac{3a-2b}{2}-\left(a-\dfrac{2b-a}{3}\right)\) を計算せよ。', cho=CHO14)
    h += yaru('分母（下の数）がちがう分数を、<b>分母をそろえて</b> 1 本の分数にまとめる。')
    d = dougu('3 つのきまり',
              p(r'<b>A</b>　<span class="r">−( ) をはずすと、中の符号が全部反対</span>になる：\(-(\,a-\square\,)=-a+\square\)')
              + p(r'<b>B</b>　分母をそろえる（通分）：分母に × した数を、<b>分子にも同じだけ ×</b> する：\(\dfrac{\square}{2}=\dfrac{3\times\square}{6}\)')
              + p(r'<b>C</b>　分子が式のときは、( ) をつけてからかける：\(3\times(3a-2b)\)'))
    f = first('かっこの前に「−」がある。ここで符号を変えわすれる人がとても多いので、いちばん先に片づける。',
              '大きいかっこ ( ) を、きまり A ではずす。')
    s1 = step(1, '大きいかっこをはずす（きまり A）', calc([
        (r'\dfrac{3a-2b}{2}\ \ac{-}\left(a\ \bc{-}\ \dfrac{2b-a}{3}\right)', ''),
        (r'=\dfrac{3a-2b}{2}\ \hl{-a\ +\dfrac{2b-a}{3}}', 'a は ＋ → −、\\(-\\dfrac{2b-a}{3}\\) は − → ＋'),
    ]))
    s2 = step(2, '分母を 6 にそろえる（きまり B）', p('分母は 2 と 3（と、−a の分母 1）。2 の段と 3 の段で、はじめて同じになる数は <b class="r">6</b>。')
              + '<table class="t2" style="margin:1mm 0 2mm"><tr><th>2 の段</th><td>2</td><td>4</td><td class="y">6</td></tr><tr><th>3 の段</th><td>3</td><td class="y">6</td><td></td></tr></table>'
              + calc([
                  (r'\dfrac{3a-2b}{2}=\dfrac{\hl{3\times}(3a-2b)}{\hl{3\times}2}=\dfrac{3(3a-2b)}{6}', '2 を 6 にするには ×3'),
                  (r'-a=-\dfrac{\hl{6}a}{\hl{6}}', 'a は分母が 1。1 を 6 にするには ×6'),
                  (r'\dfrac{2b-a}{3}=\dfrac{\hl{2\times}(2b-a)}{\hl{2\times}3}=\dfrac{2(2b-a)}{6}', '3 を 6 にするには ×2'),
              ]))
    s3 = step(3, '1 本の分数にして、分子のかっこをはずす', calc([
        (r'=\dfrac{3(3a-2b)-6a+2(2b-a)}{6}', '分母が同じなので、分子だけ計算'),
        (r'=\dfrac{\hl{9a-6b}-6a+\hl{4b-2a}}{6}', '3×3a、3×(−2b)、2×2b、2×(−a)'),
    ]))
    s4 = step(4, 'a と b を分けて数える', calc([
        (r'=\dfrac{\bc{9a}\ \oc{-6b}\ \bc{-6a}\ \oc{+4b}\ \bc{-2a}}{6}', '<span class="b">a</span> と <span class="o">b</span> に色分け'),
        (r'\bc{a\ \text{の数}：9-6-2=1}', ''),
        (r'\oc{b\ \text{の数}：-6+4=-2}', ''),
        (r'=\hl{\dfrac{a-2b}{6}}', '1a は a と書く'),
    ]))
    k = kotae(m(r'\dfrac{a-2b}{6}'), CHO14, 7)
    x = machigai([
        (r'\(-\left(a-\dfrac{2b-a}{3}\right)=-a-\dfrac{2b-a}{3}\)', 'うしろの − も ＋ に変える'),
        (r'\(2(2b-a)=4b-a\)', r'2 は両方にかける → \(4b-2a\)'),
    ])
    return problem([h, d, f, s1, s2, s3, s4, k, x])


def p15():
    h = head('大問1 (5)', '式の値（文字に数を入れる）')
    h += mondai(r'\(a=\dfrac{1}{8}\)，\(b=13\) のとき，\(2ab^{2}-18a\) の値を求めよ。', cho=CHO15)
    h += yaru('式の a のところに \\(\\dfrac18\\)、b のところに 13 を入れて計算する。')
    d = dougu('文字の式の読み方', p(r'文字の式は × がかくれている：\(2ab^2=2\times a\times b\times b\)、\(18a=18\times a\)')
              + p(r'分数のかけ算：\(338\times\dfrac{1}{8}=\dfrac{338}{8}\)（上どうしをかける）'))
    f = first('× を書かないと、どこに何を入れるかが見えない。× を全部書いてから入れると、まちがえない。',
              '式に × を全部書きこむ。')
    s1 = step(1, '× を全部書く', calc([
        (r'2ab^{2}-18a=2\times\bc{a}\times\oc{b}\times\oc{b}-18\times\bc{a}', '\\(b^2\\) は b を 2 回かける'),
    ]))
    s2 = step(2, '数を入れる', calc([
        (r'=2\times\hl{\dfrac18}\times\hl{13}\times\hl{13}-18\times\hl{\dfrac18}', '<span class="b">a</span> に \\(\\dfrac18\\)（分数のまま）、<span class="o">b</span> に 13'),
    ]))
    s3 = step(3, 'かけ算を先にする', calc([
        (r'13\times13=169', '13×10＝130、13×3＝39、130＋39'),
        (r'2\times169=338', ''),
        (r'=\dfrac{338}{8}-\dfrac{18}{8}', '上どうしをかけた'),
    ]))
    s4 = step(4, 'ひき算して、約分する', calc([
        (r'=\dfrac{338-18}{8}', '分母が同じ → 分子だけひく'),
        (r'=\dfrac{320}{8}', ''),
        (r'=\hl{40}', '320÷8＝40'),
    ]))
    k = kotae(m('40'), CHO15, 2)
    x = machigai([
        (r'\(b^2=13\times2=26\)', r'\(b^2=13\times13=169\)'),
        (r'\(a=\dfrac18\) を「8」として入れる', r'分数のまま入れる'),
    ])
    ref = ('<div class="ref"><div class="rh">参考（ほかのとき方）</div>'
           + p(r'共通な \(2a\) でくくると \(2a(b^2-9)=2a(b+3)(b-3)=2\times\dfrac18\times16\times10=40\)。どちらでも同じ答え。') + '</div>')
    return problem([h, d, f, s1, s2, s3, s4, k, x, ref])




# ====================== 大問2 ======================
from nl import numline  # noqa: E402


def p21():
    h = daimon('大問2　小問集合') + head('大問2 (1)', '√ が自然数になる n')
    h += mondai(r'\(\sqrt{\dfrac{540}{n}}\) が自然数となる最小の自然数 \(n\) の値を求めよ。')
    h += yaru(r'540 を n でわって、√ がはずれる数（\(\sqrt{36}=6\) のような数）にする。そのときの、いちばん小さい n をさがす。')
    sq = '<table class="t2" style="font-size:12pt"><tr><th>同じ数×同じ数</th>%s</tr><tr><th>√ をとると</th>%s</tr></table>' % (
        ''.join('<td>%d×%d＝%d</td>' % (k, k, k * k) for k in range(1, 7)), ''.join('<td class="y">%d</td>' % k for k in range(1, 7)))
    d = dougu('√ がはずれる数', p(r'√ の中が「<b>同じ数 × 同じ数</b>」になっていれば、√ がはずれて自然数（1, 2, 3, …）になる。') + sq
              + p(r'例：\(\sqrt{36}=\sqrt{6\times6}=6\)。　\(\sqrt{3\times3\times2\times2}=3\times2=6\) のように、<b>ペア</b>が 1 つずつ外へ出る。'))
    f = first('540 のままでは、どこがペアになっているか見えない。小さい数のかけ算に分けると、<b>ペア</b>と<b>あまり</b>が見える。',
              '540 をはしご算で、小さい数（素数）のかけ算に分ける。')
    s1 = step(1, '540 をはしご算で分ける', row(ladder_pair(540, [2, 2, 3, 3, 3, 5]), calc([
        (r'540=2\times2\times3\times3\times3\times5', '左の青い数を全部かけたもの'),
    ]) + p('同じ数 2 つを○でかこむ → <b>2 のペア</b>、<b>3 のペア</b>ができる。')))
    s2 = step(2, 'ペアと あまり に分ける', calc([
        (r'540=\BA{2\times2}\times\BA{3\times3}\times\BB{3}\times\BB{5}', '<span class="b">青＝ペア</span>、<span class="o">オレンジ＝あまり</span>'),
    ], big=True) + p('<span class="o">あまりの 3 と 5</span> があると、√ がはずれない。→ <b>n でわって、あまりを消す</b>。'))
    s3 = step(3, 'あまりでわる', calc([
        (r'n=3\times5=\hl{15}', 'あまりを全部かけた数でわる'),
        (r'\dfrac{540}{15}=36=\BA{2\times2}\times\BA{3\times3}', 'ペアだけが残る'),
        (r'\sqrt{36}=\sqrt{6\times6}=6', '自然数になった！'),
    ]) + p('n を 15 より小さくすると、3 か 5 があまって √ がはずれない。だから 15 がいちばん小さい。'))
    k = kotae(m('n=15'), marks=[('⑥', '1'), ('⑦', '5')])
    x = machigai([
        ('ペアになっている数（2 や 3）でわる', 'わるのは「あまり」の数だけ（3 と 5）'),
        ('n＝3 だけにする（\\(\\sqrt{180}\\) になり、5 があまる）', 'あまりは 3 と 5 の 2 つ → 3×5＝15'),
    ])
    return problem([h, d, f, s1, s2, s3, k, x])


def p22():
    h = head('大問2 (2)', 'となりどうしの 2 つの数をさがす')
    h += mondai('ある連続する 2 つの自然数の 2 乗の和は，その 2 つの自然数の積より 57 だけ大きい。このとき，小さいほうの自然数を求めよ。')
    h += yaru('「2 乗してたした数」から「かけた数」をひくと 57 になる、<b>となりどうしの 2 つの数</b>をさがす。')
    words = ('<table class="t2" style="font-size:12pt"><tr><th>問題のことば</th><th>意味</th><th>例：3 と 4 なら</th></tr>'
             '<tr><td>連続する 2 つの自然数</td><td>となりどうしの数</td><td>3 と 4</td></tr>'
             '<tr><td>2 乗の和</td><td>それぞれ 2 乗して、たす</td><td>3×3＋4×4＝9＋16＝25</td></tr>'
             '<tr><td>積</td><td>かけ算の答え</td><td>3×4＝12</td></tr>'
             '<tr><td>57 だけ大きい</td><td>（2 乗の和）−（積）＝ 57</td><td>25−12＝13（57 ではない）</td></tr></table>')
    d = dougu('問題のことばを、計算に直す', words)
    f = first('式を作るのがむずかしくても、小さい数から順に<b>表で試していけば必ず見つかる</b>。数が大きくなるほど差も大きくなるので、57 をこえたら止めればよい。',
              '小さいほうの数を 1, 2, 3, … と 1 つずつ入れて、表で計算する。')
    rows = ''
    for a in range(1, 9):
        b = a + 1
        sm, pr = a * a + b * b, a * b
        y = ' class="y"' if sm - pr == 57 else ''
        rows += '<tr><td%s>%d</td><td>%d</td><td>%d＋%d＝%d</td><td>%d</td><td%s>%d</td></tr>' % (y, a, b, a * a, b * b, sm, pr, y, sm - pr)
    tb = ('<table class="t2" style="font-size:12.5pt"><tr><th>小さい数</th><th>大きい数</th><th style="min-width:52mm">2 乗の和</th><th>積</th><th>差（和−積）</th></tr>%s</table>' % rows)
    s1 = step(1, '表を作って、差が 57 になる行をさがす', tb + p('差は 3, 7, 13, 21, 31, 43, … と どんどん大きくなる。<b class="r">小さい数が 7 のとき、差が 57</b> になった。'))
    s2 = step(2, '確かめる', calc([
        (r'7^2+8^2=49+64=113', '2 乗の和'),
        (r'7\times8=56', '積'),
        (r'113-56=\hl{57}', '問題と同じ → 正しい'),
    ]))
    ref = ('<div class="ref"><div class="rh">参考（式でとく場合）</div>'
           + calc([(r'x^2+(x+1)^2-x(x+1)=57', '小さいほうを x、大きいほうを x＋1'),
                   (r'x^2+x^2+2x+1-x^2-x=57', ''),
                   (r'x^2+x-56=0', ''),
                   (r'(x-7)(x+8)=0', 'かけて −56、たして 1 → −7 と 8'),
                   (r'x=7', 'x は自然数なので −8 はだめ')]) + '</div>')
    k = kotae(m('7'), marks=[('⑧', '7')])
    x = machigai([
        ('大きいほうの 8 を答える', '問題は「小さいほう」→ 7'),
        ('「2 乗の和」を (7＋8)² と計算する', 'それぞれ 2 乗してから たす：49＋64'),
    ])
    return problem([h, d, f, s1, s2, k, x, ref])


def p23():
    h = head('大問2 (3)', 'さいころの確率（すごろく）')
    h += mondai('A さんは，すごろくでゴールまで残り 8 マスの地点にいる。さいころを 2 回投げたとき，ゴールに到着する確率を求めよ。ただし，ゴールに到着できるのは残りのマス目とさいころの出た目が同じときのみとする。')
    h += yaru('さいころを 2 回ふって、<b>ちょうど 8 マス</b>進める出かたが、全部で何通りあるかを数える。')
    d = dougu('確率の出し方', calc([(r'\text{確率}=\dfrac{\text{あてはまる出かた}}{\text{全部の出かた}}', '')], big=True)
              + p('さいころ 2 回の出かたは、6×6 の表で数える → 全部で <b>36 通り</b>。1 回目と 2 回目は<b>別々</b>に数える（(3,5) と (5,3) はちがう）。'))
    f = first('1 回目に何が出ても（いちばん大きい 6 でも）、8 マスにはとどかない。だから「1 回目の目 ＋ 2 回目の目 ＝ 8」ならゴール。',
              'すごろくの図で、ゴールのしかたを目で見る。')
    s1 = step(1, 'すごろくの図で見る', p('例：1 回目 3、2 回目 5 → 3＋5＝8 マスでちょうどゴール。') + center(OLD.fig_sugo(), 120)
              + p('2 回目の目が大きすぎると、ゴールをこえてしまうので「到着」にならない。'))
    tb, cnt = val_table('1回目＼2回目', lambda a, b: a + b, lambda a, b: a + b == 8)
    s2 = step(2, '6×6 の表に「目の和」を書き、8 に赤○', row(tb, calc([
        (r'\text{赤○}=%d\ \text{通り}' % cnt, ''),
        (r'\text{全部}=6\times6=36\ \text{通り}', ''),
    ]) + p('赤○：(2,6) (3,5) (4,4) (5,3) (6,2)')))
    s3 = step(3, '確率を出す', calc([(r'\dfrac{\text{あてはまる}}{\text{全部}}=\hl{\dfrac{5}{36}}', '')], big=True))
    k = kotae(m(r'\dfrac{5}{36}'), marks=[('⑨', '3'), ('⑩', '6'), ('⑪', '5')])
    x = machigai([
        ('(3,5) と (5,3) を同じ 1 通りと数える', '1 回目と 2 回目はちがう → 別々に数える'),
        ('全部の出かたを 6＋6＝12 通りにする', '表のマスの数 6×6＝36 通り'),
    ])
    return problem([h, d, f, s1, s2, s3, k, x])


def fig_chokkei():
    c, r = (70, 70), 55
    import math as _m
    P = lambda a: (c[0] + r * _m.cos(_m.radians(a)), c[1] - r * _m.sin(_m.radians(a)))
    B, D, A = P(200), P(20), P(260)
    s = circle(c, r) + line(B, D, BLU, 2.4) + line(A, B) + line(A, D) + dot(c)
    s += rightmark(A, B, D, 9, RED) + text((c[0] + 4, c[1] - 14), '直径', 12, BLU, 'middle', 'bold')
    return svg(140, 135, s)


def p24():
    h = head('大問2 (4)', '円と角度')
    h += mondai('右の図のように，5 点 A，B，C，D，E が円 O の円周上にあり，線分 BD は円 O の直径である。EC∥AB，∠ECA＝31° のとき，∠DEC の大きさを求めよ。', OLD.fig_en(0), 56)
    h += yaru('図の中で、わかる角度を 1 つずつ書きこんでいき、最後に ∠DEC（E のところの角）にたどりつく。')
    d = dougu('角度の 3 つの道具',
              row(p('<b>A　直径の円周角は 90°</b>') + center(fig_chokkei(), 40),
                  p('<b>B　平行線の錯角は等しい</b>') + p('Z の形の内側の角') + center(zfig(), 50),
                  p('<b>C　同じ弧の円周角は等しい</b>') + center(OLD.fig_enshu(), 44), gap=3))
    f = first('問題に「直径」と出てきたら、ほぼ必ず「90°」を使う。わかった角はすぐ図に書きこむと、次に使える角が見えてくる。',
              '直径 BD を見つけて、A のところに 90° を書く。')
    s1 = step(1, '直径 → 90°（道具 A）', p('BD は直径。A から B と D に線がある → ∠BAD＝<b class="r">90°</b>。'), OLD.fig_en(1), 66)
    s2 = step(2, '平行線 → 31° を写す（道具 B）', p('EC と AB は平行（∥）。オレンジの線が Z の形 → ∠BAC＝∠ECA＝<b class="r">31°</b>。'), OLD.fig_en(2), 66)
    s3 = step(3, '90° から 31° をひく', calc([(r'\angle CAD=90^\circ-31^\circ=\hl{59^\circ}', 'A の 90° の中から 31° を取る')]), OLD.fig_en(3), 66)
    s4 = step(4, '同じ弧 → 同じ角（道具 C）', p('∠CAD と ∠DEC は、どちらも弧 CD の上に立つ角 → 同じ大きさ。')
              + calc([(r'\angle DEC=\angle CAD=\hl{59^\circ}', '')]), OLD.fig_en(4), 66)
    k = kotae(m(r'\angle DEC=59^\circ'), marks=[('⑫', '5'), ('⑬', '9')])
    x = machigai([
        ('∠DEC＝31° とする（見た目が似ているから）', '同じ弧（弧 CD）の上に立つ角をさがして、59°'),
    ])
    return problem([h, d, f, s1, s2, s3, s4, k, x])


def p25():
    h = head('大問2 (5)', '平均点から人数を求める')
    tbq = ('<table class="grid" style="font-size:11pt"><tr><th>階級(点)</th><th>度数(人)</th></tr><tr><td>0以上〜20未満</td><td>2</td></tr><tr><td>20〜40</td><td>3</td></tr>'
           '<tr><td>40〜60</td><td>［ア］</td></tr><tr><td>60〜80</td><td>8</td></tr><tr><td>80〜100</td><td>5</td></tr><tr><td>計</td><td></td></tr></table>')
    h += mondai('右の表は，あるクラスの 100 点満点の試験の結果を度数分布表に整理したものである。このクラスの平均点が 61 点のとき，［ア］にあてはまる数を求めよ。', tbq, 50)
    h += yaru('［ア］（40〜60 点の人数）に 1, 2, 3, … を入れてみて、平均がちょうど 61 点になる数をさがす。')
    d = dougu('平均と階級値', calc([(r'\text{平均}=\dfrac{\text{全員の点の合計}}{\text{人数}}', '')], big=True)
              + p('度数分布表では、その階級の人は全員「<b>まん中の点（階級値）</b>」をとったと考える。')
              + numline([(40, '40', '#000'), (50, '50（階級値）', RED), (60, '60', '#000')], 36, 64, 330, marks=[(40, 60, BLU, '40〜60 の階級')]))
    f = first('合計点を出すには、1 人 1 人の点が必要。度数分布表では「まん中の点 × 人数」で、その階級の合計点になる。',
              '表に「まん中の点」と「まん中の点 × 人数」の列をたす。')
    rows = [('0〜20', 10, '2', '10×2＝20'), ('20〜40', 30, '3', '30×3＝90'), ('40〜60', 50, '<b class="r">ア</b>', '<b class="r">50×ア</b>'),
            ('60〜80', 70, '8', '70×8＝560'), ('80〜100', 90, '5', '90×5＝450')]
    tb = ('<table class="t2" style="font-size:12.5pt"><tr><th style="min-width:28mm">階級(点)</th><th style="min-width:28mm">まん中の点</th><th style="min-width:22mm">人数</th><th style="min-width:50mm">まん中の点×人数</th></tr>'
          + ''.join('<tr><td>%s</td><td>%d</td><td>%s</td><td>%s</td></tr>' % r for r in rows)
          + '<tr><th>合計</th><td></td><td class="y">18＋ア</td><td class="y">1120＋50×ア</td></tr></table>')
    s1 = step(1, '表に列をたす', tb + calc([(r'2+3+8+5=18', 'アいがいの人数'), (r'20+90+560+450=1120', 'アいがいの合計点')]))
    trs = ''
    for a in range(1, 4):
        n, tot = 18 + a, 1120 + 50 * a
        ok = tot == 61 * n
        y = ' class="y"' if ok else ''
        trs += '<tr><td%s>%d</td><td>%d 人</td><td>1120＋%d＝%d 点</td><td>61×%d＝%d 点</td><td%s>%s</td></tr>' % (
            y, a, n, 50 * a, tot, n, 61 * n, y, '○ 同じ！' if ok else '×')
    s2 = step(2, 'ア に 1, 2, 3 を入れて試す', p('平均が 61 点なら、<b>合計点 ＝ 61 × 人数</b> になるはず。2 つが同じになるアをさがす。')
              + '<table class="t2" style="font-size:12.5pt"><tr><th>ア</th><th>人数</th><th>合計点</th><th>61×人数</th><th>同じ？</th></tr>%s</table>' % trs)
    s3 = step(3, '確かめる', calc([(r'\dfrac{1220}{20}=61', '合計点 を 人数 でわると、平均 61 点 → 正しい')]))
    ref = ('<div class="ref"><div class="rh">参考（式でとく場合）</div>'
           + calc([(r'\dfrac{1120+50a}{18+a}=61', 'ア を a とする'), (r'1120+50a=61(18+a)', '両辺に 18＋a をかける'),
                   (r'1120+50a=1098+61a', ''), (r'-11a=-22', ''), (r'a=2', '')]) + '</div>')
    k = kotae(m('2'), marks=[('⑭', '2')])
    x = machigai([
        ('階級のはしの数（40 や 60）をかける', 'まん中の点（50）をかける'),
        ('人数を 18 のままにする', 'アの人も入れて 18＋ア 人'),
    ])
    return problem([h, d, f, s1, s2, s3, k, x, ref])


# ====================== 大問3 ======================
from figs import Plane  # noqa: E402


def f3t(st=0):
    pl = Plane(300, 300, -4.6, 5.4, -1.2, 8.8, grid=True) if st in (1, 2) else Plane(300, 330, -7.4, 5.2, -1.4, 13.6, grid=True)
    X, Y = pl.X, pl.Y
    P = lambda q: (X(q[0]), Y(q[1]))
    O, A, B, C, D, M = (0, 0), (3, 3), (0, 6), (-3, 3), (-6, 12), (0, 3)
    if st == 4:
        pl.poly([P(A), P(D), P(C)], ORG, 2, '#ffe0b2')
        pl.poly([P(A), P(O), P(C)], BLU, 2, '#bbdefb')
    if st == 5:
        pl.poly([P(O), P(A), P(B), P(C)], '#111', 0, '#e3f2fd')
    pl.curve(lambda x: x * x / 3, -6.45, 5.1)
    pl.lab((4.6, 11.5) if st not in (1, 2) else (4.8, 7.2), '①', size=16)
    if st >= 3:
        pl.seg((-7.2, 13.2), (4.4, 1.6), '#888' if st != 3 else RED, 1.6 if st != 3 else 2.6)
    pl.poly([P(O), P(A), P(B), P(C)], '#111', 2.2)
    if st == 1:
        pl.seg(O, B, BLU, 3.2)
        pl.seg(M, A, RED, 3.2)
        pl.pt(M, 'まん中 (0, 3)', -52, -2, BLU, 13)
        pl.lab((1.5, 3), '3', 0, -12, 16, RED, bold=True)
        pl.lab((0, 1.5), '3', 12, 0, 15, BLU, bold=True)
        pl.lab((0, 4.5), '3', 12, 0, 15, BLU, bold=True)
    if st == 2:
        pl.seg(B, A, RED, 2.8)
        for i in range(3):
            pl.seg((i, 6 - i), (i + 1, 6 - i), GRN, 2.4)
            pl.seg((i + 1, 6 - i), (i + 1, 5 - i), ORG, 2.4)
        pl.lab((1.5, 5), '右へ 1', -4, -26, 12, GRN, bold=True)
        pl.lab((2, 4.5), '下へ 1', 28, -10, 12, ORG, bold=True)
    if st == 4:
        pl.seg(C, A, '#111', 2.4)
        pl.seg(D, (-6, 3), RED, 2.6, '6,4')
        pl.seg((-6, 3), C, '#888', 1.4, '3,3')
        pl.seg(O, M, BLU, 2.6, '6,4')
        pl.lab((-6, 7.5), '高さ 9', -26, 0, 14, RED, bold=True)
        pl.lab((0, 1.5), '高さ 3', 28, 4, 13, BLU, bold=True)
        pl.lab((-1.5, 3), '底辺 6', 0, -12, 13, '#111', bold=True)
    if st == 5:
        pl.seg(D, (1.6, 0.6), RED, 2.6)
        pl.seg(D, (0, 12), GRN, 2.4, '6,3')
        pl.seg((0, 12), M, ORG, 2.4, '6,3')
        pl.lab((-3, 12), '右へ 6', 0, -12, 13, GRN, bold=True)
        pl.lab((-6, 12), 'D', -12, 0, 15, '#111', bold=True)
        pl.lab((0, 7.5), '下へ 9', 30, -18, 13, ORG, bold=True)
        pl.pt(M, 'M(0, 3)', 30, 10, RED, 14, 5)
    pl.pt(B, 'B(0, 6)' if st >= 1 else 'B', -30 if st == 2 else (30 if st >= 1 else 12), -8)
    pl.pt(A, 'A(3, 3)' if st >= 1 else 'A', 32 if st >= 1 else 12, 8)
    pl.pt(C, 'C(−3, 3)' if st >= 1 else 'C', -36 if st >= 1 else -12, 10)
    if st >= 3:
        pl.pt(D, 'D(−6, 12)' if st != 5 else '', 44, 2, RED if st == 3 else '#111', 14, 5)
    return pl.svg()


Q3 = '右の図のように，y 軸上に点 B をとり，線分 OB を対角線とする正方形 OABC を考える。このとき，点 A と点 C は，放物線 \\(y=\\dfrac{1}{3}x^{2}\\)…①上にあり，点 A の x 座標は正である。また，辺 AB の延長と放物線①との交点を D とする。点 B の y 座標が 6 のとき，次の各問いに答えよ。'
LINE = dougu('直線の式　\\(y=ax+b\\)', p(r'<b class="r">a（傾き）</b>：右へ 1 進むと、上へいくつ進むか（下がるときは −）')
             + p(r'<b class="b">b（切片）</b>：直線が y 軸とぶつかるところの y の値'))


def p31():
    h = daimon('大問3　放物線と正方形') + head('大問3 (1)', '直線 AB の式')
    h += mondai(Q3 + '<br>(1) 直線 AB の方程式を求めよ。', f3t(0), 58)
    h += yaru('直線 AB の式 \\(y=ax+b\\) の、a（傾き）と b（切片）を見つける。')
    d = LINE + dougu('正方形の対角線', p('正方形の 2 本の対角線は、<b>長さが同じ</b>で、<b>まん中で直角に</b>交わる。まん中から 4 つの頂点までの長さは全部同じ。'))
    f = first('直線は 2 つの点がわかれば決まる。B(0, 6) はわかっているので、あと A の場所がわかればよい。', '正方形の形から、点 A の座標を見つける。')
    s1 = step(1, '点 A の場所を見つける', p('対角線 OB の長さは 6。まん中は (0, 3)。') + p('まん中から O までが 3 なので、まん中から A までも <b class="r">3</b>（右へ 3）。')
              + calc([(r'A(3,\ 3)', ''), (r'\dfrac13\times3\times3=3', '確かめ：①の式に x＝3 → y＝3')]), f3t(1), 70)
    s2 = step(2, '傾き a を、階段で見る', p('B から A へ、右へ 1 進むごとに 下へ 1 下がる（右の階段）。') + calc([
        (r'a=\dfrac{\text{上へ進む数}}{\text{右へ進む数}}=\dfrac{-3}{3}=\hl{-1}', 'B→A：右へ 3、下へ 3'),
    ]), f3t(2), 70)
    s3 = step(3, '切片 b と、式', calc([(r'b=\hl{6}', 'B(0, 6) が y 軸の上の点'), (r'y=-x+6', 'a＝−1、b＝6 を入れる')]))
    k = kotae(m('y=-x+6'), marks=[('⑮', '1'), ('⑯', '6')])
    x = machigai([('傾きを ＋1 にする', '右へ行くと下がる直線 → 傾きは −')])
    return problem([h, d, f, s1, s2, s3, k, x])


def p32():
    h = head('大問3 (2)', 'のばした直線と放物線がぶつかる点 D')
    h += mondai('(2) 点 D の座標を求めよ。')
    h += yaru('直線 AB をのばして、放物線①と<b>もう一度ぶつかる点</b> D をさがす。')
    d = dougu('2 つのグラフがぶつかる点', p('ぶつかる点では、2 つの式の y が同じ → <b>2 つの式を「＝」でつなぐ</b>。')
              + p(r'\(x^2+3x-18=0\) のような式は、「<b>かけて −18、たして 3</b>」になる 2 つの数をさがして ( )( ) にする。'))
    f = first('①の式も直線の式も「y＝…」。ぶつかる点では y が同じなので、右側どうしを＝でつなげば x だけの式になる。', '2 つの式を＝でつなぐ。')
    s1 = step(1, '2 つの式をつなぐ', calc([
        (r'\dfrac13x^2=-x+6', '①の式 ＝ 直線の式'),
        (r'x^2=\hl{-3x+18}', '両方に 3 をかけて、分数をなくす'),
        (r'x^2\hl{+3x-18}=0', '右のものを左へ（符号が反対になる）'),
    ]))
    s2 = step(2, 'かけて −18、たして 3 の組をさがす', row(pairs(-18, 3, [(-1, 18), (1, -18), (-2, 9), (2, -9), (-3, 6), (3, -6)]), calc([
        (r'(x-3)(x+6)=0', ''), (r'x=3\ \text{または}\ x=-6', ''),
    ]) + p('x＝3 は点 A。<b class="r">もう 1 つの x＝−6 が D</b>。')))
    s3 = step(3, 'D の y を出す', calc([(r'y=-(-6)+6=\hl{12}', '直線の式に x＝−6 を入れる'), (r'D(-6,\ 12)', '')]), f3t(3), 66)
    k = kotae(m('D(-6,\\ 12)'), marks=[('⑰', '6'), ('⑱', '1'), ('⑲', '2')])
    x = machigai([('x＝3 を答える', 'x＝3 は A。もう 1 つの −6 が D'), ('−(−6) を −6 にする', '−(−6)＝＋6')])
    return problem([h, d, f, s1, s2, s3, k, x])


def p33():
    h = head('大問3 (3)', '四角形 OADC の面積')
    h += mondai('(3) 四角形 OADC の面積を求めよ。')
    h += yaru('四角形を 2 つの三角形に切って、それぞれの面積をたす。')
    d = dougu('三角形の面積', calc([(r'\text{面積}=\dfrac{\text{底辺}\times\text{高さ}}{2}', '')], big=True)
              + p('座標の問題では、<b>横か たて の線</b>を底辺にすると、長さが「座標の差」ですぐ出る。'))
    f = first('A(3, 3) と C(−3, 3) は y が同じ → AC は<b>横の線</b>。横の線で切ると、底辺も高さもマス目で数えられる。', '対角線 AC で、四角形を 2 つの三角形に切る。')
    s1 = step(1, 'AC で 2 つに切る', p('<span class="o">オレンジ：△ADC</span>、<span class="b">青：△AOC</span>') + calc([
        (r'\text{底辺}\ AC=3-(-3)=6', 'x の差（マス 6 こ）'),
        (r'\triangle ADC\ \text{の高さ}=12-3=9', 'D と AC の y の差'),
        (r'\triangle AOC\ \text{の高さ}=3-0=3', 'AC と O の y の差'),
    ]), f3t(4), 64)
    s2 = step(2, '2 つの面積をたす', calc([
        (r'\triangle ADC=\dfrac{6\times9}{2}=27', ''),
        (r'\triangle AOC=\dfrac{6\times3}{2}=9', ''),
        (r'27+9=\hl{36}', ''),
    ]))
    k = kotae(m('36'), marks=[('⑳', '3'), ('㉑', '6')])
    x = machigai([('△ADC の高さを 12 にする', 'AC（y＝3）からの高さ → 12−3＝9')])
    return problem([h, d, f, s1, s2, k, x])


def fig_half():
    s = ''
    sq = [(20, 20), (140, 20), (140, 140), (20, 140)]
    c = (80, 80)
    s += poly([(20, 20), (140, 20), (140, 62), (20, 98)], '#ffe0b2', 'none', 0)
    s += poly([(20, 98), (140, 62), (140, 140), (20, 140)], '#bbdefb', 'none', 0)
    s += poly(sq, 'none', '#000', 2)
    s += line((20, 98), (140, 62), RED, 2.6) + line((50, 20), (110, 140), '#888', 1.4, '4,3') + line((20, 50), (140, 110), '#888', 1.4, '4,3')
    s += dot(c, 5, RED) + text((c[0] + 12, c[1] + 12), 'まん中', 11, RED, 'start', 'bold')
    return svg(160, 160, s)


def p34():
    h = head('大問3 (4)', '正方形を半分にする直線')
    h += mondai('(4) 点 D を通り，正方形 OABC の面積を 2 等分する直線の方程式を求めよ。')
    h += yaru('D を通って、正方形をちょうど半分（同じ面積 2 つ）に切る直線の式を求める。')
    d = dougu('正方形を半分にする直線', row(p('正方形の<b>まん中の点</b>（対角線が交わる点）を通る直線は、どんな向きでも面積をちょうど半分にする。')
                                     + p('右の図：赤い線で切ると、オレンジと青は同じ面積（まん中を中心に半回転すると重なる）。'), fig_half()) + LINE)
    f = first('D は正方形の外にあるので、D だけでは直線が決まらない。「まん中の点」を通ればよいので、D とまん中の 2 点で直線が決まる。', '正方形のまん中の点 M を見つける。')
    s1 = step(1, 'まん中の点 M', calc([(r'M(0,\ 3)', 'OB（0 から 6）のまん中')]))
    s2 = step(2, 'D と M を通る直線の傾き', p('D から M へ：<span class="g"><b>右へ 6</b></span>、<span class="o">下へ 9</span>。') + calc([
        (r'a=\dfrac{-9}{6}=\hl{-\dfrac{3}{2}}', '上へ進む数 を 右へ進む数 でわる（下がるので −）'),
        (r'b=\hl{3}', 'M(0, 3) は y 軸の上の点'),
        (r'y=-\dfrac{3}{2}x+3', ''),
    ]), f3t(5), 70)
    k = kotae(m(r'y=-\dfrac{3}{2}x+3'), marks=[('㉒', '2'), ('㉓', '3'), ('㉔', '3')])
    x = machigai([('D と B（や O）を通る直線にする', '半分にするのは「まん中の点」を通る直線'),
                  ('傾きを \\(-\\dfrac{9}{6}\\) のままにする', '約分して \\(-\\dfrac{3}{2}\\)')])
    return problem([h, d, f, s1, s2, k, x])


# ====================== 大問4 ======================
Q4 = '右の図のように，∠A＝90° の直角三角形 ABC があり，斜辺 BC 上に中心をもつ半円 O は他の 2 辺とそれぞれ接している。半円 O と辺 AB との接点を D，AB＝4，BC＝5 のとき，次の各問いに答えよ。'


def fig_345():
    k = 22
    A, B, C = (150, 150), (150, 150 - 3 * k), (150 + 4 * k, 150)
    # 縦 AB 側 3? ここでは「直角をはさむ 2 辺 3 と 4、斜辺 5」の絵
    A, B, C = (90, 110), (90, 110 - 3 * k), (90 + 4 * k, 110)
    s = poly([A, B, (B[0] - 3 * k, B[1]), (A[0] - 3 * k, A[1])], '#bbdefb', BLU, 1.6)
    s += poly([A, C, (C[0], C[1] + 4 * k), (A[0], A[1] + 4 * k)], '#ffe0b2', ORG, 1.6)
    dx, dy = C[0] - B[0], C[1] - B[1]
    s += poly([B, C, (C[0] + dy * -1 * -1, C[1] - dx), (B[0] + dy, B[1] - dx)], '#ffcdd2', RED, 1.6)
    s += poly([A, B, C], '#fff', '#000', 2) + rightmark(A, B, C, 9)
    s += text((A[0] - 1.5 * k, A[1] - 1.5 * k), '3×3', 13, BLU, 'middle', 'bold') + text((A[0] - 1.5 * k, A[1] - 1.5 * k + 16), '＝9', 13, BLU, 'middle', 'bold')
    s += text((A[0] + 2 * k, A[1] + 2 * k), '4×4＝16', 13, ORG, 'middle', 'bold')
    s += text(((B[0] + C[0]) / 2 + dy / 2, (B[1] + C[1]) / 2 - dx / 2), '5×5＝25', 13, RED, 'middle', 'bold')
    s += text((A[0] + 10, (A[1] + B[1]) / 2), '3', 14, '#000', 'start', 'bold') + text(((A[0] + C[0]) / 2, A[1] - 10), '4', 14, '#000', 'middle', 'bold')
    s += text(((B[0] + C[0]) / 2 - 10, (B[1] + C[1]) / 2 + 10), '5', 14, RED, 'middle', 'bold')
    return svg(250, 210, s, cls='fig').replace('viewBox="0 0 250 210"', 'viewBox="-5 -75 250 280"')


def p41():
    h = daimon('大問4　直角三角形と半円') + head('大問4 (1)', '直角三角形の 3 つめの辺')
    h += mondai(Q4 + '<br>(1) 辺 AC の長さを求めよ。', OLD.f4(0), 60)
    h += yaru('直角三角形の 2 つの辺（4 と 5）から、残りの辺 AC の長さを出す。')
    d = dougu('三平方の定理', p('直角三角形では、直角をはさむ 2 辺をそれぞれ 2 乗してたすと、<b>いちばん長い辺（斜辺）の 2 乗</b>になる。')
              + p('右の図：小さい正方形 2 つ（9 と 16）をたすと、大きい正方形（25）になる。') + calc([(r'9+16=25', '')]), fig_345(), 52)
    f = first('直角三角形で 2 つの辺がわかっているときは、三平方の定理で 3 つめの辺が出る。まず「いちばん長い辺（斜辺）」がどれかを見る。',
              '直角（∠A）の向かい側の辺 BC が斜辺だと確かめる。')
    s1 = step(1, '三平方の定理に入れる', calc([
        (r'AB^2+AC^2=BC^2', 'BC が斜辺（直角 A の向かい側）'),
        (r'4\times4+AC^2=5\times5', ''),
        (r'16+AC^2=25', ''),
        (r'AC^2=25-16=\hl{9}', '16 を右へ（−16）'),
        (r'AC=\hl{3}', '2 回かけて 9 になる数は 3'),
    ]))
    k = kotae(m('AC=3'), marks=[('㉕', '3')])
    x = machigai([('4×4＋5×5＝41 として \\(AC=\\sqrt{41}\\)', '5 は斜辺 → 25−16 でひく')])
    return problem([h, d, f, s1, k, x])


def f4area(st):
    G4, P4 = OLD.G4, OLD.P4
    P = {k: G4(v) for k, v in P4.items()}
    O = P['O']
    s = ''
    if st == 1:
        s += poly([P['A'], P['B'], O], '#bbdefb', BLU, 1.6, 0.8) + poly([P['A'], O, P['C']], '#ffe0b2', ORG, 1.6, 0.8)
    s += poly([P['A'], P['B'], P['C']], 'none', '#000', 2) + rightmark(P['A'], P['B'], P['C'], 10)
    s += line(O, P['D'], RED, 2.6) + line(O, P['E'], RED, 2.6)
    s += rightmark(P['D'], P['B'], O, 8, RED) + rightmark(P['E'], P['C'], O, 8, RED)
    r = OLD.R4 * G4.k
    s += '<path d="M %.1f %.1f A %.1f %.1f 0 0 1 %.1f %.1f" fill="none" stroke="#777" stroke-width="1.4"/>' % (O[0] - r, O[1], r, r, O[0] + r, O[1])
    if st == 1:
        s += line(P['A'], O, '#000', 1.4, '4,3')
    s += dot(O) + text((O[0], O[1] + 15), 'O', 15, '#000', 'middle', 'bold')
    cen = G4((2.5, 0.9))
    from nl import lab as _lab
    for kk in 'ABCDE':
        s += _lab(P[kk], kk, cen if kk in 'ABC' else O, 13)
    s += text(lerp(O, P['D'], 0.5), 'r', 17, RED, 'middle', 'bold').replace('x="', 'dx="10" x="')
    s += text(lerp(O, P['E'], 0.5), 'r', 17, RED, 'middle', 'bold').replace('x="', 'dx="-12" x="')
    qa = lerp(P['A'], P['B'], 0.72)
    qc = lerp(P['A'], P['C'], 0.25)
    s += text((qa[0] - 10, qa[1] - 13), 'AB＝4', 13, NAVY, 'middle', 'bold')
    s += text((qc[0] + 26, qc[1] - 8), 'AC＝3', 13, NAVY, 'middle', 'bold')
    return G4.svg(s)


def p42():
    h = head('大問4 (2)', '半円の半径 OD')
    h += mondai('(2) 線分 OD の長さを求めよ。', OLD.f4(0), 52)
    h += yaru('半円の半径 OD（r とする）の長さを求める。')
    d = dougu('接線と半径・三角形の面積', p('円の<b>接線</b>と、接点を通る<b>半径</b>は、<span class="r">直角（90°）</span>に交わる。→ OD⊥AB、OE⊥AC（E は AC との接点）')
              + calc([(r'\text{三角形の面積}=\dfrac{\text{底辺}\times\text{高さ}}{2}', '')]))
    f = first('OD と OE はどちらも半径 r で、辺 AB・AC に直角。だから「AB を底辺にしたときの高さ」「AC を底辺にしたときの高さ」がどちらも r になる。面積の式に r を入れられる。',
              '三角形 ABC を、A と O を結ぶ線で 2 つの三角形に切る。')
    s1 = step(1, '半径は辺に直角', p('OD⊥AB、OE⊥AC。OD＝OE＝<b class="r">r</b>（どちらも半径）。'), f4area(0), 66)
    s2 = step(2, '2 つの三角形に切る', p('<span class="b">青：△ABO</span>（底辺 AB＝4、高さ OD＝r）')
              + p('<span class="o">オレンジ：△ACO</span>（底辺 AC＝3、高さ OE＝r）')
              + calc([(r'\triangle ABO=\dfrac{4\times r}{2}=2r', ''), (r'\triangle ACO=\dfrac{3\times r}{2}', '')]), f4area(1), 66)
    s3 = step(3, '大きい三角形 ABC の面積', calc([(r'\triangle ABC=\dfrac{4\times3}{2}=\hl{6}', '直角三角形：底辺 AC＝3、高さ AB＝4')]))
    s4 = step(4, '青 ＋ オレンジ ＝ 全体 の式をとく', calc([
        (r'2r+\dfrac{3r}{2}=6', '青 ＋ オレンジ ＝ △ABC'),
        (r'4r+3r=12', '全部に 2 をかけて、分数をなくす'),
        (r'7r=12', ''),
        (r'r=\hl{\dfrac{12}{7}}', '両方を 7 でわる'),
    ]))
    k = kotae(m(r'OD=\dfrac{12}{7}'), marks=[('㉖', '7'), ('㉗', '1'), ('㉘', '2')])
    x = machigai([('O を BC のまん中だと思って OD を出す', 'O はまん中ではない。面積の式で求める'),
                  ('2 をかけるとき、6 にかけわすれる', '＝の左も右も全部に 2 をかける → 12')])
    return problem([h, d, f, s1, s2, s3, s4, k, x])


def fig_quarter():
    c, r = (20, 110), 90
    s = '<path d="M %d %d L %d %d A %d %d 0 0 1 %d %d Z" fill="#bbdefb" stroke="%s" stroke-width="2"/>' % (c[0], c[1], c[0], c[1] - r, r, r, c[0] + r, c[1], BLU)
    s += '<path d="M %d %d A %d %d 0 1 1 %d %d" fill="none" stroke="#999" stroke-width="1.4" stroke-dasharray="4,3"/>' % (c[0] + r, c[1], r, r, c[0], c[1] - r)
    s += rightmark(c, (c[0], 0), (200, c[1]), 10) + text((c[0] + 40, c[1] - 30), '90°', 13, BLU, 'middle', 'bold')
    return svg(130, 130, s).replace('viewBox="0 0 130 130"', 'viewBox="-75 15 205 190"')


def p43():
    h = head('大問4 (3)', '影の部分の面積')
    h += mondai('(3) 辺 AB，辺 AC と半円 O で囲まれた影のついた部分の面積を求めよ。', OLD.f4(0), 52)
    h += yaru('影の部分を「正方形 − おうぎ形」の<b>ひき算</b>で求めて、答えの形 □（□ − □π）にする。')
    d = dougu('おうぎ形の面積', row(calc([(r'\text{円}=\pi\times r\times r', ''), (r'90^\circ\ \text{のおうぎ形}=\text{円}\times\dfrac{1}{4}', '90° は 360° の 4 分の 1')]), fig_quarter()))
    f = first('影の部分は、まっすぐな線と曲がった線でできていて、そのままでは面積が出せない。正方形（出せる）から おうぎ形（出せる）をひけば残る。',
              '影の部分を、正方形とおうぎ形に分けて見る。')
    s1 = step(1, '正方形 − おうぎ形 ＝ 影', p('<span class="hlx">黄：正方形 ADOE</span>（4 つの角が全部 90°、OD＝OE）から、<span class="b">青：おうぎ形 ODE</span>（中心角 90°）をひく。'), OLD.f4(3), 66)
    s2 = step(2, 'それぞれの面積', calc([
        (r'\text{正方形}=\dfrac{12}{7}\times\dfrac{12}{7}=\hl{\dfrac{144}{49}}', '1 辺は r＝\\(\\dfrac{12}{7}\\)'),
        (r'\text{おうぎ形}=\pi\times\dfrac{12}{7}\times\dfrac{12}{7}\times\dfrac{1}{4}', '円の 4 分の 1'),
        (r'=\hl{\dfrac{144}{49}\times\dfrac{1}{4}\pi}', ''),
    ]))
    s3 = step(3, 'ひき算して、答えの形にする', calc([
        (r'\BA{\dfrac{144}{49}}-\BA{\dfrac{144}{49}}\times\dfrac14\pi', '<span class="b">青いはこ</span>が 2 つの式に入っている'),
        (r'=\BA{\dfrac{144}{49}}\times\left(1-\dfrac14\pi\right)', 'はこを前に出す（くくる）'),
    ]) + p(r'はこを「りんご 1 こ」と思うと：りんご − りんご × \(\dfrac14\pi\) ＝ りんご ×\(\left(1-\dfrac14\pi\right)\)'))
    k = kotae(m(r'\dfrac{144}{49}\left(1-\dfrac{1}{4}\pi\right)'),
              marks=[('㉙', '4'), ('㉚', '9'), ('㉛', '1'), ('㉜', '4'), ('㉝', '4'), ('㉞', '1'), ('㉟', '4'), ('㊱', '1')])
    x = machigai([('おうぎ形を半円（180°）で計算する', '影の横は 90° のおうぎ形だけ'),
                  ('( ) の中を 1 ではなく 0 にする', '\\(\\dfrac{144}{49}\\) を前に出すと、1 が残る')])
    return problem([h, d, f, s1, s2, s3, k, x])


PROBS = [p11(), p12(), p13(), p14(), p15(), p21(), p22(), p23(), p24(), p25(), p31(), p32(), p33(), p34(), p41(), p42(), p43()]
