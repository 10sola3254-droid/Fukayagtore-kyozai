# -*- coding: utf-8 -*-
"""2024 公立 数学 とてもていねいな解説：大問2（作図・証明）、大問3（関数）、大問4（空間図形）"""
import os, sys, math
from tk import *
from tk import kotae, ref, big
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'nyushi_sugaku_2024_2025'))
import kit as KT  # noqa: E402
import y24d as Y  # noqa: E402
import y24fix as FX  # noqa: E402

SUISEN = dougu('コンパスで「直角な線（垂線）」をかく', p('① 点を中心に円 → 直線と 2 か所で交わる。② その 2 点から<b>同じ半径</b>で弧 → 交わる点。③ その点と、はじめの点を結ぶ。'))
NITOU = dougu('コンパスで「真ん中の点」をかく', p('2 つの点から<b>同じ半径</b>で弧 → 交わる 2 点を結ぶ（垂直二等分線）。線とのまじわりが真ん中。'))


def g21(no='⑴', top=True):
    h = (daimon('大問2　作図と証明') if top else '') + head('大問2 ' + no, '作図（台形の頂点 P）')
    h += mondai('下の図のように，∠ABC＝90° となる3点A，B，Cがあります。このとき，線分ACが対角線となり，AB∥PC，AB：PC＝2：1 であるような台形ABCPの頂点Pをコンパスと定規を使って作図しなさい。ただし，作図するためにかいた線は，消さないでおきなさい。（6点）', Y.fig_t(0), 50)
    h += yaru('P は「C を通り AB と平行な線」の上で、CP は <b>AB の半分</b>の長さ。')
    d = SUISEN + NITOU
    f = first('AB は BC と直角。だから AB と平行な線は、C で BC と直角な線になる。長さの「半分」は、AB の真ん中の点で作れる。', 'C を通り BC に直角な線をひく。')
    s1 = step(1, 'C を通り BC に直角な線', p('BC を C の先までのばし、C を中心に円 → 2 つの交点から同じ半径の弧 → 交点と C を結ぶ。'), Y.fig_t(1), 62)
    s2 = step(2, 'AB の真ん中 M', p('A と B から同じ半径の弧 → 交点を結ぶ → AB との交点が M。MB は AB の半分。'), Y.fig_t(2), 62)
    s3 = step(3, 'C を中心に半径 MB の円 → P', p('コンパスで MB の長さをとって、C から弧。ステップ 1 の線との<b>上側</b>の交点が P。'), Y.fig_t(3), 62)
    s4 = step(4, '確かめ：台形 ABCP', p('AB∥PC、PC は AB の半分、AC が対角線。'), Y.fig_t(4), 62)
    k = kotae('上のステップ 3 の P', ['作図の線は消さずに残す', 'P の文字を書く'])
    x = machigai([('P を C の下側にとる', 'それだと AC が対角線にならない'), ('PC を AB と同じ長さにする', 'AB の半分（MB）をうつす')])
    return problem([h, d, f, s1, s2, s3, s4, k, x])


def g22(no='⑵'):
    P = Y.SQ
    h = head('大問2 ' + no, '証明（三角形の合同・正方形 2 つ）')
    h += mondai('右の図のように，直角三角形ABCの辺ABを1辺とする正方形ADEBと，辺ACを1辺とする正方形ACFGがあります。このとき，△ACD≡△AGB であることを証明しなさい。（6点）', Y.fig_sq(0), 46)
    h += yaru('2 つの三角形をぬき出して<b>同じ向きに並べ</b>、等しい辺と角に印をつけてから、テンプレに入れる。')
    d = dougu('三角形の合同条件（3 つ）', p('① 3 組の辺がそれぞれ等しい') + p('② <b>2 組の辺とその間の角</b>がそれぞれ等しい') + p('③ 1 組の辺とその両はしの角がそれぞれ等しい'))
    f = first('正方形の辺は全部同じ長さ。だから辺は 2 組すぐ言える。あとは間の角を言えば ② が使える。', '△ACD と △AGB を見つける。')
    s1 = step(1, '2 つの三角形を見つける', p('△ACD（黄）と △AGB（青）。'), Y.fig_sq(1), 50)
    A, C, D, G, B = P['A'], P['C'], P['D'], P['G'], P['B']
    ang_ = math.degrees(math.atan2(C[1] - A[1], C[0] - A[0]) - math.atan2(G[1] - A[1], G[0] - A[0]))
    T2 = [A, Y.rot(G, A, ang_), Y.rot(B, A, ang_)]
    s2 = step(2, '同じ向きに並べて印をつける', Y.two_tri([A, C, D], T2, 'ACD', 'AGB')
              + p('<span class="r">｜</span> AC＝AG（正方形 ACFG の辺）　<span class="b">｜｜</span> AD＝AB（正方形 ADEB の辺）')
              + p('<span class="g">●</span> 間の角：∠CAD＝90°＋∠CAB、∠GAB＝90°＋∠CAB → 同じ'))
    pf = ('<div class="pf">△ACD と △AGB において<br>'
          '四角形ACFG は正方形だから　AC＝AG　…<span class="no">①</span><br>'
          '四角形ADEB は正方形だから　AD＝AB　…<span class="no">②</span><br>'
          '∠CAD＝∠CAB＋∠BAD＝∠CAB＋90°　…<span class="no">③</span><br>'
          '∠GAB＝∠GAC＋∠CAB＝90°＋∠CAB　…<span class="no">④</span><br>'
          '③，④より　∠CAD＝∠GAB　…<span class="no">⑤</span><br>'
          '①，②，⑤より<span class="rs">（2組の辺とその間の角がそれぞれ等しい）</span>から<br>△ACD≡△AGB</div>')
    s3 = step(3, 'テンプレに入れて書く', pf + p('<span class="g">青い字＝理由。</span>'))
    k = kotae('上の「テンプレに入れて書く」のとおり', ['最後は「△ACD≡△AGB」'])
    x = machigai([('∠CAD と ∠GAB を「どちらも 90°」とする', 'どちらも 90° に ∠CAB をたした角'), ('頂点の順をまちがえる（△ABG など）', 'A↔A、C↔G、D↔B の順')])
    return problem([h, d, f, s1, s2, s3, k, x])


KAI = Y.KAIWA3


def g31(no='⑴'):
    h = daimon('大問3　関数（動く点 P）') + head('大問3 ' + no, '点の座標を t で表す')
    h += mondai(KAI + '点 Q の \\(y\\) 座標は <b>ア</b>，点 R の \\(y\\) 座標は <b>イ</b> です。ア，イ にあてはまる式を，\\(t\\) を使って表しなさい。（4点）', Y.gr3(0), 42)
    h += yaru('Q と R の x 座標は P と同じ <b>t</b>。グラフの式の x に t を入れる。')
    d = dougu('グラフの上の点', p('点がグラフの上にある ＝ その点の x と y を式に入れると<b>成り立つ</b>。') + p('x に数（や文字）を入れれば、y が出る。'))
    f = first('ℓ は y 軸に平行（たての線）なので、ℓ の上の点は全部 x 座標が t。', 'Q の式 y＝x に x＝t を入れる。')
    s1 = step(1, 'Q：y＝x に入れる', calc([(r'y=\hl{t}', 'ア')], big=True), Y.gr3(1), 44)
    s2 = step(2, 'R：y＝⅓x² に入れる'.replace('⅓', '3分の1 '), calc([(r'y=\dfrac13\times t\times t=\hl{\dfrac13t^2}', 'イ')], big=True))
    k = kotae(r'ア \(t\)　イ \(\dfrac13t^2\)', [r'ア　\(t\)', r'イ　\(\dfrac13t^2\)'])
    x = machigai([(r'イ を \(\dfrac13t\) にする', 'x² → t×t'), ('ア を 0 にする', 'Q は直線 y＝x の上')])
    return problem([h, d, f, s1, s2, k, x])


def g32(no='⑵'):
    h = head('大問3 ' + no, '理由を説明する（Q と R の上下）')
    h += mondai('0＜t＜3 のとき PQ：RQ＝4：1 にあてはまるのは PQ：PR＝4：3 です。「3＜t≦5 の場合は，PQ：PR＝4：3 だと，PQ：RQ＝4：1 の条件にあてはまらない」理由を，点Qと点Rの \\(y\\) 座標にふれながら説明しなさい。（5点）', Y.gr3(1, 4.2), 40)
    h += yaru('t に数を入れて、<b>Q と R のどちらが上か</b>をくらべる。')
    d = dougu('数を入れてためす', p('文字のままでわからないときは、t＝2、t＝4 のように<b>数を入れて</b>くらべる。'))
    f = first('t が 3 より小さいときと大きいときで、Q と R の上下が入れかわる。上下が変わると、長さのたし算・ひき算が変わる。', '表に t＝2、3、4 を入れてくらべる。')
    tb = tbl(['t', 'Q の y（t）', 'R の y（⅓t²）'.replace('⅓', '3分の1 '), '上にあるのは'], [['2', '2', '1.33…', 'Q'], ['3', '3', '3', '同じ'], ['4', '4', '5.33…', '<b class="r">R</b>']], 12.5, hl=[2])
    s1 = step(1, '数を入れてくらべる', tb, Y.gr3(1, 4.2), 44)
    s2 = step(2, '上下が変わると比が変わる', p('0＜t＜3：R は Q の下 → PR＝PQ−RQ → 4：1 なら PQ：PR＝4：3') + p('3＜t≦5：<b>R は Q の上</b> → PR＝PQ＋RQ → 4：1 なら PQ：PR＝4：5'))
    k = kotae('R の y 座標が Q の y 座標より大きくなるから', [r'3＜t≦5 のとき，点R の y 座標 \(\dfrac13t^2\) が，点Q の y 座標 \(t\) より大きくなる（R が Q より上にある）から。'])
    x = machigai([('「t が 3 より大きいから」だけ', 'Q と R の y 座標の大きさにふれる')])
    return problem([h, d, f, s1, s2, k, x])


def g33(no='⑶'):
    h = head('大問3 ' + no, '比から t を求める（2 つの場合）')
    h += mondai(KAI + 'PQ：RQ＝4：1 になるときの点 P の \\(x\\) 座標をすべて求めなさい。（4点）', Y.gr3(1), 40)
    h += yaru('⑵ の 2 つの場合それぞれで、<b>比の式</b>をつくって t を出す。')
    d = dougu('比の式', calc([(r'a:b=c:d\ \to\ a\times d=b\times c', '外どうし＝内どうし')]))
    f = first('PQ＝t、PR＝⅓t² とわかっている。⑵ で、どちらの比を使うかもわかっている。'.replace('⅓', '3分の1 '), '0＜t＜3 の場合（PQ：PR＝4：3）から。')
    s1 = step(1, '0＜t＜3：PQ：PR＝4：3', calc([
        (r't:\dfrac13t^2=4:3', ''),
        (r'3t=\dfrac43t^2', '外どうし＝内どうし'),
        (r'9t=4t^2', '全部に 3 をかける'),
        (r't(4t-9)=0\ \to\ t=\hl{\dfrac94}', 't＝0 はだめ。2.25 は範囲に入る'),
    ]), Y.gr3(1, 2.25), 44)
    s2 = step(2, '3＜t≦5：PQ：PR＝4：5', calc([
        (r't:\dfrac13t^2=4:5', ''),
        (r'5t=\dfrac43t^2', ''),
        (r'15t=4t^2', '全部に 3 をかける'),
        (r't(4t-15)=0\ \to\ t=\hl{\dfrac{15}{4}}', '3.75 は範囲に入る'),
    ]), Y.gr3(1, 3.75), 44)
    k = kotae(m(r'\dfrac94,\ \dfrac{15}{4}'), [r'\(\dfrac94,\ \dfrac{15}{4}\)'])
    x = machigai([('1 つだけ答える', '「すべて」→ 2 つ'), ('t＝0 も答える', 't＝0 では三角形ができない')])
    return problem([h, d, f, s1, s2, k, x])


def g41(no='⑴', dai='大問4'):
    h = daimon(dai + '　空間図形（容器を傾ける）') + head(dai + ' ' + no, '傾けた容器に残る水の体積')
    h += mondai('1辺6cmの正方形を底面とし，高さが12cmの透明でふたのない直方体の容器ABCD−EFGHを水で満たし，水平な床の上に置きました。辺FGを床につけたまま，線分AFが床と垂直になるように容器を傾けて，水をこぼしました。容器に残っている水の体積を求めなさい。（6点）',
                '<div style="display:flex;gap:2mm">%s%s</div>' % (KT.figbox(FX.box3d(), 26), KT.figbox(FX.side(0), 38)), 64)
    h += yaru('正面（長方形 ABFE）の図で<b>水の面積</b>を出して、奥行き 6 をかける。')
    d = dougu('角柱の体積', calc([(r'\text{底面積}\times\text{高さ（奥行き）}', '')])) + dougu('相似な三角形', p('形が同じ三角形は、<b>辺の比が同じ</b>。'))
    f = first('立体のままでは水の形が見えない。どこで切っても同じ形なので、正面の長方形だけを見ればよい。', '正面の長方形で、水面の線をかく。')
    s1 = step(1, '正面の長方形で見る', p('奥行きは 6。正面の形がわかれば体積が出る。') + FX.tilt_fig())
    s2 = step(2, '水面は B を通る水平な線', p('口の AB のうち B が低い → 水は B からこぼれる。水面と AE の交点を J。'), FX.side(1), 56)
    s3 = step(3, '相似で AJ を出す', p('△JAB と △FEA は形が同じ（どちらも直角、もう 1 つの角も同じ）。') + calc([
        (r'AJ:AB=FE:EA', '対応する辺'),
        (r'AJ:6=6:12', ''),
        (r'12\times AJ=36,\ \ AJ=\hl{3}', '外どうし＝内どうし'),
    ]), FX.side(2), 46)
    s4 = step(4, '水の面積', calc([(r'6\times12=72', '長方形全体'), (r'\dfrac{6\times3}{2}=9', 'こぼれた三角形（赤）'), (r'72-9=\hl{63}', '水（青）')]), FX.sfig('area'), 48)
    s5 = step(5, '奥行き 6 をかける', calc([(r'63\times6=\hl{378}', '')], big=True), FX.vol_fig(), 44)
    k = kotae(m(r'378\ \text{cm}^3'), [r'\(378\ \text{cm}^3\)'])
    x = machigai([('水面を A を通る線にする', '低い B から水がこぼれる'), ('63 と答える（奥行きわすれ）', '×6 をする')])
    return problem([h, d, f, s1, s2, s3, s4, s5, k, x])


def g42(no='⑵'):
    h = head('大問4 ' + no, '床から水面までの高さ')
    h += mondai('⑴ のとき，水面と線分AFとの交点をIとします。床から水面までの高さFIを求めなさい。（4点）', FX.side(3), 40)
    h += yaru('<b>FI ＝ AF − AI</b>。AF と AI を別々に出してひく。')
    d = d_sanhei() + dougu('面積を 2 通りで見る', p('同じ三角形は、どの辺を底辺にしても<b>面積は同じ</b>。') + p('→ わからない高さを出せる。'))
    f = first('FI を直接は出せない。AF は三平方ですぐ出る。AI は △ABJ の「高さ」なので、面積を 2 通りで見て出す。', 'AF を三平方で出す。')
    s1 = step(1, 'AF（三平方）', calc([(r'AF^2=12^2+6^2=180', ''), (r'AF=\sqrt{180}=\hl{6\sqrt5}', '')]) + rladder(180), FX.sfig('aef'), 48)
    s2 = step(2, 'BJ（三平方）', calc([(r'BJ^2=6^2+3^2=45', 'AJ＝3 は ⑴'), (r'BJ=\sqrt{45}=\hl{3\sqrt5}', '')]) + rladder(45), FX.sfig('abj'), 48)
    s3 = step(3, 'AI（面積を 2 通りで）', calc([
        (r'\dfrac{6\times3}{2}=9', '底辺 AB・高さ AJ'),
        (r'\dfrac{3\sqrt5\times AI}{2}=9', '底辺 BJ・高さ AI でも 9'),
        (r'AI=\dfrac{18}{3\sqrt5}=\dfrac{6}{\sqrt5}=\hl{\dfrac{6\sqrt5}{5}}', '分母の √ を消す'),
    ]), FX.sfig('ai'), 48)
    s4 = step(4, 'FI ＝ AF − AI', calc([(r'6\sqrt5-\dfrac{6\sqrt5}{5}=\dfrac{30\sqrt5}{5}-\dfrac{6\sqrt5}{5}=\hl{\dfrac{24\sqrt5}{5}}', '分母を 5 にそろえる')], big=True), FX.sfig('fi'), 48)
    k = kotae(m(r'\dfrac{24\sqrt5}{5}\ \text{cm}'), [r'\(\dfrac{24\sqrt5}{5}\ \text{cm}\)'])
    x = machigai([('FI を 9 とする（AE の上の長さ）', 'FI は AF の上'), ('分母に √5 を残す', '上と下に √5 をかける')])
    return problem([h, d, f, s1, s2, s3, s4, k, x])
