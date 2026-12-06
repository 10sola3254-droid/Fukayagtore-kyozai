# -*- coding: utf-8 -*-
"""東京成徳大深谷 2024年度 数学 類題プリント（大問1〜5）  python3 m2024.py [番号...]"""
import sys
from mfigs25 import *   # noqa

Y = '2024'


def side(body, fig, w=55):
    return '<div class="sflex"><div class="stx">%s</div><div class="sfig" style="width:%dmm">%s</div></div>' % (body, w, fig)


def tbl(rows):
    h = '<table class="grid">'
    for i, r in enumerate(rows):
        h += '<tr>' + ''.join(('<th>%s</th>' if (i == 0 or j == 0) else '<td>%s</td>') % c for j, c in enumerate(r)) + '</tr>'
    return h + '</table>'


# ---------- 図 ----------
def fig_net(cells, color=None, s=34):
    """cells: {名前: (列, 行)}。color: {名前: 色}"""
    color = color or {}
    cmax = max(c for c, r in cells.values()) + 1
    rmax = max(r for c, r in cells.values()) + 1
    f = Fig(cmax * s + 12, rmax * s + 12)
    for k, (c, r) in cells.items():
        x, y = 6 + c * s, 6 + r * s
        f.poly([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], '#111', 1.6, fill=color.get(k, '#fff'))
        f.text(x + s / 2, y + s / 2 + 6, k, 16, bold=True)
    return f.svg()


NET_A = {'ア': (0, 0), 'イ': (1, 0), 'ウ': (2, 0), 'エ': (1, 1), 'オ': (1, 2), 'カ': (1, 3)}
NET_B = {'オ': (2, 0), 'イ': (0, 1), 'ア': (1, 1), 'ウ': (2, 1), 'エ': (3, 1), 'カ': (1, 2)}


def fig_zig(a, b, x='x', mode=0):
    """ℓ∥m、ℓ 上の A から P へ、P から m 上の B へ。角 a（A）、b（B）、x（P）"""
    f = Fig(250, 170)
    A = (40, 30); B = (40, 140); P = (150, 85)
    f.line(10, 30, 240, 30, '#111', 1.8); f.line(10, 140, 240, 140, '#111', 1.8)
    f.text(232, 22, 'ℓ', 16, italic=True); f.text(232, 158, 'm', 16, italic=True)
    f.line(*A, *P, '#111', 1.8); f.line(*P, *B, '#111', 1.8)
    if mode:
        f.line(10, 85, 240, 85, '#1f6fb5', 1.6, '6,4')
        f.text(200, 80, 'n（ℓ と平行）', 11, '#1f6fb5')
    f.text(A[0] + 34, A[1] + 16, a, 14, '#1f4e79', bold=True)
    f.text(B[0] + 34, B[1] - 8, b, 14, '#1f4e79', bold=True)
    f.text(P[0] - 22, P[1] + 5, x, 15, '#c00000', bold=True)
    if mode:
        f.text(P[0] - 24, P[1] - 10, a, 12, '#d9822b', bold=True)
        f.text(P[0] - 24, P[1] + 20, b, 12, '#d9822b', bold=True)
    f.text(A[0], A[1] - 8, 'A', 14, bold=True); f.text(B[0], B[1] + 16, 'B', 14, bold=True); f.text(P[0] + 10, P[1] + 4, 'P', 14, bold=True)
    return f.svg()


def fig_board(n, back, path=None):
    """S,1..n-1,G のすごろく。back：止まると S にもどるマス"""
    s = 34
    f = Fig((n + 1) * s + 20, 78)
    names = ['S'] + [str(i) for i in range(1, n)] + ['G']
    for i, k in enumerate(names):
        x = 10 + i * s
        fill = '#ffe0e0' if i == back else ('#fff3c4' if k in 'SG' else '#fff')
        f.poly([(x, 14), (x + s, 14), (x + s, 14 + s), (x, 14 + s)], '#111', 1.6, fill=fill)
        f.text(x + s / 2, 14 + s / 2 + 6, k, 15, bold=True)
    xb = 10 + back * s + s / 2
    f.text(xb, 66, '止まると S へ', 11, '#c00000', bold=True)
    return f.svg()


def fig_x(mode=0):
    """線分 AB と CD が M で交わる。AC と DB"""
    f = Fig(230, 170)
    A = (30, 40); B = (200, 130); C = (60, 140); D = (170, 30); M = (115, 85)
    if mode:
        f.poly([A, C, M], 'none', 0, fill='#fbd9bd'); f.poly([B, D, M], 'none', 0, fill='#dfe7f1')
    f.line(*A, *B); f.line(*C, *D); f.line(*A, *C); f.line(*D, *B)
    for p, k, dx, dy in [(A, 'A', -10, -6), (B, 'B', 10, 10), (C, 'C', -10, 12), (D, 'D', 10, -6), (M, 'M', 0, -12)]:
        f.text(p[0] + dx, p[1] + dy, k, 15, bold=True)
    return f.svg()


def p24(mode=0, A=(-4, 4), Bp=(8, 16), a=0.25, px=4, rng=(-6, 10, -2, 19), lab=True):
    pl = Plane(250, 270, *rng)
    xm = (rng[3] / a) ** 0.5
    pl.curve(lambda x: a * x * x, -xm, xm)
    k = (Bp[1] - A[1]) / (Bp[0] - A[0]); b = A[1] - k * A[0]
    pl.curve(lambda x: k * x + b, rng[0], rng[1])
    pl.pt(A, 'A', -12, -8); pl.pt(Bp, 'B', -14, -4)
    if mode >= 1:
        P = (px, a * px * px); Q = (px, k * px + b)
        pl.seg((px, rng[2]), (px, rng[3]), '#1f6fb5', 1.6, '6,4'); pl.lab((px, rng[3]), 'ℓ', 10, 12, 15, '#1f6fb5')
        if mode == 1:
            pl.poly([(pl.X(A[0]), pl.Y(A[1])), (pl.X(P[0]), pl.Y(P[1])), (pl.X(Q[0]), pl.Y(Q[1]))], '#d9822b', 2, fill='#fff3e0')
            pl.seg(P, Q, '#c00000', 3.5)
        pl.pt(P, 'P', 12, 10); pl.pt(Q, 'Q', 12, -4)
    if mode == 2:
        M = ((A[0] + Bp[0]) / 2, (A[1] + Bp[1]) / 2)
        pl.pt(M, 'M', -14, -8, c='#c00000')
    return pl.svg()


# ============================ 大問1 ============================
def d1():
    A = [
        q('A1', '右の展開図を組み立ててできる立方体で，面エと平行になる面を記号で答えなさい。', h=40, fig=fig_net(NET_A), figw=30),
        q('A2', '右の図で，ℓ∥m のとき，∠x の大きさを求めなさい。', h=40, fig=fig_zig('40°', '30°'), figw=55),
    ]
    AANS = [
        ak('A1', 'カ', side('<p>立方体の展開図では、<b>1 つとばした面</b>どうしが向かい合う（平行）。</p>'
                           '<p>たてに並んだ イ・エ・オ・カ で、エ と 1 つとばした面は <b>カ</b>。（イ と オ、ア と ウ も向かい合う）</p>',
                           fig_net(NET_A, {'エ': '#bbdefb', 'カ': '#ffe0b2'}), 30)
           + mi('となりの面（イ・オ）を選ばない。となりの面は組み立てるとくっつく。')),
        ak('A2', m(r'70^\circ'), side(calc([(r'x=40^\circ+30^\circ', 'P を通り ℓ に平行な直線 n をひく'), (r'=70^\circ', '上は ℓ と n の錯角、下は n と m の錯角')]),
                                       fig_zig('40°', '30°', mode=1), 55)
           + mi('40°＋30° を 180° からひかない。折れ曲がった角は「左右の角の和」。')),
    ]
    Bq = [q('B', '次の問いに答えなさい。', [
        (r'(1)　\(4-(-18)\div3\div2\) を計算しなさい。', 14),
        (r'(2)　\(\sqrt{50}+\sqrt3\times\sqrt6\) を計算しなさい。', 18),
        (r'(3)　\(\dfrac{5}{6}a\div\left(-\dfrac{10}{9}\right)\) を計算しなさい。', 18),
        (r'(4)　\(2(3a-b)-3(a-2b)\) を計算しなさい。', 14),
        (r'(5)　\(\sqrt{48}-\dfrac{9}{\sqrt3}\) を計算しなさい。', 20),
        (r'(6)　2次方程式 \(x^2-3x-5=0\) を解きなさい。', 22),
    ]), q('B', '（つづき）', [
        ('(7)　右の展開図を組み立ててできる立方体で，面オと平行になる面を記号で答えなさい。<div style="width:40mm;margin:1mm auto 0">%s</div>' % fig_net(NET_B), 30),
        ('(8)　右の図で，ℓ∥m のとき，∠x の大きさを求めなさい。<div style="width:58mm;margin:1mm auto 0">%s</div>' % fig_zig('38°', '46°'), 30),
    ])]
    BANS = [
        ak('(1)', m('7'), calc([(r'4-(-18)\div3\div2', 'わり算を先に、左から'), (r'=4-(-6)\div2', '−18÷3＝−6'), (r'=4-(-3)', '−6÷2＝−3'), (r'=4+3=7', '− (−3) は ＋3')])),
        ak('(2)', m(r'8\sqrt2'), '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (ladder(50, [2, 5, 5]), calc([
            (r'\sqrt{50}=5\sqrt2', '左のはしご算'), (r'\sqrt3\times\sqrt6=\sqrt{18}=3\sqrt2', '18＝2×3×3'), (r'5\sqrt2+3\sqrt2=8\sqrt2', '')])) + LADDER_NOTE),
        ak('(3)', m(r'-\dfrac{3}{4}a'), calc([
            (r'\dfrac{5}{6}a\div\left(-\dfrac{10}{9}\right)=\dfrac{5}{6}a\times\left(-\dfrac{9}{10}\right)', 'わる数を逆数にしてかける'),
            (r'=-\dfrac{5\times9\times a}{6\times10}', '− が 1 つ → 答えは −'),
            (r'=-\dfrac{\overset{1}{\cancel{5}}\times\overset{3}{\cancel{9}}\times a}{\underset{2}{\cancel{6}}\times\underset{2}{\cancel{10}}}=-\dfrac{3}{4}a', '5 と 10、9 と 6 で約分')])
           + mi('逆数にしないで 5/6 ÷ 10/9 を「分子どうし÷」で計算しない。')),
        ak('(4)', m('3a+4b'), calc([(r'2(3a-b)-3(a-2b)', ''), (r'=6a-2b-3a+6b', '−3 を a と −2b の両方にかける（−3×(−2b)＝＋6b）'), (r'=3a+4b', '')])),
        ak('(5)', m(r'\sqrt3'), calc([
            (r'\sqrt{48}=4\sqrt3', '48＝4×4×3'),
            (r'\dfrac{9}{\sqrt3}=\dfrac{9\times\sqrt3}{\sqrt3\times\sqrt3}=\dfrac{9\sqrt3}{3}=3\sqrt3', '分母と分子に √3 をかける'),
            (r'4\sqrt3-3\sqrt3=\sqrt3', '√3 が 4 こ − 3 こ ＝ 1 こ')]) + mi(r'\(4\sqrt3-3\sqrt3=1\) としない。√3 が 1 こ残る。')),
        ak('(6)', m(r'x=\dfrac{3\pm\sqrt{29}}{2}'), calc([
            (r'x=\dfrac{-(-3)\pm\sqrt{(-3)^2-4\times1\times(-5)}}{2\times1}', 'a＝1，b＝−3，c＝−5'),
            (r'=\dfrac{3\pm\sqrt{9+20}}{2}', '−4×1×(−5)＝＋20'),
            (r'=\dfrac{3\pm\sqrt{29}}{2}', '')]) + mi('(−3)² を −9 にしない。')),
        ak('(7)', 'カ', side('<p>横に並んだ イ・ア・ウ・エ では、イとウ、アとエが向かい合う。</p><p>残りの オ と カ が向かい合う（組み立てると上と下になる）。</p>',
                             fig_net(NET_B, {'オ': '#bbdefb', 'カ': '#ffe0b2'}), 40) + mi('オのとなりのウを選ばない。')),
        ak('(8)', m(r'84^\circ'), side(calc([(r'x=38^\circ+46^\circ=84^\circ', 'P を通り ℓ に平行な直線をひき、錯角を 2 つたす')]), fig_zig('38°', '46°', mode=1), 55)),
    ]
    return dict(year=Y, dai='大問1', title='小問集合（計算・展開図・平行線と角）',
                kata='① ÷ が先、左から順に ② √ ははしご算で外に出してからたす ③ 分数でわる → 逆数をかける ④ 分配法則は符号ごとかける ⑤ 分母の √ は有理化 '
                     '⑥ 解の公式 ⑦ 展開図は 1 つとばした面が平行 ⑧ 折れ線の角は平行な線をひいて錯角の和',
                A=A, AANS=AANS, B=Bq, BANS=BANS, btime='目標 15分（本番の大問1と同じ8問）', atime='目標 各4分')


# ============================ 大問2 ============================
def d2():
    A = [
        q('A1', '家から駅まで 5 km あります。はじめ時速 4 km で \\(x\\) km 歩き，そのあと時速 10 km で \\(y\\) km 走りました。下の表の □ に入る式を書きなさい。'
          '<div style="width:110mm;margin:1mm auto 0">%s</div>' % tbl([['', '歩き', '走り', '合計'], ['道のり', r'\(x\) km', r'\(y\) km', '5 km'], ['速さ', '時速 4 km', '時速 10 km', ''], ['時間', '□ 時間', '□ 時間', '']]), h=30),
        q('A2', r'連立方程式 \(\begin{cases}x+y=8\\ \dfrac{x}{2}+\dfrac{y}{6}=2\end{cases}\) を解きなさい。', h=60),
    ]
    AANS = [
        ak('A1', m(r'\dfrac{x}{4}') + ' 時間，' + m(r'\dfrac{y}{10}') + ' 時間', '<p><b>時間 ＝ 道のり ÷ 速さ</b>。x km を時速 4 km → \\(x\\div4=\\dfrac{x}{4}\\)（時間）。</p>'
           '<p class="g">「は・じ・き」：道のり ＝ 速さ × 時間、時間 ＝ 道のり ÷ 速さ、速さ ＝ 道のり ÷ 時間。</p>' + mi('4x としない。時間はわり算。')),
        ak('A2', m(r'x=2,\ y=6'), step(1, '分数の式に分母の最小公倍数 6 をかける', calc([(r'\dfrac{x}{2}\times6+\dfrac{y}{6}\times6=2\times6', '右辺の 2 にもかける'), (r'3x+y=12', '')]))
           + step(2, 'ひいて y を消す', hissan([dict(lab='', t=['3x', '+y', '=', '12']), dict(lab='', op='-)', t=['x', '+y', '=', '8']), dict(line=True, t=['2x', '', '=', '4'])])
                  + calc([(r'x=2', ''), (r'2+y=8,\ y=6', '')]))
           + mi('右辺の 2 に 6 をかけ忘れない（3x＋y＝2 としない）。')),
    ]
    Bq = [q('B', r'家から 9 km はなれた公園へ行きます。とちゅうの駅までは時速 3 km で歩き，駅からは自転車で時速 12 km で向かったところ，全部で 1 時間 30 分かかりました。歩いた道のりを \(x\) km，自転車で走った道のりを \(y\) km とします。次の問いに答えなさい。', [
        ('(1)　連立方程式をつくりなさい。', 50),
        ('(2)　(1) の連立方程式を解いて，歩いた道のりと自転車で走った道のりを求めなさい。', 60)])]
    BANS = [
        ak('(1)', m(r'\begin{cases}x+y=9\\ \dfrac{x}{3}+\dfrac{y}{12}=\dfrac{3}{2}\end{cases}'),
           tbl([['', '歩き', '自転車', '合計'], ['道のり', r'\(x\) km', r'\(y\) km', '9 km'], ['速さ', '時速 3 km', '時速 12 km', ''], ['時間', r'\(\dfrac{x}{3}\) 時間', r'\(\dfrac{y}{12}\) 時間', r'\(\dfrac{3}{2}\) 時間']])
           + calc([(r'1\text{時間}30\text{分}=1\dfrac{30}{60}\text{時間}=\dfrac{3}{2}\text{時間}', '30 分 ＝ 30/60 時間 ＝ 1/2 時間')])
           + mi('1 時間 30 分を 1.3 時間にしない。60 分で 1 時間。')),
        ak('(2)', '歩いた道のり 3 km，自転車 6 km', step(1, '時間の式に 12 をかける', calc([(r'\dfrac{x}{3}\times12+\dfrac{y}{12}\times12=\dfrac{3}{2}\times12', '3 と 12 と 2 の最小公倍数 12'), (r'4x+y=18', '')]))
           + step(2, 'ひいて y を消す', hissan([dict(lab='', t=['4x', '+y', '=', '18']), dict(lab='', op='-)', t=['x', '+y', '=', '9']), dict(line=True, t=['3x', '', '=', '9'])])
                  + calc([(r'x=3', ''), (r'3+y=9,\ y=6', '')]))
           + '<p class="g">確かめ：3÷3＝1 時間、6÷12＝0.5 時間、合わせて 1.5 時間 ○</p>'),
    ]
    return dict(year=Y, dai='大問2', title='連立方程式（速さ）',
                kata='① 道のり・速さ・時間の表をつくる ② 時間 ＝ 道のり ÷ 速さ（分数で書く） ③ 「○時間△分」は分数の時間に ④ 分数の式は分母の最小公倍数をかける（右辺にも） ⑤ 確かめ',
                A=A, AANS=AANS, B=Bq, BANS=BANS, btime='目標 10分', atime='目標 各4分')


# ============================ 大問3 ============================
R6 = range(1, 7)


def move(pos, d, G, back):
    p = pos + d
    if p > G:
        p = 2 * G - p
    if p == back:
        p = 0
    return p


def d3():
    gA, cA = grid_table(R6, R6, 'a＼b', lambda a, b: a + b, lambda a, b: move(move(0, a, 7, 3), b, 7, 3) == 7, fs=11)
    A = [
        q('A1', 'S から G まで右の図のようなすごろくがあります。コマは S から，さいころの出た目の数だけ進みます。［3］に止まったときは S にもどります。G までの数より大きい目が出たときは，G で折り返して，大きい分だけもどります。'
          'さいころを 2 回投げて，5，4 の順に出ました。コマはどのマスにいますか。<div style="width:80mm;margin:1mm auto 0">%s</div>' % fig_board(7, 3), h=30),
        q('A2', 'A1 と同じすごろくで，さいころを 2 回投げるとき，2 回目にちょうど G に止まる確率を求めなさい。', h=55),
    ]
    AANS = [
        ak('A1', '［5］', '<p>1 回目 5 → ［5］。2 回目 4：［5］から G（7）までは 2 マス、残り 2 マスは折り返してもどる → 7−2＝<b>［5］</b>。</p>'
           '<p class="g">［6］→ G → ［6］→ ［5］と 1 マスずつ指でたどると確実。</p>' + mi('5＋4＝9 マス目として止まらない。G をこえたら折り返す。')),
        ak('A2', frac_ans(cA, 36), '<div class="sflex"><div>%s</div><div class="stx"><p>各マスに a＋b を書き、<b>和が 7</b> で、しかも 1 回目に［3］に止まらないものに<span class="r">○</span>。</p>'
           '<p>(3, 4) は 1 回目で S にもどるので ×。→ <b>%d通り</b>。</p>%s</div></div>' % (gA.replace('class="grid"', 'class="grid sm"'), cA, kakuritsu(cA, 36))
           + mi('和が 7 の 6 通りをそのまま数えない。ルール（［3］で S へ）を 1 つずつ確かめる。')),
    ]
    gB, cB = grid_table(R6, R6, 'a＼b', lambda a, b: a + b, lambda a, b: move(move(0, a, 8, 4), b, 8, 4) == 8, fs=11)
    Bq = [q('B', 'S から G まで右の図のようなすごろくがあります。コマは S から，さいころの出た目の数だけ進みます。［4］に止まったときは S にもどります。G までの数より大きい目が出たときは，G で折り返して，大きい分だけもどります。次の問いに答えなさい。'
            '<div style="width:88mm;margin:1mm auto 0">%s</div>' % fig_board(8, 4), [
                ('(1)　さいころを 3 回投げて，3，1，6 の順に出ました。最後にコマはどのマスにいますか。', 25),
                ('(2)　さいころを 2 回投げるとき，2 回目にちょうど G に止まる確率を求めなさい。', 45),
                ('(3)　さいころを 3 回投げるとき，3 回目に 2 の目が出て，ちょうど G に止まる目の出方は全部で何通りありますか。', 50)])]
    rows = []
    for a in R6:
        p1 = move(0, a, 8, 4)
        for b in R6:
            if move(p1, b, 8, 4) == 6:
                note = '［4］→ S にもどる → 6' if a == 4 else ('G で折り返し' if p1 + b > 8 else '')
                rows.append('<tr><td>%d</td><td>［%s］</td><td>%d</td><td>［6］ %s</td></tr>' % (a, 'S' if p1 == 0 else p1, b, note))
    T = '<table class="grid sm"><tr><th>1回目</th><th>いるマス</th><th>2回目</th><th>2回目のあと</th></tr>%s</table>' % ''.join(rows)
    BANS = [
        ak('(1)', '［6］', calc([(r'3\ \to\ [3]', '1 回目'), (r'1\ \to\ [4]\ \to\ \text{S}', '2 回目：［4］に止まったので S にもどる'), (r'6\ \to\ [6]', '3 回目：S から 6')])
           + mi('2 回目のあと［4］のまま進めない。止まったらすぐにルールを使う。')),
        ak('(2)', frac_ans(cB, 36), '<div class="sflex"><div>%s</div><div class="stx"><p>S から G までは <b>8 マス</b>。和が 8 で、1 回目に［4］に止まらないものに<span class="r">○</span>。</p>'
           '<p>(4, 4) は 1 回目で S にもどるので ×。→ <b>%d通り</b>。</p>%s</div></div>' % (gB.replace('class="grid"', 'class="grid sm"'), cB, kakuritsu(cB, 36))),
        ak('(3)', '%d通り' % len(rows), '<p>3 回目の 2 でちょうど G（8）→ <b>2 回目が終わったとき［6］</b>にいればよい。1 回目の目ごとに、［6］に行ける 2 回目の目をさがす。</p>' + T
           + '<p>全部で <b>%d通り</b>。</p>' % len(rows) + mi('1 回目が 4（S にもどる）と 6（折り返し）の場合を落とさない。')),
    ]
    return dict(year=Y, dai='大問3', title='場合の数・確率（すごろく）',
                kata='① 1 回ずつマスを指でたどり、止まったらすぐにルールを使う ② G をこえたら折り返す（G の数の 2 倍 − 合計） ③ 6×6 の表に和を書き、ルールで消えるものに注意して赤○ ④「3 回目に□で G」は「2 回目のあとにいるマス」を逆算',
                A=A, AANS=AANS, B=Bq, BANS=BANS, btime='目標 12分', atime='目標 各4分')


# ============================ 大問4 ============================
CH = 'ア 同位角　イ 錯角　ウ 対頂角　エ 1組の辺とその両端の角　オ 2組の辺とその間の角　カ 3組の辺'


def d4():
    A = [
        q('A1', '右の図で，線分 AB と CD は点 M で交わっています。次の (a)，(b) の角の組の関係を，ア〜ウから選びなさい。<br>(a) ∠AMC と ∠BMD　(b) AC∥DB のときの ∠CAM と ∠DBM<br>ア 同位角　イ 錯角　ウ 対頂角', h=30, fig=fig_x(), figw=50),
        q('A2', '△ABC と △DEF で，BC＝EF，∠B＝∠E，∠C＝∠F のとき，△ABC≡△DEF となる合同条件を答えなさい。', h=30),
    ]
    AANS = [
        ak('A1', '(a) ウ　(b) イ', side('<p>(a) 2 本の直線が交わってできる<b>向かい合う角</b> → 対頂角（いつも等しい）。</p>'
                                     '<p>(b) 平行線 AC，DB に直線 AB が交わってできる <b>Z の形</b>の角 → 錯角（平行なら等しい）。</p>', fig_x(1), 48)),
        ak('A2', '1組の辺とその両端の角がそれぞれ等しい', '<p>等しい辺 BC と EF の<b>両はし</b>の角（∠B と ∠C、∠E と ∠F）が等しい。</p>' + mi('「2組の角」としない。それは相似の条件。合同では辺が必要。')),
    ]
    Bq = [q('B', '右の図のように，線分 AB と線分 CD が点 M で交わっています。AM＝BM，AC∥DB のとき，CM＝DM であることを次のように証明しました。次の問いに答えなさい。', [
        ('(1)　［Ⅰ］〜［Ⅲ］にあてはまるものを，下のア〜カから選びなさい。'
         '<span style="display:block;border:1px solid #999;padding:2px 6px;margin-top:3px;background:#fff;line-height:1.7">△ACM と △BDM で，仮定より AM＝BM…①<br>'
         'AC∥DB で，［Ⅰ］は等しいから，∠CAM＝∠DBM…②<br>［Ⅱ］は等しいから，∠AMC＝∠BMD…③<br>①，②，③から，［Ⅲ］がそれぞれ等しいので，△ACM≡△BDM<br>合同な図形の対応する辺は等しいから，CM＝DM</span>'
         '<span style="font-size:10pt">%s</span>' % CH, 35),
        ('(2)　AC＝4 cm，CD＝10 cm のとき，DB と CM の長さを求めなさい。', 30)], fig=fig_x(), figw=50)]
    BANS = [
        ak('(1)', 'Ⅰ イ　Ⅱ ウ　Ⅲ エ', side('<p>Ⅰ：平行線 AC，DB と直線 AB → Z の形 → <b>錯角</b>。</p><p>Ⅱ：AB と CD が交わる → <b>対頂角</b>。</p>'
                                         '<p>Ⅲ：等しいのは 辺 AM＝BM と、その<b>両はし</b>の角（A と B の角、M の角）→ <b>1組の辺とその両端の角</b>。</p>', fig_x(1), 48)
           + mi('Ⅲを「2組の辺とその間の角」としない。等しい辺は AM＝BM の 1 組だけ。')),
        ak('(2)', 'DB＝4 cm，CM＝5 cm', calc([(r'DB=AC=4', '合同な図形の対応する辺'), (r'CM=DM=\dfrac{10}{2}=5', 'CD を半分ずつ（(1) で CM＝DM）')])),
    ]
    return dict(year=Y, dai='大問4', title='合同の証明（平行線と角）',
                kata='① 図に等しい辺・角の印をつける ② 交わる 2 直線 → 対頂角、平行線 → 錯角・同位角 ③ 等しい辺の数で合同条件を決める（辺1つ＋両はしの角／辺2つ＋間の角／辺3つ） ④ 合同 → 対応する辺・角が等しい',
                A=A, AANS=AANS, B=Bq, BANS=BANS, btime='目標 10分', atime='目標 各3分')


# ============================ 大問5 ============================
def d5():
    figA2 = Plane(220, 200, -3, 6, -1, 10.5)
    figA2.poly([(figA2.X(-2), figA2.Y(3)), (figA2.X(4), figA2.Y(1)), (figA2.X(4), figA2.Y(9))], '#d9822b', 2, fill='#fff3e0')
    figA2.pt((-2, 3), 'A(−2, 3)', 6, -12, size=13); figA2.pt((4, 1), 'P(4, 1)', -6, 16, size=13); figA2.pt((4, 9), 'Q(4, 9)', -30, -4, size=13)
    figA2.seg((4, 1), (4, 9), '#c00000', 3)
    A = [
        q('A1', '2 点 (−1, 1)，(2, 4) を通る直線の式を求めなさい。', h=40),
        q('A2', '3 点 A(−2, 3)，P(4, 1)，Q(4, 9) を頂点とする △APQ の面積を求めなさい。', h=50, fig=figA2.svg(), figw=48),
    ]
    AANS = [
        ak('A1', m('y=x+2'), calc([(r'\text{傾き}=\dfrac{4-1}{2-(-1)}=\dfrac{3}{3}=1', 'y の増え方 ÷ x の増え方'), (r'y=x+b', ''), (r'4=2+b,\ b=2', '(2, 4) を入れる')])),
        ak('A2', '24', side(calc([(r'PQ=9-1=8', 'たての辺：上の y − 下の y'), (r'\text{高さ}=4-(-2)=6', 'A から PQ までの横のきょり'), (r'8\times6\times\dfrac{1}{2}=24', '')]), figA2.svg(), 45)
           + mi('高さを A の y 座標 3 にしない。たての辺を底辺にしたら、高さは「横のきょり」。')),
    ]
    Bq = [q('B', r'右の図のように，関数 \(y=ax^2\) のグラフ上に 2 点 A\((-4,\ 4)\)，B\((8,\ 16)\) があります。次の問いに答えなさい。', [
        (r'(1)　\(a\) の値を求めなさい。', 18),
        ('(2)　直線 AB の式を求めなさい。', 25),
        (r'(3)　\(x\) 軸に垂直な直線 ℓ と放物線の交点を P，ℓ と直線 AB の交点を Q とします。P の \(y\) 座標が 4 のとき，△APQ の面積を求めなさい。ただし，P は A とちがう点とします。', 40),
        ('(4)　(3) の直線 ℓ が △APB の面積を 2 等分するとき，直線 ℓ の式を求めなさい。ただし，P は放物線上の点とします。', 35)], fig=p24(), figw=50)]
    BANS = [
        ak('(1)', m(r'a=\dfrac{1}{4}'), calc([(r'4=a\times(-4)^2', 'A を代入'), (r'4=16a', ''), (r'a=\dfrac{4}{16}=\dfrac{1}{4}', '')])),
        ak('(2)', m('y=x+8'), calc([(r'\text{傾き}=\dfrac{16-4}{8-(-4)}=\dfrac{12}{12}=1', ''), (r'y=x+b', ''), (r'4=-4+b,\ b=8', 'A(−4, 4) を入れる')])),
        ak('(3)', '32', side(calc([
            (r'4=\dfrac{1}{4}x^2,\ x^2=16,\ x=\pm4', 'P の x 座標'),
            (r'P(4,\ 4)', 'A は x＝−4 なので P は x＝4'),
            (r'Q:\ y=4+8=12', 'AB の式に x＝4'),
            (r'PQ=12-4=8', 'たての辺'),
            (r'\text{高さ}=4-(-4)=8', 'A から ℓ までの横のきょり'),
            (r'8\times8\times\dfrac{1}{2}=32', '')]), p24(1), 52)),
        ak('(4)', m('x=2'), side('<p>ℓ は △APB の<b>頂点 P</b> を通る。頂点を通る直線が面積を 2 等分するのは、<b>向かいの辺 AB の中点 M</b> を通るとき（底辺 AM＝MB、高さが同じ）。</p>'
                                + calc([(r'M\left(\dfrac{-4+8}{2},\ \dfrac{4+16}{2}\right)=(2,\ 10)', '中点＝それぞれの平均')])
                                + '<p>ℓ は x 軸に垂直で M を通る → <b>x＝2</b></p>', p24(2, px=2), 52)
           + mi('y＝10 と答えない。x 軸に垂直な直線は「x＝□」。')),
    ]
    return dict(year=Y, dai='大問5', title='関数 y＝ax² と一次関数',
                kata='① 点を代入して a ② 2 点を通る直線は 傾き→切片 ③ たての辺（PQ）＝上の y − 下の y、高さ＝横のきょり ④ 頂点を通って面積を 2 等分 → 向かいの辺の中点を通る ⑤ x 軸に垂直な直線は x＝□',
                A=A, AANS=AANS, B=Bq, BANS=BANS, btime='目標 15分', atime='目標 各4分')


ALL = {1: ('sugaku-ruidai01', d1), 2: ('sugaku-ruidai02', d2), 3: ('sugaku-ruidai03', d3), 4: ('sugaku-ruidai04', d4), 5: ('sugaku-ruidai05', d5)}

if __name__ == '__main__':
    ks = [int(a) for a in sys.argv[1:]] or list(ALL)
    for k in ks:
        name, fn = ALL[k]
        render(fn(), os.path.join(os.environ.get('RUIDAI_OUT', '/home/claude/ruidai_out'), 'tokyoseitoku-%s-%s.pdf' % (Y, name)))
