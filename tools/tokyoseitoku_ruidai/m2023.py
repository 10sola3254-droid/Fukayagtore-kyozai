# -*- coding: utf-8 -*-
"""東京成徳大深谷 2023年度 数学 類題プリント（大問1〜5）  python3 m2023.py [番号...]"""
import sys
from mfigs25 import *   # noqa
from m2024 import side, tbl

Y = '2023'


def fig_ext(b, c, a, mode=0):
    """A,E,C 一直線、B,D,E 一直線。∠EBC=b、∠ECB=c、∠DAE=a、x＝∠ADE"""
    f = Fig(250, 190)
    A = (40, 25); C = (230, 170); B = (15, 170)
    E = (A[0] + 0.45 * (C[0] - A[0]), A[1] + 0.45 * (C[1] - A[1]))
    D = (B[0] + 0.5 * (E[0] - B[0]), B[1] + 0.5 * (E[1] - B[1]))
    if mode:
        f.poly([B, C, E], 'none', 0, fill='#dfe7f1'); f.poly([A, E, D], 'none', 0, fill='#fbd9bd')
    f.line(*A, *C); f.line(*B, *C); f.line(*B, *E); f.line(*A, *D)
    for p, k, dx, dy in [(A, 'A', -6, -6), (B, 'B', -8, 14), (C, 'C', 8, 14), (D, 'D', -12, 6), (E, 'E', 10, -4)]:
        f.text(p[0] + dx, p[1] + dy, k, 15, bold=True)
    f.text(B[0] + 34, B[1] - 6, b, 13, '#1f4e79', bold=True)
    f.text(C[0] - 36, C[1] - 6, c, 13, '#1f4e79', bold=True)
    f.text(A[0] + 8, A[1] + 30, a, 13, '#1f4e79', bold=True)
    f.text(D[0] + 4, D[1] - 14, 'x', 15, '#c00000', bold=True)
    if mode:
        f.text(E[0] - 16, E[1] + 22, mode, 13, '#d9822b', bold=True)
    return f.svg()


def fig_shadow(H, w, mode=0):
    """電柱（高さ H）と壁（影の高さ w）"""
    f = Fig(270, 170)
    gy = 150; px = 30; wx = 220
    top = (px, gy - 120); wh = (wx, gy - 120 * w / H)
    f.line(10, gy, 260, gy, '#111', 1.6)
    f.line(px, gy, *top, '#111', 3); f.line(wx, gy, wx, 10, '#555', 4)
    f.line(*top, *wh, '#d9822b', 1.6, '6,4')
    f.line(wx, gy, *wh, '#c00000', 3.5)
    f.text(px - 14, gy - 60, '%gm' % H, 13, '#1f4e79', bold=True)
    f.text(wx + 22, (gy + wh[1]) / 2 + 4, '%gm' % w, 13, '#c00000', bold=True)
    f.text(wx + 14, 16, '壁', 13)
    f.text((px + wx) / 2, gy + 16, '？m', 13, bold=True)
    if mode:
        f.line(px, wh[1], *wh, '#1f6fb5', 1.4, '3,3')
        f.text(px + 26, (top[1] + wh[1]) / 2 + 4, '%gm' % (H - w), 13, '#1f6fb5', bold=True)
    return f.svg()


# ============================ 大問1 ============================
def d1():
    A = [
        q('A1', '右の図で，3 点 A，E，C は一直線上に，3 点 B，D，E も一直線上にあります。∠EBC＝30°，∠ECB＝40°，∠DAE＝45° のとき，∠x（∠ADE）の大きさを求めなさい。', h=40, fig=fig_ext('30°', '40°', '45°'), figw=52),
        q('A2', '身長 1.5 m の人の影の長さが 2 m のとき，同じ時刻に影の長さが 8 m になる木の高さを求めなさい。', h=40),
    ]
    AANS = [
        ak('A1', m(r'65^\circ'), side(calc([(r'\angle AEB=30^\circ+40^\circ=70^\circ', '△BCE の外角＝となりにない 2 つの内角の和'),
                                           (r'x=180^\circ-70^\circ-45^\circ=65^\circ', '△AED の内角の和')]), fig_ext('30°', '40°', '45°', '70°'), 52)
           + mi('∠AEB を 180°−70° にしない。外角は「たす」だけ。')),
        ak('A2', '6 m', ratio(['人の身長', '人の影', '木の高さ', '木の影'], ['1.5 m', '2 m', '<span class="r">x m</span>', '8 m'])
           + calc([(r'1.5:2=x:8', ''), (r'2\times x=1.5\times8', '外側どうし ＝ 内側どうし（内側×内側＝外側×外側）'), (r'x=\dfrac{12}{2}=6', '')])
           + '<p class="g">同じ時刻なら「高さ：影」の比はどれも同じ。</p>'),
    ]
    Bq = [q('B', '次の問いに答えなさい。', [
        (r'(1)　\(-7-(-12)\) を計算しなさい。', 12),
        (r'(2)　\(\sqrt6\times\sqrt{18}-\sqrt{12}\) を計算しなさい。', 18),
        (r'(3)　\(15xy\div\dfrac{5}{2}y\) を計算しなさい。', 16),
        (r'(4)　\(4(a-2b)-3(2a-3b)\) を計算しなさい。', 14),
        (r'(5)　\(\sqrt{12}+\dfrac{6}{\sqrt3}\) を計算しなさい。', 18),
    ]), q('B', '（つづき）', [
        (r'(6)　連立方程式 \(\begin{cases}3x+4y=10\\2x-3y=1\end{cases}\) を解きなさい。', 22),
        (r'(7)　2次方程式 \(x^2+5x+2=0\) を解きなさい。', 18),
        ('(8)　右の図で，3 点 A，E，C は一直線上に，3 点 B，D，E も一直線上にあります。∠EBC＝32°，∠ECB＝46°，∠DAE＝27° のとき，∠x の大きさを求めなさい。'
         '<div style="width:52mm;margin:1mm auto 0">%s</div>' % fig_ext('32°', '46°', '27°'), 18),
        ('(9)　高さ 6 m の電柱の影の先が，右の図のように壁に 1.5 m の高さまで映っています。同じ時刻に，身長 1.2 m の人の影の長さは 1.6 m でした。電柱と壁は何 m はなれていますか。'
         '<div style="width:58mm;margin:1mm auto 0">%s</div>' % fig_shadow(6, 1.5), 20),
    ])]
    BANS = [
        ak('(1)', m('5'), calc([(r'-7-(-12)=-7+12', 'ひく − は ＋ に'), (r'=5', '')])),
        ak('(2)', m(r'4\sqrt3'), calc([(r'\sqrt6\times\sqrt{18}=\sqrt{108}', 'かけ算を先に'), (r'\sqrt{108}=6\sqrt3', '108＝6×6×3'), (r'\sqrt{12}=2\sqrt3', '12＝2×2×3'), (r'6\sqrt3-2\sqrt3=4\sqrt3', '')])
           + '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (ladder(108, [2, 2, 3, 3]), LADDER_NOTE)),
        ak('(3)', m('6x'), calc([(r'\dfrac{5}{2}y=\dfrac{5y}{2}', ''), (r'15xy\div\dfrac{5y}{2}=15xy\times\dfrac{2}{5y}', '逆数をかける（y も分母へ）'), (r'=\dfrac{15\times x\times y\times2}{5\times y}=6x', '15÷5＝3、3×2＝6、y を消す')])
           + mi('逆数を 2/5 y（y が分子）にしない。5/2 y ＝ 5y/2 の逆数は 2/(5y)。')),
        ak('(4)', m('-2a+b'), calc([(r'4(a-2b)-3(2a-3b)=4a-8b-6a+9b', '−3×(−3b)＝＋9b'), (r'=-2a+b', '')])),
        ak('(5)', m(r'4\sqrt3'), calc([(r'\sqrt{12}=2\sqrt3', ''), (r'\dfrac{6}{\sqrt3}=\dfrac{6\sqrt3}{3}=2\sqrt3', '有理化'), (r'2\sqrt3+2\sqrt3=4\sqrt3', '')])),
        ak('(6)', m(r'x=2,\ y=1'), hissan([dict(lab='上×3', t=['9x', '+12y', '=', '30']), dict(lab='下×4', op='+)', t=['8x', '-12y', '=', '4']), dict(line=True, t=['17x', '', '=', '34'])])
           + calc([(r'x=2', ''), (r'3\times2+4y=10,\ 4y=4,\ y=1', '上の式に代入')])),
        ak('(7)', m(r'x=\dfrac{-5\pm\sqrt{17}}{2}'), calc([(r'x=\dfrac{-5\pm\sqrt{5^2-4\times1\times2}}{2\times1}', 'a＝1，b＝5，c＝2'), (r'=\dfrac{-5\pm\sqrt{17}}{2}', '25−8＝17')])),
        ak('(8)', m(r'75^\circ'), side(calc([(r'\angle AEB=32^\circ+46^\circ=78^\circ', '△BCE の外角'), (r'x=180^\circ-78^\circ-27^\circ=75^\circ', '△AED の内角の和')]), fig_ext('32°', '46°', '27°', '78°'), 50)),
        ak('(9)', '6 m', side('<p>壁に映った 1.5 m 分は地面に影をつくらない。<b>地面の影をつくるのは上の 6−1.5＝4.5 m 分</b>。</p>'
                             + ratio(['人の身長', '人の影', '電柱の上の部分', '地面の影'], ['1.2 m', '1.6 m', '4.5 m', '<span class="r">x m</span>'])
                             + calc([(r'1.2:1.6=4.5:x', ''), (r'1.2\times x=1.6\times4.5', ''), (r'x=\dfrac{7.2}{1.2}=6', '')]), fig_shadow(6, 1.5, 1), 55)
           + mi('6 m 全部で比を作らない。壁に映った分をひく。')),
    ]
    return dict(year=Y, dai='大問1', title='小問集合（計算・方程式・角・影）',
                kata='① ひく − は ＋ ② √ はかけてから外に出す ③ 分数でわる → 逆数（文字も分母へ） ④ 分配法則は符号ごと ⑤ 有理化 ⑥ 連立は係数をそろえて筆算 ⑦ 解の公式 ⑧ 外角＝となりにない 2 角の和 ⑨ 影は「高さ：影」の比、壁に映った分はひく',
                A=A, AANS=AANS, B=Bq, BANS=BANS, btime='目標 15分（本番の大問1と同じ9問）', atime='目標 各4分')


# ============================ 大問2 ============================
def d2():
    A = [
        q('A1', '秒速 \\(x\\) m で走る自転車が，2 秒間に進むきょりを \\(y\\) m とします。\\(y\\) を \\(x\\) の式で表し，グラフの形として正しいものを選びなさい。<br>ア 原点を通る右上がりの直線　イ 右下がりの直線　ウ 横軸に平行な直線　エ 原点を通る放物線', h=35),
        q('A2', '\\(y\\) は \\(x\\) の 2 乗に比例し，\\(x=4\\) のとき \\(y=8\\) です。\\(y\\) を \\(x\\) の式で表し，\\(x=6\\) のときの \\(y\\) の値を求めなさい。', h=40),
    ]
    AANS = [
        ak('A1', m('y=2x') + '，ア', '<p><b>きょり ＝ 速さ × 時間</b> → \\(y=x\\times2=2x\\)。時間がいつも同じなら、きょりは速さに<b>比例</b> → 原点を通る右上がりの直線。</p>'),
        ak('A2', m(r'y=\dfrac{1}{2}x^2') + '，18', calc([(r'y=ax^2', '2 乗に比例'), (r'8=a\times4^2,\ 8=16a,\ a=\dfrac{1}{2}', ''), (r'y=\dfrac{1}{2}\times6^2=\dfrac{36}{2}=18', '')])),
    ]
    Q = '自動車の運転手が危険に気づいた地点を A，ブレーキをかけ始めた地点を B，止まった地点を C とします。A から B までは速さが変わらず，かかる時間はいつも 0.8 秒です。'
    Bq = [q('B', Q + '次の問いに答えなさい。', [
        ('(1)　A 地点での速さと AB 間のきょりの関係を表すグラフとして正しいものを選びなさい。<br>ア 縦軸上の点から右下がりの直線　イ 原点を通る右上がりの直線　ウ 横軸に平行な直線　エ 右下がりの曲線', 25),
        ('(2)　BC 間のきょりは，B 地点での速さの 2 乗に比例します。B 地点での速さが秒速 10 m のとき，BC 間のきょりは 8 m でした。B 地点での速さを秒速 \\(x\\) m，BC 間のきょりを \\(y\\) m として，\\(y\\) を \\(x\\) の式で表しなさい。', 30),
        ('(3)　A 地点での速さが秒速 15 m の自動車が，障害物の手前の C 地点で止まりました。A 地点から障害物までのきょりが 35 m のとき，C 地点から障害物までのきょりは何 m ですか。', 45)])]
    BANS = [
        ak('(1)', 'イ', '<p>AB 間のきょり ＝ 速さ × 0.8 → \\(y=0.8x\\)。比例なので<b>原点を通る右上がりの直線</b>。</p>' + mi('「ブレーキ」から曲線を選ばない。AB 間は速さが変わらない区間。')),
        ak('(2)', m(r'y=\dfrac{2}{25}x^2'), calc([(r'y=ax^2', ''), (r'8=a\times10^2,\ 8=100a', ''), (r'a=\dfrac{8}{100}=\dfrac{2}{25}', '4 で約分')])),
        ak('(3)', '5 m', calc([(r'AB=15\times0.8=12', '速さ × 時間'), (r'BC=\dfrac{2}{25}\times15^2=\dfrac{2\times225}{25}=18', 'B での速さも秒速 15 m（AB 間は変わらない）'),
                               (r'AC=12+18=30', '止まるまでのきょり'), (r'35-30=5', '障害物までの残り')]) + mi('BC だけで 35−18 としない。AB 間のきょりもたす。')),
    ]
    return dict(year=Y, dai='大問2', title='関数の利用（ブレーキ）',
                kata='① きょり＝速さ×時間（時間が一定 → 比例の直線） ② 「2 乗に比例」→ y＝ax²、わかっている組を入れて a ③ 止まるまで＝AB 間＋BC 間を別々に計算 ④ 区間ごとに速さが変わるかを確かめる',
                A=A, AANS=AANS, B=Bq, BANS=BANS, btime='目標 10分', atime='目標 各3分')


# ============================ 大問3 ============================
def d3():
    g1, c1 = grid_table([1, 2], [1, 2, 3], 'A＼B', lambda a, b: '%d%d' % (a, b), lambda a, b: b % 2 == 0, fs=12)
    g2, c2 = grid_table([1, 2, 3], [2, 3, 4], 'a＼b', lambda a, b: a * b, lambda a, b: int((a * b) ** 0.5) ** 2 == a * b, fs=12)
    A = [
        q('A1', '袋 A には 1，2 の玉が，袋 B には 1，2，3 の玉が 1 個ずつ入っています。A，B から 1 個ずつ取り出し，A の数を十の位，B の数を一の位として 2 けたの整数をつくります。偶数になる確率を求めなさい。', h=45),
        q('A2', '袋 A には 1，2，3 の玉が，袋 B には 2，3，4 の玉が入っています。1 個ずつ取り出し，A の数を \\(a\\)，B の数を \\(b\\) とするとき，\\(\\sqrt{ab}\\) が整数になる確率を求めなさい。', h=45),
    ]
    AANS = [
        ak('A1', frac_ans(c1, 6), '<div class="sflex"><div>%s</div><div class="stx"><p>全部は 2×3＝<b>6通り</b>。偶数は<b>一の位が偶数</b>（2）→ <span class="r">○</span>が <b>%d通り</b>。</p>%s</div></div>' % (g1, c1, kakuritsu(c1, 6))),
        ak('A2', frac_ans(c2, 9), '<div class="sflex"><div>%s</div><div class="stx"><p>各マスに ab を書く。√ が外れるのは ab が <b>1，4，9，16…（同じ数×同じ数）</b>のとき → <span class="r">○</span> <b>%d通り</b>。</p>%s</div></div>' % (g2, c2, kakuritsu(c2, 9))),
    ]
    gb1, cb1 = grid_table([1, 2, 3, 4], range(1, 7), 'A＼B', lambda a, b: '%d%d' % (a, b), lambda a, b: (10 * a + b) % 3 == 0, fs=11)
    gb2, cb2 = grid_table([1, 2, 3, 4], range(1, 7), 'a＼b', lambda a, b: a * b, lambda a, b: int((a * b) ** 0.5) ** 2 == a * b, fs=11)
    Bq = [q('B', '袋 A には 1，2，3，4 の玉が，袋 B には 1，2，3，4，5，6 の玉が 1 個ずつ入っています。袋 A，B から玉を 1 個ずつ取り出し，A の玉の数を十の位，B の玉の数を一の位とする 2 けたの整数をつくります。次の問いに答えなさい。', [
        ('(1)　(ア) できる 2 けたの整数は全部で何通りですか。<br>　　(イ) できた整数が 3 の倍数になる確率を求めなさい。', 50),
        ('(2)　袋 A の玉の数を \\(a\\)，袋 B の玉の数を \\(b\\) とするとき，\\(\\sqrt{ab}\\) が整数になる確率を求めなさい。', 50)])]
    BANS = [
        ak('(1)', '(ア) 24 通り　(イ) ' + frac_ans(cb1, 24), '<div class="sflex"><div>%s</div><div class="stx"><p>(ア) 4×6＝<b>24通り</b>。</p><p>(イ) 各マスの数を 3 でわる（各位の数の和が 3 の倍数なら 3 の倍数）→ <span class="r">○</span> <b>%d通り</b>。</p>%s</div></div>'
           % (gb1.replace('class="grid"', 'class="grid sm"'), cb1, kakuritsu(cb1, 24))),
        ak('(2)', frac_ans(cb2, 24), '<div class="sflex"><div>%s</div><div class="stx"><p>ab が 1，4，9，16 になるマスに<span class="r">○</span>（ab の最大は 4×6＝24 なので 25 以上は調べなくてよい）→ <b>%d通り</b>。</p>%s</div></div>'
           % (gb2.replace('class="grid"', 'class="grid sm"'), cb2, kakuritsu(cb2, 24)) + mi('(1, 4) と (4, 1) を 1 通りにしない。袋がちがうので別の出方。')),
    ]
    return dict(year=Y, dai='大問3', title='確率（2つの袋）',
                kata='① 全部の数＝袋 A の数×袋 B の数 ② 表の各マスに 2 けたの数や ab を書く ③ 3 の倍数は各位の和で確かめる ④ √ が整数 → 中が 1，4，9，16… ⑤ 確率＝○の数÷全部の数',
                A=A, AANS=AANS, B=Bq, BANS=BANS, btime='目標 10分', atime='目標 各3分')


# ============================ 大問4 ============================
def fig_m(mode=0):
    f = Fig(240, 170)
    B = (20, 150); C = (220, 150); M = (120, 150); A = (70, 150 - (100 ** 2 - 50 ** 2) ** 0.5)
    if mode:
        f.poly([A, B, M], 'none', 0, fill='#fbd9bd'); f.poly([A, M, C], 'none', 0, fill='#dfe7f1')
    f.poly([A, B, C]); f.line(*A, *M)
    for p, k, dx, dy in [(A, 'A', 0, -8), (B, 'B', -10, 12), (C, 'C', 10, 12), (M, 'M', 0, 16)]:
        f.text(p[0] + dx, p[1] + dy, k, 15, bold=True)
    if mode:
        f.text(B[0] + 30, B[1] - 6, '●x', 12, '#d9822b', bold=True); f.text(A[0] - 2, A[1] + 30, '●x', 12, '#d9822b', bold=True)
        f.text(C[0] - 32, C[1] - 6, '▲y', 12, '#1f6fb5', bold=True); f.text(A[0] + 22, A[1] + 26, '▲y', 12, '#1f6fb5', bold=True)
    return f.svg()


def d4():
    A = [
        q('A1', 'AB＝AC の二等辺三角形 ABC で，∠A＝40° のとき，∠B の大きさを求めなさい。', h=30),
        q('A2', 'AB＝AC の二等辺三角形 ABC で，辺 BA を A の方へのばした直線上に点 D をとります。∠ABC＝∠x とするとき，∠CAD を ∠x を使って表しなさい。', h=35),
    ]
    AANS = [
        ak('A1', m(r'70^\circ'), calc([(r'\angle B=\angle C', '二等辺三角形の底角は等しい'), (r'\angle B=\dfrac{180^\circ-40^\circ}{2}=70^\circ', '')])),
        ak('A2', m(r'2\angle x'), calc([(r'\angle ACB=\angle x', 'AB＝AC'), (r'\angle CAD=\angle x+\angle x=2\angle x', '△ABC の外角')])),
    ]
    Bq = [q('B', '右の図のように，△ABC の辺 BC の中点を M とします。MA＝MB＝MC のとき，∠BAC＝90° であることを次のように証明しました。次の問いに答えなさい。', [
        ('(1)　［ア］〜［ウ］にあてはまる角や数を答えなさい。'
         '<span style="display:block;border:1px solid #999;padding:2px 6px;margin-top:3px;background:#fff;line-height:1.7">∠MBA＝∠x，∠MCA＝∠y とする。<br>'
         'MA＝MB より △MAB は二等辺三角形だから，∠MAB＝［ア］<br>MA＝MC より △MAC は二等辺三角形だから，∠MAC＝∠y<br>'
         '△ABC の内角の和は 180° だから，∠x＋∠x＋∠y＋∠y＝［イ］<br>よって ∠x＋∠y＝［ウ］<br>∠BAC＝∠MAB＋∠MAC＝∠x＋∠y＝［ウ］</span>', 30),
        ('(2)　∠ABC＝34° のとき，∠ACB の大きさを求めなさい。', 25)], fig=fig_m(), figw=50)]
    BANS = [
        ak('(1)', 'ア ∠x　イ 180°　ウ 90°', side('<p>ア：MA＝MB → 底角 ∠MBA＝∠MAB＝∠x（●）。</p><p>イ：△ABC の 3 つの角は ∠B（x）、∠C（y）、∠A（x＋y）→ 合計 2x＋2y＝180°。</p>'
                                              '<p>ウ：両辺を 2 でわって x＋y＝90°。</p>', fig_m(1), 48)
           + mi('∠BAC を ∠x だけにしない。A の角は ● と ▲ の 2 つに分かれている。')),
        ak('(2)', m(r'56^\circ'), calc([(r'\angle BAC=90^\circ', '(1) より'), (r'\angle ACB=180^\circ-90^\circ-34^\circ=56^\circ', '')])),
    ]
    return dict(year=Y, dai='大問4', title='二等辺三角形と角（証明）',
                kata='① 等しい辺を見つけて二等辺三角形 → 底角が等しい ② 等しい角を ∠x、∠y と文字でおき図にかきこむ ③ 内角の和 180°、外角＝となりにない 2 角の和 ④ 文字の式を整理して角の大きさを示す',
                A=A, AANS=AANS, B=Bq, BANS=BANS, btime='目標 10分', atime='目標 各3分')


# ============================ 大問5 ============================
def para_fig(mode=0):
    pl = Plane(240, 240, -1.5, 10, -1.5, 10)
    pl.curve(lambda x: x * x / 2, -1.5, 4.4)
    A, B, C, D = (4, 8), (2, 2), (6, 0), (8, 6)
    pl.poly([(pl.X(p[0]), pl.Y(p[1])) for p in (A, B, C, D)], '#d9822b' if mode else '#111', 2, fill='#fff3e0' if mode else 'none')
    pl.pt(A, 'A(4, 8)' if mode else 'A', -24, -6, size=13); pl.pt(B, 'B(2, 2)' if mode else 'B', -24, 4, size=13)
    pl.pt(C, 'C' + ('(6, 0)' if mode else ''), 4, 16, size=13); pl.pt(D, 'D(8, 6)', 10, -10, size=13)
    if mode == 2:
        pl.seg(A, C, '#1f6fb5', 1.6, '5,4'); pl.pt((4, 1), 'P(4, 1)', 26, 12, size=13, c='#c00000')
        pl.curve(lambda x: x * x / 16, 0, 9.5, '#c00000', 1.6)
    if mode == 1:
        pl.seg(A, D, '#1f6fb5', 3); pl.seg(B, C, '#1f6fb5', 3)
    return pl.svg()


def d5():
    A = [
        q('A1', '関数 \\(y=ax^2\\) のグラフが点 \\((3,\\ 3)\\) を通るとき，\\(a\\) の値を求めなさい。', h=30),
        q('A2', '平行四辺形 ABCD で，A\\((1,\\ 3)\\)，B\\((0,\\ 0)\\)，C\\((4,\\ 0)\\) のとき，点 D の座標を求めなさい。', h=40),
    ]
    AANS = [
        ak('A1', m(r'a=\dfrac{1}{3}'), calc([(r'3=a\times3^2,\ 3=9a', ''), (r'a=\dfrac{3}{9}=\dfrac{1}{3}', '')])),
        ak('A2', '(5, 3)', '<p>平行四辺形では <b>B→C の動き と A→D の動き が同じ</b>（向かい合う辺は平行で長さが等しい）。</p>'
           + calc([(r'B\to C:\ x\ \text{は}\ +4,\ y\ \text{は}\ +0', ''), (r'D=(1+4,\ 3+0)=(5,\ 3)', 'A に同じ動きを加える')])),
    ]
    Bq = [q('B', '関数 \\(y=ax^2\\) のグラフ上に，2 点 A\\((4,\\ 8)\\)，B\\((2,\\ 2)\\) があります。次の問いに答えなさい。', [
        ('(1)　\\(a\\) の値を求めなさい。', 20),
        ('(2)　\\(x\\) 軸上に点 C をとり，平行四辺形 ABCD をつくります。D\\((8,\\ 6)\\) のとき，点 C の座標を求めなさい。', 30),
        ('(3)　(2) の平行四辺形 ABCD について，関数 \\(y=bx^2\\) のグラフが線分 BC と交わる点を P とします。平行四辺形 ABCD と △ABP の面積の比が 4：1 であるとき，\\(b\\) の値を求めなさい。', 50)], fig=para_fig(), figw=50)]
    BANS = [
        ak('(1)', m(r'a=\dfrac{1}{2}'), calc([(r'8=a\times4^2,\ 8=16a', 'A を代入'), (r'a=\dfrac{8}{16}=\dfrac{1}{2}', '')]) + '<p class="g">確かめ：B(2, 2)：\\(\\frac{1}{2}\\times4=2\\) ○</p>'),
        ak('(2)', '(6, 0)', side(calc([(r'A\to D:\ x\ +4,\ y\ -2', '(4, 8)→(8, 6)'), (r'C=(2+4,\ 2-2)=(6,\ 0)', 'B に同じ動き')]) + '<p>y 座標が 0 なので x 軸上 ○</p>', para_fig(1), 48)),
        ak('(3)', m(r'b=\dfrac{1}{16}'), side(calc([
            (r'\triangle ABC=\text{平行四辺形}\times\dfrac{1}{2}=\dfrac{2}{4}', '対角線 AC で半分ずつ'),
            (r'\triangle ABP:\triangle ABC=1:2', '△ABP は 1/4、△ABC は 2/4'),
            (r'BP:BC=1:2', '頂点 A が同じ → 面積の比＝底辺の比'),
            (r'P=\left(\dfrac{2+6}{2},\ \dfrac{2+0}{2}\right)=(4,\ 1)', 'BC の中点'),
            (r'1=b\times4^2,\ b=\dfrac{1}{16}', 'P を y＝bx² に代入')]), para_fig(2), 50)
           + mi('BP：BC を 1：4 にしない。△ABC は平行四辺形の半分。')),
    ]
    return dict(year=Y, dai='大問5', title='関数 y＝ax² と平行四辺形',
                kata='① 点を代入して a ② 平行四辺形は「A→D の動き＝B→C の動き」 ③ 平行四辺形は対角線で半分ずつ ④ 頂点が同じ三角形 → 面積の比＝底辺の比 ⑤ 求めた点を y＝bx² に代入',
                A=A, AANS=AANS, B=Bq, BANS=BANS, btime='目標 12分', atime='目標 各3分')


ALL = {1: ('sugaku-ruidai01', d1), 2: ('sugaku-ruidai02', d2), 3: ('sugaku-ruidai03', d3), 4: ('sugaku-ruidai04', d4), 5: ('sugaku-ruidai05', d5)}

if __name__ == '__main__':
    ks = [int(a) for a in sys.argv[1:]] or list(ALL)
    for k in ks:
        name, fn = ALL[k]
        render(fn(), os.path.join(os.environ.get('RUIDAI_OUT', '/home/claude/ruidai_out'), 'tokyoseitoku-%s-%s.pdf' % (Y, name)))
