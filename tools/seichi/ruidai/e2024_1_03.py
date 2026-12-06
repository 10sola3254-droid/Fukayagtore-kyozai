# -*- coding: utf-8 -*-
# 類題プリント 2024年度 第1回 英語 大問C（書きかえ：同じ意味の文）
from etool import *

META = EMETA(2024, 1, "C", "書きかえ（同じ意味になる語句）")
U = "書きかえ"

QA1 = QA(1, "2つの文をくらべ、ちがう所に線を引く", "変わった所＝答えの場所",
         "2つの文がほぼ同じ意味になるように、（　）に入る語句を〔　〕から選びなさい。",
         [("(1)", "She can speak French.<br>She is (　) speak French.　〔able to・going to〕"),
          ("(2)", "I don't know how to use this machine.<br>I don't know (　) I should use this machine.　〔how・what〕")], space=8)
AA1 = AP(U, "A 型の確認①", "2つの文をくらべ、ちがう所に線を引く", "(1) can ＝ ?　(2) how to 〜 ＝ ?", "(1) able to　(2) how",
  [("ちがう所をくらべる", TABLE(["上の文", "下の文", "同じ意味の組"], [["**can** speak", "is (　) speak", "can ＝ **be able to**"],
                                                                  ["**how to** use", "(　) I should use", "how to 〜 ＝ **how** 主語 should 〜"]])),
   ("時に注意", "過去なら could ＝ **was / were able to**。")],
  miss=[("(1) を going to にする", "be going to は「〜するつもり」で can と意味がちがう")])

QA2 = QA(2, "比べる文・命令の文の書きかえ", "向き・人をそろえる",
         "2つの文がほぼ同じ意味になるように、（　）に入る語句を〔　〕から選びなさい。",
         [("(1)", "Tom is not as old as Ken.<br>Ken is (　) than Tom.　〔older・younger〕"),
          ("(2)", "My mother said to me, “Wash your hands.”<br>My mother told me (　) my hands.　〔to wash・washing〕")], space=8)
AA2 = AP(U, "A 型の確認②", "比べる文・命令の文の書きかえ", "(1) not as old as　(2) said to me, “〜.”", "(1) older　(2) to wash",
  [("(1) 主語が入れかわったら向きも反対", "「トムはケンほど年上ではない」→ ケンのほうが年上 → Ken is **older** than Tom。"),
   ("(2) 命令文 → tell ＋ 人 ＋ to 〜", "said to me, “Wash 〜.” → told me **to wash** 〜（〜するように言った）。")],
  miss=[("(1) で younger を選ぶ", "主語が Ken に変わっている。向きに注意")])

_MC = MC
MC = lambda *a, **k: _MC(*a, **{**k, "cols": 2})
LEAD = "次の各組の英文がほぼ同じ意味になるように、（　）に入る最も適切なものを①〜④から1つずつ選びなさい。"
items = [
 MC(U, "(1)", "could ＝ was able to", "My grandfather could swim fast when he was young.<br>My grandfather (　) swim fast when he was young.",
    ["had to", "was able to", "was going to", "did"], 2, "could（〜できた）＝ **was able to**。",
    [("〜しなければならなかった", "意味がちがう"), ("〜できた", "○"), ("〜するつもりだった", "意味がちがう"), ("", "後ろに swim が来られない")]),
 MC(U, "(2)", "where to 〜 ＝ どこで〜すればよいか", "Please tell me where I should buy the ticket.<br>Please tell me (　) buy the ticket.",
    ["how to", "what to", "where to", "when to"], 3, "where I should 〜（どこで〜すべきか）＝ **where to 〜**。",
    [("〜のしかた", "意味がちがう"), ("何を〜すべきか", "意味がちがう"), ("どこで〜すべきか", "○"), ("いつ〜すべきか", "意味がちがう")], cont=True),
 MC(U, "(3)", "with ＋ 名詞「〜を持った」", "I have a friend who has long hair.<br>I have a friend (　) long hair.",
    ["in", "on", "with", "for"], 3, "who has 〜（〜を持っている）＝ **with** 〜（〜のある・〜を持った）。",
    [("", "意味が合わない"), ("", "意味が合わない"), ("〜を持った", "○"), ("", "意味が合わない")], cont=True, pos=4),
 MC(U, "(4)", "比較級 than ＝ not as 〜 as（向きを逆に）", "This box is heavier than that one.<br>That box is (　) this one.",
    ["as heavy as", "heavier than", "not as heavy as", "the heaviest of"], 3,
    "「この箱はあの箱より重い」→ 主語が that box に変わる →「あの箱はこの箱**ほど重くない**」→ **not as heavy as**。",
    [("同じくらい重い", "意味がちがう"), ("より重い", "向きが反対"), ("ほど重くない", "○"), ("いちばん重い", "形が合わない")], cont=True, pos=1),
 MC(U, "(5)", "ask ＋ 人 ＋ to 〜「〜するようたのむ」", "Mary said to me, “Please help me.”<br>Mary asked me (　) her.",
    ["help", "helping", "helped", "to help"], 4, "said to 人, “Please 〜.”（〜してください）→ **ask ＋ 人 ＋ to 〜**（〜するようにたのむ）。",
    [("", "原形だけは来ない"), ("", "形が合わない"), ("", "形が合わない"), ("手伝うように", "○")], cont=True),
]
QB1 = QB("書きかえ（同じ意味になる語句）", LEAD, [q for q, _ in items], space=6)
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for _, b in items]
