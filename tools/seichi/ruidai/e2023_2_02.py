# -*- coding: utf-8 -*-
# 類題プリント 2023年度 第2回 英語 大問B（適語（句）選択）
from etool import *

META = EMETA(2023, 2, "B", "適語（句）選択")
U = "適語選択"

QA1 = QA(1, "動詞と名詞の決まった組・日にちの言い方", "組で覚える",
         "（　）に入る語を〔　〕から選びなさい。",
         [("(1)", "Please (　) a picture of your dog.　〔draw・write〕"),
          ("(2)", "She is wearing (　).　〔a glasses・glasses〕"),
          ("(3)", "I'll call you the day (　) tomorrow.　〔after・before〕"),
          ("(4)", "I met him the day (　) yesterday.　〔after・before〕")], space=8)
AA1 = AP(U, "A 型の確認①", "決まった組・日にちの言い方", "(1) 絵を〜　(2) めがね　(3) 明日の後　(4) きのうの前", "(1) draw　(2) glasses　(3) after　(4) before",
  [("決まった組", TABLE(["英語", "意味"], [["**draw** a picture / a map", "（線で）絵・地図をかく"], ["**write** a letter", "（文字を）書く"],
                                          ["wear **glasses**", "めがねをかける（glasses はいつも複数）"],
                                          ["the day **after** tomorrow", "あさって"], ["the day **before** yesterday", "おととい"]]))],
  miss=[("(1) を write にする", "絵や地図は draw")])

QA2 = QA(2, "目的の to 〜・that（もの・動物）", "後ろの形を見る",
         "（　）に入る語を〔　〕から選びなさい。",
         [("(1)", "I went to the store (　) some milk.　〔to buy・buying〕"),
          ("(2)", "I have a cat (　) has blue eyes.　〔who・that〕"),
          ("(3)", "This is the book (　) is popular among students.　〔which・who〕")], space=8)
AA2 = AP(U, "A 型の確認②", "目的の to 〜・that / which", "(1) 店に行った目的　(2)(3) 前の名詞がもの・動物", "(1) to buy　(2) that　(3) which",
  [("後ろの形・前の名詞を見る", TABLE(["", "目じるし", "答え"], [["(1)", "「〜を買うために」", "**to** ＋ 動詞の原形"], ["(2)", "a cat（動物）", "**that** / which"],
                                                     ["(3)", "the book（もの）", "**which** / that"]])),
   ("型", "人 → who・that ／ もの・動物 → **which・that**。")],
  miss=[("(2) を who にする", "who は人だけ")])

LEAD = "次の英文の（　）に入る最も適切なものを、それぞれ①〜④から1つずつ選びなさい。"
items = [
 MC(U, "(1)", "wear glasses「めがねをかける」", "My grandfather wears (　) when he reads the newspaper.", ["hats", "glasses", "shoes", "gloves"], 2,
    "「新聞を読むときに〜を身につける」→ **glasses**（めがね）。wear glasses ＝ めがねをかける。",
    [("ぼうし", "読むときに使わない"), ("めがね", "○"), ("くつ", "読むときに使わない"), ("手ぶくろ", "読むときに使わない")]),
 MC(U, "(2)", "draw a map「地図をかく」", "Ken (　) a map on the paper to show me the way to his house.", ["wrote", "drew", "took", "made up"], 2,
    "地図を（線で）かく → **draw** → 過去形 **drew**。",
    [("（文字を）書いた", "地図には使わない"), ("（線で）かいた", "○"), ("とった", "意味が合わない"), ("作り上げた（話を）", "意味が合わない")], cont=True, pos=3),
 MC(U, "(3)", "to 〜「〜するために」", "Many students go to the library (　) for the test.", ["study", "studied", "studying", "to study"], 4,
    "「テスト勉強を**するために**図書館に行く」→ 目的の **to ＋ 原形**。",
    [("", "動詞が2つ並んでしまう"), ("", "形が合わない"), ("", "目的を表せない"), ("勉強するために", "○")], cont=True),
 MC(U, "(4)", "もの・動物 ＋ that（主格）", "I saw some dogs (　) were running in the park.", ["who", "what", "that", "whose"], 3,
    "前の名詞が dogs（**動物**）、後ろが動詞（were running）→ **that**（which も可）。",
    [("", "人だけに使う"), ("", "前に名詞があるときは使わない"), ("", "○"), ("", "後ろに名詞が必要")], cont=True, pos=1),
 MC(U, "(5)", "the day before yesterday「おととい」", "I went to see a movie the day (　) yesterday.", ["after", "before", "next", "last"], 2,
    "went（過去）→ 過去の日 →「きのうの前の日」＝ the day **before** yesterday（おととい）。",
    [("", "the day after yesterday は「きょう」になる"), ("おととい", "○"), ("", "形が合わない"), ("", "形が合わない")], cont=True, pos=4),
]
QB1 = QB("適語（句）選択", LEAD, [q for q, _ in items], space=6)
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for _, b in items]
