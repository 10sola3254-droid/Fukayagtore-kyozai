# -*- coding: utf-8 -*-
from yearbase import *
from common import *
import v3_y2023 as V


def o12(d, pr):
    h = H(d, pr) + junban(['かけ算を先にする（√8×√12＝√96）', '√96、√24 をはしご算で a√6 の形にする', '√6 の数どうしをひく'])
    s1 = step(1, 'かけ算をする', calc([(r'\sqrt8\times\sqrt{12}-\sqrt{24}=\sqrt{96}-\sqrt{24}', '8×12＝96')]))
    s2 = step(2, 'はしご算で √ の中を小さくする', '<div class="sflex"><div>%s</div><div class="stx">%s</div><div>%s</div><div class="stx">%s</div></div>' % (
        ladder(96, [2, 2, 2, 2]), calc([(r'96=2\times2\times2\times2\times6', ''), (r'\sqrt{96}=2\times2\sqrt6=4\sqrt6', '')]),
        ladder(24, [2, 2]), calc([(r'24=2\times2\times6', ''), (r'\sqrt{24}=2\sqrt6', '')]))) + '<p class="g">同じ数が 2 つで 1 つ外に出る（2×2 → 外に 2）</p>'
    s3 = step(3, 'ひく', calc([(r'4\sqrt6-2\sqrt6=(4-2)\sqrt6=2\sqrt6', '√6 を文字のように考える')]))
    return problem([h, s1, s2, s3 + miss([r'× \(\sqrt{96}-\sqrt{24}=\sqrt{72}\) → ○ √ の中どうしはひけない'])], pack=True)


def o15(d, pr):
    h = H(d, pr) + junban(['√75 をはしご算で a√3 の形にする', r'\(\dfrac{9}{\sqrt3}\) は分母と分子に √3 をかける（有理化）', '√3 の数どうしをたす'])
    s1 = step(1, '√75 を小さくする', '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (
        ladder(75, [5, 5]), calc([(r'75=5\times5\times3', '左のはしご算（割り算の逆）'), (r'\sqrt{75}=5\sqrt3', '5 が 2 つで外に 5')])))
    s2 = step(2, '有理化する', calc([
        (r'\dfrac{9}{\sqrt3}=\dfrac{9\times\sqrt3}{\sqrt3\times\sqrt3}', '分母と分子に √3 をかける'),
        (r'=\dfrac{9\sqrt3}{3}=3\sqrt3', '√3×√3＝3、9 と 3 を約分'),
    ]))
    s3 = step(3, 'たす', calc([(r'5\sqrt3+3\sqrt3=(5+3)\sqrt3=8\sqrt3', '')]))
    return problem([h, s1, s2, s3 + miss([r'× \(\dfrac{9}{\sqrt3}=3\)（√3 を 3 と思う） → ○ 分母と分子に √3 をかけて有理化する'])])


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
    return problem([h, s1, s2, s3 + miss(['× ②×3 のとき右辺の 10 に 3 をかけ忘れる → ○ 全部の項にかける'])])


def o17(d, pr):
    return convert(pr, d, extra={1: '<p>( )( ) にできるか：かけて 5、たして −7 の組</p>' + pairs(5, -7, [(1, 5), (-1, -5)]) + '<p>→ ない → 解の公式</p>'})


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
    h = H(d, pr) + kata(['袋 A（十の位）→ 袋 B（一の位）の樹形図を全部かく', '3 の倍数は 1 つずつ 3 でわり切れるか確かめる'])
    tr, cnt, tot = tree([1, 2, 3], lambda a: [1, 2, 3, 4, 5], lambda a, b: (10 * a + b) % 3 == 0, cols=3, leaf=lambda a, b: '→ %d' % (10 * a + b), lab=('袋A', '袋B'))
    assert (cnt, tot) == (5, 15)
    s1 = step(1, '樹形図を全部かく（○＝3 の倍数）', tr)
    s2 = step(2, '数える', calc([
        (r'\text{(ア)}\ 3\times5=15\ \text{通り}', '樹形図の枝の数'),
        (r'\text{3 の倍数}=5\ \text{通り}', '12、15、21、24、33'),
        (r'\text{(イ)}\ \dfrac{5}{15}=\dfrac{1}{3}', '5 で約分'),
    ]))
    return problem([h, s1, s2 + miss(['× 33 を見落とす → ○ 樹形図の全部の数を 1 つずつ確かめる'])], nocol=True)


def o32(d, pr):
    h = H(d, pr) + kata([r'√ がはずれて整数になるのは、中が 1、4、9、16 …（2 乗の数）のとき', '樹形図を全部かいて、ab を書きこむ'])
    tr, cnt, tot = tree([1, 2, 3], lambda a: [1, 2, 3, 4, 5], lambda a, b: a * b in (1, 4, 9, 16), cols=3, leaf=lambda a, b: 'ab＝%d' % (a * b), lab=('a', 'b'))
    assert (cnt, tot) == (4, 15)
    s1 = step(1, '樹形図に ab を書く（○＝2 乗の数）', tr)
    s2 = step(2, '数える', calc([
        (r'ab=1,\ 4,\ 4,\ 9\ \to\ 4\ \text{通り}', '(1,1)(1,4)(2,2)(3,3)'),
        (r'\dfrac{4}{15}', 'これ以上約分できない'),
    ]))
    return problem([h, s1, s2 + miss([r'× ab＝2 も \(\sqrt2\) で整数と思う → ○ 2 乗の数（1、4、9）だけ'])], nocol=True)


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


OV = {'1（2）': o12, '1（5）': o15, '1（6）': o16, '1（7）': o17, '1（8）': o18, '1（9）': o19, '3（1）': o31, '3（2）': o32, '4': o4}
TITLE, PROBS, COVER = make(2023, OV)
