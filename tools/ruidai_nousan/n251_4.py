# -*- coding: utf-8 -*-
"""農三 2025 第1回 数学 大問4 の類題（AB を直径とする半円、AC の中点 M を通る BD、BM：MD、四角形 ABCD の面積）"""
from nc import *   # noqa

U = '大問4'
T = '農三 2025 第1回 数学 類題プリント　大問4'
S2 = 4 * 2 ** 0.5

A = [
    ('⑴', '直径に対する円周角は90° → 三平方',
     [('AB を直径とする半円の周上に点Cがあり，AB＝10，AC＝6 です。BC の長さを求めなさい。', 16),
      ('AB を直径とする半円の周上に点Cがあり，AB＝8，AC＝4 です。BC の長さを求めなさい。', 16)]),
    ('⑵', 'BM：MD（△AMD ∽ △BMC → AM×MC＝BM×MD）',
     [('右の図で AB＝5，AC＝4，M は AC の中点，直線 BM と半円の交点が D です。BM：MD を求めなさい。', 30, fig_semi(5, 4), 40),
      (r'右の図で \(AB=4\sqrt2\)，AC＝4，M は AC の中点です。BM：MD を求めなさい。', 30, fig_semi(S2, 4), 40)]),
    ('⑶', '四角形 ABCD ＝ △ABC ＋ △ACD（△ACD は高さの比 MD：BM）',
     [('⑵-1 の図で，四角形 ABCD の面積を求めなさい。', 24), ('⑵-2 の図で，四角形 ABCD の面積を求めなさい。', 24)]),
]


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', '∠ACB＝90° → BC²＝AB²−AC²')]
    o.append(apair(ac('⑴-1', Q['⑴-1'], '8', calc([(r'BC=\sqrt{10^2-6^2}=\sqrt{64}=8', '')])),
                   ac('⑴-2', Q['⑴-2'], m(r'4\sqrt3'), calc([(r'BC=\sqrt{8^2-4^2}=\sqrt{48}=4\sqrt3', '')]))))
    o.append(akh('⑵', 'BM は △BCM で三平方。MD は AM×MC＝BM×MD'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], '13：4', calc([(r'BC=3,\ CM=2', ''), (r'BM=\sqrt{2^2+3^2}=\sqrt{13}', ''), (r'2\times2=\sqrt{13}\times MD\quad MD=\dfrac{4}{\sqrt{13}}', ''), (r'\sqrt{13}:\dfrac{4}{\sqrt{13}}=13:4', '両方に √13 をかける')], 'sm'), fig_semi(5, 4, 2), 60),
                   ac('⑵-2', Q['⑵-2'], '5：1', calc([(r'BC=\sqrt{32-16}=4,\ CM=2', ''), (r'BM=\sqrt{4+16}=2\sqrt5', ''), (r'4=2\sqrt5\times MD\quad MD=\dfrac{2}{\sqrt5}', ''), (r'2\sqrt5:\dfrac{2}{\sqrt5}=10:2=5:1', '')], 'sm'), fig_semi(S2, 4, 2), 60)))
    o.append(akh('⑶', '△ACD と △ACB は底辺 AC が共通 → 面積の比 ＝ MD：MB'))
    o.append(apair(ac('⑶-1', Q['⑶-1'], m(r'\dfrac{102}{13}'), calc([(r'\triangle ABC=\dfrac{1}{2}\times4\times3=6', ''), (r'\triangle ACD=6\times\dfrac{4}{13}=\dfrac{24}{13}', ''), (r'6+\dfrac{24}{13}=\dfrac{102}{13}', '')], 'sm')),
                   ac('⑶-2', Q['⑶-2'], m(r'\dfrac{48}{5}'), calc([(r'\triangle ABC=\dfrac{1}{2}\times4\times4=8', ''), (r'\triangle ACD=8\times\dfrac{1}{5}=\dfrac{8}{5}', ''), (r'8+\dfrac{8}{5}=\dfrac{48}{5}', '')], 'sm'))))
    return o


Q0 = '右の図のように，ABを直径とする半円Oの周上に2点C，Dがあり，直線BDは線分ACの中点Mを通る。AB＝9，AC＝6とするとき，次の各問いに答えよ。'
B = [
    (Q0 + '<br><b>⑴</b> 線分BCの長さを求めよ。', 16, fig_semi(9, 6), 50),
    ('線分BMと線分MDの長さの比を最も簡単な整数の比で表せ。', 28),
    ('四角形ABCDの面積を求めよ。', 26),
]


def b_answers():
    o = []
    QQ = 'AB を直径とする半円Oの周上に C，D。直線 BD は AC の中点 M を通る。AB＝9，AC＝6。'

    def blk(no, ttl, ans, *parts, kt=None, q=''):
        return bk(U, no, ttl, QQ + q, ans, *parts, fig=fig_semi(9, 6), fw=46, kt=kt)
    o += blk('⑴', ('円', '直径と三平方'), m(r'3\sqrt5'),
             step(1, '∠ACB＝90°（直径に対する円周角）', calc([(r'BC^2=9^2-6^2=81-36=45', ''), (r'BC=\sqrt{45}=3\sqrt5', '')]), fig_semi(9, 6, 1), 50), q='⑴ BC を求めよ。')
    o += blk('⑵', ('円', '相似と線分の比'), '6：1',
             step(1, 'BM を三平方で', calc([(r'CM=\dfrac{6}{2}=3', ''), (r'BM=\sqrt{3^2+(3\sqrt5)^2}=\sqrt{54}=3\sqrt6', '△BCM は ∠C＝90°')])),
             step(2, '△AMD ∽ △BMC', calc([(r'\angle ADM=\angle BCM=90^\circ', '直径に対する円周角'), (r'\angle AMD=\angle BMC', '対頂角'), (r'AM:BM=MD:MC', ''), (r'3\times3=3\sqrt6\times MD\quad MD=\dfrac{9}{3\sqrt6}=\dfrac{\sqrt6}{2}', '')]), fig_semi(9, 6, 2), 50),
             step(3, '比', calc([(r'3\sqrt6:\dfrac{\sqrt6}{2}=6:1', '両方を √6 でわって2倍')])), q='⑵ BM：MD を求めよ。')
    o += blk('⑶', ('円', '四角形の面積'), m(r'\dfrac{21\sqrt5}{2}'),
             step(1, '△ABC', calc([(r'\dfrac{1}{2}\times6\times3\sqrt5=9\sqrt5', '')])),
             step(2, '△ACD：底辺 AC が共通、高さの比 ＝ MD：MB＝1：6', calc([(r'\triangle ACD=9\sqrt5\times\dfrac{1}{6}=\dfrac{3\sqrt5}{2}', '')]), fig_semi(9, 6, 3), 50),
             step(3, 'たす', calc([(r'9\sqrt5+\dfrac{3\sqrt5}{2}=\dfrac{21\sqrt5}{2}', '')])),
             miss(['× △ACD を AD・CD から求めようとして長くなる → ○ 比を使うと1行']), q='⑶ 四角形 ABCD の面積を求めよ。')
    return o


def blocks():
    return page(T, '本番 大問4 ⑴〜⑶ と同じ型', A, a_answers(), B, b_answers(), '大問4 全3問。時間のめやす 12分')
