# -*- coding: utf-8 -*-
"""2021 学校選択 大問1 の類題（本番 ⑴〜⑽。⑷⑸⑹ は学力検査 ⑽⒀⒂ と同じ問題なので、類題も学力検査版と同じものを使う）"""
from common import *   # noqa
from figs23 import *   # noqa
from figs21 import rope  # noqa
from kit import L  # noqa
import math
import r21g1 as G

U = '大問1'
T = '2021 数学（学校選択）類題プリント　大問1'
SHARE = (('⑽', '⑷'), ('⒀', '⑸'), ('⒂', '⑹'))

# ---- 立方体の展開図（十字形）----
NETF = [(1, 0), (0, 1), (1, 1), (2, 1), (1, 2), (1, 3)]
NETV = {'A': (1, 0), 'B': (2, 0), 'C': (0, 1), 'D': (1, 1), 'E': (2, 1), 'F': (3, 1), 'G': (0, 2), 'H': (1, 2),
        'I': (2, 2), 'J': (3, 2), 'K': (1, 3), 'L': (2, 3), 'M': (1, 4), 'N': (2, 4)}
OFF = {'A': (-9, -6), 'B': (9, -6), 'C': (-9, -6), 'D': (-9, -6), 'E': (9, -6), 'F': (9, -6), 'G': (-9, 13), 'H': (-9, 13),
       'I': (9, 13), 'J': (9, 13), 'K': (-10, 5), 'L': (10, 5), 'M': (-9, 13), 'N': (9, 13)}


def fig_net(stage=0, k=40):
    ox, oy = 22, 16
    P = lambda n: (ox + NETV[n][0] * k, oy + NETV[n][1] * k)
    s = ''
    for (cx, cy) in NETF:
        fill = '#fff59d' if stage >= 1 and (cx, cy) == (1, 0) else '#fff'
        s += '<rect x="%d" y="%d" width="%d" height="%d" fill="%s" stroke="#000" stroke-width="1.4"/>' % (ox + cx * k, oy + cy * k, k, k, fill)
    if stage >= 1:
        s += line(P('A'), P('B'), RED, 3.2) + line(P('M'), P('N'), RED, 3.2, '6,3')
        s += line(P('K'), P('L'), GRN, 3.2) + line(P('G'), P('H'), BLU, 3.2) + line(P('F'), P('J'), ORG, 3.2)
    for n in NETV:
        s += L(P(n), n, OFF[n][0], OFF[n][1], 13, '#000', 'bold')
    return ns(svg(ox * 2 + 4 * k, oy * 2 + 4 * k + 6, s))


def fig_cube():
    k, o, dx, dy = 80, (40, 175), 40, -30
    V = lambda X, Y, Z: (o[0] + X * k + Y * dx, o[1] - Z * k + Y * dy)
    pos = {'T3': (0, 0, 1), 'T4': (1, 0, 1), 'P4': (1, 0, 0), 'P3': (0, 0, 0), 'T1': (0, 1, 1), 'T2': (1, 1, 1), 'P2': (1, 1, 0), 'P1': (0, 1, 0)}
    edges = [('T3', 'T4'), ('T4', 'P4'), ('P4', 'P3'), ('P3', 'T3'), ('T1', 'T2'), ('T2', 'P2'), ('P2', 'P1'), ('P1', 'T1'),
             ('T3', 'T1'), ('T4', 'T2'), ('P4', 'P2'), ('P3', 'P1')]
    hidden = {('P2', 'P1'), ('P1', 'T1'), ('P3', 'P1')}
    sty = {('T1', 'T2'): (RED, 3.4), ('T3', 'T4'): (GRN, 3.4), ('P3', 'T3'): (BLU, 3.4), ('T4', 'T2'): (ORG, 3.4)}
    s = ''
    for a, b in edges:
        col, w = sty.get((a, b), ('#000', 1.5))
        s += line(V(*pos[a]), V(*pos[b]), col, w, '6,4' if (a, b) in hidden else None)
    names = {'T1': ('A（C・M）', -30, -8), 'T2': ('B（F・N）', 30, -8), 'T3': ('G（K）', -22, 2), 'T4': ('J（L）', 22, 14),
             'P3': ('H', -10, 14), 'P4': ('I', 10, 14), 'P1': ('D', -12, 4), 'P2': ('E', 12, 4)}
    for n, (lab, ox_, oy_) in names.items():
        s += L(V(*pos[n]), lab, ox_, oy_, 12, '#000', 'bold')
    return ns(svg(250, 205, s))


# ---- ひも（6本）----
R3 = math.sqrt(3)


def rope_row6(stage=0):
    C = [(2 * i, 0) for i in range(6)]
    return rope(C, [C[0], C[5]], 1.0, stage, 13)


def rope_tri6(stage=0):
    C = [(0, 0), (2, 0), (4, 0), (1, R3), (3, R3), (2, 2 * R3)]
    return rope(C, [C[0], C[2], C[5]], 1.0, stage, 13)


def rope_pair(stage=0):
    return ('<div style="display:flex;gap:6mm;align-items:flex-end"><div style="width:62mm"><b>ア</b>%s</div><div style="width:32mm"><b>イ</b>%s</div></div>'
            % (rope_row6(stage), rope_tri6(stage)))


# ---- 確率の表（赤4・白2、もどす）----
BALLS = ['赤1', '赤2', '赤3', '赤4', '白1', '白2']


def ball_tbl(hl=True):
    sym = lambda b: ('<span style="color:%s">%s%s</span>' % (RED if b[0] == '赤' else '#555', '●' if b[0] == '赤' else '○', b[1]))
    h = '<table class="grid" style="font-size:10pt;text-align:center"><tr><th>1回目＼2回目</th>' + ''.join('<th>%s</th>' % sym(b) for b in BALLS) + '</tr>'
    for a in BALLS:
        h += '<tr><th>%s</th>' % sym(a)
        for b in BALLS:
            ok = a[0] == b[0]
            h += '<td%s>%s</td>' % (' class="y"' if ok and hl else '', '<b class="r">○</b>' if ok else '')
        h += '</tr>'
    return h + '</table>'


def gA(old, new):
    return (new,) + G.A[NO.index(old)][1:]


A = [
    ('⑴', '分数の式のひき算は通分してから', [
        (r'\(\dfrac{x+3y}{2}+\dfrac{x-y}{4}\) を計算しなさい。', 12),
        (r'\(2(a-b)-\dfrac{a+b}{3}\) を計算しなさい。', 12)]),
    ('⑵', '式の値：因数分解してから代入', [
        (r'\(x=\sqrt5+1\) のとき，\(x^2-2x\) の値を求めなさい。', 12),
        (r'\(x=3+\sqrt2,\ y=3-\sqrt2\) のとき，\(x+y\) と \(xy\) の値を求めなさい。', 12)]),
    ('⑶', '同じかたまりを X とおく', [
        (r'2次方程式 \((x+2)^2=9\) を解きなさい。', 12),
        (r'2次方程式 \((x-1)^2+2(x-1)=0\) を解きなさい。', 12)]),
    gA('⑽', '⑷'), gA('⒀', '⑸'), gA('⒂', '⑹'),
    ('⑺', '展開図 → 重なる点 → ねじれの位置', [
        ('立方体 ABCD−EFGH で，辺 AB とねじれの位置にある辺は何本ありますか。', 12),
        ('右の展開図を組み立てて立方体をつくったとき，点 A と重なる点をすべて答えなさい。', 8, fig_net(0, 22), 30)]),
    ('⑻', '割合：「〇％増える」は ×（1＋0.〇）', [
        ('400人の15％増しは何人ですか。', 10),
        ('x 人が 20％減ったときの人数を，x を使って表しなさい。', 10)]),
    ('⑼', 'もどして2回取り出す確率は表で', [
        ('赤玉1個と白玉2個が入った袋から，1個取り出して袋にもどし，もう一度1個取り出します。2回とも赤玉が出る確率を求めなさい。', 12),
        ('赤玉2個と白玉1個が入った袋から，同時に2個取り出します。2個とも赤玉である確率を求めなさい。', 12)]),
    ('⑽', 'ひも＝まっすぐな部分＋弧（合わせて円1つ分）', [
        ('半径 r cm の筒2本をとなりあわせてひもで1周巻きます。ひもの長さを r を使って表しなさい。', 12),
        ('半径 2cm の筒3本を，中心が正三角形になるように並べてひもで巻きます。ひもの長さを求めなさい。', 12)]),
]


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', '分母をそろえる → 分子に（ ）をつけて計算')]
    o.append(apair(ac('⑴-1', Q['⑴-1'], m(r'\dfrac{3x+5y}{4}'), calc([(r'=\dfrac{2(x+3y)+(x-y)}{4}', '分母を4に'), (r'=\dfrac{2x+6y+x-y}{4}', '')], 'sm')),
                   ac('⑴-2', Q['⑴-2'], m(r'\dfrac{5a-7b}{3}'), calc([(r'=\dfrac{6(a-b)}{3}-\dfrac{a+b}{3}', '2(a−b) は分母を 3 に'), (r'=\dfrac{6a-6b-a-b}{3}', '− は分子全部に')], 'sm'))))
    o.append(akh('⑵', 'そのまま入れない。x(x−2) や x＋y・xy の形にしてから'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], '4', calc([(r'x(x-2)=(\sqrt5+1)(\sqrt5-1)', ''), (r'=5-\sqrt5+\sqrt5-1=4', '4回かける')], 'sm')),
                   ac('⑵-2', Q['⑵-2'], 'x＋y＝6，xy＝7', calc([(r'(3+\sqrt2)+(3-\sqrt2)=6', ''), (r'(3+\sqrt2)(3-\sqrt2)=9-2=7', '')], 'sm'))))
    o.append(akh('⑶', 'かたまりを X → X を求める → x にもどす'))
    o.append(apair(ac('⑶-1', Q['⑶-1'], 'x＝1，−5', calc([(r'x+2=\pm3', ''), (r'x=1,\ -5', '')], 'sm')),
                   ac('⑶-2', Q['⑶-2'], 'x＝1，−1', calc([(r'X^2+2X=0\quad X(X+2)=0', 'X＝x−1'), (r'X=0,\ -2\ \to\ x=1,\ -1', '')], 'sm'))))
    ga = G.a_answers()

    def pick(no):
        i = [k for k, b in enumerate(ga) if ('%s-1' % no) in b][0]
        return ga[i - 1], ga[i]
    for old, new in SHARE:
        h_, p_ = pick(old)
        o += [h_.replace(old, new), p_.replace(old + '-', new + '-')]
    o.append(akh('⑺', 'ねじれ＝平行でなく，交わらない'))
    o.append(apair(ac('⑺-1', Q['⑺-1'], '4 本', '<p>CG，DH，EH，FG</p>'),
                   ac('⑺-2', Q['⑺-2'], '点 C，点 M', '<p>D で AD と CD がくっつく → C</p>')))
    o.append(akh('⑻', '15％増 → ×1.15，20％減 → ×0.8'))
    o.append(apair(ac('⑻-1', Q['⑻-1'], '460 人（400×1.15）', ''),
                   ac('⑻-2', Q['⑻-2'], '0.8x 人（x×0.8）', '')))
    o.append(akh('⑼', '玉に番号をつけて全部書き出す（もどす → 同じ玉も2回出る）'))
    o.append(apair(ac('⑼-1', Q['⑼-1'], m(r'\dfrac{1}{9}'), '<p>3×3＝9 通り中 1 通り</p>'),
                   ac('⑼-2', Q['⑼-2'], m(r'\dfrac{1}{3}'), '<p>組は3通り中1通り</p>')))
    o.append(akh('⑽', '弧の部分は，どんな並べ方でも合わせて円1つ分'))
    o.append(apair(ac('⑽-1', Q['⑽-1'], m(r'(4r+2\pi r)') + ' cm', calc([(r'\text{直線}\ 2r\times2=4r,\ \text{弧}\ 2\pi r', '')], 'sm')),
                   ac('⑽-2', Q['⑽-2'], m(r'(12+4\pi)') + ' cm', calc([(r'\text{直線}\ 4\times3=12,\ \text{弧}\ 4\pi', '')], 'sm'))))
    return o


def gB(old):
    return G.B[NO.index(old)]


B = [
    (r'\(\dfrac{6x-y}{3}-(2x-3y)\) を計算しなさい。（4点）', 18),
    (r'\(x=2+\sqrt3,\ y=2-\sqrt3\) のとき，\(x^2+y^2-4x-4y\) の値を求めなさい。（4点）', 22),
    (r'2次方程式 \((3x-1)^2-5(3x-1)=0\) を解きなさい。（4点）', 22),
    gB('⑽'), gB('⒀'), gB('⒂'),
    ('右の図は立方体の展開図です。これを組み立てて立方体をつくったとき，辺 AB とねじれの位置になる辺を，次のア〜エの中から1つ選び，その記号を書きなさい。（4点）<br>ア　辺KL　　イ　辺GH　　ウ　辺FJ　　エ　辺MN', 16, fig_net(0), 46),
    ('ある中学校の昨年度の全校生徒数は600人でした。今年度は昨年度と比べて，男子の生徒数が10％増え，女子の生徒数が5％減ったので，全校生徒数は15人増えました。今年度の男子の生徒数を求めなさい。（5点）', 30),
    ('赤玉4個と白玉2個が入っている袋があります。この袋から玉を1個取り出して色を確認して，それを袋にもどしてから，もう一度玉を1個取り出して色を確認します。このとき，2回とも同じ色の玉が出る確率を求めなさい。ただし，どの玉が出ることも同様に確からしいものとします。（5点）', 24),
    ('半径 r cm の同じ大きさの筒6本を，下のア，イのように並べ，それぞれ周りにひもを1周巻きます。アは6本を1列に，イは中心が正三角形の形になるように並べました。アとイのひもの長さの差を r を使って表しなさい。ただし，ひもの太さや結び目は考えないものとします。（5点）'
     + rope_pair(0), 18),
]


def b_answers():
    o = []

    def blk(no, ttl, ans, *parts, kt=None):
        b = B[NO.index(no)]
        return bk(U, no, ttl, b[0], ans, *parts, fig=b[2] if len(b) > 2 else '', fw=min(b[3] if len(b) > 3 else 55, 50), kt=kt)
    gb = G.b_answers()
    heads = [i for i, x in enumerate(gb) if 'class="hd"' in x]

    def shared(old, new):
        i = [k for k in heads if U + old in gb[k]][0]
        j = ([k for k in heads if k > i] + [len(gb)])[0]
        return [x.replace(U + old, U + new) for x in gb[i:j]]
    o += blk('⑴', ('式の計算', '分数の式のひき算（通分）'), m(r'\dfrac{8}{3}y'),
             step(1, '(2x−3y) を分母3の分数にする', calc([(r'=\dfrac{6x-y}{3}-\dfrac{3(2x-3y)}{3}', '整数の式は分母を 1 → 3 にそろえる')])),
             step(2, '分子をまとめる', calc([(r'=\dfrac{6x-y-3(2x-3y)}{3}', '（ ）をつける'), (r'=\dfrac{6x-y-6x+9y}{3}', '− は（ ）の中全部に'), (r'=\dfrac{8y}{3}', 'x は消える')])),
             miss(['× −3(2x−3y)＝−6x−9y → ○ −×− で ＋9y', '× 分母をはらって 8y → ○ 方程式ではないので分母はそのまま']))
    o += blk('⑵', ('式の値', 'x(x−4)＋y(y−4) にしてから代入'), m('-2'),
             step(1, '式を変形', calc([(r'x^2+y^2-4x-4y=x(x-4)+y(y-4)', 'x どうし，y どうしでくくる')])),
             step(2, 'x−4，y−4 を出す', calc([(r'x-4=-2+\sqrt3,\ y-4=-2-\sqrt3', '')])),
             step(3, '代入して計算', calc([(r'(2+\sqrt3)(-2+\sqrt3)=-4+2\sqrt3-2\sqrt3+3=-1', '4回かける'), (r'(2-\sqrt3)(-2-\sqrt3)=-4-2\sqrt3+2\sqrt3+3=-1', ''), (r'-1+(-1)=-2', '')])),
             miss(['× x² をそのまま計算して符号ミス → ○ くくってから代入すると √ が消えやすい']))
    o += blk('⑶', ('2次方程式', '同じかたまりを X とおく'), m(r'x=\dfrac{1}{3},\ 2'),
             step(1, '3x−1＝X とおく', calc([(r'X^2-5X=0', ''), (r'X(X-5)=0\quad X=0,\ 5', 'X でくくる')])),
             step(2, 'x にもどす', calc([(r'3x-1=0\ \to\ x=\dfrac{1}{3}', ''), (r'3x-1=5\ \to\ 3x=6\ \to\ x=2', '')])),
             miss(['× X＝0, 5 で終わる → ○ x にもどす', '× 両辺を X でわる → ○ X＝0 の解が消える']))
    for old, new in SHARE:
        o += shared(old, new)
    tb = ('<table class="grid" style="font-size:11pt"><tr><th></th><th>組み立てたあと</th><th>AB と</th></tr>'
          '<tr><td>ア 辺KL</td><td>K＝G，L＝J。GJ は AB の向かいの辺</td><td>平行</td></tr>'
          '<tr><td class="y">イ 辺GH</td><td class="y">G から下へのびる辺。AB と平行でも交わってもいない</td><td class="y"><b class="r">ねじれ</b></td></tr>'
          '<tr><td>ウ 辺FJ</td><td>F＝B なので，B を通る辺</td><td>交わる</td></tr>'
          '<tr><td>エ 辺MN</td><td>M＝A，N＝B なので AB そのもの</td><td>重なる</td></tr></table>')
    o += blk('⑺', ('空間図形', '展開図を組み立てて，ねじれの位置'), 'イ',
             step(1, '重なる点をさがす', '<p>D のまわりで AD と CD，E のまわりで BE と FE がくっつく → <b>C＝A，F＝B</b>。<br>H のまわりで HG と HK，I のまわりで IJ と IL がくっつく → <b>K＝G，L＝J</b>。いちばん上の面は奥にくる → <b>M＝A，N＝B</b>。</p>', fig_net(1), 46),
             step(2, '見取図で確かめる', tb, fig_cube(), 38),
             miss(['× エ（はなれて見える）→ ○ 組み立てると MN は AB と重なる', '× ア → ○ 平行はねじれではない']))
    pb = ('<table class="grid" style="font-size:11.5pt;text-align:center"><tr><th></th><th>男子</th><th>女子</th><th>合計</th></tr>'
          '<tr><td>昨年度</td><td>x</td><td>600−x</td><td>600</td></tr>'
          '<tr><td>ふえた人数</td><td>＋0.1x</td><td>−0.05(600−x)</td><td><b class="r">＋15</b></td></tr></table>')
    o += blk('⑻', ('1次方程式', '割合の文章題'), '330 人',
             step(1, '昨年度の男子を x 人とおいて表にする', pb),
             step(2, 'ふえた人数で式をつくって解く', calc([(r'0.1x-0.05(600-x)=15', ''), (r'10x-5(600-x)=1500', '両辺×100'), (r'10x-3000+5x=1500', ''), (r'15x=4500\quad x=300', '昨年度の男子')])),
             step(3, '今年度の男子', calc([(r'300\times1.1=330', '10％増')])),
             miss(['× x＝300 を答える → ○ 聞かれているのは「今年度」', '× 女子の減り方を −0.05x とする → ○ 女子は 600−x 人']))
    o += blk('⑼', ('確率', '取り出してもどす（2回とも同じ色）'), m(r'\dfrac{5}{9}'),
             step(1, '玉に番号をつけて表にする', ball_tbl() + '<p>全部で 6×6＝36 通り（もどすので同じ玉も2回出る）。</p>'),
             step(2, '○を数える', calc([(r'\text{赤赤}=4\times4=16,\ \text{白白}=2\times2=4', ''), (r'\dfrac{16+4}{36}=\dfrac{20}{36}=\dfrac{5}{9}', '')])),
             miss(['× もどさないと考えて 30 通り → ○ もどすので 36 通り', '× 赤赤だけ数える → ○ 白白も「同じ色」']))
    o += blk('⑽', ('平面図形', 'ひも＝直線部分＋弧の部分（6本）'), m('8r') + ' cm',
             step(1, '弧の部分はどちらも円1つ分', '<p>ひもが曲がる所の角を合わせると 360° → 弧の長さはア・イどちらも <b>2πr</b>（同じ）。</p>' + rope_pair(2)),
             step(2, 'まっすぐな部分を比べる', calc([(r'\text{ア}:\ 10r\times2=20r', '両はしの中心の間は 2r×5＝10r'), (r'\text{イ}:\ 4r\times3=12r', '正三角形の1辺は 2r×2＝4r'), (r'20r-12r=8r', '')])),
             miss(['× 弧を筒の数だけたす → ○ 外側の弧だけ。合わせて円1つ分', '× イの1辺を 6r → ○ 中心どうしは 2r ずつ。3本で 4r']))
    return o


def blocks():
    return page(T, '本番 大問1 ⑴〜⑽ と同じ型（⑷〜⑹ は学力検査と共通）', A, a_answers(), B, b_answers(), '大問1 全10問。時間のめやす 20分')
