# -*- coding: utf-8 -*-
# 類題プリント 2024年度 第2回 数学 大問Ⅱ（印のついた角の和）
from rcommon import *
from fig24 import star, tri_ext, boomerang

META = META(2024, 2, "数学", "大問Ⅱ", "印のついた角の和")

F_GAIKAKU = FORMULA("三角形の外角", P("三角形の1つの**外角**は、それととなり合わない2つの**内角の和**に等しい。") + FIG(tri_ext(35, 60, True, w=50)))

# ---------------- A 型の確認
QA1 = QA(1, "三角形の外角", "外角＝となりにない2つの内角の和", "右の図で、$\\angle x$ の大きさを求めなさい。",
         ["$\\angle x=$［ア］［イ］°"], fig=tri_ext(35, 60, False, w=60), space=60)
AA1 = PG("図形", "A 型の確認①", "三角形の外角", "$\\angle x$（R の外角）", "$95^\\circ$", ans_note="（ア 9　イ 5）",
  probfig=tri_ext(35, 60, False, w=48), pfw="38%",
  blocks=[F_GAIKAKU, ST("外角の性質を使う",
             SIDE(L((r"x=35^\circ+60^\circ=95^\circ", "となりにない2つの内角（P と Q）の和"))
                  + G("わけ：R の内角は $180^\\circ-35^\\circ-60^\\circ$。x は $180^\\circ-$（R の内角）なので、35°＋60° と同じ。"),
                  FIG(tri_ext(35, 60, True, w=58)), "48%")),
          MISS(("$180^\\circ-35^\\circ-60^\\circ=85^\\circ$", "それは R の内角。x は外側の角"))])

QA2 = QA(2, "へこんだ四角形の角", "線をのばして外角を2回使う", "右の図で、$\\angle x$ の大きさを求めなさい。",
         ["$\\angle x=$［ウ］［エ］［オ］°"], fig=boomerang(0, w=78), space=60)
AA2 = PG("図形", "A 型の確認②", "へこんだ四角形の角", "$\\angle x$（へこんだ四角形）", "$125^\\circ$", ans_note="（ウ 1　エ 2　オ 5）",
  probfig=boomerang(0, w=60), pfw="36%",
  blocks=[ST("BD をのばして AC との交点を E とする", SIDE(L((r"①\ \angle BEC=70^\circ+25^\circ=95^\circ", "△ABE の外角")), FIG(boomerang(1, w=80)), "56%")),
          ST("△DEC でもう一度外角", SIDE(L((r"x=95^\circ+30^\circ=125^\circ", "△DEC の外角")) + G("まとめると x＝70°＋25°＋30°（3つの角の和）"), FIG(boomerang(2, w=80)), "56%")),
          MISS(("$360^\\circ-70^\\circ-25^\\circ-30^\\circ=235^\\circ$", "それは D の内側の大きい角。x は 125°"))])

# ---------------- B 類題
QB1 = QB("印のついた角の和", "右の図で、印のついた角の大きさの和は［ア］［イ］［ウ］°である。", [("", "")], fig=star(0, w=66), space=90)

B = [PG("図形", "B 類題", "星形の5つの角の和", "星形の、印のついた5つの角の和", "$180^\\circ$", ans_note="（ア 1　イ 8　ウ 0）",
  probfig=star(0, w=44), pfw="34%",
  blocks=[ST("赤の2つ（C と E）を F に集める", SIDE(P("AC と EB の交点を F とする。") + P("△FCE で、F の外角（赤い弧）は")
               + L((r"\angle C+\angle E", "外角＝となりにない2つの内角の和")), FIG(star(1, w=46)), "36%")),
          ST("青の2つ（B と D）を G に集める", SIDE(P("AD と EB の交点を G とする。") + P("△GBD で、G の外角（青い弧）は")
               + L((r"\angle B+\angle D", "")), FIG(star(2, w=46)), "36%")),
          ]), PG("図形", "B 類題つづき", "星形の5つの角の和", "赤い弧＝∠C＋∠E、青い弧＝∠B＋∠D（前のページ）", "$180^\\circ$", ans_note="（ア 1　イ 8　ウ 0）",
  blocks=[ST("△AFG の内角の和", SIDE(L((r"\angle A+(\angle C+\angle E)+(\angle B+\angle D)", ""), (r"=\angle AFG+\angle AGF+\angle A=180^\circ", "三角形の内角の和"))
               + P("5つの印の角が、黄色い三角形の3つの角に全部集まった。"), FIG(star(3, w=56)), "44%")),
          MISS(("1つの角を 36° と考えて 5 倍する", "形がくずれた星でも答えは同じ。外角で三角形に集めて考える"))])]

cont(B, {"B 類題つづき"})
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for b in B]
CHECK = {"35+60": 95, "70+25+30": 125}
