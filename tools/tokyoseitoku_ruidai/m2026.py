# -*- coding: utf-8 -*-
"""東京成徳大深谷 2026年度 数学 類題プリント（大問1〜5）  python3 m2026.py [番号...]"""
import sys, itertools
from mfigs import *   # noqa

Y = '2026'


# ============================ 大問1 ============================
def d1():
    A = [
        q('A1', r'\(x=6+\sqrt2,\ y=6-\sqrt2\) のとき，\(x^2-y^2\) の値を求めなさい。', h=55),
        q('A2', '右の直方体 ABCD-EFGH で，辺 AB とねじれの位置にある辺は何本ありますか。', h=55, fig=fig_cuboid(), figw=58),
    ]
    AANS = [
        ak('A1', m(r'24\sqrt2'), step(1, '先に因数分解する', calc([(r'x^2-y^2=(x+y)(x-y)', '2乗 − 2乗')]))
           + step(2, 'x＋y と x−y を計算する', calc([
               (r'x+y=(6+\sqrt2)+(6-\sqrt2)=12', '＋√2 と −√2 が消える'),
               (r'x-y=(6+\sqrt2)-(6-\sqrt2)', ''),
               (r'=6+\sqrt2-6+\sqrt2=2\sqrt2', 'かっこの前が − → 中の符号が両方かわる')]))
           + step(3, 'かける', calc([(r'12\times2\sqrt2=24\sqrt2', '')]))
           + mi(r'そのまま \(x^2\) と \(y^2\) を計算すると長くなり、まちがえやすい。先に (x＋y)(x−y) にする。')),
        ak('A2', '4本', step(1, 'AB と交わる辺を消す', '<p>A か B を通る辺（AD，AE，BC，BF）は AB と交わる → 消す（灰色）。</p>')
           + step(2, 'AB と平行な辺を消す', '<p>DC，EF，HG は AB と平行 → 消す（灰色）。</p>')
           + step(3, '残りがねじれの位置', '<p><span class="o">CG，DH，EH，FG</span> の <b>4本</b>。</p>',
                  fig_cuboid(red=('AB',), org=('CG', 'DH', 'HE', 'FG'), gray=('AD', 'DA', 'AE', 'BC', 'BF', 'CD', 'EF', 'GH')), 58)
           + mi('平行な辺もねじれの位置に数えない。「交わらない」かつ「平行でない」の両方。')),
    ]
    Bq = [q('B', '次の問いに答えなさい。', [
        (r'(1)　\(-9+24\div(-6)\) を計算しなさい。', 16),
        (r'(2)　\(a-2b+\dfrac{1}{2}(3a+2b)\) を計算しなさい。', 18),
        (r'(3)　\(a^2b\div6ab^2\times(-18b)\) を計算しなさい。', 18),
        (r'(4)　\((\sqrt6+2)(\sqrt6-3)\) を計算しなさい。', 18),
        (r'(5)　2次方程式 \(x^2-4x-3=0\) を解きなさい。', 24),
    ]), q('B', '（つづき）', [
        (r'(6)　① \(5x^2-5y^2\) を因数分解しなさい。', 16),
        (r'　　② \(x=\sqrt3+2,\ y=\sqrt3-2\) のとき，\(5x^2-5y^2\) の値を求めなさい。', 26),
        (r'(7)　定価 \(x\) 円の品物を 3 割引きで買ったところ，代金は 840 円でした。このとき，\(x\) の値を求めなさい。ただし，消費税は考えないものとします。', 30),
        ('(8)　右の三角柱 ABC-DEF で，直線 AB とねじれの位置にある直線を，次のア〜クから全て選びなさい。<br>'
         'ア 直線AC　イ 直線BC　ウ 直線AD　エ 直線BE　オ 直線CF　カ 直線DE　キ 直線EF　ク 直線FD<div style="width:55mm;margin:1mm auto 0">%s</div>' % fig_prism(), 14),
    ])]
    BANS = [
        ak('(1)', m('-13'), calc([(r'-9+24\div(-6)', 'わり算を先に'), (r'=-9+(-4)', '24÷(−6)＝−4'), (r'=-13', '同じ符号どうし：9＋4＝13、− をつける')])
           + mi('左から順に −9＋24＝15 としない。÷ が先。')),
        ak('(2)', m(r'\dfrac{5}{2}a-b'), calc([
            (r'a-2b+\dfrac{1}{2}(3a+2b)', ''),
            (r'=a-2b+\dfrac{3}{2}a+b', r'\(\frac{1}{2}\) を 3a と 2b の両方にかける（2b の半分は b）'),
            (r'=\dfrac{2}{2}a+\dfrac{3}{2}a-2b+b', 'a は分母 2 にそろえて \\(\\frac{2}{2}a\\)'),
            (r'=\dfrac{5}{2}a-b', '2＋3＝5、−2b＋b＝−b')])),
        ak('(3)', m('-3a'), '<p>− は 1 個 → 答えは −。÷ のうしろ（6ab²）だけ分母へ。</p>' + calc([
            (r'=-\dfrac{a\times a\times b\times18\times b}{6\times a\times b\times b}', 'かけ算の形にばらす'),
            (r'=-\dfrac{\cancel{a}\times a\times\cancel{b}\times\overset{3}{\cancel{18}}\times\cancel{b}}{\cancel{6}\times\cancel{a}\times\cancel{b}\times\cancel{b}}', '18÷6＝3、a・b・b を消す'),
            (r'=-3a', '')])),
        ak('(4)', m(r'-\sqrt6'), calc([
            (r'(\sqrt6+2)(\sqrt6-3)', ''),
            (r'=\sqrt6\times\sqrt6+\sqrt6\times(-3)+2\times\sqrt6+2\times(-3)', '4 回かける'),
            (r'=6-3\sqrt6+2\sqrt6-6', '√6×√6＝6'),
            (r'=-\sqrt6', '6−6＝0、−3√6＋2√6＝−1√6')])),
        ak('(5)', m(r'x=2\pm\sqrt7'), '<div class="sflex"><div>%s</div><div class="stx"><p>どちらも −4 にならない → 解の公式</p></div></div>' % pairs(-3, -4, [(1, -3), (-1, 3)])
           + calc([(r'x=\dfrac{-(-4)\pm\sqrt{(-4)^2-4\times1\times(-3)}}{2\times1}', 'a＝1，b＝−4，c＝−3'),
                   (r'=\dfrac{4\pm\sqrt{16+12}}{2}=\dfrac{4\pm\sqrt{28}}{2}', '')])
           + '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (ladder(28, [2, 2]), calc([
               (r'\sqrt{28}=2\sqrt7', ''), (r'x=\dfrac{4\pm2\sqrt7}{2}=\dfrac{4}{2}\pm\dfrac{2\sqrt7}{2}', '分子を 2 つに分ける'), (r'=2\pm\sqrt7', '')])) + LADDER_NOTE
           + mi(r'\(\dfrac{4\pm2\sqrt7}{2}=2\pm2\sqrt7\) としない。分子の 2 つの項を両方 2 でわる。')),
        ak('(6)', '① ' + m('5(x+y)(x-y)') + '　② ' + m(r'40\sqrt3'), calc([
            (r'5x^2-5y^2=5(x^2-y^2)=5(x+y)(x-y)', '① 5 でくくってから 2乗 − 2乗'),
            (r'x+y=(\sqrt3+2)+(\sqrt3-2)=2\sqrt3', '② ＋2 と −2 が消える'),
            (r'x-y=\sqrt3+2-\sqrt3+2=4', 'かっこの前の − で −2 が ＋2 に'),
            (r'5\times2\sqrt3\times4=40\sqrt3', '①の形に入れる')])),
        ak('(7)', m('x=1200'), calc([
            (r'x\times0.7=840', '3 割引き → 払うのは残りの 7 割（0.7 倍）'),
            (r'x=\dfrac{840}{0.7}=\dfrac{8400}{7}', '分母と分子を 10 倍'),
            (r'=1200', '8400÷7＝1200')]) + '<p class="g">確かめ：1200×0.7＝840 ○</p>' + mi('x−0.3＝840 としない。3 割は「定価の 0.3 倍」。')),
        ak('(8)', 'オ，キ，ク', '<div class="sflex"><div class="stx"><p>① A か B を通る直線（AC，BC，AD，BE）は AB と交わる → ×</p>'
           '<p>② DE は AB と平行（向かい合う面の同じ向きの辺）→ ×</p><p>③ 残った <span class="o">CF，EF，FD</span> がねじれの位置。</p></div>'
           '<div class="sfig" style="width:55mm">%s</div></div>' % fig_prism(red=('AB',), org=('CF', 'EF', 'FD'), gray=('CA', 'BC', 'AD', 'BE', 'DE'))
           + mi('DE を入れない。平行な直線はねじれの位置ではない。')),
    ]
    return dict(year=Y, dai='大問1', title='小問集合（計算・方程式・空間図形）',
                kata='① ÷ が先、＋− があと ② 分数をかっこの中の全部にかける ③ √ は 4 回かけて展開 ④ 因数分解できない2次方程式は解の公式 '
                     '⑤ 式の値は「因数分解してから代入」 ⑥ ○割引き＝(10−○)割をかける ⑦ ねじれの位置＝交わらない・平行でない',
                A=A, AANS=AANS, B=Bq, BANS=BANS, btime='目標 15分（本番の大問1と同じ8問）')


# ============================ 大問2 ============================
def ratio4(w, n):
    return ratio(w, n)


def d2():
    A = [
        q('A1', '袋の中に，白と赤の玉が合わせて 800 個入っています。この袋から無作為に 40 個取り出したところ，赤い玉は 9 個でした。袋の中の赤い玉はおよそ何個と考えられますか。', h=50),
        q('A2', r'1 個 120 円のりんごと 1 個 80 円のみかんを合わせて 15 個買ったところ，代金は 1400 円でした。りんごを \(x\) 個，みかんを \(y\) 個として連立方程式をつくり，それぞれの個数を求めなさい。', h=70),
    ]
    AANS = [
        ak('A1', 'およそ 180 個', step(1, '言葉の比の下に、単位つきの数の比を書く', ratio(['取り出した全部', '取り出した赤', '袋の全部', '袋の赤'], ['40 個', '9 個', '800 個', '<span class="r">x 個</span>'])
           + '<p class="g">左右とも「全部：赤」の順にそろえる。</p>')
           + step(2, '比の式を解く', calc([(r'40:9=800:x', ''), (r'40\times x=9\times800', '外側どうし ＝ 内側どうし'), (r'x=\dfrac{7200}{40}=180', '両辺を 40 でわる')]))
           + mi('40：9＝x：800 のように順番をずらさない。言葉の比を先に書く。')),
        ak('A2', 'りんご 5 個，みかん 10 個', step(1, '表に整理して式にする', '<table class="grid"><tr><th></th><th>りんご</th><th>みかん</th><th>合計</th></tr>'
           '<tr><th>個数</th><td>\\(x\\)</td><td>\\(y\\)</td><td>15</td></tr><tr><th>代金</th><td>\\(120x\\)</td><td>\\(80y\\)</td><td>1400</td></tr></table>'
           + calc([(r'x+y=15', '個数 …①'), (r'120x+80y=1400', '代金 …②')]))
           + step(2, '①を 80 倍して、②からひく', hissan([
               dict(lab='②', t=['120x', '+80y', '=', '1400']),
               dict(lab='①×80', op='-)', t=['80x', '+80y', '=', '1200']),
               dict(line=True, t=['40x', '', '=', '200'])]) + calc([(r'x=\dfrac{200}{40}=5', ''), (r'5+y=15,\ y=10', '①に代入')]))
           + '<p class="g">確かめ：120×5＋80×10＝600＋800＝1400 ○</p>'),
    ]
    Bq = [q('B', '黒と白の碁石が合わせて 600 個あります。次の問いに答えなさい。', [
        ('(1)　600 個の中から無作為に 30 個取り出したところ，黒い碁石は 7 個でした。黒い碁石の数として最も適当なものを選びなさい。<br>'
         '<span class="choice"><span>ア およそ 120 個</span><span>イ およそ 140 個</span><span>ウ およそ 160 個</span><span>エ およそ 180 個</span></span>', 40),
        (r'(2)　黒い碁石は 1 個 3 g，白い碁石は 1 個 5 g で，600 個全部の重さは 2700 g でした。<br>①　黒い碁石を \(x\) 個，白い碁石を \(y\) 個として，連立方程式をつくりなさい。', 30),
        ('　　②　①の連立方程式を解いて，黒い碁石と白い碁石の数をそれぞれ求めなさい。', 60),
    ])]
    BANS = [
        ak('(1)', 'イ', ratio(['取り出した全部', '取り出した黒', '全体', '全体の黒'], ['30 個', '7 個', '600 個', '<span class="r">x 個</span>'])
           + calc([(r'30:7=600:x', ''), (r'30\times x=7\times600', '外側どうし ＝ 内側どうし'), (r'x=\dfrac{4200}{30}=140', '')]) + '<p>およそ 140 個 → <b>イ</b></p>'),
        ak('(2)①', m(r'\begin{cases}x+y=600\\3x+5y=2700\end{cases}'), '<table class="grid"><tr><th></th><th>黒</th><th>白</th><th>合計</th></tr>'
           '<tr><th>個数</th><td>\\(x\\)</td><td>\\(y\\)</td><td>600</td></tr><tr><th>重さ</th><td>\\(3x\\)</td><td>\\(5y\\)</td><td>2700</td></tr></table>'
           + mi('重さの式の右辺を 600 にしない。重さの合計は 2700 g。')),
        ak('(2)②', '黒 150 個，白 450 個', step(1, '①を 3 倍して x をそろえる', hissan([
            dict(lab='①', t=['x', '+y', '=', '600']), dict(mul=True, t=[r'\times3', r'\times3', '', r'\times3']), dict(lab='①×3', t=['3x', '+3y', '=', '1800'])]))
           + step(2, '縦に並べてひく', hissan([
               dict(lab='②', t=['3x', '+5y', '=', '2700']), dict(lab='①×3', op='-)', t=['3x', '+3y', '=', '1800']), dict(line=True, t=['', '2y', '=', '900'])])
               + calc([(r'y=\dfrac{900}{2}=450', ''), (r'x+450=600,\ x=150', '①に代入')]))
           + '<p class="g">確かめ：3×150＋5×450＝450＋2250＝2700 ○　（(1) の「およそ 140 個」にも近い）</p>'),
    ]
    return dict(year=Y, dai='大問2', title='標本調査・連立方程式',
                kata='① 標本調査は「言葉の比」の下に「単位つきの数の比」を書き、外側どうし＝内側どうし ② 連立方程式は「個数」と「代金（重さ）」の2行の表から式を2本 ③ 係数をそろえて筆算でひく',
                A=A, AANS=AANS, B=Bq, BANS=BANS, btime='目標 10分', atime='目標 各4分')


# ============================ 大問3 ============================
R6 = range(1, 7)


def d3():
    A = [
        q('A1', '1〜5 の数字が書かれた 5 個の玉が袋に入っています。1 個取り出して数字を a とし，玉を<b>戻さずに</b> 2 個目を取り出して数字を b とします。a＋b が偶数になる確率を求めなさい。', h=60),
        q('A2', '1〜6 の数字が書かれた 6 個の玉が袋に入っています。1 個取り出して数字を a とし，玉を<b>戻して</b>よく混ぜてから 2 個目を取り出し，数字を b とします。a×b が 12 以上になる確率を求めなさい。', h=70),
    ]
    t1, c1, n1 = tree(range(1, 6), lambda a: [b for b in range(1, 6) if b != a], lambda a, b: (a + b) % 2 == 0, cols=3, rh=19, fs=15, leaf=lambda a, b: '%d' % (a + b))
    g2, c2 = grid_table(R6, R6, 'a＼b', lambda a, b: a * b, lambda a, b: a * b >= 12, fs=11)
    AANS = [
        ak('A1', frac_ans(c1, n1), '<div style="width:150mm;margin:auto">%s</div>' % t1
           + '<p>戻さないので 2 個目は 1 個目とちがう数だけ。全部は 5×4＝<b>%d通り</b>。右の数は a＋b、偶数に<span class="r">○</span> → <b>%d通り</b>。</p>' % (n1, c1)
           + kakuritsu(c1, n1) + mi('全部を 5×5＝25 にしない（同じ玉は 2 回出ない）。')),
        ak('A2', frac_ans(c2, 36), '<div class="sflex"><div>%s</div><div class="stx"><p>戻すので全部は 6×6＝<b>36通り</b>。各マスに a×b を書き、12 以上に<span class="r">○</span> → <b>%d個</b>。</p>%s</div></div>'
           % (g2.replace('class="grid"', 'class="grid sm"'), c2, kakuritsu(c2, 36))),
    ]
    Bq = [q('B', '1〜6 の数字が書かれた 6 個の玉が袋に入っています。次の問いに答えなさい。', [
        ('(1)　1 個取り出して数字を a とし，玉を戻さずに 2 個目を取り出して数字を b とします。a＋b＝7 となる確率を求めなさい。', 55),
        ('(2)　1 個取り出して数字を a とし，玉を戻してよく混ぜてから 2 個目を取り出し，数字を b とします。a² が 5b より大きくなる確率を求めなさい。', 70)])]
    tb, cb, nb = tree(R6, lambda a: [b for b in R6 if b != a], lambda a, b: a + b == 7, cols=3, rh=15, fs=13, leaf=lambda a, b: '%d' % (a + b))
    gb, gc = grid_table(R6, R6, 'a＼b', lambda a, b: '%d<br><span style="font-size:9pt;color:#1f6fb5">%d</span>' % (a * a, 5 * b), lambda a, b: a * a > 5 * b, fs=10)
    BANS = [
        ak('(1)', frac_ans(cb, nb), '<div style="width:150mm;margin:auto">%s</div>' % tb
           + '<p>戻さない → 全部 6×5＝<b>30通り</b>。a＋b＝7 は<span class="r">○</span>の <b>6通り</b>（1と6、2と5、3と4 をどちらの順でも）。</p>' + kakuritsu(cb, nb)),
        ak('(2)', frac_ans(gc, 36), '<div class="sflex"><div>%s</div><div class="stx"><p>各マスの上に a²、下に<span class="b">青で 5b</span> を書いてくらべる。</p>'
           '<p>a² のほうが大きいマスに<span class="r">○</span> → <b>%d個</b>。</p>%s%s</div></div>' % (gb.replace('class="grid"', 'class="grid sm"'), gc, kakuritsu(gc, 36), mi('「より大きい」は等しいときをふくまない。'))),
    ]
    return dict(year=Y, dai='大問3', title='確率（玉の取り出し）',
                kata='① <b>戻さない</b> → 全部は 6×5＝30通り。樹形図を全部書く ② <b>戻す</b> → 全部は 6×6＝36通り。6×6の表の各マスに値を書き、条件に合う数に赤○ ③ 確率＝○の数÷全部の数を分数で',
                A=A, AANS=AANS, B=Bq, BANS=BANS, btime='目標 8分')


# ============================ 大問4 ============================
def d4():
    A = [
        q('A1', '△ABC と △DEF で，AB：DE＝2：3，BC：EF＝2：3，∠B＝∠E です。このとき △ABC∽△DEF を示すのに使う相似条件を答えなさい。', h=30),
        q('A2', '△ABC∽△DEF で，AB＝6 cm，BC＝8 cm，DE＝9 cm です。EF の長さを求めなさい。', h=45),
    ]
    AANS = [
        ak('A1', '2組の辺の比とその間の角がそれぞれ等しい', '<p>比が等しいのは AB：DE と BC：EF の <b>2組の辺</b>。∠B と ∠E は、その 2 辺（AB と BC、DE と EF）に<b>はさまれた角</b>。</p>'
           + mi('「3組の辺の比」としない。わかっているのは 2 組だけ。')),
        ak('A2', '12 cm', '<p>対応する辺：AB↔DE、BC↔EF。</p>' + calc([(r'AB:DE=BC:EF', ''), (r'6:9=8:EF', ''), (r'6\times EF=9\times8', '外側どうし ＝ 内側どうし'), (r'EF=\dfrac{72}{6}=12', '')])),
    ]
    Bq = [q('B', '右の図のように，1 辺 12 cm の正三角形 ABC の辺 BC 上に点 P，辺 AC 上に点 Q を，∠APQ＝60° となるようにとります。次の問いに答えなさい。', [
        ('(1)　△ABP∽△PCQ を次のように証明しました。ア，イ にあてはまる数や言葉を書きなさい。'
         '<span style="display:block;border:1px solid #999;padding:2px 6px;margin-top:3px;background:#fff">△ABP と △PCQ において，∠ABP＝∠PCQ＝60°…①<br>'
         '∠BAP＋∠BPA＝<b>ア</b>°，∠CPQ＋∠BPA＝<b>ア</b>° であるから，∠BAP＝∠CPQ…②<br>①，②より「<b>イ</b>」から，△ABP∽△PCQ</span>', 30),
        ('(2)　BP＝3 cm のとき，CQ の長さを求めなさい。', 50)], fig=eqtri(12, 3), figw=60)]
    BANS = [
        ak('(1)', 'ア　120　　イ　2組の角がそれぞれ等しい', step(1, '等しい角に印をつける', '<p>正三角形の角はどれも 60° → ∠ABP＝∠PCQ＝60°（青）。</p>', eqtri(12, 3, 1), 55)
           + step(2, 'ア：どちらも「□＋∠BPA＝120°」', calc([
               (r'\angle BAP+\angle BPA=180^\circ-60^\circ=120^\circ', '△ABP の内角の和から ∠ABP をひく'),
               (r'\angle CPQ+\angle BPA=180^\circ-60^\circ=120^\circ', 'B, P, C は一直線（180°）から ∠APQ をひく')]) + '<p>同じ ∠BPA に、たして 120° → <b>∠BAP＝∠CPQ</b>（オレンジ）</p>', eqtri(12, 3, 2), 55)
           + mi('イを「3組の角」としない。相似条件は「2組の角がそれぞれ等しい」。')),
        ak('(2)', m(r'\dfrac{9}{4}\ \text{cm}'), '<p>対応：A↔P（オレンジの角）、B↔C（60°）、P↔Q。</p>' + calc([
            (r'PC=12-3=9', 'BC＝12 から BP をひく'),
            (r'AB:PC=BP:CQ', '△ABP の辺 ： △PCQ の辺（同じ位置）'),
            (r'12:9=3:CQ', ''),
            (r'12\times CQ=9\times3', '外側どうし ＝ 内側どうし'),
            (r'CQ=\dfrac{27}{12}=\dfrac{9}{4}', '3 で約分')]) + '<div style="width:60mm;margin:auto">%s</div>' % eqtri(12, 3, 2, lens=[('A', 'B', '12', -14, 0), ('B', 'P', '3', 0, 16), ('P', 'C', '9', 0, 16), ('C', 'Q', 'CQ', 16, 4)])
           + mi('12：9＝CQ：3 のように対応をずらさない。同じ印の角の向かいの辺どうしを比にする。')),
    ]
    return dict(year=Y, dai='大問4', title='平面図形（正三角形と相似）',
                kata='① 2つの三角形をぬき出し、等しい角に同じ印 ② 60° の角が2つ → 残りは「□＋同じ角＝120°」 ③ 相似条件は「2組の角がそれぞれ等しい」 ④ 対応する辺で比の式を作り、外側どうし＝内側どうし',
                A=A, AANS=AANS, B=Bq, BANS=BANS, btime='目標 10分', atime='目標 各3分')


# ============================ 大問5 ============================
def fig5(t=None, mark=0):
    if mark == 2:
        pl = Plane(250, 300, -3.2, 4.8, -17.5, 18.5)
        pl.curve(lambda x: -x * x, -3.2, 4.3)
        pl.curve(lambda x: 3 * x + 4, -3.2, 4.6)
        pl.lab((4.3, 17.5), '①', size=16)
        pl.lab((3.3, -14.5), '②', size=16)
    else:
        pl = Plane(250, 290, -3.0, 2.8, -6.5, 12.5)
        pl.curve(lambda x: -x * x, -2.6, 2.6)
        pl.curve(lambda x: 3 * x + 4, -3.0, 2.8)
        pl.lab((2.6, 11.8), '①', -14, 0, size=16)
        pl.lab((2.5, -6.2), '②', -16, 0, size=16)
    tt = t if t else 1.4
    pl.seg((tt, 3 * tt + 4), (tt, -tt * tt), '#111', 1.8)
    pl.pt((tt, 3 * tt + 4), 'A', -12, -6)
    pl.pt((tt, -tt * tt), 'B', -14, 4)
    pl.pt((tt, 0), 'P', 12, -12)
    if mark == 1:
        pl.seg((0, 0), (tt, 3 * tt + 4), BLU, 2, '5,4')
        pl.seg((0, 0), (tt, -tt * tt), BLU, 2, '5,4')
        pl.seg((tt, 3 * tt + 4), (tt, -tt * tt), RED, 4)
        pl.seg((0, 0), (tt, 0), BLU, 4)
        pl.lab((tt, 3 * tt + 4), '(1, 7)', 34, 0, 15, RED, bold=True)
        pl.lab((tt, -tt * tt), '(1, −1)', 38, 4, 15, RED, bold=True)
    if mark == 2:
        pl.seg((0, 0), (tt, 3 * tt + 4), BLU, 2)
        pl.seg((0, 0), (tt, -tt * tt), BLU, 2)
        pl.seg((tt, 3 * tt + 4), (tt, 0), RED, 4)
        pl.seg((tt, 0), (tt, -tt * tt), ORG, 4)
        pl.lab((tt, 3 * tt + 4), 'A(4, 16)', -40, -2, 15)
        pl.lab((tt, -tt * tt), 'B(4, −16)', -44, 4, 15)
    return pl.svg()


def figA2():
    pl = Plane(240, 230, -4, 3.4, -1.5, 10.5)
    pl.curve(lambda x: x * x, -3.3, 3.2)
    pl.curve(lambda x: -x + 6, -4, 3.4)
    pl.pt((-3, 9), 'A(−3, 9)', 10, -12, size=14)
    pl.pt((2, 4), 'B(2, 4)', 26, -8, size=14)
    pl.pt((0, 6), 'C(0, 6)', 30, -2, size=14, c=RED)
    pl.poly([(pl.X(0), pl.Y(0)), (pl.X(-3), pl.Y(9)), (pl.X(0), pl.Y(6))], BLU, 1.5, '#bbdefb')
    pl.poly([(pl.X(0), pl.Y(0)), (pl.X(0), pl.Y(6)), (pl.X(2), pl.Y(4))], ORG, 1.5, '#ffe0b2')
    return pl.svg()


def d5():
    A = [
        q('A1', r'関数 \(y=2x^2\) で，\(x\) の値が 1 から 3 まで変化するときの変化の割合は，1 次関数 \(y=ax+1\) の変化の割合と等しくなります。\(a\) の値を求めなさい。', h=40),
        q('A2', r'放物線 \(y=x^2\) と直線 \(y=-x+6\) の交点を A，B とします（A の \(x\) 座標は負）。△OAB の面積を求めなさい。', h=70),
    ]
    AANS = [
        ak('A1', m('a=8'), koushiki(*HENKA) + calc([(r'2\times(1+3)', '比例定数 2、はじめの x と おわりの x をたす'), (r'=2\times4=8', '')])
           + '<p>1 次関数の変化の割合はいつも傾き → <b>a＝8</b></p>'),
        ak('A2', '15', step(1, '交点を求める', calc([(r'x^2=-x+6', 'y を消す'), (r'x^2+x-6=0', ''), (r'(x+3)(x-2)=0', 'かけて −6、たして 1 → 3 と −2'),
                                                  (r'x=-3,\ 2', 'A(−3, 9)、B(2, 4)')]), figA2(), 52)
           + step(2, 'y 軸で 2 つに分ける', '<p>直線と y 軸の交点 C(0, 6)。OC＝6 を共通の底辺にする。</p>' + calc([
               (r'\triangle OAC=6\times3\times\dfrac{1}{2}=9', '高さは A までの横のきょり 3'),
               (r'\triangle OBC=6\times2\times\dfrac{1}{2}=6', '高さは B までの横のきょり 2'),
               (r'9+6=15', '')]))),
    ]
    Bq = [q('B', r'右の図で，①は \(y=ax+4\)，②は \(y=-x^2\) のグラフです。次の問いに答えなさい。', [
        (r'(1)　\(x\) の値が \(-4\) から \(1\) まで変化するときの，①の変化の割合と②の変化の割合は等しくなります。\(a\) の値を求めなさい。', 35),
        (r'(2)　\(a\) を (1) で求めた値とします。\(x\) 軸上の点 P\((t,\ 0)\) を通り \(y\) 軸に平行な直線と ①，② の交点を A，B とします。\(t=1\) のとき，△OAB の面積を求めなさい。', 45),
        (r'(3)　(2) と同じ ①，②，点 P\((t,\ 0)\)（\(t>0\)），A，B で，△OAB が OA＝OB の二等辺三角形になるような \(t\) の値を求めなさい。', 60)], fig=fig5(), figw=52)]
    BANS = [
        ak('(1)', m('a=3'), calc([(r'(-1)\times\{(-4)+1\}', '②は y＝−1x²。はじめの x と おわりの x をたす'), (r'=(-1)\times(-3)=3', '− × − ＝ ＋')]) + '<p>①の変化の割合＝傾き a → <b>a＝3</b></p>'
           + mi(r'\(y=-x^2\) の比例定数を 1 にしない。−1。')),
        ak('(2)', '4', '<div class="sflex"><div class="stx">' + calc([
            (r'A:\ y=3\times1+4=7', 'A(1, 7)'), (r'B:\ y=-1^2=-1', 'B(1, −1)'), (r'AB=7-(-1)=8', '上の y − 下の y'),
            (r'\triangle OAB=8\times1\times\dfrac{1}{2}=4', '底辺 AB、高さ OP＝1')]) + '</div><div class="sfig" style="width:50mm">%s</div></div>' % fig5(1, 1)
           + mi('AB＝7−1＝6 としない。B の y はマイナス。')),
        ak('(3)', m('t=4'), '<div class="sflex"><div class="stx"><p>OP は AB に垂直。OA＝OB なら <b>P は AB の真ん中</b> → A の y ＋ B の y ＝ 0。</p>' + calc([
            (r'(3t+4)+(-t^2)=0', ''), (r'-t^2+3t+4=0', ''), (r't^2-3t-4=0', '両辺に −1 をかける')]) + '</div><div class="sfig" style="width:50mm">%s</div></div>' % fig5(4, 2)
           + pairs(-4, -3, [(1, -4), (-1, 4), (2, -2)]) + calc([(r'(t+1)(t-4)=0', '1 と −4 の組'), (r't=-1,\ 4', '')])
           + '<p>t＞0 なので <b>t＝4</b>　<span class="g">確かめ：A(4, 16)、B(4, −16) → P(4, 0) は真ん中 ○</span></p>' + mi('t＝−1 も答えにしない。条件 t＞0 を最後に見る。')),
    ]
    return dict(year=Y, dai='大問5', title='関数 y＝ax² と一次関数',
                kata='① y＝ax² の変化の割合＝a×(はじめの x＋おわりの x) ② 1次関数の変化の割合＝傾き ③ たての辺 AB を底辺、OP を高さ ④ OA＝OB → P は AB の真ん中 → y座標の和が 0',
                A=A, AANS=AANS, B=Bq, BANS=BANS, btime='目標 12分', atime='目標 各4分')


ALL = {1: ('sugaku-ruidai01', d1), 2: ('sugaku-ruidai02', d2), 3: ('sugaku-ruidai03', d3), 4: ('sugaku-ruidai04', d4), 5: ('sugaku-ruidai05', d5)}

if __name__ == '__main__':
    ks = [int(a) for a in sys.argv[1:]] or list(ALL)
    for k in ks:
        name, fn = ALL[k]
        render(fn(), os.path.join(os.environ.get('RUIDAI_OUT', '/home/claude/ruidai_out'), 'tokyoseitoku-%s-%s.pdf' % (Y, name)))
