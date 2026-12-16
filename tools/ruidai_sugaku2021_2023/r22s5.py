# -*- coding: utf-8 -*-
"""2022 学校選択 大問5 の類題（本番：球を切った立体 V。⑴ 体積　⑵ 四角錐 A−OBDC の体積　⑶ 五面体の体積）"""
from common import *   # noqa
from figs23 import ns  # noqa
import s22 as S

U = '大問5'
T = '2022 数学（学校選択）類題プリント　大問5'


def L_(p, s, dx, dy, col='#000', size=14):
    return text((p[0] + dx, p[1] + dy), s, size, col, 'middle', 'bold')


def topv(stage=0):
    """真上から見た底面：おうぎ形 OBC（B 上、C 右）、∠BOD＝30°（∠DOC＝60°）"""
    O, R = (40, 175), 140
    B, C = (O[0], O[1] - R), (O[0] + R, O[1])
    D = cp(O[0], O[1], R, 60)
    s = '<path d="M%.1f %.1f L%.1f %.1f A%d %d 0 0 1 %.1f %.1f Z" fill="#bbdefb" fill-opacity="0.35" stroke="#000" stroke-width="1.6"/>' % (*O, *B, R, R, *C)
    s += poly([O, B, D, C], '#fff59d', '#000', 1.8, 0.8) + line(O, D, '#555', 1.4)
    if stage >= 1:
        H1, H2 = (O[0], D[1]), (D[0], O[1])
        s += line(D, H1, RED, 1.6, '4,3') + line(D, H2, BLU, 1.6, '4,3') + rightmark(H1, O, D, 8, RED) + rightmark(H2, O, D, 8, BLU)
        s += sfrac((cen(D, H1)[0], cen(D, H1)[1] - 16), 'r', '2', 12, RED) + sfrac((D[0] + 24, cen(D, H2)[1]), '√3', '2', 12, BLU, post='r')
    s += angmark(O, B, D, 40, GRN, 1.4, label='30°', lsize=12, lcolor=GRN, ldist=54)
    s += dim(O, C, 'r', 16, '#333', 13, away=B)
    s += L_(O, 'O', -10, 10) + L_(B, 'B', -10, 0) + L_(C, 'C', 4, 16) + L_(D, 'D', 8, -8)
    return ns(svg(230, 205, s))


def front45():
    """OA の方向から見た △OCE（∠COE＝45°）"""
    k = 130
    O = (40, 20)
    C = (O[0], O[1] + k)
    E = cp(O[0], O[1], k, -45)
    s = poly([O, C, E], '#ffe0b2', '#000', 1.6, 0.6)
    Hh = (O[0], E[1])
    s += line(E, Hh, RED, 1.6, '4,3') + rightmark(Hh, O, E, 7, RED)
    s += angmark(O, C, E, 30, GRN, 1.3, label='45°', lsize=11, lcolor=GRN, ldist=44)
    s += dim(O, C, 'r', 14, BLU, 12, side=1, away=E) + sfrac((cen(E, Hh)[0], cen(E, Hh)[1] - 16), '√2', '2', 12, RED, post='r')
    s += L_(O, 'O', -6, -8) + L_(C, 'C', -10, 8) + L_(E, 'E', 10, 4)
    return ns(svg(170, 175, s))


SET = ('下の図1は中心O，半径 r cm の球を，Oを通る平面で切った半球で，切り口の円の円周上に∠AOB＝90°となるように2点A，Bをとります。また，∠AOC＝∠BOC＝90°となる半球の表面上の点をCとし，'
       '半球を点A，O，Cを通る平面と点B，O，Cを通る平面の2つの平面で切ります。図2は，できた立体のうち点A，B，Cを含むもので，この立体をVとします。')

A = [
    ('⑴', '球の体積・表面積', [
        ('半径3cmの球の体積と表面積を求めなさい。', 18),
        ('半径4cmの半球の表面積を求めなさい。ただし，切り口の円の面積もふくめます。', 18)]),
    ('⑵', '30°・45° の直角三角形で高さ → 錐の体積', [
        ('OA＝OB＝6cm，∠AOB＝30° の △OAB の面積を求めなさい。', 22),
        ('3辺の長さが 1：2：√3 になる直角三角形で，斜辺が 8cm のとき，残りの2辺の長さを求めなさい。', 18)]),
    ('⑶', '錐を底面に平行に切る → 体積比は相似比の3乗', [
        ('三角錐を，高さの半分のところで底面に平行な平面で切ります。上の小さい三角錐の体積は，もとの三角錐の体積の何倍ですか。また，下の立体（三角錐台）は何倍ですか。', 20),
        ('底面が直角をはさむ2辺 4cm と 5cm の直角三角形で，高さが 6cm の三角錐の体積を求めなさい。', 16)]),
]


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', r'体積 \(\dfrac{4}{3}\pi r^3\)，表面積 \(4\pi r^2\)')]
    o.append(apair(ac('⑴-1', Q['⑴-1'], '体積 36π cm³，表面積 36π cm²', calc([(r'\dfrac{4}{3}\pi\times27=36\pi', ''), (r'4\pi\times9=36\pi', '')], 'sm')),
                   ac('⑴-2', Q['⑴-2'], '48π cm²', calc([(r'4\pi\times16\times\dfrac{1}{2}=32\pi', '球面の半分'), (r'\pi\times16=16\pi', '切り口の円'), (r'32\pi+16\pi=48\pi', '')], 'sm'))))
    o.append(akh('⑵', '30° → 1：2：√3（高さは斜辺の半分）'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], '9 cm²', calc([(r'\text{高さ}=6\times\dfrac{1}{2}=3', 'B から OA へ垂線（30° の向かいの辺）'), (r'\dfrac{1}{2}\times6\times3=9', '')], 'sm')),
                   ac('⑵-2', Q['⑵-2'], r'4 cm と \(4\sqrt3\) cm', calc([(r'8\times\dfrac{1}{2}=4', '斜辺の半分'), (r'4\times\sqrt3=4\sqrt3', '')], 'sm'))))
    o.append(akh('⑶', r'相似比 \(a:b\) → 体積比 \(a^3:b^3\)。錐は ×\(\dfrac{1}{3}\)'))
    o.append(apair(ac('⑶-1', Q['⑶-1'], r'上 \(\dfrac{1}{8}\) 倍，下 \(\dfrac{7}{8}\) 倍', calc([(r'1^3:2^3=1:8', '相似比 1：2'), (r'1-\dfrac{1}{8}=\dfrac{7}{8}', '')], 'sm')),
                   ac('⑶-2', Q['⑶-2'], '20 cm³', calc([(r'\dfrac{1}{3}\times\left(\dfrac{1}{2}\times4\times5\right)\times6=20', '')], 'sm'))))
    return o


B = [
    (SET + '<br>立体Vの表面積を求めなさい。（4点）', 20, S.qsphere(0), 56),
    ('図2において，おうぎ形OBCの \\(\\overset{\\frown}{BC}\\) 上に，∠BOD＝30° となる点Dをとります。このとき，5つの点A，B，C，D，Oを頂点とする四角錐の体積を，途中の説明も書いて求めなさい。（7点）', 50, S.qsphere(1), 56),
    ('図2において，おうぎ形OBCの \\(\\overset{\\frown}{BC}\\) 上に∠COE＝45°となる点Eをとり，点Eと線分OAを通る平面で立体Vを切ります。点Cを含む立体について，おうぎ形OACの \\(\\overset{\\frown}{AC}\\) を1：2に分ける点をF，おうぎ形OAEの \\(\\overset{\\frown}{AE}\\) を1：2に分ける点をGとするとき，6つの点A，C，E，F，G，Oを頂点とする五面体の体積を求めなさい。（6点）', 60),
]


def b_answers():
    o = []
    o += bk(U, '⑴', ('空間図形', '立体 V の表面積：球面＋3つの切り口'), B[0][0], r'\(\dfrac{5}{4}\pi r^2\) cm²',
            step(1, '球面の部分は球の何分の1か', '<p>半球（\\(\\dfrac{1}{2}\\)）を 90° で切ったので、球の \\(\\dfrac{1}{2}\\times\\dfrac{90}{360}=\\dfrac{1}{8}\\)。</p>' + calc([(r'4\pi r^2\times\dfrac{1}{8}=\dfrac{\pi r^2}{2}', '球の表面積 4πr²')])),
            step(2, '平らな切り口は3つ', '<p>OAB，OAC，OBC の3つで、どれも中心角 90° のおうぎ形（円の \\(\\dfrac{1}{4}\\)）。</p>' + calc([(r'\pi r^2\times\dfrac{1}{4}\times3=\dfrac{3}{4}\pi r^2', '')])),
            step(3, 'たす', calc([(r'\dfrac{2}{4}\pi r^2+\dfrac{3}{4}\pi r^2=\dfrac{5}{4}\pi r^2', '分母を 4 にそろえる')])),
            fig=S.qsphere(0), fw=46, kt=['曲面＝球の表面積 × 何分の1', '平らな面を数えもらさない（ここでは3つ）'])
    o.append(wrap(miss(['× 曲面だけで終わる → ○ 平らな切り口 3 つもたす', '× 切り口を 2 つにする → ○ OAB（底）、OAC、OBC の 3 つ'])))
    an = toan(['OA⊥OB，OA⊥OC より OA は平面 OBC に垂直なので，四角錐の底面は四角形 OBDC，高さは OA＝r',
               r'D から OB にひいた垂線の長さは \(\dfrac{r}{2}\)，OC にひいた垂線の長さは \(\dfrac{\sqrt3}{2}r\)（30°・60°・90° の直角三角形）',
               r'四角形 OBDC＝△OBD＋△ODC＝\(\dfrac{1}{2}\times r\times\dfrac{r}{2}+\dfrac{1}{2}\times r\times\dfrac{\sqrt3}{2}r=\dfrac{1+\sqrt3}{4}r^2\)',
               r'体積は \(\dfrac{1}{3}\times\dfrac{1+\sqrt3}{4}r^2\times r=\dfrac{1+\sqrt3}{12}r^3\)（cm³）'], '7')
    o += bk(U, '⑵', ('空間図形', '四角錐 A−OBDC：底面は真上から見た図で'), B[1][0], r'\(\dfrac{1+\sqrt3}{12}r^3\) cm³',
            step(1, '底面と高さ', '<p>OA は OB とも OC とも垂直 → OA は底面 OBC に垂直。四角錐の<b>底面は OBDC、高さは OA＝r</b>。</p>'),
            step(2, '底面を2つの三角形に分ける', '<p>OD を結んで △OBD と △ODC。D からそれぞれの辺に垂線をひくと 30°・60°・90° の直角三角形（1：2：√3）。</p>'
                 + calc([(r'\triangle OBD=\dfrac{1}{2}\times r\times\dfrac{r}{2}=\dfrac{r^2}{4}', 'OB に対する高さ（赤）は斜辺 r の半分'),
                         (r'\triangle ODC=\dfrac{1}{2}\times r\times\dfrac{\sqrt3}{2}r=\dfrac{\sqrt3}{4}r^2', 'OC に対する高さ（青）'),
                         (r'OBDC=\dfrac{1+\sqrt3}{4}r^2', 'たす')]), topv(1), 58),
            step(3, '体積', calc([(r'\dfrac{1}{3}\times\dfrac{1+\sqrt3}{4}r^2\times r=\dfrac{1+\sqrt3}{12}r^3', '錐は ×1/3')]) + an),
            fig=S.qsphere(1), fw=46, kt=['高さは底面に垂直な辺（OA）', '底面は真上から見た平面図にして三角形に分ける', '30° → 1：2：√3 で高さを出す'])
    o.append(wrap(miss(['× △OBD と △ODC を同じ面積にする → ○ 30° と 60° で高さがちがう', r'× \(\dfrac{1}{3}\) をかけ忘れる → ○ 錐の体積'])))
    o += bk(U, '⑶', ('空間図形', '五面体＝三角錐台＋三角錐'), B[2][0], r'\(\dfrac{3\sqrt6+\sqrt2}{48}r^3\) cm³',
            step(1, '平面 OAC の図で長さを出す', '<p>弧 AC を 1：2 → ∠AOF＝30°（G も同じ）。F，G から OA に垂線をひくと、足 H は同じ点。△OHF は 1：2：√3。CF をのばして OA の延長との交点を X とする。</p>'
                 + calc([(r'HF=\dfrac{r}{2},\quad OH=\dfrac{\sqrt3}{2}r', 'OF＝r が斜辺'), (r'OX=\sqrt3\,r', 'HF は OC の半分 → H は OX の中点'), (r'AH=r-\dfrac{\sqrt3}{2}r=\dfrac{2-\sqrt3}{2}r', '')]), S.side53(), 66),
            step(2, '底面 △OCE と △HFG の面積', calc([(r'\triangle OCE=\dfrac{1}{2}\times r\times\dfrac{\sqrt2}{2}r=\dfrac{\sqrt2}{4}r^2', 'E から OC への高さ（45° の直角二等辺三角形）'),
                                                (r'\triangle HFG=\dfrac{\sqrt2}{4}r^2\times\left(\dfrac{1}{2}\right)^2=\dfrac{\sqrt2}{16}r^2', '相似比 1：2 → 面積比 1：4')]), front45(), 44),
            step(3, '下の三角錐台 OCE−HFG', calc([(r'X\!-\!OCE=\dfrac{1}{3}\times\dfrac{\sqrt2}{4}r^2\times\sqrt3\,r=\dfrac{\sqrt6}{12}r^3', '高さ OX'),
                                              (r'\dfrac{\sqrt6}{12}r^3\times\left(1-\dfrac{1}{8}\right)=\dfrac{7\sqrt6}{96}r^3', 'X−HFG は 1/8 → 残り 7/8')])),
            step(4, '上の三角錐 A−HFG とあわせる', calc([(r'\dfrac{1}{3}\times\dfrac{\sqrt2}{16}r^2\times\dfrac{2-\sqrt3}{2}r=\dfrac{2\sqrt2-\sqrt6}{96}r^3', '√2×√3＝√6'),
                                                 (r'\dfrac{7\sqrt6+2\sqrt2-\sqrt6}{96}r^3=\dfrac{6\sqrt6+2\sqrt2}{96}r^3', ''), (r'=\dfrac{3\sqrt6+\sqrt2}{48}r^3', '2 で約分')])),
            kt=['弧を 1：2 → 90° を 3 等分して 30°', '大きい錐から小さい錐をひく（体積比は 3 乗）', '残りの上の錐をたす'])
    o.append(wrap(miss([r'× X−HFG を \(\dfrac{1}{2}\) 倍 → ○ 体積比は相似比の 3 乗（\(\dfrac{1}{8}\)）', '× △OCE の高さを r/2 にする → ○ 45° なので √2/2 r'])))
    return o


def blocks():
    return page(T, '本番 大問5（球を切った立体）と同じ型', A, a_answers(), B, b_answers(), '大問5 全3問（17点）。時間のめやす 15分')
