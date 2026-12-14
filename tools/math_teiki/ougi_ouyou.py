# 中1 6章-15＋② おうぎ形の応用（色のついた部分の面積・周の長さ）
from kit import *
from g import *
import math

NAME = "ougigata-6-15-ouyou"
TITLE = "6章-15＋② おうぎ形の応用（色の部分の面積・周）"
U1 = "6章-15＋②"
SH = "#9CC3E6"

def sector(rl, al, deg, sc=1.0, color=FILL):
    r = 95; O = (max(30, 20 - r * math.cos(math.radians(deg))), 120)
    b = arcpath(O[0], O[1], r, 0, deg, INK, 1.6, fill=color, sector=True)
    b += dot(O) + T(O[0] - 10, O[1] + 4, "O", 11) + angle_arc(O, 0, deg, 16, RED, al)
    b += dim(O, (O[0] + r, O[1]), rl, 16)
    return svg(O[0] + r + 15, 150, b, sc)

def ring(R, rr, Rl, rl, deg, sc=1.0):
    r1 = 105; r2 = 105 * rr / R; O = (max(30, 20 - r1 * math.cos(math.radians(deg))), 125)
    b = arcpath(O[0], O[1], r1, 0, deg, INK, 1.6, fill=SH, sector=True) + arcpath(O[0], O[1], r2, 0, deg, INK, 1.6, fill="#fff", sector=True)
    b += dot(O) + T(O[0] - 10, O[1] + 4, "O", 11) + angle_arc(O, 0, deg, 12, RED, f"{deg}°")
    b += dim(O, (O[0] + r2, O[1]), rl, 14) + dim(O, (O[0] + r1, O[1]), Rl, 32)
    return svg(O[0] + r1 + 15, 168, b, sc)

def sq_quarter(l, sc=1.0):
    x0, y0, s = 42, 15, 110
    A, B, C, D = (x0, y0), (x0, y0 + s), (x0 + s, y0 + s), (x0 + s, y0)
    b = poly([A, B, C, D], SH) + arcpath(B[0], B[1], s, 0, 90, INK, 1.6, fill="#fff", sector=True)
    b += T(A[0] - 8, A[1] + 2, "A", 11) + T(B[0] - 8, B[1] + 6, "B", 11) + T(C[0] + 8, C[1] + 6, "C", 11) + T(D[0] + 8, D[1] + 2, "D", 11)
    b += dim(B, C, l, 16) + dim(B, A, l, -16)
    return svg(175, 160, b, sc)

def leaf(l, sc=1.0):
    x0, y0, s = 42, 15, 110
    A, B, C, D = (x0, y0), (x0, y0 + s), (x0 + s, y0 + s), (x0 + s, y0)
    b = poly([A, B, C, D], "#fff")
    b += path(f"M{A[0]},{A[1]} A{s},{s} 0 0,1 {C[0]},{C[1]} A{s},{s} 0 0,1 {A[0]},{A[1]} Z", SH, INK, 1.6)
    b += T(A[0] - 8, A[1] + 2, "A", 11) + T(B[0] - 8, B[1] + 6, "B", 11) + T(C[0] + 8, C[1] + 6, "C", 11) + T(D[0] + 8, D[1] + 2, "D", 11)
    b += dim(B, C, l, 16) + dim(B, A, l, -16)
    return svg(175, 160, b, sc)

def leaf_explain():
    x0, y0, s = 20, 15, 90
    A, B, C, D = (x0, y0), (x0, y0 + s), (x0 + s, y0 + s), (x0 + s, y0)
    b = poly([A, B, C, D], "#fff") + arcpath(B[0], B[1], s, 0, 90, INK, 1.4, fill="#FFE9B3", sector=True) + poly([A, B, C], "#fff")
    b += path(f"M{A[0]},{A[1]} A{s},{s} 0 0,1 {C[0]},{C[1]} L{A[0]},{A[1]} Z", SH, INK, 1.4)
    b += T(x0 + s / 2 - 8, y0 + s / 2 + 18, "半分", 11, BLUE)
    return svg(130, 125, b)

def semis(dl, sl, sc=1.0):
    O = (110, 110); R = 95
    b = path(f"M{O[0]-R},{O[1]} A{R},{R} 0 0,1 {O[0]+R},{O[1]} Z", SH, INK, 1.6)
    r = R / 2
    b += path(f"M{O[0]-R},{O[1]} A{r},{r} 0 0,1 {O[0]},{O[1]} Z", "#fff", INK, 1.4)
    b += path(f"M{O[0]},{O[1]} A{r},{r} 0 0,1 {O[0]+R},{O[1]} Z", "#fff", INK, 1.4)
    b += dim((O[0] - R, O[1]), (O[0] + R, O[1]), dl, 32) + dim((O[0] - R, O[1]), (O[0], O[1]), sl, 14)
    return svg(220, 160, b, sc)

E1 = f'''
<div class="goal"><b>本日の学習</b>　おうぎ形を組み合わせた図形の、色のついた部分の面積と周の長さを求められる。</div>
<div class="box"><span class="t">まず公式（6章-15）</span>　半径 r、中心角 a° のおうぎ形 →　<b>弧の長さ＝2πr×{fr("a", "360")}</b>　　<b>面積＝πr²×{fr("a", "360")}</b></div>
<h2><span class="u">{U1}</span> 周の長さ … 半径2本をたし忘れない</h2>
<div class="row"><div class="fig" style="flex:0 0 auto">{sector("6cm", "120°", 120)}</div>
<div class="ex" style="flex:1"><span class="q">例題1　半径 6cm、中心角 120° のおうぎ形の周の長さ</span>
{steps("弧＝2×π×6×" + fr("120", "360") + "<br>＝12π×" + fr("1", "3") + "＝<span class='r'>4π</span>", "半径2本<br>6＋6＝<span class='r'>12</span>", "周＝<span class='r'>4π＋12</span>（cm）")}
<div class="miss"><span class="t">間違えやすい！</span>　弧の長さ 4π だけを答える ×。<b>周＝弧＋半径＋半径</b>。4π＋12 はこれ以上まとめられない。</div></div></div>
<h2><span class="u">{U1}</span> 色の部分の面積 … 「大きい形 － 白い形」</h2>
<div class="row"><div class="fig" style="flex:0 0 auto">{ring(9, 3, "9cm", "3cm", 120)}</div>
<div class="ex" style="flex:1"><span class="q">例題2　半径 9cm、中心角 120° のおうぎ形から、半径 3cm の同じ中心角のおうぎ形を切り取った（色の部分）。面積は？</span>
{steps("大＝π×9×9×" + fr("1", "3") + "<br>＝81π×" + fr("1", "3") + "＝27π", "小＝π×3×3×" + fr("1", "3") + "<br>＝3π", "27π－3π<br>＝<span class='r'>24π</span>（cm²）")}
<div class="hint">{fr("120", "360")} は 0 を消して {fr("12", "36")} → 12 でわって {fr("1", "3")}。</div></div></div>
<div class="row"><div class="fig" style="flex:0 0 auto">{sq_quarter("10cm", 0.95)}</div>
<div class="ex" style="flex:1"><span class="q">例題3　1辺 10cm の正方形と、B を中心とする半径 10cm のおうぎ形。色の部分の面積は？</span>
{steps("正方形＝10×10＝100", "おうぎ形＝π×10×10×" + fr("90", "360") + "<br>＝100π×" + fr("1", "4") + "＝25π", "100－25π（cm²）")}
<div class="hint">数と π の項はまとめられない → 「100－25π」が答え。</div></div></div>
'''
E2 = f'''
<h2><span class="u">{U1}</span> 葉っぱの形 … 「おうぎ形－三角形」を2つ分</h2>
<div class="row"><div class="fig" style="flex:0 0 auto">{leaf("4cm")}</div>
<div class="fig" style="flex:0 0 auto">{leaf_explain()}</div>
<div class="ex" style="flex:1"><span class="q">例題4　1辺 4cm の正方形の中に、B と D を中心とする半径 4cm のおうぎ形。重なった色の部分は？</span>
{steps("おうぎ形＝π×4×4×" + fr("1", "4") + "<br>＝4π", "三角形 ABC＝" + fr("4×4", "2") + "＝8", "半分＝4π－8<br>2つ分＝<span class='r'>8π－16</span>")}
</div></div>
<div class="box"><span class="t">これだけ覚える！</span>　葉っぱの形は、対角線 AC で<b>半分に分ける</b> → 半分は「おうぎ形 － 直角二等辺三角形」→ <b>2倍</b>。</div>
<h2><span class="u">{U1}</span> 半円の組み合わせ</h2>
<div class="row"><div class="fig" style="flex:0 0 auto">{semis("12cm", "6cm")}</div>
<div class="ex" style="flex:1"><span class="q">例題5　直径 12cm の半円の中に、直径 6cm の半円が2つ。色の部分の面積と周の長さは？</span>
{steps("大きい半円<br>半径6 → π×6×6×" + fr("1", "2") + "＝18π", "小さい半円1つ<br>半径3 → π×3×3×" + fr("1", "2") + "＝" + fr("9", "2") + "π", "面積＝18π－" + fr("9", "2") + "π×2<br>＝18π－9π＝<span class='r'>9π</span>")}
<div style="font-size:10pt">周＝大きい弧（12π×{fr("1", "2")}＝6π）＋ 小さい弧2つ（6π×{fr("1", "2")}×2＝6π）＝<span class="r">12π</span> cm</div></div></div>
<div class="miss"><span class="t">間違えやすい！</span>　半円の面積で <b>直径をそのまま半径</b>に使う × → まず半分にする。周の長さでは、白い半円との<b>境目の弧も周</b>に入る。</div>
<div class="blue"><span class="t">入試のポイント</span>　北辰・定期テストでは「色の部分の面積」「周の長さ」がセットで出る。<b>たす形・ひく形</b>に分けてから計算する。</div>
'''
U = [U1] * 6
Q = [
 ("半径 6cm、中心角 120° のおうぎ形の、周の長さを求めなさい。", sector("6cm", "120°", 120, 0.7), "周＝弧＋半径2本。", True),
 ("半径 9cm、中心角 120° のおうぎ形から、半径 3cm の同じ中心角のおうぎ形を切り取った。色の部分の面積を求めなさい。", ring(9, 3, "9cm", "3cm", 120, 0.62), "大きいおうぎ形－小さいおうぎ形。", True),
 ("1辺 10cm の正方形 ABCD と、B を中心とする半径 10cm のおうぎ形。色の部分の面積を求めなさい。", sq_quarter("10cm", 0.62), "正方形－おうぎ形（中心角90°）。", True),
 ("1辺 4cm の正方形 ABCD の中に、B と D を中心とする半径 4cm のおうぎ形をかいた。重なった色の部分の面積を求めなさい。", leaf("4cm", 0.62), "AC で半分に。半分＝おうぎ形－三角形。", True),
 ("③ の図で、色の部分の周の長さを求めなさい。", sq_quarter("10cm", 0.5), "周＝辺 AD・DC ＋ 弧 AC。", True),
 ("直径 12cm の半円の中に、直径 6cm の半円を2つかいた。色の部分の面積を求めなさい。", semis("12cm", "6cm", 0.6), "大きい半円－小さい半円2つ。", True),
]
QA = [
 ("4π＋12（cm）", steps("弧＝12π×" + fr("120", "360") + "＝12π×" + fr("1", "3") + "＝4π", "半径2本＝12", "4π＋12"), "4π だけ × → 半径2本をたす", sector("6cm", "120°", 120, 0.55)),
 ("24π cm²", steps("大＝81π×" + fr("1", "3") + "＝27π", "小＝9π×" + fr("1", "3") + "＝3π", "27π－3π＝24π"), "半径を 9－3＝6 にして計算 × → 大－小でひく", ring(9, 3, "9cm", "3cm", 120, 0.5)),
 ("100－25π（cm²）", steps("正方形＝100", "おうぎ形＝100π×" + fr("1", "4") + "＝25π", "100－25π"), "75π × → 100 と 25π はひけない", sq_quarter("10cm", 0.5)),
 ("8π－16（cm²）", steps("おうぎ形＝16π×" + fr("1", "4") + "＝4π", "三角形＝" + fr("4×4", "2") + "＝8", "(4π－8)×2＝8π－16"), "4π－8 で止める × → 2つ分", leaf("4cm", 0.5)),
 ("20＋5π（cm）", steps("辺 AD＋DC<br>＝10＋10＝20", "弧 AC＝20π×" + fr("1", "4") + "＝5π", "20＋5π"), "半径の辺 AB・BC をたす × → 色の部分のまわりだけ", sq_quarter("10cm", 0.5)),
 ("9π cm²", steps("大＝36π×" + fr("1", "2") + "＝18π", "小1つ＝9π×" + fr("1", "2") + "＝" + fr("9", "2") + "π", "18π－" + fr("9", "2") + "π×2＝9π"), "小さい半円の半径を 6 × → 直径6 なので半径3", semis("12cm", "6cm", 0.5)),
]
TT = [
 ("半径 9cm、中心角 80° のおうぎ形の、周の長さを求めなさい。", sector("9cm", "80°", 80, 0.7), True),
 ("半径 10cm、中心角 90° のおうぎ形から、半径 4cm の同じ中心角のおうぎ形を切り取った。色の部分の面積を求めなさい。", ring(10, 4, "10cm", "4cm", 90, 0.62), True),
 ("1辺 8cm の正方形 ABCD と、B を中心とする半径 8cm のおうぎ形。色の部分の面積を求めなさい。", sq_quarter("8cm", 0.62), True),
 ("1辺 6cm の正方形 ABCD の中に、B と D を中心とする半径 6cm のおうぎ形をかいた。重なった色の部分の面積を求めなさい。", leaf("6cm", 0.62), True),
 ("③ の図で、色の部分の周の長さを求めなさい。", sq_quarter("8cm", 0.5), True),
 ("直径 16cm の半円の中に、直径 8cm の半円を2つかいた。色の部分の面積を求めなさい。", semis("16cm", "8cm", 0.6), True),
]
TA = [
 ("4π＋18（cm）", steps("弧＝18π×" + fr("80", "360") + "＝18π×" + fr("2", "9") + "＝4π", "半径2本＝18", "4π＋18"), "4π だけ × → 半径2本をたす", sector("9cm", "80°", 80, 0.55)),
 ("21π cm²", steps("大＝100π×" + fr("1", "4") + "＝25π", "小＝16π×" + fr("1", "4") + "＝4π", "25π－4π＝21π"), "半径 10－4＝6 で計算 ×", ring(10, 4, "10cm", "4cm", 90, 0.5)),
 ("64－16π（cm²）", steps("正方形＝64", "おうぎ形＝64π×" + fr("1", "4") + "＝16π", "64－16π"), "48π × → まとめられない", sq_quarter("8cm", 0.5)),
 ("18π－36（cm²）", steps("おうぎ形＝36π×" + fr("1", "4") + "＝9π", "三角形＝" + fr("6×6", "2") + "＝18", "(9π－18)×2＝18π－36"), "2倍し忘れ ×", leaf("6cm", 0.5)),
 ("16＋4π（cm）", steps("辺 AD＋DC＝16", "弧 AC＝16π×" + fr("1", "4") + "＝4π", "16＋4π"), "辺を4本たす × → 色の部分のまわりだけ", sq_quarter("8cm", 0.5)),
 ("16π cm²", steps("大＝64π×" + fr("1", "2") + "＝32π", "小1つ＝16π×" + fr("1", "2") + "＝8π", "32π－8π×2＝16π"), "半径を直径のまま ×", semis("16cm", "8cm", 0.5)),
]
run(NAME, TITLE, U, [("解説①", E1), ("解説②", E2)], Q, QA, [2, 4], TT, TA, [2, 4], [15, 15, 15, 20, 15, 20], tpage=[1, 1, 1, 2, 1, 2], lead="", qbreak=4, tbreak=4)
