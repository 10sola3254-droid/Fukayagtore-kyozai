# -*- coding: utf-8 -*-
# 類題プリント 2024年度 第1回 英語 大問B（適語（句）選択）
from etool import *

META = EMETA(2024, 1, "B", "適語（句）選択")
U = "適語選択"

QA1 = QA(1, "during と while・in と of", "後ろの形で決める",
         "（　）に入る語を〔　〕から選びなさい。",
         [("(1)", "I slept (　) the movie.　〔while・during〕"),
          ("(2)", "I slept (　) I was watching the movie.　〔while・during〕"),
          ("(3)", "Ken is the tallest (　) the five boys.　〔in・of〕"),
          ("(4)", "Ken is the tallest (　) his class.　〔in・of〕")], space=8)
AA1 = AP(U, "A 型の確認①", "during と while・in と of", "(1)(2) 〜の間　(3)(4) 最上級", "(1) during　(2) while　(3) of　(4) in",
  [("後ろの形を見る", TABLE(["", "後ろ", "答え"], [["(1)", "名詞（the movie）", "**during**"], ["(2)", "主語＋動詞（I was watching）", "**while**"],
                                               ["(3)", "仲間・数（the five boys）", "**of**"], ["(4)", "場所・集団（his class）", "**in**"]]))],
  miss=[("(1) を while にする", "while のあとは文（主語＋動詞）")])

QA2 = QA(2, "動詞のあとの 〜ing・名詞の前の 〜ing", "enjoy・finish・stop は 〜ing",
         "（　）に入る語を〔　〕から選びなさい。",
         [("(1)", "We enjoyed (　) in the river.　〔to swim・swimming〕"),
          ("(2)", "Look at the (　) baby.　〔sleeping・slept〕"),
          ("(3)", "“Must I go now?” “No, you (　).”　〔mustn't・don't have to〕")], space=8)
AA2 = AP(U, "A 型の確認②", "〜ing の使い方・Must I 〜? の答え", "(1) enjoyed (　)　(2) the (　) baby　(3) Must I 〜? — No", "(1) swimming　(2) sleeping　(3) don't have to",
  [("形", TABLE(["", "形", "意味"], [["(1)", "enjoy ＋ **〜ing**", "〜して楽しむ"], ["(2)", "**〜ing** ＋ 名詞", "〜している（ねむっている赤ちゃん）"],
                                   ["(3)", "Must I 〜? → No, you **don't have to** / **need not**.", "いいえ、その必要はない"]]))],
  miss=[("(3) を mustn't にする", "mustn't は「〜してはいけない」。Must I 〜? の No の答えにはならない")])

LEAD = "次の英文の（　）に入る最も適切なものを、それぞれ①〜④から1つずつ選びなさい。"
items = [
 MC(U, "(1)", "during ＋ 名詞（期間）", "I worked at a bakery (　) the winter vacation.", ["while", "during", "if", "that"], 2,
    "後ろが**名詞**（the winter vacation）→ during（〜の間に）。while のあとは文。",
    [("〜する間", "後ろに主語＋動詞が必要"), ("〜の間に", "○"), ("もし〜なら", "意味が合わない"), ("", "意味が合わない")]),
 MC(U, "(2)", "finish 〜ing", "Have you finished (　) the dishes?", ["to wash", "washed", "washing", "wash"], 3,
    "finish のあと → **〜ing**（〜し終える）。", [("", "finish は to 〜 をとらない"), ("", "形が合わない"), ("洗い終える", "○"), ("", "原形は来ない")], cont=True),
 MC(U, "(3)", "最上級 ＋ of ＋ 仲間", "This is the most interesting (　) all the books.", ["in", "of", "than", "as"], 2,
    "後ろが all the books（**仲間・全部**）→ **of**。場所・集団なら in。",
    [("", "場所・集団のとき"), ("〜の中で", "○"), ("", "比較級のとき"), ("", "as 〜 as のとき")], cont=True),
 MC(U, "(4)", "〜ing ＋ 名詞「〜している」", "Who is that (　) girl?", ["smile", "smiled", "to smile", "smiling"], 4,
    "girl（名詞）の前 → **〜ing**「ほほえんでいる女の子」。",
    [("", "動詞の原形は名詞の前に置けない"), ("", "「ほほえまれた」で意味が合わない"), ("", "名詞の前に置けない"), ("ほほえんでいる", "○")], cont=True),
 MC(U, "(5)", "Must I 〜? — No, you don't have to.", "“(　) I finish this report today?” “No, you don't have to.”", ["May", "Can", "Must", "Will"], 3,
    "答えが **No, you don't have to.**（その必要はない）→ 質問は Must I 〜?（〜しなければなりませんか）。",
    [("〜してもいいですか", "答えは No, you may not."), ("〜できますか", "答えと合わない"), ("〜しなければなりませんか", "○"), ("〜するつもり？", "答えと合わない")], cont=True),
]
QB1 = QB("適語（句）選択", LEAD, [q for q, _ in items], space=6)
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for _, b in items]
