# -*- coding: utf-8 -*-
"""2022 公立 数学 とてもていねいな解説：大問2〜4（学力）と 学校選択 大問2・3・5（図は くわしい解説 tools/nyushi_sugaku_2021_2023 のもの）"""
import os, sys
from tk import *
from tk import kotae, ref, big
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'nyushi_sugaku_2021_2023'))
import kit2  # noqa: E402,F401
import y22d as Y  # noqa: E402
import s22 as S  # noqa: E402

SANHEI = dougu('三平方の定理', p('直角三角形では　<b>底辺² ＋ 高さ² ＝ 斜辺²</b>（斜辺は直角の向かい側）'))
SETTEI = Y.SETTEI
ONLINE = lambda: Y.grid(hl={(2, 1): RED, (3, 3): RED, (4, 5): RED}, lines=[(lambda x: 2 * x - 3, BLU, None, 'y＝2x−3')])


def g21(no='⑴', unit='大問2'):
    h = daimon('大問2　作図と関数') + head(unit + ' ' + no, '作図（1：√2 → 直角）')
    h += mondai('下の図は，OAを半径とする中心角180°のおうぎ形です。\\(\\overset{\\frown}{AB}\\) 上に点Cをとるとき，AO：AC＝1：√2 となる点Cをコンパスと定規を使って作図しなさい。ただし，作図するためにかいた線は，消さないでおきなさい。（5点）', Y.fig_g21(0), 56)
    h += yaru('1：√2 の意味を考えて「<b>∠AOC＝90°</b>」になる C をさがし、<b>垂直二等分線</b>で作図する。')
    d = dougu('直角二等辺三角形の辺の比', p('直角二等辺三角形の辺は <b>1：1：√2</b>（√2 が斜辺）。') + p('OA＝OC（どちらも半径）で、AO：AC＝1：√2 → △AOC は O が直角の直角二等辺三角形。'))
    f = first('「1：√2」と書いてあったら、直角二等辺三角形を思い出す。', 'O から AB に垂直な線をひけばよい、とわかる。')
    s1 = step(1, 'C はどこか', p('∠AOC＝90° → OC は AB に<b class="r">垂直</b>。O は AB の真ん中なので、<b>AB の垂直二等分線</b>をかけばよい。'), Y.fig_g21(3), 56)
    s2 = step(2, 'A、B から同じ半径の弧', p('コンパスを AO より大きく開き、A（青）と B（オレンジ）を中心に弧をかいて、交点をつくる。'), Y.fig_g21(1), 56)
    s3 = step(3, '交点と O を結ぶ → 弧との交点が C', p('交点と O を通る直線（緑）をひく。弧 AB と交わるところが <b class="r">C</b>。'), Y.fig_g21(3), 56)
    k = kotae('O を通り AB に垂直な直線と、弧 AB の交点が C', ['作図の線（弧 2 本と直線）は消さずに残し、C の文字を書く'])
    x = machigai([('弧 AB のまん中を目分量でとる', '垂直二等分線で作図する'), ('作図の線を消す', '消さない')])
    return problem([h, d, f, s1, s2, s3, k, x])


def g22(no='⑵', unit='大問2'):
    h = head(unit + ' ' + no, '関数 y＝ax² と平行四辺形')
    h += mondai(r'右の図において，曲線は関数 \(y=ax^2\)（\(a>0\)）のグラフで，曲線上に \(x\) 座標が −3，3 である 2 点 A，B をとります。また，曲線上に \(x\) 座標が 3 より大きい点 C をとり，C と \(y\) 座標が等しい \(y\) 軸上の点を D とします。点 D の \(y\) 座標が 8 のとき，四角形 ABCD が平行四辺形になりました。このとき，\(a\) の値と平行四辺形 ABCD の面積を求めなさい。ただし，座標軸の単位の長さを 1cm とします。（5点）', Y.fig_g22(0), 50)
    h += yaru('平行四辺形の「<b>向かい合う辺は等しい</b>」から C の座標を出し、式に入れて a を出す。')
    d = dougu('平行四辺形のきまり', p('向かい合う辺は<b>平行で長さが同じ</b>。AB＝DC。') + p('面積 ＝ 底辺 × 高さ'))
    f = first('C の y 座標は 8 とわかっている。x 座標がわかれば、式に入れて a が出る。', 'AB の長さを出す。')
    s1 = step(1, 'AB の長さ → C の座標', calc([
        (r'AB=3-(-3)=\hl{6}', 'A と B は同じ高さ'),
        (r'DC=AB=6', '平行四辺形'),
        (r'C(\hl{6},\ 8)', 'D は y 軸上（x＝0）なので 0＋6'),
    ], big=True), Y.fig_g22(1), 50)
    s2 = step(2, 'a を出す', calc([
        (r'8=a\times6\times6', 'C(6, 8) を入れる'),
        (r'36a=8\ \to\ a=\dfrac{8}{36}=\hl{\dfrac{2}{9}}', '4 で約分'),
    ], big=True))
    s3 = step(3, '面積', calc([
        (r'\text{A, B の y}=\dfrac{2}{9}\times3\times3=2', ''),
        (r'\text{高さ}=8-2=6', ''),
        (r'6\times6=\hl{36}', '底辺 AB × 高さ'),
    ], big=True), Y.fig_g22(2), 50)
    k = kotae(m(r'a=\dfrac{2}{9}') + '　面積 36 cm²', ['\\(a=\\dfrac{2}{9}\\)　面積 36 cm²'])
    x = machigai([('C の x 座標を 3 にする', 'DC＝6 なので 6'), ('高さを 8 にする', 'AB は y＝2 の高さ → 8−2＝6')])
    return problem([h, d, f, s1, s2, s3, k, x])


def d31(no='⑴', unit='大問3'):
    h = daimon('大問3　座標とさいころの確率') + head(unit + ' ' + no, '2 点を通る直線の式')
    h += mondai(SETTEI + '<br>点Pが直線AB上にあるときについて，直線ABの式を求めなさい。（4点）')
    h += yaru('A(2, 1)、B(4, 5) から<b>傾き</b>と<b>切片</b>を出す。')
    d = dougu('直線の式', p(r'\(y=ax+b\)　a＝傾き ＝ \(\dfrac{y\text{ のふえた量}}{x\text{ のふえた量}}\)、b＝切片'))
    f = first('2 点がわかれば、右へいくつ・上へいくつ、で傾きが出る。', 'A から B へ、右へ 2、上へ 4。')
    s1 = step(1, '傾き', calc([(r'a=\dfrac{5-1}{4-2}=\dfrac{4}{2}=\hl{2}', '右へ 2、上へ 4')], big=True), Y.grid(lines=[(lambda x: 2 * x - 3, BLU, None, 'y＝2x−3')]), 48)
    s2 = step(2, '切片', calc([(r'1=2\times2+b\ \to\ b=\hl{-3}', 'A(2, 1) を入れる')], big=True))
    k = kotae(m('y=2x-3'), ['\\(y=2x-3\\)'])
    x = machigai([('傾きを \\(\\dfrac{2}{4}\\)', '上（分子）が y のふえた量')])
    return problem([h, d, f, s1, s2, k, x])


def d32(no='⑵', unit='大問3'):
    h = head(unit + ' ' + no, '三角形にならない点 P を数える')
    h += mondai('会話文の　ア　，　イ　にあてはまる数を求めなさい。<br>Kさん「点Pが直線AB上にあるときは，3点A，B，Pを結んでできる図形が三角形にならないからね。」<br>Kさん「三角形にならない点Pは　ア　個あるから，三角形になる場合は全部で　イ　通りになるね。」（4点）')
    h += yaru('P は 6×6＝36 か所。その中で<b>直線 y＝2x−3 の上</b>にある点を数えて、36 からひく。')
    d = dougu('さいころ 2 回の点', p('s も t も 1〜6 → 点は 6×6＝<b>36 こ</b>（方眼のマス目の交点）。'))
    f = first('直線の上の点は、s を 1〜6 で 1 つずつ式に入れれば全部見つかる。', 's＝1, 2, … を t＝2s−3 に入れる。')
    s1 = step(1, '直線の上の点', tbl(['s', '1', '2', '3', '4', '5', '6'], [['t＝2s−3', '−1 ×', '<b>1 ○</b>', '<b>3 ○</b>', '<b>5 ○</b>', '7 ×', '9 ×']], 12.5)
              + p('t は 1〜6 だけ → (2, 1)＝A、(3, 3)、(4, 5)＝B の <b class="r">3 こ</b>'), ONLINE(), 48)
    s2 = step(2, '三角形になる数', calc([(r'36-3=\hl{33}', '')], big=True))
    k = kotae('ア 3　イ 33', ['ア 3　イ 33'])
    x = machigai([('A、B を数えない', 'P が A や B と重なっても三角形にならない'), ('t＝7 も入れる', 'さいころの目は 6 まで')])
    return problem([h, d, f, s1, s2, k, x])


def d33(no='⑶', unit='大問3'):
    h = head(unit + ' ' + no, '面積が 4cm² 以上になる確率')
    h += mondai(SETTEI + '<br>【Eさんがつくった問題】について，△ABPの面積が4cm²以上になる確率を，途中の説明も書いて求めなさい。（6点）')
    h += yaru('P から<b>たての線</b>をひいて AB との交点 Q をとると、<b>面積 ＝ PQ</b> になる。PQ が 4 以上の点を数える。')
    d = dougu('たての線で 2 つに分ける', p(r'△ABP ＝ △APQ ＋ △BPQ ＝ \(\dfrac{1}{2}\times PQ\times\)（A と B の x の差 2）＝ <b>PQ</b>'))
    f = first('三角形の向きがいろいろで、底辺と高さが決めにくい。たての線 PQ を共通の底辺にすれば、どの P でも同じ式になる。', 'P から直線 AB まで、たてにはかる。')
    s1 = step(1, '面積 ＝ PQ', calc([
        (r'\triangle ABP=\dfrac{1}{2}\times PQ\times2=\hl{PQ}', ''),
        (r'PQ=t-(2s-3)\ \text{の大きさ}', 'P(s, t) と Q(s, 2s−3)'),
    ], big=True), Y.area_fig(), 50)
    s2 = step(2, '36 マスの表で PQ を調べる', Y.area_table() + p('4 以上（○）は <b class="r">15 マス</b>。'),
              Y.grid(hl={(x, y): RED for x in range(1, 7) for y in range(1, 7) if abs(y - 2 * x + 3) >= 4},
                     lines=[(lambda x: 2 * x - 3, '#555', None, ''), (lambda x: 2 * x + 1, RED, '5,3', '面積4'), (lambda x: 2 * x - 7, RED, '5,3', '面積4')]), 46)
    s3 = step(3, '確率', calc([(r'\dfrac{15}{36}=\hl{\dfrac{5}{12}}', '分母は目の出方の全部 36。3 で約分')], big=True))
    k = kotae(m(r'\dfrac{5}{12}'), ['P(s, t) を通り y 軸に平行な直線と直線 AB の交点を Q とすると Q(s, 2s−3)',
        r'\(\triangle ABP=\dfrac{1}{2}\times PQ\times(4-2)=PQ\) なので、PQ≧4 となる点を数える',
        '上側：(1,3)(1,4)(1,5)(1,6)(2,5)(2,6) の 6 通り、下側：(4,1)(5,1)(5,2)(5,3)(6,1)(6,2)(6,3)(6,4)(6,5) の 9 通り',
        r'あわせて 15 通り。確率は \(\dfrac{15}{36}=\dfrac{5}{12}\)'])
    x = machigai([('分母を 33 にする', '目の出方は全部で 36 通り'), ('ちょうど 4 を入れない', '「以上」は 4 もふくむ')])
    return problem([h, d, f, s1, s2, s3, k, x])


def d41(no='⑴', unit='大問4'):
    h = daimon('大問4　円と接線') + head(unit + ' ' + no, '証明（直角三角形の合同）')
    h += mondai('下の図のように，点Oを中心とする円Oの円周上に2点A，Bをとり，A，Bを通る円Oの接線をそれぞれℓ，mとします。直線ℓとmとが点Pで交わるとき，PA＝PB であることを証明しなさい。（6点）', Y.fig41(0), 54)
    h += yaru('O と A、O と B、O と P を結んで、<b>△APO と △BPO が合同</b>なことを示す。')
    d = dougu('円の接線（公式として覚える）', p('円の接線は、接点を通る半径と<b>垂直</b>（90°）。') + p('直角三角形の合同条件：<b>斜辺と他の 1 辺がそれぞれ等しい</b>'))
    f = first('PA と PB を辺にもつ三角形が合同なら、PA＝PB と言える。', '補助線 OA、OB、OP をひく。')
    s1 = step(1, '2 つの三角形をつくる', p('△APO（黄）と △BPO（青）。接線と半径は垂直 → どちらも<b>直角三角形</b>。'), Y.fig41(1), 54)
    s2 = step(2, '向きをそろえて並べ、印', Y.two_tri([Y.TO, Y.TA, Y.TP], [Y.TO, Y.TA, Y.TP], 'OAP', 'OBP', marks=False)
              + p('<span class="r">直角</span> ∠OAP＝∠OBP　<span class="b">｜</span> OA＝OB（半径）　<span class="g">共通</span> PO'))
    pf = ('<div class="pf">△APO と △BPO において<br>'
          '円の接線は接点を通る半径に垂直だから<br>∠PAO＝∠PBO＝90°　…<span class="no">①</span><br>'
          '円 O の半径だから　AO＝BO　…<span class="no">②</span><br>'
          '共通な辺だから　PO＝PO　…<span class="no">③</span><br>'
          '①，②，③より<span class="rs">（直角三角形の斜辺と他の1辺がそれぞれ等しい）</span><br>'
          '△APO≡△BPO<br>合同な図形の対応する辺は等しいから　PA＝PB</div>')
    s3 = step(3, '証明のテンプレに入れる', pf)
    k = kotae('上の証明', ['理由は（ ）の中に書く。最後まで書けなくても、①②③が書ければ部分点'])
    x = machigai([('「2 辺とその間の角」と書く', '直角は 2 辺の間ではない → 直角三角形の合同条件'), ('最後の PA＝PB を書き忘れる', '合同のあとに「対応する辺は等しい」')])
    return problem([h, d, f, s1, s2, s3, k, x])


def d42(no='⑵', unit='大問4'):
    h = head(unit + ' ' + no, '2 つの円と接線（三平方の定理）')
    h += mondai('下の図のように，直線ℓ，mに接し，円Oに点Qで接する円の中心をRとします。また，点Qを通る円Oと円Rの共通の接線をnとし，ℓとnとの交点をCとします。円Oの半径が5cm，円Rの半径が3cmであるとき，線分PCの長さを求めなさい。（5点）', Y.fig42(0), 62)
    h += yaru("直角三角形 RXO で三平方 → A'A。接線の長さが等しいことで CA。相似で PA。最後に PC＝PA−CA。")
    d = SANHEI + dougu('接線の 2 つのきまり', p('① 接線と半径は<b>垂直</b>　② 円の外の 1 点からひいた 2 本の接線の長さは<b>等しい</b>'))
    f = first('円の中心どうしを結ぶと、RO＝3＋5＝8 とわかる。直角三角形ができれば三平方が使える。', "R から OA に垂線 RX をひく。")
    s1 = step(1, '半径をかきこむ', p("OA と RA' は ℓ に垂直 → 平行。RO＝3＋5＝<b>8</b>。"), Y.fig42(1), 58)
    s2 = step(2, "△RXO で三平方 → A'A", calc([
        (r'OX=5-3=\hl{2}', "XA＝RA'＝3"),
        (r'RX^2+2^2=8^2\ \to\ RX^2=60', '底辺²＋高さ²＝斜辺²'),
    ], big=True) + rladder(60) + calc([(r"A'A=RX=\hl{2\sqrt{15}}", '長方形の向かい合う辺')], big=True), Y.fig42(2), 58)
    s3 = step(3, 'C は真ん中', calc([(r"CA'=CQ=CA", '接線の長さは等しい'), (r"CA=2\sqrt{15}\div2=\hl{\sqrt{15}}", '')], big=True), Y.fig42(3), 58)
    s4 = step(4, '相似で PA → PC', p('RX∥PA → △OXR と △OAP は相似（OX：OA＝2：5）。') + calc([
        (r'2\sqrt{15}:PA=2:5\ \to\ PA=\hl{5\sqrt{15}}', '外どうし＝内どうし'),
        (r'PC=5\sqrt{15}-\sqrt{15}=\hl{4\sqrt{15}}', 'PA−CA'),
    ], big=True), Y.fig42(4), 58)
    k = kotae(m(r'4\sqrt{15}') + ' cm', ['\\(4\\sqrt{15}\\) cm'])
    x = machigai([('OX＝5＋3', 'OX＝OA−XA＝5−3＝2'), ('PC＝PA', 'C は A と A\' の真ん中。CA をひく')])
    return problem([h, d, f, s1, s2, s3, s4, k, x])


# ---------------- 学校選択 ----------------
def s21(no='⑴', unit='大問2'):
    h = daimon('大問2　作図と関数') + head(unit + ' ' + no, '作図（AC：AB＝1：√2）')
    h += mondai('下の図の線分AB上に点Cをとるとき，AC：AB＝1：√2 となる点Cをコンパスと定規を使って作図しなさい。ただし，作図するためにかいた線は，消さないでおきなさい。（6点）', S.fig21(0), 56)
    h += yaru('AB を斜辺とする<b>直角二等辺三角形 ADB</b> をつくると、AD：AB＝1：√2。AD と同じ長さを AB の上にうつす。')
    d = dougu('直角二等辺三角形', p('辺の比は <b>1：1：√2</b>（√2 が斜辺）。') + p('AB の真ん中 M から、AB と垂直に MA と同じ長さ進んだ点 D → ∠ADB＝90°、AD＝BD。'))
    f = first('√2 の長さは定規ではかれない。直角二等辺三角形をつくれば、比が自動で 1：√2 になる。', 'AB の垂直二等分線をひく。')
    s1 = step(1, 'AB の垂直二等分線', p('A、B から同じ半径の弧 → 交点を結ぶ（緑）。AB との交点が真ん中 M。'), S.fig21(1), 56)
    s2 = step(2, 'M を中心に半径 MA の円 → D', p('垂直二等分線との交点が D。△ADB は直角二等辺三角形。'), S.fig21(2), 56)
    s3 = step(3, 'A を中心に半径 AD の弧 → C', p('AB との交点が <b class="r">C</b>。AC＝AD なので AC：AB＝1：√2。'), S.fig21(4), 56)
    k = kotae('AC＝AD となる AB 上の点 C', ['作図の線は消さずに残し、C の文字を書く'])
    x = machigai([('中点 M を C にする', 'それは 1：2。√2 には直角二等辺三角形'), ('作図の線を消す', '消さない')])
    return problem([h, d, f, s1, s2, s3, k, x])


def s22(no='⑵', unit='大問2'):
    h = head(unit + ' ' + no, '放物線とたこ形（三平方）')
    h += mondai(r'右の図において，曲線は関数 \(y=ax^2\)（\(a>0\)）のグラフで，曲線上に \(x\) 座標が −3，3 である 2 点 A，B をとります。また，曲線上に \(x\) 座標が 3 より大きい点 C をとり，C と \(y\) 座標が等しい \(y\) 軸上の点を D とします。線分 AC と線分 BD との交点を E とすると，AE＝EC で，AC⊥BD となりました。このとき，\(a\) の値を求めなさい。（6点）', S.fig22(0), 50)
    h += yaru('BD は AC の<b>垂直二等分線</b> → BA＝BC、DA＝DC。三平方で式を 2 本つくって C の x 座標を出す。')
    d = SANHEI + dougu('垂直二等分線の上の点', p('垂直二等分線の上の点は、両はし（A と C）から<b>同じ距離</b>。'))
    f = first('「AE＝EC で AC⊥BD」は垂直二等分線のこと。等しい辺が 2 組見つかる。', 'BA＝BC、DA＝DC を書く。')
    s1 = step(1, '等しい辺', calc([(r'BA=BC=\hl{6}', 'BA＝3−(−3)'), (r'DA=DC=\hl{c}', 'C の x 座標を c')], big=True), S.fig22(1), 52)
    s2 = step(2, '三平方で 2 本（h＝C と A の高さの差）', calc([
        (r'3^2+h^2=c^2', 'DA（底辺 3、高さ h）'),
        (r'(c-3)^2+h^2=6^2', 'BC（底辺 c−3、高さ h）'),
    ], big=True))
    s3 = step(3, 'ひいて h² を消す', calc([
        (r'9-(c^2-6c+9)=c^2-36', '(c−3)² は 4 回かけて展開'),
        (r'2c^2-6c-36=0\ \to\ c^2-3c-18=0', '2 でわる'),
        (r'(c+3)(c-6)=0\ \to\ c=\hl{6}', 'かけて −18、たして −3。c＞3'),
    ], big=True))
    s4 = step(4, 'h と a', calc([
        (r'h^2=36-9=27\ \to\ h=\hl{3\sqrt3}', ''),
    ], big=True) + rladder(27) + calc([
        (r'h=a\times6^2-a\times3^2=27a', 'C と A の高さの差'),
        (r'27a=3\sqrt3\ \to\ a=\hl{\dfrac{\sqrt3}{9}}', '3 で約分'),
    ], big=True))
    k = kotae(m(r'a=\dfrac{\sqrt3}{9}'), ['\\(a=\\dfrac{\\sqrt3}{9}\\)'])
    x = machigai([('E を BD の中点とも考える', 'わかっているのは AE＝EC だけ'), ('c＝−3 も答える', 'C の x 座標は 3 より大きい')])
    return problem([h, d, f, s1, s2, s3, s4, k, x])


def s31(no='⑴', unit='大問3'):
    h = daimon('大問3　座標とさいころの確率') + head(unit + ' ' + no, '∠APB＝90° になる確率')
    h += mondai(SETTEI.split('<br><b>【E')[0] + '<br>∠APB＝90° になる確率を求めなさい。（5点）')
    h += yaru('∠APB＝90° の P は、<b>AB を直径とする円の上</b>。その円の上の格子点を数える。')
    d = dougu('直径と円周角（公式として覚える）', p('直径に対する円周角は <b>90°</b>。') + SANHEI)
    f = first('P を 1 つずつ調べると 36 回。円をかけば、候補が一目でわかる。', 'AB の真ん中 M と半径を出す。')
    s1 = step(1, '円の中心と半径', calc([
        (r'M\left(\dfrac{2+4}{2},\ \dfrac{1+5}{2}\right)=(3,\ 3)', 'AB の真ん中'),
        (r'MA^2=1^2+2^2=\hl{5}', '三平方'),
    ], big=True))
    import math
    kk = 28
    g = Y.grid(hl={(4, 1): RED, (2, 5): RED, (5, 4): RED, (5, 2): RED, (1, 4): RED, (1, 2): RED})
    g = g.replace('</svg>', '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="%s" stroke-width="1.8"/></svg>' % (30 + 3 * kk, 200 - 3 * kk, kk * math.sqrt(5), BLU))
    s2 = step(2, '円の上の格子点', p('M から「横 ±1・たて ±2」「横 ±2・たて ±1」の 8 点。A、B をのぞいて <b class="r">6 通り</b>。'), g, 50)
    s3 = step(3, '確率', calc([(r'\dfrac{6}{36}=\hl{\dfrac{1}{6}}', '')], big=True))
    k = kotae(m(r'\dfrac{1}{6}'), ['\\(\\dfrac{1}{6}\\)'])
    x = machigai([('A、B もふくめて 8 通り', 'A、B では角ができない'), ('真上・真下だけ探す', '円の上を全部')])
    return problem([h, d, f, s1, s2, s3, k, x])


def s32(no='⑵', unit='大問3'):
    h = head(unit + ' ' + no, '三角形にならない点 P（直線 AB 上）')
    h += mondai('会話文の　ア　にあてはまる直線の式を求めなさい。また，　イ　にあてはまる数を求めなさい。<br>Rさん「点Pが直線　ア　上にあるときは三角形にならないから，三角形になる場合は全部で　イ　通りになるね。」（6点）')
    h += yaru('ア：A、B を通る直線の式。イ：その直線の上の点を 36 からひく。')
    d = dougu('直線の式', p(r'傾き ＝ \(\dfrac{y\text{ のふえた量}}{x\text{ のふえた量}}\)、1 点を入れて切片'))
    f = first('三角形にならないのは 3 点が一直線にならぶとき。', '直線 AB の式を出す。')
    s1 = step(1, 'ア：直線 AB', calc([(r'a=\dfrac{5-1}{4-2}=2', ''), (r'1=2\times2+b\ \to\ b=-3', ''), (r'y=\hl{2x-3}', '')], big=True))
    s2 = step(2, 'イ：直線上の点をのぞく', tbl(['s', '1', '2', '3', '4', '5', '6'], [['t＝2s−3', '−1 ×', '<b>1 ○</b>', '<b>3 ○</b>', '<b>5 ○</b>', '7 ×', '9 ×']], 12.5)
              + calc([(r'36-3=\hl{33}', '')], big=True), ONLINE(), 46)
    k = kotae('ア ' + m('y=2x-3') + '　イ 33', ['ア \\(y=2x-3\\)　イ 33'])
    x = machigai([('イ を 34（A、B だけのぞく）', '(3, 3) も直線の上'), ('傾きを 1/2', '上が y のふえた量')])
    return problem([h, d, f, s1, s2, k, x])


def s51(no='⑴', unit='大問5'):
    h = daimon('大問5　球を切った立体') + head(unit + ' ' + no, '立体 V は球の何分の 1？')
    h += mondai('下の図1は中心O，半径 r cm の球を，Oを通る平面で切った半球で，切り口の円の円周上に∠AOB＝90°となるように2点A，Bをとります。また，∠AOC＝∠BOC＝90°となる半球の表面上の点をCとし，半球を点A，O，Cを通る平面と点B，O，Cを通る平面で切ります。できる立体のうち点A，B，Cを含むものを V とします。立体Vの体積を求めなさい。（4点）', S.qsphere(0), 50)
    h += yaru('V が<b>球の何分の 1</b> かを考えて、球の体積にかける。')
    d = dougu('球の体積', big(r'\(V=\dfrac{4}{3}\pi r^3\)', 15) + p('（身の上に心配ある参上）'))
    f = first('半球（1/2）を、さらに 90° ずつに切っている。', '「1/2 の、さらに何分の 1 か」を考える。')
    s1 = step(1, '何分の 1 か', calc([(r'\dfrac{1}{2}\times\dfrac{90}{360}=\dfrac{1}{2}\times\dfrac{1}{4}=\hl{\dfrac{1}{8}}', '')], big=True))
    s2 = step(2, '体積', calc([(r'\dfrac{4}{3}\pi r^3\times\dfrac{1}{8}=\hl{\dfrac{\pi r^3}{6}}', '4 で約分')], big=True))
    k = kotae(m(r'\dfrac{\pi r^3}{6}') + ' cm³', ['\\(\\dfrac{1}{6}\\pi r^3\\) cm³'])
    x = machigai([('半球の体積で終わる', 'さらに 1/4'), ('\\(\\dfrac{4}{3}\\pi r^2\\)', '体積は r³')])
    return problem([h, d, f, s1, s2, k, x])


def s52(no='⑵', unit='大問5'):
    h = head(unit + ' ' + no, '四角錐 A−OBDC（底面は真上から）')
    h += mondai('図2において，おうぎ形OBCの \\(\\overset{\\frown}{BC}\\) の長さを二等分する点Dをとります。5つの点A，B，C，D，Oを頂点とする四角錐の体積を，途中の説明も書いて求めなさい。（7点）', S.qsphere(1), 50)
    h += yaru('底面 OBDC を<b>真上から見た平面の図</b>にして面積を出し、高さ OA＝r で錐の体積。')
    d = dougu('錐の体積と 45° の直角三角形', p('錐の体積 ＝ 底面積 × 高さ × <b>1/3</b>') + p('45° の直角三角形（直角二等辺三角形）は 1：1：√2'))
    f = first('立体のままでは底面の形が見えにくい。真上から見れば、おうぎ形の中の四角形になる。', '底面を △OBD と △ODC に分ける。')
    s1 = step(1, '真上から見た図', calc([(r'\angle DOC=90^\circ\div2=45^\circ', ''), (r'\text{D から OC への高さ}=\dfrac{r}{\sqrt2}=\hl{\dfrac{\sqrt2}{2}r}', '1：√2')], big=True), S.topview52(0), 52)
    s2 = step(2, '底面積', calc([
        (r'\triangle ODC=\dfrac{1}{2}\times r\times\dfrac{\sqrt2}{2}r=\dfrac{\sqrt2}{4}r^2', ''),
        (r'OBDC=\dfrac{\sqrt2}{4}r^2\times2=\hl{\dfrac{\sqrt2}{2}r^2}', '△OBD も同じ'),
    ], big=True))
    s3 = step(3, '体積', calc([(r'\dfrac{1}{3}\times\dfrac{\sqrt2}{2}r^2\times r=\hl{\dfrac{\sqrt2}{6}r^3}', '高さ OA＝r')], big=True))
    k = kotae(m(r'\dfrac{\sqrt2}{6}r^3') + ' cm³', ['OA⊥平面 OBC なので、底面は四角形 OBDC、高さは OA＝r',
        r'∠BOD＝∠DOC＝45° より、D から OC への垂線は \(\dfrac{\sqrt2}{2}r\)',
        r'OBDC＝\(\dfrac{1}{2}\times r\times\dfrac{\sqrt2}{2}r\times2=\dfrac{\sqrt2}{2}r^2\)', r'体積は \(\dfrac{1}{3}\times\dfrac{\sqrt2}{2}r^2\times r=\dfrac{\sqrt2}{6}r^3\)（cm³）'])
    x = machigai([('底面をおうぎ形にする', 'D は弧の上の 1 点。底面は四角形'), ('1/3 をかけ忘れる', '錐の体積')])
    return problem([h, d, f, s1, s2, s3, k, x])


def s53(no='⑶', unit='大問5'):
    h = head(unit + ' ' + no, '五面体の体積（三角錐台＋三角錐）')
    h += mondai('図2において，おうぎ形OBCの \\(\\overset{\\frown}{BC}\\) 上に∠COE＝30°となる点Eをとり，点Eと線分OAを通る平面で立体Vを切ると，点Cを含む立体ができます。おうぎ形OACの \\(\\overset{\\frown}{AC}\\) を1：2に分ける点をF，おうぎ形OAEの \\(\\overset{\\frown}{AE}\\) を1：2に分ける点をGとするとき，6つの点A，C，E，F，G，Oを頂点とする五面体の体積を求めなさい。（6点）')
    h += yaru('F、G から OA に垂線をひき（足 H）、<b>平面 HFG で上と下に分ける</b>。下＝三角錐台、上＝三角錐。')
    d = dougu('30° の直角三角形・相似な立体', p('30°・60°・90° の直角三角形は <b>1：2：√3</b>') + p('相似比 1：2 → 面積比 1：4、体積比 <b>1：8</b>'))
    f = first('そのままでは形が複雑。平らな面 HFG で切れば、錐の形 2 つになる。', '平面 OAC の図（横から）をかく。')
    s1 = step(1, '横から見た図で長さ', calc([
        (r'HF=\dfrac{r}{2},\ OH=\dfrac{\sqrt3}{2}r', '∠AOF＝30°、OF＝r'),
        (r'OX=\sqrt3\,r', 'CF をのばすと X。H は OX の真ん中'),
        (r'AH=r-\dfrac{\sqrt3}{2}r=\dfrac{2-\sqrt3}{2}r', ''),
    ], big=True), S.side53(), 56)
    s2 = step(2, '底面の面積', calc([
        (r'\triangle OCE=\dfrac{1}{2}\times r\times\dfrac{r}{2}=\dfrac{r^2}{4}', 'E から OC への高さ r/2'),
        (r'\triangle HFG=\dfrac{r^2}{4}\times\dfrac{1}{4}=\dfrac{r^2}{16}', '面積比 1：4'),
    ], big=True), S.front53(), 40)
    s3 = step(3, '下の三角錐台', calc([
        (r'X\!-\!OCE=\dfrac{1}{3}\times\dfrac{r^2}{4}\times\sqrt3\,r=\dfrac{\sqrt3}{12}r^3', ''),
        (r'\dfrac{\sqrt3}{12}r^3\times\dfrac{7}{8}=\hl{\dfrac{7\sqrt3}{96}r^3}', '小さい錐（1/8）をひく'),
    ], big=True))
    s4 = step(4, '上の三角錐とたす', calc([
        (r'\dfrac{1}{3}\times\dfrac{r^2}{16}\times\dfrac{2-\sqrt3}{2}r=\dfrac{2-\sqrt3}{96}r^3', '高さ AH'),
        (r'\dfrac{7\sqrt3+2-\sqrt3}{96}r^3=\dfrac{6\sqrt3+2}{96}r^3=\hl{\dfrac{3\sqrt3+1}{48}r^3}', '2 で約分'),
    ], big=True))
    k = kotae(m(r'\dfrac{3\sqrt3+1}{48}r^3') + ' cm³', ['\\(\\dfrac{3\\sqrt3+1}{48}r^3\\) cm³'])
    x = machigai([('V の 1/3 と考える', 'F、G で平らに切っているので錐に分ける'), ('小さい錐を 1/2 倍', '体積比は 3 乗 → 1/8')])
    return problem([h, d, f, s1, s2, s3, s4, k, x])
