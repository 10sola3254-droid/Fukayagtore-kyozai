# -*- coding: utf-8 -*-
from yearbase import *
from common import *
import v3_y2022 as V
from figs import Plane


def junban(items):
    return ''


def o12(d, pr):
    h = H(d, pr)
    s1 = step(1, 'かけ算をする', calc([(r'\sqrt6\times\sqrt{12}-\sqrt{18}=\sqrt{72}-\sqrt{18}', '6×12＝72')]))
    s2 = step(2, 'はしご算で √ の中を小さくする', '<div class="sflex"><div>%s</div><div class="stx">%s</div><div>%s</div><div class="stx">%s</div></div>' % (
        ladder_pair(72, [2, 2, 3, 3]), calc([(r'\sqrt{72}=2\times3\sqrt2=6\sqrt2', '')]),
        ladder_pair(18, [3, 3]), calc([(r'\sqrt{18}=3\sqrt2', '')])) + '<p class="g">同じ数 2 つを○でくくると、1 つが √ の外に出る（左の赤い数）</p>')
    s3 = step(3, 'ひく', calc([(r'6\sqrt2-3\sqrt2=(6-3)\sqrt2=3\sqrt2', '√2 を文字のように考える')]))
    return problem([h, s1, s2, s3], pack=True)


def o13(d, pr):
    h = H(d, pr, ans=r'$-\dfrac{1}{6}a-\dfrac{5}{6}b$　または　$\dfrac{-a-5b}{6}$') + junban([r'\(\dfrac13(a-b)\) を \(\dfrac{a-b}{3}\)、\(\dfrac12(a+b)\) を \(\dfrac{a+b}{2}\) と書きかえる', '分母を 6 にそろえる（通分）', '分子のかっこをはずす（−3 は 2 つの項にかける）', '分子をまとめる'])
    s1 = step(1, '1 つずつの分数に書きかえる', calc([
        (r'\dfrac{1}{3}(a-b)-\dfrac{1}{2}(a+b)=\dfrac{a-b}{3}-\dfrac{a+b}{2}', r'\(\dfrac13\times(a-b)=\dfrac{1\times(a-b)}{3}\)'),
    ]))
    s2 = step(2, '分母を 6 にそろえる（通分）', calc([
        (r'=\dfrac{(a-b)\times\hl{2}}{3\times\hl{2}}-\dfrac{(a+b)\times\hl{3}}{2\times\hl{3}}', '分母と分子に同じ数をかける'),
        (r'=\dfrac{2(a-b)}{6}-\dfrac{3(a+b)}{6}', ''),
        (r'=\dfrac{2(a-b)-3(a+b)}{6}', '分母が同じなので 1 つにまとめる'),
    ]))
    s3 = step(3, '分子のかっこをはずしてまとめる（分配法則）', '<p>分子だけ取り出して、かっこの前の数を中のそれぞれにかける。</p>' + bunpai([('2', 'c1'), ('(', ''), ('a', 't1'), ('−b', 't1'), (')', ''), ('−3', 'c2'), ('(', ''), ('a', 't2'), ('+b', 't2'), (')', '')]) + calc([
        (r'=\dfrac{\textcolor{#c00000}{2}\times a+\textcolor{#c00000}{2}\times(-b)+\textcolor{#1565c0}{(-3)}\times a+\textcolor{#1565c0}{(-3)}\times b}{6}', ''),
        (r'=\dfrac{2a-2b-3a-3b}{6}', ''),
        (r'=\dfrac{-a-5b}{6}', '2a−3a＝−a、−2b−3b＝−5b'),
    ]))
    return problem([h, s1, s2, s3], pack=True)


def o14(d, pr):
    return convert(pr, d, extra={0: pairs(-28, -3, [(1, -28), (2, -14), (4, -7), (7, -4)])})


def o15(d, pr):
    h = H(d, pr) + junban(['上の式を①、下の式を②とする', 'y の係数を 3 と −3 にそろえる（②×3）', '縦に並べてたし、y を消して x を求める', 'x を②に代入して y を求める'])
    s1 = step(1, '②を 3 倍する', '<p class="g">全部の項に 3 をかける</p>' + hissan([
        dict(lab='②', t=['2x', '-y', '=', '4']),
        dict(mul=True, t=[r'\times3', r'\times3', '', r'\times3']),
        dict(lab='②×3', t=['6x', '-3y', '=', '12']),
    ]))
    s2 = step(2, '縦に並べてたす（y が消える）', hissan([
        dict(lab='①', t=['5x', '+3y', '=', '-1']),
        dict(lab='②×3', op='+)', t=['6x', '-3y', '=', '12']),
        dict(line=True, t=['11x', '', '=', '11']),
    ]) + '<p class="g">縦にたす：5x＋6x＝11x、＋3y−3y＝0（y が消える）、−1＋12＝11</p>' + calc([(r'x=\dfrac{11}{11}=1', '両辺を 11 でわる')]))
    s3 = step(3, 'x＝1 を②に代入する', calc([
        (r'2\textcolor{#c00000}{x}-y=4', '②'),
        (r'2\times\fcolorbox{#c00000}{#ffebee}{$1$}-y=4', 'x のところに 1 を入れる'),
        (r'2-y=4', ''),
        (r'-y=4-2=2', '2 を右へ移項'),
        (r'y=-2', '両辺に −1 をかける'),
    ]) + why('確かめ：①に入れると 5×1＋3×(−2)＝5−6＝−1 → OK'))
    return problem([h, s1, s2, s3], pack=True)


def o16(d, pr):
    return convert(pr, d, extra={0: '<p>( )( ) にできるか：かけて 3、たして −5 の組</p>' + pairs(3, -5, [(1, 3), (-1, -3)]) + '<p>→ ない → 解の公式</p>'})


def o41(d, pr):
    A_, B_, C_ = (3, 0), (0, 5.196), (6, 5.196)
    D_ = (5, 3.464)
    F_ = (7, 0)
    h = H(d, pr, fig=V.fig_rhombus(0), figw=50)
    h += kata(['△ABD と △ACF を同じ向きにそろえて並べる', '辺 2 組はひし形・正三角形から、間の角は平行線の錯角から', '証明のテンプレに入れる。理由は（ ）の中に書く'])
    s1 = step(1, '向きをそろえて並べ、印をつける', '<div style="width:110mm;margin:0 auto">%s</div>' % pair(
        [A_, B_, D_], [A_, C_, F_], 'ABD', 'ACF', angs=[(0, ORG, '#ffcc80', None)], sides=[(0, 1, '／', '／', RED), (0, 2, '〃', '〃', BLU)], sym='≡')
        + '<p><span class="r">AB＝AC</span>（正三角形）、<span class="b">AD＝AF</span>（ひし形）、● ∠BAD＝∠CAF → 2 辺とその<b>間の角</b></p>')
    s2 = step(2, '証明のテンプレに入れる', pf([
        ('△ABD と △ACF において',),
        ('<span class="r">AD＝AF</span>（ア）', 'ひし形の 4 つの辺は等しい', '①'),
        ('<span class="r">AB＝AC</span>（イ）', '正三角形の 3 つの辺は等しい', '②'),
        ('∠BAD＝∠ACB', '正三角形の角はどれも 60°', '③'),
        ('<span class="r">∠ACB＝∠CAF</span>（ウ）', 'AF∥BC で、平行線の錯角は等しい', '④'),
        ('<span class="r">∠BAD＝∠CAF</span>（エ）', '③、④より', '⑤'),
        ('①，②，⑤より', '<span class="r">2 組の辺とその間の角がそれぞれ等しい</span>（オ）'),
        ('△ABD≡△ACF',),
    ]))
    return problem([h, s1, s2 + miss(['× エ を ∠ABD＝∠ACF とする → ○ 等しい 2 辺 AB・AD がつくる角（頂点 A の角）を選ぶ'])])



def pins_row(who, ns, hl_top=False):
    cells = ''
    for n in ns:
        cnt = 4 * n if who == 'a' else 2 * (n + 1)
        cells += '<div style="text-align:center;margin-right:3mm"><div style="width:%dmm">%s</div><div style="font-size:11pt"><b>%d 枚</b> → <b class="r">%d 個</b></div></div>' % (
            12 + 9 * n if who == 'a' else 14 + 7 * n, V.fig_pins(who, n, hl_top), n, cnt)
    return '<div style="display:flex;align-items:flex-end;flex-wrap:wrap">%s</div>' % cells


def fig_grid(who, n):
    q = 46
    s = ''
    if who == 'a':
        g = 6
        for r in range(n):
            for c in range(n):
                x, y = 10 + c * (q + g), 10 + r * (q + g)
                s += poly([(x, y), (x + q, y), (x + q, y + q), (x, y + q)], '#f3f3f3', '#111', 1.4)
                for px, py in ((x + 5, y + 5), (x + q - 5, y + 5), (x + 5, y + q - 5), (x + q - 5, y + q - 5)):
                    s += dot((px, py), 4, RED)
        W = 20 + n * (q + g)
    else:
        for r in range(n):
            for c in range(n):
                x, y = 10 + c * q, 10 + r * q
                s += poly([(x, y), (x + q, y), (x + q, y + q), (x, y + q)], '#f3f3f3', '#111', 1.4)
        for r in range(n + 1):
            for c in range(n + 1):
                s += dot((10 + c * q, 10 + r * q), 4.5, RED)
        W = 20 + n * q
    return svg(W + 10, W + 10, s)


def o21(d, pr):
    h = H(d, pr) + kata(['1 枚、2 枚、3 枚 … と図をかいて、1 枚ふえると画びょうが何個ふえるかを見る'])
    s1 = step(1, '青木くん：1 枚ごとに四隅の 4 個', pins_row('a', [1, 2, 3]) + '<p>4 → 8 → <b class="r">12</b> → 16（4 ずつふえる）→ ア＝12</p>')
    s2 = step(2, '石川さん：重なる所は共通。1 枚ふやすと右はしの 2 個だけふえる', pins_row('i', [1, 2, 3, 4]) + '<p>4 → 6 → 8 → <b class="r">10</b>（2 ずつふえる）→ イ＝10</p>')
    return problem([h, s1, s2], nocol=True)


def o22(d, pr):
    h = H(d, pr) + kata(['石川さんは、上の列（点線の囲み）だけ数える', '上の列の画びょうは、いつも「枚数＋1」個'])
    s1 = step(1, '青木くん（ウ）：1 枚 4 個', calc([(r'4\times n=4n', '')]))
    s2 = step(2, '石川さん（エ）：上の列（点線）を数える', pins_row('i', [1, 2, 3], True) + '<p>上の列は 1 枚 → 2 個、2 枚 → 3 個、3 枚 → 4 個 … いつも<b>枚数より 1 多い</b> → <b class="r">n＋1</b> 個<br>上と下の 2 列で 2(n＋1) 個。</p>')
    s3 = step(3, '10 枚のときの差（オ）', calc([(r'\text{青木}=4\times10=40', ''), (r'\text{石川}=2\times(10+1)=22', ''), (r'40-22=18', '')]))
    return problem([h, s1, s2, s3 + miss(['× 上の列を n 個とする → ○ 画びょうは区切りにあるので枚数より 1 多い'])], nocol=True)


def o23(d, pr):
    h = H(d, pr) + kata(['青木くんは 1 枚 4 個 → 4n²', '石川さんは、縦も横も画びょうが「枚数＋1」列 → (n＋1)²', '「39 個少ない」を式にして解く'])
    s1 = step(1, '図で数える（例：縦 3 枚・横 3 枚）', '<div style="display:flex;gap:6mm;align-items:flex-end"><div style="text-align:center"><div style="width:44mm">%s</div><b>青木：4×3×3＝36 個</b></div><div style="text-align:center"><div style="width:36mm">%s</div><b>石川：4×4＝16 個</b></div></div>' % (fig_grid('a', 3), fig_grid('i', 3))
             + '<p>石川さんは、たても横も 3＋1＝4 列ずつ並ぶ。</p>')
    s2 = step(2, 'n 枚のときの式（カ・キ）', calc([(r'\text{青木}=4\times n^2=4n^2', 'カ'), (r'\text{石川}=(n+1)\times(n+1)=n^2+2n+1', 'キ（4 回かける）')]))
    s3 = step(3, '「石川さんは 39 個少ない」を式にする', calc([
        (r'n^2+2n+1=4n^2-39', '石川 ＝ 青木 − 39'),
        (r'n^2+2n+1-4n^2+39=0', '右辺を左へ移項'),
        (r'-3n^2+2n+40=0', ''),
        (r'3n^2-2n-40=0', '両辺に −1 をかける'),
    ]))
    s4 = step(4, '因数分解して解く', calc([
        (r'(n-4)(3n+10)=0', '展開すると 3n²＋10n−12n−40'),
        (r'n=4,\ -\dfrac{10}{3}', ''),
    ]) + '<p>n は枚数なので自然数 → n＝4。聞かれているのは<b>全部の枚数</b> → 4²＝<b class="r">16 枚</b>（ク）</p>')
    return problem([h, s1, s2, s3, s4 + miss(['× ク に 4 と答える → ○ 全部の枚数は n²'])], nocol=True)


def fig_box15():
    import re as _re
    cols = {'A': RED, 'B': BLU, 'C': GRN, 'D': ORG, 'E': '#8e24aa'}
    L = 'ABCDEF'
    hl = []
    for i, a in enumerate(L[:-1]):
        for b in L[i + 1:]:
            hl.append((a, b, cols[a]))
    return V.fig_box(hl, 1.0)


def fig22(stage):
    pl = Plane(280, 280, -2.6, 3.4, -0.8, 5.6)
    pl.curve(lambda x: x * x, -2.3, 2.35)
    A, B = (-1, 1), (2, 4)
    if stage == 'a':
        for p_, lab in ((A, 'A(−1, 1)'), (B, 'B(2, 4)')):
            pl.seg(p_, (p_[0], 0), RED, 1.4, '4,3')
        pl.pt(A, 'A(−1, 1)', -30, -10, RED, 17, 5); pl.pt(B, 'B(2, 4)', -44, -4, RED, 17, 5)
        pl.lab((-1, 0), 'x＝−1', 0, 16, 15, RED, bold=True); pl.lab((2, 0), 'x＝2', 0, 16, 15, RED, bold=True)
        pl.lab((1.6, 2.2), 'y＝x²', 30, 0, 17, BLU, bold=True)
        return pl.svg()
    pl.seg((-2.3, -0.3), (3.3, 5.3), '#111', 2)
    pl.pt(A, 'A', -14, -6, '#111', 17); pl.pt(B, 'B', 14, 6, '#111', 17)
    if stage == 'b':
        pl.seg(A, (2, 1), BLU, 3); pl.seg((2, 1), B, RED, 3)
        pl.lab((0.5, 1), 'x の増加量 3', 0, 16, 16, BLU, bold=True); pl.lab((2, 2.5), 'y の増加量 3', 8, 0, 16, RED, 'start', bold=True)
    if stage == 'c':
        pl.pt((0, 2), '切片 2', -36, -6, RED, 17, 6); pl.lab((2.6, 4.6), 'y＝x＋2', -50, -4, 17, BLU, bold=True)
    if stage == 'd':
        cc = {-1: RED, 0: BLU, 1: GRN, 2: ORG}
        for x in (-1, 0, 1, 2):
            for y in range(x * x, x + 3):
                pl.pt((x, y), '', 0, 0, cc[x], 14, 5.5)
            pl.lab((x, -0.4), '%d 個' % (x + 3 - x * x), 0, 6, 14, cc[x], bold=True)
    if stage == 'e':
        P, Q = (1, 1), (2, 0)
        pl.add(poly([(pl.X(0), pl.Y(0)), (pl.X(1), pl.Y(1)), (pl.X(2), pl.Y(0))], '#ffe082', '#111', 1.8, 0.8))
        pl.seg(P, (1, 0), RED, 1.6, '4,3')
        pl.pt(P, 'P(p, p)', 34, 4, RED, 16, 5); pl.pt(Q, 'Q', 10, 14, '#111', 16)
        pl.lab((0.5, 0), 'p', 0, 14, 16, RED, bold=True); pl.lab((1, 0.5), 'p', 10, 0, 16, RED, 'start', bold=True)
    if stage == 'f':
        pl.seg((1, 1), (1, 3), RED, 2.4, '4,3')
        pl.pt((1, 1), 'P(1, 1)', 34, 6, '#111', 15, 4); pl.pt((1, 3), 'R(1, 3)', -36, -8, RED, 16, 5)
    if stage == 'g':
        pl.pt((1, 3), 'R', -14, -8, RED, 17, 5)
        for x in (-1, 1, 2):
            pl.seg((x, 0), (x, x + 2), '#999', 1.2, '4,3')
        pl.seg((-1, -0.25), (1, -0.25), RED, 3); pl.seg((1, -0.25), (2, -0.25), BLU, 3)
        pl.lab((0, -0.25), '2', 0, 14, 17, RED, bold=True); pl.lab((1.5, -0.25), '1', 0, 14, 17, BLU, bold=True)
    return pl.svg()


def o32(d, pr):
    h = H(d, pr) + kata(['AB と BA は同じ直線（同時に 2 枚なので順番なし）', 'アルファベット順に、自分より後ろの文字とだけ組む'])
    L = 'ABCDEF'
    tr, cnt, tot = tree(list('ABCDE'), lambda a: list(L[L.index(a) + 1:]), lambda a, b: False, cols=3, rh=21, leaf=lambda a, b: a + b, lab=('1枚目', '2枚目'))
    assert tot == 15
    s1 = step(1, '樹形図を全部かく（後ろの文字とだけ組む）', tr)
    s2 = step(2, '直方体に 15 本の直線をかいてみる', '<p>A から 5 本（赤）、B から 4 本（青）、C から 3 本（緑）、D から 2 本（オレンジ）、E から 1 本（むらさき）。</p>', fig_box15(), 60)
    s3 = step(3, '数える', calc([(r'5+4+3+2+1=15\ \text{本}', '')]))
    return problem([h, s1, s2, s3 + miss(['× 6×5＝30 本とする → ○ AB と BA を 2 回数えている'])], nocol=True)


def o51(d, pr):
    h = H(d, pr) + kata(['A、B は放物線上の点 → x を y＝x² に入れて y を求める', '傾き ＝ y の増加量 を x の増加量 でわる（図の直角三角形）'])
    s1 = step(1, 'A と B の座標を求める', calc([(r'A:\ y=(-1)^2=1', '→ A(−1, 1)'), (r'B:\ y=2^2=4', '→ B(2, 4)')]), fig22('a'), 54)
    s2 = step(2, '増加量を求めてわる', calc([(r'x\ \text{の増加量}=2-(-1)=3', ''), (r'y\ \text{の増加量}=4-1=3', ''), (r'\text{傾き}=\dfrac{3}{3}=1', '')]), fig22('b'), 54)
    return problem([h, s1, s2], nocol=True)


def o52(d, pr):
    h = H(d, pr) + kata(['直線②の式を出す（傾き 1、A を通る）', 'x を 1 つ決めて、たての列ごとに、下（放物線）から上（直線）までの点を数える'])
    s1 = step(1, '直線②の式を求める', calc([(r'1=1\times(-1)+b', 'y＝x＋b に A を入れる'), (r'b=2', '→ y＝x＋2')]), fig22('c'), 54)
    tb = table([['x', '下 y＝x²', '上 y＝x＋2', '整数の y', '個数'], ['−1', '1', '1', '1', '1'], ['0', '0', '2', '0, 1, 2', '3'], ['1', '1', '3', '1, 2, 3', '3'], ['2', '4', '4', '4', '1']])
    s2 = step(2, 'x ごとに、たての列の点を数える（色ごとに 1 列）', tb + '<p>はし（A、B、O）も「周上」なのでふくめる。</p>', fig22('d'), 60)
    s3 = step(3, '合計する', calc([(r'1+3+3+1=8\ \text{個}', '')]))
    return problem([h, s1, s2, s3 + miss(['× はしの点（A、B、O）を数え忘れる → ○「周上もふくむ」'])], nocol=True)


def o53(d, pr):
    h = H(d, pr) + kata(['PO＝PQ で ∠OPQ＝90° → △OPQ は直角二等辺三角形', 'そのとき P の x 座標と y 座標は等しい → P(p, p)', 'A、R、B は同じ直線上 → 長さの比 ＝ x 座標の差の比'])
    s1 = step(1, 'P の座標を求める', '<p>直角二等辺三角形 OPQ では、P から下ろした線の長さ（高さ）と、O からの横のきょりが同じ。→ P(p, p)</p>' + calc([
        (r'p=p^2', 'P は y＝x² 上'), (r'p^2-p=0,\quad p(p-1)=0', ''), (r'p=1', 'p＝0 は O なので×')]), fig22('e'), 54)
    s2 = step(2, 'R の位置を決める', '<p>R は直線② y＝x＋2 の上で、P の真上 → x＝1、y＝1＋2＝3。<b class="r">R(1, 3)</b></p>', fig22('f'), 54)
    s3 = step(3, 'AR：RB は x 座標の差の比', calc([(r'AR:RB=\{1-(-1)\}:(2-1)', ''), (r'=2:1', '')]), fig22('g'), 54)
    return problem([h, s1, s2, s3], nocol=True)


OV = {'2（1）': o21, '2（2）': o22, '2（3）': o23, '5（1）': o51, '5（2）': o52, '5（3）': o53, '1（2）': o12, '1（3）': o13, '1（4）': o14, '1（5）': o15, '1（6）': o16, '3（2）': o32, '4（1）': o41}
TITLE, PROBS, COVER = make(2022, OV, style2=True)
