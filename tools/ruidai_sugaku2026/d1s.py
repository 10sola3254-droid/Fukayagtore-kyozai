# -*- coding: utf-8 -*-
"""2026 学校選択 大問1 の類題（本番：⑴累乗の乗除 ⑵式の値 ⑶置きかえ ⑷近似値 ⑸2乗と2倍 ⑹変化の割合 ⑺円周角 ⑻確率 ⑼立方体の切断 ⑽ピザ）"""
from figs import *   # noqa
import d1 as G

U = '大問1'
T = '2026 数学（学校選択）類題プリント　大問1'


def fr(a, b):
    return r'\dfrac{%s}{%s}' % (a, b)


def g_ans(no_g):
    """学力検査 大問1 の A の答え（同じ型）を、番号だけ付けかえて使う"""
    out, take = [], False
    for b in G.a_answers():
        if b.startswith('<div class="akh">'):
            take = b.startswith('<div class="akh">%s' % no_g)
        if take:
            out.append(b)
    return out


GA = {a[0]: a for a in G.A}
MAP = {'⑷': '⑾', '⑸': '⑿', '⑻': '⒀', '⑽': '⒃'}

A = [
    ('⑴', '累乗をふくむ乗法・除法', [(r'\(6x^2y\div(-3x)^2\) を計算しなさい。', 22), (r'\(12x^3y^2\div(-2xy)^2\times(-y)\) を計算しなさい。', 24)]),
    ('⑵', '因数分解してから代入する', [(r'\(x=\sqrt3+1,\ y=\sqrt3-1\) のとき，\(x^2-y^2\) の値を求めなさい。', 24), (r'\(x=\sqrt2+3,\ y=\sqrt2-3\) のとき，\(x^2y-xy^2\) の値を求めなさい。', 26)]),
    ('⑶', '同じかたまりを A に置きかえる', [(r'2次方程式 \((x-1)^2-5(x-1)+6=0\) を解きなさい。', 26), (r'2次方程式 \(2(x+3)^2+3(x+3)-2=0\) を解きなさい。', 28)]),
    ('⑷', '近似値の範囲', [(c[0], c[1]) for c in GA['⑾'][2]]),
    ('⑸', '2次方程式の利用（まちがえた計算）', [(c[0], c[1]) for c in GA['⑿'][2]]),
    ('⑹', r'変化の割合から \(a\) を求める（\(a\) から始まる）', [(r'関数 \(y=x^2\) について，\(x\) の値が \(a\) から \(a+2\) まで増加するときの変化の割合が 6 です。\(a\) の値を求めなさい。', 22),
                                                         (r'関数 \(y=2x^2\) について，\(x\) の値が \(a\) から \(a+4\) まで増加するときの変化の割合が \(-4\) です。\(a\) の値を求めなさい。', 22)]),
    ('⑺', '円周角（同じ弧・中心角）を順につなぐ', [('円周上に4点A，B，C，Dがあります。∠BAD＝70°，∠BAC＝30°のとき，∠CBD の大きさ \\(x\\) を求めなさい。', 12, fig_circ4(80, 80, [('BAD', 70), ('BAC', 30)], 'CBD'), 44),
                                         ('円Oの周上に4点A，B，C，Dがあります。∠BAD＝65°，∠BOC＝70°のとき，∠CBD の大きさ \\(x\\) を求めなさい。', 12, fig_circ4(70, 60, [('BAD', 65), ('BOC', 70)], 'CBD'), 44)]),
    ('⑻', '同時に2枚取り出す確率', [(c[0], c[1]) for c in GA['⒀'][2]]),
    ('⑼', '切り口が台形 → 大きい三角すい − 小さい三角すい', [('直角をはさむ2辺が3cmの直角三角形を底面とし，高さが6cmの三角すいを，底面に平行で高さの半分を通る平面で切ります。底面をふくむ方の立体の体積を求めなさい。', 26, fig_frustum(3, 6), 36),
                                                    ('1辺4cmの立方体ABCD−EFGHで，辺AB，BCの中点をM，Nとします。4点M，N，G，Eを通る平面で切ったとき，頂点Bを含む立体の体積を求めなさい。', 26, fig_cube_mn(4), 34)]),
    ('⑽', 'おうぎ形の面積をくらべる', [(c[0], c[1]) for c in GA['⒃'][2]]),
]


def a_answers():
    AQ = {'%s-%d' % (no, i + 1): c[0] for no, _, cells in A for i, c in enumerate(cells)}
    o = [akh('⑴', '累乗をふくむ乗法・除法')]
    o.append(apair(ac('⑴-1', AQ['⑴-1'], m(r'\dfrac{2}{3}y'), calc([(r'(-3x)^2=9x^2', '累乗が先'), (r'\dfrac{6x^2y}{9x^2}=\dfrac{2y}{3}', '6 と 9 を 3 で約分、x² は消える')], 'sm')),
                   ac('⑴-2', AQ['⑴-2'], m('-3xy'), calc([(r'(-2xy)^2=4x^2y^2', '累乗が先'), (r'-\dfrac{12x^3y^2\times y}{4x^2y^2}', '− は1個'), (r'=-3xy', '12÷4、x³÷x²、y³÷y²')], 'sm'))))
    o.append(akh('⑵', '因数分解してから代入する'))
    o.append(apair(ac('⑵-1', AQ['⑵-1'], m(r'4\sqrt3'), calc([(r'x^2-y^2=(x+y)(x-y)', ''), (r'x+y=2\sqrt3,\ x-y=2', '先に計算'), (r'2\sqrt3\times2=4\sqrt3', '')], 'sm')),
                   ac('⑵-2', AQ['⑵-2'], m('-42'), calc([(r'x^2y-xy^2=xy(x-y)', 'xy でくくる'), (r'xy=(\sqrt2)^2-3^2=-7', '和と差の積'), (r'x-y=6', ''), (r'-7\times6=-42', '')], 'sm'))))
    o.append(akh('⑶', '置きかえて解く'))
    o.append(apair(ac('⑶-1', AQ['⑶-1'], m(r'x=3,\ x=4'), calc([(r'x-1=A\ \to\ A^2-5A+6=0', ''), (r'(A-2)(A-3)=0', 'かけて 6、たして −5'), (r'A=2,\,3', ''), (r'x=A+1=3,\ 4', 'もとにもどす')], 'sm')),
                   ac('⑶-2', AQ['⑶-2'], m(r'x=-\dfrac{5}{2},\ x=-5'), calc([(r'x+3=A\ \to\ 2A^2+3A-2=0', ''), (r'A=\dfrac{-3\pm\sqrt{9+16}}{4}=\dfrac{-3\pm5}{4}', '解の公式'), (r'A=\dfrac{1}{2},\ -2', ''), (r'x=\dfrac{1}{2}-\dfrac{3}{1}=\dfrac{1}{2}-\dfrac{6}{2}=-\dfrac{5}{2}', '3 は分母を1にして通分'), (r'x=-2-3=-5', '')], 'sm'))))
    for no in ('⑷', '⑸'):
        o += [b.replace(MAP[no] + '-', no + '-').replace('akh">' + MAP[no], 'akh">' + no) for b in g_ans(MAP[no])]
    o.append(akh('⑹', r'変化の割合 ＝ （比例定数）\(\times(x_1+x_2)\)'))
    o.append(apair(ac('⑹-1', AQ['⑹-1'], m('a=2'), calc([(r'1\times\{a+(a+2)\}=6', ''), (r'2a+2=6\quad a=2', '')], 'sm')),
                   ac('⑹-2', AQ['⑹-2'], m('a=-3'), calc([(r'2\times\{a+(a+4)\}=-4', ''), (r'2(2a+4)=-4', ''), (r'2a+4=-2\quad a=-3', '両辺を 2 でわる')], 'sm'))))
    o.append(akh('⑺', '円周角を順につなぐ'))
    o.append(apair(ac('⑺-1', AQ['⑺-1'], '40°', calc([(r'\angle CAD=70^\circ-30^\circ=40^\circ', '①'), (r'x=\angle CAD=40^\circ', '② 弧CD の円周角どうし')], 'sm'),
                      fig_circ4(80, 80, [('BAD', 70), ('BAC', 30)], 'CBD', [('CAD', '① 40°'), ('CBD', '② 40°')]), 62),
                   ac('⑺-2', AQ['⑺-2'], '30°', calc([(r'\angle BOD=65^\circ\times2=130^\circ', '① 弧BD の中心角'), (r'\angle COD=130^\circ-70^\circ=60^\circ', '②'), (r'x=60^\circ\div2=30^\circ', '③ 弧CD の円周角')], 'sm'),
                      fig_circ4(70, 60, [('BAD', 65), ('BOC', 70)], 'CBD', [('BOD', '① 130°'), ('COD', '② 60°'), ('CBD', '③ 30°')]), 62)))
    o += [b.replace('⒀-', '⑻-').replace('akh">⒀', 'akh">⑻') for b in g_ans('⒀')]
    o.append(akh('⑼', '大きい三角すい − 小さい三角すい'))
    o.append(apair(ac('⑼-1', AQ['⑼-1'], m(r'\dfrac{63}{8}\ \text{cm}^3'), calc([(r'\text{大}=\dfrac{1}{3}\times\dfrac{1}{2}\times3\times3\times6=9', ''), (r'\text{小}=9\times\dfrac{1}{2}\times\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{9}{8}', '相似比 1：2 → 体積比 1：8'), (r'9-\dfrac{9}{8}=\dfrac{72}{8}-\dfrac{9}{8}=\dfrac{63}{8}', '')], 'sm'), fig_frustum(3, 6), 34),
                   ac('⑼-2', AQ['⑼-2'], m(r'\dfrac{56}{3}\ \text{cm}^3'), calc([(r'BP=4,\ FP=8', 'MB：EF＝1：2 → PB：PF＝1：2'), (r'\text{大}=\dfrac{1}{3}\times\dfrac{1}{2}\times4\times4\times8=\dfrac{64}{3}', '三角すい P−EFG'), (r'\text{小}=\dfrac{1}{3}\times\dfrac{1}{2}\times2\times2\times4=\dfrac{8}{3}', 'P−MBN'), (r'\dfrac{64}{3}-\dfrac{8}{3}=\dfrac{56}{3}', '')], 'sm'), fig_cube_mn(4, 2), 34)))
    o += [b.replace('⒃-', '⑽-').replace('akh">⒃', 'akh">⑽') for b in g_ans('⒃')]
    return o


B = [
    (r'\(9x^2y^3\div(-3xy)^2\times(-2x)\) を計算しなさい。（4点）', 14, '', 0),
    (r'\(x=\sqrt3+2,\ y=\sqrt3-2\) のとき，\(x^2y-y^3\) の値を求めなさい。（4点）', 18, '', 0),
    (r'2次方程式 \(2(x-1)^2-3(x-1)-2=0\) を解きなさい。（4点）', 18, '', 0),
    ('ある数 \\(a\\) の小数第2位を四捨五入したところ，5.7 になりました。\\(a\\) のとりうる値の範囲として最も適切なものを，次のア〜エの中から一つ選び，その記号を書きなさい。（4点）<br>'
     'ア \\(5.65\\leqq a\\leqq5.75\\)　イ \\(5.65\\lt a\\leqq5.75\\)　ウ \\(5.65\\leqq a\\lt5.75\\)　エ \\(5.65\\lt a\\lt5.75\\)', 6, '', 0),
    ('ある自然数 \\(n\\) を，2乗しなければならないところを間違えて3倍したため，計算の結果は本来の結果より 108 だけ小さくなりました。このとき，ある自然数 \\(n\\) を求めなさい。（4点）', 18, '', 0),
    (r'関数 \(y=\dfrac{1}{2}x^2\) について，\(x\) の値が \(a\) から \(a+3\) まで増加するときの変化の割合が 4 となりました。このとき，\(a\) の値を求めなさい。（5点）', 16, '', 0),
    ('右の図のように，円Oの周上に4点A，B，C，Dがあります。∠BAD＝68°，∠BOC＝72°のとき，∠CBD の大きさ \\(x\\) を求めなさい。（5点）', 14, fig_circ4(72, 64, [('BAD', 68), ('BOC', 72)], 'CBD'), 58),
    ('ハート（♥）3枚，ダイヤ（♦）2枚，クラブ（♣）2枚の合計7枚のカードがあります。この7枚のカードを箱に入れて，そこから同時に2枚を取り出すとき，2枚が異なるマークのカードである確率を求めなさい。ただし，どのカードの取り出し方も同様に確からしいものとします。（5点）', 24, '', 0),
    ('右の図のような，1辺の長さが8cmの立方体ABCD−EFGHがあり，辺AB，BC上にそれぞれ中点M，Nをとります。4点M，N，G，Eを通る平面でこの立方体を切ったとき，頂点Bを含む立体の体積を求めなさい。（5点）', 22, fig_cube_mn(8), 44),
    ('アは半径 \\(r\\) cmの円，イは半径 \\(\\dfrac{5}{3}r\\) cm・中心角144°のおうぎ形，ウは半径 \\(\\dfrac{3}{2}r\\) cm・中心角180°のおうぎ形です。ア〜ウの面積の大小関係を，途中の説明も書きながら，不等号を使って表しなさい。また，面積が最も大きいものをア〜ウの中から一つ選び，その記号を書きなさい。（5点）', 34, '', 0),
]
NO = ['⑴', '⑵', '⑶', '⑷', '⑸', '⑹', '⑺', '⑻', '⑼', '⑽']


def b_answers():
    o = []

    def blk(no, ttl, ans, *parts):
        first = [p for p in parts if 'class="step"' not in p[:40]]
        steps = [p for p in parts if 'class="step"' in p[:40]]
        q, _, fig, fw = B[NO.index(no)]
        return wrap(head(ttl[0], U + no, ttl[1]), mondai(q, fig, fw) if fig else mondai(q), answer(ans), *first) + ''.join(wrap(x) for x in steps)
    o.append(blk('⑴', ('式の計算', '累乗をふくむ乗法・除法'), m('-2xy'), junban(['累乗 \\((-3xy)^2\\) を先に', '答えの符号を決める', '÷ のうしろを分母へ入れて約分']),
                 step(1, '累乗 → 符号 → 約分', calc([(r'(-3xy)^2=(-3xy)\times(-3xy)=9x^2y^2', '2回かける'), (r'-\ \text{は}\ (-2x)\ \text{の1個}\to -', ''), (r'-\dfrac{9x^2y^3\times2x}{9x^2y^2}', ''), (r'=-2xy', '9÷9、x³÷x²、y³÷y²')]))))
    o.append(blk('⑵', ('式の値', '因数分解してから代入'), m(r'24-16\sqrt3'), junban([r'\(y\) でくくる', r'\(x^2-y^2=(x+y)(x-y)\)', r'\(x+y,\ x-y\) を先に計算して代入']),
                 step(1, '因数分解する', calc([(r'x^2y-y^3=y(x^2-y^2)=y(x+y)(x-y)', '')])),
                 step(2, '先に x＋y、x−y を出して代入', calc([(r'x+y=2\sqrt3,\quad x-y=4', ''), (r'(\sqrt3-2)\times2\sqrt3\times4', ''), (r'=8\sqrt3(\sqrt3-2)', r'\(2\sqrt3\times4=8\sqrt3\)'), (r'=8\times3-16\sqrt3=24-16\sqrt3', '分配法則')]))))
    o.append(blk('⑶', ('2次方程式', '置きかえて解く'), m(r'x=3,\ x=\dfrac{1}{2}'), junban([r'\(x-1=A\) と置きかえる', '解の公式で A を出す', r'\(x=A+1\) にもどす（分数は分母を1にして通分）']),
                 step(1, '置きかえて解の公式', calc([(r'2A^2-3A-2=0', ''), (r'A=\dfrac{3\pm\sqrt{9+16}}{4}=\dfrac{3\pm5}{4}', ''), (r'A=2,\ A=-\dfrac{1}{2}', '')])),
                 step(2, 'x にもどす', calc([(r'x=2+1=3', ''), (r'x=-\dfrac{1}{2}+\dfrac{1}{1}=-\dfrac{1}{2}+\dfrac{2}{2}=\dfrac{1}{2}', '1 は分母を1にして通分')]))))
    o.append(blk('⑷', ('近似値', '四捨五入して 5.7'), 'ウ', step(1, '両はしを四捨五入してみる', '<p>5.65 → 5.7（ふくむ ≦）<br>5.75 → 5.8（ふくまない ＜）</p>', fig_numline('5.65', '5.75', '5.7'), 66)))
    o.append(blk('⑸', ('2次方程式の利用', '2乗と3倍のまちがい'), m('n=12'), step(1, '式をつくって組さがし', calc([(r'n^2-3n=108', ''), (r'n^2-3n-108=0', '')]) + kumi(108, 3, 12) + calc([(r'(n-12)(n+9)=0\quad n=12', '自然数だけ')]))))
    o.append(blk('⑹', (r'関数 \(y=ax^2\)', 'a から a＋3 までの変化の割合'), m(r'a=\dfrac{5}{2}'), koushiki(*HENKA),
                 step(1, '公式に入れて解く', calc([(r'\dfrac{1}{2}\times\{a+(a+3)\}=4', ''), (r'2a+3=8', '両辺に 2 をかける'), (r'2a=5\quad a=\dfrac{5}{2}', '')]))))
    o.append(blk('⑺', ('円', '円周角と中心角'), '32°', ENSHU,
                 step(1, '求めた順に ①②③', calc([(r'\angle BOD=68^\circ\times2=136^\circ', '① 弧BD の中心角'), (r'\angle COD=136^\circ-72^\circ=64^\circ', '②'), (r'x=64^\circ\div2=32^\circ', '③ 弧CD の円周角')]),
                      fig_circ4(72, 64, [('BAD', 68), ('BOC', 72)], 'CBD', [('BOD', '① 136°'), ('COD', '② 64°'), ('CBD', '③ 32°')]), 70)))
    cards = ['H1', 'H2', 'H3', 'D1', 'D2', 'C1', 'C2']
    t, s_, d_ = tree(cards)
    o.append(blk('⑻', ('確率', '2枚を同時に取り出す'), m(fr(16, 21)),
                 step(1, '名前をつけて樹形図（○＝ちがうマーク）', '<p style="font-size:13pt">%s</p>' % cards_line(cards) + t),
                 step(2, '数える', calc([(r'\text{全部}=6+5+4+3+2+1=21', ''), (r'\text{○}=%d\quad\to\ \dfrac{16}{21}' % d_, '×は ♥どうし3、♦どうし1、♣どうし1')]))))
    o.append(blk('⑼', ('空間図形', '立方体の切断と体積'), m(r'\dfrac{448}{3}\ \text{cm}^3'), kata(['EM、GN、FB をのばして 1 点 P で交わらせる', '大きい三角すい P−EFG − 小さい三角すい P−MBN']),
                 step(1, 'のばして P をつくる', calc([(r'MB:EF=4:8=1:2', ''), (r'PB:PF=1:2\ \to\ PB=8,\ PF=16', '')]), fig_cube_mn(8, 1), 54),
                 step(2, '大 − 小', calc([(r'\text{大}=\dfrac{1}{3}\times\dfrac{1}{2}\times8\times8\times16=\dfrac{512}{3}', ''), (r'\text{小}=\dfrac{1}{3}\times\dfrac{1}{2}\times4\times4\times8=\dfrac{64}{3}', ''), (r'\dfrac{512}{3}-\dfrac{64}{3}=\dfrac{448}{3}', '')]), fig_cube_mn(8, 2), 54)))
    o.append(blk('⑽', ('おうぎ形', '面積をくらべる'), 'ア＜イ＜ウ　最も大きいもの：ウ',
                 step(1, '3つとも「□πr²」にする', calc([(r'ア=\pi r^2', ''), (r'イ=\pi\times\left(\dfrac{5}{3}r\right)^2\times\dfrac{144}{360}=\dfrac{25}{9}\pi r^2\times\dfrac{2}{5}=\dfrac{10}{9}\pi r^2', '144/360＝2/5'), (r'ウ=\pi\times\left(\dfrac{3}{2}r\right)^2\times\dfrac{180}{360}=\dfrac{9}{4}\pi r^2\times\dfrac{1}{2}=\dfrac{9}{8}\pi r^2', '')])),
                 step(2, '□ をくらべる（分母を 72 にそろえる）', calc([(r'ア=\dfrac{72}{72},\ イ=\dfrac{80}{72},\ ウ=\dfrac{81}{72}', '1 は分母を1にしてから通分'), (r'ア<イ<ウ', '')]))))
    return o


def blocks():
    o = [wrap(title(T, '本番 大問1 ⑴〜⑽ と同じ型')), sec('a', 'A　型の確認', '1つの型につき2問。解けたら次のページで答え合わせ')]
    for no, name, cells in A:
        o.append(kgroup(no, name, cells))
    o += [BRK, wrap(sec('ans', 'A の答えと解説', '○△×に印をつけよう'))]
    o += a_answers()
    o += [BRK, wrap(sec('b', 'B　本番と同じ形の類題', '大問1 全10問（45点）。時間のめやす 20分'))]
    for i, (q, h, fig, fw) in enumerate(B):
        o.append(bq(NO[i], q, h, fig, fw or 55))
    o += [BRK, wrap(sec('ans', 'B の答えと解説'))]
    o += b_answers()
    return o
