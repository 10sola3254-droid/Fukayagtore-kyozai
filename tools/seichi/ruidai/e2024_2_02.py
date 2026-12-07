# -*- coding: utf-8 -*-
# 類題プリント 2024年度 第2回 英語 大問B（適語（句）選択）
from etool import *

META = EMETA(2024, 2, "B", "適語（句）選択")
U = "適語選択"

QA1 = QA(1, "時を表す語と前置詞", "at・on・in",
         "（　）に入る語を〔　〕から選びなさい。",
         [("(1)", "The movie starts (　) seven o'clock.　〔at・in〕"),
          ("(2)", "I was born (　) May 5.　〔on・in〕"),
          ("(3)", "We have a lot of snow (　) winter.　〔on・in〕")], space=8)
AA1 = AP(U, "A 型の確認①", "時を表す前置詞", "(1) 時刻　(2) 日付　(3) 季節", "(1) at　(2) on　(3) in",
  [("使い分け", TABLE(["前置詞", "後ろ", "例"], [["**at**", "時刻（点）", "at seven・at noon"], ["**on**", "日・曜日", "on May 5・on Sunday"],
                                               ["**in**", "月・季節・年（広い）", "in May・in winter・in 2024"]]))],
  miss=[("(2) を in にする", "月だけなら in May、日付まであれば on May 5")])

QA2 = QA(2, "助動詞のあと・名詞の前の形", "形を決めるルール",
         "（　）に入る語を〔　〕から選びなさい。",
         [("(1)", "You should (　) your room.　〔clean・cleans〕"),
          ("(2)", "This is (　) bike.　〔my・me〕"),
          ("(3)", "My father usually (　) coffee in the morning.　〔drinks・is drinking〕")], space=8)
AA2 = AP(U, "A 型の確認②", "助動詞のあと・名詞の前・習慣", "(1) should (　)　(2) (　) bike　(3) usually (　)", "(1) clean　(2) my　(3) drinks",
  [("ルール", TABLE(["", "ルール"], [["(1)", "助動詞（can・must・should・will）のあと → **動詞の原形**"], ["(2)", "名詞の前 → 「〜の」の形（my・your・his・her）"],
                                     ["(3)", "usually・sometimes（習慣）→ **現在形**（主語が3人称単数なら -s）"]]))],
  miss=[("(1) を cleans にする", "助動詞のあとはいつも原形")])

LEAD = "次の英文の（　）に入る最も適切なものを、それぞれ①〜④から1つずつ選びなさい。"
items = [
 MC(U, "(1)", "習慣は現在形（3単現）", "My sister often (　) the piano after dinner.", ["play", "plays", "played", "is playing"], 2,
    "often（よく）＝ **習慣** → 現在形。主語 My sister は3人称単数 → **plays**。",
    [("", "3単現の -s がない"), ("（よく）ひく", "○"), ("", "過去のことではない"), ("", "今している最中ではない")]),
 MC(U, "(2)", "曜日の前は on", "We don't have school (　) Sundays.", ["at", "in", "on", "for"], 3,
    "曜日の前 → **on**。", [("", "時刻のとき"), ("", "月・季節・年のとき"), ("", "○"), ("", "期間のとき")], cont=True),
 MC(U, "(3)", "名詞の前は「〜の」の形", "Is this (　) umbrella, Ken?", ["you", "your", "yours", "yourself"], 2,
    "umbrella（名詞）の前 → 「あなた**の**」＝ your。",
    [("あなたは・あなたを", "名詞の前に置けない"), ("あなたの", "○"), ("あなたのもの", "後ろに名詞は来ない"), ("あなた自身", "意味が合わない")], cont=True, pos=4),
 MC(U, "(4)", "助動詞のあとは動詞の原形", "You must (　) your homework before dinner.", ["finish", "finishes", "finished", "finishing"], 1,
    "must（助動詞）のあと → **動詞の原形**。",
    [("終える", "○"), ("", "3単現の形は使わない"), ("", "過去形は使わない"), ("", "ing 形は使わない")], cont=True, pos=3),
 MC(U, "(5)", "too 〜 to …「〜すぎて…できない」", "This tea is too hot (　) drink.", ["for", "to", "with", "in"], 2,
    "**too 〜 to …**（〜すぎて…できない）→ 「熱すぎて飲めない」。",
    [("", "for のあとに動詞の原形は来ない"), ("〜すぎて…できない", "○"), ("", "形が合わない"), ("", "形が合わない")], cont=True),
]
QB1 = QB("適語（句）選択", LEAD, [q for q, _ in items], space=6)
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for _, b in items]
