# -*- coding: utf-8 -*-
"""2021 学校選択 だけの問題"""
import math
from kit2 import *
from y23z import plane, curve
import y21z as Z
import y21d as D

YEL = '#fff59d'


def s1(no='⑴'):
    h = head('式の計算', U1 + no, '分数の式のひき算（通分）')
    h += mondai(r'\(\dfrac{4x-y}{2}-(2x-3y)\) を計算しなさい。（4点）') + answer(m(r'\dfrac{5}{2}y'))
    h += junban(['(2x−3y) を分母 1 の分数にしてから、分母を 2 にそろえる（通分）', '1 本の分数にして、分子のかっこをはずす（− に注意）', '同じ文字どうしをまとめる'])
    s = step(1, '通分して 1 本の分数に', calc([
        (r'\dfrac{4x-y}{2}-\dfrac{2x-3y}{1}', '整数の式は分母を 1 にする'),
        (r'=\dfrac{4x-y}{2}-\dfrac{2(2x-3y)}{2}', '分母と分子に 2 をかけて分母を 2 に'),
        (r'=\dfrac{4x-y-2(2x-3y)}{2}', '1 本の分数にする（分子にかっこをつける）'),
        (r'=\dfrac{4x-y-4x+6y}{2}', '−2×2x＝−4x、−2×(−3y)＝＋6y'),
        (r'=\dfrac{5y}{2}', '4x−4x＝0、−y＋6y＝5y'),
    ]))
    return problem([h, s + miss([r'× \(\dfrac{4x-y-4x-6y}{2}\) → ○ −2×(−3y) は ＋6y', '× 分母を消して 5y と答える → ○ 方程式ではないので分母は残す'])], pack=True)


def s2(no='⑵'):
    h = head('式の値', U1 + no, 'x(x−6)＋y(y−6) にしてから代入')
    h += mondai(r'\(x=3+\sqrt5,\ y=3-\sqrt5\) のとき，\(x^2-6x+y^2-6y\) の値を求めなさい。（4点）') + answer(m('-8'))
    h += junban(['x の項、y の項をそれぞれ x でくくる、y でくくる', 'x−6、y−6 を先に計算する', '4回かけていく展開で計算する'])
    s1_ = step(1, '式を変形して、x−6・y−6 を出す', calc([
        (r'x^2-6x+y^2-6y=x(x-6)+y(y-6)', 'x でくくる・y でくくる'),
        (r'x-6=3+\sqrt5-6=-3+\sqrt5', ''),
        (r'y-6=3-\sqrt5-6=-3-\sqrt5', ''),
    ]))
    s2_ = step(2, 'x(x−6) を計算', calc([
        (r'(3+\sqrt5)(-3+\sqrt5)', ''),
        (r'=3\times(-3)+3\times\sqrt5+\sqrt5\times(-3)+\sqrt5\times\sqrt5', '4回かける'),
        (r'=-9+3\sqrt5-3\sqrt5+5', ''),
        (r'=-4', ''),
    ]))
    s3_ = step(3, 'y(y−6) を計算してたす', calc([
        (r'(3-\sqrt5)(-3-\sqrt5)', ''),
        (r'=3\times(-3)+3\times(-\sqrt5)-\sqrt5\times(-3)-\sqrt5\times(-\sqrt5)', '4回かける'),
        (r'=-9-3\sqrt5+3\sqrt5+5', ''),
        (r'=-4', ''),
        (r'x(x-6)+y(y-6)=-4+(-4)=-8', ''),
    ]))
    return problem([h, s1_, s2_, s3_ + miss(['× そのまま代入して (3＋√5)² … と長い計算をしてミス → ○ 先にくくると計算が短い', r'× \(\sqrt5\times\sqrt5=25\) → ○ 5'])])


def s3(no='⑶'):
    h = head('2次方程式', U1 + no, '同じかたまりを A とおく')
    h += mondai(r'2次方程式 \((2x+1)^2-7(2x+1)=0\) を解きなさい。（4点）') + answer(m(r'x=-\dfrac{1}{2},\ 3'))
    h += junban(['2x＋1 を A とおく', 'A でくくって因数分解', 'A をもとにもどして x を求める'])
    s = step(1, 'A とおいて解く', calc([
        (r'A^2-7A=0', '2x＋1＝A'),
        (r'A(A-7)=0', 'A でくくる'),
        (r'A=0\ \text{または}\ A=7', ''),
    ]))
    s2_ = step(2, 'もとにもどす', calc([
        (r'2x+1=0\ \Rightarrow\ 2x=-1\ \Rightarrow\ x=-\dfrac{1}{2}', ''),
        (r'2x+1=7\ \Rightarrow\ 2x=6\ \Rightarrow\ x=3', ''),
    ]))
    return problem([h, s, s2_ + miss(['× 両辺を (2x＋1) でわって 2x＋1＝7 だけにする → ○ わると A＝0 の解がなくなる', '× A＝0, 7 で終わる → ○ x にもどす'])], pack=True)


# ---------- ⑺ 展開図とねじれ ----------
NETL = {'A': (1, 0), 'B': (2, 0), 'C': (0, 1), 'D': (1, 1), 'E': (2, 1), 'F': (3, 1), 'G': (0, 2), 'H': (1, 2), 'I': (2, 2), 'J': (3, 2), 'K': (4, 2), 'L': (2, 3), 'M': (3, 3), 'N': (4, 3)}
NETC = [(1, 0), (0, 1), (1, 1), (2, 1), (2, 2), (3, 2)]


def fig_s7(stage):
    k = 42
    ox, oy = 25, 20

    def P(n):
        x, y = NETL[n]
        return (ox + x * k, oy + y * k)
    s = ''
    for (cx, cy) in NETC:
        fill = '#fff'
        if stage >= 1 and (cx, cy) in ((1, 0),):
            fill = '#fff59d'
        s += '<rect x="%d" y="%d" width="%d" height="%d" fill="%s" stroke="#000" stroke-width="1.4"/>' % (ox + cx * k, oy + cy * k, k, k, fill)
    if stage >= 1:
        s += line(P('A'), P('B'), RED, 3.2)
        s += line(P('K'), P('N'), RED, 3.2, '6,3') + L(cen(P('K'), P('N')), 'AB と重なる', 46, 0, 11, RED, 'bold')
        s += line(P('L'), P('M'), BLU, 3.2) + line(P('J'), P('M'), GRN, 3.2) + line(P('C'), P('G'), ORG, 3.2)
    off = {'A': (-8, -8), 'B': (8, -8), 'C': (-10, -6), 'D': (-8, -8), 'E': (8, -8), 'F': (10, -6), 'G': (-10, 10), 'H': (-8, 12), 'I': (-8, 12), 'J': (8, -6), 'K': (10, -6), 'L': (-8, 12), 'M': (0, 14), 'N': (10, 12)}
    for n in NETL:
        s += L(P(n), n, off[n][0], off[n][1], 13)
    return svg(300, 200, s)


def fig_s7cube():
    k = 80
    o = (40, 170)
    dx, dy = (40, -30)

    def V(X, Y, Z):
        return (o[0] + X * k + Y * dx, o[1] - Z * k + Y * dy)
    pos = {'A': (0, 0, 1), 'B': (1, 0, 1), 'E': (1, 0, 0), 'D': (0, 0, 0), 'G': (0, 1, 1), 'J': (1, 1, 1), 'I': (1, 1, 0), 'H': (0, 1, 0)}
    edges = [('A', 'B'), ('B', 'E'), ('E', 'D'), ('D', 'A'), ('G', 'J'), ('J', 'I'), ('I', 'H'), ('H', 'G'), ('A', 'G'), ('B', 'J'), ('E', 'I'), ('D', 'H')]
    hidden = {('I', 'H'), ('H', 'G'), ('D', 'H')}
    sty = {('A', 'B'): (RED, 3.4), ('H', 'G'): (BLU, 3.4), ('G', 'J'): (GRN, 3.4), ('A', 'G'): (ORG, 3.4)}
    s = ''
    for a, b in edges:
        col, w = sty.get((a, b), ('#000', 1.5))
        s += line(V(*pos[a]), V(*pos[b]), col, w, '6,4' if (a, b) in hidden else None)
    names = {'A': ('A（C・N）', -30, -8), 'B': ('B（F・K）', 4, -10), 'E': ('E', 10, 14), 'D': ('D', -10, 14), 'G': ('G（M）', -6, -10),
             'J': ('J', 10, -6), 'I': ('I', 12, 4), 'H': ('H（L）', -26, 4)}
    for n, (lab, ox, oy) in names.items():
        s += L(V(*pos[n]), lab, ox, oy, 12, '#000', 'bold')
    s += L(cen(V(*pos['A']), V(*pos['B'])), 'AB', 0, 16, 12, RED, 'bold') + L(cen(V(*pos['H']), V(*pos['G'])), 'LM', 18, 4, 12, BLU, 'bold')
    s += L(cen(V(*pos['G']), V(*pos['J'])), 'JM', 0, -8, 12, GRN, 'bold') + L(cen(V(*pos['A']), V(*pos['G'])), 'CG', -14, -4, 12, ORG, 'bold')
    return svg(240, 200, s)


def s7(no='⑺'):
    h = head('空間図形', U1 + no, '展開図を組み立てて、ねじれの位置')
    h += mondai('右の図は立方体の展開図です。これを組み立てて立方体をつくったとき，辺ABとねじれの位置になる辺を，次のア〜エの中から1つ選び，その記号を書きなさい。（4点）<br>ア　辺CG　　イ　辺JM　　ウ　辺LM　　エ　辺KN', fig_s7(0), 56) + answer('ウ')
    h += koushiki('ねじれの位置', '<p>空間で、<b>平行でなく、交わらない</b> 2 本の直線（辺）。同じ平面の上にない。</p>')
    h += kata(['組み立てると重なる点を見つける（となりの辺どうしがくっつく）', 'ア〜エの辺が、組み立てたあと どこにくるかを考える', 'AB と「交わる」「平行」をのぞく'])
    st1 = step(1, '重なる点をさがす', '<p>組み立てると、D や E のまわりで辺どうしがくっつく（DC と DA、EF と EB …）。</p>'
               '<p>順に追うと、重なる点は <b>C＝A、F＝B、K＝B、N＝A、L＝H、M＝G</b>。</p>', fig_s7(1), 56)
    tb = ('<table class="grid" style="font-size:11.5pt"><tr><th></th><th>組み立てたあと</th><th>AB と</th></tr>'
          '<tr><td>ア 辺CG</td><td>C＝A なので、A を通る辺</td><td>交わる</td></tr>'
          '<tr><td>イ 辺JM</td><td>M＝G。JG は AB と同じ向きの、向かいの辺</td><td>平行</td></tr>'
          '<tr><td class="y">ウ 辺LM</td><td class="y">L＝H、M＝G。HG は AB と平行でも交わってもいない</td><td class="y"><b class="r">ねじれ</b></td></tr>'
          '<tr><td>エ 辺KN</td><td>K＝B、N＝A なので AB そのもの</td><td>重なる</td></tr></table>')
    st2 = step(2, '見取図で確かめる', tb, fig_s7cube(), 52)
    return problem([h, st1, st2 + miss(['× エ（はなれて見える）→ ○ 組み立てると KN は AB と重なる', '× イ → ○ JM は AB と平行。平行はねじれではない'])])


def s8(no='⑻'):
    h = head('1次方程式', U1 + no, '割合の文章題')
    h += mondai('ある高校の昨年度の全校生徒数は500人でした。今年度は昨年度と比べて，市内在住の生徒数が20％減り，市外在住の生徒数が30％増えましたが，全校生徒数は昨年度と同じ人数でした。今年度の市内在住の生徒数を求めなさい。（5点）') + answer('240 人')
    h += kata(['昨年度の市内を x 人とおく（市外は 500−x 人）', '20％減る → 0.8 倍、30％増える → 1.3 倍', '今年度の合計も 500 人 → 方程式'])
    tb = ('<table class="grid" style="font-size:12pt;text-align:center"><tr><th></th><th>市内</th><th>市外</th><th>合計</th></tr>'
          '<tr><td>昨年度</td><td>x</td><td>500−x</td><td>500</td></tr>'
          '<tr><td>今年度</td><td class="y">0.8x</td><td class="y">1.3(500−x)</td><td>500</td></tr></table>')
    st1 = step(1, '表にまとめて式をつくる', tb + calc([(r'0.8x+1.3(500-x)=500', '今年度の合計')]))
    st2 = step(2, '解く', calc([
        (r'8x+13(500-x)=5000', '両辺を 10 倍して小数をなくす'),
        (r'8x+6500-13x=5000', ''),
        (r'-5x=-1500', ''),
        (r'x=300', '昨年度の市内'),
        (r'300\times0.8=240', '今年度の市内（聞かれているのはこちら）'),
    ]))
    return problem([h, st1, st2 + miss(['× 300 人と答える → ○ 300 は「昨年度」。今年度は 0.8 倍の 240 人', '× 20％減を 0.2 倍にする → ○ 100−20＝80％→ 0.8 倍'])])


def ball(p, nm, size=14):
    col = RED if nm[0] == 'R' else '#555'
    sym = '●' if nm[0] == 'R' else '○'
    return text(p, '<tspan fill="%s">%s</tspan><tspan fill="#111">%s</tspan>' % (col, sym, nm[1:]), size, col, 'middle', 'bold')


def tree_ball():
    balls = ['R1', 'R2', 'R3', 'W1', 'W2']
    rh = 19
    s = ''
    cols = [balls[:3], balls[3:]]
    H = 0
    for ci, cg in enumerate(cols):
        x0 = 10 + ci * 160
        y = 16
        for a in cg:
            ys = [y + k * rh for k in range(5)]
            ry = (ys[0] + ys[-1]) / 2
            s += ball((x0 + 16, ry + 5), a, 15)
            for b, yy in zip(balls, ys):
                s += line((x0 + 32, ry), (x0 + 72, yy), '#888', 1.1)
                s += ball((x0 + 90, yy + 5), b, 14)
                ok = a[0] == b[0]
                s += text((x0 + 128, yy + 5), '○' if ok else '×', 14, RED if ok else '#999', 'middle', 'bold')
            y = ys[-1] + rh * 1.6
            H = max(H, y)
    return svg(330, int(H), s, maxw=440)


def s9(no='⑼'):
    h = head('確率', U1 + no, '取り出してもどす（2 回とも同じ色）')
    h += mondai('赤玉3個と白玉2個が入っている袋があります。この袋から玉を1個取り出して色を確認して，それを袋に戻してから，もう一度玉を1個取り出して色を確認します。このとき，2回とも同じ色の玉が出る確率を求めなさい。ただし，袋の中は見えないものとし，どの玉が出ることも同様に確からしいものとします。（5点）') + answer(m(r'\dfrac{13}{25}'))
    h += kata(['同じ色の玉も番号で区別する（●1 ●2 ●3 ○1 ○2）', 'もどすので、2 回目も 5 個から選ぶ（同じ玉をもう一度引くこともある）', '樹形図を全部かいて、同じ色（○）を数える'])
    st1 = step(1, '玉に名前をつける', '<p style="font-size:14pt"><b><span style="color:#c00000">●</span>1　<span style="color:#c00000">●</span>2　<span style="color:#c00000">●</span>3</b>（赤）　<b>○1　○2</b>（白）</p>')
    st2 = step(2, '樹形図を全部かく（○＝同じ色）', '<p>1 回目（左）→ 2 回目（右）。もどすので、右はいつも 5 個全部。</p>' + tree_ball())
    st3 = step(3, '数えて確率を出す', calc([
        (r'\text{全部}=5\times5=25\ \text{通り}', ''),
        (r'\text{赤・赤}=3\times3=9,\quad\text{白・白}=2\times2=4', ''),
        (r'\dfrac{9+4}{25}=\dfrac{13}{25}', ''),
    ]))
    return problem([h, st1, st2, st3 + miss(['× もどさないとして 20 通りで数える → ○ 袋にもどすので 25 通り', '× 赤・赤だけ数える → ○ 白・白も「同じ色」'])], nocol=True)


def s10(no='⑽'):
    h = head('平面図形', U1 + no, 'ひも＝直線部分＋弧の部分（7 本）')
    h += mondai('Aさんは，同じ大きさの7本の筒を図1のように並べてひもで束ねようとしましたが，ひもの長さが足りませんでした。そこで，図2のように並べかえたところ，ひもで束ねることができました。筒を並べてその周りにひもを巻いたものを上からみた様子を，下のア，イのように模式的に表しました。<br>円の半径を r cm，円周率を π とするとき，アとイのひもの長さの差を，途中の説明も書いて求めなさい。ただし，必要なひもの長さは1周だけ巻いたときの最も短い長さとし，ひもの太さや結び目については考えないものとします。（6点）'
                + '<div style="display:flex;gap:8mm;align-items:center"><div style="width:48mm"><b>ア</b>%s</div><div style="width:36mm"><b>イ</b>%s</div></div>' % (Z.ropefig('c'), Z.ropefig('d'))) + answer('2r cm')
    h += kata(['ひもを「まっすぐな部分（青）」と「円にそった部分（赤）」に分ける', 'まっすぐな部分＝となりあう円の中心の間（半径 2 つ分＝2r）がいくつ分か', '弧はどちらも合わせて円 1 つ分（2πr）'])
    st1 = step(1, 'ア', '<p>下の辺は中心 4 つ → 2r が 3 つ分、上の辺は 2r が 2 つ分、ななめの辺は 2r が 1 つずつ。</p>' + calc([
        (r'\text{直線}=6r+4r+2r+2r=14r', ''),
        (r'\text{弧}=120^\circ+60^\circ+60^\circ+120^\circ=360^\circ\Rightarrow2\pi r', '合わせて円 1 つ分'),
        (r'\text{ア}=14r+2\pi r', ''),
    ]), Z.ropefig('c', 2), 58)
    st2 = step(2, 'イ', '<p>6 本の直線は、どれもとなりの中心の間 2r。</p>' + calc([
        (r'\text{直線}=2r\times6=12r', ''),
        (r'\text{弧}=60^\circ\times6=360^\circ\Rightarrow2\pi r', '正六角形の外側'),
        (r'\text{イ}=12r+2\pi r', ''),
    ]), Z.ropefig('d', 2), 46)
    st3 = step(3, '差', calc([(r'(14r+2\pi r)-(12r+2\pi r)=2r', '弧の部分は同じなので、直線の差')]))
    an = toan(['ひもの長さは、まっすぐな部分と、円にそった部分（弧）の和である。', '弧の部分は、ア・イどちらも中心角の和が 360° なので 2πr（cm）で等しい。',
               'まっすぐな部分は、アが 6r＋4r＋2r＋2r＝14r（cm）、イが 2r×6＝12r（cm）。', 'よって、差は 14r−12r＝2r（cm）'])
    return problem([h, st1, st2, st3 + an + miss(['× 弧を円 7 つ分などにする → ○ 弧を全部合わせると円 1 つ分', '× 直線を r の何倍かで数えまちがえる → ○ 中心と中心の間は 2r'])])


# ---------- 2⑴ 2 直線から等しい距離＋2 点から等しい距離 ----------
WO = (40, 190)
WL2 = (420, 190)
WA, WB = (195, 115), (280, 73)


def fig_s21(stage):
    O, A, B = WO, WA, WB
    um = ((B[0] - O[0]) / math.dist(O, B), (B[1] - O[1]) / math.dist(O, B))
    mend = (O[0] + um[0] * 380, O[1] + um[1] * 380)
    s = line((10, 190), WL2) + line((O[0] - um[0] * 30, O[1] - um[1] * 30), mend)
    s += L((10, 190), 'ℓ', -6, 4, 14) + L((O[0] - um[0] * 30, O[1] - um[1] * 30), 'm', -8, 6, 14)
    r1 = 70
    p1 = (O[0] + r1, O[1])
    p2 = (O[0] + um[0] * r1, O[1] + um[1] * r1)
    r2 = 60
    X = circ_inter(p1, r2, p2, r2)
    X = X[0] if X[0][0] > X[1][0] else X[1]
    if stage >= 1:
        s += arcpath(O, r1, -2, 30, BLU, 1.8) + dot(p1, 3, BLU) + dot(p2, 3, BLU)
        s += arc_around(p1, r2, X, 14, BLU) + arc_around(p2, r2, X, 14, BLU) + dot(X, 3, BLU)
        s += line(O, lerp(O, X, 4.2), BLU, 1.8)
    rr = 75
    Y1, Y2 = circ_inter(A, rr, B, rr)
    bis_end = lerp(O, X, 4.2)
    if stage >= 2:
        s += arc_around(A, rr, Y1, 16, ORG) + arc_around(A, rr, Y2, 16, ORG) + arc_around(B, rr, Y1, 16, ORG) + arc_around(B, rr, Y2, 16, ORG)
        s += line(lerp(Y1, Y2, -0.2), lerp(Y1, Y2, 1.2), ORG, 1.8)
    if stage >= 3:
        P = inter(O, X, Y1, Y2)
        s += dot(P, 5, RED) + L(P, 'P', 14, 10, 16, RED, 'bold')
    s += dot(A, 4) + dot(B, 4) + L(A, 'A', -8, -10) + L(B, 'B', -8, -10)
    return svg(430, 215, s)


def s21(no='⑴'):
    h = head('作図', '大問2' + no, '角の二等分線と垂直二等分線の交点')
    h += mondai('下の図のように，直線ℓと直線ℓ上にない2点A，Bがあり，この2点を通る直線をmとします。直線ℓと直線mからの距離が等しくなる点のうち，2点A，Bから等しい距離にある点をPとするとき，点Pをコンパスと定規を使って作図しなさい。ただし，作図するためにかいた線は，消さないでおきなさい。（5点）', fig_s21(0), 70) + answer('ℓ と m がつくる角の二等分線と、線分 AB の垂直二等分線の交点')
    h += kata(['2 直線 ℓ、m から等しい距離 → ℓ と m がつくる<b>角の二等分線</b>の上', '2 点 A、B から等しい距離 → 線分 AB の<b>垂直二等分線</b>の上', '2 本の交点が P'])
    st1 = step(1, 'ℓ と m の角の二等分線（青）', '<p>ℓ と m の交点を中心に弧をかき、ℓ・m との交点から同じ半径の弧をかいて交わらせる。その点と ℓ・m の交点を結ぶ。</p>' + bigfig(fig_s21(1), 105))
    st2 = step(2, 'AB の垂直二等分線（オレンジ）', '<p>A、B を中心に同じ半径の弧をかき、2 つの交点を結ぶ。</p>' + bigfig(fig_s21(2), 105))
    st3 = step(3, '2 本の交点が P', bigfig(fig_s21(3), 105))
    return problem([h, st1, st2, st3 + miss(['× ℓ と m の角の二等分線だけ、または垂直二等分線だけ → ○ 条件は 2 つ。2 本の交点', '× AB の中点を P とする → ○ 中点は ℓ と m から等しい距離ではない'])], nocol=True)


# ---------- 2⑵ 回転体の体積 ----------
def fig_s22(stage):
    s, P = plane(95, 150, 22, (-4, 7.5), (-4.8, 5.6))
    s += curve(P, lambda x: x * x / 2, -3.3, 3.3, 0.03)
    A, B, C, O, Hh = P(-3, 4.5), P(2, 2), P(6, 0), P(0, 0), P(-3, 0)
    s += line(P(-4, 5), P(7, -0.5))
    if stage >= 1:
        s += poly([A, O, C], YEL, '#000', 1.6, 0.7)
    if stage >= 2:
        A2 = P(-3, -4.5)
        s += poly([A2, O, C], '#fff59d', '#999', 1.2, 0.35)
        s += '<ellipse cx="%.1f" cy="%.1f" rx="10" ry="%.1f" fill="none" stroke="%s" stroke-width="1.6"/>' % (Hh[0], Hh[1], 4.5 * 22, RED)
        s += line(A, A2, RED, 1.4, '4,3') + line(A2, C, '#555', 1.2) + line(A2, O, '#555', 1.2)
        s += L(Hh, 'H', -10, 14, 12) + dim(Hh, C, 'HC＝9', 30, BLU, 11, side=-1)
        s += dim(Hh, O, 'HO＝3', 14, ORG, 11, side=-1)
    s += L(A, 'A(−3, 9/2)' if stage else 'A', -18, -8, 11, '#000', 'bold') + L(B, 'B', 8, -6, 12) + L(C, 'C(6, 0)' if stage else 'C', 6, -10, 11, '#000', 'bold')
    return svg(280, 270, s)


def s22(no='⑵'):
    h = head('空間図形', '大問2' + no, '回転体の体積＝大きい円錐−小さい円錐')
    h += mondai(r'右の図で，曲線は関数 \(y=\dfrac{1}{2}x^2\) のグラフです。曲線上に \(x\) 座標が −3，2 である 2 点 A，B をとり，この 2 点を通る直線 ℓ をひきます。直線 ℓ と \(x\) 軸との交点を C とするとき，△AOC を \(x\) 軸を軸として 1 回転させてできる立体の体積を求めなさい。ただし，円周率は π とし，座標軸の単位の長さを 1cm とします。（6点）', fig_s22(0), 52) + answer(m(r'\dfrac{81}{2}\pi') + ' cm³')
    h += kata(['A、B の座標 → 直線 ℓ の式 → C の座標', 'A から x 軸に垂線 AH をひく。△AHC を回すと大きい円錐、△AHO を回すと小さい円錐', '体積＝大きい円錐−小さい円錐'])
    st1 = step(1, '座標を求める', calc([
        (r'A:\ y=\dfrac{1}{2}\times(-3)^2=\dfrac{9}{2},\quad B:\ y=\dfrac{1}{2}\times2^2=2', ''),
        (r'\text{傾き}=\dfrac{2-\frac{9}{2}}{2-(-3)}=\dfrac{-\frac{5}{2}}{5}=-\dfrac{1}{2}', ''),
        (r'2=-\dfrac{1}{2}\times2+b\ \Rightarrow\ b=3', 'B を代入'),
        (r'0=-\dfrac{1}{2}x+3\ \Rightarrow\ x=6', 'C(6, 0)'),
    ]), fig_s22(1), 52)
    st2 = step(2, '2 つの円錐に分ける', '<p>底面の半径はどちらも AH＝\\(\\dfrac{9}{2}\\)。高さは HC＝3＋6＝9 と HO＝3。</p>' + calc([
        (r'\dfrac{1}{3}\times\pi\times\left(\dfrac{9}{2}\right)^2\times9-\dfrac{1}{3}\times\pi\times\left(\dfrac{9}{2}\right)^2\times3', '大きい円錐 − 小さい円錐'),
        (r'=\dfrac{1}{3}\times\pi\times\dfrac{81}{4}\times(9-3)', '同じところでまとめる'),
        (r'=\dfrac{1}{3}\times\dfrac{81}{4}\times6\times\pi=\dfrac{81}{2}\pi', ''),
    ]), fig_s22(2), 52)
    return problem([h, st1, st2 + miss(['× △AOC をそのまま 1 つの円錐とする → ○ O の側がへこむので、小さい円錐をひく', '× 高さを 6（OC）にする → ○ 大きい円錐の高さは H から C までの 9'])])


def s31(no='⑴'):
    h = head('式の利用', '大問3' + no, '文字式で証明する（4 の倍数）')
    h += mondai('次の表は，式 3x＋5 について，x に 1 から順に自然数を代入したときの 3x＋5 の値を表したものです。' + D.TB3 + '「3x＋5 の x に，4 で割ると 1 余る自然数を代入すると，3x＋5 の値は 4 の倍数になる。」と予想しました。この予想が正しいことを証明しなさい。その際，「n を 0 以上の整数とすると，」に続けて書きなさい。（6点）') + answer('下の「証明」')
    h += kata(['4 でわると 1 余る数＝4n＋1', 'x に 4n＋1 を代入して整理', '4×（整数）の形 → 4 の倍数'])
    st1 = step(1, '代入して 4×（ ）の形にする', calc([
        (r'3(4n+1)+5', 'x に 4n＋1 を入れる'),
        (r'=12n+3+5=12n+8', ''),
        (r'=4(3n+2)', '4 でくくる'),
    ]))
    st2 = step(2, '証明を書く', D.proof4n1())
    return problem([h, st1, st2 + miss(['× 具体的な数（x＝1, 5, 9…）で確かめるだけ → ○ 文字 n を使って、どんな数でも成り立つことを示す'])])


def s32(no='⑵'):
    h = head('式の利用', '大問3' + no, '余りに注目して予想をつくる')
    h += mondai('この発表を聞いて，BさんとCさんはそれぞれ次のような予想をしました。【Bさんの予想】【Cさんの予想】の内容が正しいとき，　ア　〜　ウ　にあてはまる1けたの自然数をそれぞれ書きなさい。（6点）<br>'
                '【Bさんの予想】3x＋5 の x に，　ア　で割ると　イ　余る自然数を代入すると，3x＋5 の値は 7 の倍数になる。<br>'
                '【Cさんの予想】3x＋5 の x に自然数を代入したときの値を，3 で割ると余りは 2 になり，(3x＋5)² の x に自然数を代入したときの値を，3 で割ると余りは　ウ　になる。') + answer('ア 7，イ 3，ウ 1')
    tb = ('<table class="grid" style="font-size:11pt;text-align:center"><tr><th>x</th>' + ''.join('<td>%d</td>' % i for i in range(1, 12)) + '</tr>'
          '<tr><th>3x＋5</th>' + ''.join('<td%s>%d</td>' % (' class="y"' if (3 * i + 5) % 7 == 0 else '', 3 * i + 5) for i in range(1, 12)) + '</tr></table>')
    st1 = step(1, 'B さん：7 の倍数になる x をさがす', tb + '<p>7 の倍数（14, 35）になるのは x＝3, 10 … → 7 ずつ増える → <b class="r">7 で割ると 3 余る数</b>。</p>' + calc([
        (r'x=7n+3:\ 3(7n+3)+5=21n+14=7(3n+2)', 'たしかに 7 の倍数'),
    ]))
    st2 = step(2, 'C さん：(3x＋5)² を 3 で割った余り', calc([
        (r'3x+5=3(x+1)+2=3k+2', '3 で割ると 2 余る（k＝x＋1）'),
        (r'(3k+2)^2=(3k+2)(3k+2)', ''),
        (r'=9k^2+6k+6k+4', '4回かける'),
        (r'=9k^2+12k+3+1=3(3k^2+4k+1)+1', '4＝3＋1 と分ける'),
    ]) + '<p>→ 3 で割ると <b class="r">1</b> 余る（たしかめ：x＝1 → 8²＝64＝3×21＋1）</p>')
    return problem([h, st1, st2 + miss(['× ウ＝4（2²＝4）→ ○ 余りは 3 より小さい。4 は 3 でもう 1 回われて 1', '× イ＝0 など → ○ 表で 7 の倍数になる x（3, 10）を見つける'])])


def s42(no='⑵'):
    h = head('証明', '大問4' + no, '三角形の相似（2 組の角）')
    h += mondai('右の図2のように，∠BAC の二等分線と辺 BC との交点を F，線分 AF と線分 EC，DC との交点をそれぞれ G，H とします。このとき，△ADH と △ACF が相似であることを証明しなさい。（6点）', D.fig4(0, True, True), 54) + answer('下の「証明」')
    h += kata(['AF は ∠BAC の二等分線 → ∠DAH＝∠CAF', '⑴ の △ABC∽△ACD から ∠ACB＝∠ADC（対応する角）', '2 組の角がそれぞれ等しい'])
    st1 = step(1, '2 つの三角形を見つける', '<p>△ADH（黄）と △ACF（青）。</p>', D.fig4('adh', True, True), 56)
    pf = ('<div class="pf">△ADH と △ACF において<br>'
          'AF は ∠BAC の二等分線だから　∠DAH＝∠CAF　…<span class="no">①</span><br>'
          '△ABC∽△ACD より，対応する角は等しいから　∠ACB＝∠ADC<br>'
          'よって　∠ADH＝∠ACF　…<span class="no">②</span><br>'
          '①，②より<span class="rs">（2 組の角がそれぞれ等しい）</span><br>'
          '△ADH∽△ACF</div>')
    st2 = step(2, '証明のテンプレに入れる', '<p class="g">∠ACB（＝∠ACF）と ∠ADC（＝∠ADH）は、△ABC と △ACD で対応する角（C と D が対応）。</p>' + pf)
    return problem([h, st1, st2 + miss(['× ∠ADH＝∠ACF を「仮定から」と書く → ○ 相似な三角形の対応する角から出す（理由を書く）'])])


# ---------- 大問5 台形と動点 ----------
TK = 34
TA_, TB_, TC_, TD_ = (40, 175), (40 + 5 * TK, 175), (40 + 2 * TK, 175 - 4 * TK), (40, 175 - 4 * TK)


def qpos(x):
    if x <= 4:
        return (TA_[0], TA_[1] - x * TK)
    if x <= 6:
        return (TD_[0] + (x - 4) * TK, TD_[1])
    t = (x - 6) / 5
    return lerp(TC_, TB_, t)


def ppos(x):
    return (TA_[0] + min(x, 5) * TK, TA_[1])


def fig5(x=None, tri='apq', sub='', note=''):
    A, B, C, Dd = TA_, TB_, TC_, TD_
    s = ''
    if x is not None:
        P, Q = ppos(x), qpos(x)
        if 'apq' in tri:
            s += poly([A, P, Q], YEL, ORG, 1.8, 0.8)
        if 'aqc' in tri:
            s += poly([A, Q, C], '#bbdefb', BLU, 1.6, 0.6)
        if 'abc' in tri:
            s += poly([A, B, C], '#c8e6c9', 'none', 0, 0.4)
    s += poly([A, B, C, Dd]) + rightmark(A, B, Dd, 9) + rightmark(Dd, A, C, 9)
    s += dim(A, Dd, '4', 14, '#555', 12, side=-1) + dim(Dd, C, '2', 12, '#555', 12) + dim(A, B, '5', 14, '#555', 12, side=-1) + dim(C, B, '5', 14, '#555', 12, away=A)
    if x is not None:
        P, Q = ppos(x), qpos(x)
        s += dot(P, 4.5, RED) + dot(Q, 4.5, RED) + L(P, 'P', 0, 16, 13, RED, 'bold') + L(Q, 'Q', 12 if x > 4 else -12, -6 if 4 < x <= 6 else 2, 13, RED, 'bold')
    s += L(A, 'A', -10, 12) + L(B, 'B', 10, 12) + L(C, 'C', 8, -8) + L(Dd, 'D', -10, -6)
    if note:
        s += text((130, 200), note, 12, RED, 'middle', 'bold')
    return svg(260, 210, s)


def s51(no='⑴'):
    h = head('関数', '大問5' + no, '動点：Q が AD 上のとき')
    h += mondai('右の図のような，AB＝BC＝5cm，CD＝2cm，DA＝4cm，∠A＝∠D＝90°の台形ABCDがあります。点Pは点Aを出発して，辺AB上を毎秒1cmの速さで動き，点Bに到着すると止まります。また，点Qは点Aを出発して，辺AD，DC，CB上を順に毎秒1cmの速さで動き，点Bに到着すると止まります。2点P，Qが点Aを同時に出発してから x 秒後の△APQの面積を y cm² とするとき，点Qが点Dに到着するまでの x と y の関係を式で表しなさい。また，そのときの x の変域を求めなさい。（5点）', fig5(), 50) + answer(m(r'y=\dfrac{1}{2}x^2') + '，' + m(r'0\leqq x\leqq4'))
    h += kata(['x 秒後、AP＝x、AQ＝x（どちらも毎秒 1cm）', '△APQ は直角三角形（∠A＝90°）→ AP×AQ÷2', 'Q が D に着くのは AD＝4 → 4 秒後'])
    st1 = step(1, '式を立てる', calc([
        (r'y=\dfrac{1}{2}\times x\times x=\dfrac{1}{2}x^2', 'AP が底辺、AQ が高さ'),
        (r'0\leqq x\leqq4', 'AD＝4cm を毎秒 1cm → 4 秒'),
    ]), fig5(2.5), 52)
    return problem([h, st1 + miss(['× y＝x² → ○ 三角形なので ÷2', '× 変域を 0≦x≦5 → ○ 聞かれているのは Q が D に着くまで（4 秒）'])], pack=True)


def s52(no='⑵'):
    h = head('関数', '大問5' + no, '場合分け：Q がどの辺にいるか')
    h += mondai('△APQ と △AQC の面積比が 3：1 になるときの x の値をすべて求めなさい。（6点）', fig5(), 44) + answer(m(r'x=\dfrac{9}{2},\ \dfrac{29}{4}'))
    h += kata(['Q の場所で 3 つに分ける：AD 上（0〜4 秒）、DC 上（4〜6 秒）、CB 上（6〜11 秒）', 'それぞれ △APQ と △AQC を x の式で表す', '△APQ＝3×△AQC を解き、変域に入るか確かめる'])
    st1 = step(1, 'Q が AD 上（0＜x≦4）', calc([
        (r'\triangle APQ=\dfrac{1}{2}x^2,\quad\triangle AQC=\dfrac{1}{2}\times x\times2=x', '△AQC は底辺 AQ、高さ DC＝2'),
        (r'\dfrac{1}{2}x^2=3x\ \Rightarrow\ x=6', '0＜x≦4 に入らない → ×'),
    ]), fig5(3, 'apq aqc'), 36)
    st2 = step(2, 'Q が DC 上（4≦x≦6）', '<p>QC＝6−x。△AQC は底辺 QC、高さ AD＝4。P は x≦5 なら AP＝x。</p>' + calc([
        (r'\triangle APQ=\dfrac{1}{2}\times x\times4=2x', ''),
        (r'\triangle AQC=\dfrac{1}{2}\times(6-x)\times4=2(6-x)', ''),
        (r'2x=3\times2(6-x)', '△APQ＝3×△AQC'),
        (r'8x=36\ \Rightarrow\ x=\dfrac{9}{2}', '4≦x≦5 に入る → ○'),
    ]) + '<p>5≦x≦6 では P は B で止まり △APQ＝10。</p>' + calc([
        (r'10=6(6-x)\ \Rightarrow\ x=\dfrac{13}{3}', '5 より小さい → ×'),
    ]), fig5(4.5, 'apq aqc'), 36)
    st3 = step(3, 'Q が CB 上（6≦x≦11）', '<p>P は B で止まっている（AP＝5）。△ABC＝\\(\\dfrac{1}{2}\\)×5×4＝10 を、Q が CB を CQ：QB に分ける。</p>' + calc([
        (r'CQ=x-6,\ QB=11-x', 'CB＝5'),
        (r'\triangle AQC=10\times\dfrac{x-6}{5}=2(x-6)', '高さが同じ → 底辺の比'),
        (r'\triangle APQ=\triangle ABQ=10\times\dfrac{11-x}{5}=2(11-x)', ''),
        (r'2(11-x)=3\times2(x-6)', ''),
        (r'22-2x=6x-36\ \Rightarrow\ 8x=58\ \Rightarrow\ x=\dfrac{29}{4}', '6≦x≦11 に入る → ○'),
    ]), fig5(7.25, 'apq aqc'), 36)
    return problem([h, st1, st2, st3 + miss(['× 1 つの式だけで解く → ○ Q のいる辺ごとに式がかわる', '× 出た答えを変域で確かめない → ○ x＝6、\\(\\dfrac{13}{3}\\) は条件に合わない'])])


def s53(no='⑶'):
    h = head('関数', '大問5' + no, '台形の面積の半分（＝7cm²）')
    h += mondai('△APQ の面積が台形 ABCD の面積の半分になるときの x の値を，途中の説明も書いてすべて求めなさい。（6点）', fig5(), 44) + answer(m(r'x=\sqrt{14},\ \dfrac{15}{2}'))
    h += kata(['台形の面積＝(2＋5)×4÷2＝14 → 半分は 7', 'Q のいる辺ごとに △APQ を x の式で表す', '＝7 を解いて、変域に入るものだけ'])
    st1 = step(1, '台形の面積', calc([(r'\dfrac{1}{2}\times(2+5)\times4=14,\quad14\div2=7', '')]))
    st2 = step(2, 'Q が AD 上（0≦x≦4）', calc([
        (r'\dfrac{1}{2}x^2=7\ \Rightarrow\ x^2=14\ \Rightarrow\ x=\sqrt{14}', 'x＞0'),
        (r'\sqrt{9}<\sqrt{14}<\sqrt{16}\ \Rightarrow\ 3<\sqrt{14}<4', '0≦x≦4 に入る → ○'),
    ]), fig5(3.74, 'apq'), 36)
    st3 = step(3, 'Q が DC 上（4≦x≦6）', calc([
        (r'2x=7\ \Rightarrow\ x=\dfrac{7}{2}', '4≦x≦5 に入らない → ×'),
        (r'5\leqq x\leqq6\text{ では }\triangle APQ=10', '7 にならない → ×'),
    ]))
    st4 = step(4, 'Q が CB 上（6≦x≦11）', calc([
        (r'\triangle APQ=\triangle ABQ=2(11-x)=7', '⑵ と同じ'),
        (r'11-x=\dfrac{7}{2}\ \Rightarrow\ x=\dfrac{15}{2}', '6≦x≦11 に入る → ○'),
    ]), fig5(7.5, 'apq'), 36)
    an = toan(['台形 ABCD の面積は 14cm² なので、△APQ＝7 となる x を求める。',
               r'0≦x≦4 のとき \(\dfrac{1}{2}x^2=7\) より \(x=\sqrt{14}\)（3＜√14＜4 なので適する）',
               r'4≦x≦5 のとき 2x＝7 より \(x=\dfrac{7}{2}\)（適さない）。5≦x≦6 のとき △APQ＝10（適さない）',
               r'6≦x≦11 のとき 2(11−x)＝7 より \(x=\dfrac{15}{2}\)（適する）', r'よって \(x=\sqrt{14},\ \dfrac{15}{2}\)'])
    return problem([h, st1, st2, st3, st4 + an + miss(['× x＝±√14 → ○ 時間なので x＞0', '× √14 が 4 以下か確かめない → ○ 3²＝9、4²＝16 ではさんで確かめる'])])
