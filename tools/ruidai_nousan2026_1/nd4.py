# -*- coding: utf-8 -*-
"""農三 2026 第1回 数学 大問4 の類題（本番：∠A＝90°の直角三角形、斜辺上に中心をもつ半円が2辺に接する）"""
from nc import *   # noqa

U = '大問4'
T = '農三 2026 第1回 数学 類題プリント　大問4'

A = [
    ('⑴', '三平方の定理（斜辺と1辺から残りの辺）',
     [('∠A＝90°の直角三角形ABCで，AB＝6，BC＝10 のとき，辺ACの長さを求めなさい。', 16),
      ('∠A＝90°の直角三角形ABCで，AB＝5，BC＝13 のとき，辺ACの長さを求めなさい。', 16)]),
    ('⑵', '斜辺上に中心がある半円の半径（面積を2つに分ける）',
     [('∠A＝90°，AB＝3，AC＝6 の直角三角形ABCの斜辺BC上に中心Oがあり，半円Oが辺AB，ACに接しています。AB との接点をDとするとき，ODの長さを求めなさい。', 30, fig_hc(3, 6, 0, '3', '6'), 44),
      ('∠A＝90°，AB＝12，AC＝4 の直角三角形ABCの斜辺BC上に中心Oがあり，半円Oが辺AB，ACに接しています。AB との接点をDとするとき，ODの長さを求めなさい。', 30, fig_hc(12, 4, 0, '12', '4'), 44)]),
    ('⑶', 'かげの部分 ＝ 正方形 − おうぎ形（中心角90°）',
     [('⑵-1 の図（半径 OD＝2）で，辺AB，辺ACと半円Oで囲まれたかげの部分の面積を求めなさい。', 24, fig_hc(3, 6, 0), 40),
      (r'半径 \(OD=\dfrac{12}{5}\) のとき，同じようにかげの部分の面積を求めなさい。', 24)]),
]


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', r'斜辺² ＝ ほかの2辺の2乗の和 → \(AC=\sqrt{BC^2-AB^2}\)')]
    o.append(apair(ac('⑴-1', Q['⑴-1'], m('8'), calc([(r'AC^2=10^2-6^2=100-36=64', ''), (r'AC=8', 'AC＞0')])),
                   ac('⑴-2', Q['⑴-2'], m('12'), calc([(r'AC^2=13^2-5^2=169-25=144', ''), (r'AC=12', '')]))))
    o.append(akh('⑵', '△ABC ＝ △ABO ＋ △ACO（どちらも高さは半径 r）'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], m('2'), calc([(r'\dfrac{1}{2}\times3\times6=\dfrac{1}{2}\times3\times r+\dfrac{1}{2}\times6\times r', ''), (r'18=3r+6r', '両辺を2倍'), (r'9r=18\quad r=2', '')], 'sm'), fig_hc(3, 6, 2, '3', '6'), 60),
                   ac('⑵-2', Q['⑵-2'], m('3'), calc([(r'\dfrac{1}{2}\times12\times4=\dfrac{1}{2}\times12\times r+\dfrac{1}{2}\times4\times r', ''), (r'48=12r+4r', ''), (r'16r=48\quad r=3', '')], 'sm'), fig_hc(12, 4, 2, '12', '4'), 60)))
    o.append(akh('⑶', r'ADOE は1辺 r の正方形 → かげ ＝ \(r^2-\pi r^2\times\dfrac{90}{360}\)'))
    o.append(apair(ac('⑶-1', Q['⑶-1'], m(r'4-\pi'), calc([(r'2^2=4', '正方形 ADOE'), (r'\pi\times2^2\times\dfrac{1}{4}=\pi', 'おうぎ形'), (r'4-\pi', '')], 'sm'), fig_hc(3, 6, 3), 36),
                   ac('⑶-2', Q['⑶-2'], m(r'\dfrac{144}{25}\left(1-\dfrac{1}{4}\pi\right)'), calc([(r'\left(\dfrac{12}{5}\right)^2=\dfrac{144}{25}', ''), (r'\dfrac{144}{25}-\dfrac{144}{25}\times\dfrac{1}{4}\pi', ''), (r'=\dfrac{144}{25}\left(1-\dfrac{1}{4}\pi\right)', '共通因数でくくる')], 'sm'))))
    return o


Q0 = '右の図のように，∠A＝90°の直角三角形ABCがあり，斜辺BC上に中心をもつ半円Oは他の2辺とそれぞれ接している。半円Oと辺ABとの接点をD，AB＝8，BC＝10のとき，次の各問いに答えよ。'
B = [
    (Q0 + '<br><b>⑴</b> 辺ACの長さを求めよ。', 16, fig_hc(8, 6, 0), 56),
    ('線分ODの長さを求めよ。', 26),
    (r'辺AB，辺ACと半円Oで囲まれた影のついた部分の面積を求めよ。（答えは \(\dfrac{\fbox{\phantom{0}}}{\fbox{\phantom{0}}}\left(\fbox{\phantom{0}}-\dfrac{\fbox{\phantom{0}}}{\fbox{\phantom{0}}}\pi\right)\) の形で）', 30),
]


def b_answers():
    o = []
    QQ = '∠A＝90°の直角三角形ABC，AB＝8，BC＝10。斜辺BC上に中心をもつ半円Oが辺AB（接点D），辺ACに接する。'

    def blk(no, ttl, ans, *parts, kt=None, q=''):
        return bk(U, no, ttl, QQ + q, ans, *parts, fig=fig_hc(8, 6, 0, '8', '', '10'), fw=46, kt=kt)
    o += blk('⑴', ('三平方の定理', '直角三角形の残りの辺'), m('6'),
             step(1, '斜辺は BC（直角の向かい側）', calc([(r'AB^2+AC^2=BC^2', ''), (r'AC^2=10^2-8^2=100-64=36', ''), (r'AC=6', 'AC＞0')])),
             q='⑴ 辺ACの長さを求めよ。')
    o += blk('⑵', ('平面図形', '接する半円の半径'), m(r'\dfrac{24}{7}'),
             step(1, '接点と中心を結ぶと、辺に垂直', '<p>OD⊥AB，OE⊥AC（E は AC との接点）。OD＝OE＝r（半径）。</p>', fig_hc(8, 6, 1, '8', '6'), 52),
             step(2, '△ABC を △ABO と △ACO に分ける', calc([(r'\triangle ABC=\dfrac{1}{2}\times8\times6=24', ''), (r'\triangle ABO+\triangle ACO', '高さはどちらも r'), (r'=\dfrac{1}{2}\times8\times r+\dfrac{1}{2}\times6\times r=7r', ''),
                                                          (r'7r=24\quad r=\dfrac{24}{7}', '')]), fig_hc(8, 6, 2, '8', '6'), 52),
             '<div class="step"><div class="sh"><span class="sn">べつの解き方</span>相似（△DBO ∽ △ABC）</div><div class="sb">' +
             calc([(r'BD:BA=OD:CA', 'OD∥CA'), (r'(8-r):8=r:6', ''), (r'6(8-r)=8r\quad 48=14r\quad r=\dfrac{24}{7}', '')]) + '</div></div>',
             q='⑵ 線分ODの長さを求めよ。')
    o += blk('⑶', ('平面図形', 'かげの部分の面積'), m(r'\dfrac{576}{49}\left(1-\dfrac{1}{4}\pi\right)'),
             step(1, 'ADOE は1辺 r の正方形', '<p>∠A＝∠ADO＝∠AEO＝90°、OD＝OE → 四角形 ADOE は正方形。かげ ＝ 正方形 − 中心角90°のおうぎ形。</p>', fig_hc(8, 6, 3), 50),
             step(2, '計算', calc([(r'r^2=\left(\dfrac{24}{7}\right)^2=\dfrac{576}{49}', ''), (r'\text{おうぎ形}=\pi r^2\times\dfrac{90}{360}=\dfrac{576}{49}\times\dfrac{1}{4}\pi', ''),
                                  (r'\dfrac{576}{49}-\dfrac{576}{49}\times\dfrac{1}{4}\pi=\dfrac{576}{49}\left(1-\dfrac{1}{4}\pi\right)', '共通因数でくくる')])),
             miss([r'× 半円全体（中心角180°）をひく → ○ 正方形の中にあるのは中心角 90° のおうぎ形だけ']),
             q='⑶ 辺AB，辺ACと半円Oで囲まれた影のついた部分の面積を求めよ。')
    return o


def blocks():
    return page(T, '本番 大問4 ⑴〜⑶ と同じ型', A, a_answers(), B, b_answers(), '大問4 全3問。時間のめやす 12分')
