# -*- coding: utf-8 -*-
"""2021 学力検査 大問1 ⑼〜⒃（学校選択と共通のものは no・unit を変えて使う）"""
import math
from kit2 import *
from y23z import plane, curve

YEL = '#fff59d'


def _xy(p, ox=20, oy=190):
    return (ox + p[0], oy - p[1])


# ---------- ⑼ ブーメラン形の角 ----------
def _dart():
    Lp, Rp = (0.0, 0.0), (190.0, 0.0)
    T = (220 * math.cos(math.radians(32)), 220 * math.sin(math.radians(32)))
    a1, a2 = math.radians(135), math.radians(212 + 17)
    d1, d2 = (math.cos(a1), math.sin(a1)), (math.cos(a2), math.sin(a2))
    # Rp + s d1 = T + t d2
    det = d1[0] * (-d2[1]) - d1[1] * (-d2[0])
    bx, by = T[0] - Rp[0], T[1] - Rp[1]
    s = (bx * (-d2[1]) - by * (-d2[0])) / det
    D = (Rp[0] + s * d1[0], Rp[1] + s * d1[1])
    E = inter(Rp, D, Lp, T)
    return [_xy(p) for p in (Lp, Rp, T, D, E)]


DL, DR, DT, DD, DE = _dart()


def fig9(stage):
    Lp, R, T, D, E = DL, DR, DT, DD, DE
    s = ''
    if stage == 1:
        s += poly([Lp, R, E], '#bbdefb', 'none', 0, 0.6)
    if stage == 2:
        s += poly([E, T, D], '#fff59d', 'none', 0, 0.8)
    s += line(Lp, R) + line(Lp, T) + line(T, D) + line(D, R)
    if stage >= 1:
        s += line(D, E, RED, 2, '6,4')
    s += angmark(Lp, R, T, 26, '#000', 1.3) + L(Lp, '32°', 44, -8, 13)
    s += angmark(R, Lp, D, 22, '#000', 1.3) + L(R, '45°', -36, -8, 13)
    if stage == 2:
        s += angmark(D, T, R, 16, RED, 2, fill='#ffcdd2', label='94°', lsize=13, lcolor=RED, at=(D[0] + 50, D[1] + 4))
    else:
        s += angmark(D, T, R, 14, '#000', 1.3) + L(D, '94°', 30, 6, 13)
    if stage == 0:
        s += angmark(T, Lp, D, 30, '#000', 1.3) + L(T, 'x', -10, 34, 14)
    else:
        s += angmark(T, Lp, D, 30, GRN, 2, fill='#c8e6c9') + L(T, 'x', -10, 36, 14, GRN, 'bold')
    if stage == 1:
        s += angmark(E, T, D, 18, ORG, 2, fill='#ffe0b2', label='32°＋45°\n＝77°', lsize=12, lcolor=ORG, at=(E[0] - 55, E[1] - 45))
        s += L(E, 'E', -12, -4, 14, RED, 'bold')
    if stage == 2:
        s += angmark(E, T, D, 18, ORG, 2, fill='#ffe0b2') + L(E, '77°', -2, -22, 12, ORG, 'bold') + L(E, 'E', -12, -4, 14, RED, 'bold')
    return svg(290, 205, s)


def fig9_bm():
    a, b, c = (20, 100), (150, 20), (150, 180)
    d = (95, 100)
    s = line(a, b) + line(b, d) + line(d, c) + line(c, a)
    s += angmark(a, b, c, 20, BLU, 1.6) + L(a, 'a', 30, 4, 13, BLU, 'bold')
    s += angmark(b, a, d, 22, ORG, 1.6) + L(b, 'b', -8, 30, 13, ORG, 'bold')
    s += angmark(c, a, d, 22, GRN, 1.6) + L(c, 'c', -8, -26, 13, GRN, 'bold')
    s += angmark(d, b, c, 14, RED, 1.8) + L(d, 'a＋b＋c', 46, 4, 12, RED, 'bold')
    return svg(200, 200, s)


def p9(no='⑼'):
    h = head('平面図形', U1 + no, '三角形の外角を 2 回使う')
    h += mondai('右の図で，∠x の大きさを求めなさい。（4点）', fig9(0), 56) + answer('17°')
    h += GAIKAKU
    h += kata(['45° の角の辺を、94° の角の先までのばして、交点 E をつくる（補助線）', '大きい三角形（青）で外角：E の角＝32°＋45°', '小さい三角形（黄）で外角：94°＝77°＋∠x'])
    st1 = step(1, '補助線をひいて、E の外角を求める', '<p>45° の角の辺を、94° の角をこえてのばし、左上の辺との交点を E とする。</p>' + calc([
        (r'\text{E の外角}=32^\circ+45^\circ=77^\circ', '青い三角形の外角＝となりにない 2 つの角の和'),
    ]) + bigfig(fig9(1), 92))
    st2 = step(2, '小さい三角形（黄）で外角を使う', '<p>94° は 黄色い三角形の外角。</p>' + calc([
        (r'94^\circ=77^\circ+\angle x', '外角＝となりにない 2 つの角の和'),
        (r'\angle x=94^\circ-77^\circ=17^\circ', ''),
    ]) + bigfig(fig9(2), 92))
    st3 = step(3, '（たしかめ）ブーメラン形の公式', '<p>へこんだ角＝ほかの 3 つの角の和。</p>' + calc([(r'94^\circ=32^\circ+45^\circ+\angle x\ \Rightarrow\ \angle x=17^\circ', '')]), fig9_bm(), 40)
    return problem([h, st1, st2, st3 + miss(['× 180°−94° など → ○ 94° はへこんだ所の角。外角を 2 回使う', '× 32°＋45°＋94° → ○ 94° はほかの 3 つの角の「和」になっている'])])


# ---------- ⑽ y＝ax² の変域 ----------
def fig10b(stage):
    k, ky = 26, 4.2
    x0, y0 = 95, 22

    def P(x, y):
        return (x0 + x * k, y0 - y * ky)
    s = line(P(-3.4, 0), P(4, 0), '#000', 1.2) + line(P(0, 2), P(0, -40), '#000', 1.2)
    s += L(P(4, 0), 'x', 8, 4, 13) + L(P(0, 2), 'y', 8, 2, 13) + L(P(0, 0), 'O', -9, -5, 12)
    pts = [P(x / 50, -4 * (x / 50) ** 2) for x in range(-150, 151)]
    s += pline(pts, '#aaa', 1.2)
    hp = [P(x / 50, -4 * (x / 50) ** 2) for x in range(-100, 151)]
    s += pline(hp, RED if stage else '#000', 3 if stage else 1.8)
    if stage:
        s += line(P(3, 0), P(3, -36), BLU, 1.2, '4,3') + line(P(0, -36), P(3, -36), BLU, 1.2, '4,3')
        s += line(P(-2, 0), P(-2, -16), '#777', 1.2, '4,3') + line(P(0, -16), P(-2, -16), '#777', 1.2, '4,3')
        s += dot(P(3, -36), 5, RED) + L(P(3, -36), '(3, −36)', 0, 18, 12, RED, 'bold')
        s += dot(P(-2, -16), 4, '#777') + L(P(-2, -16), '(−2, −16)', -6, 18, 11, '#555', 'bold')
        s += L(P(3, 0), '3', 0, -6, 12, BLU, 'bold') + L(P(-2, 0), '−2', 0, -6, 12) + L(P(0, -36), '−36', -18, 4, 12, BLU, 'bold')
        s += dot(P(0, 0), 4, GRN) + L(P(0, 0), '最大 0', 32, 14, 11, GRN, 'bold')
    return svg(210, 200, s)


def p10(no='⑽', unit=None):
    h = head(r'関数 \(y=ax^2\)', (unit or U1) + no, '変域から a を求める')
    h += mondai(r'関数 \(y=ax^2\) について，\(x\) の変域が \(-2\leqq x\leqq3\) のとき，\(y\) の変域は \(-36\leqq y\leqq0\) となりました。このとき，\(a\) の値を求めなさい。（4点）') + answer(m('a=-4'))
    h += kata(['y が 0 以下（マイナス）→ グラフは下に開く（a＜0）', 'x の変域で 0 から いちばん遠い x（3）のときに、y がいちばん小さい（−36）', '(3, −36) を代入して a を出す'])
    st1 = step(1, 'グラフの形を考える', '<p>y の変域が −36〜0 → グラフは x 軸の<b>下</b>。だから a は負。</p><p>x＝0 のとき y＝0（最大）。x＝−2 と x＝3 では、<b>0 から遠い 3</b> の方が y が小さい。</p>', fig10b(1), 52)
    st2 = step(2, '(3, −36) を代入する', calc([
        (r'-36=a\times3^2', 'y＝ax² に x＝3、y＝−36'),
        (r'9a=-36', ''),
        (r'a=\dfrac{-36}{9}=-4', ''),
    ]))
    return problem([h, st1, st2 + miss(['× (−2, −36) を代入して a＝−9 → ○ y が −36 になるのは 0 から遠い x＝3 のとき', '× a＝4 → ○ グラフは下向きなので a は負'])])


# ---------- ⑾ 球 ----------
def fig_ball():
    c, r = (80, 75), 55
    s = circle(c, r) + '<ellipse cx="80" cy="75" rx="55" ry="15" fill="none" stroke="#777" stroke-width="1.2" stroke-dasharray="4,3"/>'
    s += line(c, (c[0] + r, c[1]), RED, 2) + dot(c, 3.5) + dim(c, (c[0] + r, c[1]), '2cm', 12, RED, 13, side=-1)
    return svg(160, 150, s)


def p11(no='⑾'):
    h = head('空間図形', U1 + no, '球の体積と表面積')
    h += mondai('半径が 2cm の球の体積と表面積を求めなさい。ただし，円周率は π とします。（各2点）', fig_ball(), 36) + answer('体積 ' + m(r'\dfrac{32}{3}\pi') + ' cm³，表面積 ' + m(r'16\pi') + ' cm²')
    h += koushiki('球の公式', r'<p>体積 \(V=\dfrac{4}{3}\pi r^3\)　（身の上に心配あるので参上）</p><p>表面積 \(S=4\pi r^2\)　（心配ある事情）</p>')
    st1 = step(1, '体積', calc([
        (r'\dfrac{4}{3}\times\pi\times2^3', 'r＝2 を代入'),
        (r'=\dfrac{4}{3}\times\pi\times8', '2³＝2×2×2＝8'),
        (r'=\dfrac{32}{3}\pi', '4×8＝32'),
    ]))
    st2 = step(2, '表面積', calc([
        (r'4\times\pi\times2^2', 'r＝2 を代入'),
        (r'=4\times\pi\times4=16\pi', '2²＝4'),
    ]))
    return problem([h, st1, st2 + miss([r'× 体積に \(4\pi r^2\) を使う → ○ 体積は r³、表面積は r²', r'× \(\dfrac{4}{3}\pi\times6\)（2×3 とした）→ ○ 2³＝8'])], pack=True)


# ---------- ⑿ 立方体の展開図 ----------
NETS = {
    'ア': {(1, 0): 'A', (1, 1): '', (1, 2): '', (1, 3): 'B', (0, 1): '', (2, 1): ''},
    'イ': {(0, 0): '', (0, 1): '', (1, 1): 'A', (1, 2): '', (2, 2): '', (2, 3): 'B'},
    'ウ': {(0, 1): 'A', (1, 0): '', (1, 1): '', (1, 2): '', (2, 2): '', (2, 3): 'B'},
    'エ': {(0, 0): '', (1, 0): 'A', (1, 1): '', (1, 2): '', (2, 2): '', (2, 3): 'B'},
}


def netfig(key, hl=(), k=26):
    net = NETS[key]
    s = ''
    for (r, c), lab in net.items():
        x, y = 8 + c * k, 8 + r * k
        fill = '#fff59d' if (r, c) in hl else ('#ffcdd2' if lab else '#fff')
        s += '<rect x="%d" y="%d" width="%d" height="%d" fill="%s" stroke="#000" stroke-width="1.4"/>' % (x, y, k, k, fill)
        if lab:
            s += text((x + k / 2, y + k / 2 + 1), lab, 14, RED, 'middle', 'bold')
    return svg(8 * 2 + 4 * k, 8 * 2 + 3 * k, s)


def p12(no='⑿'):
    h = head('空間図形', U1 + no, '展開図で向かい合う面をさがす')
    nets = ''.join('<div style="text-align:center;width:36mm"><b>%s</b>%s</div>' % (kk, netfig(kk)) for kk in 'アイウエ')
    h += mondai('次のア〜エは立方体の展開図です。これらをそれぞれ組み立てて立方体をつくったとき，面Aと面Bが平行になるものを，ア〜エの中から1つ選び，その記号を書きなさい。（4点）<div style="display:flex;gap:2mm">%s</div>' % nets) + answer('イ')
    h += koushiki('展開図で「向かい合う面（平行な面）」の見つけ方', '<p>① <b>1 列にならんだ面は、1 つとばし</b>が向かい合う。</p><p>② <b>Z 字（かいだん形）にならんだ 4 つの面の両はし</b>が向かい合う。</p><p class="g">となりどうし（辺でくっつく面）は、組み立てると垂直になる。</p>')
    tb = ('<table class="grid" style="font-size:11.5pt"><tr><th></th><th>A と B のならび方</th><th>平行？</th></tr>'
          '<tr><td>ア</td><td>横 1 列に 4 面。A の向かいは 1 つとばした 3 番目の面。B（4 番目）は A ととなりあう（4 面は組み立てると輪になる）</td><td>×</td></tr>'
          '<tr><td class="y">イ</td><td class="y">A → 右 → 下 → 右 の Z 字（黄色）の両はし</td><td class="y"><b class="r">○</b></td></tr>'
          '<tr><td>ウ</td><td>A の向かいは、A の下の列で 1 つとばした面。B ではない</td><td>×</td></tr>'
          '<tr><td>エ</td><td>A の向かいは、A と同じ列で 1 つとばした面。B ではない</td><td>×</td></tr></table>')
    st1 = step(1, 'イの Z 字を見る', '<div style="display:flex;gap:6mm;align-items:center"><div style="width:45mm">%s</div><p>A・右の面・その下の面・B が <b>Z 字</b>にならぶ → 両はしの A と B は向かい合う（平行）。</p></div>' % netfig('イ', hl=[(1, 2), (2, 2)], k=34))
    st2 = step(2, 'ほかも確かめる', tb)
    return problem([h, st1, st2 + miss(['× ア（いちばん遠いから向かい合う）→ ○ 1 列の 4 面は 1 周して輪になる。1 つとばし（1 番目と 3 番目）が向かい合う'])])


# ---------- ⒀ 有効数字 ----------
def p13(no='⒀', unit=None):
    h = head('数と式', (unit or U1) + no, '有効数字と 10 の累乗')
    h += mondai('地球の直径は約12700kmです。有効数字が1，2，7であるとして，この距離を整数部分が1けたの数と，10の何乗かの積の形で表すと次のようになります。　ア　と　イ　にあてはまる数を書きなさい。（4点）<br>　　［ア］×10<sup>［イ］</sup> km') + answer('ア 1.27，イ 4')
    h += kata(['有効数字 1, 2, 7 を使って、整数部分が 1 けたの数 1.27 をつくる', '1.27 を何倍すると 12700 になるか（10 の何乗か）を考える'])
    st1 = step(1, '整数部分が 1 けたの数', '<p>有効数字 1, 2, 7 → <b class="r">1.27</b>（小数点は 1 のうしろ）</p>')
    st2 = step(2, '10 の何乗か', calc([
        (r'12700\div1.27=10000', '小数点を右へ 4 つ動かすと 12700'),
        (r'10000=10\times10\times10\times10=10^4', '0 が 4 個'),
        (r'12700=1.27\times10^4', ''),
    ]))
    return problem([h, st1, st2 + miss([r'× \(127\times10^2\) → ○ 整数部分は 1 けた', r'× \(1.27\times10^5\) → ○ 12700 の 0 の数ではなく、小数点を動かした数（4 つ）'])], pack=True)


# ---------- ⒁ さいころの確率 ----------
def p14(no='⒁'):
    h = head('確率', U1 + no, '確率の意味')
    h += mondai('1から6までの目が出る1つのさいころを投げます。このときの目の出方について述べた文として正しいものを，次のア〜エの中から1つ選び，その記号を書きなさい。ただし，さいころはどの目が出ることも同様に確からしいものとします。（4点）<br>'
                'ア　さいころを6回投げるとき，そのうち1回はかならず6の目が出る。<br>'
                r'イ　さいころを3回投げて3回とも1の目が出たあとに，このさいころをもう一度投げるとき，1の目が出る確率は \(\dfrac{1}{6}\) より小さくなる。<br>'
                'ウ　さいころを2回投げるとき，偶数の目と奇数の目は1回ずつ出る。<br>'
                'エ　さいころを1回投げるとき，3以下の目が出る確率と4以上の目が出る確率は同じである。') + answer('エ')
    tbl = ('<table class="grid" style="font-size:13pt;text-align:center"><tr><th>目</th><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td></tr>'
           '<tr><th>3 以下？</th><td class="y">○</td><td class="y">○</td><td class="y">○</td><td></td><td></td><td></td></tr>'
           '<tr><th>4 以上？</th><td></td><td></td><td></td><td style="background:#bbdefb">○</td><td style="background:#bbdefb">○</td><td style="background:#bbdefb">○</td></tr></table>')
    st1 = step(1, 'エを 1〜6 の表で確かめる', tbl + calc([(r'\text{3 以下}=\dfrac{3}{6}=\dfrac{1}{2},\quad\text{4 以上}=\dfrac{3}{6}=\dfrac{1}{2}', '同じ')]))
    tb = ('<table class="grid" style="font-size:11.5pt"><tr><th></th><th>理由</th><th>判定</th></tr>'
          r'<tr><td>ア</td><td>確率 \(\dfrac{1}{6}\) は「6 回に 1 回かならず」という意味ではない。6 回とも出ないこともある</td><td>×</td></tr>'
          r'<tr><td>イ</td><td>前に何が出ても、次に 1 が出る確率は \(\dfrac{1}{6}\) のまま</td><td>×</td></tr>'
          '<tr><td>ウ</td><td>2 回とも偶数（または奇数）のこともある</td><td>×</td></tr>'
          '<tr><td class="y">エ</td><td class="y">どちらも 3 通りずつ</td><td class="y"><b class="r">○</b></td></tr></table>')
    st2 = step(2, '1 つずつ判定する', tb)
    return problem([h, st1, st2 + miss(['× ア → ○ 確率は「多く投げたときに、だいたいその割合になる」という意味'])], pack=False)


# ---------- ⒂ 中央値の階級の相対度数 ----------
def p15(no='⒂', unit=None):
    h = head('データの活用', (unit or U1) + no, '中央値の階級と相対度数')
    tb0 = ('<table class="grid" style="font-size:11pt;text-align:center"><tr><th>学習時間（時間）</th><th>度数（人）</th></tr>'
           '<tr><td>0以上〜2未満</td><td>2</td></tr><tr><td>2〜4</td><td>4</td></tr><tr><td>4〜6</td><td>12</td></tr>'
           '<tr><td>6〜8</td><td>14</td></tr><tr><td>8〜10</td><td>8</td></tr><tr><td>合計</td><td>40</td></tr></table>')
    h += mondai('右の表は，あるクラスの生徒40人の休日の学習時間を度数分布表に表したものです。このクラスの休日の学習時間の中央値（メジアン）が含まれる階級の相対度数を求めなさい。（4点）', tb0, 44) + answer('0.35')
    h += kata(['40 人の中央値は、小さい方から 20 番目と 21 番目の平均', '累積度数（上からたした人数）で、20・21 番目がどの階級か見つける', '相対度数＝その階級の度数 ÷ 合計'])
    tb = ('<table class="grid" style="font-size:12pt;text-align:center"><tr><th>階級（時間）</th><th>度数</th><th>累積度数（何番目まで）</th></tr>'
          '<tr><td>0〜2</td><td>2</td><td>1〜2 番目</td></tr><tr><td>2〜4</td><td>4</td><td>3〜6 番目</td></tr>'
          '<tr><td>4〜6</td><td>12</td><td>7〜18 番目</td></tr>'
          '<tr><td class="y"><b>6〜8</b></td><td class="y"><b>14</b></td><td class="y"><b class="r">19〜32 番目（20・21 番目はここ）</b></td></tr>'
          '<tr><td>8〜10</td><td>8</td><td>33〜40 番目</td></tr></table>')
    st1 = step(1, '中央値は何番目か', calc([(r'40\div2=20', '偶数人なので 20 番目と 21 番目のまん中')]))
    st2 = step(2, '累積度数で階級をさがす', tb)
    st3 = step(3, '相対度数', calc([(r'\dfrac{14}{40}=0.35', '度数 14 ÷ 合計 40')]))
    return problem([h, st1, st2, st3 + miss(['× 度数がいちばん多い階級（最頻値）と まちがえる → ○ 中央値は「まん中の順番」の人', '× 14 と答える → ○ 聞かれているのは相対度数（割合）'])])


# ---------- ⒃ 筒をひもで束ねる ----------
def rope_fig(kind, stage=0, R=2.0, unit='cm'):
    k = 17 if kind in ('a', 'b') else 12
    if kind == 'a':
        C = [(0, 0), (2 * R, 0), (4 * R, 0)]
        hull = [(0, 0), (4 * R, 0)]
    elif kind == 'b':
        h3 = R * math.sqrt(3)
        C = [(0, 0), (2 * R, 0), (R, h3)]
        hull = [(0, 0), (2 * R, 0), (R, h3)]
    elif kind == 'c':   # 7 本 上3下4
        h3 = R * math.sqrt(3)
        C = [(2 * R * i, 0) for i in range(4)] + [(R + 2 * R * i, h3) for i in range(3)]
        hull = [(0, 0), (6 * R, 0), (5 * R, h3), (R, h3)]
    else:   # 六角形
        h3 = R * math.sqrt(3)
        C = [(0, 0)] + [(2 * R * math.cos(math.radians(60 * i)), 2 * R * math.sin(math.radians(60 * i))) for i in range(6)]
        hull = [(2 * R * math.cos(math.radians(60 * i)), 2 * R * math.sin(math.radians(60 * i))) for i in range(6)]
    xs = [c[0] for c in C]
    ys = [c[1] for c in C]
    mg = 30 if stage == 2 else 12
    ox, oy = mg + (R - min(xs)) * k, mg + (max(ys) + R) * k
    W = (max(xs) - min(xs) + 2 * R) * k + 2 * mg
    H = (max(ys) - min(ys) + 2 * R) * k + 2 * mg

    def P(p):
        return (ox + p[0] * k, oy - p[1] * k)
    s = ''
    n = len(hull)
    for c in C:
        s += circle(P(c), R * k, '#999' if stage else '#000', 1.2) + dot(P(c), 2.5)
    for i in range(n):
        a, b = hull[i], hull[(i + 1) % n]
        dx, dy = b[0] - a[0], b[1] - a[1]
        dl = math.hypot(dx, dy)
        nx, ny = dy / dl, -dx / dl   # 外向き（反時計回りの外周なので右側）
        pa, pb = (a[0] + nx * R, a[1] + ny * R), (b[0] + nx * R, b[1] + ny * R)
        s += line(P(pa), P(pb), BLU if stage else '#000', 3 if stage else 1.8)
        if stage == 2:
            s += line(P(a), P(pa), '#777', 1, '3,2') + line(P(b), P(pb), '#777', 1, '3,2') + line(P(a), P(b), BLU, 1.2, '4,3')
    # 弧
    for i in range(n):
        v = hull[i]
        prv, nxt = hull[i - 1], hull[(i + 1) % n]
        d1 = (v[0] - prv[0], v[1] - prv[1])
        d2 = (nxt[0] - v[0], nxt[1] - v[1])
        a1 = math.degrees(math.atan2(-d1[0], d1[1])) - 180 if False else math.degrees(math.atan2(d1[1], d1[0])) - 90
        a2 = math.degrees(math.atan2(d2[1], d2[0])) - 90
        if n == 2:
            a1, a2 = (90, 270) if i == 0 else (-90, 90)
        sweep = (a2 - a1) % 360
        pts = [P((v[0] + R * math.cos(math.radians(a1 + sweep * t / 30)), v[1] + R * math.sin(math.radians(a1 + sweep * t / 30)))) for t in range(31)]
        s += pline(pts, RED if stage else '#000', 3 if stage else 1.8)
        if stage == 2:
            am = a1 + sweep / 2
            s += L(P((v[0] + (R + 0.9) * math.cos(math.radians(am)), v[1] + (R + 0.9) * math.sin(math.radians(am)))), '%d°' % round(sweep), 0, 4, 11, RED, 'bold')
    return svg(int(W), int(H), s), P, hull


def ropefig(kind, stage=0, R=2.0, lab='2cm'):
    sv, P, hull = rope_fig(kind, stage, R)
    return sv


def p16(no='⒃'):
    h = head('平面図形', U1 + no, 'ひも＝直線部分＋弧の部分')
    h += mondai('Aさんは，同じ大きさの3本の筒を図1のように並べてひもで束ねようとしましたが，ひもの長さが足りませんでした。そこで，図2のように並べかえたところ，ひもで束ねることができました。必要なひもの長さの違いに興味をもったAさんは，筒を並べてその周りにひもを巻いたものを上からみた様子を，下のア，イのように模式的に表しました。<br>円の半径を2cm，円周率をπとするとき，アとイのひもの長さの差を，途中の説明も書いて求めなさい。ただし，必要なひもの長さは1周だけ巻いたときの最も短い長さとし，ひもの太さや結び目については考えないものとします。（5点）'
                + '<div style="display:flex;gap:8mm;align-items:center"><div style="width:52mm"><b>ア</b>%s</div><div style="width:36mm"><b>イ</b>%s</div></div>' % (ropefig('a'), ropefig('b'))) + answer('4 cm')
    h += kata(['ひもを「まっすぐな部分（青）」と「円にそった部分（赤）」に分ける', 'まっすぐな部分＝となりあう円の中心を結んだ長さ（半径 2 つ分＝4cm）', '赤い弧を全部合わせると、ちょうど円 1 つ分（中心角の合計 360°）'])
    st1 = step(1, 'ア：まっすぐな部分と弧', '<p>上と下の直線は、両はしの円の中心の間の長さ＝4×2＝8cm。</p>' + calc([
        (r'\text{直線}=8\times2=16', '上と下の 2 本'),
        (r'\text{弧}=180^\circ+180^\circ=360^\circ\ \Rightarrow\ 2\times\pi\times2=4\pi', '弧を合わせると円 1 つ分'),
        (r'\text{ア}=16+4\pi', ''),
    ]), ropefig('a', 2), 58)
    st2 = step(2, 'イ：まっすぐな部分と弧', '<p>直線 3 本は、それぞれとなりの円の中心の間の長さ＝4cm。</p>' + calc([
        (r'\text{直線}=4\times3=12', ''),
        (r'\text{弧}=120^\circ\times3=360^\circ\ \Rightarrow\ 4\pi', '正三角形の外側なので 1 つ 120°'),
        (r'\text{イ}=12+4\pi', ''),
    ]), ropefig('b', 2), 42)
    st3 = step(3, '差を求める', calc([(r'(16+4\pi)-(12+4\pi)=4', '弧の部分（4π）は同じなので、直線の差だけ')]))
    an = toan(['ひもの長さは、まっすぐな部分と、円にそった部分（弧）の和である。', '弧の部分は、ア・イどちらも中心角の和が 360° なので 2×π×2＝4π（cm）で等しい。',
               'まっすぐな部分は、アが 8×2＝16（cm）、イが 4×3＝12（cm）。', 'よって、差は 16−12＝4（cm）'])
    return problem([h, st1, st2, st3 + an + miss(['× 弧の長さを円 3 つ分にする → ○ ひもがそっているのは外側だけ。合わせて円 1 つ分', '× 直線を 2 cm（半径）で数える → ○ となりの中心どうしは半径 2 つ分で 4cm'])])
