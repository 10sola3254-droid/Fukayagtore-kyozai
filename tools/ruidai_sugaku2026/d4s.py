# -*- coding: utf-8 -*-
"""2026 学校選択 大問4（学力検査 大問4 の⑴⑵ ＋ ⑶ n番目のとりうる値）"""
from figs import *   # noqa
import d4
from d4 import BOXB, BQ1, BQ2
from p_dai345 import cells, qfig, qhow   # noqa

U = '大問4'
T = '2026 数学（学校選択）類題プリント　大問4'

A3 = ('⑶', 'n 番目のとりうる値', [
    ('12個のデータを小さい順に並べると，9番目は28で，第3四分位数は30でした。10番目の値を求めなさい。', 20),
    ('12個の整数のデータを小さい順に並べると，7番目は22で，第3四分位数は26でした。9番目の値としてとりうる値をすべて求めなさい。', 30)])
BQ3 = ('図1の国語（最小値12，第1四分位数20，中央値27，第3四分位数33，最大値45）について，得点を小さい方から順に並べると，6番目の値が26となりました。このとき，小さい方から9番目の得点としてとりうる値をすべて求めなさい。（6点）')


def a3_answers():
    o = [akh('⑶', 'n 番目のとりうる値')]
    o.append(apair(ac('⑶-1', A3[2][0][0], '32', calc([(r'\dfrac{28+(10\text{番目})}{2}=30', '第3四分位数＝9番目と10番目の平均'), (r'28+(10\text{番目})=60', ''), (r'10\text{番目}=32', '')], 'sm')),
                   ac('⑶-2', A3[2][1][0], '22，23，24，25，26', calc([(r'(9\text{番目})+(10\text{番目})=52', '平均が 26'), (r'9\text{番目}\geqq22', '7番目より前にならない'), (r'9\text{番目}\leqq10\text{番目}\ \to\ 2\times(9\text{番目})\leqq52', ''), (r'9\text{番目}\leqq26', '')], 'sm'))))
    return o


def b3_answers():
    o = [wrap(head('データの活用', U + '⑶', '9番目のとりうる値'), mondai(BQ3, fig_box([BOXB[0]], vals=True), 70), answer('28，29，30，31，32，33'),
              kata(['12個：中央値は 6・7番目の平均、第3四分位数は 9・10番目の平均', '「小さい順」だから、うしろの番目ほど同じか大きい']))]
    o.append(wrap(step(1, '7番目を求める', calc([(r'\dfrac{26+(7\text{番目})}{2}=27', '中央値＝27'), (r'7\text{番目}=28', '')])
                       + '<div style="width:150mm;margin:1mm auto 0">%s</div>' % qfig([12, '', '', '', '', 26, 28, '', '?', '', '', 45], box=False, hl=[6, 7, 9, 10]))))
    o.append(wrap(step(2, '9番目と10番目の和', calc([(r'\dfrac{(9\text{番目})+(10\text{番目})}{2}=33', '第3四分位数＝33'), (r'(9\text{番目})+(10\text{番目})=66', '')]))))
    o.append(wrap(step(3, '9番目の範囲をしぼる', calc([(r'9\text{番目}\geqq28', '7番目（28）より前にならない'), (r'2\times(9\text{番目})\leqq66\ \to\ 9\text{番目}\leqq33', '9番目は10番目以下')])
                       + '<p>得点は整数なので　<span class="r">28，29，30，31，32，33</span></p>'),
                  miss(['× 33 をぬかす → ○ 9番目と10番目が両方 33（同点）でもよい', '× 6番目の 26 から数える → ○ 9番目は 7番目（28）以上'])))
    return o


def blocks():
    base = [b.replace(d4.T, T).replace('本番 大問4（データの活用）と同じ型', '本番 大問4 ⑴〜⑶ と同じ型') for b in d4.blocks()]
    # A の問題の最後（⑵ のグループ）のあとに ⑶ を入れる
    out = []
    brk = 0
    for b in base:
        if b == BRK:
            brk += 1
            if brk == 1:
                out.append(kgroup(*A3))
            if brk == 2:
                out += a3_answers()
            if brk == 3:
                out.append(bq('⑶', BQ3, 50))
        out.append(b)
    out += b3_answers()
    return [x.replace('大問4 全2問（10点）。時間のめやす 10分', '大問4 全3問（16点）。時間のめやす 15分') for x in out]
