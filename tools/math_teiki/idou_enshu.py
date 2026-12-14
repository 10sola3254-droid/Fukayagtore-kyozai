# 中1 5章-6〜8＋② 図形の移動 演習（方眼でかく・移動の性質・しきつめ図形）
from kit import *
from g import *

NAME = "heimen-5-06-08-enshu"
TITLE = "5章-6〜8＋② 図形の移動 演習"

def gridfig(cols, rows, tris, extra="", s=22, scale=1.0, O=None, lineL=None, arrow=None):
    g = Grid(cols, rows, s)
    b = ""
    if lineL:  # 対称の軸 ((x1,y1),(x2,y2))
        b += line(g.P(*lineL[0]), g.P(*lineL[1]), RED, 2.2, "8 3 2 3")
        q = g.P(*lineL[1]); b += T(q[0] + 9, q[1] + 12, "ℓ", 13, RED)
    if arrow: b += g.arrow(*arrow)
    for pts, names, col, fl in tris:
        b += g.tri(pts, names, col, fl)
    if O:
        p = g.P(*O); b += dot(p, INK, 3.2) + T(p[0] - 9, p[1] + 14, "O", 12)
    return g.svg(b + (extra(g) if callable(extra) else extra), scale)

def tri_ans(g, pts, names):  # 赤でかいた答え
    return g.tri(pts, names, RED, RFILL)

def rot_guides(g, O, src, dst):  # 中心Oから点までの線（点線）
    s = ""
    for a, b in zip(src, dst):
        s += line(g.P(*O), g.P(*a), "#888", 1, "3 2") + line(g.P(*O), g.P(*b), RED, 1, "3 2")
    return s

# ── 方眼の問題データ ──
def trans(pts, v): return [(x + v[0], y + v[1]) for x, y in pts]
def rot180(pts, O): return [(2 * O[0] - x, 2 * O[1] - y) for x, y in pts]
def rot90ccw(pts, O): return [(O[0] - (y - O[1]), O[1] + (x - O[0])) for x, y in pts]
def refx(pts, x0): return [(2 * x0 - x, y) for x, y in pts]

ABC = ["A", "B", "C"]; DEF = ["D", "E", "F"]; PQR = ["P", "Q", "R"]
# 確認問題
q1 = [(1, 6), (1, 3), (4, 3)]; v1 = (3, 2); a1_ = ((7, 1), (10, 3))
q2 = [(2, 5), (3, 2), (5, 3)]; O2 = (6, 4)
q3 = [(7, 3), (10, 3), (10, 5)]; O3 = (5, 3)
q4 = [(2, 6), (1, 2), (4, 3)]; X4 = 6
# チェックテスト
t1 = [(2, 6), (1, 3), (4, 4)]; v1t = (4, -1); a1t = ((7, 8), (11, 7))
t2 = [(2, 5), (4, 7), (5, 4)]; O2t = (6, 4)
t3 = [(7, 4), (10, 4), (10, 6)]; O3t = (6, 2)
t4 = [(1, 5), (3, 7), (4, 2)]; X4t = 5

def F1(p, v, ar, ans=False, sc=1.0):
    ex = (lambda g: tri_ans(g, trans(p, v), DEF)) if ans else ""
    return gridfig(12, 9, [(p, ABC, INK, FILL)], ex, arrow=ar, scale=sc)
def F2(p, O, ans=False, sc=1.0):
    ex = (lambda g: rot_guides(g, O, p, rot180(p, O)) + tri_ans(g, rot180(p, O), DEF)) if ans else ""
    return gridfig(12, 9, [(p, ABC, INK, FILL)], ex, O=O, scale=sc)
def F3(p, O, ans=False, sc=1.0):
    ex = (lambda g: rot_guides(g, O, p, rot90ccw(p, O)) + tri_ans(g, rot90ccw(p, O), DEF)) if ans else ""
    return gridfig(12, 9, [(p, ABC, INK, FILL)], ex, O=O, scale=sc)
def F4(p, x0, ans=False, sc=1.0):
    ex = (lambda g: tri_ans(g, refx(p, x0), DEF)) if ans else ""
    return gridfig(12, 8, [(p, ABC, INK, FILL)], ex, lineL=((x0, 0), (x0, 8)), scale=sc)

def side(text, fig):
    return f'<div>{text}</div><div class="fig">{fig}</div>'

def sym_fig(names1, names2, mid, seg, ans=False, sc=1.0):
    """直線ℓで対称移動した2つの三角形。seg＝結ぶ点の番号"""
    L1 = [(30, 30), (20, 95), (78, 82)]; X = 110
    L2 = [(2 * X - x, y) for x, y in L1]
    b = line((X, 10), (X, 118), RED, 2, "8 3 2 3") + T(X + 10, 18, "ℓ", 13, RED)
    b += poly(L1, FILL) + poly(L2, FILL)
    off = [(-10, -2), (-10, 10), (6, 14)]
    for p, n, o in zip(L1, names1, off): b += T(p[0] + o[0], p[1] + o[1], n, 12)
    for p, n, o in zip(L2, names2, off): b += T(p[0] - o[0], p[1] + o[1], n, 12)
    p, q = L1[seg], L2[seg]
    b += line(p, q, INK, 1.3, "4 3") + dot((X, p[1])) + T(X + 9, p[1] - 6, mid, 12)
    if ans: b += right_mark((X, p[1]), q, (X, 10), 8, RED)
    return svg(220, 125, b, sc)

def tile_fig(hi=None, lab=True, sc=1.0):
    """正方形を合同な8つの直角二等辺三角形に分けた図。hi={'ア':色}"""
    s0, x0, y0 = 62, 22, 14
    def P(x, y): return (x0 + x * s0, y0 + y * s0)
    A, B, C, D = P(0, 0), P(2, 0), P(2, 2), P(0, 2)
    Pp, Q, R, S, O = P(1, 0), P(2, 1), P(1, 2), P(0, 1), P(1, 1)
    tris = {"ア": (A, Pp, S), "イ": (O, Pp, S), "ウ": (Pp, B, Q), "エ": (O, Pp, Q),
            "オ": (Q, C, R), "カ": (O, Q, R), "キ": (R, D, S), "ク": (O, S, R)}
    b = ""
    for k, t in tris.items():
        col = (hi or {}).get(k, "#fff")
        b += poly(t, col, INK, 1.5)
    for k, t in tris.items():
        cx = sum(p[0] for p in t) / 3; cy = sum(p[1] for p in t) / 3
        b += T(cx, cy + 5, k, 14, BLUE)
    for p, n, o in [(A, "A", (-9, -3)), (B, "B", (9, -3)), (C, "C", (9, 12)), (D, "D", (-9, 12)), (Pp, "P", (0, -4)),
                    (Q, "Q", (10, 4)), (R, "R", (0, 15)), (S, "S", (-10, 4)), (O, "O", (9, -6))]:
        b += T(p[0] + o[0], p[1] + o[1], n, 12)
    return svg(170, 152, b, sc)

# ── 解説① ──
g = Grid(13, 7, 22)
ex1 = g.tri([(1, 5), (1, 2), (3, 2)], ABC) + g.arrow((5, 1), (8, 2)) + g.tri([(4, 6), (4, 3), (6, 3)], DEF, RED, RFILL)
ex1 += T(g.P(6.5, 0.4)[0], g.P(6.5, 0.4)[1] + 4, "右3・上1", 11, RED)
fig_t = g.svg(ex1, 1.3)
g2 = Grid(11, 8, 22); O = (5, 3)
src = [(7, 3), (9, 3), (9, 4)]; dst = rot90ccw(src, O)
ex2 = g2.tri(src, ABC) + rot_guides(g2, O, src, dst) + g2.tri(dst, DEF, RED, RFILL)
p = g2.P(*O); ex2 += dot(p, INK, 3.2) + T(p[0] - 9, p[1] + 14, "O", 12)
fig_r = g2.svg(ex2, 1.3)
g3 = Grid(11, 7, 22)
src3 = [(1, 5), (2, 2), (4, 3)]
ex3 = line(g3.P(5, 0), g3.P(5, 7), RED, 2, "8 3 2 3") + T(g3.P(5, 7)[0] + 9, g3.P(5, 7)[1] + 12, "ℓ", 13, RED)
ex3 += g3.tri(src3, ABC) + g3.tri(refx(src3, 5), DEF, RED, RFILL)
fig_s = g3.svg(ex3, 1.3)

E1 = f'''
<div class="goal"><b>本日の学習</b>　方眼の上で、<ruby>平行<rt>へいこう</rt></ruby>移動・<ruby>回転<rt>かいてん</rt></ruby>移動・<ruby>対称<rt>たいしょう</rt></ruby>移動した図をかける。移動の<ruby>性質<rt>せいしつ</rt></ruby>としきつめ図形の問題が解ける。</div>
<div class="box"><span class="t">これだけ覚える！</span>　方眼の問題は <b>頂点を1つずつ</b> 動かす → 点を3つ打ってから線で結ぶ。<b>マスを数える</b>のがすべて。</div>
<h2><span class="u">5章-6</span> 平行移動 … 矢印と同じだけずらす</h2>
<div class="row"><div class="fig" style="flex:0 0 auto">{fig_t}</div>
<div>{steps("矢印のマスを数える<br>→ <span class='r'>右3・上1</span>", "A・B・C を<br>それぞれ<br>右3・上1 動かす", "D・E・F を<br>線で結ぶ")}
<div class="hint" style="margin-top:6px">形も向きも変わらない。AD・BE・CF は全部 <b>平行で同じ長さ</b>。</div></div></div>
<h2><span class="u">5章-7</span> 回転移動 … O から「横○・たて○」を回す</h2>
<div class="row"><div class="fig" style="flex:0 0 auto">{fig_r}</div>
<div><table class="t1"><tr><th>回し方</th><th>O から見た点の位置</th><th>回したあと</th></tr>
<tr><td>反時計回り 90°</td><td>右 a・上 b</td><td class="r">左 b・上 a</td></tr>
<tr><td>時計回り 90°</td><td>右 a・上 b</td><td class="r">右 b・下 a</td></tr>
<tr><td>180°（点対称移動）</td><td>右 a・上 b</td><td class="r">左 a・下 b</td></tr></table>
<div style="font-size:10pt">例：A は O から「右2・上0」→ 反時計回り90° → 「左0・上2」が D。<br>B は「右4・上0」→ E は「上4」、C は「右4・上1」→ F は「左1・上4」。</div>
<div class="hint">180° は「O をはさんで反対側に同じだけ」。紙を回して確かめてもよい。</div></div></div>
'''

# ── 解説② ──
E2 = f'''
<h2><span class="u">5章-8</span> 対称移動 … 軸までのマスを数えて反対側へ</h2>
<div class="row"><div class="fig" style="flex:0 0 auto">{fig_s}</div>
<div>{steps("A から軸 ℓ まで<br>横に <span class='r'>4マス</span>", "ℓ の反対側へ<br>横に 4マス<br>→ D", "B・C も同じ<br>→ E・F を結ぶ")}
<div class="hint" style="margin-top:6px">図形は <b>裏返し</b> になる。A と D は ℓ から同じ距離。</div></div></div>
<h2><span class="u">5章-8</span> 移動の性質（記号で答える）</h2>
<table class="t1"><tr><th style="width:18%">移動</th><th>対応する点を結ぶ線分</th><th>例（△ABC → △DEF）</th></tr>
<tr><td>平行移動</td><td><b>平行</b>で、<b>長さが等しい</b></td><td>AD ∥ BE ∥ CF、AD＝BE＝CF</td></tr>
<tr><td>回転移動</td><td>中心 O からの<b>距離が等しい</b>。<b>回した角が等しい</b></td><td>OA＝OD、∠AOD＝∠BOE＝∠COF</td></tr>
<tr><td>対称移動</td><td>対称の軸と<b>垂直</b>に交わり、軸で<b>2等分</b>される（軸は<ruby>垂直二等分線<rt>すいちょくにとうぶんせん</rt></ruby>）</td><td>ℓ ⊥ AD、AP＝DP（P は AD と ℓ の交点）</td></tr></table>
<div class="row"><div class="fig" style="flex:0 0 auto">{sym_fig(ABC, DEF, "P", 0, ans=True)}</div>
<div class="ex"><span class="q">例題1　△ABC を直線ℓ について対称移動した図形が△DEF。AD と ℓ の交点を P とする。<br>(1) ℓ と AD の関係を記号で　(2) AP と長さが等しい線分</span><br>
<span class="ansl">答え</span><span class="ans">(1) ℓ ⊥ AD　(2) DP</span><div style="font-size:10pt">軸は AD の垂直二等分線 → 「垂直（⊥）」と「まん中（AP＝DP）」の2つ。</div></div></div>
'''
E3 = f'''
<h2><span class="u">5章-6・7・8</span> しきつめ図形 … 3つの移動を見分ける</h2>
<div class="row"><div class="fig" style="flex:0 0 auto">{tile_fig({"ア": "#DCEBF8", "カ": "#FBDADA", "ウ": "#FFF1C4"})}</div>
<div><div class="ex"><span class="q">例題2　正方形 ABCD を合同な8つの直角二等辺三角形に分けた。O は正方形の中心。</span>
<table class="t1"><tr><th>聞かれ方</th><th>見分けるコツ</th><th>ア の場合</th></tr>
<tr><td>平行移動</td><td><b>向きがまったく同じ</b>（直角の位置も同じ）</td><td class="r">カ</td></tr>
<tr><td>O を中心に回転移動</td><td>O からの距離が同じ所をくるっと回る</td><td class="r">ウ・オ・キ</td></tr>
<tr><td>直線 PR で対称移動</td><td>PR で折り返して重なる所</td><td class="r">ウ</td></tr></table></div>
<div class="miss"><span class="t">間違えやすい！</span>　ア → イ は「重なる」けれど、向きが逆（直角が反対）なので平行移動ではない（PS の中点を中心とする回転移動）。</div></div></div>
<div class="blue"><span class="t">入試のポイント</span>　北辰・定期テストでは「平行移動で重なる三角形」「回転の中心はどこか」「対称の軸を記号で」がよく出る。まず <b>向きが同じ → 平行</b>、<b>裏返し → 対称</b>、<b>回っている → 回転</b> の3つに分ける。</div>
'''

U = ["5章-6", "5章-7", "5章-7", "5章-8", "5章-8", "5章-6・7・8"]
Q = [
 ("△ABC を、矢印の方向に矢印の長さだけ平行移動した△DEF をかきなさい。", F1(q1, v1, a1_), "矢印は「右に何マス・上に何マス」か数える。", False),
 ("△ABC を、点 O を中心として 180° 回転移動（点対称移動）した△DEF をかきなさい。", F2(q2, O2), "O から A まで「左□・上□」→ 反対側へ「右□・下□」。", False),
 ("△ABC を、点 O を中心として反時計回りに 90° 回転移動した△DEF をかきなさい。", F3(q3, O3), "「右 a・上 b」→「左 b・上 a」。A は右2・上0。", False),
 ("△ABC を、直線ℓ を対称の軸として対称移動した△DEF をかきなさい。", F4(q4, X4), "A から ℓ まで横に何マスか数え、反対側へ同じだけ。", False),
 (side("△ABC を直線ℓ について対称移動した図形が△DEF。AD と ℓ の交点を P とする。<br>(1) ℓ と AD の関係を記号で表しなさい。<br>(2) AP と長さが等しい線分を答えなさい。", sym_fig(ABC, DEF, "P", 0, sc=0.62)), "", "軸は AD の垂直二等分線。", True),
 (side("正方形を合同な8つの三角形に分けた（O は中心）。<br>(1) ア を平行移動して重なる三角形<br>(2) ア を O を中心に回転移動して重なる三角形をすべて<br>(3) ア を直線 PR で対称移動して重なる三角形", tile_fig(sc=0.72)), "", "平行移動は「向きがまったく同じ」もの。", True),
]
def sdst(s, d): return "、".join(f"{n}({x},{y})" for n, (x, y) in zip(s, d))
QA = [
 ("右の赤い△DEF", steps("矢印を数える<br>→ 右3・上2", "A・B・C を<br>右3・上2 ずらす", "D・E・F を結ぶ"), "矢印の始まりの点に合わせて動かす × → 向きと長さだけを使う", F1(q1, v1, a1_, True, 1.0)),
 ("右の赤い△DEF", steps("A は O から<br>左4・上1", "反対側へ<br>右4・下1 → D", "B・C も同じ<br>→ E・F"), "O からの向きだけ逆にして、マスの数を変えてしまう × → 数は同じ", F2(q2, O2, True, 1.0)),
 ("右の赤い△DEF", steps("A：右2・上0 → D：上2<br>B：右5・上0 → E：上5", "C：右5・上2<br>→ F：左2・上5", "D・E・F を結ぶ"), "時計回りに回してしまう × → 反時計回りは「左・上」の向き", F3(q3, O3, True, 1.0)),
 ("右の赤い△DEF", steps("A から ℓ まで<br>右へ4マス", "ℓ から右へ 4マス<br>→ D", "B・C も同じ<br>→ E・F"), "そのまま平行移動 × → 対称移動は裏返しになる", F4(q4, X4, True, 1.0)),
 ("(1) ℓ ⊥ AD　(2) DP", steps("対称の軸は<br>AD の垂直二等分線", "垂直 → ℓ ⊥ AD", "まん中を通る<br>→ AP＝DP"), "ℓ ∥ AD × → 軸と対応する点を結ぶ線は「垂直」", sym_fig(ABC, DEF, "P", 0, True)),
 ("(1) カ　(2) ウ、オ、キ　(3) ウ", steps("(1) 直角の位置も<br>向きも同じ → カ", "(2) O から同じ<br>距離の三角形 → ウ・オ・キ", "(3) PR で折り返す<br>→ ウ"), "(1) でイ × → イは向きが逆", tile_fig({"ア": "#DCEBF8", "カ": "#FBDADA"}, sc=0.62)),
]
TT = [
 ("△ABC を、矢印の方向に矢印の長さだけ平行移動した△DEF をかきなさい。", F1(t1, v1t, a1t), False),
 ("△ABC を、点 O を中心として 180° 回転移動（点対称移動）した△DEF をかきなさい。", F2(t2, O2t), False),
 ("△ABC を、点 O を中心として反時計回りに 90° 回転移動した△DEF をかきなさい。", F3(t3, O3t), False),
 ("△ABC を、直線ℓ を対称の軸として対称移動した△DEF をかきなさい。", F4(t4, X4t), False),
 (side("△ABC を直線ℓ について対称移動した図形が△PQR。BQ と ℓ の交点を M とする。<br>(1) ℓ と BQ の関係を記号で表しなさい。<br>(2) BM と長さが等しい線分を答えなさい。", sym_fig(ABC, PQR, "M", 1, sc=0.62)), "", True),
 (side("確認問題⑥と同じ図で答えなさい。<br>(1) イ を平行移動して重なる三角形<br>(2) イ を O を中心に回転移動して重なる三角形をすべて<br>(3) イ を直線 QS で対称移動して重なる三角形", tile_fig(sc=0.72)), "", True),
]
TA = [
 ("右の赤い△DEF", steps("矢印 → 右4・下1", "A・B・C を右4・下1", "結ぶ"), "上へずらす × → 矢印は右下向き", F1(t1, v1t, a1t, True, 1.0)),
 ("右の赤い△DEF", steps("A：左4・上1<br>→ D：右4・下1", "B：左2・上3<br>→ E：右2・下3", "C：左1・上0<br>→ F：右1"), "O をこえないで止めてしまう × → O の反対側まで", F2(t2, O2t, True, 1.0)),
 ("右の赤い△DEF", steps("A：右1・上2<br>→ D：左2・上1", "B：右4・上2<br>→ E：左2・上4", "C：右4・上4<br>→ F：左4・上4"), "「右 a・上 b」→「左 b・上 a」の a と b を入れかえ忘れる", F3(t3, O3t, True, 1.0)),
 ("右の赤い△DEF", steps("A から ℓ まで右へ4", "ℓ から右へ4 → D", "B・C も同じ"), "軸からの距離をまちがえる → 1マスずつ数える", F4(t4, X4t, True, 1.0)),
 ("(1) ℓ ⊥ BQ　(2) QM", steps("軸は BQ の<br>垂直二等分線", "ℓ ⊥ BQ", "BM＝QM"), "(2) で BQ × → 半分の長さは QM", sym_fig(ABC, PQR, "M", 1, True)),
 ("(1) オ　(2) エ、カ、ク　(3) ク", steps("(1) 直角が右下・<br>同じ向き → オ", "(2) O に直角がある<br>三角形 → エ・カ・ク", "(3) QS で折り返す<br>→ ク"), "(1) でカ × → カは直角の向きがちがう", tile_fig({"イ": "#DCEBF8", "オ": "#FBDADA"}, sc=0.62)),
]
run(NAME, TITLE, U, [("解説①", E1), ("解説②", E2), ("解説③", E3)], Q, QA, [2, 4], TT, TA, [2, 4], [15, 15, 20, 15, 15, 20], tpage=[1, 1, 1, 2, 2, 3], lead="", qbreak=4, tbreak=4)
