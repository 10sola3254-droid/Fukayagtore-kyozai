# -*- coding: utf-8 -*-
# 類題プリント 2023年度 第2回 英語 大問E（並べかえ：4番目の語）
from etool import *

META = EMETA(2023, 2, "E", "並べかえ（4番目の語（句））")
U = "並べかえ"

QA1 = QA(1, "名詞 ＋ who（that）＋ 主語 ＋ 動詞／look forward to 〜ing", "かたまりを先に作る",
         "日本文に合うように（　）内の語（句）を並べかえなさい。",
         [("(1)", "私が駅で見た女の子はユキでした。<br>The (I / who / girl / saw) at the station was Yuki."),
          ("(2)", "私はまたあなたに会えるのを楽しみにしています。<br>I'm (to / forward / looking / seeing) you again.")], space=14)
AA1 = AP(U, "A 型の確認①", "名詞 ＋ who ＋ 主語 ＋ 動詞・look forward to 〜ing", "(1) 私が見た女の子　(2) 楽しみにしている", "(1) girl who I saw　(2) looking forward to seeing",
  [("型", TABLE(["形", "意味"], [["名詞 ＋ **who / that ＋ 主語 ＋ 動詞**", "（主語）が〜した（人）"], ["look forward **to 〜ing**", "〜するのを楽しみにする（to のあとは 〜ing）"]])),
   ("並べた順", [order(["girl", "who", "I", "saw"]), order(["looking", "forward", "to", "seeing"])])],
  miss=[("(2) を looking forward to see にする", "この to は前置詞。あとは 〜ing")])

QA2 = QA(2, "have just ＋ 過去分詞／動詞 ＋ 代名詞 ＋ up", "語の位置に注意",
         "日本文に合うように（　）内の語を並べかえなさい。",
         [("(1)", "私はちょうど宿題を終えたところです。<br>I (just / finished / have) my homework."),
          ("(2)", "そのテレビを消してくれますか。<br>Will you (it / turn / off)?")], space=14)
AA2 = AP(U, "A 型の確認②", "have just ＋ 過去分詞・turn it off", "(1) ちょうど〜したところ　(2) それを消す", "(1) have just finished　(2) turn it off",
  [("型", TABLE(["形", "意味"], [["have **just** ＋ 過去分詞", "ちょうど〜したところ（just は have と過去分詞の間）"],
                                 ["turn / wake / pick ＋ **it・me・him** ＋ off / up", "代名詞は**間**に入れる"]])),
   ("並べた順", [order(["have", "just", "finished"]), order(["turn", "it", "off"])])],
  miss=[("(2) を turn off it にする", "it・me などの代名詞は turn と off の間")])

LEAD = ("次の日本文の意味を表すように（　）内の語（句）を並べかえたとき、（　）内で<b>4番目</b>に来る語（句）を選び、番号で答えなさい。"
        "ただし、文頭に来る語も小文字で示してある。")
QS = [("(1)", "私がきのう話した男の子はケンの弟です。<br>(　) yesterday is Ken's brother.<br>〔① the　② talked to　③ boy　④ I　⑤ who〕"),
      ("(2)", "駅への行き方を教えてくださいませんか。<br>(　) to the station?<br>〔① you　② me　③ the way　④ tell　⑤ could〕"),
      ("(3)", "私はあなたからの便りを楽しみにしています。<br>(　) from you.<br>〔① hearing　② looking　③ I'm　④ to　⑤ forward〕"),
      ("(4)", "私はちょうど自分の部屋をそうじしたところです。<br>(　).<br>〔① cleaned　② have　③ my room　④ I　⑤ just〕"),
      ("(5)", "明日の朝7時に私を起こしてくれますか。<br>(　) at seven tomorrow morning?<br>〔① up　② you　③ me　④ will　⑤ wake〕")]
QB1 = QB("並べかえ（4番目の語（句））", LEAD, QS, space=12)

def DA(no, title, jp, w, a, steps, miss, cont=True):
    return AP(U, f"B 類題{no}", title, jp, a, steps + [("並べた順（4番目が答え）", order(w))], miss=miss, cont=cont)

B = [DA("(1)", "名詞 ＋ who ＋ 主語 ＋ 動詞", "私がきのう話した男の子はケンの弟です。(　) yesterday is Ken's brother.",
        ["① the", "③ boy", "⑤ who", "④ I", "② talked to"], "④　I",
        [("主語のかたまり", "「私がきのう話した男の子」→ **the boy ← who I talked to**。"), ("できた文", "**The boy who I talked to** yesterday is Ken's brother.")],
        [("The boy who talked to I にする", "who のあとは 主語（I）→ 動詞 の順")], cont=False),
     DA("(2)", "Could you tell me the way", "駅への行き方を教えてくださいませんか。(　) to the station?",
        ["⑤ could", "① you", "④ tell", "② me", "③ the way"], "②　me",
        [("ていねいなお願い", "**Could you** 〜?"), ("tell ＋ 人 ＋ もの", "**tell me the way**。"), ("できた文", "**Could you tell me the way** to the station?")],
        [("tell the way me にする", "tell ＋ 人 ＋ もの の順")]),
     DA("(3)", "look forward to 〜ing", "私はあなたからの便りを楽しみにしています。(　) from you.",
        ["③ I'm", "② looking", "⑤ forward", "④ to", "① hearing"], "④　to",
        [("かたまり", "**I'm looking forward to** 〜ing（〜を楽しみにしている）。"), ("hear from 〜", "〜から便りがある → **hearing from** you。"),
         ("できた文", "**I'm looking forward to hearing** from you.")],
        [("to hear にする", "この to は前置詞。あとは 〜ing")]),
     DA("(4)", "have just ＋ 過去分詞", "私はちょうど自分の部屋をそうじしたところです。(　).",
        ["④ I", "② have", "⑤ just", "① cleaned", "③ my room"], "①　cleaned",
        [("ちょうど〜したところ", "**have just ＋ 過去分詞**（完了）。"), ("できた文", "**I have just cleaned my room.**")],
        [("I just have cleaned にする", "just は have と過去分詞の間")]),
     DA("(5)", "wake ＋ 人 ＋ up", "明日の朝7時に私を起こしてくれますか。(　) at seven tomorrow morning?",
        ["④ will", "② you", "⑤ wake", "③ me", "① up"], "③　me",
        [("お願い", "**Will you** 〜?（〜してくれますか）"), ("wake ＋ 人 ＋ up", "me（代名詞）は wake と up の**間** → **wake me up**。"),
         ("できた文", "**Will you wake me up** at seven tomorrow morning?")],
        [("wake up me にする", "代名詞は wake と up の間")])]

SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for b in B]
