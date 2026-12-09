# -*- coding: utf-8 -*-
"""2024 学力検査 大問1 ⑽〜⒃"""
from kit import *

# ---------- ⑽ 円を10等分 ----------
_c, _r = (175, 150), 105
NM10 = 'ABCDEFGHIJ'
PT10 = {n: P2(_c, _r, 90 + 36 * i) for i, n in enumerate(NM10)}


def fig10(stage):
    P = PT10
    A, B, E, H = P['A'], P['B'], P['E'], P['H']
    K = inter(A, E, B, H)
    s = ''
    if stage == 3:
        s += poly([K, B, E], '#fff3c4', 'none', 0, 0.9)
    s += circle(_c, _r)
    if stage == 1:
        s += arcpath(_c, _r, 234, 342, RED, 4.5)
    if stage == 2:
        s += arcpath(_c, _r, 90, 126, BLU, 4.5)
    for n, p in P.items():
        s += dot(p, 3)
        q = P2(_c, _r + 15, 90 + 36 * NM10.index(n))
        s += text(q, n, 14)
    s += line(A, E) + line(E, H) + line(A, H) + line(B, E) + line(B, H)
    if stage == 0:
        s += angmark(K, A, H, 18, '#000', 1.4, label='x', lsize=16, at=(300, 30))
    if stage >= 1:
        s += angmark(B, H, E, 30, RED, 1.8, fill='#ef9a9a', label='① 54°\n弧EH は 3 つ分', lsize=13, lcolor=RED, at=(52, 40))
    if stage >= 2:
        s += angmark(E, A, B, 34, BLU, 1.8, fill='#90caf9', label='② 18°\n弧AB は 1 つ分', lsize=13, lcolor=BLU, at=(48, 290))
    if stage >= 3:
        s += angmark(K, B, E, 16, GRN, 1.8, fill='#a5d6a7', label='③ 108°\n180−54−18', lsize=13, lcolor=GRN, at=(70, 175))
        s += angmark(K, A, H, 16, ORG, 2, fill='#ffcc80', label='④ x＝108°\n③と対頂角', lsize=13, lcolor=ORG, at=(305, 40))
    s += dot(K, 3) + L(K, 'K', 10, 10, 13)
    return svg(360, 300, s, cls='fig angfig')


def p10(no='⑽'):
    h = head('円', U1 + no, '円周を 10 等分した点と円周角')
    h += mondai('右の図のように，円周の長さを10等分する点A〜Jがあります。△AEHと△BEHをつくり，辺AEと辺BHとの交点をKとするとき，∠AKH の大きさ \\(x\\) を求めなさい。（4点）', fig10(0), 66) + answer('108°')
    h += ENSHU
    h += kata(['弧 1 つ分の中心角は 360°÷10＝36° → 円周角は半分の 18°', '弧が何個分かを数えて、円周角を出す', '△KBE の内角の和から ∠BKE。∠AKH はその対頂角'])
    st1 = step(1, '① ∠HBE（弧 EH に対する円周角）', calc([
        (r'360^\circ\div10=36^\circ', '弧 1 つ分の中心角'),
        (r'36^\circ\div2=18^\circ', '弧 1 つ分の円周角'),
        (r'\angle HBE=18^\circ\times3=54^\circ', '弧 EH は E→F→G→H の 3 つ分'),
    ]), fig10(1), 70)
    st2 = step(2, '② ∠AEB（弧 AB に対する円周角）', calc([(r'\angle AEB=18^\circ\times1=18^\circ', '弧 AB は 1 つ分')]), fig10(2), 70)
    st3 = step(3, '③ △KBE の内角 → ④ x', calc([
        (r'\angle BKE=180^\circ-54^\circ-18^\circ=108^\circ', '三角形の内角の和は 180°'),
        (r'x=\angle AKH=\angle BKE=108^\circ', '対頂角は等しい'),
    ]), fig10(3), 70)
    return problem([h, st1, st2, st3 + miss(['× 弧 1 つ分を 36° のまま円周角に使う → ○ 円周角は中心角の半分の 18°', '× 72°（54°＋18°）を答える → ○ 180° からひく'])])


# ---------- ⑾ 平行四辺形の面積 ----------
def fig11(stage):
    A, D = (90, 30), (290, 30)
    B, C = (30, 180), (230, 180)
    E, F = lerp(A, D, 0.5), lerp(C, D, 0.5)
    s = ''
    if stage >= 1:
        s += poly([A, B, E], '#bbdefb', 'none', 0, 0.8) + poly([B, C, F], '#c8e6c9', 'none', 0, 0.8) + poly([D, E, F], '#ffe082', 'none', 0, 0.9)
    if stage >= 2:
        s += poly([E, B, F], '#ffcdd2', 'none', 0, 0.8)
    s += poly([A, B, C, D]) + line(B, E) + line(B, F) + line(E, F)
    s += tick(A, E, 1) + tick(E, D, 1) + tick(C, F, 2) + tick(F, D, 2)
    if stage >= 1:
        s += L(((A[0] + B[0] + E[0]) / 3, (A[1] + B[1] + E[1]) / 3), '2', 0, 0, 16, BLU, 'bold')
        s += L(((B[0] + C[0] + F[0]) / 3, (B[1] + C[1] + F[1]) / 3), '2', 0, 0, 16, GRN, 'bold')
        s += L(((D[0] + E[0] + F[0]) / 3, (D[1] + E[1] + F[1]) / 3), '1', 0, 0, 15, ORG, 'bold')
    if stage >= 2:
        s += L(((E[0] + B[0] + F[0]) / 3, (E[1] + B[1] + F[1]) / 3), '3', 0, 0, 17, RED, 'bold')
    s += L(A, 'A', -6, -10) + L(D, 'D', 8, -8) + L(B, 'B', -10, 8) + L(C, 'C', 8, 10) + L(E, 'E', 0, -10) + L(F, 'F', 12, 0)
    return svg(320, 200, s)


def p11(no='⑾'):
    h = head('平面図形', U1 + no, '平行四辺形の中の三角形の面積')
    h += mondai('右の図のような平行四辺形ABCDがあり，辺AD，CDの中点をそれぞれE，Fとします。このとき，△EBF の面積は △DEF の面積の何倍になるか求めなさい。（4点）', fig11(0), 58) + answer('3 倍')
    h += kata(['平行四辺形の面積を 8 とおく（あとで分けやすい数）', '△ABE、△BCF、△DEF の面積を出す', '△EBF ＝ 平行四辺形 − まわりの 3 つ'])
    st1 = step(1, 'まわりの 3 つの三角形', calc([
        (r'\triangle ABE=\dfrac{1}{2}\times\dfrac{1}{2}\times8=2', '底辺 AE は AD の半分、高さは平行四辺形と同じ'),
        (r'\triangle BCF=\dfrac{1}{2}\times\dfrac{1}{2}\times8=2', '底辺 CF は CD の半分'),
        (r'\triangle ACD=4\ \to\ \triangle DEF=\dfrac{1}{4}\times4=1', 'DE、DF がそれぞれ半分 → ½×½＝¼'.replace('½×½＝¼', '半分の半分')),
    ]), fig11(1), 62)
    st2 = step(2, '△EBF を求めて、くらべる', calc([
        (r'\triangle EBF=8-2-2-1=3', '全体からまわりをひく'),
        (r'3\div1=3\ (\text{倍})', '△DEF は 1'),
    ]), fig11(2), 62)
    return problem([h, st1, st2 + miss(['× △EBF を平行四辺形の半分（4）と考える → ○ まわりの三角形をひいて求める'])])


# ---------- ⑿ 度数分布表 ----------
def p12(no='⑿'):
    h = head('データの活用', U1 + no, '度数分布表を読みとる')
    tb0 = ('<table class="grid" style="font-size:10.5pt"><tr><th>冊数</th><th>度数</th></tr>'
           + ''.join('<tr><td>%s</td><td>%d</td></tr>' % (k, v) for k, v in [('0〜4', 2), ('4〜8', 3), ('8〜12', 4), ('12〜16', 8), ('16〜20', 3)]) + '<tr><td>合計</td><td>20</td></tr></table>')
    h += mondai('右の表は，あるクラスの生徒20人が，2学期に借りた本の冊数を，度数分布表に表したものです。この表から読みとることができる内容として正しいものを，次のア〜エの中から一つ選び，その記号を書きなさい。（4点）<br>'
                'ア　中央値は8冊以上12冊未満の階級にある。<br>イ　8冊以上12冊未満の階級の相対度数は4である。<br>ウ　最頻値は8である。<br>エ　12冊以上16冊未満の階級の累積相対度数は0.85である。', tb0, 34) + answer('エ')
    h += koushiki('ことばの意味', '<p><b>中央値</b>：真ん中の値（20 人なら 10 番目と 11 番目）　<b>相対度数</b>＝度数÷合計</p>'
                  '<p><b>最頻値</b>：度数がいちばん多い階級の<b>階級値</b>（まん中の値）　<b>累積相対度数</b>：その階級までの相対度数の合計（累積度数÷合計）</p>')
    tb = ('<table class="grid"><tr><th>冊数（以上〜未満）</th><th>度数</th><th>累積度数</th><th>相対度数</th><th>累積相対度数</th></tr>'
          '<tr><td>0〜4</td><td>2</td><td>2</td><td>0.10</td><td>0.10</td></tr>'
          '<tr><td>4〜8</td><td>3</td><td>5</td><td>0.15</td><td>0.25</td></tr>'
          '<tr><td>8〜12</td><td>4</td><td>9</td><td>0.20</td><td>0.45</td></tr>'
          '<tr><td class="y">12〜16</td><td class="y">8</td><td class="y">17</td><td class="y">0.40</td><td class="y"><b class="r">0.85</b></td></tr>'
          '<tr><td>16〜20</td><td>3</td><td>20</td><td>0.15</td><td>1.00</td></tr></table>')
    st1 = step(1, '累積度数・相対度数の表をつくる', tb + '<p class="g">累積度数：上から順にたす（2, 2＋3＝5, 5＋4＝9, 9＋8＝17 …）</p>')
    st2 = step(2, 'ア〜エを 1 つずつ確かめる', calc([
        (r'\text{ア}:\ 10,\ 11\ \text{番目は}\ 12\sim16\ \text{の階級}', '9 番目までが 8〜12 → ×'),
        (r'\text{イ}:\ 4\div20=0.20', '4 は度数。相対度数は 0.20 → ×'),
        (r'\text{ウ}:\ \text{最頻値}=\dfrac{12+16}{2}=14', 'いちばん多い 12〜16 の階級値 → ×'),
        (r'\text{エ}:\ 17\div20=0.85', '○'),
    ]))
    return problem([h, st1, st2 + miss(['× ウ（最頻値＝8）→ ○ 最頻値は度数がいちばん多い階級（12〜16）の階級値 14', '× イ → ○ 4 は度数（人数）。相対度数は割合'])], nocol=True)


# ---------- ⒀ さいころ ----------
def dice13():
    ok = {(1, 4), (2, 1), (3, 5), (4, 2), (5, 6), (6, 3)}
    t = '<table class="grid" style="font-size:11pt"><tr><th>大 x ＼ 小 y</th>' + ''.join('<th>%d</th>' % y for y in range(1, 7)) + '</tr>'
    for x in range(1, 7):
        t += '<tr><th>%d</th>' % x
        for y in range(1, 7):
            v = 10 * x + y
            if (x, y) in ok:
                t += '<td class="y">%d<br><b class="r">＝7×%d ○</b></td>' % (v, v // 7)
            else:
                t += '<td class="gr">%d</td>' % v
        t += '</tr>'
    return t + '</table>'


def p13(no='⒀'):
    h = head('確率', U1 + no, 'さいころ 2 つ：表をかく')
    h += mondai(r'1から6までの目が出る大小2つのさいころを1回投げて，大きいさいころの出た目の数を \(x\)，小さいさいころの出た目の数を \(y\) とします。このとき，\(10x+y\) が7の倍数になる確率を求めなさい。（4点）') + answer(m(r'\dfrac{1}{6}'))
    h += kata(['さいころ 2 つは 6×6＝36 マスの表をかく', r'マスに \(10x+y\)（x が十の位、y が一の位の 2 けたの数）を書く', '7 の倍数（7, 14, 21, 28, 35, 42, 49, 56, 63）に○'])
    st1 = step(1, '表をかいて 7 の倍数をさがす', '<p>たとえば x＝1, y＝4 なら 10×1＋4＝14。</p>' + dice13())
    st2 = step(2, '確率', calc([
        (r'\text{○}=6\ \text{マス},\quad\text{全部}=36\ \text{マス}', '各行に 1 つずつ'),
        (r'\dfrac{6}{36}=\dfrac{1}{6}', '6 で約分'),
    ]))
    return problem([h, st1, st2 + miss(['× 10x＋y を x＋y と計算する → ○ 10x＋y は 2 けたの数（十の位が x）', '× 63 を見落とす'])], nocol=True)


# ---------- ⒁ 回転体（中が空洞の円柱） ----------
def fig14(stage):
    s = ''
    if stage == 0 or stage == 1:
        A, B, C, D = (40, 40), (40, 180), (140, 180), (140, 40)
        lx = 190
        s += poly([A, B, C, D], '#fff59d' if stage else 'none', '#000', 1.8, 0.6) + line((lx, 20), (lx, 200), '#000', 1.4)
        s += L((lx, 14), 'ℓ', 8, 0, 14)
        s += line(C, (lx, C[1]), '#888', 1, '3,3') + line(D, (lx, D[1]), '#888', 1, '3,3')
        s += L(A, 'A', -10, -6) + L(B, 'B', -10, 8) + L(C, 'C', 0, 14) + L(D, 'D', 0, -8)
        s += dim(A, B, '6', 22, BLU, 14, away=C) + dim(B, C, '4', 16, BLU, 14, away=A) + dim(C, (lx, C[1]), '2', 16, BLU, 14, away=A)
        if stage == 1:
            s += line((lx, 110), (40, 110), RED, 1.6) + dim((40, 110), (lx, 110), '半径 6', 9, RED, 12, side=1, ext=False)
            s += line((lx, 140), (140, 140), PURPLE, 1.6) + dim((140, 140), (lx, 140), '2', 9, PURPLE, 12, side=1, ext=False)
        return svg(220, 215, s)
    # stage 2: 立体
    cx, top, bot = 150, 40, 190
    R, r, ry, ryi = 120, 40, 26, 9
    s += '<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="#fff59d" fill-opacity="0.6" stroke="#000" stroke-width="1.6"/>' % (cx, top, R, ry)
    s += '<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="#fff" stroke="%s" stroke-width="1.6"/>' % (cx, top, r, ryi, PURPLE)
    s += line((cx - R, top), (cx - R, bot)) + line((cx + R, top), (cx + R, bot))
    s += '<path d="M%d %d A%d %d 0 0 0 %d %d" fill="none" stroke="#000" stroke-width="1.6"/>' % (cx - R, bot, R, ry, cx + R, bot)
    s += line((cx - r, top), (cx - r, bot), PURPLE, 1.2, '4,3') + line((cx + r, top), (cx + r, bot), PURPLE, 1.2, '4,3')
    s += line((cx, 10), (cx, 225), '#000', 1.2, '6,3') + L((cx, 8), 'ℓ', 10, 4, 13)
    s += line((cx, top), (cx + R, top), RED, 1.4, '2,2') + dot((cx, top), 2.5)
    s += dim((cx, top), (cx + R, top), '半径 6', ry + 4, RED, 12, side=1)
    s += dim((cx, top), (cx + r, top), '2', 4, PURPLE, 11, side=-1, ext=False)
    s += dim((cx + R, top), (cx + R, bot), '6', 14, BLU, 14, away=(cx, top))
    return svg(300, 240, s)


def p14(no='⒁'):
    h = head('空間図形', U1 + no, '長方形を回転させた立体')
    h += mondai('右の図のような，AB＝6cm，BC＝4cm の長方形ABCDと直線ℓがあり，辺DCと直線ℓの距離は2cmです。このとき，長方形ABCDを，直線ℓを軸として1回転させてできる立体の体積を求めなさい。（4点）', fig14(0), 48) + answer(m(r'192\pi\ \text{cm}^3'))
    h += kata(['回すと「大きい円柱から、まん中の小さい円柱をくりぬいた形」', '大きい円柱の半径＝2＋4＝6、小さい円柱の半径＝2、高さはどちらも 6', '円柱＝底面積×高さ'])
    st1 = step(1, '半径を読みとる', calc([
        (r'\text{大きい半径}=2+4=6', 'ℓ から AB まで'),
        (r'\text{小さい半径}=2', 'ℓ から DC まで（ここは空洞）'),
    ]), fig14(1), 48)
    st2 = step(2, '立体の形と体積', calc([
        (r'\text{大}=\pi\times6^2\times6=216\pi', ''),
        (r'\text{小}=\pi\times2^2\times6=24\pi', ''),
        (r'216\pi-24\pi=192\pi\ (\text{cm}^3)', '大きい円柱 − くりぬいた円柱'),
    ]), fig14(2), 60)
    return problem([h, st1, st2 + miss(['× 半径を 4 にして π×4²×6＝96π → ○ 回転の半径は ℓ からのきょり', '× 空洞をひき忘れて 216π'])])


# ---------- ⒂ 重なる正三角形 ----------
def fig15(n=3, show=True):
    a = 64
    h = a * 0.866
    x0, y0 = 20, 20 + h
    s = ''
    for i in range(n):
        bx = x0 + i * a / 2
        T = [(bx, y0), (bx + a, y0), (bx + a / 2, y0 - h)]
        s += poly(T, 'none', '#000', 1.6)
    for i in range(n - 1):
        bx = x0 + (i + 1) * a / 2
        s += poly([(bx, y0), (bx + a / 2, y0), (bx + a / 4, y0 - h / 2)], '#bdbdbd', '#000', 1.2, 0.9)
    if show:
        # 小さい正三角形に分けた線
        for i in range(n):
            bx = x0 + i * a / 2
            s += line((bx + a / 4, y0 - h / 2), (bx + 3 * a / 4, y0 - h / 2), '#999', 1, '3,2')
            s += line((bx + a / 2, y0), (bx + a / 4, y0 - h / 2), '#999', 1, '3,2') + line((bx + a / 2, y0), (bx + 3 * a / 4, y0 - h / 2), '#999', 1, '3,2')
    W = int(x0 * 2 + a + (n - 1) * a / 2)
    return svg(W, int(h + 40), s)


def p15(no='⒂'):
    h = head('規則性', U1 + no, '重なる部分と重ならない部分の面積の比')
    h += mondai('直線ℓ上に1辺が8cmの正三角形を，底辺が4cmずつ重なるようにかいていきます。正三角形を \\(x\\) 個かいたとき，かげをつけた重なる部分と重ならない部分の面積の比が 2：5 になりました。このとき，\\(x\\) の値を求めなさい。（4点）', fig15(3, False), 54) + answer(m('x=9'))
    h += kata(['重なる部分は 1 辺 4cm の小さい正三角形。大きい正三角形は小さい正三角形 4 つ分', '小さい正三角形 1 つを「1」として、x 個のときの数を式にする', '比の式（外側の積＝内側の積）で解く'])
    st1 = step(1, '小さい正三角形で数える（3 個の例）', '<p>大きい正三角形 1 個は、小さい正三角形（1 辺 4cm）4 つ分。</p>' + figbox(fig15(3, True), 80) + calc([
        (r'\text{重なる部分（灰色）}=3-1=2\ \text{つ}', '正三角形が 3 個のとき'),
        (r'\text{重ならない部分}=4\times3-2\times2=8\ \text{つ}', '全部で 12 つ。灰色は 2 つの三角形にふくまれる'),
    ]))
    st2 = step(2, 'x 個のときを式にする', calc([
        (r'\text{重なる部分}=x-1', 'すき間の数は x より 1 少ない'),
        (r'\text{重ならない部分}=4x-2(x-1)=2x+2', '全部 4x から、重なる部分を 2 回分ひく'),
    ]))
    st3 = step(3, '比の式を解く', calc([
        (r'(x-1):(2x+2)=2:5', ''),
        (r'5(x-1)=2(2x+2)', '外側の積＝内側の積'),
        (r'5x-5=4x+4', ''),
        (r'x=9', ''),
    ]) + why('確かめ：重なる 8、重ならない 20 → 8：20＝2：5 ○'))
    return problem([h, st1, st2, st3 + miss(['× 重ならない部分を 4x−(x−1) とする → ○ 重なる部分は 2 つの三角形のどちらにも入っているので 2 回ひく'])])


# ---------- ⒃ 箱ひげ図 ----------
def box16(hl=True):
    W0, k = 70, 11
    X = lambda v: W0 + v * k
    s = ''
    for v in range(0, 33, 2):
        s += line((X(v), 10), (X(v), 150), '#ddd', 0.8, '3,3') + text((X(v), 162), str(v), 10, '#666')
    data = [('期間①', (13, 22, 24, 26, 30), 40), ('期間②', (13, 18, 20, 22, 30), 100)]
    for nm, (mn, q1, md, q3, mx), y in data:
        s += text((32, y), nm, 13, '#000', 'middle', 'bold')
        s += line((X(mn), y), (X(q1), y)) + line((X(q3), y), (X(mx), y))
        s += line((X(mn), y - 8), (X(mn), y + 8)) + line((X(mx), y - 8), (X(mx), y + 8))
        s += '<rect x="%.1f" y="%d" width="%.1f" height="24" fill="#fff" stroke="#000" stroke-width="1.6"/>' % (X(q1), y - 12, X(q3) - X(q1))
        s += line((X(md), y - 12), (X(md), y + 12))
        if hl:
            s += dot((X(q1), y - 14), 4, GRN) + dot((X(q3), y - 14), 4, BLU)
    if hl:
        s += line((X(22), 26), (X(18), 86), GRN, 2) + '<polygon points="%.1f,86 %.1f,78 %.1f,80" fill="%s"/>' % (X(18), X(18) + 2, X(18) + 7, GRN)
        s += line((X(26), 26), (X(22), 86), BLU, 2) + '<polygon points="%.1f,86 %.1f,78 %.1f,80" fill="%s"/>' % (X(22), X(22) + 2, X(22) + 7, BLU)
        s += text((X(32) + 14, 52), '第1四分位数', 11, GRN, 'start', 'bold') + text((X(32) + 14, 66), '22→18', 11, GRN, 'start', 'bold')
        s += text((X(32) + 14, 86), '第3四分位数', 11, BLU, 'start', 'bold') + text((X(32) + 14, 100), '26→22', 11, BLU, 'start', 'bold')
    s += text((X(32) + 8, 162), '（日後）', 10, '#666', 'start')
    return svg(520, 175, s)


def p16(no='⒃'):
    h = head('データの活用', U1 + no, '箱ひげ図をくらべて説明する')
    h += mondai('桜の開花日を，3月15日を基準日としてその何日後に開花したかを，期間①（1961〜1975年）と期間②（1976〜1990年）などの15年ごとに箱ひげ図に表しました。期間①と期間②の箱ひげ図は，最も早い開花日と最も遅い開花日が同じ位置です。「期間①と期間②の箱ひげ図を比べると， Ⅰ から，期間①より期間②の方が，開花日は早くなっているといえる」の Ⅰ にあてはまる理由を，<b>第1四分位数，第3四分位数</b>という二つの語を使って説明しなさい。（5点）') + answer('（例）期間①より期間②の方が，第1四分位数，第3四分位数ともに基準日に近い')
    h += koushiki('箱ひげ図の読み方', '<p>箱の左はし＝<b style="color:%s">第1四分位数</b>、箱の中の線＝中央値、箱の右はし＝<b style="color:%s">第3四分位数</b>、ひげのはし＝最小値・最大値。</p>'
                  '<p>「何日後」の数が小さいほど、開花日が早い（基準日に近い）。</p>' % (GRN, BLU))
    h += kata(['最小値・最大値は同じ → 箱（第1・第3四分位数）でくらべる', '期間②の箱は左（小さい方）にずれている → 早い'])
    st1 = step(1, '箱の位置を読みとってくらべる', box16() + calc([
        (r'\text{第1四分位数}:\ 22\ \to\ 18', '期間② の方が小さい'),
        (r'\text{第3四分位数}:\ 26\ \to\ 22', '期間② の方が小さい'),
    ]) + why('データを小さい順に並べた 4 分の 1 の位置・4 分の 3 の位置が、どちらも早くなっている。'))
    t = toan(['期間①より期間②の方が，第1四分位数，第3四分位数ともに基準日に近い（小さい）'], '5')
    return problem([h, st1 + miss(['× 中央値だけでくらべる → ○ 問題の指示どおり「第1四分位数」「第3四分位数」の 2 つの語を使う', '× 「箱が左にある」だけ → ○ どちらの値も小さい（基準日に近い）と書く']), t], nocol=True)
