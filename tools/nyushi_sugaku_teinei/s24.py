# -*- coding: utf-8 -*-
"""2024 公立 数学（学校選択）とてもていねいな解説：学校選択だけの問題"""
import os, sys
from tk import *
from tk import kotae, ref, big
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'nyushi_sugaku_2024_2025'))
import kit as KT  # noqa: E402
import y24d as YD  # noqa: E402
import y24s as S  # noqa: E402
import y24sfig as SF  # noqa: E402
from g24d import SUISEN, NITOU  # noqa: E402

D1 = '大問1　計算と小問'


def s1(no='⑴'):
    h = daimon(D1) + head('大問1 ' + no, '文字の式のかけ算・わり算（分数と 2 乗つき）')
    h += mondai(r'\((-6xy^3)\div\dfrac{3}{2}x^2y\times(-5x)^2\) を計算しなさい。（4点）')
    h += yaru('2 乗を先に計算し、<b>1 本の分数</b>にまとめて、上と下で同じものを消す。')
    d = dougu('3 つのきまり', p(r'<b>A</b>　\((-5x)^2\) は ( ) ごと 2 回かける：\((-5x)\times(-5x)=+25x^2\)')
              + p(r'<b>B</b>　\(\dfrac32x^2y=\dfrac{3x^2y}{2}\)。÷ は<b>上下をひっくり返して ×</b>：\(\times\dfrac{2}{3x^2y}\)')
              + p('<b>C</b>　答えの符号は − の数で決まる：奇数こ → −'))
    f = first('2 乗と分数の ÷ があってややこしい。順番に「2 乗 → ひっくり返す → 1 本の分数」にすれば約分だけで終わる。', '(−5x)² を先に計算する。')
    s1_ = step(1, '2 乗を先に（きまり A）', calc([(r'(-5x)^2=(-5x)\times(-5x)=\hl{25x^2}', '−×− は ＋')], big=True))
    s2_ = step(2, '÷ をひっくり返して ×（きまり B）', calc([(r'(\ac{-}6xy^3)\times\dfrac{2}{3x^2y}\times25x^2', '')], big=True) + p('− は赤い 1 こ → 答えは <b class="b">−</b>（きまり C）'))
    s3_ = step(3, '1 本の分数にしてばらす', calc([(r'-\dfrac{6\times2\times25\times x\times y\times y\times y\times x\times x}{3\times x\times x\times y}', '')]))
    s4_ = step(4, '数と文字を別々に約分', calc([
        (r'\text{数：}\dfrac{6\times2\times25}{3}=\dfrac{300}{3}=\hl{100}', ''),
        (r'\text{文字：}\dfrac{x\,x\,x\,y\,y\,y}{x\,x\,y}=\hl{xy^2}', '上の x 3 こ − 下 2 こ、y 3 こ − 1 こ'),
        (r'\text{答え：}-100xy^2', ''),
    ], big=True))
    k = kotae(m('-100xy^2'), [r'\(-100xy^2\)'])
    x = machigai([(r'\((-5x)^2=-25x^2\)', '( ) ごと 2 回 → ＋25x²'), (r'\(\dfrac32\) をそのままかける', 'わり算はひっくり返して \\(\\dfrac23\\)')])
    return problem([h, d, f, s1_, s2_, s3_, s4_, k, x])


def s2(no='⑵'):
    h = head('大問1 ' + no, '式の値（くくってから入れる）')
    h += mondai(r'\(x=\sqrt2+1,\ y=\sqrt2-1\) のとき，\(xy-x-y+1\) の値を求めなさい。（4点）')
    h += yaru('式をかけ算の形にしてから、x と y の数を入れる。')
    d = dougu('共通なものでくくる', p(r'\(xy-x=x(y-1)\)、\(-y+1=-(y-1)\)') + p(r'どちらにも \((y-1)\) → \((x-1)(y-1)\)'))
    f = first(r'x−1 は √2 だけになるので、くくると計算がとても短い。', '前の 2 つを x でくくる。')
    s1_ = step(1, 'かけ算の形にする', calc([
        (r'\BA{xy-x}\BB{-y+1}', '青 2 つ、赤 2 つ'),
        (r'=x\hl{(y-1)}-\hl{(y-1)}', ''),
        (r'=(x-1)(y-1)', '(y−1) が共通'),
    ], big=True))
    s2_ = step(2, 'x−1 と y−1 を計算', calc([(r'x-1=\sqrt2+1-1=\hl{\sqrt2}', ''), (r'y-1=\sqrt2-1-1=\hl{\sqrt2-2}', '−1−1＝−2')]))
    s3_ = step(3, 'かける', calc([(r'\sqrt2\times(\sqrt2-2)=\sqrt2\times\sqrt2-2\sqrt2=\hl{2-2\sqrt2}', '√2×√2＝2')], big=True))
    k = kotae(m(r'2-2\sqrt2'), [r'\(2-2\sqrt2\)'])
    x = machigai([('y−1＝√2 とする', '√2−1−1＝√2−2'), ('−y＋1 を −(y＋1) とくくる', '−(y−1)')])
    return problem([h, d, f, s1_, s2_, s3_, k, x])


def s3(no='⑶'):
    h = head('大問1 ' + no, '2次方程式（同じかたまりを A にする）')
    h += mondai(r'2次方程式 \(5(x-1)^2+3(x-1)-1=0\) を解きなさい。（4点）')
    h += yaru('2 回出てくる \\((x-1)\\) を <b>A</b> にして、解の公式で解き、最後に x にもどす。')
    d = dougu('解の公式', calc([(r'aA^2+bA+c=0\ \to\ A=\dfrac{-b\pm\sqrt{b^2-4ac}}{2a}', '')], big=True))
    f = first('(x−1) が 2 回出てくる。1 文字にするとふつうの 2 次方程式になる。', '\\(x-1\\) を A にする。')
    s1_ = step(1, '(x−1) を A にする', calc([(r'5\BA{(x-1)}^2+3\BA{(x-1)}-1=0', ''), (r'5A^2+3A-1=0', '')], big=True))
    tb = tbl(['', '<b class="r">a</b>', '<b class="b">b</b>', '<b class="g">c</b>'], [['\\(5A^2+3A-1=0\\)', '<b class="r">5</b>', '<b class="b">3</b>', '<b class="g">−1</b>']], 13)
    s2_ = step(2, '解の公式で A', tb + calc([
        (r'b^2-4ac=9-4\times5\times(-1)=9+20=\hl{29}', ''),
        (r'A=\dfrac{-3\pm\sqrt{29}}{10}', '2a＝10'),
    ]))
    s3_ = step(3, 'x にもどす（x＝A＋1）', calc([
        (r'x=\dfrac{-3\pm\sqrt{29}}{10}+\dfrac{10}{10}', '1 を分母 10 にする'),
        (r'=\hl{\dfrac{7\pm\sqrt{29}}{10}}', '−3＋10＝7'),
    ], big=True))
    k = kotae(m(r'x=\dfrac{7\pm\sqrt{29}}{10}'), [r'\(x=\dfrac{7\pm\sqrt{29}}{10}\)'])
    x = machigai([('A のまま答える', '最後に x にもどす'), ('1 を足して −2±√29 にする', '1 は 10 分の 10')])
    return problem([h, d, f, s1_, s2_, s3_, k, x])


def s4(no='⑷'):
    h = head('大問1 ' + no, '度数分布表を読みとる')
    tb0 = tbl(['冊数', '度数'], [['0〜4', '2'], ['4〜8', '3'], ['8〜12', '4'], ['12〜16', '8'], ['16〜20', '3'], ['合計', '20']], 11)
    h += mondai('あるクラスの生徒20人が借りた本の冊数を，度数分布表に表しました。正しいものを，次のア〜エの中から一つ選びなさい。（4点）<br>'
                'ア　中央値は8冊以上12冊未満の階級にある。<br>イ　8冊以上12冊未満の階級の相対度数は4である。<br>ウ　最頻値は8である。<br>エ　12冊以上16冊未満の階級の累積相対度数は0.85である。', tb0, 36)
    h += yaru('<b>1 人＝1 マス</b>の図にして、ア〜エを図で 1 つずつ確かめる。')
    d = dougu('ことばの意味', p('<b>中央値</b>：真ん中（20 人なら 10・11 番目）　<b>相対度数</b>＝度数÷合計') + p('<b>最頻値</b>：いちばん多い階級のまん中の値　<b>累積</b>＝そこまでたしたもの'))
    f = first('表の数だけでは見えにくい。1 人ずつマスにすると、何番目の人がどこにいるか目で見える。', 'マスの図をかいて番号をつける。')
    ss = [step(1, '1 人＝1 マスの図', p('少ない方から 1〜20 の番号。'), SF.hist('all'), 80),
          step(2, 'ア　中央値', p('10・11 番目（赤）は 12〜16 → <b>×</b>'), SF.hist('a'), 76),
          step(3, 'イ　相対度数', calc([(r'4\div20=0.20', '4 は人数 → ×')]), SF.hist('i'), 76),
          step(4, 'ウ　最頻値', calc([(r'\dfrac{12+16}{2}=14', '8 ではない → ×')]), SF.hist('u'), 76),
          step(5, 'エ　累積相対度数', calc([(r'17\div20=\hl{0.85}', '緑 17 人 → ○')]), SF.hist('e'), 76)]
    k = kotae('エ', ['エ'])
    x = machigai([('ウ（最頻値＝8）', '8 は人数。最頻値は 14'), ('イ（相対度数＝4）', '4 は人数。割合は 0.20')])
    return problem([h, d, f] + ss + [k, x])


def s6(no='⑹'):
    A, D = (90, 30), (290, 30)
    B, C = (30, 180), (230, 180)
    E = lerp(A, D, 0.5)
    G = KT.inter(A, C, B, E)
    T1 = [A, G, E]
    T2 = [(2 * G[0] - C[0], 2 * G[1] - C[1]), G, (2 * G[0] - B[0], 2 * G[1] - B[1])]
    h = head('大問1 ' + no, '平行四辺形の中の面積の比')
    h += mondai('右の図のような平行四辺形ABCDがあり，辺AD，CDの中点をそれぞれE，Fとします。線分ACと線分BEとの交点をGとするとき，△ABG の面積は △DEF の面積の何倍になるか求めなさい。（5点）', S.fig_s6(0), 56)
    h += yaru('平行四辺形を <b>24</b> と決めて、△ABG と △DEF の面積をそれぞれ出す。')
    d = dougu('相似な三角形', p('平行な線があると、<b>同じ形の三角形</b>ができる（錯角・対頂角が同じ）。辺の比も同じ。')) + d_menseki()
    f = first('AG：GC がわかれば △ABG が出る。AE∥BC なので、△AGE と △CGB は同じ形。', '△AGE と △CGB を並べてくらべる。')
    s1_ = step(1, '△AGE と △CGB（同じ形）', YD.two_tri(T1, T2, 'AGE', 'CGB', '∽', marks=False) + calc([(r'AG:GC=AE:CB=\hl{1:2}', 'AE は BC の半分')]), S.fig_s6(1), 48)
    s2_ = step(2, '△ABG', calc([(r'\triangle ABC=24\div2=12', ''), (r'\triangle ABG=12\times\dfrac13=\hl{4}', 'AG は AC の 3 分の 1')]), S.fig_s6(2), 48)
    s3_ = step(3, '△DEF とくらべる', calc([(r'\triangle DEF=12\times\dfrac14=\hl{3}', '△ACD の半分の半分'), (r'4\div3=\dfrac43\ (\text{倍})', '')], big=True))
    k = kotae(m(r'\dfrac43') + ' 倍', [r'\(\dfrac43\) 倍'])
    x = machigai([('△ABG を △ABC の半分にする', 'AG：GC＝1：2 → 3 分の 1'), ('3÷4 にする', '△ABG ÷ △DEF')])
    return problem([h, d, f, s1_, s2_, s3_, k, x])


def s7(no='⑺'):
    h = head('大問1 ' + no, '放物線と直線（傾きから a）')
    h += mondai(r'関数 \(y=ax^2\) のグラフと，傾きが \(\dfrac{1}{2}\) である一次関数のグラフが，2点A，Bで交わっています。点Aの \(x\) 座標が −2，点Bの \(x\) 座標が 4 であるとき，この一次関数の式を求めなさい。（5点）', S.fig_s7(0), 50)
    h += yaru('傾き（変化の割合）から <b>a</b> を出し、A の座標から<b>切片</b>を出す。')
    d = dougu('変化の割合（\\(y=ax^2\\)）', calc([(r'a\times(\text{はじめの}x+\text{おわりの}x)', '直線 AB の傾きと同じ')], big=True)) + d_line()
    f = first('A と B を通る直線の傾き ＝ A から B までの変化の割合。式が 1 本できて a が出る。', '変化の割合の式をつくる。')
    s1_ = step(1, 'a を出す', calc([(r'a\times(-2+4)=\dfrac12', ''), (r'2a=\dfrac12,\ \ a=\hl{\dfrac14}', '2 でわる')], big=True), S.fig_s7(1), 48)
    s2_ = step(2, 'A の座標', calc([(r'y=\dfrac14\times(-2)\times(-2)=\hl{1}', 'A(−2, 1)')], big=True))
    s3_ = step(3, '切片', calc([(r'1=\dfrac12\times(-2)+b', ''), (r'1=-1+b,\ \ b=\hl{2}', '')], big=True))
    k = kotae(m(r'y=\dfrac12x+2'), [r'\(y=\dfrac12x+2\)'])
    x = machigai([('a×(4−(−2)) とひく', 'x は たす'), ('(−2)²＝−4', '−×− は ＋4')])
    return problem([h, d, f, s1_, s2_, s3_, k, x])


def s8(no='⑻'):
    h = head('大問1 ' + no, '三角形を回した立体（くりぬきあり）')
    h += mondai('AB＝AC＝2cm，∠BAC＝90° の△ABCがあり，頂点Cを通り，辺BCに垂直な直線ℓをひきます。このとき，△ABCを，直線ℓを軸として1回転させてできる立体の体積を求めなさい。（5点）', S.fig_s8(0), 42)
    h += yaru('<b>大きい円すい − 上の小さい円すい − まん中の円すい</b> で求める。')
    d = KT.RNI + dougu('円すいの体積', calc([(r'\dfrac13\times\pi\times\text{半径}^2\times\text{高さ}', '')]))
    f = first('△ABC を回すと、まん中に円すいの形の穴があく。全部「円すい」のたし算・ひき算にできる。', '1：1：√2 で長さを出す。')
    s1_ = step(1, '長さ（1：1：√2）', calc([(r'BC=2\sqrt2', '直角二等辺'), (r'AM=CM=\sqrt2', 'A から BC への垂線')]), S.fig_s8(1), 50)
    s2_ = step(2, '大 − 上の小（台の形）', calc([
        (r'\text{大}=\dfrac13\pi\times(2\sqrt2)^2\times2\sqrt2=\dfrac{16\sqrt2}{3}\pi', '(2√2)²＝8'),
        (r'\text{上の小}=\dfrac13\pi\times(\sqrt2)^2\times\sqrt2=\dfrac{2\sqrt2}{3}\pi', ''),
        (r'\text{台}=\dfrac{14\sqrt2}{3}\pi', ''),
    ]), S.fig_s8(2), 50)
    s3_ = step(3, 'まん中の円すいをくりぬく', calc([(r'\dfrac{14\sqrt2}{3}\pi-\dfrac{2\sqrt2}{3}\pi=\dfrac{12\sqrt2}{3}\pi=\hl{4\sqrt2\pi}', '')], big=True), S.fig_s8(3), 50)
    k = kotae(m(r'4\sqrt2\pi\ \text{cm}^3'), [r'\(4\sqrt2\pi\ \text{cm}^3\)'])
    x = machigai([('1 つの円すいと考える', 'まん中に穴がある'), ('(2√2)²＝4√2', '2√2×2√2＝8')])
    return problem([h, d, f, s1_, s2_, s3_, k, x])


def s21(no='⑴'):
    h = daimon('大問2　作図と証明') + head('大問2 ' + no, '作図（台形の頂点 P、2：3）')
    h += mondai('∠ABC＝90° となる3点A，B，Cがあります。線分ACが対角線となり，AB∥PC，AB：PC＝2：3 であるような台形ABCPの頂点Pをコンパスと定規を使って作図しなさい。（6点）', YD.fig_t(0, 1.5), 50)
    h += yaru('PC ＝ <b>AB ＋ AB の半分</b>。C から AB の長さをうつし、その先に半分をつぎたす。')
    d = SUISEN + NITOU
    f = first('2：3 は「2 つ分と 3 つ分」。AB を 2 つ分とすると、PC は AB にもう半分（1 つ分）をたした長さ。', 'C を通る BC の垂線と、AB の真ん中 M をかく。')
    s1_ = step(1, '垂線と真ん中 M', p('C を通り BC に直角な線。AB の垂直二等分線で M。'), YD.fig_t(2, 1.5), 58)
    s2_ = step(2, 'C から AB の長さ → Q', p('コンパスで AB をとって、C から弧。上側の交点が Q（CQ＝AB）。'), YD.fig_t(3, 1.5), 58)
    s3_ = step(3, 'Q から MB の長さ → P', p('コンパスで MB（AB の半分）をとって、Q から上へ弧。交点が P。') + calc([(r'CP=AB+\dfrac12AB=\dfrac32AB', '2：3')]), YD.fig_t(4, 1.5), 58)
    s4_ = step(4, '確かめ', p('AB∥PC、PC は AB の 1.5 倍、AC が対角線。'), YD.fig_t(5, 1.5), 58)
    k = kotae('上のステップ 3 の P', ['作図の線は消さずに残す', 'P の文字を書く'])
    x = machigai([('PC を AB の 3 分の 2 にする', '2：3 → PC の方が長い'), ('P を C の下にとる', 'AC が対角線にならない')])
    return problem([h, d, f, s1_, s2_, s3_, s4_, k, x])


def s22(no='⑵'):
    P = YD.SQ
    A, B, C, D, G = P['A'], P['B'], P['C'], P['D'], P['G']
    H = KT.inter(G, B, A, C)
    I = KT.inter(G, B, C, D)

    def fig(stage):
        ex = dot(H, 3.5) + dot(I, 3.5) + KT.L(H, 'H', -10, -10, 13) + KT.L(I, 'I', 10, -8, 13)
        if stage >= 1:
            ex += angmark(C, A, D, 20, ORG, 1.8, fill='#ffcc80') + angmark(G, A, B, 26, ORG, 1.8, fill='#ffcc80')
        if stage == 2:
            ex += poly([A, G, H], '#bbdefb', BLU, 1.4, 0.7) + poly([I, C, H], '#ffe082', ORG, 1.4, 0.8)
            ex += angmark(H, G, A, 14, KT.PURPLE, 1.6) + angmark(H, I, C, 14, KT.PURPLE, 1.6)
            ex += rightmark(A, G, C, 8, RED) + rightmark(I, C, H, 8, RED)
        return YD.fig_sq(0, ex)
    h = head('大問2 ' + no, '証明（角が 90° になる）')
    h += mondai('直角三角形ABCの辺ABを1辺とする正方形ADEBと，辺ACを1辺とする正方形ACFGがあります。線分GBと，辺AC，線分CDとの交点をそれぞれH，Iとするとき，∠CIH＝90° であることを証明しなさい。（7点）', fig(0), 46)
    h += yaru('① △ACD≡△AGB で角を 1 組見つける → ② △AGH と △ICH の角をくらべる → ③ 残りの角が 90°。')
    d = dougu('使うきまり', p('<b>合同な図形の対応する角は等しい</b>') + p('<b>対頂角は等しい</b>') + p('<b>三角形の 3 つの角の和は 180°</b>：2 つの角が同じなら、残りの 1 つも同じ'))
    f = first('∠CIH を直接は出せない。正方形の角 90°（∠GAH）と同じだと言えればよい。そのために、形が同じ三角形 AGH と ICH をくらべる。', 'まず △ACD≡△AGB を使う。')
    s1_ = step(1, '△ACD≡△AGB → ∠ACD＝∠AGB', p('AC＝AG、AD＝AB、∠CAD＝∠GAB → 合同（学力検査 大問2⑵ と同じ）。') + p('だから <span class="o">∠ACD＝∠AGB</span>（オレンジ）。'), fig(1), 52)
    zh, zc, zi, zg, za = (complex(*q) for q in (H, C, I, G, A))
    dd = (zg - zh) / abs(zg - zh) * abs(zc - zh)

    def mp(a, conjf):
        w = (a - zh).conjugate() if conjf else (a - zh)
        b = (zc - zh).conjugate() if conjf else (zc - zh)
        return zh + w / b * dd
    cr = lambda o, p_, q: (p_ - o).real * (q - o).imag - (p_ - o).imag * (q - o).real
    conjf = (cr(zh, zg, za) > 0) == (cr(zh, mp(zc, True), mp(zi, True)) > 0)
    T2 = [(w.real, w.imag) for w in (mp(zi, conjf), mp(zc, conjf), mp(zh, conjf))]
    s2_ = step(2, '△AGH と △ICH をくらべる', YD.two_tri([A, G, H], T2, 'AGH', 'ICH', '∽', marks=False) + calc([
        (r'\angle AGH=\angle ICH', 'オレンジ（ステップ 1）'),
        (r'\angle AHG=\angle IHC', '対頂角（紫）'),
        (r'\angle CIH=\angle GAH=\hl{90^\circ}', '残りの角も同じ。∠GAH は正方形の角'),
    ]), fig(2), 50)
    pf = ('<div class="pf">△ACD と △AGB において<br>'
          'AC＝AG<span class="rs">（正方形ACFG の辺）</span>…<span class="no">①</span>　AD＝AB<span class="rs">（正方形ADEB の辺）</span>…<span class="no">②</span><br>'
          '∠CAD＝90°＋∠BAC，∠GAB＝90°＋∠BAC より　∠CAD＝∠GAB　…<span class="no">③</span><br>'
          '①，②，③より<span class="rs">（2組の辺とその間の角がそれぞれ等しい）</span>　△ACD≡△AGB<br>'
          'よって<span class="rs">（合同な図形の対応する角は等しい）</span>　∠ACD＝∠AGB　…<span class="no">④</span><br>'
          '△AGH と △ICH において，④より　∠AGH＝∠ICH　…<span class="no">⑤</span><br>'
          '<span class="rs">（対頂角は等しい）</span>　∠AHG＝∠IHC　…<span class="no">⑥</span><br>'
          '三角形の内角の和は 180° だから，⑤，⑥より　∠CIH＝∠GAH<br>'
          '∠GAH＝90°<span class="rs">（正方形の角）</span>　だから　∠CIH＝90°</div>')
    s3_ = step(3, 'テンプレに入れて書く', pf + p('<span class="g">青い字＝理由。</span>'))
    k = kotae('上の「テンプレに入れて書く」のとおり', ['最後は「∠CIH＝90°」'])
    x = machigai([('「図で 90° に見える」と書く', '合同 → 角が等しい → 内角の和、の順に理由'), ('合同の証明を書かない', '∠ACD＝∠AGB の理由として必要')])
    return problem([h, d, f, s1_, s2_, s3_, k, x])


COIN = dougu('硬貨のルール', p('表＝<b class="b">○</b>（頂点 2 つ進む）、裏＝<b class="o">×</b>（1 つ進む）。1 周は頂点 4 つ分。A に止まったら終わり。') + SF.leg4())


def k41(no='⑴'):
    h = daimon('大問4　確率と場合の数（正方形の上を進む点）') + head('大問4 ' + no, '確率（硬貨を 2 回）')
    h += mondai('正方形ABCDの頂点Aに点Pがあります。硬貨を投げ，表が出たら頂点2つ分，裏が出たら頂点1つ分，点Pを反時計回り（A→B→C→D→A）に進めます。点Pが再び頂点Aに止まったとき，操作は終了します。硬貨を2回投げたときに，操作が終了する確率を求めなさい。（5点）', S.sq4(), 32)
    h += yaru('○×の樹形図で 4 通りを全部書き、2 回目に A に止まるものを数える。')
    d = COIN
    f = first('2 回なら出方は 4 通りしかない。全部書いて、進んだ数が 4 になるものをさがす。', '樹形図をかく。')
    tb = tbl(['1 回目', '2 回目', '進んだ数', '止まる所'], [['○', '○', '2＋2＝4', '<b class="r">A（終了）</b>'], ['○', '×', '2＋1＝3', 'D'], ['×', '○', '1＋2＝3', 'D'], ['×', '×', '1＋1＝2', 'C']], 13, hl=[0])
    leaves = [(2, 2), (2, 1), (1, 2), (1, 1)]
    figs = ''.join(SF.path_fig(list(q), 140, ''.join('○' if v == 2 else '×' for v in q)) for q in leaves)
    s1_ = step(1, '4 通りを全部書く', tb)
    s2_ = step(2, '図で見る', '<div>%s</div>' % figs + calc([(r'\dfrac{1}{4}', '4 通りのうち ○○ の 1 通り')], big=True))
    k = kotae(m(r'\dfrac14'), [r'\(\dfrac14\)'])
    x = machigai([('○× と ×○ を同じにして 3 通り', '順番がちがえば別')])
    return problem([h, d, f, s1_, s2_, k, x])


def k42a(no='⑵①'):
    h = head('大問4 ' + no, 'ちょうど 1 周で終わる進み方')
    h += mondai('点Pが正方形ABCDをちょうど1周したところで，操作が終了する場合の数は何通りあるか求めなさい。（6点）', S.sq4(), 32)
    h += yaru('○（2）と ×（1）で、<b>ちょうど 4</b> にする並べ方を全部数える。')
    d = COIN
    f = first('1 周＝4 つ分。2 と 1 をたして 4 にする並べ方を、樹形図でもれなく書けばよい。', '樹形図をかく。')

    def stop(sm):
        if sm == 4:
            return ('A に止まる ○', True)
        if sm == 5:
            return ('A をとびこす', False)
        return None
    tr, n = SF.tree_ox(4, stop, rh=27)
    s1_ = step(1, '樹形図（右は止まる所）', tr + calc([(r'\hl{5}\ (\text{通り})', 'A に止まる枝')], big=True))
    seqs = [[1, 1, 1, 1], [2, 1, 1], [1, 2, 1], [1, 1, 2], [2, 2]]
    figs = ''.join(SF.path_fig(q, 125, ''.join('○' if v == 2 else '×' for v in q)) for q in seqs)
    s2_ = step(2, '5 通りを図で確かめる', '<div>%s</div>' % figs)
    k = kotae('5 通り', ['5 通り'])
    x = machigai([('○×× を 1 通りと数える', '○ の場所がちがえば別（3 通り）')])
    return problem([h, d, f, s1_, s2_, k, x])


def k42b(no='⑵②'):
    h = head('大問4 ' + no, 'ちょうど 2 周で終わる進み方')
    h += mondai('点Pが正方形ABCDをちょうど2周したところで，操作が終了する場合の数は何通りあるか求めなさい。（6点）', S.sq4(), 32)
    h += yaru('1 周目は A に止まってはいけない → <b>D から ○ で A をとびこす</b>。前半 × 後半 で数える。')
    d = COIN + dougu('かけ算で数える', p('前半が 3 通り、そのそれぞれに後半が 3 通り → <b>3×3</b>'))
    f = first('A に止まるとそこで終わる。2 周するには A をとびこすしかない。とびこせるのは D から ○ のときだけ。', 'とびこし方を確かめる。')
    s1_ = step(1, 'A をとびこすのは D から ○ だけ', '<div>%s%s</div>' % (SF.path_fig([1, 1, 1, 2], 135, 'D から ○ → B', endmark=False), SF.path_fig([1, 1, 2], 135, 'C から ○ → A で終了')))

    def stop3(sm):
        return ('D に着く', True) if sm == 3 else None
    tr, _ = SF.tree_ox(3, stop3, rh=22, wcol=50)
    s2_ = step(2, '前半：A から D（3 つ分）', tr + calc([(r'3\ (\text{通り})', '×××、×○、○×')]))
    s3_ = step(3, '後半：B から A（3 つ分）', p('前半と同じ 3 通り（×××、×○、○×）。'))
    s4_ = step(4, 'かける', calc([(r'3\times3=\hl{9}\ (\text{通り})', '')], big=True))
    k = kotae('9 通り', ['9 通り'])
    x = machigai([('2 と 1 で 8 をつくる並べ方を全部数える', '1 周目で A に止まるものは終わってしまう')])
    return problem([h, d, f, s1_, s2_, s3_, s4_, k, x])


def s52(no='⑵'):
    h = head('大問5 ' + no, '45° に傾けたときの水面の高さ')
    h += mondai('辺FGを床につけたまま，線分AFが床と45°になるように容器をさらに傾けて，水をこぼしました。点Aから床に垂線をひき，床との交点をP，水面と線分APとの交点をQとするとき，床から水面までの高さPQを求めなさい。（6点）', YD.side(0, '45'), 50)
    h += yaru('PQ を <b>h</b> として、AP を 2 通り（AQ＋QP と 45° の三角形）で表して式をつくる。')
    d = KT.RNI + d_sanhei()
    f = first('水面は低い B を通る水平線。PQ は B の高さと同じ。相似で AQ を h で表せば、AP の式ができる。', 'AF と AP を出す。')
    P5 = SF.pts45()
    A, B, F, Q, R = (P5[n] for n in 'ABFQR')
    zA, zB, zQ, zF, zR = (complex(*q) for q in (A, B, Q, F, R))
    rot1 = abs(zA - zQ) / (zA - zQ)
    T1 = [zQ + (w - zQ) * rot1 * 2.2 for w in (zA, zB, zQ)]
    rot2 = abs(zF - zR) / (zF - zR)
    T2 = [zR + (w - zR) * rot2 * 1.1 for w in (zF, zB, zR)]
    cr = lambda T: ((T[1] - T[2]).conjugate() * (T[0] - T[2])).imag
    if (cr(T1) > 0) != (cr(T2) > 0):
        T2 = [zR + ((w - zR) * rot2 * 1.1).conjugate() for w in (zF, zB, zR)]
    T1 = [(w.real, w.imag) for w in T1]
    T2 = [(w.real, w.imag) for w in T2]
    s0 = step(1, '水面は B を通る水平線', p('PQ は B の高さ → これを h とする。'), YD.side(1, '45'), 50)
    s1_ = step(2, 'AF（三平方）', calc([(r'AF^2=12^2+6^2=180', ''), (r'AF=\hl{6\sqrt5}', '')]) + rladder(180), SF.f45('aef'), 48)
    s2_ = step(3, 'AP（1：1：√2）', calc([(r'AP=\dfrac{6\sqrt5}{\sqrt2}=\dfrac{6\sqrt{10}}{2}=\hl{3\sqrt{10}}', '分母の √ を消す')]), SF.f45('afp'), 48)
    s3_ = step(4, '△ABQ と △FBR（同じ形・1：2）', YD.two_tri(T1, T2, 'ABQ', 'FBR', '∽', marks=False) + calc([(r'AB:FB=6:12=1:2', ''), (r'AQ=\dfrac12FR,\ \ BQ=\dfrac12h', '')]), SF.f45('sim'), 44)
    s4_ = step(5, 'h の式をつくって解く', calc([
        (r'FR=3\sqrt{10}+\dfrac12h,\quad AQ=3\sqrt{10}-h', ''),
        (r'3\sqrt{10}-h=\dfrac12\left(3\sqrt{10}+\dfrac12h\right)', 'AQ＝FR の半分'),
        (r'12\sqrt{10}-4h=6\sqrt{10}+h', '全部に 4 をかける'),
        (r'5h=6\sqrt{10},\ \ h=\hl{\dfrac{6\sqrt{10}}{5}}', ''),
    ]), SF.f45('seg'), 48)
    k = kotae(m(r'\dfrac{6\sqrt{10}}{5}\ \text{cm}'), [r'\(\dfrac{6\sqrt{10}}{5}\ \text{cm}\)'])
    x = machigai([('PQ を見当で決める', '相似で式をつくる'), ('水面を E を通る線にする', 'B の方が低い')])
    return problem([h, d, f, s0, s1_, s2_, s3_, s4_, k, x])
