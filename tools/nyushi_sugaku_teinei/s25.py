# -*- coding: utf-8 -*-
"""2025 公立 数学（学校選択）とてもていねいな解説：学校選択だけの問題"""
import os, sys
from tk import *
from tk import kotae, ref, big
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'nyushi_sugaku_2024_2025'))
import kit as KT  # noqa: E402
import y25s as S  # noqa: E402
import y25s2 as S2  # noqa: E402

D1 = '大問1　計算と小問'


def s1(no='⑴'):
    h = daimon(D1) + head('大問1 ' + no, '分数の式のひき算')
    h += mondai(r'\(\dfrac{2x-y}{3}-\dfrac{3x-2y}{4}\) を計算しなさい。（4点）')
    h += yaru('分母を<b>同じ数（12）</b>にそろえて 1 本の分数にし、上（分子）を計算する。')
    d = dougu('通分のきまり', p(r'分母に ×4 したら、<b>分子にも ×4</b>：\(\dfrac{2x-y}{3}=\dfrac{4(2x-y)}{12}\)')
              + p(r'ひくときは、うしろの分子を<b>( ) ごと</b>ひく：\(-3(3x-2y)\)'))
    f = first('分母が 3 と 4 でちがうと、たしたりひいたりできない。3 と 4 の両方でわれる 12 にそろえる。', '分母を 12 にする。')
    s1_ = step(1, '分母を 12 にそろえる', calc([
        (r'\dfrac{\ac{4}(2x-y)}{\ac{4}\times3}-\dfrac{\bc{3}(3x-2y)}{\bc{3}\times4}', '上にも下にも同じ数'),
        (r'=\dfrac{4(2x-y)-3(3x-2y)}{12}', '( ) をつけたまま 1 本に'),
    ], big=True))
    s2_ = step(2, '( ) をはずす', calc([
        (r'4(2x-y)=8x-4y', '4×2x、4×(−y)'),
        (r'-3(3x-2y)=-9x\hl{+6y}', '−3×(−2y) は −×− で ＋'),
    ], big=True))
    s3_ = step(3, 'x どうし、y どうしをまとめる', calc([
        (r'8x-9x=\hl{-x}', ''),
        (r'-4y+6y=\hl{+2y}', ''),
        (r'\dfrac{-x+2y}{12}', '分母はそのまま'),
    ], big=True))
    k = kotae(m(r'\dfrac{-x+2y}{12}'), [r'\(\dfrac{-x+2y}{12}\)'])
    x = machigai([('−3(3x−2y)＝−9x−6y', '−×− は ＋ → ＋6y'), ('分母をはらって −x＋2y と答える', '方程式ではないので、分母は残す')])
    return problem([h, d, f, s1_, s2_, s3_, k, x])


def s2(no='⑵'):
    h = head('大問1 ' + no, '式の値（くくってから入れる）')
    h += mondai(r'\(x=\sqrt6+2,\ y=\sqrt6-2\) のとき，\(3xy+6x-y-2\) の値を求めなさい。（4点）')
    h += yaru('式をかけ算の形にしてから、x と y の数を入れる。')
    d = dougu('共通なものでくくる', p(r'\(3xy+6x=3x(y+2)\)、\(-y-2=-(y+2)\)') + p(r'どちらにも \((y+2)\) → \((3x-1)(y+2)\)'))
    f = first(r'そのまま入れると √ のかけ算がたくさん出る。\(y+2\) は \(\sqrt6\) だけになるので、くくると計算がとても短くなる。', r'前の 2 つを \(3x\) でくくる。')
    s1_ = step(1, 'かけ算の形にする', calc([
        (r'\BA{3xy+6x}\BB{-y-2}', '青 2 つ、赤 2 つに分ける'),
        (r'=3x\hl{(y+2)}-\hl{(y+2)}', '青は 3x でくくる、赤は −1 でくくる'),
        (r'=(3x-1)(y+2)', '(y＋2) が共通'),
    ], big=True))
    s2_ = step(2, '3x−1 と y＋2 を計算', calc([
        (r'3x-1=3(\sqrt6+2)-1=3\sqrt6+6-1=\hl{3\sqrt6+5}', ''),
        (r'y+2=\sqrt6-2+2=\hl{\sqrt6}', '−2 と ＋2 が消える'),
    ]))
    s3_ = step(3, 'かける', calc([
        (r'(3\sqrt6+5)\times\sqrt6', ''),
        (r'=3\sqrt6\times\sqrt6+5\times\sqrt6', '( ) の 2 つにそれぞれかける'),
        (r'=3\times6+5\sqrt6=\hl{18+5\sqrt6}', '√6×√6＝6'),
    ], big=True))
    k = kotae(m(r'18+5\sqrt6'), [r'\(18+5\sqrt6\)'])
    x = machigai([('−y−2 を −(y−2) とくくる', '−(y＋2)。中の符号が反対になる'), (r'\(3\sqrt6\times\sqrt6=3\sqrt{36}\) で止める', '√6×√6＝6 → 18')])
    return problem([h, d, f, s1_, s2_, s3_, k, x])


def s3(no='⑶'):
    h = head('大問1 ' + no, '2次方程式（同じかたまりでくくる）')
    h += mondai(r'2次方程式 \(4x(x-3)=(x-3)^2\) を解きなさい。（4点）')
    h += yaru('右を左へうつして、どちらにもある <b>(x−3)</b> でくくり、「かけて 0」の形にする。')
    d = dougu('かけて 0 のきまり', p(r'\(A\times B=0\) なら、<b>A＝0 か B＝0</b>'))
    f = first('(x−3) が左にも右にもある。(x−3) を A と見ると、4xA＝A² の形。くくれば「かけて 0」になる。', '右を左へうつす。')
    s1_ = step(1, '右を左へ', calc([(r'4x\BA{(x-3)}-\BA{(x-3)}^2=0', '青いかたまりが 2 つ')], big=True))
    s2_ = step(2, '(x−3) でくくる', calc([
        (r'\BA{(x-3)}\{4x-\BA{(x-3)}\}=0', '前に 1 つ出す'),
        (r'(x-3)(4x-x\hl{+3})=0', '−( ) をはずすと符号が反対'),
        (r'(x-3)(3x+3)=0', ''),
    ], big=True))
    s3_ = step(3, 'かけて 0 → どちらかが 0', calc([(r'x-3=0\ \to\ x=\hl{3}', ''), (r'3x+3=0\ \to\ 3x=-3\ \to\ x=\hl{-1}', '')], big=True))
    k = kotae(m(r'x=3,\ -1'), [r'\(x=3,\ x=-1\)'])
    x = machigai([('両辺を (x−3) でわる', 'わると x＝3 が消える。くくる'), ('4x−(x−3)＝3x−3', '−(−3)＝＋3')])
    return problem([h, d, f, s1_, s2_, s3_, k, x])


def s6(no='⑹'):
    h = head('大問1 ' + no, '反比例（座標が整数の点を数える）')
    h += mondai('\\(y\\) は \\(x\\) に反比例し，グラフが点(6, 3)を通ります。このグラフ上の点のうち，\\(x\\) 座標，\\(y\\) 座標の値がともに整数である点は何個あるか求めなさい。（5点）')
    h += yaru('式 \\(y=\\dfrac{a}{x}\\) を出して、<b>x×y＝a</b> になる整数の組を全部数える。')
    d = dougu('反比例', p(r'\(y=\dfrac{a}{x}\) は、どの点でも <b>x × y ＝ a</b>（いつも同じ数）'))
    f = first('x×y がいつも同じ数なので、「かけてその数になる整数の組」を数えればよい。', '(6, 3) から a を出す。')
    s1_ = step(1, 'a を出す', calc([(r'a=6\times3=\hl{18}', 'x × y')], big=True))
    pos = [1, 2, 3, 6, 9, 18]
    tb = tbl(['x'] + [str(v) for v in pos], [['y'] + [str(18 // v) for v in pos]], 13)
    tb2 = tbl(['x'] + [str(-v) for v in pos], [['y'] + [str(-(18 // v)) for v in pos]], 13)
    s2_ = step(2, 'かけて 18 になる組を表に', p('プラスどうし（右上）') + tb + p('マイナスどうし（左下）：−×− も ＋') + tb2, S.fig_s6(), 50)
    s3_ = step(3, '数える', calc([(r'6+6=\hl{12}\ (\text{個})', '')], big=True))
    k = kotae('12 個', ['12 個'])
    x = machigai([('6 個（プラスだけ）', 'グラフは左下にもある'), ('18 の約数をぬかす', '1, 2, 3, 6, 9, 18 を順に')])
    return problem([h, d, f, s1_, s2_, s3_, k, x])


def s7(no='⑺'):
    h = head('大問1 ' + no, '正四面体を切った立体の体積')
    h += mondai('1辺の長さが6cmの正四面体OABCの辺OB，OCの中点をそれぞれP，Qとします。3点P，Q，Aを通る平面で正四面体OABCを切ったとき，頂点Bを含む立体の体積を求めなさい。（5点）', S.fig_s7(0), 50)
    h += yaru('<b>全体 − 切り取る小さい三角すい（A−OPQ）</b> で求める。')
    d = d_sanhei() + dougu('すいの体積', calc([(r'\dfrac13\times\text{底面積}\times\text{高さ}', '')], big=True))
    f = first('B をふくむ立体は形がへん。全体（正四面体）と、切り取る三角すいは計算できるので、ひき算にする。', '底面 △ABC の面積を出す。')
    s1_ = step(1, '底面 △ABC（平らな図で）', calc([
        (r'AM=3\sqrt3', '正三角形の高さ（1：2：√3）'),
        (r'\triangle ABC=\dfrac{6\times3\sqrt3}{2}=\hl{9\sqrt3}', ''),
        (r'AH=3\sqrt3\times\dfrac23=2\sqrt3', '中心 H は高さを 2：1 に分ける'),
    ]) + KT.pair(S.eq_tri_flat(), 44, S.fig_s7(1), 54))
    s2_ = step(2, '高さ OH（三平方）', calc([
        (r'OH^2=6^2-(2\sqrt3)^2=36-12=24', ''),
        (r'OH=\sqrt{24}=\hl{2\sqrt6}', ''),
    ]) + rladder(24), KT.figbox(KT.rtri((2 * 1.732, 2 * 2.449), ('O', 'H', 'A'), '', BLU, '#bbdefb', k=24, labs=('2√3', 'OH')), 40), 40)
    s3_ = step(3, '全体の体積', calc([
        (r'\dfrac13\times9\sqrt3\times2\sqrt6=6\sqrt{18}', '9÷3×2＝6、√3×√6＝√18'),
        (r'=6\times3\sqrt2=\hl{18\sqrt2}', ''),
    ]) + rladder(18, note=False))
    s4_ = step(4, '切り取る A−OPQ は全体の 4 分の 1', p('P、Q は中点 → △OPQ は △OBC を 4 つに分けた 1 つ。高さ（A から）は同じ。') + calc([(r'18\sqrt2\times\dfrac14=\hl{\dfrac{9\sqrt2}{2}}', '')])
                + KT.pair(S.tri_flat_quarter(), 40, S.fig_s7(3), 50))
    s5_ = step(5, 'ひき算', calc([(r'18\sqrt2-\dfrac{9\sqrt2}{2}=\dfrac{36\sqrt2}{2}-\dfrac{9\sqrt2}{2}=\hl{\dfrac{27\sqrt2}{2}}', '分母を 2 にそろえる')], big=True), S.fig_s7(2), 46)
    k = kotae(m(r'\dfrac{27\sqrt2}{2}\ \text{cm}^3'), [r'\(\dfrac{27\sqrt2}{2}\ \text{cm}^3\)'])
    x = machigai([('半分を切り取ると考える', '中点 2 つ → 4 分の 1'), ('切り取った方を答える', 'B をふくむ方')])
    return problem([h, d, f, s1_, s2_, s3_, s4_, s5_, k, x])


def s8(no='⑻'):
    tr, ok, tot = KT.tree_ordered([1, 2, 3, 4, 5], S.judge_s8, cols=3, leafw=60, rh=30)
    h = head('大問1 ' + no, '確率（カードを 2 枚、もどさない）')
    h += mondai(r'1，2，3，4，5 の5枚のカードから1枚ずつ合計で2枚取り出します。1枚目の数を \(x\)，2枚目の数を \(y\) とするとき，\(\dfrac{1}{x}+\dfrac{1}{y}\) の値が \(\dfrac{2}{3}\) 以上 1 以下となる確率を求めなさい。ただし，取り出したカードは箱に戻さないものとします。（5点）')
    h += yaru('樹形図を全部かいて、枝ごとに \\(\\dfrac1x+\\dfrac1y\\) を計算し、○（\\(\\dfrac23\\) 以上 1 以下）を数える。')
    d = dougu('分数の大きさくらべ', p(r'分母をそろえてくらべる：\(\dfrac23=\dfrac{8}{12}\)、\(\dfrac34=\dfrac{9}{12}\) → \(\dfrac34\) が大きい'))
    f = first('1 を引くと \\(\\dfrac11=1\\) で、もう 1 つたすと 1 をこえる。まず 1 をふくむ組は全部 ×。', '1 をふくむ組を × にする。')
    s1_ = step(1, '計算してくらべる', calc([
        (r'\dfrac12+\dfrac13=\dfrac36+\dfrac26=\dfrac56', '\\(\\dfrac23=\\dfrac46\\) 以上 → ○'),
        (r'\dfrac12+\dfrac14=\dfrac34=\dfrac{9}{12}', '\\(\\dfrac{8}{12}\\) 以上 → ○'),
        (r'\dfrac12+\dfrac15=\dfrac{7}{10}=\dfrac{21}{30}', '\\(\\dfrac{20}{30}\\) 以上 → ○'),
        (r'\dfrac13+\dfrac14=\dfrac{7}{12}', '\\(\\dfrac{8}{12}\\) より小さい → ×'),
    ]) + p('3 と 5、4 と 5 はもっと小さいので ×。'))
    s2_ = step(2, '樹形図（全部かく）', '<div style="width:160mm;margin:0 auto">%s</div>' % tr)
    s3_ = step(3, '確率', calc([(r'\dfrac{\text{○}%d}{\text{全部}%d}=\hl{\dfrac{3}{10}}' % (ok, tot), '2 でわる')], big=True))
    k = kotae(m(r'\dfrac{3}{10}'), [r'\(\dfrac{3}{10}\)'])
    x = machigai([('1 をふくむ組を ○ にする', '1＋ほかの数は 1 をこえる'), ('(2,3) と (3,2) を 1 つと数える', '順番がちがえば別。20 通りで数える')])
    return problem([h, d, f, s1_, s2_, s3_, k, x])


def s9(no='⑼'):
    h = head('大問1 ' + no, 'おうぎ形と平行線（かげの面積）')
    h += mondai('OA＝OB＝4cm，∠AOB＝90° のおうぎ形OABがあります。線分ABをひき，弧AB上に∠AOC＝45° となる点Cをとります。線分OAに平行で点Cを通る直線をひくとき，かげをつけた部分の面積を求めなさい。（5点）', S.fig_s9(0), 50)
    h += yaru('かげ ＝ <b>黄（直線より上のおうぎ形の部分）− 赤（三角形 DBE）</b>。')
    d = KT.RNI + dougu('おうぎ形の面積', calc([(r'\pi\times\text{半径}^2\times\dfrac{\text{中心角}}{360}', '')]))
    f = first('45° の直角三角形がたくさんある。1：1：√2 で長さが全部出る。', 'C の高さ OD を出す。')
    s1_ = step(1, 'C の高さ OD', calc([(r'OD=DC=\dfrac{4}{\sqrt2}=\hl{2\sqrt2}', '△ODC は 1：1：√2、斜辺 4')]), S.fig_s9(1), 54)
    s2_ = step(2, '黄：おうぎ形 OBC − △ODC', calc([
        (r'\pi\times4^2\times\dfrac{45}{360}=2\pi', '∠BOC＝45°'),
        (r'\triangle ODC=\dfrac{2\sqrt2\times2\sqrt2}{2}=4', ''),
        (r'\text{黄}=\hl{2\pi-4}', ''),
    ]), S.fig_s9(2), 54)
    s3_ = step(3, '赤：△DBE', calc([
        (r'DB=DE=4-2\sqrt2', 'OB−OD、直角二等辺'),
        (r'(4-2\sqrt2)^2=16-8\sqrt2-8\sqrt2+8=24-16\sqrt2', '4 回かける'),
        (r'\triangle DBE=\dfrac{24-16\sqrt2}{2}=\hl{12-8\sqrt2}', ''),
    ]), S.fig_s9(3), 54)
    s4_ = step(4, 'かげ ＝ 黄 − 赤', calc([
        (r'(2\pi-4)-(12-8\sqrt2)', ''),
        (r'=2\pi-4-12+8\sqrt2', '−( ) で符号が反対'),
        (r'=\hl{2\pi+8\sqrt2-16}', ''),
    ], big=True), S.fig_s9(4), 54)
    k = kotae(m(r'(2\pi+8\sqrt2-16)\ \text{cm}^2'), [r'\((2\pi+8\sqrt2-16)\ \text{cm}^2\)'])
    x = machigai([(r'\((4-2\sqrt2)^2=16+8\)', '4 回かける → −16√2 も出る'), ('−(12−8√2)＝−12−8√2', '−12＋8√2')])
    return problem([h, d, f, s1_, s2_, s3_, s4_, k, x])


def s21(no='⑴'):
    h = daimon('大問2　作図と証明') + head('大問2 ' + no, '作図（円に接する二等辺三角形）')
    h += mondai('円Oの外部に点Pがあります。次の【条件】をみたす△PQRの頂点Q，Rをコンパスと定規を使って作図しなさい。（6点）<br>'
                '［1］△PQRの3つの辺すべてが円Oに接している。［2］PQ＝PR である。［3］P，Q，Rは，この順に反時計回りに並んでいる。', S2.fig_s21(0), 50)
    h += yaru('P から円にひいた<b>2 本の接線</b>と、円の反対側で接する<b>QR の線</b>をかき、その交点を Q、R にする。')
    d = dougu('円の接線のきまり', p('① 接線は、接点を通る半径と<b>直角</b>。') + p('② P からの接線の接点は、<b>PO を直径とする円</b>と円 O の交点。')) + dougu('PQ＝PR だから', p('三角形は直線 PO で<b>左右（上下）対称</b>。QR は PO と直角。'))
    f = first('PQ＝PR なので、形は PO を軸にした対称な三角形。QR は円の反対側（T）で接して、PO と直角になる。', 'PO をひいて、反対側の点 T をとる。')
    ss = [step(1, 'PO をひき、反対側の交点 T', p('P と O を通る直線。円と交わる 2 点のうち、P から遠い方が T。'), S2.fig_s21(1), 62),
          step(2, 'T を通り PO に直角な線（QR の線）', p('T を中心に円 → 交点 2 つから同じ半径の弧 → 交点と T を結ぶ。'), S2.fig_s21(2), 62),
          step(3, 'PO の真ん中 M', p('P と O から同じ半径の弧 → 交点を結ぶ → PO との交点が M。'), S2.fig_s21(3), 62),
          step(4, 'M を中心に半径 MO の円 → 接点', p('この円と円 O の交点 2 つが接点（紫）。'), S2.fig_s21(4), 62),
          step(5, 'P と接点を結んでのばす → Q、R', p('2 本の線と、ステップ 2 の線の交点。P→Q→R が反時計回りなので、下が Q、上が R。'), S2.fig_s21(5), 62)]
    k = kotae('上のステップ 5 の Q、R', ['作図の線は消さずに残す', 'Q、R の文字を書く（反時計回りに P、Q、R）'])
    x = machigai([('Q と R を逆にする', '反時計回りに P、Q、R'), ('接線を見当でひく', '接点はステップ 4 の円で決める')])
    return problem([h, d, f] + ss + [k, x])


def s22(no='⑵'):
    h = head('大問2 ' + no, '証明（対角線がそれぞれの中点で交わる）')
    h += mondai('△ABCの辺AB上に点Dを，AD：DB＝1：2 となるようにとります。辺BC，線分CDの中点をそれぞれE，Fとするとき，四角形DEFAの対角線DFとAEがそれぞれの中点で交わることを証明しなさい。（7点）', S2.fig_s22(0), 54)
    h += yaru('まず四角形 DEFA が<b>平行四辺形</b>であることを示す。平行四辺形なら、対角線はそれぞれの中点で交わる。')
    d = KT.CHUTEN + KT.HEIKOU
    f = first('「対角線がそれぞれの中点で交わる」は平行四辺形の性質。だから平行四辺形を言えばよい。E、F が中点なので、中点連結定理から始める。', '△BCD に中点連結定理を使う。')
    s1_ = step(1, '△BCD で中点連結定理', calc([(r'EF\parallel BD,\quad EF=\dfrac12BD', '')], big=True), S2.fig_s22(1), 58)
    s2_ = step(2, 'EF と AD をくらべる', p('AD：DB＝1：2 → AB を 3 つに分けた 1 つが AD、2 つが DB。だから AD は DB の半分。') + calc([(r'AD=\dfrac12BD=EF', ''), (r'EF\parallel AD', 'AD は直線 BD の上')]), S2.fig_s22(2), 58)
    pf = ('<div class="pf">△BCD において，点E，F はそれぞれ辺BC，線分CD の中点だから<span class="rs">（中点連結定理より）</span><br>'
          'EF∥BD，EF＝½BD　…<span class="no">①</span><br>'
          'AD：DB＝1：2 だから　AD＝½BD　…<span class="no">②</span><br>'
          '①，②より　EF＝AD　…<span class="no">③</span><br>'
          '点D は辺AB 上にあるから，①より　EF∥AD　…<span class="no">④</span><br>'
          '③，④より，<span class="rs">1組の向かい合う辺が平行で，その長さが等しい</span>から，四角形DEFA は平行四辺形である。<br>'
          '<span class="rs">平行四辺形の対角線はそれぞれの中点で交わる</span>から，対角線DF と AE はそれぞれの中点で交わる。</div>')
    s3_ = step(3, 'テンプレに入れて書く', pf + p('<span class="g">青い字＝理由。最後の 1 行まで書く。</span>'))
    k = kotae('上の「テンプレに入れて書く」のとおり', ['最後は「対角線DF と AE はそれぞれの中点で交わる」'])
    x = machigai([('平行四辺形と言ったところで終わる', '最後に「対角線は…中点で交わる」まで'), ('AD＝½BD の理由を書かない', 'AD：DB＝1：2 だから')])
    return problem([h, d, f, s1_, s2_, s3_, k, x])


def s42(no='⑵'):
    h = head('大問4 ' + no, '三角形を x 軸のまわりに回した立体')
    h += mondai(r'曲線は \(y=\dfrac{3}{4}x^2\)，A(−2, 3)，B(4, 12) です。点 B を通り直線 AO に平行な直線をひき，\(x\) 軸との交点を C とします。△OAC を \(x\) 軸を軸として1回転させてできる立体の体積を求めなさい。ただし，座標軸の単位の長さを1cmとします。（6点）', S2.fig_s42(0), 52)
    h += yaru('C の場所を出して、回してできる立体を<b>大きい円すい − 小さい円すい</b>で求める。')
    d = dougu('平行な直線', p('平行な直線は<b>傾きが同じ</b>。')) + dougu('円すいの体積', calc([(r'\dfrac13\times\pi\times\text{半径}^2\times\text{高さ}', '')]))
    f = first('C は「B を通り AO と平行な直線」の上。平行 → 傾きが同じなので、AO の傾きから直線の式が出る。', 'AO の傾きを出す。')
    s1_ = step(1, 'C の座標', calc([
        (r'AO\ \text{の傾き}=\dfrac{\text{下へ}3}{\text{右へ}2}=-\dfrac32', 'A(−2, 3) から O(0, 0) へ'),
        (r'12=-\dfrac32\times4+b\ \to\ b=18', 'B(4, 12) を通る'),
        (r'0=-\dfrac32x+18\ \to\ x=12', 'C は y＝0 → C(12, 0)'),
    ]), S2.fig_s42(1), 56)
    s2_ = step(2, '回した形を見る', p('A から x 軸に垂線 AH（H(−2, 0)）。△AHC を回すと<b>大きい円すい</b>（青）、△AHO を回すと<b>小さい円すい</b>。') + p('△OAC を回した立体 ＝ 大 − 小（どちらも半径 AH＝3）'), S2.fig_s42(2), 58)
    s3_ = step(3, '体積', calc([
        (r'\text{大}=\dfrac13\times\pi\times3^2\times14=42\pi', '高さ HC＝12−(−2)＝14'),
        (r'\text{小}=\dfrac13\times\pi\times3^2\times2=6\pi', '高さ HO＝2'),
        (r'42\pi-6\pi=\hl{36\pi}', ''),
    ], big=True))
    k = kotae(m(r'36\pi\ \text{cm}^3'), [r'\(36\pi\ \text{cm}^3\)'])
    x = machigai([('半径を AO の長さにする', '半径は x 軸からの高さ AH＝3'), ('3 分の 1 をかけわすれる', '円すいは ×⅓'.replace('⅓', '3 分の 1'))])
    return problem([h, d, f, s1_, s2_, s3_, k, x])


def s43(no='⑶'):
    h = head('大問4 ' + no, '面積が同じになる点 P')
    h += mondai(r'点 B から \(x\) 軸に垂線をひき，\(x\) 軸との交点を D とします。曲線上の \(0\lt x\lt4\) の範囲に，\(x\) 座標が \(t\) である点 P をとります。△OAP の面積と △BDP の面積が等しくなるとき，点 P の \(x\) 座標を求めなさい。（6点）', S2.fig_s43(0), 50)
    h += yaru('2 つの三角形の面積を <b>t の式</b>にして「＝」でつなぎ、t を出す。')
    d = d_menseki() + dougu('y 軸で 2 つに分ける', p('△OAP は、直線 AP と y 軸の交点 K で<b>左と右の三角形</b>に分けると、底辺 OK で計算できる。'))
    f = first('△BDP は底辺 BD がたてなので、高さは横のきょり（4−t）ですぐ出る。△OAP は y 軸で分ける。', '直線 AP の切片（K の y）を t で出す。')
    s1_ = step(1, '直線 AP の切片 OK', calc([
        (r'\text{傾き}=\dfrac34\times(-2+t)=\dfrac34(t-2)', '変化の割合 ＝ p×(はじめ＋おわり)'),
        (r'3=\dfrac34(t-2)\times(-2)+b', 'A(−2, 3) を入れる'),
        (r'3=-\dfrac32t+3+b\ \to\ b=\hl{\dfrac32t}', ''),
    ]))
    s2_ = step(2, '△OAP ＝ 左 ＋ 右', calc([
        (r'\dfrac{\frac32t\times2}{2}+\dfrac{\frac32t\times t}{2}', '底辺 OK、高さは 2 と t'),
        (r'=\hl{\dfrac32t+\dfrac34t^2}', ''),
    ]), S2.fig_s43(1), 50)
    s3_ = step(3, '△BDP', calc([(r'\dfrac{12\times(4-t)}{2}=\hl{24-6t}', '底辺 BD＝12、高さ 4−t')]), S2.fig_s43(2), 50)
    s4_ = step(4, '＝ でつないで解く', calc([
        (r'\dfrac34t^2+\dfrac32t=24-6t', ''),
        (r'3t^2+6t=96-24t', '全部に 4 をかける'),
        (r't^2+10t-32=0', '左へまとめて 3 でわる'),
        (r't=\dfrac{-10\pm\sqrt{100+128}}{2}=\dfrac{-10\pm\sqrt{228}}{2}', '解の公式'),
        (r'=\dfrac{-10\pm2\sqrt{57}}{2}=-5\pm\sqrt{57}', ''),
    ]) + rladder(228) + p('√57 は 7.5 くらい → −5＋√57 は 2.5 くらいで 0＜t＜4 に入る。もう一方はマイナスでだめ。'))
    k = kotae(m(r'-5+\sqrt{57}'), [r'\(-5+\sqrt{57}\)'])
    x = machigai([('△OAP を 1 つのまま求めようとする', 'y 軸で 2 つに分ける'), ('4 をかけるとき 6t にかけわすれる', '全部に 4 をかける')])
    return problem([h, d, f, s1_, s2_, s3_, s4_, k, x])


def s51(no='⑴'):
    h = daimon('大問5　空間図形（円柱）') + head('大問5 ' + no, '円柱の切り口の面積')
    h += mondai('底面の半径が9cm，高さが15cmの円柱があります。底面に垂直な平面で円柱を切ったとき，切り口は正方形ABCDになりました。辺ABを通り正方形ABCDに垂直な平面で切ったときの切り口を四角形ABEFとするとき，四角形ABEFの面積を求めなさい。（6点）', S2.cyl(0), 50)
    h += yaru('切り口 ABEF は長方形。たて AB＝15 と、横 AF を出してかける。')
    d = d_sanhei() + dougu('円の中の直角', p('円周上の角が <b>90°</b> なら、その向かいの線は<b>直径</b>。'))
    f = first('たての長さは円柱の高さ 15 ですぐわかる。横 AF は上の円の中にあるので、円を平らにかいて考える。', '正方形なので AD＝15。')
    s1_ = step(1, '正方形 → AD＝15', p('正方形なので AD＝AB＝15。'), S2.cyl(1), 56)
    s2_ = step(2, 'AF は AD と直角', p('ABEF は ABCD に垂直 → 上の円で <b>AF ⊥ AD</b>（∠DAF＝90°）。'), S2.cyl(2), 56)
    s3_ = step(3, '上の円を平らにして AF', calc([
        (r'DF=18', '∠DAF＝90° → DF は直径'),
        (r'AF^2+15^2=18^2', '三平方'),
        (r'AF^2=324-225=99', ''),
        (r'AF=\sqrt{99}=\hl{3\sqrt{11}}', ''),
    ]) + rladder(99) + KT.pair(S2.top_circle(), 42, S2.cyl(3), 50))
    s4_ = step(4, '面積', calc([(r'15\times3\sqrt{11}=\hl{45\sqrt{11}}', 'たて × 横')], big=True))
    k = kotae(m(r'45\sqrt{11}\ \text{cm}^2'), [r'\(45\sqrt{11}\ \text{cm}^2\)'])
    x = machigai([('DF を半径 9 にする', '90° の向かい → 直径 18'), ('AF＝18−15＝3', '三平方の定理を使う')])
    return problem([h, d, f, s1_, s2_, s3_, s4_, k, x])


def s52(no='⑵'):
    h = head('大問5 ' + no, '円柱に入る 2 つの球')
    h += mondai('半径の比が1：2である2つの球O，Pが，次の【条件】をみたして，底面の半径9cm，高さ15cmの円柱の容器の中に入っているとき，Oの半径の最大値を求めなさい。（6点）<br>［1］OとPは，互いに接している。［2］OとPは，容器のそれぞれ異なる底面に接している。［3］OとPは，容器の側面に接している。')
    h += yaru('円柱をたてに真ん中で切った<b>長方形（横 18・たて 15）</b>の図にして、2 つの円の中心を結ぶ直角三角形で三平方の定理を使う。')
    d = d_sanhei() + dougu('接する 2 つの円', p('中心どうしのきょり ＝ <b>半径 ＋ 半径</b>'))
    f = first('立体のままでは見えない。中心を通る断面にすると、球は円、容器は長方形になる。', 'O の半径を r、P の半径を 2r として断面をかく。')
    s1_ = step(1, '断面の図', p('O は左下のすみ、P は右上のすみ。O の中心はかべから r、P の中心はかべから 2r。'), S2.sec_spheres(0), 66)
    s2_ = step(2, '直角三角形の 3 辺', calc([
        (r'\text{横}=18-r-2r=18-3r', ''),
        (r'\text{たて}=15-r-2r=15-3r', ''),
        (r'\text{ななめ}=r+2r=3r', '接している'),
    ]), S2.sec_spheres(1), 62)
    s3_ = step(3, '三平方の定理', calc([
        (r'(18-3r)^2+(15-3r)^2=(3r)^2', ''),
        (r'324-108r+9r^2+225-90r+9r^2=9r^2', '4 回かけて展開'),
        (r'9r^2-198r+549=0', ''),
        (r'r^2-22r+61=0', '9 でわる'),
    ]))
    s4_ = step(4, '解いて、合う方を選ぶ', calc([
        (r'r=\dfrac{22\pm\sqrt{484-244}}{2}=\dfrac{22\pm\sqrt{240}}{2}', '解の公式'),
        (r'=\dfrac{22\pm4\sqrt{15}}{2}=11\pm2\sqrt{15}', ''),
    ]) + rladder(240) + p('√15 は 3.9 くらい → 11＋2√15 は 18 をこえて入らない。11−2√15（3.2 くらい）が答え。'))
    k = kotae(m(r'(11-2\sqrt{15})\ \text{cm}'), [r'\((11-2\sqrt{15})\ \text{cm}\)'])
    x = machigai([('横を 18 のまま使う', '中心はかべから r、2r はなれている'), ('答えを 2 つ書く', '容器に入る方だけ')])
    return problem([h, d, f, s1_, s2_, s3_, s4_, k, x])
