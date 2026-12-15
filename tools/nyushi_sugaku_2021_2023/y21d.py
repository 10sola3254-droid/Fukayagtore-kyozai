# -*- coding: utf-8 -*-
"""2021 学力検査 大問2（作図・関数）、大問3（説明）、大問4（相似）。学校選択と共通のものは unit を変えて使う"""
import math
from kit2 import *
from y23z import plane, curve

YEL = '#fff59d'


# ---------- 2⑴ ℓ 上で A、B から等しい距離の点 ----------
ZA, ZB = (110, 75), (195, 32)
ZL = ((10, 140), (330, 140))


def fig_g21(stage):
    A, B = ZA, ZB
    s = line(*ZL) + L(ZL[0], 'ℓ', -8, 4, 14)
    r = 85
    X, Y = circ_inter(A, r, B, r)
    if stage >= 1:
        s += arc_around(A, r, X, 18, BLU) + arc_around(A, r, Y, 18, BLU)
    if stage >= 2:
        s += arc_around(B, r, X, 18, ORG) + arc_around(B, r, Y, 18, ORG) + dot(X, 3, '#555') + dot(Y, 3, '#555')
    if stage >= 3:
        P = inter(X, Y, *ZL)
        s += line(lerp(X, Y, -0.25), lerp(X, P, 1.15), GRN, 1.8)
        s += dot(P, 5, RED) + L(P, 'P', 12, 16, 16, RED, 'bold')
        if stage >= 4:
            s += line(A, P, RED, 1.4, '5,3') + line(B, P, RED, 1.4, '5,3') + tick(A, P, 1, RED) + tick(B, P, 1, RED)
    s += dot(A, 4) + dot(B, 4) + L(A, 'A', -10, -8) + L(B, 'B', 10, -8)
    return svg(340, 170, s)


def g21(no='⑴', unit='大問2'):
    h = head('作図', unit + no, '2 点から等しい距離 → 垂直二等分線')
    h += mondai('下の図のように，直線ℓと直線ℓ上にない2点A，Bがあります。直線ℓ上にあり，2点A，Bから等しい距離にある点Pを，コンパスと定規を使って作図しなさい。ただし，作図するためにかいた線は，消さないでおきなさい。（5点）', fig_g21(0), 64) + answer('線分 AB の垂直二等分線と ℓ の交点が P')
    h += kata(['「2 点 A、B から等しい距離にある点」は、線分 AB の<b>垂直二等分線</b>の上にある', 'その中で ℓ の上にある点 → 垂直二等分線と ℓ の交点'])
    st1 = step(1, 'A を中心に弧をかく', '<p>コンパスを AB の半分より大きく開き、A を中心に上下に弧（青）をかく。</p>' + bigfig(fig_g21(1), 100))
    st2 = step(2, '同じ半径で B を中心に弧をかく', '<p>コンパスの開きはそのまま。B を中心に弧（オレンジ）をかき、2 つの交点をつくる。</p>' + bigfig(fig_g21(2), 100))
    st3 = step(3, '2 つの交点を結び、ℓ との交点が P', '<p>2 つの交点を通る直線（緑）＝ AB の垂直二等分線。ℓ との交点が <b class="r">P</b>。PA＝PB になっている。</p>' + bigfig(fig_g21(4), 100))
    return problem([h, st1, st2, st3 + miss(['× AB の中点から ℓ に垂線をおろす → ○ AB に垂直な直線をひく（ℓ に垂直ではない）', '× 作図の線を消す → ○ 消さない'])], nocol=True)


# ---------- 2⑵ y＝2x² と △AOC ----------
def fig_g22(stage):
    s, P = plane(110, 195, 22, (-4.2, 7.5), (-0.8, 19.5), ky=9.2)
    s += curve(P, lambda x: 2 * x * x, -3.1, 3.05, 0.02)
    A, B, C, O = P(-3, 18), P(2, 8), P(6, 0), P(0, 0)
    s += line(P(-4, 20), P(7, -2))
    if stage >= 1:
        s += dot(A, 4, RED) + dot(B, 4, RED) + L(A, 'A(−3, 18)', -40, -2, 11, RED, 'bold') + L(B, 'B(2, 8)', 34, 2, 11, RED, 'bold')
    else:
        s += L(A, 'A', -12, -2) + L(B, 'B', 12, 2)
    if stage >= 2:
        s += dot(P(0, 12), 4, BLU) + L(P(0, 12), '12', 14, -4, 11, BLU, 'bold') + dot(C, 4, BLU) + L(C, 'C(6, 0)', 4, 16, 11, BLU, 'bold')
    else:
        s += L(C, 'C', 4, -10)
    if stage >= 3:
        s += poly([A, O, C], YEL, '#000', 1.6, 0.6) + line(A, P(-3, 0), RED, 1.4, '4,3')
        s += dim(O, C, '底辺 6', 16, BLU, 11, side=-1) + L(P(-3, 9), '高さ 18', -26, 0, 11, RED, 'bold')
    return svg(300, 215, s)


def g22(no='⑵', unit='大問2'):
    h = head(r'関数 \(y=ax^2\)', unit + no, '直線の式 → x 軸との交点 → 面積')
    h += mondai(r'右の図で，曲線は関数 \(y=2x^2\) のグラフです。曲線上に \(x\) 座標が −3，2 である 2 点 A，B をとり，この 2 点を通る直線 ℓ をひきます。直線 ℓ と \(x\) 軸との交点を C とするとき，△AOC の面積を求めなさい。ただし，座標軸の単位の長さを 1cm とします。（5点）', fig_g22(0), 54) + answer('54 cm²')
    h += kata(['A、B の y 座標を y＝2x² で出す', '直線 AB の式（傾き → 切片）', 'y＝0 を代入して C、底辺 OC × 高さ（A の y 座標）÷ 2'])
    st1 = step(1, 'A、B の座標', calc([
        (r'y=2\times(-3)^2=18', 'A(−3, 18)'),
        (r'y=2\times2^2=8', 'B(2, 8)'),
    ]), fig_g22(1), 54)
    st2 = step(2, '直線 AB の式と C', calc([
        (r'\text{傾き}=\dfrac{8-18}{2-(-3)}=\dfrac{-10}{5}=-2', 'y の増加量 ÷ x の増加量'),
        (r'8=-2\times2+b', 'B(2, 8) を y＝−2x＋b に代入'),
        (r'b=12', ''),
        (r'0=-2x+12\ \Rightarrow\ x=6', 'C は y＝0 → C(6, 0)'),
    ]), fig_g22(2), 54)
    st3 = step(3, '△AOC の面積', calc([
        (r'\dfrac{1}{2}\times6\times18=54', '底辺 OC＝6、高さは A の y 座標 18'),
    ]), fig_g22(3), 54)
    return problem([h, st1, st2, st3 + miss(['× 高さを 3（A の x 座標）にする → ○ 底辺が x 軸の上なので、高さは y 座標の 18', '× 傾きを 2 にする → ○ 右下がりなので −2'])])


# ---------- 大問3 4 でわると 1 余る数 ----------
TB3 = ('<table class="grid" style="font-size:11pt;text-align:center"><tr><th>x</th>' + ''.join('<td>%d</td>' % i for i in range(1, 12)) + '<td>…</td></tr>'
       '<tr><th>3x＋5</th>' + ''.join('<td%s>%d</td>' % (' class="y"' if i % 4 == 1 else '', 3 * i + 5) for i in range(1, 12)) + '<td>…</td></tr></table>')


def d31(no='⑴', unit='大問3'):
    h = head('式の利用', unit + no, '4 でわると 1 余る数')
    h += mondai('先生とAさんの会話を読んで答えなさい。（表は式 3x＋5 に x＝1, 2, 3, … を代入した値）' + TB3
                + 'Aさん「x に 1，5，9 を代入したときの 3x＋5 の値が，すべて 4 の倍数になっています。」「1 も 5 も 9 も，4 で割ると 1 余る数です。」「1，5，9 の次の数は　ア　です。」「　ア　を代入したときの 3x＋5 の値は　イ　なので，これも 4 の倍数になっています。」<br>　ア　と　イ　にあてはまる自然数を書きなさい。（4点）') + answer('ア 13，イ 44')
    h += kata(['4 でわると 1 余る数は 1, 5, 9, … と 4 ずつ増える', '3x＋5 に代入する'])
    st1 = step(1, 'ア：9 の次', calc([(r'9+4=13', '4 ずつ増える（13÷4＝3 あまり 1）')]))
    st2 = step(2, 'イ：代入', calc([(r'3\times13+5=39+5=44', ''), (r'44=4\times11', '4 の倍数になっている')]))
    return problem([h, st1, st2 + miss(['× ア＝10 → ○ 4 でわると 1 余る数は 4 ずつ増える'])], pack=True)


def proof4n1(lead=''):
    return ('<div class="pf">%sn を 0 以上の整数とすると，4 で割ると 1 余る自然数は <b>4n＋1</b> と表される。<br>'
            'このとき<br>\\(3(4n+1)+5=12n+3+5=12n+8=4(3n+2)\\)<br>'
            '3n＋2 は整数だから，4(3n＋2) は 4 の倍数である。<br>'
            'したがって，3x＋5 の x に，4 で割ると 1 余る自然数を代入すると，3x＋5 の値は 4 の倍数になる。</div>') % lead


def d32(no='⑵', unit='大問3'):
    h = head('式の利用', unit + no, '文字式で証明する（4 の倍数）')
    h += mondai('下線部「3x＋5 の x に，4 で割ると 1 余る自然数を代入すると，3x＋5 の値は 4 の倍数になる」が正しいことを証明しました。　①　にあてはまる式を書きなさい。また，　②　に証明の続きを書いて，証明を完成させなさい。（6点）<br>（証明）n を 0 以上の整数とすると，4 で割ると 1 余る自然数は　①　と表される。　②　したがって，……4 の倍数になる。') + answer('① 4n＋1　② 下の証明')
    h += kata(['4 でわると 1 余る数＝4×（整数）＋1 → 4n＋1', 'x に 4n＋1 を代入して展開・整理する', '4×（整数）の形にする → 4 の倍数'])
    st1 = step(1, '① を決める', '<p>4 でわると 1 余る数：1＝4×0＋1，5＝4×1＋1，9＝4×2＋1 … → <b class="r">4n＋1</b></p>')
    st2 = step(2, '代入して 4×（ ）の形にする', calc([
        (r'3x+5=3(4n+1)+5', 'x に 4n＋1 を入れる'),
        (r'=12n+3+5', '3×4n＝12n、3×1＝3'),
        (r'=12n+8', ''),
        (r'=4(3n+2)', '4 でくくる（12n÷4＝3n、8÷4＝2）'),
    ]))
    st3 = step(3, '証明を書く', proof4n1())
    return problem([h, st1, st2, st3 + miss(['× 4(3n＋2) で終わる → ○「3n＋2 は整数だから 4 の倍数」と理由まで書く', '× 4n＋1 を 4n＋4 などにする → ○ あまり 1 は ＋1'])])


# ---------- 大問4 相似 ----------
def _tri4():
    th = math.radians(38)
    AB, AC = 9.0, 6.0
    BC = math.sqrt(AB * AB + AC * AC - 2 * AB * AC * math.cos(th))
    cb = (AB * AB + BC * BC - AC * AC) / (2 * AB * BC)
    beta = math.acos(cb)
    k = 30
    B = (20, 205)
    C = (B[0] + BC * k, B[1])
    A = (B[0] + AB * k * math.cos(beta), B[1] - AB * k * math.sin(beta))
    D = lerp(A, B, 4 / 9)
    E = lerp(B, A, 3 / 9)
    F = lerp(B, C, 3 / 5)
    G = inter(A, F, E, C)
    H = inter(A, F, D, C)
    return A, B, C, D, E, F, G, H


SA, SB, SC, SD, SE, SF, SG, SH = _tri4()


def fig4(stage, fig2=False, hh=False):
    A, B, C, D, E, F, G, H = SA, SB, SC, SD, SE, SF, SG, SH
    s = ''
    if stage == 'abc':
        s += poly([A, B, C], YEL, 'none', 0, 0.7)
    if stage == 'acd':
        s += poly([A, C, D], '#bbdefb', 'none', 0, 0.7)
    if stage == 'ab':
        s += poly([A, B, C], YEL, 'none', 0, 0.5) + poly([A, C, D], '#bbdefb', 'none', 0, 0.7)
    if stage == 'be':
        s += poly([B, C, D], '#ffe0b2', 'none', 0, 0.6)
    if stage == 'afc':
        s += poly([A, F, C], '#bbdefb', 'none', 0, 0.6)
    if stage == 'agc':
        s += poly([A, G, C], '#ffe0b2', 'none', 0, 0.7) + poly([G, F, C], '#ffcdd2', 'none', 0, 0.9)
    if stage == 'aec':
        s += poly([A, E, C], '#c8e6c9', 'none', 0, 0.6)
    if stage == 'adh':
        s += poly([A, D, H], YEL, 'none', 0, 0.8) + poly([A, C, F], '#bbdefb', 'none', 0, 0.45)
    s += poly([A, B, C]) + line(D, C) + line(E, C)
    if fig2:
        s += line(A, F)
    if stage in ('abc', 'acd', 'ab'):
        s += angmark(B, A, C, 26, RED, 1.8) + angmark(C, A, D, 30, RED, 1.8)
        s += angmark(A, B, C, 18, GRN, 1.8)
    if stage == 'be':
        s += angmark(C, D, E, 34, ORG, 1.6) + angmark(C, E, B, 40, ORG, 1.6)
        s += dim(B, E, 'BE', 14, RED, 12, away=C) + dim(E, D, 'ED', 14, BLU, 12, away=C)
    if stage in ('afc', 'agc', 'aec'):
        s += angmark(A, B, F, 46, BLU, 1.5) + angmark(A, F, C, 52, BLU, 1.5)
    s += dim(A, D, '4cm', 16, BLU, 12, away=C) + dim(A, C, '6cm', 16, BLU, 12, away=B)
    if stage in ('be', 'afc', 'agc', 'aec'):
        s += dim(D, B, '5cm', 16, '#555', 12, away=C)
    nm = [(A, 'A', 6, -8), (B, 'B', -8, 10), (C, 'C', 8, 10), (D, 'D', -10, -4), (E, 'E', -10, -4)]
    if fig2:
        nm += [(F, 'F', 0, 16), (G, 'G', -2, -10)]
    if hh:
        nm += [(H, 'H', 11, -2)]
    for p, t, dx, dy in nm:
        s += L(p, t, dx, dy, 14)
    return svg(330, 225, '<g transform="translate(0,-5)">%s</g>' % s)


def _sim_pair(n1, n2, t2scale=1.0, marks2=None):
    """△ABC と △ACD（A→A，B→C，C→D）を同じ向きで並べる"""
    A, B, C = SA, SB, SC
    k = 1.0
    T1 = [A, B, C]
    # △ACD を A のまわりで裏返して AC が AB の向き、AD が AC の向きに
    ub = ((B[0] - A[0]) / math.dist(A, B), (B[1] - A[1]) / math.dist(A, B))
    uc = ((C[0] - A[0]) / math.dist(A, C), (C[1] - A[1]) / math.dist(A, C))
    k = 30
    T2 = [A, (A[0] + ub[0] * 6 * k, A[1] + ub[1] * 6 * k), (A[0] + uc[0] * 4 * k, A[1] + uc[1] * 4 * k)]

    def one(T, nm, fill, sides):
        xs = [p[0] for p in T]
        ys = [p[1] for p in T]
        ox, oy = min(xs) - 22, min(ys) - 22
        Q = [(p[0] - ox, p[1] - oy) for p in T]
        s = poly(Q, fill, '#000', 1.8, 0.8)
        s += angmark(Q[0], Q[1], Q[2], 22, RED, 1.8, fill='#ffcdd2') + angmark(Q[1], Q[0], Q[2], 18, GRN, 1.8, fill='#c8e6c9')
        cxm, cym = sum(q[0] for q in Q) / 3, sum(q[1] for q in Q) / 3
        for q, c in zip(Q, nm):
            dx, dy = q[0] - cxm, q[1] - cym
            dd = math.hypot(dx, dy) or 1
            s += L(q, c, dx / dd * 13, dy / dd * 13 + 4, 15, '#000', 'bold')
        for (i, j, lab) in sides:
            s += dim(Q[i], Q[j], lab, 12, BLU, 12, away=Q[3 - i - j])
        return svg(int(max(xs) - min(xs) + 44), int(max(ys) - min(ys) + 44), s)
    return ('<div class="tri2"><div style="width:46mm">%s</div><div style="font-size:22pt;align-self:center">∽</div><div style="width:34mm">%s</div></div>'
            % (one(T1, n1, '#fff59d', [(0, 1, 'AB'), (0, 2, '6')]), one(T2, n2, '#bbdefb', [(0, 1, '6'), (0, 2, '4')])))


def d41(no='⑴', unit='大問4'):
    h = head('証明', unit + no, '三角形の相似（2 組の角）')
    h += mondai('右の図1のように，△ABC の辺 AB 上に，∠ABC＝∠ACD となる点 D をとります。また，∠BCD の二等分線と辺 AB との交点を E とします。AD＝4cm，AC＝6cm であるとき，△ABC と △ACD が相似であることを証明しなさい。（5点）', fig4(0), 54) + answer('下の「証明」')
    h += kata(['2 つの三角形をぬき出し、向きをそろえて並べる', '仮定から ∠ABC＝∠ACD（緑）', '∠A は共通（赤）→ 2 組の角がそれぞれ等しい'])
    st1 = step(1, '2 つの三角形を見つける', '<p>△ABC（黄）と、その中の △ACD（青）。どちらも ∠A をもっている。</p>', fig4('ab'), 56)
    st2 = step(2, '向きをそろえて並べる', '<p>A→A、B→C、C→D が対応する（緑の角＝仮定、赤の角＝共通）。</p>' + _sim_pair('ABC', 'ACD'))
    pf = ('<div class="pf">△ABC と △ACD において<br>'
          '仮定から　∠ABC＝∠ACD　…<span class="no">①</span><br>'
          '共通な角だから　∠BAC＝∠CAD　…<span class="no">②</span><br>'
          '①，②より<span class="rs">（2 組の角がそれぞれ等しい）</span><br>'
          '△ABC∽△ACD</div>')
    st3 = step(3, '証明のテンプレに入れる', pf)
    return problem([h, st1, st2, st3 + miss(['× △ABC∽△ADC と書く → ○ 対応する順に。B と C、C と D が対応するので △ACD', '× 合同条件（≡）を使う → ○ 相似は「2 組の角がそれぞれ等しい」'])])


KAKU2 = koushiki('角の二等分線と線分の比', '<p>△ABC で ∠A の二等分線が BC と D で交わるとき</p><p style="font-size:13pt"><b>BD：DC＝AB：AC</b></p><p class="g">（二等分された角をはさむ 2 辺の比が、向かいの辺を分ける）</p>')


def d42(no='⑵', unit='大問4'):
    h = head('相似', unit + no, '相似比 → 角の二等分線の比')
    h += mondai('図1において，線分 BE の長さを求めなさい。（5点）', fig4(0), 54) + answer('3 cm')
    h += KAKU2
    h += kata(['△ABC∽△ACD の相似比 AC：AD＝6：4＝3：2 から AB を出す', 'CE は ∠BCD の二等分線 → BE：ED＝CB：CD', 'CB：CD も相似比 3：2'])
    st1 = step(1, '相似から AB を求める', '<p>△ABC∽△ACD（⑴）なので、対応する辺の比は等しい。</p>' + calc([
        (r'AB:AC=AC:AD', 'AB と AC、AC と AD が対応'),
        (r'AB:6=6:4', ''),
        (r'4\times AB=36\ \Rightarrow\ AB=9', '外側どうし＝内側どうし'),
        (r'BD=9-4=5', ''),
    ]), fig4('ab'), 54)
    st2 = step(2, '角の二等分線で BE：ED', calc([
        (r'BC:CD=AC:AD=6:4=3:2', 'BC と CD も対応する辺（相似比 3：2）'),
        (r'BE:ED=CB:CD=3:2', 'CE は ∠BCD の二等分線'),
        (r'BE=5\times\dfrac{3}{3+2}=3', 'BD＝5 を 3：2 に分ける'),
    ]), fig4('be'), 54)
    return problem([h, st1, st2 + miss(['× BE：ED＝AC：AD をそのまま 6：4 として BE＝6 など → ○ 分けるのは BD＝5。比は 3：2', '× AB＝6×6÷4 を BD とする → ○ AB＝9 から AD＝4 をひいて BD＝5'])])


def d43(no='⑶', unit='大問4', fig_hh=False):
    h = head('相似', unit + no, '面積の比（同じ高さの三角形）')
    h += mondai('右の図2のように，∠BAC の二等分線と辺 BC との交点を F，線分 AF と線分 EC との交点を G とします。△ABC の面積が 18cm² であるとき，△GFC の面積を求めなさい。（5点）', fig4(0, True, fig_hh), 54) + answer(m(r'\dfrac{6}{5}') + ' cm²')
    h += kata(['AF は ∠A の二等分線 → BF：FC＝AB：AC＝9：6＝3：2 → △AFC', 'AE＝9−3＝6＝AC → △AEC は二等辺三角形 → G は EC の中点 → △AGC', '△GFC＝△AFC−△AGC'])
    st1 = step(1, '△AFC の面積', calc([
        (r'BF:FC=AB:AC=9:6=3:2', '角の二等分線'),
        (r'\triangle AFC=18\times\dfrac{2}{3+2}=\dfrac{36}{5}', 'BC を底辺とすると高さが同じ → 面積は FC の割合'),
    ]), fig4('afc', True), 54)
    st2 = step(2, '△AGC の面積', calc([
        (r'AE=AB-BE=9-3=6', ''),
        (r'AE=AC=6', '△AEC は二等辺三角形'),
    ]) + '<p>二等辺三角形の頂角の二等分線（AG）は底辺 EC を 2 等分 → <b>G は EC の中点</b>。</p>' + calc([
        (r'\triangle AEC=18\times\dfrac{6}{9}=12', 'AB を底辺とみると、AE は AB の 6/9'),
        (r'\triangle AGC=12\times\dfrac{1}{2}=6', 'EG＝GC'),
    ]), fig4('aec', True), 54)
    st3 = step(3, 'ひき算', calc([(r'\triangle GFC=\dfrac{36}{5}-6=\dfrac{36}{5}-\dfrac{30}{5}=\dfrac{6}{5}', '△AFC から △AGC をとる')]), fig4('agc', True), 54)
    return problem([h, st1, st2, st3 + miss(['× BF：FC＝AD：AC など → ○ ∠BAC の二等分線なので AB：AC＝9：6', '× G を AF の中点とする → ○ 中点になるのは EC（AE＝AC だから）'])])
