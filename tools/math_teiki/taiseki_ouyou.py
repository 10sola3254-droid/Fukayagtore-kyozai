# 中1 6章-17〜21＋① 体積・表面積の応用（回転体・水の移しかえ・切り取った三角錐・円錐を転がす・表面積から高さ）
from kit import *
from g import *
import math

NAME = "kuukan-6-17-21-ouyou"
TITLE = "6章-17〜21＋① 体積・表面積の応用"
AXIS = 'stroke-dasharray="8 3 2 3"'

def step_shape(r1, h1, r2, h2, sc=1.0):
    k = 17; x0 = 40; yb = 160
    pts = [(x0, yb), (x0 + r1 * k, yb), (x0 + r1 * k, yb - h1 * k), (x0 + r2 * k, yb - h1 * k), (x0 + r2 * k, yb - (h1 + h2) * k), (x0, yb - (h1 + h2) * k)]
    b = line((x0, yb + 12), (x0, yb - (h1 + h2) * k - 14), RED, 1.6, "8 3 2 3") + T(x0 - 10, yb + 10, "ℓ", 13, RED)
    b += poly(pts, FILL)
    b += dim((x0, yb), (x0 + r1 * k, yb), f"{r1}cm", 14) + dim((x0 + r1 * k, yb), (x0 + r1 * k, yb - h1 * k), f"{h1}cm", 16)
    b += dim((x0, yb - (h1 + h2) * k), (x0 + r2 * k, yb - (h1 + h2) * k), f"{r2}cm", -14) + dim((x0 + r2 * k, yb - h1 * k), (x0 + r2 * k, yb - (h1 + h2) * k), f"{h2}cm", 16)
    return svg(x0 + r1 * k + 55, yb + 30, b, sc)

def rtri(ac, bc, sc=1.0):
    k = 18; C = (40, 130); A = (40, 130 - ac * k); B = (40 + bc * k, 130)
    b = poly([A, B, C], FILL) + right_mark(C, A, B, 8) + T(A[0] - 10, A[1] + 4, "A", 12) + T(B[0] + 9, B[1] + 4, "B", 12) + T(C[0] - 10, C[1] + 10, "C", 12)
    b += dim(C, A, f"{ac}cm", 18) + dim(C, B, f"{bc}cm", 16)
    return svg(B[0] + 30, 160, b, sc)

def cone_cyl(r, h, sc=1.0):
    k = 9; R = r * k; H = h * k; cx = 30 + R; top = 34
    b = path(f"M{cx - R},{top} L{cx},{top + H} L{cx + R},{top} Z", "#CFE4F7", INK, 1.6) + f'<ellipse cx="{cx}" cy="{top}" rx="{R}" ry="{R*0.25:.1f}" fill="#B9D7F2" stroke="{INK}" stroke-width="1.4"/>'
    b += line((cx, top), (cx + R, top), INK, 1.2) + dot((cx, top)) + T(cx + R / 2, top - R * 0.25 - 6, f"{r}cm", 11, BLUE, bg=True)
    b += dim((cx - R, top), (cx - R, top + H), f"{h}cm", 14) if False else line((cx - R - 10, top), (cx - R - 10, top + H), BLUE, 1.1, "3 2") + line((cx - R - 14, top), (cx - R - 6, top), BLUE, 1.2) + line((cx - R - 14, top + H), (cx - R - 6, top + H), BLUE, 1.2) + T(cx - R - 10, top + H / 2 + 4, f"{h}cm", 11, BLUE, bg=True)
    x2 = cx + R + 50 + R; yb = top + H; Hc = H * 0.75
    b += T(cx + R + 25, top + H / 2, "⇒", 18, RED)
    b += f'<rect x="{x2 - R}" y="{yb - Hc}" width="{2 * R}" height="{Hc}" fill="#fff" stroke="{INK}" stroke-width="1.4"/>'
    b += f'<rect x="{x2 - R}" y="{yb - H / 3}" width="{2 * R}" height="{H / 3}" fill="#CFE4F7"/><ellipse cx="{x2}" cy="{yb - H / 3}" rx="{R}" ry="{R*0.25:.1f}" fill="#B9D7F2" stroke="{INK}" stroke-width="1"/>'
    b += f'<ellipse cx="{x2}" cy="{yb}" rx="{R}" ry="{R*0.25:.1f}" fill="none" stroke="{INK}" stroke-width="1.4"/>'
    b += f'<ellipse cx="{x2}" cy="{yb - Hc}" rx="{R}" ry="{R*0.25:.1f}" fill="#fff" stroke="{INK}" stroke-width="1.4"/>'
    b += line((x2, yb - Hc), (x2 + R, yb - Hc), INK, 1.2) + T(x2 + R / 2, yb - Hc - R * 0.25 - 6, f"{r}cm", 11, BLUE, bg=True)
    b += line((x2 + R + 8, yb - H / 3), (x2 + R + 8, yb), RED, 1.2, "3 2") + T(x2 + R + 20, yb - H / 6 + 5, "？", 14, RED)
    return svg(x2 + R + 34, yb + 20, b, sc)

def cube_tet(a, sc=1.0):
    k = 30
    def P(x, y, z): return (30 + k * (x + 0.5 * y), 150 - k * (z + 0.4 * y))
    s = 3
    V = {"A": P(0, s, s), "B": P(0, 0, s), "C": P(s, 0, s), "D": P(s, s, s), "E": P(0, s, 0), "F": P(0, 0, 0), "G": P(s, 0, 0), "H": P(s, s, 0)}
    b = poly([V["A"], V["B"], V["D"]], "#FBDADA", "none", 0) + poly([V["A"], V["B"], V["E"]], "#F6C2C2", "none", 0)
    E = [("A", "B"), ("B", "C"), ("C", "D"), ("D", "A"), ("F", "G"), ("G", "H"), ("B", "F"), ("C", "G"), ("D", "H")]
    for p, q in E: b += line(V[p], V[q])
    for p, q in [("E", "F"), ("E", "H"), ("A", "E")]: b += line(V[p], V[q], INK, 1.3, "4 3")
    for p, q in [("B", "D"), ("B", "E"), ("D", "E")]: b += line(V[p], V[q], RED, 1.6, "4 3" if "E" in (p, q) else None)
    off = {"A": (-8, -4), "B": (-10, 4), "C": (8, -2), "D": (8, -4), "E": (-10, 8), "F": (-10, 12), "G": (8, 12), "H": (10, 6)}
    for n, p in V.items(): b += T(p[0] + off[n][0], p[1] + off[n][1], n, 12)
    b += dim(V["F"], V["G"], f"{a}cm", 14)
    return svg(190, 180, b, sc)

def cone_roll(r, l, sc=1.0):
    O = (100, 100); R = 80
    b = circle(O, R, "none", INK, 1.4, "5 3") + dot(O) + T(O[0] - 4, O[1] + 18, "O", 12)
    ang = math.radians(-20); base = (O[0] + R * math.cos(ang), O[1] + R * math.sin(ang))
    w = R * r / l; nx, ny = -math.sin(ang), math.cos(ang)
    q1 = (base[0] - nx * w, base[1] - ny * w)
    b += poly([O, base, q1], FILL)
    mx, my = (base[0] + q1[0]) / 2, (base[1] + q1[1]) / 2
    b += f'<ellipse cx="{mx:.1f}" cy="{my:.1f}" rx="{w / 2:.1f}" ry="{w * 0.22:.1f}" transform="rotate({math.degrees(ang) + 90:.1f} {mx:.1f} {my:.1f})" fill="#B9D7F2" stroke="{INK}" stroke-width="1.2"/>'
    b += dim(O, base, f"母線{l}cm", -14) + T(base[0] + 8, base[1] - w - 14, f"底面の半径{r}cm", 10, BLUE, "middle")
    return svg(220, 200, b, sc)

def cyl(r, sc=1.0, hlab="？"):
    cx, top, R, H = 70, 32, 45, 80
    b = f'<rect x="{cx - R}" y="{top}" width="{2 * R}" height="{H}" fill="{FILL}" stroke="none"/>'
    b += line((cx - R, top), (cx - R, top + H)) + line((cx + R, top), (cx + R, top + H))
    b += f'<ellipse cx="{cx}" cy="{top}" rx="{R}" ry="11" fill="#B9D7F2" stroke="{INK}" stroke-width="1.6"/>'
    b += path(f"M{cx - R},{top + H} A{R},11 0 0,0 {cx + R},{top + H}", "none") + path(f"M{cx - R},{top + H} A{R},11 0 0,1 {cx + R},{top + H}", "none", INK, 1.2, "4 3")
    b += line((cx, top), (cx + R, top)) + dot((cx, top)) + T(cx + R / 2, top - 15, f"{r}cm", 11, BLUE, bg=True)
    b += dim((cx + R, top), (cx + R, top + H), hlab, -16)
    return svg(150, 132, b, sc)

U = ["6章-20", "6章-20", "6章-19", "6章-19", "6章-17", "6章-21"]
E1 = f'''
<div class="goal"><b>本日の学習</b>　回転体の体積、水の移しかえ、立方体から切り取った三角錐、円錐を転がす問題、表面積から高さを求める問題が解ける。</div>
<div class="box"><span class="t">公式の確認</span>　柱の体積＝底面積×高さ　　錐の体積＝{fr("1", "3")}×底面積×高さ　　円の面積＝πr²</div>
<h2><span class="u">6章-20</span> 回転体の体積 … 円柱・円錐に分ける</h2>
<div class="row"><div class="fig" style="flex:0 0 auto">{step_shape(4, 3, 2, 3, 0.95)}</div>
<div class="ex" style="flex:1"><span class="q">例題1　右の図形を直線ℓ を軸として1回転させた立体の体積</span>
{steps("下の円柱<br>π×4×4×3＝48π", "上の円柱<br>π×2×2×3＝12π", "たして<br><span class='r'>60π</span> cm³")}
<div class="hint">軸から一番遠い所までが<b>半径</b>、軸にそった長さが<b>高さ</b>。段になっているときは、円柱を2つに分ける。</div></div></div>
<div class="row"><div class="fig" style="flex:0 0 auto">{rtri(4, 3, 0.95)}</div>
<div class="ex" style="flex:1"><span class="q">例題2　直角三角形 ABC を、辺 AC を軸に回した立体 P と、辺 BC を軸に回した立体 Q の体積</span>
{steps("P：半径 BC＝3、高さ AC＝4<br>" + fr("1", "3") + "×π×3×3×4＝<span class='r'>12π</span>", "Q：半径 AC＝4、高さ BC＝3<br>" + fr("1", "3") + "×π×4×4×3＝<span class='r'>16π</span>")}
<div class="miss"><span class="t">間違えやすい！</span>　軸を変えると、半径と高さが入れかわる → 体積も変わる。</div></div></div>
<h2><span class="u">6章-19</span> 水の移しかえ … 体積は変わらない</h2>
<div class="row"><div class="fig" style="flex:0 0 auto">{cone_cyl(6, 10, 0.85)}</div>
<div class="ex" style="flex:1"><span class="q">例題3　円錐の容器（半径 6cm、深さ 10cm）いっぱいの水を、半径 6cm の円柱の容器に移した。水の深さは？</span>
{steps("水＝" + fr("1", "3") + "×π×6×6×10<br>＝120π", "深さを x とおく<br>π×6×6×x＝120π<br>36π x＝120π", "x＝" + fr("120π", "36π") + "＝" + fr(cx("120", "10"), cx("36", "3")) + "<br>＝<span class='r'>" + fr("10", "3") + "</span> cm")}
<div class="hint">同じ底面・同じ高さなら、円錐は円柱の {fr("1", "3")}。だから深さも {fr("1", "3")}（10 の {fr("1", "3")}）。</div></div></div>
'''
E2 = f'''
<h2><span class="u">6章-19</span> 立方体から切り取った三角錐</h2>
<div class="row"><div class="fig" style="flex:0 0 auto">{cube_tet(6, 0.95)}</div>
<div class="ex" style="flex:1"><span class="q">例題4　1辺 6cm の立方体から、4点 A、B、D、E を頂点とする三角錐を切り取る。体積と、立方体の体積の何分のいくつか。</span>
{steps("底面 △ABD＝" + fr("6×6", "2") + "＝18<br>高さ AE＝6", "体積＝" + fr("1", "3") + "×18×6<br>＝<span class='r'>36</span> cm³", "立方体＝216<br>" + fr("36", "216") + "＝<span class='r'>" + fr("1", "6") + "</span>")}
<div class="box"><span class="t">これだけ覚える！</span>　立方体の角を切り取った三角錐は、いつも立方体の <b>{fr("1", "6")}</b>（{fr("1", "2")}×{fr("1", "3")}）。</div></div></div>
<h2><span class="u">6章-17</span> 円錐を転がす</h2>
<div class="row"><div class="fig" style="flex:0 0 auto">{cone_roll(4, 12, 0.95)}</div>
<div class="ex" style="flex:1"><span class="q">例題5　底面の半径 4cm、母線 12cm の円錐を、頂点 O を中心に転がす。もとの位置にもどるまでに何回転するか。また、側面のおうぎ形の中心角は？</span>
{steps("大きい円の周<br>2×π×12＝24π", "底面の円周<br>2×π×4＝8π", "回転数＝" + fr("24π", "8π") + "＝<span class='r'>3</span> 回転")}
<div style="font-size:10pt">中心角＝360°×{fr("半径", "母線")}＝360°×{fr("4", "12")}＝360°×{fr("1", "3")}＝<span class="r">120°</span></div>
<div class="hint">回転数＝{fr("母線", "半径")}、中心角＝360°×{fr("半径", "母線")}。この2つは逆の分数。</div></div></div>
<h2><span class="u">6章-21</span> 表面積から高さを求める</h2>
<div class="row"><div class="fig" style="flex:0 0 auto">{cyl(3, 0.9, "x cm")}</div>
<div class="ex" style="flex:1"><span class="q">例題6　底面の半径 3cm、表面積 48π cm² の円柱の高さ</span>
{steps("底面2つ<br>π×3×3×2＝18π", "側面＝48π－18π<br>＝30π", "側面＝円周×高さ<br>6π×x＝30π → x＝" + fr("30π", "6π") + "＝<span class='r'>5</span>")}
<div class="hint">側面の長方形の横の長さ＝底面の円周（2×π×3＝6π）。</div></div></div>
'''
Q = [
 ("右の図形を、直線ℓ を軸として1回転させてできる立体の体積を求めなさい。", step_shape(4, 3, 2, 3, 0.48), "円柱2つに分けて、たす。", True),
 ("∠C＝90° の直角三角形 ABC を、辺 AC を軸に回した立体 P と、辺 BC を軸に回した立体 Q の体積をそれぞれ求めなさい。", rtri(4, 3, 0.55), "P は半径 BC、Q は半径 AC の円錐。", True),
 ("円錐の容器（底面の半径 6cm、深さ 10cm）いっぱいの水を、底面の半径 6cm の円柱の容器に移した。水の深さを求めなさい。", cone_cyl(6, 10, 0.45), "水の体積は変わらない。深さを x とおく。", True),
 ("1辺 6cm の立方体から、4点 A、B、D、E を頂点とする三角錐を切り取る。<br>(1) 三角錐の体積　(2) 立方体の体積の何分のいくつか", cube_tet(6, 0.46), "底面 △ABD、高さ AE。", True),
 ("底面の半径 4cm、母線 12cm の円錐を、頂点 O を中心に転がす。<br>(1) もとの位置にもどるまでに何回転するか。<br>(2) 側面のおうぎ形の中心角を求めなさい。", cone_roll(4, 12, 0.4), "回転数＝" + fr("母線", "半径") + "。", True),
 ("底面の半径 3cm、表面積 48π cm² の円柱の高さを求めなさい。", cyl(3, 0.5), "表面積－底面2つ＝側面。側面＝円周×高さ。", True),
]
QA = [
 ("60π cm³", steps("下 π×4×4×3＝48π", "上 π×2×2×3＝12π", "48π＋12π＝60π"), "上の部分も半径 4 で計算 × → 上は半径 2", step_shape(4, 3, 2, 3, 0.5)),
 ("P 12π cm³、Q 16π cm³", steps("P " + fr("1", "3") + "×π×3²×4＝12π", "Q " + fr("1", "3") + "×π×4²×3＝16π"), fr("1", "3") + " をかけ忘れて 36π・48π ×", rtri(4, 3, 0.5)),
 (fr("10", "3") + " cm", steps("水＝" + fr("1", "3") + "×36π×10＝120π", "36π x＝120π", "x＝" + fr("120π", "36π") + "＝" + fr("10", "3")), "10 cm × → 円錐の水は円柱の " + fr("1", "3") + " だけ", cone_cyl(6, 10, 0.45)),
 ("(1) 36 cm³　(2) " + fr("1", "6"), steps("底面＝" + fr("6×6", "2") + "＝18", fr("1", "3") + "×18×6＝36", fr("36", "216") + "＝" + fr("1", "6")), "底面を 6×6＝36 × → 三角形なので 2 でわる", cube_tet(6, 0.5)),
 ("(1) 3 回転　(2) 120°", steps("回転数＝" + fr("2π×12", "2π×4") + "＝" + fr("12", "4") + "＝3", "中心角＝360°×" + fr("4", "12") + "＝120°"), "中心角を 360°×" + fr("12", "4") + " × → 分数が逆", cone_roll(4, 12, 0.45)),
 ("5 cm", steps("底面2つ＝18π", "側面＝48π－18π＝30π", "6π x＝30π → x＝5"), "底面を1つしか引かない × → 上と下の2つ", cyl(3, 0.55)),
]
TT = [
 ("右の図形を、直線ℓ を軸として1回転させてできる立体の体積を求めなさい。", step_shape(5, 2, 2, 4, 0.62), True),
 ("∠C＝90° の直角三角形 ABC を、辺 AC を軸に回した立体 P と、辺 BC を軸に回した立体 Q の体積をそれぞれ求めなさい。", rtri(6, 3, 0.62), True),
 ("円錐の容器（底面の半径 4cm、深さ 9cm）いっぱいの水を、底面の半径 4cm の円柱の容器に移した。水の深さを求めなさい。", cone_cyl(4, 9, 0.55), True),
 ("1辺 12cm の立方体から、4点 A、B、D、E を頂点とする三角錐を切り取る。<br>(1) 三角錐の体積　(2) 立方体の体積の何分のいくつか", cube_tet(12, 0.6), True),
 ("底面の半径 3cm、母線 12cm の円錐を、頂点 O を中心に転がす。<br>(1) もとの位置にもどるまでに何回転するか。<br>(2) 側面のおうぎ形の中心角を求めなさい。", cone_roll(3, 12, 0.55), True),
 ("底面の半径 4cm、表面積 72π cm² の円柱の高さを求めなさい。", cyl(4, 0.62), True),
]
TA = [
 ("66π cm³", steps("下 π×5×5×2＝50π", "上 π×2×2×4＝16π", "50π＋16π＝66π"), "高さを逆にする × → 図の長さを確かめる", step_shape(5, 2, 2, 4, 0.5)),
 ("P 18π cm³、Q 36π cm³", steps("P " + fr("1", "3") + "×π×3²×6＝18π", "Q " + fr("1", "3") + "×π×6²×3＝36π"), "P と Q を同じと考える ×", rtri(6, 3, 0.5)),
 ("3 cm", steps("水＝" + fr("1", "3") + "×16π×9＝48π", "16π x＝48π", "x＝" + fr("48π", "16π") + "＝3"), "9 cm ×", cone_cyl(4, 9, 0.45)),
 ("(1) 288 cm³　(2) " + fr("1", "6"), steps("底面＝" + fr("12×12", "2") + "＝72", fr("1", "3") + "×72×12＝288", fr("288", "1728") + "＝" + fr("1", "6")), fr("1", "3") + " をかけ忘れ ×", cube_tet(12, 0.5)),
 ("(1) 4 回転　(2) 90°", steps("回転数＝" + fr("12", "3") + "＝4", "中心角＝360°×" + fr("3", "12") + "＝90°"), "分数を逆にする ×", cone_roll(3, 12, 0.45)),
 ("5 cm", steps("底面2つ＝π×4×4×2＝32π", "側面＝72π－32π＝40π", "8π x＝40π → x＝5"), "側面の横を 4π × → 円周は 2×π×4＝8π", cyl(4, 0.55)),
]
run(NAME, TITLE, U, [("解説①", E1), ("解説②", E2)], Q, QA, [2, 4], TT, TA, [2, 4], [15, 20, 15, 15, 20, 15], tpage=[1, 1, 1, 2, 2, 2], lead="", qbreak=4, tbreak=4)
