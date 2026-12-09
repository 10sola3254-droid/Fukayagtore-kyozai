# -*- coding: utf-8 -*-
# 2026年度 正智深谷 単願・第1回 数学
import math
from seigen import M, MR, calc, table, frac, cards, mk
from svgfig import Fig, onc, inter, boxplot

META = dict(year=2026, kai="第1回（単願）", subj="数学", chip="中3 数学",
    lead="この1冊だけで、本番の問題と答えの出し方がわかるようにしています。途中式は1行ずつ書き、答えは<span class='r'>赤</span>で示しています。"
         "わり算は分数の形で書いています。",
    lead2="例題（本番の問題）の解説を読んだら、すぐ下の「練習」を解きましょう。練習の答えは点線の下にあります。解いてから見ること。")
MADE = "※練習用に作成した問題です。"

def S(*xs):  # ステップ図（カード）
    return "".join(f'<span class="card c{(i%3)+1}">{mk(x)}</span>' + ('<span class="arrow">→</span>' if i < len(xs)-1 else "") for i, x in enumerate(xs))

# ---------- 図 ----------
def fig_ix(x_label="x", ans=False):
    f = Fig(-1.25, 1.75, -1.2, 1.25, 52)
    O = (0, 0); B = onc(O, 1, 180); C = onc(O, 1, 0); F = onc(O, 1, 26); A = onc(O, 1, 78); E = onc(O, 1, 262)
    D = inter(A, F, B, C)
    f.circle(O, 1)
    for p, q in [(B, D), (A, B), (A, C), (A, E), (E, F), (B, F), (A, D)]:
        f.line(p, q)
    from svgfig import ang
    f.arc(B, 0.45, ang(B, C), ang(B, F), "#C00000", 1.4)
    f.arc(E, 0.32, ang(E, F), ang(E, A), "#2E7D32", 1.6)
    f.arc(D, 0.25, ang(D, A), ang(D, B), "#C00000", 1.6)
    f.dot(O)
    for p, t, dx, dy in [(A, "A", 0, -9), (B, "B", -9, 0), (C, "C", 7, 8), (D, "D", 8, 0), (E, "E", 0, 10), (F, "F", 6, -6), (O, "O", 0, 9)]:
        f.text(p, t, dx, dy, size=11, bold=True)
    f.text(B, "13°", 30, -6, col="#C00000", size=9)
    f.text(E, "26°", 12, -22, col="#2E7D32", size=9)
    f.text(D, "x", -14, -5, col="#C00000", size=11, bold=True)
    return f.svg()

def fig_ii(which=4, ab=6):
    h = ab / 2
    rO = h * math.sqrt(2); cO = (0, -h)               # 45°の円
    rP = 2 * h / math.sqrt(3); cP = (0, -h / math.sqrt(3))  # 60°の円
    f = Fig(-rO - 0.6, rO + 0.6, cO[1] - rO - 0.6, 1.0, 62)
    A = (-h, 0); B = (h, 0); H = (0, 0)
    f.circle(cO, rO, "#1F4E79", 1.2, "4,3"); f.circle(cP, rP, "#2E7D32", 1.2, "4,3")
    f.line(A, B, "#222", 2.4)
    f.text(H, f"{ab} m（黒板）", 0, -9, size=9)
    if which in (1, 4):
        f.line(A, cO, "#1F4E79", 1); f.line(B, cO, "#1F4E79", 1); f.dot(cO); f.text(cO, "O", 9, 3, bold=True)
    if which in (2, 4):
        f.line(A, cP, "#2E7D32", 1); f.line(B, cP, "#2E7D32", 1); f.dot(cP); f.text(cP, "O'", 10, 0, bold=True)
        f.line(H, cP, "#2E7D32", 1, "2,2")
    if which == 4:
        Cc = (0, cP[1] - rP); Dd = (0, cO[1] - rO)
        Ee = (-h, cP[1] - math.sqrt(rP**2 - h**2)); Ff = (-h, cO[1] - math.sqrt(rO**2 - h**2))
        f.line(H, Dd, "#C00000", 1.6); f.line(A, Ff, "#C07000", 1.6)
        for p, t, dx in [(Cc, "C", 8), (Dd, "D", 8), (Ee, "E", -9), (Ff, "F", -9)]:
            f.dot(p); f.text(p, t, dx, 0, bold=True)
    f.text(A, "A", -8, -5, bold=True); f.text(B, "B", 8, -5, bold=True); f.text(H, "H", 0, 9, bold=True, size=9)
    return f.svg()

def fig_iv(a=0.5, b=4, xa=-2, xb=4, hl=True):
    f = Fig(-4.5, 5.5, -1, max(a * xb * xb, 8) + 1, 56)
    f.line((-4.5, 0), (5.5, 0), "#888", 1); f.line((0, -1), (0, a * 30), "#888", 1)
    pts = [(x / 10, a * (x / 10) ** 2) for x in range(-45, 50)]
    pts = [p for p in pts if p[1] <= max(a * xb * xb, 8) + 1]
    for p, q in zip(pts, pts[1:]): f.line(p, q, "#1F4E79", 1.6)
    f.line((-4.5, -4.5 + b), (5.5 - 0.0, 5.5 + b) if 5.5 + b < 12 else (12 - b - 0.5, 11.5), "#2E7D32", 1.6)
    A = (xa, a * xa * xa); B = (xb, a * xb * xb); C = (xb, A[1]); D = (0, b)
    if hl:
        f.poly([A, B, C], fill="#FFF6B3", col="#C07000", w=1.2)
        f.poly([(0, 0), A, B], fill="#e8f0f8", col="#1F4E79", w=1, op=0.6)
    for p, t, dx, dy in [(A, "A", -9, -5), (B, "B", 9, 0), (C, "C", 9, 4), (D, "D", -9, -3), ((0, 0), "O", -8, 8)]:
        f.dot(p); f.text(p, t, dx, dy, bold=True)
    return f.svg()

def fig_v(ab=4, ad=4, ae=5, sec=True):
    # 斜め投影
    k = 0.5; ang = math.radians(35)
    def P3(x, y, z): return (x + k * y * math.cos(ang), z + k * y * math.sin(ang))
    E = P3(0, 0, 0); F = P3(ab, 0, 0); G = P3(ab, ad, 0); H = P3(0, ad, 0)
    A = P3(0, 0, ae); B = P3(ab, 0, ae); C = P3(ab, ad, ae); D = P3(0, ad, ae)
    f = Fig(-0.8, ab + k * ad + 0.8, -0.8, ae + k * ad * math.sin(ang) + 0.8, 44)
    if sec: f.poly([A, F, G, D], fill="#FFF6B3", col="#C00000", w=1.6, op=0.85)
    for p, q in [(A, B), (B, C), (C, D), (D, A), (A, E), (B, F), (C, G), (E, F), (F, G)]:
        f.line(p, q)
    for p, q in [(E, H), (H, G), (D, H)]:
        f.line(p, q, "#222", 1.2, "4,3")
    if sec:
        f.line(A, F, "#C00000", 1.8); f.line(D, G, "#C00000", 1.8, "4,3")
    for p, t, dx, dy in [(A, "A", -9, -3), (B, "B", 6, -7), (C, "C", 8, -4), (D, "D", -2, -9), (E, "E", -8, 8), (F, "F", 6, 9), (G, "G", 9, 3), (H, "H", -9, -4)]:
        f.text(p, t, dx, dy, bold=True)
    f.text(((A[0] + E[0]) / 2, (A[1] + E[1]) / 2), str(ae), -10, 0, col="#1F4E79")
    f.text(((E[0] + F[0]) / 2, (E[1] + F[1]) / 2), str(ab), 0, 10, col="#1F4E79")
    f.text(((F[0] + G[0]) / 2, (F[1] + G[1]) / 2), str(ad), 10, 4, col="#1F4E79")
    return f.svg()

def dice_table(cond):
    rows = '<tr><th>a＼b</th>' + "".join(f"<th>{b}</th>" for b in range(1, 7)) + "</tr>"
    n = 0
    for a in range(1, 7):
        rows += f"<tr><th>{a}</th>"
        for b in range(1, 7):
            if cond(a, b):
                rows += '<td class="o">○</td>'; n += 1
            else:
                rows += "<td></td>"
        rows += "</tr>"
    return f'<table class="t" style="width:auto">{rows}</table>', n

DT, DN = dice_table(lambda a, b: b % a == 0)
DTp, DNp = dice_table(lambda a, b: (a + b) % 4 == 0)
assert DN == 14 and DNp == 9

T1 = [5.7, 6.8, 8.7, 16.8, 19.8, 23.8, 28.8, 29.4, 26.7, 19.9, 13.0, 6.8]
s = sorted(T1)
md = (s[5] + s[6]) / 2; q1 = (s[2] + s[3]) / 2; q3 = (s[8] + s[9]) / 2
assert abs(md - 18.3) < 1e-9 and abs(q1 - 7.75) < 1e-9 and abs(q3 - 25.25) < 1e-9

I = dict(id="Ⅰ", title="小問集合（基本問題編）", intro='<div class="intro"><div class="cap">この大問で使う公式・型</div>'
 + table(["内容", "公式・型"], [["平方根", M(r"\sqrt{a^2\times b}=a\sqrt{b}") + "　（中を小さい素数でわっていく）"], ["因数分解", M(r"A^2-B^2=(A+B)(A-B)")],
        ["解の公式", M(r"x=\dfrac{-b\pm\sqrt{b^2-4ac}}{2a}")], ["円周角", "直径に対する円周角＝90°、同じ弧の円周角は等しい"],
        ["直線の式", M(r"y=ax+b") + "　a＝変化の割合（yの増加量をxの増加量でわる）"]]) + "</div>",
 qs=[
 dict(no="(i)", ttl="分数のたし算（わり算を分数に）", ask="わり算を2つふくむ式を計算する。",
  prob="5 ÷ 2 ＋ 1 ÷ 2 ＝ ［1］", fig=S("わり算を分数に", "分母が同じ → 分子をたす", "約分") + "<br>" + M(r"5\div2=\dfrac{5}{2}"),
  ans="3", kata=[("解き方の型", "わり算は分数にする"), ("最初の一手", "5 わる 2 を " + M(r"\dfrac{5}{2}") + " に書きかえる（分母がそろうので楽）")],
  steps=[calc([(r"=\dfrac{5}{2}+\dfrac{1}{2}", "わり算を分数に"), (r"=\dfrac{6}{2}", "分母が同じなので分子をたす"), (r"=3", "約分")])],
  terms=["約分…分母と分子を同じ数でわる"], miss=["× 2＋1 を先に計算 → わり算が先"],
  prac=dict(q="11 ÷ 3 ＋ 1 ÷ 3 を計算しなさい。", hint="わり算を分数にすると分母が3でそろう。", a="4",
   exp=calc([(r"=\dfrac{11}{3}+\dfrac{1}{3}", "分数に"), (r"=\dfrac{12}{3}", "分子をたす"), (r"=4", "約分")]), made=MADE)),
 dict(no="(ii)", ttl="かっこをはずして整理", ask="4(a＋2)－(2a－1) を簡単にする。",
  prob="4 ( a ＋ 2 ) － ( 2a － 1 ) ＝ ［2］a ＋ ［3］", fig=S("分配法則", "－( ) は符号を全部反対", "同類項をまとめる"),
  ans="2a＋9（［2］2　［3］9）", kata=[("使う公式", M(r"a(b+c)=ab+ac")), ("最初の一手", "－( ) の中は＋－を両方とも反対にする")],
  steps=[calc([(r"=4a+8-2a+1", "－(2a－1) → －2a＋1"), (r"=4a-2a+8+1", "同類項を集める"), (r"=2a+9", "")])],
  terms=["同類項…文字の部分が同じ項"], miss=["× －2a－1 にする → －1 は ＋1 になる"],
  prac=dict(q="3(a＋4)－(a－5) を計算しなさい。", hint="－(a－5) は －a＋5。", a="2a＋17",
   exp=calc([(r"=3a+12-a+5", "かっこをはずす"), (r"=2a+17", "同類項をまとめる")]), made=MADE)),
 dict(no="(iii)", ttl="根号の計算", ask="√75＋√48－√27 を a√b の形にする。",
  prob="√75 ＋ √48 － √27 ＝ ［4］√［5］",
  fig=table(["数", "はしご算", "整理した形"], [["75", "3 ) 75<br>5 ) 25<br>　　5", M(r"\sqrt{5^2\times3}=5\sqrt{3}")],
                                       ["48", "2 ) 48<br>2 ) 24<br>2 ) 12<br>2 ) 6<br>　　3", M(r"\sqrt{4^2\times3}=4\sqrt{3}")],
                                       ["27", "3 ) 27<br>3 ) 9<br>　　3", M(r"\sqrt{3^2\times3}=3\sqrt{3}")]]),
  ans=MR(r"6\sqrt{3}", 12), kata=[("使う公式", M(r"\sqrt{a^2\times b}=a\sqrt{b}")), ("最初の一手", "中の数を小さい素数でわっていく（はしご算）")],
  steps=["はしご算で、それぞれ ○√3 の形にする（左の表）。", calc([(r"=5\sqrt{3}+4\sqrt{3}-3\sqrt{3}", "√3 がそろった"), (r"=(5+4-3)\sqrt{3}", "前の数だけ計算"), (r"=6\sqrt{3}", "")])],
  terms=["素因数分解…素数のかけ算に分ける"], miss=["× √75＋√48＝√123 → ルートの中どうしはたせない"],
  prac=dict(q=M(r"\sqrt{50}+\sqrt{18}-\sqrt{8}") + " を計算しなさい。", hint="50＝5²×2、18＝3²×2、8＝2²×2。", a=MR(r"6\sqrt{2}"),
   exp=calc([(r"=5\sqrt{2}+3\sqrt{2}-2\sqrt{2}", "はしご算で直す"), (r"=6\sqrt{2}", "5＋3－2＝6")]), made=MADE)),
 dict(no="(iv)", ttl="単項式のわり算", ask="単項式のわり算を計算する（わる式に分数がある）。",
  prob=M(r"9x^5y^5\div\left(-\dfrac{3}{2}x^3y^2\right)") + "＝－［6］x<sup>［7］</sup>y<sup>［8］</sup>",
  fig=S("わる式を逆数にしてかける", "符号を先に決める", "数・x・y を約分") + "<br>" + M(r"-\dfrac{3}{2}x^3y^2\ \to\ -\dfrac{2}{3x^3y^2}"),
  ans="－6x²y³（［6］6 ［7］2 ［8］3）", kata=[("解き方の型", "わり算 → 逆数のかけ算 → 1つの分数にして約分"), ("最初の一手", "マイナスが1個 → 答えはマイナス")],
  steps=[calc([(r"=9x^5y^5\times\left(-\dfrac{2}{3x^3y^2}\right)", "逆数をかける"), (r"=-\dfrac{9\times2\times x^5y^5}{3\times x^3y^2}", "1つの分数に"), (r"=-6x^2y^3", "9と3、x⁵とx³、y⁵とy² を約分")])],
  terms=["逆数…かけて1になる数（" + M(r"\dfrac{3}{2}\to\dfrac{2}{3}") + "）"], miss=["× 逆数にし忘れて 3x²y³ → 分母の2が上に来て 6"],
  prac=dict(q=M(r"8x^4y^6\div\left(-\dfrac{2}{3}x^2y^3\right)") + " を計算しなさい。", hint="わる式の逆数は " + M(r"-\dfrac{3}{2x^2y^3}"), a=MR(r"-12x^2y^3"),
   exp=calc([(r"=8x^4y^6\times\left(-\dfrac{3}{2x^2y^3}\right)", "逆数をかける"), (r"=-\dfrac{8\times3\times x^4y^6}{2\times x^2y^3}", "1つの分数に"), (r"=-12x^2y^3", "約分")]), made=MADE)),
 dict(no="(v)", ttl="因数分解（3項をまとめる）", ask="x²－y²＋6y－9 を因数分解した形を選ぶ。",
  prob="x² － y² ＋ 6y － 9 を因数分解すると［9］となる。<br>⓪ (x＋y＋3)(x＋y－3)　① (x＋y＋3)(x－y－3)　② (x＋y－3)(x－y＋3)　③ (x＋y－3)(x－y－3)",
  fig=M(r"x^2\ \underline{-y^2+6y-9}") + "<br>" + S("後ろ3つを －( ) でくくる", "( )² の形", "A²－B²") + "<br>" + M(r"-(y^2-6y+9)=-(y-3)^2"),
  ans="②", kata=[("使う公式", M(r"A^2-B^2=(A+B)(A-B)")), ("最初の一手", "y がある3つの項を －( ) でくくる")],
  steps=[calc([(r"=x^2-(y^2-6y+9)", "後ろ3項をくくる（符号に注意）"), (r"=x^2-(y-3)^2", "(y－3)² になる"), (r"=\{x+(y-3)\}\{x-(y-3)\}", "A²－B²"), (r"=(x+y-3)(x-y+3)", "－(y－3) ＝ －y＋3")])],
  terms=["y－3＝M とおくと見やすい"], miss=["× x－y－3 → －(y－3) は －y＋3"],
  prac=dict(q="x² － y² － 4y － 4 を因数分解しなさい。", hint="後ろ3つを －(y²＋4y＋4) とくくる。", a="(x＋y＋2)(x－y－2)",
   exp=calc([(r"=x^2-(y^2+4y+4)", "くくる"), (r"=x^2-(y+2)^2", "( )²"), (r"=(x+y+2)(x-y-2)", "A²－B²")]), made=MADE)),
 dict(no="(vi)", ttl="式の値（因数分解してから代入）", ask="x、y が分数とルートをふくむときの x²－y² の値。",
  prob="x ＝ " + M(r"\dfrac{\sqrt{2}+3}{2}") + "、y ＝ " + M(r"\dfrac{\sqrt{2}-3}{2}") + " のとき、x²－y² の値は［10］√［11］である。",
  fig=S("x²－y²＝(x＋y)(x－y)", "x＋y を計算", "x－y を計算", "かける"),
  ans=MR(r"3\sqrt{2}", 12), kata=[("最初の一手", "そのまま2乗しないで、因数分解してから代入する")],
  steps=[calc([(r"x+y=\dfrac{\sqrt{2}+3+\sqrt{2}-3}{2}=\dfrac{2\sqrt{2}}{2}=\sqrt{2}", "3 と －3 が消える"), (r"x-y=\dfrac{\sqrt{2}+3-\sqrt{2}+3}{2}=\dfrac{6}{2}=3", "√2 が消える"), (r"x^2-y^2=\sqrt{2}\times3=3\sqrt{2}", "かける")])],
  terms=["和と差…x＋y、x－y"], miss=["× x－y で －(√2－3) の符号を変え忘れる"],
  prac=dict(q="x ＝ " + M(r"\dfrac{\sqrt{3}+1}{2}") + "、y ＝ " + M(r"\dfrac{\sqrt{3}-1}{2}") + " のとき、x² － y² の値を求めなさい。", hint="(x＋y)(x－y) にする。", a=MR(r"\sqrt{3}"),
   exp=calc([(r"x+y=\dfrac{2\sqrt{3}}{2}=\sqrt{3}", ""), (r"x-y=\dfrac{2}{2}=1", ""), (r"x^2-y^2=\sqrt{3}\times1=\sqrt{3}", "")]), made=MADE)),
 dict(no="(vii)", ttl="2次方程式（解の公式）", ask="2x²－4x＋1＝0 を解く。",
  prob="2次方程式 2x² － 4x ＋ 1 ＝ 0 の解は、x ＝ " + M(r"\dfrac{[12]\pm\sqrt{[13]}}{[14]}") + " である。",
  fig=table(["a", "b", "c"], [["2", "－4", "1"]]) + M(r"x=\dfrac{-b\pm\sqrt{b^2-4ac}}{2a}"),
  ans=MR(r"\dfrac{2\pm\sqrt{2}}{2}", 12), kata=[("使う公式", "解の公式"), ("最初の一手", "a・b・c を書き出す（b＝－4 の符号に注意）")],
  steps=[calc([(r"x=\dfrac{-(-4)\pm\sqrt{(-4)^2-4\times2\times1}}{2\times2}", "代入"), (r"=\dfrac{4\pm\sqrt{8}}{4}", "ルートの中 16－8"), (r"=\dfrac{4\pm2\sqrt{2}}{4}", "√8＝2√2（8＝2²×2）"), (r"=\dfrac{2\pm\sqrt{2}}{2}", "全部を2で約分")])],
  terms=["解の公式…ax²＋bx＋c＝0 の解"], miss=["× 4 だけを2でわる → 分子の全部の項と分母を同じ数でわる"],
  prac=dict(q="x² － 6x ＋ 4 ＝ 0 を解きなさい。", hint="a＝1、b＝－6、c＝4。", a=MR(r"x=3\pm\sqrt{5}"),
   exp=calc([(r"x=\dfrac{6\pm\sqrt{36-16}}{2}", "代入"), (r"=\dfrac{6\pm\sqrt{20}}{2}", ""), (r"=\dfrac{6\pm2\sqrt{5}}{2}", "√20＝2√5"), (r"=3\pm\sqrt{5}", "2で約分")]), made=MADE)),
 dict(no="(viii)", ttl="連立方程式（分数をふくむ）", ask="右辺に分数がある連立方程式を解く。",
  prob="連立方程式 4x＋y＝" + M(r"\dfrac{7}{2}") + "、x＋4y＝－1 の解は x＝［15］、y＝" + M(r"-\dfrac{[16]}{[17]}"),
  fig=S("①×2 で分母をはらう", "加減法で y を消す", "x を代入"),
  ans="x＝1、y＝" + MR(r"-\dfrac{1}{2}"), kata=[("最初の一手", "分数がある式は両辺を2倍して整数にする")],
  steps=[calc([(r"8x+2y=7", "①×2 …①'"), (r"16x+4y=14", "①'×2"), (r"15x=15", "－(x＋4y＝－1) をひく"), (r"x=1", ""), (r"1+4y=-1\ \to\ 4y=-2", "②に代入"), (r"y=-\dfrac{1}{2}", "")])],
  terms=["加減法…式をたしたりひいたりして文字を消す"], miss=["× 右辺の分数を2倍し忘れる"],
  prac=dict(q="3x＋y＝7、x＋3y＝5 を解きなさい。", hint="上の式を3倍してから下の式をひく。", a="x＝2、y＝1",
   exp=calc([(r"9x+3y=21", "上×3"), (r"8x=16\ \to\ x=2", "下をひく"), (r"6+y=7\ \to\ y=1", "代入")]), made=MADE)),
 dict(no="(ix)", ttl="円周角（角 x）", ask="O が円の中心のとき ∠x の大きさ。",
  prob="O が円の中心であるとき、∠x の大きさは［18］［19］°である。（13°、26° が図に示されている）<br><img src='file:///home/claude/img26/q-000c.png' style='width:38mm'>",
  fig=fig_ix() + '<div class="small">点に名前をつける：A・B・C・D・E・F</div>',
  ans="38°", kata=[("使う性質", "直径の円周角＝90°／同じ弧の円周角は等しい／三角形の内角の和＝180°"), ("最初の一手", "BC は直径 → ∠BAC＝90°")],
  steps=["∠ABF＝∠AEF＝26°（弧AFの円周角）", "∠CAF＝∠CBF＝13°（弧CFの円周角）", "∠ABD＝26°＋13°＝39°", "∠BAD＝90°＋13°＝103°", "x＝180°－39°－103°＝38°"],
  terms=["円周角…円周上の点からの角", "直径…中心を通る弦"], miss=["× 26° を中心角とかんちがい → E は円周上なので円周角"],
  prac=dict(q="円Oで AB は直径、点Cは円周上の点。∠ABC＝35°のとき ∠BAC を求めなさい。", hint="直径に対する円周角 ∠ACB は何度？", a="55°",
   exp="AB は直径 → ∠ACB＝90°。三角形の内角の和より ∠BAC＝180°－90°－35°＝55°。", made=MADE)),
 dict(no="(x)", ttl="確率（さいころ2つ）", ask="a でわった " + M(r"\dfrac{b}{a}") + " が整数になる確率。",
  prob="さいころAの目を a、Bの目を b とする。" + M(r"\dfrac{b}{a}") + " が整数となる確率は" + M(r"\dfrac{[20]}{[21][22]}") + "である。",
  fig=DT + '<div class="small">b が a の倍数のところに○（14通り）</div>',
  ans=MR(r"\dfrac{7}{18}", 12), kata=[("解き方の型", "6×6 の表をかいて数える"), ("最初の一手", M(r"\dfrac{b}{a}") + " が整数 ⇔ b が a の倍数")],
  steps=["全部で 6×6＝36通り。", "○を数える：a＝1 で6、a＝2 で3、a＝3 で2、a＝4・5・6 で1ずつ → 14通り。", calc([(r"\dfrac{14}{36}=\dfrac{7}{18}", "2で約分")])],
  terms=["確率＝（あてはまる数）を（全部の数）でわった分数"], miss=["× a が b の倍数で数える → 分母は a"],
  prac=dict(q="2つのさいころの目を a、b とする。a＋b が4の倍数になる確率を求めなさい。", hint="和が4・8・12 になる組を表で数える。", a=MR(r"\dfrac{1}{4}"),
   exp=DTp + "和4：3通り、和8：5通り、和12：1通り → 9通り。" + M(r"\dfrac{9}{36}=\dfrac{1}{4}"), made=MADE)),
 dict(no="(xi)", ttl="データの活用（中央値・四分位数・箱ひげ図）", ask="(a)(b)(c) の正誤の組合せ。",
  prob="【表1】熊谷市の月平均気温（℃）：5.7, 6.8, 8.7, 16.8, 19.8, 23.8, 28.8, 29.4, 26.7, 19.9, 13.0, 6.8<br>(a) 中央値は18.3℃　(b) 第3四分位数をふくむ階級は10〜15℃　(c) 箱ひげ図はア<br>"
       "<img src='file:///home/claude/img26/q-001.png' style='width:52mm'><br>⓪〜⑦の正誤の組合せ（④＝正・誤・正）",
  fig='<div class="small">小さい順：5.7, 6.8, <b>6.8, 8.7</b>, 13.0, <span class="mk">16.8, 19.8</span>, 19.9, <b>23.8, 26.7</b>, 28.8, 29.4</div>'
      + boxplot((5.7, 7.75, 18.3, 25.25, 29.4), w_mm=62),
  ans="④（正・誤・正）", kata=[("最初の一手", "12個を小さい順に並べる"), ("型", "12個 → 中央値は6番目と7番目の平均、Q1は3・4番目、Q3は9・10番目")],
  steps=[calc([(r"\dfrac{16.8+19.8}{2}=18.3", "中央値 → (a) 正")]), calc([(r"\dfrac{23.8+26.7}{2}=25.25", "Q3 → 25〜30の階級 → (b) 誤")]),
         calc([(r"\dfrac{6.8+8.7}{2}=7.75", "Q1")]), "最小5.7・Q1 7.75・中央18.3・Q3 25.25・最大29.4 → ア → (c) 正"],
  terms=["四分位数…データを4等分する区切りの値"], miss=["× 表2の度数だけで考える → 表1の値を並べる"],
  prac=dict(q="8個のデータ 3, 5, 6, 8, 10, 12, 15, 20 の中央値と第3四分位数を求めなさい。", hint="8個 → 中央値は4番目と5番目。", a="中央値 9、第3四分位数 13.5",
   exp=calc([(r"\dfrac{8+10}{2}=9", "中央値"), (r"\dfrac{12+15}{2}=13.5", "後半4個の真ん中＝Q3")]), made=MADE)),
 dict(no="(xii)", ttl="直線の式", ask="y軸と(0,2)で交わり、xが2増えるとyが6増える直線の式。",
  prob="y軸と点(0，2)で交わり、x の値が2増加すると y の値は6増加する直線の方程式は、y＝［24］x＋［25］である。",
  fig=S("傾き＝yの増加量をxの増加量でわる", "切片＝y軸との交点") + "<br>" + M(r"a=\dfrac{6}{2}=3") + "　切片 2",
  ans="y＝3x＋2", kata=[("使う公式", "y＝ax＋b（a 傾き、b 切片）")],
  steps=[calc([(r"a=\dfrac{6}{2}=3", "変化の割合")]), "(0，2) を通る → 切片 b＝2", "y＝3x＋2"],
  terms=["切片…y軸と交わる点の y 座標"], miss=["× 傾きを " + M(r"\dfrac{2}{6}") + " にする → y の増加量が分子"],
  prac=dict(q="y軸と点(0，－1)で交わり、x が3増加すると y が6増加する直線の式を求めなさい。", hint="傾き＝6を3でわる分数。", a="y＝2x－1",
   exp=M(r"a=\dfrac{6}{3}=2") + "、切片 －1 → y＝2x－1", made=MADE)),
])

II = dict(id="Ⅱ", title="円と黒板の見え方（標準問題編）", qs=[
 dict(no="Ⅱ", ttl="∠APB＝45°・∠AQB＝60° になる点の円", ask="黒板AB＝6m を見る角が45°〜60°になる席の範囲を、円を使って求める。",
  prob="黒板AB＝6m。∠APB＝45°となる点Pは［26］から AB を弦とする円周上にある。中心をOとすると ∠AOB＝［27］［28］°、半径は［29］√［30］m。∠AQB＝60°の円（中心O'）の半径は［31］√［32］m。CH＝［33］√［34］m、黒板の中央が正面になるのは ［33］√［34］m以上（［35］＋［36］√［37］）m以下。端が正面になるのは［38］√［39］m以上［40］m以下。<br>［26］⓪ 中点連結定理 ① 接弦定理 ② 三平方の定理 ③ 円周角の定理<br><img src='file:///home/claude/img26/q-002.png' style='width:60mm'>",
  fig=fig_ii(4) + '<div class="small">青＝45°の円（中心O）、緑＝60°の円（中心O\'）。赤＝HD、オレンジ＝AF</div>',
  ans="［26］③ ∠AOB 90° 半径3√2　O'の半径2√3　CH 3√3　3√3以上 (3＋3√2)以下　2√3以上6以下",
  kata=[("使う性質", "中心角＝円周角×2／直角二等辺三角形 1：1：√2／30°・60°・90° の三角形 1：2：√3"), ("最初の一手", "円周角の定理 → 中心角を出す")],
  steps=["∠AOB＝2×45°＝90°。△OAB は直角二等辺三角形 → OA＝" + M(r"\dfrac{6}{\sqrt{2}}=3\sqrt{2}"),
         "∠AO'B＝2×60°＝120° → ∠AO'H＝60°、AH＝3 → O'A＝" + M(r"\dfrac{2}{\sqrt{3}}\times3=2\sqrt{3}") + "、O'H＝√3",
         "CH＝O'H＋O'C＝√3＋2√3＝3√3",
         "DH＝OH＋OD＝3＋3√2（OH＝AH＝3）",
         "AE：△ABE で ∠AEB＝60° → AE＝" + M(r"\dfrac{6}{\sqrt{3}}=2\sqrt{3}") + "、AF：∠AFB＝45° → AF＝AB＝6"],
  terms=["円周角の定理…中心角は円周角の2倍", "垂線…直角に交わる線"], miss=["× 半径を 3 とする → 3 は AH（AB の半分）"],
  prac=dict(q="黒板の幅 AB＝4m。∠APB＝45° となる点Pの円（中心O）と、∠AQB＝60° となる点Qの円（中心O'）の半径をそれぞれ求めなさい。", hint="中心角は 90° と 120°。AH＝2。",
   a="Oの円 2√2 m、O'の円 " + MR(r"\dfrac{4\sqrt{3}}{3}") + " m",
   exp="∠AOB＝90° → OA＝" + M(r"\dfrac{4}{\sqrt{2}}=2\sqrt{2}") + "。∠AO'H＝60°、AH＝2 → O'A＝" + M(r"\dfrac{2}{\sqrt{3}}\times2=\dfrac{4\sqrt{3}}{3}"), made=MADE)),
])

III = dict(id="Ⅲ", title="1次方程式の文章題（標準問題編）", qs=[
 dict(no="Ⅲ", ttl="持っているお金", ask="個数の組み合わせが2通りのときの、持っているお金。",
  prob="ミカン1個100円、リンゴ1個120円。ミカンをいくつかと、その半分の個数のリンゴを買うと500円余る。購入個数を反対にすると400円余る。Aさんの持っているお金は［41］［42］［43］［44］円。",
  fig=table(["", "ミカン(100円)", "リンゴ(120円)", "余り"], [["1回目", "x 個", M(r"\dfrac{1}{2}x") + " 個", "500円"], ["反対", M(r"\dfrac{1}{2}x") + " 個", "x 個", "400円"]]),
  ans="2100円", kata=[("解き方の型", "①xを決める→②式→③解く→④確かめる"), ("最初の一手", "「持っているお金」を2通りの式で表して＝でつなぐ")],
  steps=[calc([(r"100x+120\times\dfrac{1}{2}x+500=160x+500", "1回目"), (r"100\times\dfrac{1}{2}x+120x+400=170x+400", "反対"), (r"160x+500=170x+400", "同じお金"), (r"-10x=-100\ \to\ x=10", ""), (r"160\times10+500=2100", "持っているお金")]),
         "確かめ：170×10＋400＝2100 ○"],
  terms=["余る…お金 － 代金"], miss=["× x（ミカンの個数）を答えてしまう → 聞かれているのはお金"],
  prac=dict(q="えんぴつ1本60円、ノート1冊150円。えんぴつ x 本とその半分の冊数のノートを買うと300円余り、本数・冊数を反対にすると30円余る。持っているお金を求めなさい。", hint="お金を2通りの式で表す。", a="1110円",
   exp=calc([(r"60x+150\times\dfrac{1}{2}x+300=135x+300", ""), (r"60\times\dfrac{1}{2}x+150x+30=180x+30", ""), (r"135x+300=180x+30\ \to\ x=6", ""), (r"135\times6+300=1110", "")]), made=MADE)),
])

IV = dict(id="Ⅳ", title="放物線と直線（標準問題編）", intro='<div class="intro"><div class="cap">この大問の図</div>' + fig_iv() + '<span class="small">　y＝ax²（青）と y＝x＋4（緑）。A(－2，2)、B(4，8)、C(4，2)</span></div>', qs=[
 dict(no="(i)", ttl="a の値", ask="点A（x座標－2）を通るときの a。",
  prob="放物線 y＝ax² と直線 y＝x＋4 の交点を A、B とする。点Aの x 座標が －2 のとき、a の値は" + M(r"\dfrac{[45]}{[46]}") + "。<br><img src='file:///home/claude/img26/q-003.png' style='width:40mm'>",
  fig=S("A を直線の式に代入", "A を放物線の式に代入"), ans=MR(r"\dfrac{1}{2}", 12), kata=[("最初の一手", "A は直線上の点 → y 座標が出せる")],
  steps=[calc([(r"y=-2+4=2", "A(－2，2)"), (r"2=a\times(-2)^2", "放物線に代入"), (r"a=\dfrac{2}{4}=\dfrac{1}{2}", "")])],
  terms=["交点…2つのグラフが交わる点"], miss=["× (－2)² を －4 → 4"],
  prac=dict(q="放物線 y＝ax² と直線 y＝x＋6 の交点Aの x 座標が －2 のとき、a の値を求めなさい。", hint="まず直線の式で A の y 座標。", a="1",
   exp=calc([(r"y=-2+6=4", ""), (r"4=a\times4\ \to\ a=1", "")]), made=MADE)),
 dict(no="(ii)", ttl="AB の長さ", ask="AB の長さを a√b の形で。", prob="AB の長さは［47］√［48］である。",
  fig=fig_iv() + '<div class="small">黄色の直角三角形 ABC を使う</div>', ans=MR(r"6\sqrt{2}", 12),
  kata=[("最初の一手", "B の座標を出す（2つの式を＝でつなぐ）"), ("使う性質", "直角二等辺三角形の斜辺＝1辺×√2")],
  steps=[calc([(r"\dfrac{1}{2}x^2=x+4", "連立"), (r"x^2-2x-8=0", "2倍して移項"), (r"(x+2)(x-4)=0", ""), (r"x=4\ \to\ B(4,8)", "")]), "AC＝4－(－2)＝6、BC＝8－2＝6", calc([(r"AB=\sqrt{2}\times6=6\sqrt{2}", "")])],
  terms=["三平方の定理…底辺²＋高さ²＝斜辺²"], miss=["× B の x 座標に －2 を使う → それは A"],
  prac=dict(q="（前の練習のつづき）y＝x² と y＝x＋6 の交点 A(－2，4)、B について、AB の長さを求めなさい。", hint="x²＝x＋6 を解く。", a=MR(r"5\sqrt{2}"),
   exp="x²－x－6＝0 → (x＋2)(x－3)＝0 → B(3，9)。AC＝5、BC＝5 → AB＝5√2。", made=MADE)),
 dict(no="(iii)", ttl="原点から直線への垂線 OH", ask="O から直線 AB へひいた垂線 OH の長さ。", prob="原点 O から直線へ垂線 OH を引くとき、OH の長さは［49］√［50］である。",
  fig=S("△OAB の面積を出す", "AB を底辺と見る", "高さ＝OH") + "<br>D(0，4) で △OAD と △OBD に分ける",
  ans=MR(r"2\sqrt{2}", 12), kata=[("解き方の型", "面積を2通りで表す（底辺OD と 底辺AB）")],
  steps=[calc([(r"\triangle OAB=\dfrac{1}{2}\times4\times2+\dfrac{1}{2}\times4\times4=12", "OD＝4 を底辺"), (r"\dfrac{1}{2}\times6\sqrt{2}\times OH=12", "AB を底辺"), (r"OH=\dfrac{24}{6\sqrt{2}}=\dfrac{4}{\sqrt{2}}=2\sqrt{2}", "有理化")])],
  terms=["有理化…分母のルートをなくす"], miss=["× △OAB の高さを A・B の y 座標にする → 底辺OD なら高さは x 座標の大きさ"],
  prac=dict(q="（つづき）y＝x² と y＝x＋6、A(－2，4)、B(3，9) のとき、O から直線 AB への垂線 OH の長さを求めなさい。", hint="D(0，6) で2つの三角形に分ける。", a=MR(r"3\sqrt{2}"),
   exp=calc([(r"\triangle OAB=\dfrac{1}{2}\times6\times2+\dfrac{1}{2}\times6\times3=15", ""), (r"\dfrac{1}{2}\times5\sqrt{2}\times OH=15", ""), (r"OH=\dfrac{30}{5\sqrt{2}}=\dfrac{6}{\sqrt{2}}=3\sqrt{2}", "")]), made=MADE)),
])

V = dict(id="Ⅴ", title="直方体の切断（標準問題編）", intro='<div class="intro"><div class="cap">この大問の図</div>' + fig_v() + '<span class="small">　AB＝4、AD＝4、AE＝5。黄色＝切り口 AFGD</span></div>', qs=[
 dict(no="(i)", ttl="AF の長さ", ask="面 ABFE の対角線 AF。", prob="直方体 ABCD-EFGH、AB＝4、AD＝4、AE＝5。線分 AF の長さは √［51］［52］。<br><img src='file:///home/claude/img26/q-004.png' style='width:30mm'>",
  fig=S("△AEF（直角）を取り出す", "三平方の定理"), ans=MR(r"\sqrt{41}", 12), kata=[("使う公式", "三平方の定理 底辺²＋高さ²＝斜辺²")],
  steps=[calc([(r"AF=\sqrt{AE^2+EF^2}", "∠AEF＝90°"), (r"=\sqrt{5^2+4^2}=\sqrt{41}", "")])],
  terms=["対角線…向かい合う頂点を結ぶ線"], miss=["× 5＋4＝9 → 2乗してたす"],
  prac=dict(q="直方体で AB＝3、AD＝3、AE＝4 のとき、AF の長さを求めなさい。", hint="△AEF で三平方の定理。", a="5",
   exp=M(r"\sqrt{4^2+3^2}=\sqrt{25}=5"), made=MADE)),
 dict(no="(ii)", ttl="切り口の面積", ask="A・F・G・D を通る平面で切った切り口の面積。", prob="この直方体を4点A，F，G，D を通る平面で切断したとき、断面の面積は［53］√［54］［55］。",
  fig=fig_v() , ans=MR(r"4\sqrt{41}", 12), kata=[("最初の一手", "切り口 AFGD は長方形（AD⊥面ABFE）")],
  steps=["AD＝4、AF＝√41、∠DAF＝90° → 長方形", calc([(r"4\times\sqrt{41}=4\sqrt{41}", "")])],
  terms=["断面…切ったときの切り口"], miss=["× 正方形と思って 4×4 → 横は AF＝√41"],
  prac=dict(q="（つづき）AB＝3、AD＝3、AE＝4 の直方体を A，F，G，D で切った断面の面積を求めなさい。", hint="AD×AF。", a="15", exp="3×5＝15", made=MADE)),
 dict(no="(iii)", ttl="立体 AEF-DHG の表面積", ask="切ってできた三角柱 AEF-DHG の表面積。", prob="(ii)でできる立体 AEF-DHG の表面積は［56］［57］＋［58］√［59］［60］。",
  fig=table(["面", "形", "面積"], [["ADHE", "長方形", "4×5＝20"], ["EFGH", "正方形", "4×4＝16"], ["△AEF・△DHG", "直角三角形×2", M(r"\dfrac{1}{2}\times5\times4\times2=20")], ["AFGD", "切り口", M(r"4\sqrt{41}")]]),
  ans=MR(r"56+4\sqrt{41}", 12), kata=[("最初の一手", "面を全部書き出す（5つの面）")],
  steps=["面は ADHE・EFGH・△AEF・△DHG・AFGD の5つ。", calc([(r"20+16+20+4\sqrt{41}", "たす"), (r"=56+4\sqrt{41}", "")])],
  terms=["表面積…すべての面の面積の和"], miss=["× 切り口 AFGD を入れ忘れる"],
  prac=dict(q="（つづき）AB＝3、AD＝3、AE＝4 のとき、立体 AEF-DHG の表面積を求めなさい。", hint="ADHE、EFGH、三角形2つ、切り口。", a="48",
   exp="3×4＋3×3＋" + M(r"\dfrac{1}{2}\times4\times3\times2") + "＋15＝12＋9＋12＋15＝48", made=MADE)),
])

DAIMON = [I, II, III, IV, V]
