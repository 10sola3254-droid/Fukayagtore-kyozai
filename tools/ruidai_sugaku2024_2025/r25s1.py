# -*- coding: utf-8 -*-
"""2025 学校選択 大問1 の類題（本番 ⑴〜⑽。⑷⑸⑽ は学力検査 ⑾⒂⒃ と同じ型）"""
from common import *   # noqa
from kit import L
import r25g1 as G

U = '大問1'
T = '2025 数学（学校選択）類題プリント　大問1'
MAP = {'⑾': '⑷', '⒂': '⑸', '⒃': '⑽'}   # 学力検査の番号 → 学校選択の番号


def relabel(h, a, b):
    return h.replace(a, b)


# ---------- ⑺ 正四面体 ----------
def fig_tet(tp=0.5, tq=0.5, stage=0):
    O, A, B, C = (150, 20), (30, 175), (150, 230), (270, 175)
    Pp, Q = lerp(O, B, tp), lerp(O, C, tq)
    s = ''
    if stage == 1:
        s += poly([O, Pp, Q], '#bbdefb', 'none', 0, 0.8) + poly([A, Pp, Q], '#ffcdd2', RED, 1.4, 0.5)
    s += line(O, A) + line(O, B) + line(O, C) + line(A, B) + line(B, C) + line(A, C, '#000', 1.2, '5,4')
    if stage:
        s += line(A, Pp, RED, 2) + line(Pp, Q, RED, 2) + line(A, Q, RED, 2, '5,3')
    s += dot(Pp, 3.5) + dot(Q, 3.5) + L(Pp, 'P', -12, 0) + L(Q, 'Q', 12, -4)
    s += L(O, 'O', 0, -10) + L(A, 'A', -12, 0) + L(B, 'B', 0, 14) + L(C, 'C', 12, 0)
    return svg(300, 250, s)


# ---------- ⑼ おうぎ形と平行線（半径6） ----------
def fig_s9(stage=0):
    k = 37
    O = (30, 250)

    def P(x, y):
        return (O[0] + x * k, O[1] - y * k)
    r2 = 3 * 2 ** 0.5
    A, B, C = P(6, 0), P(0, 6), P(r2, r2)
    D, E = P(0, r2), P(6 - r2, r2)
    s = ''
    arcBC = 'A%d %d 0 0 1 %.1f %.1f' % (6 * k, 6 * k, C[0], C[1])
    if stage in (0, 4):
        s += '<path d="M%.1f %.1f %s L%.1f %.1f Z" fill="#cfd8dc" stroke="none"/>' % (B[0], B[1], arcBC, E[0], E[1])
    if stage == 2:
        s += '<path d="M%.1f %.1f %s L%.1f %.1f Z" fill="#fff59d" stroke="none"/>' % (B[0], B[1], arcBC, D[0], D[1])
    if stage == 3:
        s += poly([D, B, E], '#ffcdd2', RED, 1.6, 0.8)
    s += line(O, A) + line(O, B) + arcpath(O, 6 * k, 0, 90) + line(A, B) + line(O, C)
    s += line((O[0] - 10, C[1]), (C[0] + 40, C[1]), '#000', 1.4) + rightmark(O, A, B, 10)
    if stage >= 1:
        s += line(C, (C[0], O[1]), RED, 1.6, '4,3') + L(lerp(C, (C[0], O[1]), 0.5), '3√2', 20, 0, 13, RED, 'bold')
        s += dot(D, 3.5) + L(D, 'D', -12, 0) + dot(E, 3.5) + L(E, 'E', -2, 14) + L(lerp(O, D, 0.5), '3√2', -18, 0, 13, RED, 'bold')
    if stage == 3:
        s += L(lerp(D, B, 0.5), '6−3√2', -30, 0, 12, RED, 'bold')
    s += angmark(O, A, C, 36, '#000', 1.2, label='45°', lsize=12, ldist=50)
    s += L(O, 'O', -10, 8) + L(A, 'A', 8, 10) + L(B, 'B', -10, -6) + L(C, 'C', 10, -8) + L(lerp(O, C, 0.6), '6', -8, -10, 13, BLU, 'bold')
    return svg(290, 275, s)


def gA(no):
    return [x for x in G.A if x[0] == no][0]


A = [
    ('⑴', '分数をふくむ式のひき算', [(r'\(\dfrac{x+y}{2}-\dfrac{x-y}{3}\) を計算しなさい。', 24), (r'\(\dfrac{3a-b}{4}-\dfrac{a-2b}{2}\) を計算しなさい。', 24)]),
    ('⑵', '因数分解してから代入する', [(r'\(x=\sqrt5+1,\ y=\sqrt5-1\) のとき，\(x^2-y^2\) の値を求めなさい。', 22), (r'\(a=\sqrt2+1\) のとき，\(a^2-2a+1\) の値を求めなさい。', 22)]),
    ('⑶', '共通なかたまりでくくる2次方程式', [(r'2次方程式 \(x(x-2)=3(x-2)\) を解きなさい。', 22), (r'2次方程式 \((x+1)^2=2(x+1)\) を解きなさい。', 22)]),
    ('⑷',) + gA('⑾')[1:],
    ('⑸',) + gA('⒂')[1:],
    ('⑹', '反比例のグラフ上の整数の点', [(r'\(y=\dfrac{6}{x}\) のグラフ上の点で，\(x\) 座標，\(y\) 座標がともに整数である点は何個ありますか。', 22),
                                   ('\\(y\\) は \\(x\\) に反比例し，グラフが点(2，−5)を通ります。\\(y\\) を \\(x\\) の式で表しなさい。', 14)]),
    ('⑺', '正四面体の体積・切った三角すいの体積の比', [('1辺6cmの正四面体の体積を求めなさい。', 30),
                                           ('三角すいOABCの辺OB上に OP：PB＝1：2 となる点P，辺OCの中点Qをとります。三角すいOAPQの体積は，三角すいOABCの体積の何倍ですか。', 24, fig_tet(1 / 3, 0.5), 34)]),
    ('⑻', '順番に2枚（戻さない）・分数の大小', [('1，2，3，4 の4枚から1枚ずつ2枚取り出し，1枚目を \\(x\\)，2枚目を \\(y\\) とします（戻さない）。\\(\\dfrac{1}{x}+\\dfrac{1}{y}\\) が1以上になる確率を求めなさい。', 26),
                                       ('上と同じ取り出し方で，\\(\\dfrac{1}{x}+\\dfrac{1}{y}\\) が \\(\\dfrac{3}{4}\\) 以上になる確率を求めなさい。', 26)]),
    ('⑼', '45°の直角二等辺三角形とおうぎ形', [('斜辺が6cmの直角二等辺三角形の面積を求めなさい。', 18), ('半径6cm，中心角45°のおうぎ形の面積を求めなさい。', 16)]),
    ('⑽',) + gA('⒃')[1:],
]


def pick_a(no):
    """学力検査の A の答えから、その番号の部分（akh と apair）を取り出して番号を付けかえる"""
    src = G.a_answers()
    for i, h in enumerate(src):
        if 'class="akh"' in h and h.startswith('<div class="akh">' + no):
            return [x.replace(no, MAP[no]) for x in src[i:i + 2]]
    return []


def a_answers():
    Q = AQ(A)
    o = [akh('⑴', '分母を通分 → 分子はかっこをつけてひく')]
    o.append(apair(ac('⑴-1', Q['⑴-1'], m(r'\dfrac{x+5y}{6}'), calc([(r'\dfrac{3(x+y)-2(x-y)}{6}', '分母 6 にそろえる'), (r'=\dfrac{3x+3y-2x+2y}{6}', '−2 を両方にかける'), (r'=\dfrac{x+5y}{6}', '')], 'sm')),
                   ac('⑴-2', Q['⑴-2'], m(r'\dfrac{a+3b}{4}'), calc([(r'\dfrac{3a-b-2(a-2b)}{4}', '分母 4 にそろえる'), (r'=\dfrac{3a-b-2a+4b}{4}', ''), (r'=\dfrac{a+3b}{4}', '')], 'sm'))))
    o.append(akh('⑵', '先に因数分解 → まとめて代入'))
    o.append(apair(ac('⑵-1', Q['⑵-1'], m(r'4\sqrt5'), calc([(r'x^2-y^2=(x+y)(x-y)', ''), (r'x+y=2\sqrt5,\ x-y=2', ''), (r'2\sqrt5\times2=4\sqrt5', '')], 'sm')),
                   ac('⑵-2', Q['⑵-2'], '2', calc([(r'a^2-2a+1=(a-1)^2', ''), (r'(\sqrt2+1-1)^2=(\sqrt2)^2=2', '')], 'sm'))))
    o.append(akh('⑶', '同じかたまりを左に集めてくくる（両辺をわらない！）'))
    o.append(apair(ac('⑶-1', Q['⑶-1'], m(r'x=2,\ x=3'), calc([(r'x(x-2)-3(x-2)=0', '右を左へ'), (r'(x-2)(x-3)=0', '(x−2) でくくる')], 'sm')),
                   ac('⑶-2', Q['⑶-2'], m(r'x=-1,\ x=1'), calc([(r'(x+1)^2-2(x+1)=0', ''), (r'(x+1)\{(x+1)-2\}=0', ''), (r'(x+1)(x-1)=0', '')], 'sm'))))
    o += pick_a('⑾') + pick_a('⒂')
    o.append(akh('⑹', '整数の点 ＝ かけて a になる整数の組（マイナスも）'))
    o.append(apair(ac('⑹-1', Q['⑹-1'], '8 個', '<p>xy＝6。6 の約数 1，2，3，6 → プラス4組、マイナス4組</p>' + calc([(r'4+4=8', '')])),
                   ac('⑹-2', Q['⑹-2'], m(r'y=-\dfrac{10}{x}'), calc([(r'a=2\times(-5)=-10', '')]))))
    o.append(akh('⑺', '正四面体の高さは「頂点から底面の中心へ」・体積比は辺の比をかける'))
    o.append(apair(ac('⑺-1', Q['⑺-1'], m(r'18\sqrt2\ \text{cm}^3'), calc([(r'\text{底面}=\dfrac{\sqrt3}{4}\times6^2=9\sqrt3', '正三角形'), (r'AH=\dfrac{2}{3}\times3\sqrt3=2\sqrt3', 'H は底面の中心'),
                                                                           (r'h=\sqrt{6^2-(2\sqrt3)^2}=\sqrt{24}=2\sqrt6', ''), (r'\dfrac{1}{3}\times9\sqrt3\times2\sqrt6=6\sqrt{18}=18\sqrt2', '')], 'sm')),
                   ac('⑺-2', Q['⑺-2'], m(r'\dfrac{1}{6}') + ' 倍', calc([(r'\dfrac{OP}{OB}\times\dfrac{OQ}{OC}=\dfrac{1}{3}\times\dfrac{1}{2}=\dfrac{1}{6}', '底面 △OPQ は △OBC の \\(\\dfrac{1}{6}\\)、高さは同じ（A から）')], 'sm'))))
    o.append(akh('⑻', '全部で 4×3＝12 通り。分数の大きさをくらべる'))
    o.append(apair(ac('⑻-1', Q['⑻-1'], m(fr(1, 2)), '<p>1 をふくむ組だけ：(1,2)(1,3)(1,4)とその逆の6通り。</p>' + calc([(r'\dfrac{1}{2}+\dfrac{1}{3}=\dfrac{5}{6}<1', '1 をふくまないと 1 未満'), (r'\dfrac{6}{12}=\dfrac{1}{2}', '')], 'sm')),
                   ac('⑻-2', Q['⑻-2'], m(fr(5, 6)), calc([(r'1\ \text{をふくむ}：6\ \text{通り}', ''), (r'\dfrac{1}{2}+\dfrac{1}{3}=\dfrac{5}{6}\geqq\dfrac{3}{4}', '○ 2通り'), (r'\dfrac{1}{2}+\dfrac{1}{4}=\dfrac{3}{4}', '○ 2通り（以上は等しいもふくむ）'), (r'\dfrac{1}{3}+\dfrac{1}{4}=\dfrac{7}{12}<\dfrac{3}{4}', '×'), (r'\dfrac{10}{12}=\dfrac{5}{6}', '')], 'sm'))))
    o.append(akh('⑼', '45° の直角三角形は 1：1：√2'))
    o.append(apair(ac('⑼-1', Q['⑼-1'], m(r'9\ \text{cm}^2'), calc([(r'\text{等しい辺}=\dfrac{6}{\sqrt2}=3\sqrt2', ''), (r'\dfrac{1}{2}\times3\sqrt2\times3\sqrt2=9', '')], 'sm')),
                   ac('⑼-2', Q['⑼-2'], m(r'\dfrac{9}{2}\pi\ \text{cm}^2'), calc([(r'\pi\times6^2\times\dfrac{45}{360}=\dfrac{36}{8}\pi=\dfrac{9}{2}\pi', '')], 'sm'))))
    o += pick_a('⒃')
    return o


def gB(no):
    return G.B[NO.index(no)]


B = [
    (r'\(\dfrac{3x-y}{4}-\dfrac{2x-3y}{6}\) を計算しなさい。（4点）', 16),
    (r'\(x=\sqrt5+3,\ y=\sqrt5-3\) のとき，\(2xy+4x-y-2\) の値を求めなさい。（4点）', 20),
    (r'2次方程式 \(3x(x+2)=(x+2)^2\) を解きなさい。（4点）', 18),
    gB('⑾'),
    gB('⒂'),
    ('\\(y\\) は \\(x\\) に反比例し，グラフが点(4，6)を通ります。このグラフ上の点のうち，\\(x\\) 座標，\\(y\\) 座標の値がともに整数である点は何個あるか求めなさい。（5点）', 20),
    ('右の図のように，1辺の長さが6cmの正四面体OABCの辺OB上に OP：PB＝1：2 となる点P，辺OC上に OQ：QC＝1：2 となる点Qをとります。3点P，Q，Aを通る平面で正四面体OABCを切ったとき，頂点Bを含む立体の体積を求めなさい。（5点）', 24, fig_tet(1 / 3, 1 / 3), 46),
    ('1，2，3，4，5 の5枚のカードを箱に入れて，そこから1枚ずつ合計で2枚取り出します。1枚目のカードの数を \\(x\\)，2枚目のカードの数を \\(y\\) とするとき，\\(\\dfrac{1}{x}+\\dfrac{1}{y}\\) の値が \\(\\dfrac{1}{2}\\) 以上 \\(\\dfrac{3}{4}\\) 以下となる確率を求めなさい。ただし，取り出したカードは箱に戻さないものとします。（5点）', 22),
    ('右の図のような，OA＝OB＝6cm，∠AOB＝90° のおうぎ形OABがあります。線分ABをひき，弧AB上に∠AOC＝45° となる点Cをとります。線分OAに平行で点Cを通る直線をひくとき，かげをつけた部分の面積を求めなさい。（5点）', 26, fig_s9(), 46),
    gB('⒃'),
]


def pick_b(no):
    src = G.b_answers()
    out, on = [], False
    for h in src:
        if 'class="hd"' in h:
            on = ('大問1' + no) in h
        if on:
            out.append(h.replace('大問1' + no, '大問1' + MAP[no]))
    return out


def b_answers():
    o = []
    def blk(no, ttl, ans, *parts, kt=None):
        b = B[NO.index(no)]
        return bk(U, no, ttl, b[0], ans, *parts, fig=b[2] if len(b) > 2 else '', fw=min(b[3] if len(b) > 3 else 50, 50), kt=kt)
    o += blk('⑴', ('式の計算', '分数をふくむ式のひき算'), m(r'\dfrac{5x+3y}{12}'),
             step(1, '分母を 12 にそろえる', calc([(r'\dfrac{3(3x-y)-2(2x-3y)}{12}', '4 と 6 の最小公倍数 12'), (r'=\dfrac{9x-3y-4x+6y}{12}', '−2 を両方にかける（−3y×−2＝＋6y）'), (r'=\dfrac{5x+3y}{12}', '')])),
             miss(['× 分子を −4x−6y とする → ○ −2×(−3y)＝＋6y', '× 分母をはらって 5x＋3y とする → ○ 方程式ではないので分母は残す']))
    o += blk('⑵', ('式の値', '因数分解してから代入する'), m(r'5+3\sqrt5'),
             step(1, '2x でくくれるところを見つけて因数分解', calc([(r'2xy+4x-y-2=2x(y+2)-(y+2)', '前の2つを 2x でくくる'), (r'=(2x-1)(y+2)', '(y＋2) でくくる')])),
             step(2, '代入する', calc([(r'2x-1=2\sqrt5+5,\quad y+2=\sqrt5-1', ''), (r'(2\sqrt5+5)(\sqrt5-1)', ''), (r'=10-2\sqrt5+5\sqrt5-5', '4回かける'), (r'=5+3\sqrt5', '')])))
    o += blk('⑶', ('2次方程式', '共通な (x＋2) でくくる'), m(r'x=-2,\ x=1'),
             step(1, '右を左へ移して、(x＋2) でくくる', calc([(r'3x(x+2)-(x+2)^2=0', ''), (r'(x+2)\{3x-(x+2)\}=0', ''), (r'(x+2)(2x-2)=0', ''), (r'x=-2,\ x=1', '')])),
             miss(['× 両辺を (x＋2) でわる → ○ x＝−2 の解がなくなる']))
    o += pick_b('⑾') + pick_b('⒂')
    o += blk('⑹', ('反比例', '座標が整数の点を数える'), '16 個',
             step(1, '式を求める', calc([(r'a=4\times6=24', ''), (r'y=\dfrac{24}{x}', 'xy＝24')])),
             step(2, 'かけて 24 になる整数の組', '<p>24 の約数：1，2，3，4，6，8，12，24 の 8 個 → x がこの8つのとき y も整数。</p>' + calc([(r'8+8=16\ (\text{個})', 'マイナスどうしの組も 8 個')])),
             miss(['× 8 個（プラスだけ） → ○ グラフは左下にもある']))
    o += blk('⑺', ('空間図形', '正四面体を切った立体の体積'), m(r'16\sqrt2\ \text{cm}^3'),
             step(1, '正四面体の体積', calc([(r'\text{底面}=\dfrac{\sqrt3}{4}\times6^2=9\sqrt3', ''), (r'\text{高さ}=\sqrt{6^2-(2\sqrt3)^2}=2\sqrt6', ''), (r'V=\dfrac{1}{3}\times9\sqrt3\times2\sqrt6=18\sqrt2', '')])),
             step(2, '切り取る三角すい A−OPQ', calc([(r'\triangle OPQ=\triangle OBC\times\dfrac{1}{3}\times\dfrac{1}{3}', 'OP＝⅓OB、OQ＝⅓OC'), (r'A-OPQ=18\sqrt2\times\dfrac{1}{9}=2\sqrt2', '高さ（A から面 OBC）は同じ')]), fig_tet(1 / 3, 1 / 3, 1), 50),
             step(3, 'B を含む立体', calc([(r'18\sqrt2-2\sqrt2=16\sqrt2', '')])),
             kt=['正四面体の体積を出す', '切り取る三角すいは、同じ高さで底面が ⅓×⅓', 'ひき算'])
    o += blk('⑻', ('確率', '順番に2枚（戻さない）'), m(r'\dfrac{2}{5}'),
             step(1, '全部の場合', calc([(r'5\times4=20\ \text{通り}', '')])),
             step(2, 'x, y の組（順番なし）で調べる', table(['組', '\\(\\dfrac{1}{x}+\\dfrac{1}{y}\\)', '判定'], [['1 と 2〜5', '1 より大', '×'], ['2 と 3', '\\(\\dfrac{5}{6}\\)', '×'], ['2 と 4', '\\(\\dfrac{3}{4}\\)', '○'], ['2 と 5', '\\(\\dfrac{7}{10}\\)', '○'], ['3 と 4', '\\(\\dfrac{7}{12}\\)', '○'], ['3 と 5', '\\(\\dfrac{8}{15}\\)', '○'], ['4 と 5', '\\(\\dfrac{9}{20}\\)', '×']])
                  + calc([(r'4\ \text{組}\times2=8\ \text{通り}', '順番を入れかえた分も'), (r'\dfrac{8}{20}=\dfrac{2}{5}', '')])),
             miss(['× 2 と 4 を × にする → ○ \\(\\dfrac{3}{4}\\) 以下は等しいものもふくむ', '× 全部を10通りで数える → ○ 順番があるので 20 通り']))
    o += blk('⑼', ('平面図形', 'おうぎ形と平行線でできる部分の面積'), m(r'\left(\dfrac{9}{2}\pi+18\sqrt2-36\right)\ \text{cm}^2'),
             step(1, 'C の高さ OD', calc([(r'OD=DC=\dfrac{6}{\sqrt2}=3\sqrt2', '△ODC は 1：1：√2')]), fig_s9(1), 50),
             step(2, '黄色（直線より上のおうぎ形部分）', calc([(r'\text{おうぎ形}\ OBC=\pi\times6^2\times\dfrac{45}{360}=\dfrac{9}{2}\pi', ''), (r'\triangle ODC=\dfrac{1}{2}\times3\sqrt2\times3\sqrt2=9', ''), (r'\dfrac{9}{2}\pi-9', '')]), fig_s9(2), 50),
             step(3, '赤い △DBE', calc([(r'DB=DE=6-3\sqrt2', '直角二等辺'), (r'(6-3\sqrt2)^2=36-36\sqrt2+18=54-36\sqrt2', ''), (r'\triangle DBE=27-18\sqrt2', '半分')]), fig_s9(3), 50),
             step(4, 'かげ ＝ 黄色 − 赤', calc([(r'\dfrac{9}{2}\pi-9-(27-18\sqrt2)', ''), (r'=\dfrac{9}{2}\pi+18\sqrt2-36', '')]), fig_s9(4), 50),
             kt=['直線と OB の交点 D、AB との交点 E をとる', 'かげ ＝（おうぎ形 OBC − △ODC）− △DBE'])
    o += pick_b('⒃')
    return o


def blocks():
    return page(T, '本番 大問1 ⑴〜⑽ と同じ型', A, a_answers(), B, b_answers(), '大問1 全10問（44点）。時間のめやす 25分')
