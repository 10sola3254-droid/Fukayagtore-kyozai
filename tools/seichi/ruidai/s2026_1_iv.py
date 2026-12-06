# -*- coding: utf-8 -*-
# 類題プリント 2026年度 第1回 数学 大問Ⅳ（放物線と直線）　形B：本番の最新解説 → 類題 → 次のページに類題の答え
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "r5"))
sys.path.insert(0, HERE)
from kaisetsu5 import PG, ST, P, G, L, H, FIG, SIDE, PAIRS, LADDER, FORMULA, MISS
from fig5 import fig_sanhei
from figpl import PL, fig_problem, fig_step

def F_SANHEI():
    return FORMULA("三平方の定理",
        SIDE(P("直角三角形で、直角をはさむ2辺を $a$、$b$、いちばん長い辺（斜辺）を $c$ とすると")
             + P(r"$\large a^2+b^2=c^2$") + P("^^短い2辺をそれぞれ2乗してたすと、斜辺の2乗になる。^^"),
             FIG(fig_sanhei(w=34)), "30%"))

META = dict(title="類題プリント 2026年度 正智深谷 第1回 数学 大問Ⅳ",
            footer="類題プリント 2026 正智深谷 第1回 数学 大問Ⅳ",
            unit="大問Ⅳ　放物線と直線",
            title2="類題プリント 2026年度 正智深谷 第1回 数学 大問Ⅳ　放物線と直線",
            top="本番の問題の解説を読んだら、次のページの「類題」を解く。類題の答えと解説は、そのまた次のページ。［ア］などのマスには数字が1つずつ入る。",
            also="同じタイプの問題は、ほかの年度にも出ている：2025年度 第2回 大問Ⅳ（交点・面積・比）、2024年度 第1回 大問Ⅴ（直線の式・面積）、2026年度 第2回 大問Ⅳ。")

P1 = PL(a="1/3", m=1, n=6, xa=-3, xb=6)
P2 = PL(a="1/2", m=-1, n=4, xa=-4, xb=2)
P3 = PL(a=1, m=2, n=3, xa=-1, xb=3)

SETS = [
 dict(label="類題1", kind="そっくり問題", fig=fig_problem(P1, 56),
      lead="放物線 $y=ax^2$ と直線 $y=x+6$ があり、放物線と直線の2つの交点を A、B とする。点 A の $x$ 座標が $-3$ のとき、次の問いに答えなさい。",
      qs=[("(i)", "$a$ の値は $\\dfrac{［ア］}{［イ］}$ である。"),
          ("(ii)", "AB の長さは ［ウ］$\\sqrt{［エ］}$ である。"),
          ("(iii)", "原点 O から直線 AB へ垂線 OH を引くとき、OH の長さは ［オ］$\\sqrt{［カ］}$ である。")], space=44),
 dict(label="類題2", kind="向きを変えた問題", fig=fig_problem(P2, 56),
      lead="放物線 $y=\\dfrac{1}{2}x^2$ 上に2点 A、B があり、A の $x$ 座標は $-4$、B の $x$ 座標は $2$ である。次の問いに答えなさい。",
      qs=[("(i)", "直線 AB の式は $y=-x+$［ア］である。"),
          ("(ii)", "△OAB の面積は ［イ］［ウ］ である。"),
          ("(iii)", "原点 O から直線 AB へ垂線 OH を引くとき、OH の長さは ［エ］$\\sqrt{［オ］}$ である。")], space=44),
 dict(label="類題3", kind="本番より一歩上", fig=fig_problem(P3, 56),
      lead="放物線 $y=x^2$ と直線 $y=2x+3$ が2点 A、B で交わっている（A が左）。直線と $y$ 軸の交点を C とする。次の問いに答えなさい。",
      qs=[("(i)", "A$(-$［ア］$,$ ［イ］$)$、B$($［ウ］$,$ ［エ］$)$ である。"),
          ("(ii)", "△OAB の面積は ［オ］ である。"),
          ("(iii)", "AC：CB を、もっとも簡単な整数の比で表すと ［カ］：［キ］ である。")], space=44),
]

ANS = [
 ("類題1", "(i)", "$a=\\dfrac{1}{3}$", "ア 1　イ 3"),
 ("", "(ii)", "$9\\sqrt{2}$", "ウ 9　エ 2"),
 ("", "(iii)", "$3\\sqrt{2}$", "オ 3　カ 2"),
 ("類題2", "(i)", "$y=-x+4$", "ア 4"),
 ("", "(ii)", "12", "イ 1　ウ 2"),
 ("", "(iii)", "$2\\sqrt{2}$", "エ 2　オ 2"),
 ("類題3", "(i)", "A$(-1,\\ 1)$、B$(3,\\ 9)$", "ア 1　イ 1　ウ 3　エ 9"),
 ("", "(ii)", "6", "オ 6"),
 ("", "(iii)", "1：3", "カ 1　キ 3"),
]

PAGES = []
A = PAGES.append
W = 58

# ------------------------------------------------------------ 類題1
Q1 = "放物線 $y=ax^2$ と直線 $y=x+6$ の交点を A、B とする。A の $x$ 座標は $-3$。"
A(PG("関数 y＝ax²", "類題(i)", "交点の座標から a を求める",
  Q1 + "<br>(i) $a$ の値は $\\dfrac{［ア］}{［イ］}$", r"$a=\dfrac{1}{3}$", ans_note="（ア 1　イ 3）",
  blocks=[
   ST("A は直線 y＝x＋6 の上 → A の y 座標",
      SIDE(L((r"y=x+6", "直線の式"), (r"y=\bx{-3}+6=3", "x のところに −3 を入れる")) + P("A の座標は $(-3,\\ 3)$")
           + G("A は放物線と直線の**両方**の上にある点。式がわかっている直線から y 座標を出す。"),
           FIG(fig_step(P1, "a_line", W)), "46%")),
   ST("A は放物線 $y=ax^2$ の上 → 代入して a",
      SIDE(L((r"\bx{3}=a\times(\bx{-3})^2", "y に 3、x に −3"), (r"3=a\times9", "(−3)×(−3)＝9"), (r"9a=3", "左右を入れかえる"),
             (r"a=\dfrac{3}{9}=\dfrac{1}{3}", "両辺を 9 でわって約分")),
           FIG(fig_step(P1, "a_parab", W)), "46%")),
   MISS((r"$(-3)^2=-9$", "−3 を2回かける。$(-3)\\times(-3)=+9$"))]))

A(PG("関数 y＝ax²・三平方の定理", "類題(ii)", "線分 AB の長さ",
  Q1 + "<br>(ii) AB の長さは ［ウ］$\\sqrt{［エ］}$", r"$9\sqrt{2}$", ans_note="（ウ 9　エ 2）",
  blocks=[F_SANHEI(),
   ST("B の x 座標（2つの式を連立して2次方程式）",
      SIDE(L((r"\dfrac{1}{3}x^2=x+6", "2つの式の y が等しい"), (r"x^2=3x+18", "両辺を 3 倍"), (r"x^2-3x-18=0", "右の項を左へ移項"))
           + P("かけて $-18$、たして $-3$ になる2つの数をさがす。")
           + L((r"(x+3)(x-6)=0", ""), (r"x=-3,\ 6", "x＝−3 は A、x＝6 が B")),
           PAIRS([(1, -18), (2, -9), (3, -6)], hl=2), "44%")),
   ST("B の y 座標",
      SIDE(L((r"y=\bx{6}+6=12", "y＝x＋6 に x＝6")) + P("B $(6,\\ 12)$"),
           FIG(fig_step(P1, "b", W)), "46%")),
   ST("直角三角形 ACB をつくって、たて・横の長さ",
      SIDE(L((r"AC=6-(-3)=9", "x 座標の差（横）：右−左", "u"), (r"BC=12-3=9", "y 座標の差（たて）：上−下", "u"))
           + G("C は、A と同じ高さで B の真下の点 C(6，3)。"),
           FIG(fig_step(P1, "tri", W)), "46%")),
   ST("三平方の定理",
      L((r"AB^2=AC^2+BC^2", "斜辺は AB"), (r"=9^2+9^2=81+81=162", ""), (r"AB=\sqrt{162}=9\sqrt{2}", "下の素因数分解")), LADDER(162)),
   MISS(("AB を $9+9=18$", "ななめの長さは、2乗してたしてから√"))]))

A(PG("関数 y＝ax²・面積", "類題(iii)", "面積を使って垂線 OH を求める",
  Q1 + "<br>(iii) O から直線 AB への垂線 OH の長さは ［オ］$\\sqrt{［カ］}$", r"$3\sqrt{2}$", ans_note="（オ 3　カ 2）",
  blocks=[
   ST("直線と y 軸の交点 D",
      SIDE(P("直線 $y=x+6$ の切片は 6 → D $(0,\\ 6)$。") + P("OD＝6 を、2つの三角形の共通の**底辺**にする。"),
           FIG(fig_step(P1, "d", W)), "46%")),
   ST("△OAD の面積",
      SIDE(P("底辺 OD＝6（たて）。高さは、A から y 軸までの**横のきょり** 3。")
           + L((r"\triangle OAD=\dfrac{1}{2}\times6\times3=9", "底辺×高さ÷2")),
           FIG(fig_step(P1, "oad", W)), "46%")),
   ST("△OBD の面積 → △OAB",
      SIDE(P("底辺 OD＝6。高さは、B から y 軸までの横のきょり 6。")
           + L((r"\triangle OBD=\dfrac{1}{2}\times6\times6=18", "")) + L((r"\triangle OAB=9+18=27", "2つをたす")),
           FIG(fig_step(P1, "obd", W)), "46%")),
   ST("AB を底辺にして OH を出す",
      SIDE(L((r"\dfrac{1}{2}\times9\sqrt{2}\times OH=27", "(ii) より AB＝9√2"), (r"OH=27\times2\div9\sqrt{2}", "OH について解く"),
             (r"=\dfrac{54}{9\sqrt{2}}=\dfrac{6}{\sqrt{2}}", "9 で約分"),
             (r"=\dfrac{6\times\sqrt{2}}{\sqrt{2}\times\sqrt{2}}=\dfrac{6\sqrt{2}}{2}=3\sqrt{2}", "分母と分子に √2"))
           + G("この問題では H は A と重なる。OA＝√(3²＋3²)＝3√2 とも一致する。"),
           FIG(fig_step(P1, "oh", W)), "44%")),
   MISS(("高さを A、B の $y$ 座標（3 と 12）にする", "底辺 OD はたての線。高さは横のきょり（x 座標の大きさ）"))]))


# ------------------------------------------------------------ 本番の最新くわしい解説（r5）と組み合わせる
import importlib
import importlib.util as _u
_sp = _u.spec_from_file_location("r5_s2026_1", os.path.join(HERE, "..", "r5", "s2026_1.py"))
R5 = _u.module_from_spec(_sp); _sp.loader.exec_module(R5)
HON = [q for q in R5.PAGES if q["no"].startswith("大問Ⅳ")]
LEAD1 = SETS[0]["lead"]
FIG1 = fig_problem(P1, 64)
RQ = [
 dict(no="(i)", title="交点の座標から a を求める", lead=LEAD1, fig=FIG1, q="(i) $a$ の値は $\\dfrac{［ア］}{［イ］}$ である。"),
 dict(no="(ii)", title="線分 AB の長さ", lead=LEAD1, fig=FIG1, q="(ii) AB の長さは ［ウ］$\\sqrt{［エ］}$ である。（(i) の答えを使ってよい）"),
 dict(no="(iii)", title="面積を使って垂線 OH を求める", lead=LEAD1, fig=FIG1, q="(iii) 原点 O から直線 AB へ垂線 OH を引くとき、OH の長さは ［オ］$\\sqrt{［カ］}$ である。"),
]
SEQ = []
for k, r, a in zip(HON, RQ, PAGES):
    SEQ += [("k", k), ("r", r), ("a", a)]
