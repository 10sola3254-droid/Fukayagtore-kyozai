# -*- coding: utf-8 -*-
# 類題プリント 2024年度 第2回 英語 大問C（書きかえ：同じ意味の文）
from etool import *

META = EMETA(2024, 2, "C", "書きかえ（同じ意味になる語句）")
U = "書きかえ"

QA1 = QA(1, "「ある」⇔「持っている」・「AもBも」", "主語が何かを見る",
         "2つの文がほぼ同じ意味になるように、（　）に入る語を〔　〕から選びなさい。",
         [("(1)", "There are twelve months in a year.<br>A year (　) twelve months.　〔have・has〕"),
          ("(2)", "Aki likes cats. Yumi likes cats, too.<br>(　) Aki and Yumi like cats.　〔Both・Each〕")], space=8)
AA1 = AP(U, "A 型の確認①", "「ある」⇔「持っている」・「AもBも」", "(1) There are 〜 in a year.　(2) Aki も Yumi も", "(1) has　(2) Both",
  [("ちがう所をくらべる", TABLE(["上の文", "下の文", "同じ意味の組"], [["**There are** 〜 **in** a year", "A year (　) 〜", "〜に…がある ＝ 〜は…を**持っている**"],
                                                                  ["Aki 〜. Yumi 〜, too.", "(　) Aki and Yumi like", "**Both** A and B（AもBも）"]])),
   ("主語で形を決める", "(1) a year は1つ → **has**。(2) 動詞が like（s がない）→ 主語は2人 → **Both**。")],
  miss=[("(2) で Each を選ぶ", "Each は「それぞれ」で1人あつかい。and でつなげない")])

QA2 = QA(2, "比べる文・「〜すぎて…できない」", "意味をそろえて形を変える",
         "2つの文がほぼ同じ意味になるように、（　）に入る語を〔　〕から選びなさい。",
         [("(1)", "No other river in Japan is as long as the Shinano.<br>The Shinano is the (　) river in Japan.　〔longer・longest〕"),
          ("(2)", "This tea is so hot that I can't drink it.<br>This tea is too hot (　) me to drink.　〔for・of〕")], space=8)
AA2 = AP(U, "A 型の確認②", "比べる文・「〜すぎて…できない」", "(1) No other 〜 as long as …　(2) so 〜 that I can't …", "(1) longest　(2) for",
  [("(1) No other 〜 as … as ＝ いちばん", "「日本のほかのどの川も信濃川ほど長くない」＝「信濃川が**いちばん長い**」→ the **longest**。"),
   ("(2) so 〜 that 人 can't … ＝ too 〜 for 人 to …", "「熱すぎて私は飲めない」→ too hot **for** me to drink。")],
  miss=[("(1) で longer を選ぶ", "the ＋ 最上級。than がないので比較級にはならない")])

LEAD = "次の各組の英文がほぼ同じ意味になるように、（　）に入る最も適切なものを①〜④から1つずつ選びなさい。"
items = [
 MC(U, "(1)", "There is ＝ have（持っている）", "There are many old temples in this city.<br>This city (　) many old temples.",
    ["is", "has", "have", "does"], 2, "「この市にはたくさんの古い寺がある」＝「この市はたくさんの古い寺を**持っている**」。this city は1つ → **has**。",
    [("", "形が合わない"), ("持っている", "○"), ("持っている", "主語が1つなので has"), ("", "形が合わない")], cols=2),
 MC(U, "(2)", "No other 〜 as … as ＝ 最上級", "No other student in my class is as tall as Ken.<br>Ken is the (　) student in my class.",
    ["tall", "taller", "tallest", "very tall"], 3, "「クラスのほかのどの生徒もケンほど背が高くない」＝「ケンが**いちばん**背が高い」→ the **tallest**。",
    [("", "the tall student では「いちばん」にならない"), ("", "比べる相手（than）がない"), ("いちばん背が高い", "○"), ("とても背が高い", "「いちばん」の意味がない")], cont=True, cols=2),
 MC(U, "(3)", "both A and B「AもBも」", "My father can play the guitar. My mother can play it, too.<br>(　) my father and my mother can play the guitar.",
    ["Each", "Every", "Either", "Both"], 4, "「父もひける。母もひける」＝「父と母の**両方**がひける」→ **Both** A and B。",
    [("それぞれ", "1人あつかい・and でつなげない"), ("すべての", "後ろに単数の名詞1つ"), ("どちらか", "either A or B の形"), ("両方", "○")], cont=True, cols=2),
 MC(U, "(4)", "can ＝ be able to", "Mike is able to read Japanese.<br>Mike (　) read Japanese.",
    ["must", "can", "may", "will"], 2, "is able to（〜できる）＝ **can**。",
    [("〜しなければならない", "意味がちがう"), ("〜できる", "○"), ("〜してもよい", "意味がちがう"), ("〜だろう", "意味がちがう")], cont=True, cols=2, pos=1),
 MC(U, "(5)", "how to 〜「〜のしかた」", "Emi can cook curry.<br>Emi knows (　) to cook curry.",
    ["what", "when", "where", "how"], 4, "「カレーを作れる」＝「カレーの**作り方**を知っている」→ **how** to cook。",
    [("何を〜するか", "意味がちがう"), ("いつ〜するか", "意味がちがう"), ("どこで〜するか", "意味がちがう"), ("〜のしかた", "○")], cont=True, cols=2, pos=3),
]
QB1 = QB("書きかえ（同じ意味になる語句）", LEAD, [q for q, _ in items], space=6)
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for _, b in items]
