# -*- coding: utf-8 -*-
"""2021 学校選択 大問5 の類題（本番：∠A＝∠D＝90°の台形と2つの動点 P，Q　⑴ 式と変域　⑵ 面積比 3：1　⑶ 台形の半分）"""
from common import *   # noqa
from figs23 import ns  # noqa
from kit import L  # noqa

U = '大問5'
T = '2021 数学（学校選択）類題プリント　大問5'
YEL = '#fff59d'
K = 20
A_, B_, C_, D_ = (45, 195), (45 + 8 * K, 195), (45 + 2 * K, 195 - 8 * K), (45, 195 - 8 * K)


def qpos(x):
    if x <= 8:
        return (A_[0], A_[1] - x * K)
    if x <= 10:
        return (D_[0] + (x - 8) * K, D_[1])
    return lerp(C_, B_, (x - 10) / 10)


def ppos(x):
    return (A_[0] + min(x, 8) * K, A_[1])


def fig(x=None, tri='apq'):
    A, B, C, D = A_, B_, C_, D_
    s = ''
    if x is not None:
        P, Q = ppos(x), qpos(x)
        if 'apq' in tri:
            s += poly([A, P, Q], YEL, ORG, 1.8, 0.8)
        if 'aqc' in tri:
            s += poly([A, Q, C], '#bbdefb', BLU, 1.6, 0.6)
    s += poly([A, B, C, D]) + rightmark(A, B, D, 9) + rightmark(D, A, C, 9)
    s += dim(A, D, '8cm', 16, '#555', 12, side=-1) + dim(D, C, '2cm', 12, '#555', 12) + dim(A, B, '8cm', 16, '#555', 12, side=-1) + dim(C, B, '10cm', 16, '#555', 12, away=A)
    if x is not None:
        P, Q = ppos(x), qpos(x)
        s += dot(P, 4.5, RED) + dot(Q, 4.5, RED) + L(P, 'P', 0, 17, 13, RED, 'bold') + L(Q, 'Q', 12 if x > 8 else -13, -7 if 8 < x <= 10 else 3, 13, RED, 'bold')
    s += L(A, 'A', -10, 13) + L(B, 'B', 10, 13) + L(C, 'C', 8, -8) + L(D, 'D', -10, -6)
    return ns(svg(265, 230, s))


A = [
    ('⑴', '動点：x 秒後の長さ → 面積の式', [
        ('∠A＝90°の直角三角形の辺上を，P，Q が A から同時に毎秒 2cm で動きます（P は横の辺，Q はたての辺）。x 秒後の △APQ の面積 y を x の式で表しなさい。', 16),
        ('長さ 6cm の辺 AD 上を，点 Q が A から毎秒 1cm で動きます。Q が D に着くまでの x の変域を答えなさい。', 10)]),
    ('⑵', '高さが同じ三角形 → 面積の比＝底辺の比', [
        ('△ABC の面積は 30cm² です。辺 BC 上に点 Q があり，BQ：QC＝2：3 のとき，△ABQ と △AQC の面積を求めなさい。', 16),
        ('BC＝10cm の辺上を点 Q が C から B へ動き，CQ＝t cm のとき，問1 の △AQC の面積を t の式で表しなさい。', 14)]),
    ('⑶', '場合分けして，変域に入るか確かめる', [
        (r'\(\dfrac{1}{2}x^2=18\) を解きなさい。また，x の変域が \(0\leqq x\leqq5\) のとき，答えとして適するものを選びなさい。', 16),
        (r'\(\sqrt{30}\) は，どんな2つの整数の間にありますか。', 10)]),
]


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', 'AP，AQ を x で表す → 直角三角形の面積＝AP×AQ÷2')]
    o.append(apair(ac('⑴-1', Q['⑴-1'], m('y=2x^2'), calc([(r'\dfrac{1}{2}\times2x\times2x=2x^2', '')], 'sm')),
                   ac('⑴-2', Q['⑴-2'], m(r'0\leqq x\leqq6'), '<p>6÷1＝6 秒</p>')))
    o.append(akh('⑵', '頂点 A が同じで底辺が同じ直線上 → 面積の比＝底辺の比'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], '12 cm²，18 cm²', calc([(r'30\times\dfrac{2}{5}=12,\ 30\times\dfrac{3}{5}=18', '')], 'sm')),
                   ac('⑵-2', Q['⑵-2'], m('3t') + ' cm²', calc([(r'30\times\dfrac{t}{10}=3t', '')], 'sm'))))
    o.append(akh('⑶', '出た答えが変域に入るかを必ず確かめる'))
    o.append(apair(ac('⑶-1', Q['⑶-1'], 'x＝±6 → 変域に入るものはない', calc([(r'x^2=36\quad x=\pm6', '6＞5，−6＜0')], 'sm')),
                   ac('⑶-2', Q['⑶-2'], '5 と 6 の間', calc([(r'\sqrt{25}\lt\sqrt{30}\lt\sqrt{36}', '')], 'sm'))))
    return o


B = [
    ('右の図のような，AB＝AD＝8cm，CD＝2cm，BC＝10cm，∠A＝∠D＝90°の台形 ABCD があります。点 P は点 A を出発して，辺 AB 上を毎秒 1cm の速さで動き，点 B に到着すると止まります。また，点 Q は点 A を出発して，辺 AD，DC，CB 上を順に毎秒 1cm の速さで動き，点 B に到着すると止まります。2点 P，Q が点 A を同時に出発してから x 秒後の △APQ の面積を y cm² とするとき，点 Q が点 D に到着するまでの x と y の関係を式で表しなさい。また，そのときの x の変域を求めなさい。（5点）', 24, fig(), 50),
    ('△APQ と △AQC の面積の比が 3：1 になるときの x の値をすべて求めなさい。（6点）', 50),
    ('△APQ の面積が台形 ABCD の面積の半分になるときの x の値を，途中の説明も書いてすべて求めなさい。（6点）', 56),
]


def b_answers():
    o = []
    o += bk(U, '⑴', ('関数', '動点：Q が AD 上のとき'), B[0][0], m(r'y=\dfrac{1}{2}x^2') + '，' + m(r'0\leqq x\leqq8'),
            step(1, '式と変域', calc([(r'AP=x,\ AQ=x', 'どちらも毎秒 1cm'), (r'y=\dfrac{1}{2}\times x\times x=\dfrac{1}{2}x^2', 'AP が底辺，AQ が高さ'), (r'0\leqq x\leqq8', 'AD＝8cm を毎秒 1cm → 8 秒')]), fig(5), 48),
            kt=['x 秒後 AP＝x，AQ＝x', '△APQ は ∠A＝90° の直角三角形 → AP×AQ÷2', 'Q が D に着くのは 8 秒後'])
    o.append(wrap(miss(['× y＝x² → ○ 三角形なので ÷2', '× 変域を 0≦x≦20 → ○ 聞かれているのは Q が D に着くまで'])))
    o += bk(U, '⑵', ('関数', '場合分け：Q がどの辺にいるか'), B[1][0], m(r'x=6,\ \dfrac{25}{2}'),
            step(1, 'Q が AD 上（0＜x≦8）', calc([
                (r'\triangle APQ=\dfrac{1}{2}x^2,\quad\triangle AQC=\dfrac{1}{2}\times x\times2=x', '△AQC は底辺 AQ，高さ DC＝2'),
                (r'\dfrac{1}{2}x^2=3x\quad x^2-6x=0\quad x(x-6)=0', '△APQ＝3×△AQC'),
                (r'x=6', '0＜x≦8 に入る → ○')]), fig(6, 'apq aqc'), 40),
            step(2, 'Q が DC 上（8≦x≦10）', '<p>P は B で止まっている → △APQ＝△ABQ＝\\(\\dfrac{1}{2}\\)×8×8＝32。△AQC は底辺 QC＝10−x，高さ AD＝8。</p>' + calc([
                (r'32=3\times\dfrac{1}{2}\times(10-x)\times8=12(10-x)', ''),
                (r'10-x=\dfrac{8}{3}\quad x=\dfrac{22}{3}', '8 より小さい → ×')]), fig(9, 'apq aqc'), 40),
            step(3, 'Q が CB 上（10≦x≦20）', '<p>△ABC＝\\(\\dfrac{1}{2}\\)×8×8＝32 を，Q が CQ：QB に分ける（高さが同じ → 底辺の比）。</p>' + calc([
                (r'CQ=x-10,\ QB=20-x', 'CB＝10'),
                (r'\triangle AQC=\dfrac{32(x-10)}{10},\ \triangle ABQ=\dfrac{32(20-x)}{10}', ''),
                (r'20-x=3(x-10)', '3：1 → QB＝3×CQ'),
                (r'4x=50\quad x=\dfrac{25}{2}', '10≦x≦20 に入る → ○')]), fig(12.5, 'apq aqc'), 40),
            kt=['Q のいる辺で3つに分ける：AD（0〜8秒）・DC（8〜10秒）・CB（10〜20秒）', 'それぞれ △APQ と △AQC を x で表す', '解いたら変域に入るか確かめる'])
    o.append(wrap(miss(['× 1つの式だけで解く → ○ Q のいる辺ごとに式がかわる', r'× \(x=\dfrac{22}{3}\) も答える → ○ 8≦x≦10 に入らない'])))
    an = toan(['台形 ABCD の面積は (2＋8)×8÷2＝40cm² なので，△APQ＝20 となる x を求める。',
               r'0≦x≦8 のとき \(\dfrac{1}{2}x^2=20\) より \(x=2\sqrt{10}\)（6＜2√10＜7 なので適する）',
               '8≦x≦10 のとき △APQ＝32 なので適さない',
               r'10≦x≦20 のとき \(\dfrac{32(20-x)}{10}=20\) より \(x=\dfrac{55}{4}\)（適する）',
               r'よって \(x=2\sqrt{10},\ \dfrac{55}{4}\)'])
    o += bk(U, '⑶', ('関数', '台形の面積の半分（＝20cm²）'), B[2][0], m(r'x=2\sqrt{10},\ \dfrac{55}{4}'),
            step(1, '台形の面積と半分', calc([(r'\dfrac{1}{2}\times(2+8)\times8=40,\quad40\div2=20', '')])),
            step(2, 'Q が AD 上（0≦x≦8）', calc([
                (r'\dfrac{1}{2}x^2=20\quad x^2=40\quad x=2\sqrt{10}', 'x＞0。40＝2×2×10'),
                (r'\sqrt{36}\lt\sqrt{40}\lt\sqrt{49}\ \to\ 6\lt2\sqrt{10}\lt7', '0≦x≦8 に入る → ○')]), fig(6.32, 'apq'), 40),
            step(3, 'Q が DC 上 → CB 上', calc([
                (r'8\leqq x\leqq10:\ \triangle APQ=32', '20 にならない → ×'),
                (r'10\leqq x\leqq20:\ \dfrac{32(20-x)}{10}=20', '⑵ と同じ △ABQ'),
                (r'20-x=\dfrac{25}{4}\quad x=\dfrac{55}{4}', '10≦x≦20 に入る → ○')]), fig(13.75, 'apq'), 40),
            step(4, '答案の書き方', an),
            kt=['台形の面積 → 半分は 20', 'Q のいる辺ごとに △APQ を x で表す', '＝20 を解いて，変域に入るものだけ'])
    o.append(wrap(miss(['× x＝±2√10 → ○ 時間なので x＞0', '× 2√10 が 8 以下か確かめない → ○ 6²＝36，7²＝49 ではさむ'])))
    return o


def blocks():
    return page(T, '本番 大問5（台形と動点）と同じ型', A, a_answers(), B, b_answers(), '大問5 全3問（17点）。時間のめやす 15分')
