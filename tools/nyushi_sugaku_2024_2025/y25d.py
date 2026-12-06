# -*- coding: utf-8 -*-
"""2025 大問2（作図・証明）、大問3（規則性）、大問4（関数）。学校選択と共通のものは unit を変えて使う"""
from kit import *

# ---------- 2⑴ 接線の作図 ----------
O21 = (125, 130)
R21 = 80
A21 = P2(O21, R21, -28)


def fig_g21(stage):
    O, A = O21, A21
    s = circle(O, R21) + dot(O, 3.5) + L(O, 'O', -10, -8) + dot(A, 4) + L(A, 'A', 6, 14)
    d = 42
    X = lerp(A, O, d / R21)
    Y = lerp(A, O, -d / R21)
    if stage >= 1:
        s += line(lerp(O, A, -0.15), lerp(O, A, 1.9), GRN, 1.5)
    if stage >= 2:
        s += arc_around(A, d, X, 25, BLU) + arc_around(A, d, Y, 25, BLU) + dot(X, 3.5, BLU) + dot(Y, 3.5, BLU)
        s += L(X, 'X', -4, -12, 13, BLU) + L(Y, 'Y', 6, 12, 13, BLU)
    r2 = 62
    Q1, Q2 = circ_inter(X, r2, Y, r2)
    if stage >= 3:
        for Q in (Q1, Q2):
            s += arc_around(X, r2, Q, 14, ORG) + arc_around(Y, r2, Q, 14, ORG) + dot(Q, 3.5, ORG)
    if stage >= 4:
        s += line(lerp(Q1, Q2, -0.6), lerp(Q1, Q2, 1.6), RED, 2.6) + rightmark(A, Q1, Y, 9, RED)
    return svg(330, 270, s)


def g21(no='⑴', unit='大問2'):
    h = head('作図', unit + no, '円の接線')
    h += mondai('下の図のように，円Oの周上に点Aがあります。このとき，点Aを通る円Oの接線をコンパスと定規を使って作図しなさい。ただし，作図するためにかいた線は，消さないでおきなさい。（5点）', fig_g21(0), 52) + answer('直線 OA に A で垂直な直線')
    h += koushiki('円の接線', '<p>円の接線は、接点を通る<b>半径に垂直</b>。</p><p>→ 接線の作図 ＝ 「半径 OA を延長して、A を通る垂線をひく」</p>')
    h += kata(['O と A を結んで、A の先まで延長する', 'A を通る OA の垂線をかく（A を中心に円 → 2 点から同じ半径の円）'])
    st1 = step(1, 'O と A を通る直線をひく', '<p>定規で O と A を結び、A の外側まで長くのばす。</p>', fig_g21(1), 62)
    st2 = step(2, 'A を中心に円をかく', '<p>A を中心に小さめの円をかき、直線との交点を X、Y とする（AX＝AY）。</p>', fig_g21(2), 62)
    st3 = step(3, 'X、Y を中心に同じ半径の円をかく', '<p>AX より大きく開き、X と Y から同じ半径の弧をかく。2 つの交点をとる。</p>', fig_g21(3), 62)
    st4 = step(4, '2 つの交点を結ぶ（答え）', '<p>2 つの交点を通る直線をひく。これは A を通り OA に垂直 → 接線。</p>', fig_g21(4), 62)
    return problem([h, st1, st2, st3, st4 + miss(['× A のあたりに見当で線をひく → ○ OA に垂直になるように作図する', '× 作図の線を消す → ○ 消さない'])], nocol=True)


# ---------- 2⑵ 平行四辺形の証明（中点連結定理） ----------
GA, GB, GC = (190, 25), (25, 185), (255, 185)
GD = lerp(GB, GC, 2 / 3)
GE = lerp(GA, GB, 0.5)
GF = lerp(GA, GD, 0.5)


def fig_g22(stage):
    A, B, C, D, E, F = GA, GB, GC, GD, GE, GF
    s = ''
    if stage == 1:
        s += poly([A, B, D], '#fff59d', 'none', 0, 0.8)
    if stage == 2:
        s += poly([E, D, C, F], '#bbdefb', 'none', 0, 0.8)
    s += poly([A, B, C]) + line(A, D) + line(E, F) + line(E, D) + line(F, C)
    if stage >= 1:
        s += tick(A, E, 1, RED) + tick(E, B, 1, RED) + tick(A, F, 2, BLU) + tick(F, D, 2, BLU)
        s += line(E, F, RED, 2.8) + line(B, D, ORG, 2.8)
    if stage >= 2:
        s += line(D, C, RED, 2.8)
        s += L(lerp(B, D, 0.5), '2', 0, 14, 15, ORG, 'bold') + L(lerp(D, C, 0.5), '1', 0, 14, 15, RED, 'bold') + L(lerp(E, F, 0.5), '1', 0, -10, 15, RED, 'bold')
    s += L(A, 'A', 0, -12) + L(B, 'B', -10, 8) + L(C, 'C', 10, 8) + L(D, 'D', 0, 26 if stage >= 2 else 15) + L(E, 'E', -12, -2) + L(F, 'F', 12, -2)
    return svg(280, 215, s)


def g22(no='⑵', unit='大問2'):
    h = head('証明', unit + no, '平行四辺形であることの証明')
    h += mondai('下の図のように，△ABC の辺BC上に点Dを，BD：DC＝2：1 となるようにとります。辺AB，線分ADの中点をそれぞれE，Fとするとき，四角形EDCF は平行四辺形であることを証明しなさい。（6点）', fig_g22(0), 56) + answer('下の「証明」')
    h += CHUTEN + HEIKOU
    h += kata(['△ABD に中点連結定理 → EF∥BD，EF＝½BD', 'BD：DC＝2：1 → DC＝½BD＝EF', '「1 組の向かい合う辺が平行で、その長さが等しい」で平行四辺形'])
    st1 = step(1, '△ABD で中点連結定理', calc([(r'EF\parallel BD,\quad EF=\dfrac{1}{2}BD', 'E, F は AB, AD の中点')]), fig_g22(1), 58)
    st2 = step(2, 'EF と DC をくらべる', calc([
        (r'BD:DC=2:1\ \text{より}\ DC=\dfrac{1}{2}BD', 'BD を 2 とすると DC は 1'),
        (r'EF=DC', 'どちらも ½BD（図の 1 と 1）'),
        (r'EF\parallel DC', 'DC は直線 BD 上にある'),
    ]), fig_g22(2), 58)
    pf = ('<div class="pf">△ABD において，点E，F はそれぞれ辺AB，線分AD の中点だから<span class="rs">（中点連結定理より）</span><br>'
          'EF∥BD，EF＝½BD　…<span class="no">①</span><br>'
          'BD：DC＝2：1 だから　DC＝½BD　…<span class="no">②</span><br>'
          '①，②より　EF＝DC　…<span class="no">③</span><br>'
          'また，点D は辺BC 上にあるから，①より　EF∥DC　…<span class="no">④</span><br>'
          '③，④より，<span class="rs">1組の向かい合う辺が平行で，その長さが等しい</span>から<br>'
          '四角形EDCF は平行四辺形である。</div>')
    st3 = step(3, '証明のテンプレに入れる', pf)
    return problem([h, st1, st2, st3 + miss(['× EF∥DC だけ書いて終わる → ○ 長さが等しいことも必要', '× 理由（中点連結定理）を書かない → ○（ ）の中に書く'])])


# ---------- 大問3 規則性 ----------
KAIWA3 = ('円周上に，はじめの2点の値を1，2として，次の<b>操作</b>を繰り返し行います。<br>'
          '<b>操作</b>　円周上のとなり合う2点の間に点をとり，その点の値を，となり合う2点の値の和とします。<br>'
          '操作3回目までの「点の最大値」は 2，3，5，8、「すべての点の値の合計」は 3，9，27，81 でした。')


def ring(vals, r=62, c=(80, 80), hl=None, size=13, labs=None):
    n = len(vals)
    s = circle(c, r, '#999', 1.4)
    for i, v in enumerate(vals):
        p = P2(c, r, 90 - 360 * i / n)
        q = P2(c, r + 16, 90 - 360 * i / n)
        col = RED if (hl and i in hl) else '#000'
        s += dot(p, 3, col) + text(q, str(v), size, col, 'middle', 'bold')
        if labs:
            s += text(P2(c, r - 14, 90 - 360 * i / n), labs[i], 11, BLU, 'middle', 'bold')
    return s


def ring_seq():
    seqs = [[1, 2], [1, 3, 2, 3], [1, 4, 3, 5, 2, 5, 3, 4], [1, 5, 4, 7, 3, 8, 5, 7, 2, 7, 5, 8, 3, 7, 4, 5]]
    out = ''
    for k, v in enumerate(seqs):
        mx = max(v)
        hl = [i for i, x in enumerate(v) if x == mx]
        out += '<div style="width:36mm;text-align:center">%s<div style="font-size:10pt">%s<br>最大 %d・合計 %d</div></div>' % (
            svg(170, 170, ring(v, 58, (85, 85), hl, 12 if k < 3 else 11)), ['はじめ', '操作1回目', '操作2回目', '操作3回目'][k], mx, sum(v))
    return '<div style="display:flex;gap:2mm;justify-content:center">%s</div>' % out


def d31(no='⑴', unit='大問3'):
    h = head('規則性', unit + no, '最大値と合計の変わり方を見つける')
    h += mondai(KAIWA3 + '<br>操作4回目における点の最大値は <b>ア</b>，すべての点の値の合計は <b>イ</b> になります。ア，イ にあてはまる自然数を求めなさい。（4点）') + answer('ア　13　　イ　243')
    h += kata(['最大値：前の 2 つをたすと次になる（2＋3＝5、3＋5＝8）', '合計：毎回 3 倍になる（3→9→27→81）'])
    st0 = step(1, '図で確かめる（赤が最大値）', ring_seq())
    tb = ('<table class="grid"><tr><th></th><th>はじめ</th><th>1回目</th><th>2回目</th><th>3回目</th><th>4回目</th></tr>'
          '<tr><th>最大値</th><td>2</td><td>3</td><td>5</td><td>8</td><td class="y">ア 13</td></tr>'
          '<tr><th>合計</th><td>3</td><td>9</td><td>27</td><td>81</td><td class="y">イ 243</td></tr></table>')
    st1 = step(2, '表にして規則を見つける', tb + calc([
        (r'\text{最大値}:\ 2+3=5,\ 3+5=8,\ 5+8=\colorbox{#fff59d}{$13$}', '前の 2 つをたす'),
        (r'\text{合計}:\ 81\times3=\colorbox{#fff59d}{$243$}', '毎回 ×3'),
    ]) + why('最大値の点は、前の回の最大値と、その となりの点（前の前の最大値）の和でできるから。'))
    return problem([h, st0, st1 + miss(['× 合計を 81＋27＝108 とする → ○ 合計は ×3 で増える'])])


def fig32(stage):
    labs = ['A', 'H', 'D', 'G', 'B', 'F', 'C', 'E']
    v1 = ['a', '', 'a＋b', '', 'b', '', 'a＋b', '']
    v2 = ['a', '2a＋b', 'a＋b', 'a＋2b', 'b', 'a＋2b', 'a＋b', '2a＋b']
    v = v1 if stage == 1 else v2
    c, r = (110, 105), 62
    s = circle(c, r, '#999', 1.4)
    for i in range(8):
        ang_ = 90 - 45 * i
        p = P2(c, r, ang_)
        if stage == 1 and v[i] == '':
            continue
        col = RED if v[i] in ('a＋b',) else (BLU if '2' in v[i] else '#000')
        s += dot(p, 3.5, col) + text(P2(c, r - 15, ang_), labs[i], 12, '#555', 'middle', 'bold')
        s += text(P2(c, r + 26, ang_), v[i], 13, col, 'middle', 'bold')
    return svg(220, 215, s)


def d32(no='⑵', unit='大問3'):
    h = head('規則性', unit + no, '文字を使って説明する')
    h += mondai('はじめの2点A，Bの値をそれぞれ自然数 \\(a\\)，\\(b\\) として操作を2回行います。操作1回目でとった点をC，D，操作2回目でとった点をE，F，G，Hとします。円周上にあるすべての点の値の合計が，\\(a\\) と \\(b\\) の和の9倍になることを説明しなさい。（5点）', fig32(2), 46) + answer('下の「答案の書き方」')
    h += kata(['操作のたびに、となりの 2 点の値をたして書きこむ', 'すべての点の値をたして、9(a＋b) の形にする'])
    st1 = step(1, '操作1回目：C、D の値', calc([(r'C=D=a+b', 'A と B の間にとるので a＋b')]), fig32(1), 50)
    st2 = step(2, '操作2回目：E、F、G、H の値', calc([
        (r'E=H=a+(a+b)=2a+b', 'A と C（D）の間'),
        (r'F=G=b+(a+b)=a+2b', 'B と C（D）の間'),
    ]), fig32(2), 50)
    st3 = step(3, 'ぜんぶたす', calc([
        (r'a+b+2(a+b)+2(2a+b)+2(a+2b)', 'A, B ＋ C, D ＋ E, H ＋ F, G'),
        (r'=a+b+2a+2b+4a+2b+2a+4b', 'かっこをはずす'),
        (r'=9a+9b', 'a は 1＋2＋4＋2＝9、b も 1＋2＋2＋4＝9'),
        (r'=9(a+b)', '9 でくくる'),
    ]))
    t = toan(['点C，D の値は a＋b，点E，H の値は 2a＋b，点F，G の値は a＋2b となる。',
              'これらの値と a，b の合計は　a＋b＋2(a＋b)＋2(2a＋b)＋2(a＋2b)＝9a＋9b＝9(a＋b)',
              'よって，すべての点の値の合計は，a と b の和の 9 倍になる。'], '5')
    return problem([h, st1, st2, st3 + miss(['× 9a＋9b で終わる → ○ 9(a＋b) とくくって「9 倍」を示す', '× 数（1, 2 など）を入れて確かめただけ → ○ 文字のまま計算する']), t])


def d33(no='⑶', unit='大問3'):
    h = head('規則性', unit + no, '合計から操作の回数を求める')
    h += mondai('はじめの2点の値をそれぞれ2，5として操作を \\(n\\) 回行い，円周上にあるすべての点の値の合計を求めたところ，1701になりました。このとき，\\(n\\) の値と点の最大値をそれぞれ求めなさい。（5点）') + answer(m(r'n=5') + '，点の最大値 50')
    h += kata(['合計は毎回 3 倍 → はじめの合計 ×3×3×…（n 回）', '1701 をはしご算で 3 でわっていく', '最大値は「前の 2 つの和」で順に出す'])
    st1 = step(1, 'n を求める', '<div class="sflex"><div class="stx">%s</div><div>%s</div></div>' % (calc([
        (r'\text{はじめの合計}=2+5=7', ''),
        (r'7\times3\times3\times\cdots=1701', '操作 1 回ごとに ×3'),
        (r'1701=7\times3\times3\times3\times3\times3', '右のはしご算'),
        (r'n=5', '3 を 5 回かけている'),
    ]), ladder(1701, [7, 3, 3, 3, 3])))
    tb = ('<table class="grid"><tr><th></th><th>はじめ</th><th>1回目</th><th>2回目</th><th>3回目</th><th>4回目</th><th>5回目</th></tr>'
          '<tr><th>最大値</th><td>5</td><td>7</td><td>12</td><td>19</td><td>31</td><td class="y">50</td></tr>'
          '<tr><th>合計</th><td>7</td><td>21</td><td>63</td><td>189</td><td>567</td><td class="y">1701</td></tr></table>')
    st2 = step(2, '最大値を順に出す', '<p>1 回目の最大値は 2＋5＝7。そのあとは「前の 2 つの和」。</p>' + tb + calc([
        (r'5+7=12,\ 7+12=19,\ 12+19=31,\ 19+31=50', '')]) + svg(170, 170, ring([2, 7, 5, 7], 58, (85, 85), [1, 3], 13)).replace('<svg', '<svg style="width:30mm"', 1)
        + '<p class="g">↑ 操作1回目：2 と 5 の間に 7 が 2 つ。最大値は 7。</p>')
    return problem([h, st1, st2 + miss(['× 1回目の最大値を 5（はじめの最大値）にする → ○ 1 回目は 2＋5＝7', '× n＝6（はじめも 1 回と数えた） → ○ 7 に 3 を 5 回かけている'])])


# ---------- 大問4 関数 ----------
def graph4(stage, w=300, h=300, Cpt=None, show=()):
    x0, y0 = 150, 260
    k = 18

    def P(x, y):
        return (x0 + x * k, y0 - y * k)
    s = line(P(-7, 0), P(7.5, 0), '#000', 1.2) + line(P(0, -1.5), P(0, 13.5), '#000', 1.2)
    s += L(P(7.5, 0), 'x', 0, -10, 13) + L(P(0, 13.5), 'y', 10, 0, 13) + L(P(0, 0), 'O', -9, 10, 13)
    pts = []
    xx = -4.2
    while xx <= 4.3:
        pts.append(P(xx, 0.75 * xx * xx))
        xx += 0.1
    s += pline(pts, '#000', 1.8)
    A, B = P(-2, 3), P(4, 12)
    if 'l' in show:
        s += line(P(-5, -1.5), P(5, 13.5), BLU, 2)
        s += L(P(5, 13.5), 'ℓ', 8, 0, 14, BLU)
    s += dot(A, 4) + dot(B, 4) + L(A, 'A', -12, -2) + L(B, 'B', 12, 0)
    return s, P


def g4fig(stage):
    s, P = graph4(stage, show=('l',))
    A, B = P(-2, 3), P(4, 12)
    if stage == 1:
        s += line(A, (A[0], P(0, 0)[1]), '#888', 1, '3,3') + line(A, (P(0, 0)[0], A[1]), '#888', 1, '3,3')
        s += L((A[0], P(0, 0)[1]), '−2', 0, 12, 12) + L((P(0, 0)[0], A[1]), '3', 10, -2, 12, RED, 'bold')
        s += line(B, (B[0], P(0, 0)[1]), '#888', 1, '3,3') + line(B, (P(0, 0)[0], B[1]), '#888', 1, '3,3')
        s += L((B[0], P(0, 0)[1]), '4', 0, 12, 12) + L((P(0, 0)[0], B[1]), '12', -12, 0, 12, RED, 'bold')
    if stage == 2:
        s += pline([A, (B[0], A[1]), B], ORG, 2.2, '5,3') + L(((A[0] + B[0]) / 2, A[1]), '右へ 6', 0, 12, 12, ORG, 'bold') + L((B[0], (A[1] + B[1]) / 2), '上へ 9', 26, 0, 12, ORG, 'bold')
        s += dot(P(0, 6), 4.5, RED) + L(P(0, 6), '6', -12, 0, 13, RED, 'bold')
    return svg(300, 300, s)


def d41(no='⑴', unit='大問4'):
    h = head(r'関数 \(y=ax^2\)', unit + no, '2 点を通る直線の式')
    h += mondai(r'曲線は関数 \(y=\dfrac{3}{4}x^2\) のグラフです。曲線上に \(x\) 座標が \(-2\)，4 である 2 点A，B をとり，この 2 点を通る直線 ℓ をひくとき，直線 ℓ の式を求めなさい。（4点）', g4fig(0), 52) + answer(m(r'y=\dfrac{3}{2}x+6'))
    h += kata(['x 座標を曲線の式に代入して、A、B の y 座標を出す', '傾き＝（y の増加量）÷（x の増加量）', '1 点を代入して切片を出す'])
    st1 = step(1, 'A、B の座標', calc([
        (r'A:\ y=\dfrac{3}{4}\times(-2)^2=\dfrac{3}{4}\times4=3', 'A(−2, 3)'),
        (r'B:\ y=\dfrac{3}{4}\times4^2=\dfrac{3}{4}\times16=12', 'B(4, 12)'),
    ]), g4fig(1), 52)
    st2 = step(2, '傾きと切片', calc([
        (r'\text{傾き}=\dfrac{12-3}{4-(-2)}=\dfrac{9}{6}=\dfrac{3}{2}', '右へ 6 進むと上へ 9'),
        (r'y=\dfrac{3}{2}x+b', ''),
        (r'12=\dfrac{3}{2}\times4+b', 'B(4, 12) を代入'),
        (r'12=6+b,\quad b=6', ''),
        (r'y=\dfrac{3}{2}x+6', ''),
    ]), g4fig(2), 52)
    return problem([h, st1, st2 + miss([r'× \(x\) の増加量を \(4-2=2\) にする → ○ \(4-(-2)=6\)', r'× \((-2)^2=-4\) → ○ ＋4'])])


def g42fig(stage, t=2.56):
    s, P = graph4(stage, show=('l',))
    C, D, B = P(-4, 0), P(4, 0), P(4, 12)
    Pp = P(t, 0.75 * t * t)
    if stage >= 1:
        s += line(B, D, '#000', 1.4)
    if stage == 2:
        s += poly([C, D, Pp], '#ffe082', ORG, 1.8, 0.8)
        s += line(Pp, (Pp[0], D[1]), RED, 2, '4,3') + sfrac((Pp[0] + 22, (Pp[1] + D[1]) / 2), 3, 4, 12, RED, post='t²')
        s += L(((C[0] + D[0]) / 2, D[1]), '8', 0, 14, 14, ORG, 'bold')
    if stage == 3:
        s += poly([B, D, Pp], '#c8e6c9', GRN, 1.8, 0.8)
        s += line(Pp, (D[0], Pp[1]), RED, 2, '4,3') + L(((Pp[0] + D[0]) / 2, Pp[1]), '4−t', 0, -10, 12, RED, 'bold')
        s += L((D[0], (B[1] + D[1]) / 2), '12', 14, 0, 14, GRN, 'bold')
    if stage == 4:
        s += poly([B, C, Pp], '#bbdefb', BLU, 1.8, 0.8) + poly([C, D, Pp], '#ffe082', ORG, 1.8, 0.6) + poly([B, D, Pp], '#c8e6c9', GRN, 1.8, 0.6)
    if stage == 0:
        s += line(C, Pp) + line(B, Pp) + line(D, Pp)
    s += dot(C, 4) + dot(D, 4) + dot(Pp, 4) + L(C, 'C', -6, 12) + L(D, 'D', 8, 12) + L(Pp, 'P', -12, -6)
    return svg(300, 300, s)


def d42(no='⑵', unit='大問4'):
    h = head(r'関数 \(y=ax^2\)', unit + no, '面積が等しくなる点')
    h += mondai(r'直線 ℓ と \(x\) 軸との交点を C，点 B から \(x\) 軸に垂線をひき，\(x\) 軸との交点を D とします。また，曲線上の \(0\lt x\lt4\) の範囲に，\(x\) 座標が \(t\) である点 P をとります。△BCP の面積と △CDP の面積が等しくなるとき，点 P の \(x\) 座標を求めなさい。（6点）', g42fig(0), 52) + answer(m(r'\dfrac{1+\sqrt{17}}{2}'))
    h += kata(['C、D、P の座標を t で表す', '△CDP は 底辺 CD・高さ P の y 座標', '△BCP ＝ △BCD − △CDP − △BDP（大きい三角形からひく）', '＝ でつないで 2 次方程式。0＜t＜4 を確かめる'])
    st1 = step(1, '座標を出す', calc([
        (r'0=\dfrac{3}{2}x+6\ \to\ x=-4', 'C は ℓ で y＝0 → C(−4, 0)'),
        (r'D(4,\ 0),\quad P\left(t,\ \dfrac{3}{4}t^2\right)', ''),
    ]), g42fig(1), 50)
    st2 = step(2, '△CDP の面積', calc([
        (r'\triangle CDP=\dfrac{1}{2}\times8\times\dfrac{3}{4}t^2=3t^2', 'CD＝4−(−4)＝8'),
    ]), g42fig(2), 50)
    st3 = step(3, '△BDP の面積', calc([
        (r'\triangle BDP=\dfrac{1}{2}\times12\times(4-t)=24-6t', '底辺 BD＝12、高さ＝P から BD までの横のきょり'),
    ]), g42fig(3), 50)
    st4 = step(4, '△BCP を「大きい三角形からひく」で表す', calc([
        (r'\triangle BCD=\dfrac{1}{2}\times8\times12=48', ''),
        (r'\triangle BCP=48-3t^2-(24-6t)', '青＝全体 − 黄 − 緑'),
        (r'=24+6t-3t^2', ''),
    ]), g42fig(4), 50)
    st5 = step(5, '＝ でつないで解く', calc([
        (r'24+6t-3t^2=3t^2', '△BCP＝△CDP'),
        (r'-6t^2+6t+24=0', '右の 3t² を左へ'),
        (r't^2-t-4=0', '両辺を −6 でわる'),
        (r't=\dfrac{1\pm\sqrt{1+16}}{2}=\dfrac{1\pm\sqrt{17}}{2}', '解の公式（a＝1, b＝−1, c＝−4）'),
    ]) + '<p>√17 は 4 と 5 の間（4.1…）→ \\(\\dfrac{1+\\sqrt{17}}{2}\\) は 2.5…で 0＜t＜4 に入る。\\(\\dfrac{1-\\sqrt{17}}{2}\\) はマイナスなのでだめ。</p>')
    return problem([h, st1, st2, st3, st4, st5 + miss(['× △BCP を直接求めようとして手が止まる → ○ 大きい △BCD からひく', '× 2 つの答えを両方書く → ○ 0＜t＜4 を確かめる'])])
