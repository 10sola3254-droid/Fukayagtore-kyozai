# -*- coding: utf-8 -*-
# 類題プリント 2023年度 第1回 英語 大問C（書きかえ：同じ意味の文）
from etool import *

META = EMETA(2023, 1, "C", "書きかえ（同じ意味になる語）")
U = "書きかえ"

QA1 = QA(1, "さそい・提案の言いかえ／できるだけ〜", "決まった組で覚える",
         "2つの文がほぼ同じ意味になるように、（　）に入る語を〔　〕から選びなさい。",
         [("(1)", "Let's go shopping this afternoon.<br>(　) don't we go shopping this afternoon?　〔Why・What〕"),
          ("(2)", "Please come home as soon as possible.<br>Please come home as soon as you (　).　〔can・will〕")], space=8)
AA1 = AP(U, "A 型の確認①", "さそいの言いかえ・できるだけ〜", "(1) Let's 〜.　(2) as soon as possible", "(1) Why　(2) can",
  [("同じ意味の組", TABLE(["上の文", "下の文", "意味"], [["Let's 〜. ／ How about 〜ing?", "**Why don't we** 〜?", "〜しましょう・〜しない？"],
                                                    ["How about 〜ing?（相手に）", "**Why don't you** 〜?", "〜したらどう？"],
                                                    ["as 〜 as **possible**", "as 〜 as ＋ 主語 ＋ **can**", "できるだけ〜"]])),
   ("過去の文なら", "as 〜 as possible ＝ as 〜 as ＋ 主語 ＋ **could**。")],
  miss=[("(2) で will を選ぶ", "possible（できる）と同じ意味は can")])

QA2 = QA(2, "with ⇔ whose／said to ⇔ asked", "形が変わる所に印",
         "2つの文がほぼ同じ意味になるように、（　）に入る語を〔　〕から選びなさい。",
         [("(1)", "I know a girl with blue eyes.<br>I know a girl (　) eyes are blue.　〔who・whose〕"),
          ("(2)", "She said to me, “What do you want?”<br>She (　) me what I wanted.　〔told・asked〕")], space=8)
AA2 = AP(U, "A 型の確認②", "whose ＋ 名詞・ask ＋ 人 ＋ 疑問詞", "(1) with blue eyes　(2) said to me, “What 〜?”", "(1) whose　(2) asked",
  [("(1) 「〜の…が」", "a girl **whose** eyes are blue（目が青い女の子）。whose のあとに**名詞**（eyes）が来る。"),
   ("(2) 質問を伝える", "said to 人, “疑問詞 〜?” → **asked** 人 ＋ 疑問詞 ＋ 主語 ＋ 動詞（時もそろえる：want → wanted）。")],
  miss=[("(2) で told を選ぶ", "もとの文は質問（?）なので asked")])

LEAD = "次の各組の英文がほぼ同じ意味になるように、（　）に入る最も適切なものを①〜④から1つずつ選びなさい。"
items = [
 MC(U, "(1)", "Why don't you 〜?「〜したらどう？」", "How about asking your teacher?<br>(　) don't you ask your teacher?",
    ["What", "Why", "How", "When"], 2, "How about 〜ing?（〜するのはどう？）＝ **Why don't you** 〜?（〜したらどう？）。",
    [("", "意味が合わない"), ("〜したらどう？", "○"), ("", "How don't you とは言わない"), ("", "意味が合わない")], cols=2),
 MC(U, "(2)", "as 〜 as possible ＝ as 〜 as 主語 can", "She ran as fast as possible.<br>She ran as fast as she (　).",
    ["can", "did", "could", "was"], 3, "as fast as possible（できるだけ速く）＝ as fast as she **could**。ran（過去）なので can → **could**。",
    [("", "過去の文なので could"), ("", "「走ったのと同じくらい」で意味がちがう"), ("できた", "○"), ("", "形が合わない")], cont=True, cols=2, pos=4),
 MC(U, "(3)", "whose ＋ 名詞", "I have a friend with a very big dog.<br>I have a friend (　) dog is very big.",
    ["who", "which", "whose", "what"], 3, "with a very big dog（とても大きな犬を持った）→ 友だち**の**犬がとても大きい → **whose** dog。",
    [("", "後ろに名詞（dog）が続かない"), ("", "人には使わない"), ("〜の（犬）", "○"), ("", "形が合わない")], cont=True, cols=2, pos=1),
 MC(U, "(4)", "too 〜 to … ＝ so 〜 that … can't", "This bag is too heavy to carry.<br>This bag is (　) heavy that I can't carry it.",
    ["too", "very", "so", "such"], 3, "too 〜 to …（〜すぎて…できない）＝ **so** 〜 that 主語 can't …。",
    [("", "too 〜 that とは言わない"), ("", "very 〜 that とは言わない"), ("とても〜なので", "○"), ("", "such は名詞の前")], cont=True, cols=2),
 MC(U, "(5)", "ask ＋ 人 ＋ 疑問詞 〜", "Mike said to me, “When is your birthday?”<br>Mike (　) me when my birthday was.",
    ["asked", "told", "said", "spoke"], 1, "said to me, “When 〜?”（質問）→ **asked** me when 〜（いつかとたずねた）。",
    [("たずねた", "○"), ("", "質問を伝えるときは使わない"), ("", "said me とは言わない"), ("", "spoke me とは言わない")], cont=True, cols=2, pos=2),
]
QB1 = QB("書きかえ（同じ意味になる語）", LEAD, [q for q, _ in items], space=6)
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for _, b in items]
