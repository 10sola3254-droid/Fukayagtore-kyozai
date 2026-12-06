# -*- coding: utf-8 -*-
"""2025 学力検査 大問1 ⑽〜⒃"""
from kit import *
from fractions import Fraction

# ---------- ⑽ 円周角と外角 ----------
_c, _r = (150, 140), 100
A10, B10, C10, D10 = [P2(_c, _r, a) for a in (110, 224, 331, 15)]
P10 = inter(A10, D10, B10, C10)


def fig10(stage):
    A, B, C, D, P = A10, B10, C10, D10, P10
    s = ''
    if stage == 2:
        s += poly([D, B, P], '#fff3c4', 'none', 0, 0.9)
    s += circle(_c, _r)
    if stage >= 1:
        s += arcpath(_c, _r, 331, 375, RED, 4.5)
    s += line(A, P) + line(B, P) + line(A, C) + line(B, D)
    if stage == 2:
        s += line(B, D, ORG, 2.6) + line(D, P, ORG, 2.6) + line(B, P, ORG, 2.6)
    s += angmark(A, C, D, 30, BLU, 1.6, fill='#90caf9' if stage >= 1 else 'none', label='22°', lsize=16, lcolor=BLU, at=(205, 18))
    if stage == 2:
        s += angmark(D, A, B, 22, GRN, 1.8, fill='#a5d6a7', label='57°', lsize=16, lcolor=GRN, at=(300, 60))
    else:
        s += angmark(D, A, B, 22, '#000', 1.4, label='57°', lsize=16, at=(300, 60))
    if stage >= 1:
        s += angmark(B, C, D, 46, BLU, 1.8, fill='#90caf9', label='① 22°\n∠CAD と同じ弧CD', lsize=14, lcolor=BLU, at=(70, 268))
    if stage == 2:
        s += angmark(P, B, D, 44, RED, 2, fill='#ef9a9a', label='② x＝57°−22°\n＝35°', lsize=14, lcolor=RED, at=(330, 240))
    else:
        s += angmark(P, B, D, 44, '#000', 1.4, label='x', lsize=17, at=(330, 230))
    s += dot(_c, 3) + L(_c, 'O', -12, 4)
    s += L(A, 'A', -6, -12) + L(B, 'B', -12, 6) + L(C, 'C', 4, 14) + L(D, 'D', 12, -8) + L(P, 'P', 12, 4)
    return svg(400, 290, s, cls='fig angfig')


def p10(no='⑽'):
    h = head('円', U1 + no, '円周角の定理と三角形の外角')
    h += mondai('右の図のように，円Oの周上に4点A，B，C，Dをとり，直線ADと直線BCとの交点をPとします。∠CAD＝22°，∠ADB＝57°のとき，∠APB の大きさ \\(x\\) を求めなさい。（4点）', fig10(0), 70) + answer('35°')
    h += ENSHU + GAIKAKU
    h += kata(['同じ弧に対する円周角は等しい → ∠CBD＝∠CAD', '△DBP の外角 ∠ADB を使う（外角＝となりにない 2 つの内角の和）'])
    st1 = step(1, '① ∠CBD を求める（同じ弧 CD）', calc([(r'\angle CBD=\angle CAD=22^\circ', '赤い弧 CD に対する円周角どうし')]) + why('A と B は、どちらも弧 CD を見ている。'), fig10(1), 70)
    st2 = step(2, '② △DBP の外角から x を求める', calc([
        (r'\angle ADB=\angle DBP+\angle DPB', '57° は △DBP の外角'),
        (r'57^\circ=22^\circ+x', ''),
        (r'x=57^\circ-22^\circ=35^\circ', ''),
    ]), fig10(2), 70)
    return problem([h, st1, st2 + miss(['× 57°＋22°＝79° → ○ 外角 57° が「22°＋x」', '× ∠CBD を 57° とした → ○ 22° と同じ弧は CD、57° と同じ弧は AB'])])


# ---------- ⑾ 四分位数（21個） ----------
D11 = [45, 48, 48, 52, 54, 54, 56, 60, 62, 65, 66, 68, 70, 72, 74, 74, 78, 80, 84, 86, 90]


def qhow21():
    return ('<div class="kos"><div class="ksh">覚えよう（公式）　四分位数の求め方（データが 21 個＝奇数のとき）</div><div class="ksb">'
            '<p>① 小さい順に並べ、<b class="r">真ん中の 11 番目</b>が中央値。中央値をのぞいて、前半 10 個・後半 10 個に分ける。</p>'
            '<p>② 前半 10 個の真ん中（5 番目と 6 番目の平均）が<b style="color:%s">第1四分位数</b>、後半 10 個の真ん中（16 番目と 17 番目の平均）が<b style="color:%s">第3四分位数</b>。</p>'
            '<p>③ 箱ひげ図の<b>箱</b>は 第1四分位数 から 第3四分位数 まで。<b>範囲</b>＝最大値−最小値。</p></div></div>') % (GRN, BLU)


def p11(no='⑾'):
    h = head('データの活用', U1 + no, '四分位数と箱ひげ図')
    h += mondai('次は，あるクラスの生徒21人に行ったテストの得点を小さい順に並べたものです。このデータから得られる値として<b>誤っているもの</b>を，下のア〜エの中から一つ選び，その記号を書きなさい。（4点）<br>'
                '45，48，48，52，54，54，56，60，62，65，66，68，70，72，74，74，78，80，84，86，90<br>'
                'ア　中央値は66である。　イ　第1四分位数は54である。<br>ウ　第3四分位数は74である。　エ　分布の範囲は45である。') + answer('ウ')
    h += qhow21()
    st1 = step(1, '図で、どことどこを平均するかを見る', '<p>色のついたマスが、それぞれの四分位数に使うデータ。下の箱ひげ図のどこになるかを点線でつないでいる。</p>'
               + '<div style="width:178mm;margin:0 auto">%s</div>' % qfig_n(D11))
    st2 = step(2, 'ア〜エを 1 つずつ確かめる', calc([
        (r'\text{ア　中央値}=11\text{番目}=66', '正しい'),
        (r'\text{イ　第1四分位数}=(54+54)\div2=54', '5 番目と 6 番目の平均。正しい'),
        (r'\text{ウ　第3四分位数}=(74+78)\div2=76', '16 番目と 17 番目の平均。74 ではない → <b>誤り</b>'),
        (r'\text{エ　範囲}=90-45=45', '最大値−最小値。正しい'),
    ]))
    return problem([h, st1, st2 + miss(['× 第3四分位数を 15 番目・16 番目（74, 74）で出す → ○ 後半は 12〜21 番目の 10 個。その真ん中は 16 番目と 17 番目', '× 中央値 66 を前半にも後半にも入れる → ○ 21 個（奇数）のときは中央値をのぞいて分ける'])], nocol=True)


# ---------- ⑿ 正四角錐の体積 ----------
def pyr():
    A, B, C, D = (40, 200), (170, 200), (230, 150), (100, 150)
    H = lerp(A, C, 0.5)
    O = (H[0], 20)
    return dict(A=A, B=B, C=C, D=D, H=H, O=O)


def fig12(stage):
    P = pyr()
    A, B, C, D, H, O = P['A'], P['B'], P['C'], P['D'], P['H'], P['O']
    s = ''
    if stage == 1:
        s += poly([A, B, C, D], '#fff59d', 'none', 0, 0.7)
    if stage == 2:
        s += poly([O, A, H], '#bbdefb', 'none', 0, 0.8)
    s += line(A, B) + line(B, C) + line(O, A) + line(O, B) + line(O, C)
    s += line(A, D, '#000', 1.2, '5,4') + line(D, C, '#000', 1.2, '5,4') + line(O, D, '#000', 1.2, '5,4')
    if stage >= 1:
        s += line(A, C, RED, 2.2, '6,3')
    if stage >= 2:
        s += line(O, H, RED, 2.6) + rightmark(H, O, A, 8) + dot(H, 3.5, RED) + L(H, 'H', 12, 8, 14, RED)
        s += line(O, A, BLU, 2.6) + line(A, H, BLU, 2.6)
    s += L(O, 'O', 0, -10) + L(A, 'A', -10, 8) + L(B, 'B', 10, 8) + L(C, 'C', 12, 0) + L(D, 'D', -12, -4)
    return svg(260, 220, s)


def sq_flat():
    A, B, C, D = (30, 150), (150, 150), (150, 30), (30, 30)
    H = lerp(A, C, 0.5)
    s = poly([A, B, C, D], '#fff59d', '#000', 1.8, 0.6) + line(A, C, RED, 2.4) + dot(H, 3.5, RED)
    s += L(A, 'A', -10, 8) + L(B, 'B', 10, 8) + L(C, 'C', 10, -6) + L(D, 'D', -10, -6) + L(H, 'H', 0, -12, 14, RED)
    s += L((90, 165), '6', 0, 0, 15, BLU, 'bold') + L((165, 90), '6', 0, 0, 15, BLU, 'bold')
    s += L(lerp(A, H, 0.5), '3√2', -18, 8, 14, RED, 'bold')
    return svg(185, 180, s)


def p12(no='⑿'):
    h = head('空間図形', U1 + no, '正四角錐の高さと体積')
    h += mondai('右の図のような，正四角錐OABCDがあります。底面が1辺の長さ6cmの正方形ABCDで，ほかの辺の長さがすべて12cmであるとき，この立体の体積を求めなさい。（4点）', fig12(0), 54) + answer(m(r'36\sqrt{14}\ \text{cm}^3'))
    h += SANHEI
    h += kata(['高さ OH は、底面の正方形の真ん中 H（対角線の交点）におろした線', '底面の対角線 AC → AH（半分）を三平方の定理で求める', '△OAH を平らな図にして、三平方の定理で高さ OH', r'体積＝\(\dfrac{1}{3}\)×底面積×高さ'])
    st1 = step(1, '底面の対角線 AC と AH を求める（底面を平らにする）', calc([
        (r'AC^2=6^2+6^2=72', '△ABC で三平方の定理'),
        (r'AC=\sqrt{72}=6\sqrt2', '72＝2×2×2×3×3（はしご算）'),
        (r'AH=6\sqrt2\div2=3\sqrt2', 'H は AC の真ん中'),
    ]) + rladder(72) + pair(sq_flat(), 40, fig12(1), 52))
    st2 = step(2, '△OAH を平らにして高さ OH を求める', calc([
        (r'OH^2+AH^2=OA^2', '△OAH は ∠H＝90° の直角三角形'),
        (r'OH^2+(3\sqrt2)^2=12^2', ''),
        (r'OH^2+18=144', '(3√2)²＝9×2＝18'),
        (r'OH^2=126', ''),
        (r'OH=\sqrt{126}=3\sqrt{14}', '126＝2×3×3×7 → 3 が 2 つで外へ'),
    ]) + '<div style="display:flex;gap:6mm;justify-content:center;align-items:flex-end">%s%s%s</div>' % (
        figbox(rtri((3 * 1.414, 11.22), ('O', 'H', 'A'), '', BLU, '#bbdefb', k=14, labs=('3√2', 'OH')), 38),
        rladder(126, eq=False), figbox(fig12(2), 50)))
    st3 = step(3, '体積を求める', calc([
        (r'\text{底面積}=6\times6=36', '正方形'),
        (r'\dfrac{1}{3}\times36\times3\sqrt{14}', ''),
        (r'=12\times3\sqrt{14}', '36÷3＝12'),
        (r'=36\sqrt{14}\ (\text{cm}^3)', ''),
    ]))
    return problem([h, st1, st2, st3 + miss(['× 高さを 12（辺 OA の長さ）にする → ○ 高さは底面に垂直な OH', '× AH を 6√2 のまま使う → ○ H は真ん中なので半分の 3√2'])])


# ---------- ⒀ 確率（順番に2枚） ----------
def _fr(a, b):
    def f(x, y):
        return sfrac((x + 12, y), a, b, 12, '#333', weight='normal')
    return f


def judge13(x, y):
    v = Fraction(x, y)
    ok = v <= Fraction(2, 3)
    return (_fr(x, y),), ok


def p13(no='⒀'):
    tr, ok, tot = tree_ordered([1, 2, 3, 4, 5], judge13, cols=3, leafw=60, rh=30)
    h = head('確率', U1 + no, '順番に 2 枚取り出す（戻さない）')
    h += mondai(r'1，2，3，4，5 の5枚のカードを箱に入れて，そこから1枚ずつ合計で2枚取り出します。1枚目に取り出したカードの数を \(x\)，2枚目に取り出したカードの数を \(y\) とするとき，\(\dfrac{x}{y}\) の値が \(\dfrac{2}{3}\) 以下となる確率を求めなさい。ただし，取り出したカードは箱に戻さないものとします。（4点）') + answer(m(r'\dfrac{2}{5}'))
    h += kata(['1 枚目 → 2 枚目 の順番があるので、樹形図は 1 枚目ごとに 4 本ずつ（戻さないので同じ数は出ない）', r'枝ごとに \(\dfrac{x}{y}\) を書いて、\(\dfrac{2}{3}\) 以下か調べる', '○の数 ÷ 全部の数'])
    st1 = step(1, r'\(\dfrac{2}{3}\) 以下かどうかの見分け方', calc([
        (r'x\gt y\ \text{のとき}\ \dfrac{x}{y}\gt1', '分子の方が大きい → 1 より大きい → ×'),
        (r'\dfrac{1}{2},\ \dfrac{1}{3}\ \cdots\ \text{は}\ \dfrac{1}{2}\ \text{以下}', '1/2 より小さい → ○（2/3 より小さい）'),
        (r'\dfrac{3}{5}=\dfrac{9}{15},\quad\dfrac{2}{3}=\dfrac{10}{15}', '通分してくらべる → 3/5 は ○'),
        (r'\dfrac{3}{4}=\dfrac{9}{12},\quad\dfrac{2}{3}=\dfrac{8}{12}', '3/4 の方が大きい → ×'),
    ]))
    st2 = step(2, '樹形図を全部かく（○＝2/3 以下）', '<p>左の数が 1 枚目 x、右の数が 2 枚目 y、その右が \\(\\dfrac{x}{y}\\)。</p>' + '<div style="width:160mm;margin:0 auto">%s</div>' % tr)
    st3 = step(3, '数えて確率を出す', calc([
        (r'\text{全部}=5\times4=%d\ \text{通り}' % tot, '1 枚目 5 通り × 2 枚目 4 通り'),
        (r'\text{○}=%d\ \text{通り}' % ok, '1 のとき 4、2 のとき 3（2/3 は「以下」なので ○）、3 のとき 1'),
        (r'\dfrac{%d}{%d}=\dfrac{2}{5}' % (ok, tot), '4 で約分'),
    ]))
    return problem([h, st1, st2, st3 + miss([r'× \(\dfrac{2}{3}\) ちょうどを数えない → ○「以下」は等しいものもふくむ', '× 全部を 10 通り（組み合わせ）にする → ○ 1 枚目・2 枚目の順番があるので 20 通り'])], nocol=True)


# ---------- ⒁ おうぎ形 − 三角形 ----------
def fig14(stage):
    O, A = (30, 190), (270, 190)
    r = 240
    B = P2(O, r, 45)
    H = (B[0], O[1])
    s = ''
    shade = '<path d="M%.1f %.1f A%d %d 0 0 0 %.1f %.1f Z" fill="#cfd8dc" stroke="none"/>' % (A[0], A[1], r, r, B[0], B[1])
    if stage in (0, 3):
        s += shade
    if stage == 1:
        s += '<path d="M%.1f %.1f L%.1f %.1f A%d %d 0 0 0 %.1f %.1f Z" fill="#fff59d" stroke="none"/>' % (O[0], O[1], A[0], A[1], r, r, B[0], B[1])
    if stage == 2:
        s += poly([O, A, B], '#bbdefb', 'none', 0, 0.9)
    s += line(O, A) + line(O, B) + arcpath(O, r, 0, 45) + line(A, B)
    if stage == 2:
        s += line(B, H, RED, 2.4, '6,3') + rightmark(H, B, O, 9) + L(H, 'H', 0, 14, 14, RED)
        s += L(lerp(B, H, 0.5), '2√2', 22, 0, 15, RED, 'bold')
    s += angmark(O, A, B, 40, '#000', 1.3, label='45°', lsize=14, ldist=56)
    s += L(O, 'O', -12, 4) + L(A, 'A', 10, 8) + L(B, 'B', 4, -12) + L(lerp(O, A, 0.4), '4', 0, 14, 15, BLU, 'bold') + L(lerp(O, B, 0.5), '4', -12, -8, 15, BLU, 'bold')
    return svg(300, 215, s)


def p14(no='⒁'):
    h = head('平面図形', U1 + no, 'おうぎ形から三角形をひく')
    h += mondai('右の図のような，OA＝OB＝4cm，∠AOB＝45° のおうぎ形OABがあります。線分ABをひくとき，かげをつけた部分の面積を求めなさい。（4点）', fig14(0), 54) + answer(m(r'(2\pi-4\sqrt2)\ \text{cm}^2'))
    h += RNI
    h += kata(['かげ ＝ おうぎ形 OAB − △OAB', r'おうぎ形の面積＝\(\pi r^2\times\dfrac{\text{中心角}}{360}\)', '△OAB は、B から OA に垂線 BH をひいて高さを出す（45° の直角三角形）'])
    st1 = step(1, 'おうぎ形の面積', calc([
        (r'\pi\times4^2\times\dfrac{45}{360}', '半径 4、中心角 45°'),
        (r'=16\pi\times\dfrac{1}{8}', '45/360 を約分すると 1/8'),
        (r'=2\pi', ''),
    ]), fig14(1), 56)
    st2 = step(2, '△OAB の面積（高さ BH を出す）', calc([
        (r'BH=\dfrac{4}{\sqrt2}=\dfrac{4\sqrt2}{2}=2\sqrt2', '△OBH は 1：1：√2。斜辺 OB＝4'),
        (r'\triangle OAB=\dfrac{1}{2}\times4\times2\sqrt2', '底辺 OA＝4、高さ BH'),
        (r'=4\sqrt2', ''),
    ]), fig14(2), 56)
    st3 = step(3, 'ひく', calc([(r'2\pi-4\sqrt2\ (\text{cm}^2)', 'おうぎ形 − 三角形')]), fig14(3), 56)
    return problem([h, st1, st2, st3 + miss(['× △OAB を ½×4×4＝8 とする → ○ ∠AOB は 90° ではない。高さは BH＝2√2'])])


# ---------- ⒂ 連続する2つの自然数 ----------
def p15(no='⒂'):
    h = head('2次方程式の利用', U1 + no, '連続する 2 つの自然数')
    h += mondai('連続する2つの自然数があります。それぞれを2乗した数の和が365になるとき，これら2つの自然数を求めなさい。（4点）') + answer('13 と 14')
    h += kata([r'小さい方を \(n\) とすると、大きい方は \(n+1\)', r'\(n^2+(n+1)^2=365\) の式をつくる', '整理して因数分解（かけて −182、たして ＋1 の組）', '自然数だけを答えにする'])
    st1 = step(1, '式をつくって整理する', calc([
        (r'n^2+(n+1)^2=365', ''),
        (r'(n+1)^2=n\times n+n\times1+1\times n+1\times1=n^2+2n+1', '4回かけて展開'),
        (r'n^2+n^2+2n+1=365', ''),
        (r'2n^2+2n-364=0', '365 を左へ移項、1−365＝−364'),
        (r'n^2+n-182=0', '両辺を 2 でわる'),
    ]))
    pairs = '<table class="grid"><tr><th>かけて 182</th><th>2 数の差</th></tr>' + ''.join(
        '<tr><td class="%s">%s</td><td class="%s">%s</td></tr>' % ('y' if d == 1 else '', p, 'y' if d == 1 else '', ('%d ← これ！' % d) if d == 1 else d)
        for p, d in [('1 × 182', 181), ('2 × 91', 89), ('7 × 26', 19), ('13 × 14', 1)]) + '</table>'
    st2 = step(2, 'かけて −182、たして ＋1 の 2 数をさがす', '<p>たして ＋1 → <b>差が 1</b> の組。大きい方が ＋。</p><div style="display:flex;gap:8mm;align-items:center">%s%s</div>%s' % (
        ladder(182, [2, 7]), pairs, calc([
            (r'14\times(-13)=-182,\quad14+(-13)=1', ''),
            (r'(n+14)(n-13)=0', ''),
            (r'n=-14,\ n=13', ''),
        ])))
    st3 = step(3, '自然数を選んで確かめる', '<p>n は自然数 → n＝13。2 つの数は <span class="r">13 と 14</span>。</p>' + calc([(r'13^2+14^2=169+196=365', '確かめ OK')]))
    return problem([h, st1, st2, st3 + miss([r'× \((n+1)^2=n^2+1\) → ○ 4回かけると \(n^2+2n+1\)', '× 13 だけ答える → ○ 聞かれているのは 2 つの自然数'])])


# ---------- ⒃ 相対度数 ----------
def tbl16(hl_col=None):
    rows = [('48〜50', 5, 6, '0.05', '0.10'), ('50〜52', 5, 6, '0.05', '0.10'), ('52〜54', 10, 15, '0.10', '0.25'),
            ('54〜56', 25, 21, '0.25', 'ア'), ('56〜58', 35, 9, '0.35', '0.15'), ('58〜60', 20, 3, '0.20', '0.05')]
    t = '<table class="grid" style="font-size:11pt"><tr><th>階級（回）</th><th>A 度数</th><th>B 度数</th><th>A 相対度数</th><th>B 相対度数</th></tr>'
    for i, (k, a, b, ra, rb) in enumerate(rows):
        y = 'y' if i >= 3 else ''
        if rb == 'ア':
            rb = '<b class="r">ア＝0.35</b>'
        t += '<tr><td class="%s">%s</td><td>%d</td><td>%d</td><td class="%s">%s</td><td class="%s">%s</td></tr>' % (y, k, a, b, y, ra, y, rb)
    t += '<tr><td>合計</td><td>100</td><td>60</td><td>1.00</td><td>1.00</td></tr></table>'
    return t


def p16(no='⒃'):
    h = head('データの活用', U1 + no, '相対度数でくらべる')
    h += mondai('A中学校（100人）とB中学校（60人）の3年男子の反復横とびの結果を度数分布表（表1）と相対度数の表（表2）にまとめました。B中学校の54回以上56回未満の度数は21人です。表2の <b>ア</b> にあてはまる値を書きなさい。また，54回以上とんだ生徒の割合が大きいのはどちらの学校か，表2を用いて，具体的な値を示しながら説明しなさい。（5点）') + answer('ア 0.35，A中学校（説明は下）')
    h += kata(['相対度数 ＝ その階級の度数 ÷ 度数の合計', '人数がちがうときは、相対度数（割合）でくらべる', '54 回以上の階級（黄色）の相対度数をたす'])
    st1 = step(1, 'ア を求める', calc([(r'21\div60=0.35', 'B の 54〜56 の度数 ÷ B の合計')]) + tbl16())
    st2 = step(2, '54 回以上の相対度数をたしてくらべる', calc([
        (r'\text{A}:\ 0.25+0.35+0.20=0.80', '黄色の 3 つの階級'),
        (r'\text{B}:\ 0.35+0.15+0.05=0.55', ''),
        (r'0.80\gt0.55', 'A の方が大きい'),
    ]))
    t = toan(['（ア）0.35', '（説明）54回以上の階級の相対度数の合計は，A中学校が 0.25＋0.35＋0.20＝0.80，B中学校が 0.35＋0.15＋0.05＝0.55 である。', '0.80＞0.55 だから，54回以上とんだ生徒の割合が大きいのは A中学校である。'], '5')
    return problem([h, st1, st2 + miss(['× 度数（人数）の合計でくらべる（A 80 人、B 33 人） → ○ 合計人数がちがうので割合（相対度数）でくらべる', '× 数をくらべずに「A の方が多いから」だけ書く → ○ 0.80 と 0.55 の値を書く']), t], nocol=True)
