# -*- coding: utf-8 -*-
from yearbase import *
from common import *
import v3_y2023 as V
from figs import Plane


def junban(items):
    return ''


def o12(d, pr):
    h = H(d, pr)
    s1 = step(1, 'かけ算をする', calc([(r'\sqrt8\times\sqrt{12}-\sqrt{24}=\sqrt{96}-\sqrt{24}', '8×12＝96')]))
    s2 = step(2, 'はしご算で √ の中を小さくする', '<div class="sflex"><div>%s</div><div class="stx">%s</div><div>%s</div><div class="stx">%s</div></div>' % (
        ladder_pair(96, [2, 2, 2, 2]), calc([(r'\sqrt{96}=2\times2\sqrt6=4\sqrt6', '')]),
        ladder_pair(24, [2, 2]), calc([(r'\sqrt{24}=2\sqrt6', '')])) + '<p class="g">同じ数 2 つを○でくくると、1 つが √ の外に出る（左の赤い数）</p>')
    s3 = step(3, 'ひく', calc([(r'4\sqrt6-2\sqrt6=(4-2)\sqrt6=2\sqrt6', '√6 を文字のように考える')]))
    return problem([h, s1, s2, s3], pack=True)


def o14(d, pr):
    h = H(d, pr)
    s1 = step(1, 'かっこの前の数を、中のそれぞれにかける（分配法則）', bunpai([('3', 'c1'), ('(', ''), ('2a', 't1'), ('−b', 't1'), (')', ''), ('−2', 'c2'), ('(', ''), ('a', 't2'), ('−3b', 't2'), (')', '')]) + calc([
        (r'=\textcolor{#c00000}{3}\times2a+\textcolor{#c00000}{3}\times(-b)+\textcolor{#1565c0}{(-2)}\times a+\textcolor{#1565c0}{(-2)}\times(-3b)', ''),
        (r'=6a-3b-2a+6b', '(−2)×(−3b)＝＋6b'),
    ]))
    s2 = step(2, 'a どうし、b どうしをまとめる', calc([(r'=6a-2a-3b+6b=4a+3b', '')]))
    return problem([h, s1, s2], pack=True)


def o15(d, pr):
    h = H(d, pr)
    s1 = step(1, '√75 を小さくする', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (
        ladder_pair(75, [5, 5]), calc([(r'\sqrt{75}=5\sqrt3', '5 を○でくくって外へ')])))
    s2 = step(2, '有理化する', calc([
        (r'\dfrac{9}{\sqrt3}=\dfrac{9\times\sqrt3}{\sqrt3\times\sqrt3}=\dfrac{9\sqrt3}{3}=3\sqrt3', '分母と分子に √3 をかける'),
    ]))
    s3 = step(3, 'たす', calc([(r'5\sqrt3+3\sqrt3=8\sqrt3', '')]))
    return problem([h, s1, s2, s3], pack=True)


def o16(d, pr):
    h = H(d, pr) + junban(['上の式を①、下の式を②とする', 'y の係数を 6 と −6 にそろえる（①×2、②×3）', '縦に並べてたし、y を消して x を求める', 'x を①に代入して y を求める'])
    s1 = step(1, '①を 2 倍、②を 3 倍する', '<p class="g">全部の項に同じ数をかける</p><div style="display:flex;gap:8mm;flex-wrap:wrap">' + hissan([
        dict(lab='①', t=['5x', '+3y', '=', '4']),
        dict(mul=True, t=[r'\times2', r'\times2', '', r'\times2']),
        dict(lab='①×2', t=['10x', '+6y', '=', '8']),
    ]) + hissan([
        dict(lab='②', t=['3x', '-2y', '=', '10']),
        dict(mul=True, t=[r'\times3', r'\times3', '', r'\times3']),
        dict(lab='②×3', t=['9x', '-6y', '=', '30']),
    ]) + '</div>')
    s2 = step(2, '縦に並べてたす（y が消える）', hissan([
        dict(lab='①×2', t=['10x', '+6y', '=', '8']),
        dict(lab='②×3', op='+)', t=['9x', '-6y', '=', '30']),
        dict(line=True, t=['19x', '', '=', '38']),
    ]) + '<p class="g">縦にたす：10＋9＝19、＋6−6＝0（y が消える）、8＋30＝38</p>' + calc([(r'x=\dfrac{38}{19}=2', '両辺を 19 でわる')]))
    s3 = step(3, 'x＝2 を①に代入する', calc([
        (r'5\textcolor{#c00000}{x}+3y=4', '①'),
        (r'5\times\fcolorbox{#c00000}{#ffebee}{$2$}+3y=4', 'x のところに 2 を入れる'),
        (r'10+3y=4', ''),
        (r'3y=4-10=-6', '10 を右へ移項'),
        (r'y=\dfrac{-6}{3}=-2', '両辺を 3 でわる'),
    ]))
    return problem([h, s1, s2, s3], pack=True)


def o17(d, pr):
    return convert(pr, d, nocol=False, extra={1: '<p>( )( ) にできるか：かけて 5、たして −7 の組</p>' + pairs(5, -7, [(1, 5), (-1, -5)]) + '<p>→ ない → 解の公式</p>'})


def fig_e(stage=0):
    k = 48
    B = (0, 0); C = (6, 0)
    tb = math.tan(math.radians(80)); tc = math.tan(math.radians(25))
    ex = 6 * tc / (tb + tc); E = (ex, ex * tb)
    uA = (E[0] - C[0], E[1] - C[1]); L = math.hypot(*uA); uA = (uA[0] / L, uA[1] / L)
    A = (E[0] + 1.6 * uA[0], E[1] + 1.6 * uA[1])
    dirAE = math.atan2(E[1] - A[1], E[0] - A[0])
    best = None
    for i in range(1, 400):
        s_ = i / 400
        Dp = (B[0] + (E[0] - B[0]) * s_, B[1] + (E[1] - B[1]) * s_)
        diff = abs(abs(math.degrees(dirAE - math.atan2(Dp[1] - A[1], Dp[0] - A[0]))) - 30)
        if best is None or diff < best[0]:
            best = (diff, Dp)
    D = best[1]
    T = lambda p: (40 + (p[0] + 0.6) * k, 210 - p[1] * k)
    A, B, C, D, E = T(A), T(B), T(C), T(D), T(E)
    s = ''
    if stage == 1:
        s += poly([B, C, E], '#bbdefb', 'none', 0, 0.8)
    if stage == 2:
        s += poly([A, E, D], '#ffe082', 'none', 0, 0.8)
    s += line(B, C) + line(C, A) + line(B, E) + line(A, D)
    for p_, nm, dx, dy in [(A, 'A', -12, -8), (B, 'B', -10, 10), (C, 'C', 10, 8), (D, 'D', 14, 4), (E, 'E', 10, -12)]:
        s += text((p_[0] + dx, p_[1] + dy), nm, 16, '#000', 'middle', 'bold')
    s += angmark(A, E, D, 26, BLU, 1.8, label='30°', at=(A[0] + 52, A[1] - 6), lcolor=BLU)
    s += angmark(B, C, E, 26, BLU, 1.8, label='80°', at=(B[0] + 62, B[1] - 34), lcolor=BLU)
    s += angmark(C, B, A, 30, BLU, 1.8, label='25°', at=(C[0] - 30, C[1] + 22), lcolor=BLU)
    s += angmark(D, A, E, 18, RED, 2, label='x', at=(D[0] - 44, D[1] - 22), lcolor=RED)
    if stage >= 1:
        s += angmark(E, A, D, 16, ORG, 2, label='105°', at=(E[0] + 30, E[1] + 40), lcolor=ORG)
    return svg(370, 235, s)


def o18(d, pr):
    h = H(d, pr, fig=fig_e(0), figw=64) + kata(['x は △AED の角。ほかの 2 つの角を求める', 'E の角 ∠AED は △BCE の外角（となりにない 2 つの内角の和）', '三角形の内角の和 180° から x を求める'])
    s1 = step(1, '△BCE の外角 ∠AED を求める', calc([(r'\angle AED=80^\circ+25^\circ=105^\circ', '外角 ＝ となりにない 2 つの内角の和')]), fig_e(1), 64)
    s2 = step(2, '△AED の内角の和から x を求める', calc([(r'x=180^\circ-30^\circ-105^\circ=45^\circ', '三角形の 3 つの角の和は 180°')]), fig_e(2), 64)
    return problem([h, s1, s2 + miss(['× ∠AED を 180°−80°−25° とする → ○ それは ∠BEC。∠AED はその外側の角'])])


def o19(d, pr):
    h = H(d, pr) + kata(['地面に影をつくるのは、木の上の 3m 分（壁に映る 2m 分は横にずらして考える）', '「身長：影」と「木の上の部分：きょり」は同じ形', '言葉の比の下に数の比を書いて解く'])
    s1 = step(1, '木の高さを 2m と 3m に分ける', '<p>壁の 2m の高さで横に線を引くと、上の 3m 分と光の線で、色の三角形ができる。この三角形の横がきょり。</p>', V.fig_shadow(1), 66)
    s2 = step(2, '言葉の比の下に数の比を書く', '<p>160cm＝1.6m（単位を m にそろえる）</p>' + ratio(['人の身長', '人の影', '木の上の部分', '木と壁のきょり'], ['1.6 m', '2.4 m', '3 m', '<span class="r">x m</span>']), V.fig_person(), 48)
    s3 = step(3, '比の式を解く', calc([
        (r'1.6:2.4=3:x', '数の比'),
        (r'1.6\times x=2.4\times3', '外側どうし ＝ 内側どうし'),
        (r'1.6x=7.2', ''),
        (r'x=\dfrac{7.2}{1.6}=\dfrac{72}{16}=\dfrac{9}{2}=4.5', '分母と分子を 10 倍、8 で約分'),
    ]))
    return problem([h, s1, s2, s3 + miss(['× 5m のまま 1.6：2.4＝5：x とする → ○ 壁に映った 2m 分をひいて 3m で考える'])])


def o31(d, pr):
    h = H(d, pr) + kata(['袋 A の玉が十の位、袋 B の玉が一の位', '表のマスに 2 けたの整数を書き、3 の倍数に赤○'])
    tb, cnt = grid_table([1, 2, 3], [1, 2, 3, 4, 5], 'A＼B', lambda a, b: 10 * a + b, lambda a, b: (10 * a + b) % 3 == 0)
    assert cnt == 5
    s1 = step(1, '袋の中を図で見る', '<div style="width:80mm">%s</div>' % fig_bags([1, 2, 3], [1, 2, 3, 4, 5], sa='十の位', sb='一の位'))
    s2 = step(2, '表のマスに整数を書き、3 の倍数に赤○', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (tb, calc([
        (r'\text{(ア)}\ 3\times5=15\ \text{通り}', 'マスの数'),
        (r'\text{赤○}=5\ \text{通り}', '12、15、21、24、33'),
        (r'\text{(イ)}\ \dfrac{5}{15}=\dfrac{1}{3}', '5 で約分'),
    ])))
    return problem([h, s1, s2])


def o32(d, pr):
    h = H(d, pr) + kata([r'√ がはずれて整数になるのは、中が 1、4、9、16 …（同じ数を 2 回かけた数）のとき', '表のマスに a×b を書き、1、4、9 に赤○'])
    s1 = step(1, '袋の中を図で見る', fig_bags([1, 2, 3], [1, 2, 3, 4, 5], 'a（袋 A）', 'b（袋 B）'))
    tb, cnt = grid_table([1, 2, 3], [1, 2, 3, 4, 5], 'a＼b', lambda a, b: a * b, lambda a, b: a * b in (1, 4, 9, 16))
    assert cnt == 4
    s2 = step(2, '表のマスに a×b を書き、1、4、9 に赤○', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (tb, calc([
        (r'\sqrt1=1,\ \sqrt4=2,\ \sqrt9=3', '整数になる'),
        (r'\text{赤○}=4\ \text{通り}', ''),
    ])))
    s3 = step(3, '確率', calc([(r'\dfrac{4}{15}', '全部は 3×5＝15 通り。これ以上約分できない')]))
    return problem([h, s1, s2, s3 + miss([r'× ab＝2 も \(\sqrt2\) で整数と思う → ○ 1、4、9 だけ'])], nocol=True)


def o4(d, pr):
    h = H(d, pr, fig=V.fig_iso(0), figw=46) + NITON
    h += kata(['∠CAD は △ABC の A の外角（B、A、D は一直線）', '外角 ＝ となりにない 2 つの内角の和', '証明のテンプレに入れる。理由は（ ）の中に書く'])
    s1 = step(1, 'ア：∠CAD を x で表す', calc([(r'\angle CAD=\angle x+\angle x=2\angle x', '△ABC の外角 ＝ ∠ABC＋∠ACB')]), V.fig_iso(1, 0.75), 46)
    s2 = step(2, 'イ：△ACD の残りの 2 つの角の和', calc([(r'\angle ACD+\angle ADC=180^\circ-2\angle x', '三角形の内角の和は 180°')]))
    s3 = step(3, '証明のテンプレに入れる', pf([
        ('∠ABC＝∠x とすると', ),
        ('∠ACB＝∠x', 'AB＝AC の二等辺三角形の底角は等しい'),
        ('∠CAD＝<span class="r">2∠x</span>', '△ABC の外角は、となりにない 2 つの内角の和'),
        ('∠ACD＋∠ADC＝<span class="r">180°−2∠x</span>', '△ACD の内角の和は 180°'),
        ('∠ACD＝∠ADC＝90°−∠x', 'AC＝AD の二等辺三角形の底角は等しいので、半分ずつ'),
        ('∠BCD＝∠ACB＋∠ACD＝∠x＋(90°−∠x)＝90°',),
    ]))
    return problem([h, s1, s2, s3 + miss(['× ア を 180°−2∠x とする → ○ それは ∠BAC。∠CAD はその外側（外角）'])])



def fig_road(stage):
    k = 32
    X = lambda m: 20 + m * k
    s = line((10, 70), (400, 70), '#111', 2)
    s += poly([(X(11), 40), (X(11) + 14, 40), (X(11) + 14, 70), (X(11), 70)], '#888', '#111', 1.5) + text((X(11) + 7, 30), '障害物', 13, '#333')
    pts = {'A': 0, 'B': 4, 'C': 10.4}
    if stage == 'g':
        pts = {'A': 0, 'B': 4, 'C': 10.4}
    for nm, m in pts.items():
        s += line((X(m), 62), (X(m), 78), '#111', 2) + text((X(m), 94), nm, 17, '#000', 'middle', 'bold')
    def seg(a, b, col, lab, y=56):
        return line((X(a), y), (X(b), y), col, 5) + text(((X(a) + X(b)) / 2, y - 14), lab, 15, col, 'middle', 'bold')
    if stage == 'g':
        s += seg(0, 4, RED, '速さ x × 0.5 秒') + seg(4, 10.4, BLU, 'ブレーキ（BC 間）')
    if stage == 1:
        s += seg(0, 4, RED, '8×0.5＝4 m')
    if stage == 2:
        s += seg(0, 4, '#bbb', '4 m') + seg(4, 10.4, BLU, '6.4 m')
    if stage == 3:
        s += seg(0, 4, '#bbb', '4 m') + seg(4, 10.4, '#bbb', '6.4 m') + seg(10.4, 11, RED, '?', 56)
        s += line((X(0), 112), (X(11), 112), GRN, 2) + line((X(0), 104), (X(0), 120), GRN, 2) + line((X(11), 104), (X(11), 120), GRN, 2)
        s += text(((X(0) + X(11)) / 2, 128), 'A から障害物まで 11 m', 14, GRN, 'middle', 'bold')
    return svg(410, 140, s)


def fig_y05():
    pl = Plane(220, 200, -1, 10, -0.8, 6)
    pl.seg((0, 0), (10, 5), RED, 2.6)
    pl.lab((7, 3.5), 'y＝0.5x', -10, -16, 18, RED, bold=True)
    pl.lab((6.5, 1.2), '原点を通る', 0, 0, 15, '#333', bold=True)
    pl.lab((6.5, 0.5), '右上がりの直線', 0, 0, 15, '#333', bold=True)
    return pl.svg()


def fig_y10(stage):
    pl = Plane(240, 220, -1, 9, -0.8, 7.5)
    pl.curve(lambda x: x * x / 10, 0, 8.3, BLU if stage else '#111')
    pl.seg((5, 0), (5, 2.5), RED, 1.4, '4,3'); pl.seg((0, 2.5), (5, 2.5), RED, 1.4, '4,3')
    pl.pt((5, 2.5), '', 0, 0, RED, 16, 5)
    pl.lab((5, 0), 'x＝5', 0, 16, 16, RED, bold=True); pl.lab((0, 2.5), 'y＝2.5', -4, -12, 16, RED, 'end', bold=True)
    pl.lab((6.5, 6.3), 'y＝ax²', -10, 0, 18, BLU, bold=True)
    return pl.svg()


def o21(d, pr):
    q = ('自動車の運転手が危険に気づいた地点を A、ブレーキをかけ始めた地点を B、止まった地点を C とします。'
         + mk('①', 'A から B までは速さが変わらず') + '、' + mk('②', 'かかる時間はいつも 0.5 秒') + 'です。<br>'
         + mk('③', 'A 地点の速さと AB 間のきょり') + 'の関係を表すグラフはどれですか。<br>ア 縦軸上の点から右下がりの直線　イ 原点を通る右上がりの直線　ウ 横軸に平行な直線　エ 右下がりの曲線')
    fk = fukidashi([('①', '速さが変わらない → <b>きょり ＝ 速さ × 時間</b> が使える'),
                    ('②', '時間はいつも同じ <b>0.5</b>'),
                    ('③', 'x ＝ A 地点の速さ、y ＝ AB 間のきょり → <b class="r">y ＝ x × 0.5</b>')])
    h = H(d, pr, q=q, after_q=fk)
    s1 = step(1, '図で AB 間を確かめる', '<p>A で気づいてから B でブレーキをかけるまでの 0.5 秒に進むのが AB 間（赤）。</p>' + '<div style="width:92mm">%s</div>' % fig_road('g'))
    s2 = step(2, '吹き出しの順に式を作る', calc([
        (r'\text{きょり}=\text{速さ}\times\text{時間}', '①'),
        (r'y=x\times0.5', '②③ 速さ x、時間 0.5、きょり y'),
        (r'y=0.5x', 'x の前に数 → 比例の式'),
    ]))
    s3 = step(3, '式の形からグラフを決める', '<p>y＝0.5x は<b>比例</b>。比例のグラフは<b>原点を通る直線</b>。<br>0.5 はプラス → <b>右上がり</b>。→ <b class="r">イ</b></p>'
              + '<p class="g">ア は y＝−ax＋b、ウ は y＝b、エ は反比例の形。</p>', fig_y05(), 46)
    return problem([h, s1, s2, s3])


def o22(d, pr):
    h = H(d, pr) + kata(['「2 乗に比例」→ 式は y＝ax²', 'わかっている組（x＝5、y＝2.5）を入れて a を求める'])
    s1 = step(1, 'y＝ax² のグラフの上の点 (5, 2.5)', '<p>B の速さ 5 のとき、BC 間 2.5 m → グラフは点 (5, 2.5) を通る。</p>', fig_y10(1), 48)
    s2 = step(2, 'x＝5、y＝2.5 を入れて a を求める', calc([
        (r'2.5=a\times5^2', ''),
        (r'2.5=25a', ''),
        (r'a=\dfrac{2.5}{25}=\dfrac{25}{250}=\dfrac{1}{10}', '分母と分子を 10 倍して小数をなくす'),
    ]))
    return problem([h, s1, s2 + miss(['× y＝ax として a＝0.5 にする → ○「2 乗に比例」は y＝ax²'])], nocol=True)


def o23(d, pr):
    q = ('自動車の運転手が危険に気づいた地点を A、ブレーキをかけ始めた地点を B、止まった地点を C とします。A から B までは速さが変わらず、かかる時間はいつも 0.5 秒です。<br>'
         + mk('①', 'A 地点での速さが秒速 8m') + ' の自動車が、障害物の手前の C 地点で止まりました。'
         + mk('②', 'A 地点から障害物までのきょりが 11m') + ' のとき、' + mk('③', 'C 地点から障害物までのきょり') + 'は何 m ですか。（'
         + mk('④', 'BC 間は (2) の式') + 'を使います。）')
    fk = fukidashi([('①', 'AB 間 ＝ 速さ × 時間 ＝ <b>8 × 0.5</b>（B での速さも 8）'),
                    ('②', 'A から障害物までの全体が <b>11 m</b>'),
                    ('④', 'BC 間 ＝ <b>8² を 10 でわる</b>（(2) の式の x に 8）'),
                    ('③', '求めるのは残り：<b class="r">11 −（AB 間 ＋ BC 間）</b>')])
    h = H(d, pr, q=q, after_q=fk)
    s1 = step(1, '① AB 間のきょり', calc([(r'8\times0.5=4\ \text{m}', '速さ × 時間')]) + '<div style="width:88mm">%s</div>' % fig_road(1))
    s2 = step(2, '④ BC 間のきょり（(2) の式）', calc([(r'y=\dfrac{1}{10}\times8^2=\dfrac{64}{10}=6.4\ \text{m}', 'x＝8 を入れる')]) + '<div style="width:88mm">%s</div>' % fig_road(2))
    s3 = step(3, '②③ 全体 11 m から引く', calc([(r'AC=4+6.4=10.4\ \text{m}', 'A から止まるまで'), (r'11-10.4=0.6\ \text{m}', '')]) + '<div style="width:88mm">%s</div>' % fig_road(3))
    return problem([h, s1, s2, s3 + miss(['× BC 間の 6.4m だけで 11−6.4 → ○ AB 間の 4m もたす'])])


def fig5(stage):
    pl = Plane(290, 290, -1, 13.5, -1, 13.5)
    pl.curve(lambda x: x * x / 3, 0, 6.4, '#1f3a5f')
    A, B, C, D = (6, 12), (3, 3), (9, 0), (12, 9)
    if stage == 'a':
        pl.seg(A, (6, 0), RED, 1.4, '4,3'); pl.seg(A, (0, 12), RED, 1.4, '4,3')
        pl.lab((6, 0), 'x＝6', 0, 16, 17, RED, bold=True); pl.lab((0, 12), 'y＝12', 8, -12, 17, RED, 'start', bold=True)
        pl.pt(A, 'A(6, 12)', 34, 4, RED, 17, 5); pl.pt(B, 'B(3, 3)', 36, 4, '#111', 16)
        return pl.svg()
    def arrow(p, q, col, lab):
        x1, y1, x2, y2 = pl.X(p[0]), pl.Y(p[1]), pl.X(q[0]), pl.Y(q[1])
        a = math.atan2(y2 - y1, x2 - x1)
        pl.add(line((x1, y1), (x2, y2), col, 3) + poly([(x2, y2), (x2 - 11 * math.cos(a - 0.4), y2 - 11 * math.sin(a - 0.4)), (x2 - 11 * math.cos(a + 0.4), y2 - 11 * math.sin(a + 0.4))], col, col, 1))
        pl.lab(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), lab, 0, -16, 16, col, bold=True)
    if stage == 6:
        pl.add(poly([(pl.X(p[0]), pl.Y(p[1])) for p in (A, B, C, D)], '#e3f2fd', '#111', 1.6, 0.8))
        pl.seg(A, D, RED, 3.5); pl.seg(B, C, RED, 3.5); pl.seg(A, B, BLU, 3.5); pl.seg(D, C, BLU, 3.5)
        pl.pt(C, 'C', 0, 16, '#111', 16); pl.pt(D, 'D', 12, -8, '#111', 16)
    if stage in (2, 3):
        pl.add(poly([(pl.X(p[0]), pl.Y(p[1])) for p in (A, B, C, D)], 'none', '#999', 1.6, 1, '5,4'))
    if stage == 1:
        arrow(A, D, RED, '右 6・下 3')
        pl.pt(D, 'D(12, 9)', -8, 20, '#111', 16)
    if stage == 2:
        arrow(A, D, '#bbb', '')
        arrow(B, C, RED, '右 6・下 3')
        pl.pt(C, 'C(9, 0)', 0, 18, RED, 17, 5); pl.pt(D, 'D', 10, -10, '#111', 16)
    if stage == 3:
        pl.add(poly([(pl.X(p[0]), pl.Y(p[1])) for p in (A, B, C)], '#ffe082', '#111', 1.6, 0.7))
        pl.seg(A, C, RED, 2.4)
        pl.lab((7.2, 4.5), '半分', 0, 0, 17, RED, bold=True)
        pl.pt(C, 'C', 0, 16, '#111', 16); pl.pt(D, 'D', 10, -10, '#111', 16)
    if stage in (4, 5):
        pl.add(poly([(pl.X(p[0]), pl.Y(p[1])) for p in (A, B, C, D)], 'none', '#999', 1.6, 1, '5,4'))
        P = (5, 2)
        pl.add(poly([(pl.X(p[0]), pl.Y(p[1])) for p in (A, B, P)], '#bbdefb', '#111', 1.6, 0.8))
        for t in (1, 2):
            q = (3 + 2 * t, 3 - t)
            pl.pt(q, '', 0, 0, '#111', 14, 3)
        pl.lab((4, 2.5), '1', 0, 14, 16, RED, bold=True); pl.lab((6, 1.5), '1', 0, 14, 16, '#555', bold=True); pl.lab((8, 0.5), '1', 0, 14, 16, '#555', bold=True)
        pl.pt(P, 'P(5, 2)', 6, -14, RED, 17, 5); pl.pt(C, 'C', 0, 16, '#111', 16)
        if stage == 5:
            pl.curve(lambda x: 2 * x * x / 25, 0, 10, RED, 2, dash='6,4')
            pl.lab((10, 8), 'y＝bx²', 0, 0, 17, RED, bold=True)
    pl.pt(A, 'A', -12, -6, '#111', 16); pl.pt(B, 'B', -14, -4, '#111', 16)
    return pl.svg()


def o51(d, pr):
    h = H(d, pr, fig=V.fig_pg(0, 0.8), figw=50) + kata(['グラフ上の点 A の x、y を y＝ax² にそのまま入れる'])
    s1 = step(1, 'A の x と y を読む', '<p>A(6, 12) → <span class="r">x＝6、y＝12</span></p>', fig5('a'), 52)
    s2 = step(2, 'y＝ax² に入れる', calc([(r'12=a\times6^2', ''), (r'12=36a', ''), (r'a=\dfrac{12}{36}=\dfrac{1}{3}', '12 で約分')]) + why('確かめ：B(3, 3) も　\\(\\dfrac13\\times3^2=3\\) → OK'))
    return problem([h, s1, s2], nocol=True)


def o52(d, pr):
    h = H(d, pr) + kata(['平行四辺形では、向かい合う辺が平行で長さが等しい', 'だから A→D の動き と B→C の動き は同じ（同じ矢印）', 'B から同じ矢印で動かすと C'])
    s1 = step(1, '頂点の順番を確かめる', '<p>平行四辺形 ABCD は A→B→C→D の順に回る。<br>向かい合う辺は <b>AB と DC</b>、<b class="r">AD と BC</b>。<br>AD と BC は平行で長さが同じ → 同じ向き・同じ長さの矢印。</p>', fig5(6), 50)
    s2 = step(2, 'A から D への動きを調べる', calc([(r'x:\ 12-6=+6', '右へ 6'), (r'y:\ 9-12=-3', '下へ 3')]) + '<p>A→D は「右へ 6、下へ 3」の矢印（赤）。</p>', fig5(1), 50)
    s3 = step(3, 'B から同じ矢印で動かす', calc([(r'C=(3+6,\ 3-3)=(9,\ 0)', 'x は ＋6、y は −3')]) + '<p>y 座標が 0 → C は x 軸上。問題の条件に合う。</p>', fig5(2), 50)
    s4 = step(4, '確かめ：A→B と D→C も同じ動き', calc([(r'A\to B:\ \text{左へ 3、下へ 9}', '(6, 12)→(3, 3)'), (r'D\to C:\ \text{左へ 3、下へ 9}', '(12, 9)→(9, 0) → OK')]))
    return problem([h, s1, s2, s3, s4 + miss(['× A→B の動きを D から動かす → ○ 向かい合う辺 AD と BC の動きが同じ'])], nocol=True)


def o53(d, pr):
    def F(st, w=52):
        import re as _r
        return '<div style="width:%dmm;margin:0 auto">%s</div>' % (w, _r.sub(r'<svg width="\d+" height="\d+"', '<svg style="width:100%;height:auto"', fig5(st), 1))
    h = H(d, pr) + kata(['平行四辺形は対角線 AC で半分ずつ', '△ABP と △ABC は頂点 A が同じ → 面積の比 ＝ BP：BC', 'P を y＝bx² に入れる'])
    s1 = step(1, '△ABC は平行四辺形の半分', '<p>対角線 AC で 2 つの合同な三角形に分かれる（黄色が △ABC）。</p>' + calc([(r'\text{平行四辺形}:\triangle ABC=6:3', '半分'), (r'\triangle ABC:\triangle ABP=3:1', '')]) + F(3))
    s2 = step(2, 'BC を 3 等分して P を決める', '<p>△ABP と △ABC は高さが同じ → BP：BC＝1：3。<br>B→C は右へ 6、下へ 3。その 1 つ分は<b>右へ 2、下へ 1</b>。</p>' + calc([(r'P=(3+2,\ 3-1)=(5,\ 2)', '')]) + F(4))
    s3 = step(3, 'P(5, 2) を y＝bx² に入れる', '<p>y＝bx² のグラフ（赤の点線）が P を通る。</p>' + calc([(r'2=b\times5^2=25b', ''), (r'b=\dfrac{2}{25}', '')]) + F(5))
    return problem([h, s1, s2, s3])


OV = {'1（4）': o14, '2（1）': o21, '2（2）': o22, '2（3）': o23, '5（1）': o51, '5（2）': o52, '5（3）': o53, '1（2）': o12, '1（5）': o15, '1（6）': o16, '1（7）': o17, '1（8）': o18, '1（9）': o19, '3（1）': o31, '3（2）': o32, '4': o4}
TITLE, PROBS, COVER = make(2023, OV, style2=True)
