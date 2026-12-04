# -*- coding: utf-8 -*-
# 2026年度 第2回 数学：ステップごとの図
from seigen import M, MR, calc, table
from svgfig import Fig, inter
from vis import *
from s2026_2 import fig_net
from ss_s2026_1 import sorted_cards, tri

C = calc

def para(step):
    f = Fig(-0.3, 7.6, -0.5, 4.6, 50)
    B = (0, 0); Cc = (4.5, 0); D = (7, 4); A = (2.5, 4); E = ((Cc[0] + D[0]) / 2, (Cc[1] + D[1]) / 2)
    G = inter(A, E, B, D)
    if step == 1:
        f.poly([D, E, G], fill="#fdecec"); f.poly([A, B, G], fill="#e8f0f8")
    if step == 2:
        f.poly([D, E, G], fill="#fdecec"); f.poly([A, D, G], fill=YEL)
    if step == 3:
        f.poly([A, B, D], fill="#e8f0f8"); f.poly([B, Cc, D], fill="#eef7ee")
    if step == 4:
        f.poly([B, Cc, E, G], fill=YEL); f.poly([D, E, G], fill="#fdecec")
    for p, q in [(A, B), (B, Cc), (Cc, D), (D, A), (B, D), (A, E)]:
        f.line(p, q)
    if step == 1:
        f.line(D, E, RED, 2.4); f.line(A, B, BLUE, 2.4)
    for p, t, dx, dy in [(A, "A", -6, -9), (B, "B", -9, 6), (Cc, "C", 6, 9), (D, "D", 8, -6), (E, "E", 10, 0), (G, "G", 0, 11)]:
        f.text(p, t, dx, dy, bold=True)
    c = lambda *ps: (sum(p[0] for p in ps) / len(ps), sum(p[1] for p in ps) / len(ps))
    f.text(c(D, E, G), "1", col=RED, bold=True)
    if step >= 2: f.text(c(A, D, G), "2", col=ORANGE, bold=True)
    if step >= 3: f.text(c(A, B, G), "4", col=BLUE, bold=True)
    if step == 4: f.text(c(B, Cc, E, G), "5", col=RED, bold=True, size=14)
    return f.svg()

def pair_table():
    rows = '<tr><th>大人＼子ども</th>' + "".join(f"<th>{c}</th>" for c in "FGH") + "</tr>"
    for a in "ABCDE":
        rows += f"<tr><th>{a}</th>" + "".join('<td class="o" style="background:#FFF6B3">★</td>' if a + c == "BH" else "<td style='text-align:center;color:#999'>・</td>" for c in "FGH") + "</tr>"
    return f'<table class="t" style="width:auto">{rows}</table>'

def pyr(step):
    s = S3((-0.8, 8.6), (-0.8, 4.6), 50)
    A, B, Cc, D = (0, 0, 0), (6, 0, 0), (6, 6, 0), (0, 6, 0)
    O = (3, 3, 2.65); H = (3, 3, 0)
    if step == 1: s.poly([A, B, Cc, D], fill="#e8f0f8")
    if step == 2: s.poly([O, A, H], fill=YEL)
    if step == 3: s.poly([O, B, Cc], fill="#eef7ee")
    for p, q in [(A, B), (B, Cc), (O, A), (O, B), (O, Cc)]:
        s.seg(p, q)
    for p, q in [(A, D), (D, Cc), (O, D)]:
        s.seg(p, q, "#333", 1.1, True)
    if step == 1: s.seg(A, Cc, RED, 2)
    if step == 2:
        s.seg(O, H, RED, 2); s.seg(A, H, ORANGE, 2); s.pt(H, "H", 6, 8)
    for p, t, dx, dy in [(A, "A", -7, 6), (B, "B", 6, 8), (Cc, "C", 8, 0), (D, "D", -7, -4), (O, "O", 0, -9)]:
        s.pt(p, t, dx, dy, dot=False)
    return s.svg()

SS = {
("Ⅰ", "(i)"): [
 ("わり算を先に計算", [C([(r"\dfrac{54}{-6}=-9", "わり算を分数に")]), "（＋）を（－）でわる → 答えは －。"], '<span class="card c1">＋ を － でわる</span><span class="arrow">→</span><span class="card c4">－</span><br><span class="small">54 を 6 でわると 9 → －9</span>'),
 ("ひき算をたし算に直す", [C([(r"-7-(-9)=-7+9=2", "")]), "－7 から右へ9進む。"], numline(-8, 3, -7, 2, note="＋9")),
],
("Ⅰ", "(ii)"): [
 ("－( ) をはずす", ["－ をかける → 中の符号が全部反対。"], dist("－", ["2x", "－2"], ["－2x", "＋2"])),
 ("同類項をまとめる", [C([(r"4x+7-2x+2=2x+9", "")])], tiles([("x の項", "c1", ["4x", "－2x"]), ("数", "c3", ["＋7", "＋2"])], "2x＋9")),
],
("Ⅰ", "(iii)"): [
 ("√ の中をはしご算で小さくする", ["48・12・27 をそれぞれ ○√3 にする。", "3√12 は 3×2√3＝6√3。"],
  ladder(48) + "<hr style='border:0;border-top:0.6pt dashed #ccc;margin:1mm 0'>" + ladder(12, 3) + "<hr style='border:0;border-top:0.6pt dashed #ccc;margin:1mm 0'>" + ladder(27), True),
 ("√3 どうしをまとめる", [C([(r"4\sqrt{3}+6\sqrt{3}-3\sqrt{3}=7\sqrt{3}", "")])], tiles([("√3 の項", "c1", ["4√3", "＋6√3", "－3√3"])], "7√3")),
],
("Ⅰ", "(iv)"): [
 ("符号を先に決める", ["マイナスが2個 → 答えはプラス。"], '<span class="card c4">－12</span><span class="card c4">－2</span><span class="arrow">→</span><span class="card c1">－ が2個 → ＋</span>'),
 ("1つの分数にする", [C([(r"\dfrac{12a^5b^3\times a^2b^4}{2a^3b^5\times3}", "わる式は分母")])], flow("わる式 → 分母", "かける式 → 分子", "かける " + M(r"\dfrac{1}{3}") + " の 3 → 分母へ")),
 ("数・a・b ごとに約分", [C([(r"=2a^4b^2", "")])], expo([["数", M(r"\dfrac{12}{2\times3}"), "{{2}}"], ["a", "5－3＋2", "{{a⁴}}"], ["b", "3－5＋4", "{{b²}}"]], ("", "計算", "結果"))),
],
("Ⅰ", "(v)"): [
 ("x² → x → 数 の順に並べる", [C([(r"x^2-16-6x=x^2-6x-16", "")])], flow("x²　－16　－6x", "x²　[[－6x]]　－16")),
 ("かけて－16、たして－6", ["2 と －8 が見つかる。"], pairs(-16, -6)),
 ("面積図で確かめる", [C([(r"=(x+2)(x-8)", "")])], area(2, -8, 40)),
],
("Ⅰ", "(vi)"): [
 ("( )² の形に因数分解", [C([(r"a^2-4ab+4b^2=(a-2b)^2", "")])], flow("A＝a、B＝2b", "A²－2AB＋B²＝(A－B)²", "(a－2b)²")),
 ("a－2b を計算", [C([(r"a-2b=2+\sqrt{3}-2(1-\sqrt{3})", ""), (r"=2+\sqrt{3}-2+2\sqrt{3}=3\sqrt{3}", "")])], tiles([("数", "c3", ["2", "－2"]), ("√3", "c1", ["√3", "＋2√3"])], "3√3")),
 ("2乗する", [C([(r"(3\sqrt{3})^2=9\times3=27", "")])], '<span class="card c1">(3√3)²</span>＝<span class="card c3">3²</span>×<span class="card c2">(√3)²</span><br>＝9×3＝<span class="r">27</span>'),
],
("Ⅰ", "(vii)"): [
 ("a・b・c を書き出す", ["x²－6x＋4＝0"], coef("1", "－6", "4")),
 ("代入して √ を小さく", [C([(r"x=\dfrac{6\pm\sqrt{36-16}}{2}=\dfrac{6\pm\sqrt{20}}{2}", "")])], ladder(20)),
 ("2で約分", [C([(r"\dfrac{6\pm2\sqrt{5}}{2}=3\pm\sqrt{5}", "")])], flow("6 も 2√5 も 2 でわれる", "{{3±√5}}")),
],
("Ⅰ", "(viii)"): [
 ("x＝ の形にする", ["x の係数が1の式を使う。"], eqs([("①", "x－3y＝－2", ""), ("", "[[x＝3y－2]]", "移項")])),
 ("もう1つの式に代入", [C([(r"3(3y-2)-4y=4", ""), (r"5y=10\ \to\ y=2", "")])], eqs([("②", "3[[x]]－4y＝4", ""), ("", "3([[3y－2]])－4y＝4", "代入"), ("", "{{y＝2}}", "")])),
 ("x を求める", [C([(r"x=3\times2-2=4", "")])], eqs([("", "x＝3×[[2]]－2", ""), ("", "{{x＝4}}", "")])),
],
("Ⅰ", "(ix)"): [
 ("相似な三角形を見つける", ["△GDE と △GBA は相似。DE：BA＝1：2（E は CD の中点）。", "→ GE：GA＝1：2"], para(1)),
 ("△ADG の面積", ["△DEG と △DAG は高さが同じ。底辺 GE：GA＝1：2 → △ADG＝2"], para(2)),
 ("△ABG と △ABD", ["相似比1：2 → 面積比1：4 → △ABG＝4", "△ABD＝2＋4＝6、平行四辺形を対角線で分けるので △BCD＝6"], para(3)),
 ("四角形 BCEG", [C([(r"6-1=5", "△BCD－△DEG")])], para(4)),
],
("Ⅰ", "(x)"): [
 ("全部の組を表にする", ["大人5人×子ども3人＝15通り。"], pair_table()),
 ("B と H の組は1通り", [C([(r"\dfrac{1}{15}", "")])], segbar([("全部", [(15, "15通り", "#e8f0f8")]), ("BとH", [(1, "1", YEL)])], total=15)),
],
("Ⅰ", "(xi)"): [
 ("小さい順に並べる", ["15個 → 中央値は8番目。"], sorted_cards([13, 16, 16, 17, 17, 17, 19, 20, 21, 22, 22, 23, 23, 25, 29], (8,)), True),
 ("4つの値を確かめる", ["中央値＝20 → ①が正しい。"], table(["", "値", ""], [["最頻値", "17（3回）", "x:×"], ["中央値", "20", "o:○"], ["範囲", "29－13＝16", "x:×"], ["平均値", M(r"\dfrac{300}{15}=20") + "（21ではない）", "x:×"]]), True),
],
("Ⅰ", "(xii)"): [
 ("2つの式を＝でつなぐ", [C([(r"-x^2=-9\ \to\ x^2=9", "")])], flow("y＝－x²", "y＝－9（x軸に平行）", "－x²＝－9")),
 ("± を忘れない", [C([(r"x=\pm3", "")])], plane((-4.2, 4.2), (-11, 1.5), 44, [("curve", lambda x: -x * x, -3.4, 3.4, BLUE), ("line", (-4.2, -9), (4.2, -9), GREEN), ("pt", (-3, -9), "－3", -12, -8, RED), ("pt", (3, -9), "3", 10, -8, RED)])),
],
("Ⅱ", "Ⅱ"): [
 ("(i) 2乗の差を因数分解", ["C＝A²－B²＝(A＋B)(A－B) → ①"], flow("A²－B²", "(A＋B)(A－B)")),
 ("(ii) A＋B と A－B を計算", [C([(r"A+B=(4b+a)+(4a+b)=5(a+b)", ""), (r"A-B=(4b+a)-(4a+b)=3(b-a)", "")]), "C＝15(a＋b)(b－a) → 15 の倍数"],
  tiles([("A", "c1", ["4b", "a"]), ("B", "c2", ["4a", "b"])], "A＋B＝5a＋5b、A－B＝3b－3a")),
 ("(iii) 平方数になる b をさがす", ["b を小さい順に調べる。"],
  table(["a", "b", "(a＋b)(b－a)", "C", "平方数?"], [["1", "2", "3", "45", "x:×"], ["1", "3", "8", "120", "x:×"], ["2", "3", "5", "75", "x:×"], ["1", "4", "15", "225＝15²", "o:○"]])),
],
("Ⅲ", "Ⅲ"): [
 ("3つの偶数を文字で表す", ["一番小さい偶数を n とすると n、n＋2、n＋4。"], '<span class="card c1">n</span><span class="arrow">＋2</span><span class="card c2">n＋2</span><span class="arrow">＋2</span><span class="card c3">n＋4</span>'),
 ("式をつくって展開", [C([(r"n^2=(n+4)^2-(n+2)^2", ""), (r"n^2=4n+12", "")])], eqs([("右辺", "(n²＋8n＋16)－(n²＋4n＋4)", ""), ("", "＝4n＋12", "")])),
 ("2次方程式を解く", [C([(r"n^2-4n-12=0\ \to\ (n-6)(n+2)=0", ""), (r"n=6", "自然数なので －2 は×")]), "確かめ：36＝100－64 ○"], pairs(-12, -4)),
],
("Ⅳ", "(i)"): [
 ("B を y＝ax² に代入", [C([(r"4=a\times2^2\ \to\ a=1", "")])],
  plane((-3, 3), (-3, 5), 40, [("curve", lambda x: x * x, -2.2, 2.2, BLUE), ("curve", lambda x: -x * x / 2, -2.4, 2.4, GREEN), ("pt", (2, 4), "B(2,4)", 22, -2, RED)])),
],
("Ⅳ", "(ii)"): [
 ("A と C の座標", ["A は B と y軸について対称 → A(－2，4)。", "C は x＝2、y＝" + M(r"-\dfrac{1}{2}\times4=-2")],
  plane((-3, 3), (-3, 5), 40, [("curve", lambda x: x * x, -2.2, 2.2, BLUE), ("curve", lambda x: -x * x / 2, -2.4, 2.4, GREEN), ("seg", (-2, 4), (2, 4), ORANGE, 1.6), ("seg", (2, 4), (2, -2), ORANGE, 1.6), ("pt", (-2, 4), "A", -8, -7), ("pt", (2, 4), "B", 8, -7), ("pt", (2, -2), "C", 9, 4, RED)])),
 ("傾きと切片", [C([(r"\dfrac{-2-4}{2-(-2)}=-\dfrac{3}{2}", "傾き"), (r"4=-\dfrac{3}{2}\times(-2)+b\ \to\ b=1", "")])],
  plane((-3, 3), (-3, 5), 40, [("line", (-2.6, 4.9), (2.8, -3.2), RED, 1.6), ("pt", (-2, 4), "A", -8, -7), ("pt", (2, -2), "C", 9, 4), ("seg", (-2, 4), (2, 4), GRAY, 1, "3,3"), ("seg", (2, 4), (2, -2), GRAY, 1, "3,3"), ("txt", (0, 4.4), "＋4", GREEN, 9), ("txt", (2.5, 1), "－6", RED, 9)])),
],
("Ⅳ", "(iii)"): [
 ("3点を t で表す", ["B の x 座標を t とする（t＞0）。", "A(－t，t²)、B(t，t²)、C(t，" + M(r"-\dfrac{1}{2}t^2") + ")"],
  plane((-3, 3), (-3, 5), 40, [("curve", lambda x: x * x, -2.2, 2.2, BLUE), ("curve", lambda x: -x * x / 2, -2.4, 2.4, GREEN), ("seg", (-1.33, 1.78), (1.33, 1.78), RED, 2), ("seg", (1.33, 1.78), (1.33, -0.89), RED, 2), ("pt", (-1.33, 1.78), "A", -8, -7), ("pt", (1.33, 1.78), "B", 8, -7), ("pt", (1.33, -0.89), "C", 9, 4), ("txt", (0, 2.3), "AB＝2t", RED, 9), ("txt", (2.3, 0.4), "BC", RED, 9)])),
 ("AB＝BC の方程式", [C([(r"2t=t^2+\dfrac{1}{2}t^2=\dfrac{3}{2}t^2", ""), (r"t=\dfrac{4}{3}", "t＞0"), (r"A\left(-\dfrac{4}{3},\ \dfrac{16}{9}\right)", "")])], flow("直角二等辺三角形", "直角をはさむ AB と BC が等しい", M(r"2t=\dfrac{3}{2}t^2") + " を解く")),
],
("Ⅴ", "(i)"): [
 ("底面の正方形の対角線", [C([(r"AC=\sqrt{6^2+6^2}=6\sqrt{2}", "")])], pyr(1)),
],
("Ⅴ", "(ii)"): [
 ("高さ OH を三平方で", [C([(r"AH=3\sqrt{2}", "AC の半分"), (r"OH=\sqrt{5^2-(3\sqrt{2})^2}=\sqrt{7}", "")])], pyr(2)),
 ("体積", [C([(r"\dfrac{1}{3}\times36\times\sqrt{7}=12\sqrt{7}", "")])], flow("底面積 6×6＝36", "高さ √7", "×3分の1")),
],
("Ⅴ", "(iii)"): [
 ("側面 OBC の高さ", [C([(r"\sqrt{5^2-3^2}=4", "")])], pyr(3)),
 ("展開図でまっすぐ結ぶ", ["面OBC と底面を開くと、O' は BC から4、A は BC から6。", C([(r"O'A=\sqrt{3^2+10^2}=\sqrt{109}", "")])], fig_net()),
],
}
