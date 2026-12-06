# -*- coding: utf-8 -*-
# 類題プリント 2025年度 第1回 英語 大問D（並べかえ：4番目の語）
from etool import *

META = EMETA(2025, 1, "D", "並べかえ（4番目の語）")
U = "並べかえ"

QA1 = QA(1, "比較級・受け身の骨組み", "形を先に決める",
         "日本文に合うように（　）内の語を並べかえなさい。",
         [("(1)", "この川は日本のほかのどの川よりも長い。<br>This river is (than / any / longer / other) river in Japan."),
          ("(2)", "この机は木で作られています。<br>This desk (of / made / is) wood.")], space=14)
AA1 = AP(U, "A 型の確認①", "比較級・受け身の骨組み", "(1) ほかのどの川よりも長い　(2) 木で作られている", "(1) longer than any other　(2) is made of",
  [("形", TABLE(["日本語", "形"], [["ほかのどの〜よりも…", "比較級 ＋ than any other ＋ 単数名詞"], ["〜で作られている（材料が見える）", "be made **of** 〜"],
                                  ["〜から作られている（材料が見えない）", "be made **from** 〜"]])),
   ("並べた順", [order(["longer", "than", "any", "other"]), order(["is", "made", "of"])])],
  miss=[("(1) で other のあとを rivers にする", "any other のあとは単数（river）")])

QA2 = QA(2, "主語になる 〜ing・名詞 ← 主語＋動詞", "長い主語を先に作る",
         "日本文に合うように（　）内の語句を並べかえなさい。",
         [("(1)", "毎日本を読むことは大切です。<br>(every day / reading / books) is important."),
          ("(2)", "私が昨日会った男の人は先生です。<br>(I / the man / met) yesterday is a teacher.")], space=14)
AA2 = AP(U, "A 型の確認②", "主語になる 〜ing・名詞 ← 主語＋動詞", "(1) 毎日本を読むこと　(2) 私が昨日会った男の人", "(1) Reading books every day　(2) The man I met",
  [("長い主語のかたまり", ["(1)「〜すること」→ **〜ing** で始める：Reading books every day（主語）＋ is important。",
                          "(2)「私が会った男の人」→ **the man ← I met**（名詞 ＋ 主語 ＋ 動詞）。"]),
   ("並べた順", [order(["Reading", "books", "every day"]), order(["The man", "I", "met"])])],
  miss=[("(1) を Books reading … にする", "「読むこと」は reading が先")])

LEAD = ("次の日本文の意味を表すように（　）内の語（句）を並べかえたとき、（　）内で<b>4番目</b>に来る語（句）を選び、番号で答えなさい。"
        "ただし、文頭に来る語も小文字で示してある。")
QS = [("(1)", "トムはクラスのほかのどの生徒よりも速く走ります。<br>Tom runs (　) in his class.<br>〔① any　② faster　③ student　④ other　⑤ than〕"),
      ("(2)", "このかばんは古いジーンズから作られました。<br>(　) old jeans.<br>〔① made　② bag　③ from　④ this　⑤ was〕"),
      ("(3)", "私が京都で買ったこのおみやげはとても人気があります。<br>(　) is very popular.<br>〔① I　② this souvenir　③ bought　④ in　⑤ Kyoto〕"),
      ("(4)", "寝る前に歯をみがくことは大切です。<br>Brushing (　) important.<br>〔① teeth　② going to bed　③ your　④ before　⑤ is〕")]
QS.append(("(5)", "その写真を私に見せてもらえますか。<br>(　)?<br>〔① you　② show　③ could　④ the picture　⑤ me〕"))
QB1 = QB("並べかえ（4番目の語）", LEAD, QS, space=12)

def DA(no, title, jp, w, a, steps, miss, cont=True):
    return AP(U, f"B 類題{no}", title, jp, a, steps + [("並べた順（4番目が答え）", order(w))], miss=miss, cont=cont)

B = [DA("(1)", "比較級 ＋ than any other ＋ 単数", "トムはクラスのほかのどの生徒よりも速く走る。Tom runs (　) in his class.",
        ["② faster", "⑤ than", "① any", "④ other", "③ student"], "④　other",
        [("形", "「ほかのどの〜よりも速く」→ **faster than any other ＋ 単数名詞**。"), ("できた文", "Tom runs **faster than any other student** in his class.")],
        [("any other students にする", "any other のあとは単数")], cont=False),
     DA("(2)", "be made from 〜（材料が変わる）", "このかばんは古いジーンズから作られました。(　) old jeans.",
        ["④ this", "② bag", "⑤ was", "① made", "③ from"], "①　made",
        [("形", "受け身：This bag **was made** 〜。ジーンズ（材料）はかばんになると元の形がわからない → made **from**。"),
         ("できた文", "**This bag was made from** old jeans.")],
        [("made was の順にする", "受け身は be動詞 → 過去分詞")]),
     DA("(3)", "名詞 ← 主語 ＋ 動詞", "私が京都で買ったこのおみやげはとても人気がある。(　) is very popular.",
        ["② this souvenir", "① I", "③ bought", "④ in", "⑤ Kyoto"], "④　in",
        [("主語のかたまり", "「私が京都で買ったこのおみやげ」→ **this souvenir ← I bought in Kyoto**。"), ("できた文", "**This souvenir I bought in Kyoto** is very popular.")],
        [("I bought this souvenir … is にする", "動詞が2つになる。主語は this souvenir")]),
     DA("(4)", "〜ing が主語", "寝る前に歯をみがくことは大切です。Brushing (　) important.",
        ["③ your", "① teeth", "④ before", "② going to bed", "⑤ is"], "②　going to bed",
        [("主語のかたまり", "Brushing **your teeth before going to bed**（寝る前に歯をみがくこと）＋ **is** important。"),
         ("before のあと", "before は前置詞なので後ろは **〜ing**（going）。")],
        [("is を teeth のすぐあとに置く", "主語のかたまり（before going to bed まで）が終わってから is")]),
     DA("(5)", "Could you ＋ 動詞 ＋ 人 ＋ もの?", "その写真を私に見せてもらえますか。(　)?",
        ["③ could", "① you", "② show", "⑤ me", "④ the picture"], "⑤　me",
        [("形", "たのむ文 **Could you 〜?** ＋ show ＋ **人 ＋ もの**。"), ("できた文", "**Could you show me the picture**?")],
        [("show the picture me にする", "人 → もの の順")])]

SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for b in B]
