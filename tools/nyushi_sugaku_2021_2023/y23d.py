# -*- coding: utf-8 -*-
"""2023 大問2（作図・説明）、大問3（数の性質）、大問4（空間図形）。学校選択と共通のものは unit を変えて使う"""
import math
from kit2 import *

YEL = '#fff59d'


def _S(p):
    return ((p[0] - 180) * 1.6 + 30, (p[1] - 180) * 1.6 + 10)


A21, B21, P21 = _S((303, 316)), _S((265, 240)), _S((218.18, 310.91))
R21 = math.hypot(A21[0] - B21[0], A21[1] - B21[1])


def fig_g21(stage):
    A, B, P = A21, B21, P21
    s = ''
    if stage >= 1:
        s += arc_around(A, R21, P, 30, BLU) + arc_around(B, R21, P, 30, ORG)
        Q2 = (A[0] + B[0] - P[0], A[1] + B[1] - P[1])
        Q2 = (2 * cen(A, B)[0] - P[0], 2 * cen(A, B)[1] - P[1])
        s += arc_around(A, R21, Q2, 22, BLU) + arc_around(B, R21, Q2, 22, ORG) + dot(Q2, 3, '#999') + L(Q2, '×', 12, -4, 13, '#999', 'bold')
        s += line(A, B, '#888', 1.2, '4,3')
    if stage >= 2:
        s += poly([P, A, B], '#ffebee', 'none', 0, 0.7) + line(P, A, RED, 2.2) + line(P, B, RED, 2.2)
        s += dot(P, 5, RED) + L(P, 'P', -14, 4, 16, RED, 'bold')
        s += angmark(P, A, B, 26, RED, 1.6, label='60°', lsize=14, lcolor=RED, at=(P[0] + 60, P[1] - 22))
        ax = arcpath(P, R21 * 0.98, -6, 50, GRN, 2.2, '6,4')
        s += ax
    if stage >= 2:
        s += L(polar(P, R21 * 0.98 + 14, 30), '反時計回り', 22, 0, 12, GRN, 'bold')
    s += dot(A, 4.5) + L(A, 'A', 12, 6, 16) + dot(B, 4.5) + L(B, 'B', -2, -12, 16)
    return svg(345, 260, s)


def g21(no='⑴', unit='大問2'):
    h = head('作図', unit + no, '回転の中心（北極星）を作図する')
    h += mondai('下の図の点Aは，北の夜空にみえる，ある星の位置を表しています。4時間後に観察すると，その星は点Bの位置にありました。北の夜空の星は北極星を回転の中心として1時間に15°だけ反時計回りに回転移動するものとしたときの北極星の位置を点Pとします。このとき，点Pをコンパスと定規を使って作図しなさい。ただし，作図するためにかいた線は，消さないでおきなさい。（5点）', fig_g21(0), 64) + answer('△PAB が正三角形になる点 P（AB の左下側）')
    h += kata(['回転した角度を計算する：15°×4 時間＝60°', '回転では PA＝PB（中心からの距離は変わらない）→ 頂角 60° の二等辺三角形＝正三角形', 'A、B を中心に半径 AB の円をかき、交点のうち反時計回りになる方が P'])
    st1 = step(1, '何度回転したか、P はどんな点かを考える', calc([
        (r'15^\circ\times4=60^\circ', '1 時間に 15°、4 時間分'),
        (r'PA=PB,\ \angle APB=60^\circ', '回転の中心からの距離は変わらない'),
    ]) + '<p>二等辺三角形で頂角が 60° → 底角も (180°−60°)÷2＝60° → <b class="r">正三角形</b>。だから PA＝PB＝AB。</p>')
    st2 = step(2, 'A、B を中心に半径 AB の円をかく', '<p>コンパスを AB の長さに開き、A を中心（青）、B を中心（オレンジ）に弧をかく。交点は 2 つできる。</p>', fig_g21(1), 62)
    st3 = step(3, '反時計回りになる方の交点が P', '<p>P を中心に A から B へ、時計の針と<b>反対向き</b>（緑の矢印）に回る方を選ぶ。もう 1 つの交点（×）は時計回りになるので ちがう。</p>', fig_g21(2), 62)
    return problem([h, st1, st2, st3 + miss(['× AB の垂直二等分線だけをかく → ○ P は線の上のどこか 1 点。正三角形になる点まで決める', '× 2 つの交点の両方に P をかく → ○ 反時計回りになる方だけ', '× 作図の線を消す → ○ 消さない'])], nocol=True)


def g22(no='⑵', unit='大問2'):
    h = head('文字式の説明', unit + no, '2 桁の数と入れかえた数の和')
    h += mondai('2桁の自然数Xと，Xの十の位の数と一の位の数を入れかえてできる数Yについて，XとYの和は11の倍数になります。その理由を，文字式を使って説明しなさい。（6点）') + answer('下の「答案」')
    h += kata(['十の位を a、一の位を b として、X＝10a＋b、Y＝10b＋a と表す', 'X＋Y を計算して 11×（整数）の形にする', '「a＋b は整数だから」と書いてしめくくる'])
    tb = ('<table class="grid" style="font-size:12pt;text-align:center"><tr><th></th><th>十の位</th><th>一の位</th><th>式</th><th>例（X＝37）</th></tr>'
          '<tr><td>X</td><td class="y"><b style="color:%s">a</b></td><td><b style="color:%s">b</b></td><td>10a＋b</td><td>10×3＋7＝37</td></tr>'
          '<tr><td>Y</td><td><b style="color:%s">b</b></td><td class="y"><b style="color:%s">a</b></td><td>10b＋a</td><td>10×7＋3＝73</td></tr></table>') % (RED, BLU, BLU, RED)
    st1 = step(1, 'X と Y を文字で表す', tb + '<p class="g">十の位の数は 10 倍してたす（37 は 10 が 3 こと 1 が 7 こ）。</p>')
    st2 = step(2, 'たして 11 でくくる', calc([
        (r'X+Y=(10a+b)+(10b+a)', ''),
        (r'=10a+a+b+10b', '同じ文字を集める'),
        (r'=11a+11b', ''),
        (r'=11(a+b)', '11 でくくる（分配法則の逆）'),
    ]) + '<p>例：37＋73＝110＝11×10（a＋b＝3＋7＝10）</p>')
    t = toan(['十の位の数を a，一の位の数を b とすると，',
              'X＝10a＋b，Y＝10b＋a と表される。',
              'X＋Y＝(10a＋b)＋(10b＋a)＝11a＋11b＝11(a＋b)',
              'a＋b は整数だから，11(a＋b) は 11 の倍数である。',
              'したがって，X と Y の和は 11 の倍数になる。'], '6')
    return problem([h, st1, st2 + miss(['× Y を ba と書く（b×a の意味になる） → ○ 10b＋a', '× 「a＋b は整数だから」を書かない → ○ 11×（整数）であることを言って終わる']), t])


# ---------- 大問3 ----------
FIN = {2: '2', 4: '2×2', 5: '5', 8: '2×2×2', 10: '2×5', 16: '2×2×2×2', 20: '2×2×5', 25: '5×5', 32: '2×2×2×2×2'}


def d31(no='⑴', unit='大問3'):
    h = head('数の性質', unit + no, '有限小数になる分母')
    tbq = '<table class="grid" style="font-size:10.5pt;text-align:center"><tr><th>n</th>%s</tr><tr><th>\\(\\dfrac{1}{n}\\)</th>%s</tr></table>' % (
        ''.join('<td>%d</td>' % k for k in range(2, 11)),
        ''.join('<td>%s</td>' % v for v in ['0.5', '0.333…', '0.25', '0.2', '0.1666…', '0.142857…', '0.125', '0.111…', '0.1']))
    h += mondai('2以上の自然数 n の逆数 \\(\\dfrac{1}{n}\\) の値を小数で表した表があります。' + tbq +
                'Bさん「だけど，この表の中の偶数でも，n＝ ア のときは無限小数になっているよ。」<br>Aさん「n が2桁の奇数のときも，n＝ イ という反例があるよ。」<br>Bさん「有限小数になるのは，2，4，5，8，10，16，20， イ ，32，…」<br>'
                'ア，イにあてはまる数を求めなさい。（4点）') + answer('ア 6，イ 25')
    h += kata(['ア：表の偶数（2, 4, 6, 8, 10）で、終わらない（…がつく）ものをさがす', 'イ：有限小数になる数を素因数分解 → 2 と 5 だけでできている', '20 と 32 の間で、2 と 5 だけでできている数をさがす'])
    tb1 = ('<table class="grid" style="font-size:11.5pt;text-align:center"><tr><th>n（偶数）</th><td>2</td><td>4</td><td class="y"><b class="r">6</b></td><td>8</td><td>10</td></tr>'
           '<tr><th>1/n</th><td>0.5</td><td>0.25</td><td class="y">0.1666…</td><td>0.125</td><td>0.1</td></tr>'
           '<tr><th></th><td>有限</td><td>有限</td><td class="y"><b class="r">無限</b></td><td>有限</td><td>有限</td></tr></table>').replace('1/n', r'\(\dfrac{1}{n}\)')
    st1 = step(1, 'ア：偶数なのに無限小数', tb1)
    tb2 = '<table class="grid" style="font-size:11pt;text-align:center"><tr><th>有限小数の n</th><th>素因数分解</th></tr>%s</table>' % ''.join(
        '<tr><td%s>%s</td><td%s>%s</td></tr>' % ((' class="y"', '<b class="r">%d</b>' % k, ' class="y"', v) if k == 25 else ('', k, '', v)) for k, v in FIN.items())
    st2 = step(2, 'イ：素因数分解すると「2 と 5 だけ」', '<div style="display:flex;gap:5mm;align-items:center"><div style="flex:none">' + tb2 + '</div><div>'
               + '<p>どれも <b style="color:%s">2</b> と <b style="color:%s">5</b> だけのかけ算。20 と 32 の間で 2・5 だけでできる数は <b class="r">25＝5×5</b>（21＝3×7、22＝2×11、24＝2×2×2×3 などは ×）。</p></div></div>' % (BLU, ORG)
               + calc([(r'\dfrac{1}{25}=0.04', 'わり切れる → 有限小数。25 は 2 桁の奇数')]))
    return problem([h, st1, st2 + miss(['× イ＝15 → ○ 15＝3×5 で 3 がまじる。1/15＝0.0666… は無限小数', '× ア＝9 → ○ 9 は奇数'])])


def d32(no='⑵', unit='大問3'):
    h = head('数の性質', unit + no, '循環小数の小数第50位')
    h += mondai(r'\(\dfrac{1}{7}\) の値を小数で表したときの小数第50位の数を求めなさい。（4点）') + answer('4')
    h += kata([r'\(\dfrac{1}{7}\) をわり算して、くり返す数字のまとまりを見つける（142857 の 6 こ）', '50 を 6 でわって、何まとまりと何こ余るかを出す', '余りの数だけ、まとまりの頭から数える'])
    blk = ''
    digs = '142857'
    for g in range(3):
        blk += '<span style="display:inline-block;border:2px solid %s;border-radius:6px;padding:0 2mm;margin-right:1.5mm;background:%s">%s</span>' % (BLU, '#e3f2fd', ''.join(
            '<span style="display:inline-block;width:5.5mm;text-align:center">%s<br><small style="color:#888;font-size:7pt">%d</small></span>' % (d, g * 6 + i + 1) for i, d in enumerate(digs)))
    st1 = step(1, 'くり返しのまとまりを見つける', calc([(r'\dfrac{1}{7}=0.142857\,142857\,142857\cdots', '1÷7 を筆算すると 1, 4, 2, 8, 5, 7 がくり返す')])
               + '<p style="font-size:13pt">0. %s …</p><p class="g">小さい数字は「小数第何位か」。6 こで 1 まとまり。</p>' % blk)
    last = ('<span style="display:inline-block;border:2px solid %s;border-radius:6px;padding:0 2mm;background:#ffebee">'
            '<span style="display:inline-block;width:5.5mm;text-align:center">1<br><small style="font-size:7pt">49</small></span>'
            '<span style="display:inline-block;width:5.5mm;text-align:center;background:#ffcdd2;border-radius:3px"><b class="r">4</b><br><small style="font-size:7pt">50</small></span>'
            '<span style="display:inline-block;width:5.5mm;text-align:center;color:#aaa">2<br><small style="font-size:7pt">51</small></span></span>') % RED
    st2 = step(2, '50 番目は何まとまり目の何番目か', calc([
        (r'50\div6=8\ \text{あまり}\ 2', '6×8＝48、50−48＝2'),
    ]) + '<p>8 まとまり（48 こ）で小数第48位まで終わり、そのあとの 2 番目が小数第50位。</p>'
        + '<p style="font-size:13pt">142857 × 8 まとまり → %s</p>' % last
        + '<p>まとまりの 2 番目は <b class="r">4</b>。</p>')
    return problem([h, st1, st2 + miss(['× 余り 2 を「2」と答える → ○ 余りは「何番目か」。2 番目の数字は 4', '× 50÷6 の商 8 番目の数字を答える → ○ 使うのは余り'])])


# ---------- 大問4 直方体 ----------
def box_pts(o=(40, 300), w=150, hgt=225, dx=70, dy=-50):
    """E 前左下。上面 ABCD（A 前左、B 前右、C 後右、D 後左）"""
    E = o
    F = (o[0] + w, o[1])
    A = (o[0], o[1] - hgt)
    B = (F[0], F[1] - hgt)
    H = (E[0] + dx, E[1] + dy)
    G = (F[0] + dx, F[1] + dy)
    D = (A[0] + dx, A[1] + dy)
    C = (B[0] + dx, B[1] + dy)
    return dict(A=A, B=B, C=C, D=D, E=E, F=F, G=G, H=H)


def boxdraw(P, labs=True):
    s = ''
    for a, b in ['AB', 'BC', 'CD', 'DA', 'EF', 'FG', 'AE', 'BF', 'CG']:
        s += line(P[a], P[b], '#000', 1.5)
    for a, b in ['EH', 'HG', 'DH']:
        s += line(P[a], P[b], '#000', 1.1, '5,4')
    if labs:
        off = dict(A=(-12, -4), B=(4, -12), C=(12, -6), D=(-4, -12), E=(-12, 8), F=(10, 12), G=(13, 6), H=(-12, -6))
        for k, (dx, dy) in off.items():
            s += L(P[k], k, dx, dy, 14)
    return s


def BX():
    P = box_pts()
    P['I'] = lerp(P['A'], P['E'], 4 / 6)
    return P


def fig4(stage, t=None):
    P = BX()
    s = ''
    if stage == 'cut':
        Pp = lerp(P['B'], P['F'], 4 / 6)
        s += poly([P['I'], Pp, P['C'], P['D']], '#ffcdd2', RED, 2, 0.75)
        s += poly([P['I'], P['E'], P['F'], Pp], '#fff59d', 'none', 0, 0.5)
    s += boxdraw(P)
    s += dot(P['I'], 4) + L(P['I'], 'I', -12, 0)
    if t is not None:
        Pp = lerp(P['B'], P['F'], t / 6)
        s += dot(Pp, 4.5, RED) + L(Pp, 'P', 12, 2, 14, RED, 'bold')
        if stage == 'path':
            s += line(P['I'], Pp, RED, 2.6) + line(Pp, P['G'], RED, 2.6)
        if stage == 'tri':
            s += poly([P['A'], Pp, P['C']], '#bbdefb', BLU, 2.2, 0.6)
    if stage == 0:
        s += dim(P['A'], P['I'], '4cm', 14, BLU, 13, toward=(-1, 0)) + dim(P['A'], P['B'], '4cm', 14, '#333', 13, toward=(0, -1))
        s += dim(P['F'], P['G'], '4cm', 12, '#333', 13, toward=(1, 1)) + dim(P['B'], P['F'], '6cm', 30, '#333', 13, toward=(1, 0))
    if stage == 'cut':
        s += dim(P['A'], P['I'], '4', 14, BLU, 13, toward=(-1, 0)) + dim(P['I'], P['E'], '2', 14, BLU, 13, toward=(-1, 0))
    return svg(290, 330, s)


def net41(stage):
    k = 30
    x0, y0 = 30, 30
    Pt = lambda x, y: (x0 + x * k, y0 + y * k)
    A, B, C = Pt(0, 0), Pt(4, 0), Pt(8, 0)
    E, F, G = Pt(0, 6), Pt(4, 6), Pt(8, 6)
    I = Pt(0, 4)
    s = poly([A, B, F, E], '#e3f2fd', '#000', 1.6) + poly([B, C, G, F], '#e8f5e9', '#000', 1.6)
    s += L(A, 'A', -10, -6) + L(B, 'B', 0, -10) + L(C, 'C', 10, -6) + L(E, 'E', -10, 10) + L(F, 'F', 0, 14) + L(G, 'G', 10, 10)
    s += dot(I, 4) + L(I, 'I', -12, 0)
    s += dim(A, B, '4', 14, '#333', 13, toward=(0, -1)) + dim(B, C, '4', 14, '#333', 13, toward=(0, -1))
    s += dim(A, I, '4', 26, BLU, 13, toward=(-1, 0)) + dim(I, E, '2', 26, BLU, 13, toward=(-1, 0))
    if stage >= 1:
        Pp = Pt(4, 5)
        s += line(I, G, RED, 2.6) + dot(Pp, 5, RED) + L(Pp, 'P', 12, -8, 15, RED, 'bold')
    if stage >= 2:
        K, Q = Pt(8, 4), Pt(4, 4)
        s += line(I, K, ORG, 1.6, '5,3') + dot(Q, 3.5, ORG) + L(Q, 'Q', -11, -8, 13, ORG, 'bold') + L(K, 'K', 12, 0, 13, ORG, 'bold')
        s += line(K, G, ORG, 3) + line(Q, Pp, ORG, 3)
        s += L(cen(K, G), '2', 12, 0, 14, ORG, 'bold') + L(cen(Q, Pp), '1', 10, 0, 14, ORG, 'bold')
        s += dim(B, Q, '4', 16, GRN, 13, toward=(1, 0))
    return svg(310, 250, s)


def d41(no='⑴', unit='大問4'):
    h = head('空間図形', unit + no, '展開図で最短の長さ')
    h += mondai('1辺の長さが4cmの正方形を底面とし，高さが6cmの直方体ABCD－EFGHがあり，辺AE上にAI＝4cmとなる点Iをとります。点Pが頂点Bを出発して毎秒1cmの速さで辺BF上を頂点Fまで動くとき，IP＋PGの長さが最も短くなるのは，点Pが頂点Bを出発してから何秒後か求めなさい。（4点）', fig4(0), 56) + answer('5秒後')
    h += kata(['IP と PG が通る 2 つの面（ABFE と BFGC）を平らに広げる（展開図）', '展開図で I と G をまっすぐ結んだ線が いちばん短い。BF との交点が P', '相似（同じ形の三角形）で BP の長さを出す。BP＝秒数'])
    st1 = step(1, '立体で、I→P→G の道を見る', '<p>P は辺 BF の上。I から面 ABFE を通って P、P から面 BFGC を通って G へ行く。</p>', fig4('path', 3), 56)
    st2 = step(2, '2 つの面を平らに広げ、I と G をまっすぐ結ぶ', '<p>面 ABFE（青）と面 BFGC（緑）を BF でつないで広げる。折れ線より<b>まっすぐな線がいちばん短い</b>。</p>', net41(1), 74)
    st3 = step(3, '相似で BP を求める', '<p>I から右にまっすぐ線をひき（Q、K）、2 つの直角三角形 △IQP と △IKG をくらべる（同じ形）。</p>' + calc([
        (r'IK=8,\ KG=6-4=2', 'K は CG 上で、CK＝4'),
        (r'IQ=4\ \text{は}\ IK=8\ \text{の半分}', 'BF は真ん中'),
        (r'QP=KG\times\dfrac{1}{2}=2\times\dfrac{1}{2}=1', '同じ形なので長さも半分'),
        (r'BP=BQ+QP=4+1=5', 'BQ＝AI＝4'),
        (r'5\div1=5\ \text{秒後}', '毎秒 1cm'),
    ]), net41(2), 74)
    return problem([h, st1, st2, st3 + miss(['× BP＝4（I と同じ高さ）にする → ○ まっすぐ結ぶと BF を 5 のところで通る', '× 立体の図のまま I と G を結ぶ → ○ 面を広げた展開図で結ぶ'])])


def two42():
    k = 26
    s = ''
    for i, (nm, fill) in enumerate([('A', '#bbdefb'), ('C', '#ffe0b2')]):
        x0 = 30 + i * 170
        B, X, Pp = (x0, 40), (x0 + 4 * k, 40), (x0, 40 + 3.2 * k)
        s += poly([B, X, Pp], fill, '#000', 1.8, 0.8) + rightmark(B, X, Pp, 10)
        s += L(B, 'B', -10, -6, 15) + L(X, nm, 10, -6, 15) + L(Pp, 'P', -10, 8, 15)
        s += tick(B, X, 1, RED) + tick(B, Pp, 2, GRN)
        s += L(cen(B, X), '4cm', 0, -16, 13, RED, 'bold')
    s += text((185, 85), '≡', 26, '#000', 'middle', 'bold')
    return svg(360, 140, s)


def d42(no='⑵', unit='大問4'):
    h = head('証明', unit + no, '二等辺三角形であることの証明')
    h += mondai('頂点Bを出発した後の点Pについて，△APCは二等辺三角形になることを証明しなさい。（6点）', fig4('tri', 2.6), 52) + answer('下の「証明」')
    h += kata(['AP＝CP を言えばよい → AP と CP をふくむ △ABP と △CBP の合同を言う', '2 つの三角形をぬき出し、向きをそろえて並べる', '合同 → AP＝CP → 二等辺三角形'])
    st1 = step(1, '2 つの三角形をぬき出し、向きをそろえて並べる', two42()
               + '<p><span class="r">｜</span> AB＝CB（底面の正方形の辺）　<span style="color:%s">｜｜</span> BP は共通　∠ABP＝∠CBP＝90°（直方体の側面は長方形）</p>' % GRN)
    pf = ('<div class="pf">△ABP と △CBP において<br>'
          'AB＝CB　<span class="rs">（正方形ABCDの辺）</span>　…<span class="no">①</span><br>'
          'BP＝BP　<span class="rs">（共通）</span>　…<span class="no">②</span><br>'
          '∠ABP＝∠CBP＝90°　<span class="rs">（直方体の側面は長方形）</span>　…<span class="no">③</span><br>'
          '①，②，③より<span class="rs">（2組の辺とその間の角がそれぞれ等しい）</span><br>'
          '△ABP≡△CBP<br>'
          '合同な図形の対応する辺は等しいので　AP＝CP<br>'
          'したがって，△APC は二等辺三角形である。</div>')
    st2 = step(2, '証明のテンプレに入れる', pf)
    return problem([h, st1, st2 + miss(['× △ABP≡△CBP で終わる → ○ 最後に「AP＝CP だから二等辺三角形」まで書く', '× ∠ABP＝90° の理由を書かない → ○（直方体の側面は長方形）'])])


def side_view(stage):
    """面 AEHD を正面から見た図（たて 6、横 4）"""
    k = 26
    x0, y0 = 40, 26
    Pt = lambda x, y: (x0 + x * k, y0 + y * k)
    A, D, E, H = Pt(0, 0), Pt(4, 0), Pt(0, 6), Pt(4, 6)
    I = Pt(0, 4)
    s = ''
    s += poly([A, I, D], '#bbdefb', 'none', 0, 0.8) + poly([I, E, H, D], '#ffe0b2', 'none', 0, 0.8)
    s += poly([A, D, H, E], 'none', '#000', 1.6) + line(I, D, RED, 2.6)
    s += L(A, 'A', -10, -4) + L(D, 'D', 10, -4) + L(E, 'E', -10, 8) + L(H, 'H', 10, 8) + L(I, 'I', -10, 0)
    s += dim(A, I, '4', 22, BLU, 13, toward=(-1, 0)) + dim(I, E, '2', 22, BLU, 13, toward=(-1, 0))
    s += dim(A, D, '4', 14, '#333', 13, toward=(0, -1)) + dim(D, H, '6', 16, '#333', 13, toward=(1, 0))
    if stage >= 1:
        s += L(cen(A, I, D), '32', -6, 6, 13, BLU, 'bold') + L(cen(I, E, H, D), '台形', 0, 10, 13, ORG, 'bold')
    if stage >= 2:
        s += dim(I, D, '4√2', 12, RED, 13, toward=(1, 1))
    return svg(220, 215, s)


def d43(no='⑶', unit='大問4'):
    h = head('空間図形', unit + no, '切り口で分けた立体の表面積')
    h += mondai('頂点Bを出発してから4秒後の点Pについて，3点I，P，Cを通る平面で直方体を切ったときにできる2つの立体のうち，体積が大きい方の立体の表面積を求めなさい。（6点）', fig4('cut', 4), 52) + answer(m(r'80+16\sqrt2\ \text{cm}^2'))
    h += SANHEI
    h += kata(['4 秒後は BP＝4。I と P は同じ高さ → 切り口は I、P、C、D を通る長方形', '横（面 AEHD の向き）から見た図で、2 つの立体の体積をくらべる', '大きい方の立体の面を 1 枚ずつ平らにして面積をたす'])
    st1 = step(1, '切り口を見つける', calc([(r'BP=1\times4=4\ \text{cm}', '4 秒後。PF＝6−4＝2')])
               + '<p>AI＝BP＝4 なので IP∥AB∥DC。切り口の平面は D も通る → 切り口は<b class="r">長方形 IPCD</b>（赤）。</p>', fig4('cut', 4), 54)
    st2 = step(2, '横から見て、体積の大きい方を決める', calc([
        (r'\text{上の立体}=\dfrac{1}{2}\times4\times4\times4=32', '△AID（青）× 奥行き 4'),
        (r'\text{全体}=4\times4\times6=96', ''),
        (r'\text{下の立体}=96-32=64', '大きいのは下（オレンジ）'),
    ]), side_view(1), 52)
    faces = [('台形 IEHD', r'\dfrac{(2+6)\times4}{2}=16', '前と後ろの 2 枚 → 32'),
             ('長方形 EFGH（底面）', r'4\times4=16', ''),
             ('長方形 IEFP', r'2\times4=8', 'IE＝2'),
             ('長方形 DHGC', r'6\times4=24', ''),
             ('長方形 IPCD（切り口）', r'4\sqrt2\times4=16\sqrt2', 'ID は △AID の斜辺')]
    tb = '<table class="grid" style="font-size:11.5pt"><tr><th>面</th><th>面積</th><th></th></tr>%s</table>' % ''.join(
        '<tr><td>%s</td><td>\\(%s\\)</td><td>%s</td></tr>' % f for f in faces)
    st3 = step(3, '切り口 ID の長さ（三平方の定理）', calc([
        (r'ID^2=AI^2+AD^2=4^2+4^2=32', '△AID は ∠A＝90°'),
        (r'ID=\sqrt{32}=4\sqrt2', '32＝2×2×2×2×2'),
    ]) + rladder(32), side_view(2), 52)
    st4 = step(4, '面を 1 枚ずつたす', tb + calc([
        (r'32+16+8+24+16\sqrt2', ''),
        (r'=80+16\sqrt2\ (\text{cm}^2)', '√ のある数とない数は まとめられない'),
    ]))
    return problem([h, st1, st2, st3, st4 + miss(['× 台形を 1 枚しか数えない → ○ 前と後ろの 2 枚', '× 切り口の面を入れ忘れる → ○ 切ってできた面 IPCD も表面', r'× \(96\sqrt2\) のようにまとめる → ○ 80 と \(16\sqrt2\) は別の数'])])
