# -*- coding: utf-8 -*-
"""大問3（1次関数・速さ）、大問4（データ）、学校選択大問5（空間図形）"""
import math
from lib import *

KAIWA = ('中学校と図書館は同じ大通り沿いにあり，中学校から図書館までの道のりは3000mです。Aさんは午前9時に徒歩で中学校から図書館へ，Bさんは午前9時30分に自転車で図書館から中学校へ向かって，それぞれ一定の速さで進みました。'
         'Aさんは中学校からの道のりが1200mの地点で休憩してから図書館へ向かい，Bさんは休憩せずに中学校へ向かいました。グラフは，午前9時から \\(x\\) 分後の中学校からの道のりを \\(y\\) mとしたものです。<br>'
         'Uさん「Aさんは 0≦x≦20 で y＝60x」　Wさん「Aさんは 20≦x≦30 で <b>ア</b> 分間同じ場所にいた」<br>'
         'Uさん「Bさんは9時30分に出発して10分で1800m進んだから，y＝−180x＋<b>イ</b>」')


def graph(stage, w=300, h=230):
    x0, y0 = 45, h - 30
    sx = (w - 70) / 60
    sy = (h - 55) / 3000

    def P(x, y):
        return (x0 + x * sx, y0 - y * sy)
    s = line(P(0, 0), P(63, 0), '#000', 1.3) + line(P(0, 0), P(0, 3250), '#000', 1.3)
    s += text((P(63, 0)[0] + 2, y0 - 12), 'x(分)', 11, '#000', 'end') + text((x0 - 6, P(0, 3250)[1]), 'y(m)', 11, '#000', 'end')
    for xv in [20, 30, 40, 60]:
        s += line(P(xv, 0), P(xv, 3000), '#ccc', 0.8, '3,3') + text((P(xv, 0)[0], y0 + 12), str(xv), 11)
    for yv in [1200, 3000]:
        s += line(P(0, yv), P(60, yv), '#ccc', 0.8, '3,3') + text((x0 - 6, P(0, yv)[1]), str(yv), 11, '#000', 'end')
    s += text((x0 - 6, y0 + 8), '0', 11, '#000', 'end')
    # A
    s += pline([P(0, 0), P(20, 1200), P(30, 1200), P(60, 3000)], BLU, 2.4)
    s += text((P(60, 3000)[0] - 8, P(60, 3000)[1] + 4), 'A', 13, BLU, 'end', 'bold')
    # B
    xe = 140 / 3
    s += line(P(30, 3000), P(xe, 0), GRN, 2.4) + text((P(30, 3000)[0] - 6, P(30, 3000)[1] + 6), 'B', 13, GRN, 'end', 'bold')
    if stage == 1:
        s += line(P(20, 1200), P(30, 1200), RED, 4) + text((P(25, 1200)[0], P(25, 1200)[1] - 12), '10分', 13, RED, 'middle', 'bold')
        s += dot(P(30, 3000), 4, RED) + text((P(30, 3000)[0] + 8, P(30, 3000)[1] + 12), '(30, 3000)', 12, RED, 'start')
    if stage == 2:
        X = P(37.5, 1650)
        s += dot(X, 5, RED) + line(X, (x0, X[1]), RED, 1.2, '4,3') + text((x0 + 4, X[1] - 9), '1650', 12, RED, 'start', 'bold')
        s += text((X[0] + 10, X[1] - 2), 'すれちがう', 12, RED, 'start')
        s += text((P(52, 2400)[0], P(52, 2400)[1]), 'y＝60x−600', 11, BLU, 'start')
    if stage == 3:
        s += dot(P(xe, 0), 4, RED) + line(P(xe + 5, 0), P(60, 3000), ORG, 2.4, '6,3')
        s += line(P(xe, 0), P(xe + 5, 0), RED, 4)
        s += text((P(xe + 2, 0)[0], y0 - 14), '5分', 12, RED, 'middle', 'bold')
        s += sfrac((P(xe, 0)[0] - 2, y0 + 30), 140, 3, 11, RED)
    return svg(w, h + (24 if stage == 3 else 0), s)


def d31(no='⑴', unit='大問3'):
    h = head('1次関数の利用', unit + no, 'グラフを読む（ア・イ）')
    h += mondai(KAIWA + '<br>ア，イ にあてはまる数を求めなさい。（4点）', graph(0), 64) + answer('ア　10　　イ　8400')
    h += kata(['グラフが横にまっすぐ ＝ 止まっている', '直線が通る点の座標を式に代入して、切片を求める'])
    st1 = step(1, 'ア：止まっていた時間を読む', calc([(r'30-20=10\ (\text{分})', 'x＝20 から 30 まで、y は 1200 のまま')]) + why('時間はたつのに、道のりが増えていない → 休憩している。'), graph(1), 64)
    st2 = step(2, 'イ：B のグラフが通る点を代入する', '<p>B は 9 時 30 分（x＝30）に図書館（y＝3000）を出発 → 点 (30, 3000) を通る。</p>' + calc([
        (r'y=-180x+b', 'イを b とおく'),
        (r'3000=-180\times30+b', '(30, 3000) を代入'),
        (r'3000=-5400+b', ''),
        (r'b=3000+5400=8400', '−5400 を左へ移項'),
    ]))
    return problem([h, st1, st2 + miss(['× ア＝30（時刻を答えた） → ○ 聞かれているのは「何分間」', '× イ＝3000（出発点の y をそのまま入れた） → ○ x＝0 のときの値が切片'])])


def d32(no='⑵', unit='大問3'):
    h = head('1次関数の利用', unit + no, 'すれちがった地点（説明）')
    h += mondai('Aさんと Bさんがすれちがったのは，中学校からの道のりが何mの地点ですか。途中の説明も書いて求めなさい。（5点）') + answer('1650 mの地点')
    h += kata(['すれちがう ＝ 2 本のグラフの交点', 'A の休憩後の直線の式を、通る 2 点から求める', '2 つの式を連立方程式として解く'])
    h += first('B の式 y＝−180x＋8400 はもうわかっている。', 'A が休憩後に進んだ直線の式を求めて、交点を出す。')
    st1 = step(1, 'A の休憩後の式を求める', '<p>(30, 1200) から (60, 3000) へ進む。</p>' + calc([
        (r'\text{傾き}=\dfrac{3000-1200}{60-30}=\dfrac{1800}{30}=60', 'y の増加量 ÷ x の増加量'),
        (r'y=60x+b', ''),
        (r'1200=60\times30+b', '(30, 1200) を代入'),
        (r'1200=1800+b', ''),
        (r'b=-600', '1800 を左へ移項'),
    ]) + '<p>A：\\(y=60x-600\\)</p>')
    st2 = step(2, '連立方程式を解く', calc([
        (r'60x-600=-180x+8400', 'y どうしが等しい'),
        (r'60x+180x=8400+600', '移項'),
        (r'240x=9000', ''),
        (r'x=\dfrac{9000}{240}=\dfrac{75}{2}', '120で約分'),
        (r'y=60\times\dfrac{75}{2}-600', 'A の式に代入'),
        (r'=2250-600=1650', ''),
    ]), graph(2), 56)
    t = toan(['Aさんが休憩後に進んだようすを表す直線は，2点 (30, 1200)，(60, 3000) を通るから　\\(y=60x-600\\)',
              'Bさんが進んだようすを表す直線は　\\(y=-180x+8400\\)',
              'この2つの式を連立方程式として解くと　\\(x=\\frac{75}{2},\\ y=1650\\)',
              'よって　<b>中学校からの道のりが 1650 m の地点</b>'], '5')
    return problem([h, st1, st2, miss(['× A の最初の式 y＝60x と連立した → ○ すれちがうのは A が休憩したあと', '× x＝37.5 を答えた → ○ 聞かれているのは道のり y']) + t])


def d33(no='⑶', unit='大問3'):
    h = head('1次関数の利用', unit + no, '引き返した速さ')
    h += mondai('中学校に到着したBさんは，中学校に到着して5分後に図書館へ引き返したところ，午前10時に図書館に到着しました。Bさんが中学校から図書館へ向かって進んだときの速さは分速何mか求めなさい。ただし，同じ道を一定の速さで進んだものとします。（5点）') + answer('分速 360 m')
    h += kata(['中学校に着いた時刻 ＝ B の式で y＝0 のときの x', '出発した時刻 ＝ 着いた時刻 ＋ 5 分（分数は分母を 1 にして通分）', '速さ ＝ 道のり ÷ 時間'])
    st1 = step(1, 'B が中学校に着いた時刻', calc([
        (r'0=-180x+8400', 'y＝0（中学校）を代入'),
        (r'180x=8400', '−180x を左へ移項'),
        (r'x=\dfrac{8400}{180}=\dfrac{140}{3}', '60 で約分（46分40秒）'),
    ]), graph(3), 62)
    st2 = step(2, '引き返した時刻と、かかった時間', calc([
        (r'\dfrac{140}{3}+5=\dfrac{140}{3}+\dfrac{5}{1}', '5 は分母を 1 にする'),
        (r'=\dfrac{140}{3}+\dfrac{15}{3}=\dfrac{155}{3}', '分母を 3 に通分'),
        (r'60-\dfrac{155}{3}=\dfrac{60}{1}-\dfrac{155}{3}', '10 時は x＝60。60 も分母を 1 に'),
        (r'=\dfrac{180}{3}-\dfrac{155}{3}=\dfrac{25}{3}\ (\text{分})', '通分してひく'),
    ]))
    st3 = step(3, '速さを求める', calc([
        (r'3000\div\dfrac{25}{3}=3000\times\dfrac{3}{25}', 'わる分数はひっくり返してかける'),
        (r'=\overset{120}{\cancel{3000}}\times\dfrac{3}{\cancel{25}}=360', '3000÷25＝120、120×3'),
    ]))
    return problem([h, st1, st2, st3 + miss(['× 5 分をたし忘れる → ○ 中学校で 5 分止まってから出発', r'× 3000÷(60−46)＝214… → ○ 46分40秒 は \(\dfrac{140}{3}\) 分。分数のまま計算'])])


# ---------- 大問4 データ ----------
BOX = [('国語', 16, 24, 30, 34, 48), ('数学', 10, 18, 26, 32, 46), ('英語', 14, 22, 30, 34, 46)]


def boxfig(vals=True, hl=None, only=None):
    x0, x1 = 55, 395
    def X(v):
        return x0 + v / 50 * (x1 - x0)
    rows = [b for b in BOX if (only is None or b[0] == only)]
    H = 50 + 52 * len(rows)
    s = ''
    for v in range(0, 51, 10):
        s += line((X(v), 15), (X(v), H - 25), '#ccc', 0.8, '3,3') + text((X(v), H - 12), str(v), 12)
    for i, (nm, mn, q1, md, q3, mx) in enumerate(rows):
        y = 40 + i * 52
        s += text((x0 - 10, y), nm, 13, '#000', 'end', 'bold')
        s += line((X(mn), y), (X(q1), y)) + line((X(q3), y), (X(mx), y)) + line((X(mn), y - 8), (X(mn), y + 8)) + line((X(mx), y - 8), (X(mx), y + 8))
        fill = '#fff59d' if hl == nm else '#fff'
        s += '<rect x="%.1f" y="%.1f" width="%.1f" height="26" fill="%s" stroke="#000" stroke-width="1.6"/>' % (X(q1), y - 13, X(q3) - X(q1), fill)
        s += line((X(md), y - 13), (X(md), y + 13), '#000', 1.6)
        if vals:
            for v in (mn, q1, md, q3, mx):
                s += text((X(v), y - 20), str(v), 11, RED if v in (q1, q3) else '#555')
            s += text((X(mx) + 8, y), '箱 %d' % (q3 - q1), 12, BLU, 'start', 'bold')
    return svg(450, H, s)


def d41(no='⑴', unit='大問4'):
    h = head('データの活用', unit + no, '四分位範囲（箱ひげ図）')
    h += mondai('図1は，国語，数学，英語（各50点満点）のテストについて，1班の12人の得点を箱ひげ図に表したものです。ただし，得点は整数とします。四分位範囲が最小となる教科の四分位範囲を求めなさい。（4点）', boxfig(False), 82) + answer('10 点')
    h += kata(['四分位範囲 ＝ 第3四分位数 − 第1四分位数 ＝ 箱の長さ', 'ひげ（最小・最大）は使わない'])
    h += qhow([3, 5, 6, 8, 9, 10, 12, 13, 14, 16, 18, 20], '四分位数の求め方（例：データが 12 個のとき）')
    st1 = step(1, '箱の両はしを読む', boxfig(True, '国語'))
    st2 = step(2, '箱の長さをくらべる', calc([
        (r'\text{国語}\quad34-24=10', ''),
        (r'\text{数学}\quad32-18=14', ''),
        (r'\text{英語}\quad34-22=12', ''),
    ]) + '<p>いちばん小さいのは国語の <span class="r">10</span></p>')
    return problem([h, st1, st2 + miss(['× 範囲（最大−最小）でくらべた → ○ 四分位範囲は箱の長さだけ'])])


def cells(vals, marks=None, hl=None):
    marks = marks or {}
    h = '<table class="grid"><tr><th>番目</th>%s</tr><tr><th>得点</th>%s</tr></table>' % (
        ''.join('<th>%d</th>' % (i + 1) for i in range(len(vals))),
        ''.join('<td class="%s">%s</td>' % ('y' if (hl and i + 1 in hl) else '', v) for i, v in enumerate(vals)))
    return h


def d42(no='⑵', unit='大問4'):
    h = head('データの活用', unit + no, '中央値から x を求める')
    h += mondai('図1の数学の箱ひげ図は，次のデータをもとに作成しています。このとき，\\(x\\) の値を求めなさい。（6点）<br>'
                '数学のテストの得点（点）　20，\\(x\\)，12，20，10，16，28，34，30，40，46，30') + answer(m('x=24'))
    h += kata(['x 以外の 11 個を小さい順に並べる', '12 個のとき、中央値は 6 番目と 7 番目の平均', '数学の中央値は 26（箱の中の線）'])
    st1 = step(1, 'x 以外を小さい順に並べる', cells([10, 12, 16, 20, 20, 28, 30, 30, 34, 40, 46]) + '<p>これに x を入れると 12 個になる。</p>')
    st2 = step(2, 'x の場所を考える', '<p>中央値 26 ＝（6 番目＋7 番目）÷2 → 6 番目と 7 番目の和は 52。</p>'
               '<p>・x が 20 以下だと、6 番目＝20、7 番目＝28 → 平均 24 で ×</p>'
               '<p>・x が 28 以上だと、6 番目＝28、7 番目は 28 以上 → 平均 28 以上で ×</p>'
               '<p>→ x は 20 と 28 の間。6 番目が x、7 番目が 28。</p>'
               + cells([10, 12, 16, 20, 20, 'x', 28, 30, 30, 34, 40, 46], hl=[6, 7]))
    st3 = step(3, 'x を求めて確かめる', calc([
        (r'\dfrac{x+28}{2}=26', ''),
        (r'x+28=52', '両辺に 2 をかける'),
        (r'x=24', ''),
    ]) + '<p class="why">確かめ：x＝24 を入れて四分位数を求めると、箱ひげ図（最小 10・第1四分位数 18・中央値 26・第3四分位数 32・最大 46）と合う。</p>'
       + '<div style="width:150mm;margin:1mm auto 0">%s</div>' % qfig([10, 12, 16, 20, 20, 24, 28, 30, 30, 34, 40, 46], hl=[6]))
    return problem([h, st1, st2, st3 + miss(['× 並べかえずに、6 番目と 7 番目を読む → ○ 必ず小さい順に並べる'])])


def s43(no='⑶', unit='大問4'):
    h = head('データの活用', unit + no, '9 番目のとりうる値')
    h += mondai('図1の英語（最小値14，第1四分位数22，中央値30，第3四分位数34，最大値46）について，得点を小さい方から順に並べると，6番目の値が30となりました。このとき，小さい方から9番目の得点としてとりうる値をすべて求めなさい。（6点）', boxfig(True, None, '英語'), 70) + answer('30，31，32，33，34')
    h += kata(['12 個：中央値は 6・7 番目の平均、第3四分位数は 9・10 番目の平均', '「小さい順」だから、うしろの番目ほど同じか大きい'])
    st1 = step(1, '7 番目を求める', '<p>12 個なので、中央値は 6 番目と 7 番目の平均、第3四分位数は 9 番目と 10 番目の平均（下の図）。</p>' + calc([
        (r'\dfrac{30+(7\text{番目})}{2}=30', '中央値＝30'),
        (r'7\text{番目}=30', ''),
    ]) + '<div style="width:150mm;margin:1mm auto 0">%s</div>' % qfig([14, '', '', '', '', 30, 30, '', '?', '', '', 46], box=False, hl=[6, 7, 9, 10]))
    st2 = step(2, '9 番目と 10 番目の和', calc([
        (r'\dfrac{(9\text{番目})+(10\text{番目})}{2}=34', '第3四分位数＝34'),
        (r'(9\text{番目})+(10\text{番目})=68', ''),
    ]))
    st3 = step(3, '9 番目の範囲をしぼる', calc([
        (r'9\text{番目}\geqq30', '7 番目（30）より前にはならない'),
        (r'9\text{番目}\leqq10\text{番目}=68-9\text{番目}', '9 番目は 10 番目以下'),
        (r'2\times(9\text{番目})\leqq68\ \to\ 9\text{番目}\leqq34', ''),
    ]) + '<p>得点は整数なので　<span class="r">30，31，32，33，34</span></p>')
    return problem([h, st1, st2, st3 + miss(['× 34 をぬかす → ○ 9 番目と 10 番目が両方 34（同点）でもよい', '× 31〜33 だけ → ○ 30 も入る（7〜9 番目が同点）'])])


# ---------- 学校選択 大問5 直方体 ----------
def box3d(stage):
    # 直方体 ABCD−EFGH 底面 3×3、高さ12。A前左上 B前右上 C後右上 D後左上
    a, hgt = 60, 200
    dx, dy = 40, -30
    E = (40, 250)
    F = (E[0] + a, E[1])
    H = (E[0] + dx, E[1] + dy)
    G = (F[0] + dx, F[1] + dy)
    A = (E[0], E[1] - hgt)
    B = (F[0], F[1] - hgt)
    D = (H[0], H[1] - hgt)
    C = (G[0], G[1] - hgt)
    P = dict(A=A, B=B, C=C, D=D, E=E, F=F, G=G, H=H)
    s = ''
    if stage == 1:
        s += poly([A, E, G, C], '#bbdefb', BLU, 1.5, 0.5)
    for u, v in ['AB', 'BC', 'CD', 'DA', 'EF', 'FG', 'AE', 'BF', 'CG']:
        s += line(P[u], P[v], '#000', 1.5)
    for u, v in ['EH', 'HG', 'DH']:
        s += line(P[u], P[v], '#000', 1.1, '4,3')
    s += line(A, G, RED, 2)
    if stage == 1:
        Mx = lerp(A, G, 144 / 162)
        s += line(E, Mx, ORG, 2) + dot(Mx, 3.5, ORG) + text((Mx[0] + 12, Mx[1]), 'M', 14, ORG, 'middle', 'bold')
    if stage == 2:
        O = lerp(A, G, 0.5)
        Pp = lerp(B, F, 0.5)
        s += poly([O, G, Pp], '#ffe082', ORG, 1.8, 0.8) + dot(O, 3.5, RED) + dot(Pp, 3.5, RED)
        s += text((O[0] - 12, O[1] - 4), 'O', 14, RED, 'middle', 'bold') + text((Pp[0] + 12, Pp[1]), 'P', 14, RED, 'middle', 'bold')
    off = dict(A=(-12, -4), B=(4, -12), C=(12, -6), D=(-4, -12), E=(-12, 6), F=(6, 12), G=(12, 4), H=(-12, -2))
    for n in 'ABCDEFGH':
        s += text((P[n][0] + off[n][0], P[n][1] + off[n][1]), n, 14)
    return svg(160, 270, s)


def rectAEGC(stage):
    # 長方形 AEGC：AE＝12（たて）、EG＝3√2（横）
    k = 15.5
    w = 3 * math.sqrt(2) * k
    A = (40, 20)
    E = (40, 20 + 12 * k)
    G = (40 + w, E[1])
    C = (40 + w, 20)
    s = poly([A, E, G, C], '#e3f2fd', BLU, 1.6, 0.6) + line(A, G, RED, 2)
    if stage >= 1:
        M = lerp(A, G, 144 / 162)
        s += poly([A, E, M], '#ffe082', ORG, 1.8, 0.8) + rightmark(M, A, E, 8, ORG) + dot(M, 3.5, ORG)
        s += text((M[0] + 12, M[1] - 4), 'M', 14, ORG, 'middle', 'bold')
    s += rightmark(E, A, G, 9)
    s += text((A[0] - 12, A[1]), 'A') + text((E[0] - 12, E[1] + 4), 'E') + text((G[0] + 12, G[1] + 4), 'G') + text((C[0] + 12, C[1]), 'C')
    s += text((A[0] - 20, (A[1] + E[1]) / 2), '12', 14, BLU, 'middle', 'bold') + text(((E[0] + G[0]) / 2, E[1] + 16), '3√2', 13, BLU, 'middle', 'bold')
    s += text(((A[0] + G[0]) / 2 + 22, (A[1] + G[1]) / 2 - 20), '9√2', 13, RED, 'middle', 'bold')
    return svg(150, 230, s)


def sq3():
    s = poly([(30, 20), (30, 110), (120, 110), (120, 20)], '#e3f2fd', BLU, 1.6, 0.6) + line((30, 110), (120, 20), RED, 2)
    s += text((18, 20), 'H') + text((18, 115), 'E') + text((132, 115), 'F') + text((132, 20), 'G')
    s += text((75, 126), '3', 14, BLU, 'middle', 'bold') + text((16, 65), '3', 14, BLU, 'middle', 'bold') + text((85, 55), '3√2', 13, RED, 'middle', 'bold')
    return svg(150, 140, s)


def s51(no='⑴', unit='大問5'):
    h = head('空間図形', unit + no, '直方体の対角線と三角形の面積')
    h += mondai('図1のような，1辺の長さが3cmの正方形を底面とし，高さが12cmの直方体ABCD−EFGHがあります。対角線AGをひきます。頂点Eから対角線AGに垂線をひき，AGとの交点をMとするとき，△AEMの面積を求めなさい。（6点）', box3d(0), 34) + answer(m(r'16\sqrt2\ \text{cm}^2'))
    from p_zukei import SANHEI
    h += SANHEI
    h += kata(['A, E, G, C をふくむ長方形 AEGC を取り出して、平面で考える', '三平方の定理で EG と AG を出す', '直角三角形 AEG の面積を 2 通りで表して EM を出す'])
    h += first('△AEM は長方形 AEGC の中にある。', '立体のままではなく、長方形 AEGC を平面の図にかく。')
    st1 = step(1, '底面の対角線 EG を求める（真上から見た図）', '<div class="sflex"><div class="stx">%s</div><div style="width:42mm">%s</div></div>' % (calc([
        (r'EG^2=3^2+3^2=18', '直角三角形 EFG で 底辺²＋高さ²＝斜辺²'),
        (r'EG=\sqrt{18}=\sqrt{3\times3\times2}=3\sqrt2', '3 が 2 つ → 3 が外へ'),
    ]) + rladder(18), sq3()))
    st2 = step(2, '長方形 AEGC を取り出して AG を求める', '<div class="sflex"><div class="stx">%s</div><div>%s</div></div>' % (calc([
        (r'AG^2=12^2+(3\sqrt2)^2', '直角三角形 AEG で三平方'),
        (r'=144+18=162', '(3√2)²＝9×2＝18'),
        (r'AG=\sqrt{162}=\sqrt{3\times3\times3\times3\times2}', '右のはしご算'),
        (r'=3\times3\sqrt2=9\sqrt2', '3 のペアが 2 組'),
    ]), rladder(162, eq=False)))
    st3 = step(3, '面積を 2 通りで表して EM を求める', calc([
        (r'\dfrac{1}{2}\times AE\times EG=\dfrac{1}{2}\times AG\times EM', '△AEG の面積（底辺を変える）'),
        (r'12\times3\sqrt2=9\sqrt2\times EM', '両辺を 2 倍'),
        (r'EM=\dfrac{36\sqrt2}{9\sqrt2}=4', '√2 が消える。36÷9＝4'),
    ]), rectAEGC(1), 40)
    st4 = step(4, 'AM を求めて面積を出す', '<div class="sflex"><div class="stx">%s</div><div>%s</div></div>' % (calc([
        (r'AM^2=12^2-4^2=144-16=128', '直角三角形 AEM で三平方'),
        (r'AM=\sqrt{128}=\sqrt{2\times2\times2\times2\times2\times2\times2}', '右のはしご算'),
        (r'=2\times2\times2\sqrt2=8\sqrt2', '2 のペアが 3 組'),
        (r'\triangle AEM=\dfrac{1}{2}\times8\sqrt2\times4=16\sqrt2', ''),
    ]), rladder(128, eq=False)))
    return problem([h, st1, st2, st3, st4 + miss(['× EG＝3 にした → ○ 正方形の対角線は 3√2', '× △AEG の面積を答えた → ○ 聞かれているのは △AEM'])])


def cone():
    s = ''
    A, G = (30, 120), (330, 120)
    O = (180, 120)
    s += line(A, G, RED, 1.6, '6,4') + text((A[0] - 4, A[1] - 12), 'A', 14, RED) + text((G[0] + 10, G[1]), 'G', 14)
    Ptop = (180, 65)
    Pbot = (180, 175)
    s += '<ellipse cx="180" cy="120" rx="16" ry="55" fill="#ffe082" fill-opacity="0.6" stroke="#000" stroke-width="1.4"/>'
    s += poly([Ptop, G, Pbot], 'none', '#000', 1.4)
    s += poly([O, G, Ptop], '#ffcc80', ORG, 1.8, 0.7)
    s += dot(O, 3.5, RED) + text((O[0] - 12, O[1] + 12), 'O', 14, RED, 'middle', 'bold') + text((Ptop[0], Ptop[1] - 12), 'P', 14, RED, 'middle', 'bold')
    s += text((168, 92), '半径 OP', 12, BLU, 'end', 'bold') + text((255, 134), '高さ OG', 12, BLU, 'middle', 'bold')
    s += rightmark(O, Ptop, G, 8)
    return svg(360, 190, s)


def s52(no='⑵', unit='大問5'):
    h = head('空間図形', unit + no, '回転体（円すい）の体積')
    h += mondai('図3のように，対角線AGの中点をOとします。Oから辺BFに垂線をひき，BFとの交点をPとするとき，△OGPを対角線AGを軸として1回転させてできる立体の体積を求めなさい。（6点）', box3d(2), 34) + answer(m(r'\dfrac{27\sqrt2}{4}\pi\ \text{cm}^3'))
    h += kata(['OP が軸 AG に垂直なら、△OGP を回すと「半径 OP、高さ OG の円すい」', 'O を通る高さ 6cm の断面（正方形）を平面でかいて OP を出す', r'円すいの体積＝\(\dfrac{1}{3}\times\pi\times(\text{半径})^2\times\text{高さ}\)'])
    h += ''
    # 高さ6の断面図
    def sec():
        s = poly([(30, 20), (30, 130), (140, 130), (140, 20)], '#e3f2fd', BLU, 1.6, 0.6)
        O = (85, 75)
        P = (140, 130)
        s += line(O, P, RED, 2.2) + dot(O, 3.5, RED) + dot(P, 3.5, RED) + text((O[0] - 12, O[1] - 6), 'O', 14, RED) + text((P[0] + 12, P[1] + 4), 'P', 14, RED)
        s += line((30, 20), (140, 130), '#999', 1, '4,3')
        s += text((85, 147), '3', 14, BLU, 'middle', 'bold') + text((16, 75), '3', 14, BLU, 'middle', 'bold') + sfrac((128, 90), '3√2', 2, 12, RED)
        return svg(170, 160, s)
    st1 = step(1, '高さ 6cm の断面で OP を求める', '<p>O は直方体の真ん中（高さ 6cm）。P は BF の真ん中。O を通る水平な断面は 1 辺 3cm の正方形で、O はその中心、P はかど。</p>' + calc([
        (r'OP=\dfrac{1}{2}\times(\text{対角線})', 'OP は対角線の半分'),
        (r'=\dfrac{1}{2}\times3\sqrt2=\dfrac{3\sqrt2}{2}', '対角線 3√2 は ⑴ と同じ'),
    ]), sec(), 46)
    st2 = step(2, '回転させた形を見る', '<p>OP は軸 AG と垂直（O は中心、OP は水平）。だから △OGP を AG のまわりに回すと、<b>半径 OP、高さ OG の円すい</b>。</p>' + calc([
        (r'OG=\dfrac{1}{2}AG=\dfrac{1}{2}\times9\sqrt2=\dfrac{9\sqrt2}{2}', 'AG＝9√2 は ⑴ で求めた'),
    ]) + cone())
    st3 = step(3, '円すいの体積', calc([
        (r'\dfrac{1}{3}\times\pi\times\left(\dfrac{3\sqrt2}{2}\right)^2\times\dfrac{9\sqrt2}{2}', ''),
        (r'=\dfrac{1}{3}\times\pi\times\dfrac{18}{4}\times\dfrac{9\sqrt2}{2}', '(3√2)²＝9×2＝18、2²＝4'),
        (r'=\dfrac{18\times9\sqrt2}{3\times4\times2}\pi', '分子どうし、分母どうしをかける'),
        (r'=\dfrac{162\sqrt2}{24}\pi', ''),
        (r'=\dfrac{27\sqrt2}{4}\pi\ (\text{cm}^3)', '6 で約分'),
    ]))
    return problem([h, st1, st2, st3 + miss([r'× \(\dfrac{1}{3}\) をかけ忘れる → ○ 円すいは円柱の \(\dfrac{1}{3}\)', '× 半径を OG、高さを OP と逆にする → ○ 軸の上にある OG が高さ'])])


# ---------- 四分位数の求め方（12 個のとき）の図 ----------
def qfig(vals, top=50, box=True, hl=None):
    """vals: 小さい順の 12 個（数 or 文字）。box=True なら下に箱ひげ図をかいて矢印でつなぐ"""
    cw, x0 = 40, 40
    cx = lambda i: x0 + cw * (i - 0.5)          # i 番目のセルの中心
    s = ''
    # 前半・後半
    for a, b, t in [(1, 6, '前半 6 個'), (7, 12, '後半 6 個')]:
        xa, xb = x0 + cw * (a - 1) + 4, x0 + cw * b - 4
        s += '<path d="M%.1f 42 Q%.1f 28 %.1f 28 L%.1f 28 Q%.1f 28 %.1f 42" fill="none" stroke="#666" stroke-width="1.4"/>' % (xa, xa, xa + 10, xb - 10, xb, xb)
        s += text(((xa + xb) / 2, 16), t, 15, '#444', 'middle', 'bold')
    # セル
    for i in range(1, 13):
        x = x0 + cw * (i - 1)
        f = '#fff59d' if (hl and i in hl) else '#fff'
        s += '<rect x="%d" y="50" width="%d" height="38" fill="%s" stroke="#444" stroke-width="1.3"/>' % (x, cw, f)
        s += text((cx(i), 69), str(vals[i - 1]), 17, '#000', 'middle', 'bold')
        s += text((cx(i), 100), '%d' % i, 11, '#888')
    # 区切り
    s += line((x0 + cw * 6, 38), (x0 + cw * 6, 112), RED, 3.2)
    s += line((x0 + cw * 3, 44), (x0 + cw * 3, 112), GRN, 2.4, '5,3') + line((x0 + cw * 9, 44), (x0 + cw * 9, 112), BLU, 2.4, '5,3')
    # 平均するペア → 名前
    labs = [(3, GRN, '第1四分位数', '3番目と4番目の平均'), (6, RED, '中央値（第2四分位数）', '6番目と7番目の平均'), (9, BLU, '第3四分位数', '9番目と10番目の平均')]
    num = all(isinstance(v, (int, float)) for v in vals)
    qv = {}
    for k, c, nm, how in labs:
        xm = x0 + cw * k
        s += '<path d="M%.1f 114 L%.1f 122 L%.1f 122 L%.1f 114" fill="none" stroke="%s" stroke-width="2"/>' % (cx(k), cx(k), cx(k + 1), cx(k + 1), c)
        if num:
            v = (vals[k - 1] + vals[k]) / 2
            qv[k] = v
            how2 = '(%g＋%g)÷2＝%g' % (vals[k - 1], vals[k], v)
        else:
            how2 = how
        ly = 205 if k == 6 else 155
        s += arrow_label((xm, ly), (xm, 124), nm + '\n' + how2, 14, c, '#fff')
    H = 235
    if box and num:
        lo, hi = 0, max(vals) + (10 - max(vals) % 10) % 10
        X = lambda v: x0 + 10 + (v - lo) / (hi - lo) * (cw * 12 - 20)
        y = 300
        for v in range(lo, hi + 1, 10 if hi > 20 else 5):
            s += line((X(v), y + 22), (X(v), y + 28), '#999', 1) + text((X(v), y + 38), str(v), 12, '#666')
        s += line((X(lo), y + 22), (X(hi), y + 22), '#999', 1)
        mn, mx = vals[0], vals[-1]
        s += line((X(mn), y), (X(qv[3]), y)) + line((X(qv[9]), y), (X(mx), y))
        s += line((X(mn), y - 9), (X(mn), y + 9)) + line((X(mx), y - 9), (X(mx), y + 9))
        s += '<rect x="%.1f" y="%d" width="%.1f" height="26" fill="#fff" stroke="#000" stroke-width="1.6"/>' % (X(qv[3]), y - 13, X(qv[9]) - X(qv[3]))
        s += line((X(qv[6]), y - 13), (X(qv[6]), y + 13), RED, 2.4)
        for k, c, nm, how in labs:
            s += line((x0 + cw * k, 228 if k == 6 else 178), (X(qv[k]), y - 16), c, 1.6, '4,3') + dot((X(qv[k]), y - 14), 3.5, c)
        s += line((cx(1), 88), (X(mn), y - 10), '#999', 1.2, '2,3') + line((cx(12), 88), (X(mx), y - 10), '#999', 1.2, '2,3')
        s += text((X(mn), y + 52), '最小値', 12, '#666') + text((X(mx), y + 52), '最大値', 12, '#666')
        s += '<path d="M%.1f %d L%.1f %d" stroke="%s" stroke-width="2"/>' % (X(qv[3]), y + 62, X(qv[9]), y + 62, ORG)
        s += line((X(qv[3]), y + 14), (X(qv[3]), y + 66), ORG, 1, '2,2') + line((X(qv[9]), y + 14), (X(qv[9]), y + 66), ORG, 1, '2,2')
        s += text(((X(qv[3]) + X(qv[9])) / 2, y + 76), '四分位範囲（箱の長さ）', 13, ORG, 'middle', 'bold')
        H = 390
    return svg(x0 * 2 + cw * 12, H, s)


def qhow(vals, title='四分位数の求め方（データが 12 個のとき）'):
    return ('<div class="kos"><div class="ksh">覚えよう（公式）　%s</div><div class="ksb">'
            '<p>① 小さい順に並べて、<b class="r">真ん中（赤い線）</b>で前半 6 個・後半 6 個に分ける。</p>'
            '<p>② 前半の真ん中が<b style="color:%s">第1四分位数</b>、全体の真ん中が<b class="r">中央値</b>、後半の真ん中が<b style="color:%s">第3四分位数</b>。'
            'ちょうど間にあるときは、両どなりの 2 つをたして 2 でわる（平均）。</p>'
            '<p>③ 箱ひげ図の<b>箱</b>は 第1四分位数 から 第3四分位数 まで。箱の長さ＝<b>四分位範囲</b>（第3四分位数 − 第1四分位数）。</p>'
            '<div style="width:150mm;margin:1mm auto 0">%s</div></div></div>') % (title, GRN, BLU, qfig(vals))
