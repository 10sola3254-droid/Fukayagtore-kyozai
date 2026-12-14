# 中1 6章-15＋① 円の用語（弧・弦・接線）と円の周・面積
from kit import *
from g import *

NAME = "en-6-15-yougo-shu-menseki"
TITLE = "6章-15＋① 円の用語と円の周・面積"
U1 = "6章-15＋①"

def term_fig(labels, sc=1.0):
    """labels: 弧/弦/中心角/接線/接点 → ア〜オ"""
    O = (95, 80); r = 55
    A = pt(*O, r, 150); B = pt(*O, r, 70); P = pt(*O, r, -60)
    b = circle(O, r) + dot(O) + T(O[0] - 4, O[1] + 16, "O", 12)
    b += arcpath(O[0], O[1], r, 70, 150, "#2E75B6", 4)
    b += line(A, B, INK, 1.6) + line(O, A, INK, 1.2) + line(O, B, INK, 1.2) + angle_arc(O, 70, 150, 14, "#C07000")
    u = ((P[0] - O[0]) / r, (P[1] - O[1]) / r); v = (-u[1], u[0])
    l1 = (P[0] + v[0] * 70, P[1] + v[1] * 70); l2 = (P[0] - v[0] * 70, P[1] - v[1] * 70)
    b += line(l1, l2, INK, 1.6) + line(O, P, INK, 1.2, "4 3") + dot(P)
    b += T(A[0] - 8, A[1] - 2, "A", 12) + T(B[0] + 4, B[1] - 6, "B", 12) + T(P[0] + 10, P[1] + 2, "P", 12) + T(l1[0] + 2, l1[1] + 14, "ℓ", 12)
    cm = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
    pos = {"弧": (pt(*O, r + 16, 112)), "弦": (O[0] - r - 2, O[1] - r + 2), "中心角": (O[0] - 4, O[1] + 34),
           "接線": (l2[0] - 6, l2[1] - 8), "接点": (P[0] + 4, P[1] + 22)}
    lead = {"弦": cm, "中心角": pt(*O, 9, 110)}
    for k, s in labels.items():
        x, y = pos[k]
        if k in lead:
            b += line((x + (14 if k == "弦" else 0), y + (4 if k == "弦" else -10)), lead[k], RED, 1, "2 2")
        b += T(x, y + 4, s, 13, RED)
    return svg(200, 165, b, sc)

def tan_fig(ang_lab, sc=1.0):
    O = (60, 70); r = 42; P = (60, 112)
    A = (170, 112)
    b = circle(O, r) + dot(O) + T(O[0] - 10, O[1] + 4, "O", 12) + line(O, P) + line((10, 112), (200, 112)) + dot(P) + dot(A)
    b += line(O, A, INK, 1.4) + T(P[0], P[1] + 16, "P", 12) + T(A[0], A[1] + 16, "A", 12) + T(205, 108, "ℓ", 12, a="end")
    b += angle_arc(A, 157, 180, 26, RED, ang_lab)
    return svg(210, 135, b, sc)

def circ_fig(r_lab, diam=False, sc=1.0):
    O = (70, 62); r = 48
    b = circle(O, r, FILL) + dot(O) + T(O[0] - 8, O[1] + 4, "O", 11)
    if diam:
        b += line((O[0] - r, O[1]), (O[0] + r, O[1])) + dim((O[0] - r, O[1] + 14), (O[0] + r, O[1] + 14), r_lab, -12)
    else:
        b += line(O, (O[0] + r, O[1])) + dim(O, (O[0] + r, O[1]), r_lab, -16)
    return svg(140, 130, b, sc)

pi = "π"
E1 = f'''
<div class="goal"><b>本日の学習</b>　円の<ruby>弧<rt>こ</rt></ruby>・<ruby>弦<rt>げん</rt></ruby>・<ruby>接線<rt>せっせん</rt></ruby>などの用語がわかる。円の周の長さと面積を π を使って求められる。</div>
<h2><span class="u">{U1}</span> 円の用語（記号で書けるように）</h2>
<div class="row"><div class="fig" style="flex:0 0 auto">{term_fig({"弧": "弧AB", "弦": "弦AB", "中心角": "中心角", "接線": "接線", "接点": "接点"}, 1.15)}</div>
<div><table class="t1"><tr><th>用語</th><th>意味</th><th>書き方</th></tr>
<tr><td><b>弧</b> AB</td><td>円周の A から B までの部分</td><td class="r">⌒AB</td></tr>
<tr><td><b>弦</b> AB</td><td>円周上の2点を結んだ線分</td><td>弦 AB</td></tr>
<tr><td><b>おうぎ形</b></td><td>2つの半径と弧で囲まれた形</td><td>―</td></tr>
<tr><td><b>中心角</b></td><td>おうぎ形の2つの半径がつくる角</td><td>∠AOB</td></tr>
<tr><td><b>接線</b>・<b>接点</b></td><td>円と1点だけで交わる直線／その点</td><td>ℓ、P</td></tr></table>
<div class="box"><span class="t">これだけ覚える！</span>　<b>接線は、接点を通る半径に垂直</b>　→　ℓ ⊥ OP（∠OPℓ＝90°）</div>
<div class="hint">いちばん長い弦は<b>直径</b>（中心 O を通る弦）。</div></div></div>
<div class="ex"><span class="q">例題1　直線ℓ は点 P で円 O に接している。ℓ 上の点 A について ∠OAP＝30° のとき、∠AOP を求めなさい。</span>
<div class="row"><div class="fig" style="flex:0 0 auto">{tan_fig("30°", 0.95)}</div>
<div>{steps("接線と半径は垂直<br>→ ∠OPA＝<span class='r'>90°</span>", "三角形の角の和は 180°", "180°－90°－30°<br>＝<span class='r'>60°</span>")}
<span class="ansl">答え</span><span class="ans">60°</span></div></div></div>
'''
E2 = f'''
<h2><span class="u">{U1}</span> 円の周の長さと面積（π を使う）</h2>
<div class="box"><span class="t">公式</span>　半径を r とすると　<b>周の長さ＝2×π×r＝2πr</b>　　<b>面積＝π×r×r＝πr²</b><br>
<span style="font-size:10pt">π（パイ）は円周率 3.14…のこと。答えは <b>数 → π → 文字</b> の順に書く（8π、πr²）。単位は 長さ cm、面積 cm²。</span></div>
<div class="row"><div class="fig" style="flex:0 0 auto">{circ_fig("4cm")}</div>
<div class="ex" style="flex:1"><span class="q">例題2　半径 4cm の円の周の長さと面積</span>
{steps("周＝2×π×4<br>＝<span class='r'>8π</span> cm", "面積＝π×4×4<br>＝<span class='r'>16π</span> cm²")}
<div class="miss"><span class="t">間違えやすい！</span>　面積で π×4×2＝8π ×　→ <b>r×r</b>（4×4）。</div></div></div>
<div class="row"><div class="fig" style="flex:0 0 auto">{circ_fig("10cm", True)}</div>
<div class="ex" style="flex:1"><span class="q">例題3　直径 10cm の円の周の長さと面積</span>
{steps("直径 10 → 半径は<br>半分の <span class='r'>5</span>cm", "周＝2×π×5<br>＝<span class='r'>10π</span> cm", "面積＝π×5×5<br>＝<span class='r'>25π</span> cm²")}
<div class="hint">直径のときは、まず <b>半分にして半径</b>。周は「直径×π」でもよい。</div></div></div>
<div class="ex"><span class="q">例題4　周の長さが 20π cm の円の半径と面積</span>
{steps("半径を r とおく<br>2×π×r＝20π<br>→ 2π r＝20π", "r の前の 2π をかくして<br>r＝" + fr("20π", "2π") + "＝" + fr(cx("20π", "10"), cx("2π")) + "＝<span class='r'>10</span>", "面積＝π×10×10<br>＝<span class='r'>100π</span> cm²")}
<div class="hint">「周 → 半径」は方程式。r の前の数（2π）でわる（分数にして約分）。</div></div>
<div class="blue"><span class="t">入試のポイント</span>　用語（弧・弦・接線）と「接線⊥半径」は、角度や作図の問題の土台。周と面積は、おうぎ形の計算でそのまま使う。</div>
'''
U = [U1] * 6
Q = [
 ("右の図で、ア〜オにあてはまる言葉を答えなさい（A、B、P は円周上の点、ℓ は P で円に接する直線）。<br>ア 太い曲線　イ 線分 AB　ウ ∠AOB　エ 直線ℓ　オ 点 P", term_fig({"弧": "ア", "弦": "イ", "中心角": "ウ", "接線": "エ", "接点": "オ"}, 0.62), "曲線は「弧」、2点を結ぶ線分は「弦」。", True),
 ("次の問いに答えなさい。<br>(1) 円周上の点 A から B までの円周の部分を、記号を使って表しなさい。<br>(2) 円周上の2点を結んだ線分を何というか。<br>(3) 円の弦のうち、いちばん長いものを何というか。", "", "(3) 中心 O を通る弦。", True),
 ("直線ℓ は点 P で円 O に接している。<br>(1) ℓ と OP の関係を、記号を使って表しなさい。<br>(2) ℓ 上の点 A について ∠OAP＝40° のとき、∠AOP を求めなさい。", tan_fig("40°", 0.7), "接線は接点を通る半径に垂直。", True),
 ("半径 6cm の円の、周の長さと面積を求めなさい。", circ_fig("6cm", sc=0.8), "周＝2×π×r、面積＝π×r×r。", True),
 ("直径 10cm の円の、周の長さと面積を求めなさい。", circ_fig("10cm", True, 0.8), "まず半径を出す（直径の半分）。", True),
 ("周の長さが 18π cm の円の、半径と面積を求めなさい。", "", "2×π×r＝18π の方程式。", True),
]
QA = [
 ("ア 弧（⌒AB）　イ 弦　ウ 中心角　エ 接線　オ 接点", steps("曲線 → 弧<br>線分 → 弦", "半径2本の角<br>→ 中心角", "1点で交わる直線<br>→ 接線、その点 → 接点"), "ア を「円周」× → 円周の一部分は弧", term_fig({"弧": "ア", "弦": "イ", "中心角": "ウ", "接線": "エ", "接点": "オ"}, 0.6)),
 ("(1) ⌒AB　(2) 弦　(3) 直径", steps("(1) 弧は ⌒ をつける", "(2) 2点を結ぶ線分 → 弦", "(3) 中心を通る弦 → 直径"), "(1) 弧AB と AB を逆に × → ⌒ は AB の上に書く"),
 ("(1) ℓ ⊥ OP　(2) 50°", steps("接線 ⊥ 半径<br>→ ∠OPA＝90°", "180°－90°－40°", "＝50°"), "∠OPA を 40° と考える × → 接点の角は 90°", tan_fig("40°", 0.7)),
 ("周 12π cm、面積 36π cm²", steps("周＝2×π×6＝12π", "面積＝π×6×6＝36π"), "面積を π×6×2＝12π × → 6×6"),
 ("周 10π cm、面積 25π cm²", steps("半径＝10 の半分＝5", "周＝2×π×5＝10π", "面積＝π×5×5＝25π"), "面積を π×10×10 × → 半径は 5"),
 ("半径 9cm、面積 81π cm²", steps("2π r＝18π", "r＝" + fr("18π", "2π") + "＝9", "面積＝π×9×9＝81π"), "半径を 18 × → 2π でわる"),
]
TT = [
 ("右の図で、ア〜オにあてはまる言葉を答えなさい（A、B、P は円周上の点、ℓ は P で円に接する直線）。", term_fig({"弧": "エ", "弦": "ウ", "中心角": "イ", "接線": "オ", "接点": "ア"}, 0.7), True),
 ("次の問いに答えなさい。<br>(1) 円の2つの半径と弧で囲まれた図形を何というか。<br>(2) (1) の図形で、2つの半径がつくる角を何というか。<br>(3) 円周上の点 C から D までの円周の部分を、記号を使って表しなさい。", "", True),
 ("直線ℓ は点 P で円 O に接している。<br>(1) ℓ と OP の関係を、記号を使って表しなさい。<br>(2) ℓ 上の点 A について ∠OAP＝35° のとき、∠AOP を求めなさい。", tan_fig("35°", 0.8), True),
 ("半径 5cm の円の、周の長さと面積を求めなさい。", circ_fig("5cm", sc=0.8), True),
 ("直径 14cm の円の、周の長さと面積を求めなさい。", circ_fig("14cm", True, 0.8), True),
 ("周の長さが 16π cm の円の、半径と面積を求めなさい。", "", True),
]
TA = [
 ("ア 接点　イ 中心角　ウ 弦　エ 弧　オ 接線", steps("点 P → 接点", "∠AOB → 中心角", "線分 AB → 弦、曲線 → 弧、直線ℓ → 接線"), "弦と弧を逆に × → 弦は線分、弧は曲線", term_fig({"弧": "エ", "弦": "ウ", "中心角": "イ", "接線": "オ", "接点": "ア"}, 0.6)),
 ("(1) おうぎ形　(2) 中心角　(3) ⌒CD", steps("2つの半径と弧 → おうぎ形", "半径2本の角 → 中心角", "弧は ⌒CD"), "(2) を「内角」× → 中心角"),
 ("(1) ℓ ⊥ OP　(2) 55°", steps("∠OPA＝90°", "180°－90°－35°", "＝55°"), "ℓ ∥ OP × → 垂直", tan_fig("35°", 0.7)),
 ("周 10π cm、面積 25π cm²", steps("周＝2×π×5＝10π", "面積＝π×5×5＝25π"), "周を π×5×5 × → 周は 2×π×r"),
 ("周 14π cm、面積 49π cm²", steps("半径＝7", "周＝2×π×7＝14π", "面積＝π×7×7＝49π"), "半径を 14 のまま × → 半分"),
 ("半径 8cm、面積 64π cm²", steps("2π r＝16π", "r＝" + fr("16π", "2π") + "＝8", "面積＝π×8×8＝64π"), "面積を 16π × → 半径を出してから"),
]
run(NAME, TITLE, U, [("解説①", E1), ("解説②", E2)], Q, QA, [2, 4], TT, TA, [2, 4], [20, 15, 15, 15, 15, 20], tpage=[1, 1, 1, 2, 2, 2], lead="", qbreak=4, tbreak=4)
