# -*- coding: utf-8 -*-
# 類題プリント 2025年度 第2回 英語 大問B（適語（句）選択）
from etool import *

META = EMETA(2025, 2, "B", "適語（句）選択")
U = "適語選択"

QA1 = QA(1, "動詞のあとの形（to 〜・人＋もの）", "動詞ごとに覚える",
         "（　）に入る語句を〔　〕から選びなさい。",
         [("(1)", "We decided (　) a party for Ms. Kato.　〔having・to have〕"),
          ("(2)", "My aunt (　) me a nice watch.　〔gave・said〕"),
          ("(3)", "I have never (　) to Okinawa.　〔gone・been〕")], space=8)
AA1 = AP(U, "A 型の確認①", "動詞のあとの形", "decided (　)／(　) me a watch／have never (　) to", "(1) to have　(2) gave　(3) been",
  [("動詞ごとの形", TABLE(["形", "意味"], [["decide **to** 〜", "〜することに決める（want・hope・plan も to 〜）"],
                                         ["give / tell / show ＋ **人 ＋ もの**", "人にものをあげる・話す・見せる"],
                                         ["have never **been** to 〜", "〜に行ったことがない（経験）"]])),
   ("say と tell", "say は「人 ＋ もの」の形をとらない（say to 人）。tell ＋ 人 ＋ 話 はOK。")],
  miss=[("(3) を gone にする", "have gone to 〜 は「行ってしまった（今ここにいない）」")])

QA2 = QA(2, "How ＋ 形容詞・whose ＋ 名詞", "後ろの語・答えを見る",
         "（　）に入る語を〔　〕から選びなさい。",
         [("(1)", "“How (　) is it from here to the park?” “About two kilometers.”　〔long・far〕"),
          ("(2)", "I have a friend (　) father is a pilot.　〔who・whose〕"),
          ("(3)", "We were surprised (　) the big fish.　〔at・for〕")], space=8)
AA2 = AP(U, "A 型の確認②", "How ＋ 形容詞・whose ＋ 名詞", "(1) How (　) … About two kilometers.　(2) a friend (　) father　(3) surprised (　)", "(1) far　(2) whose　(3) at",
  [("ヒントの場所", TABLE(["", "ヒント", "答え"], [["(1)", "答えが距離（2キロ）", "How **far**（どのくらい遠い）"],
                                                 ["(2)", "（　）のあとに名詞 father ＋「その友だちの父」", "**whose**（その〜が）"],
                                                 ["(3)", "be surprised と組", "**at**（〜におどろく）"]]))],
  miss=[("(2) を who にする", "who のあとはふつう動詞。名詞が続いて「〜の」なら whose")])

LEAD = "次の英文の（　）に入る最も適切なものを、それぞれ①〜④から1つずつ選びなさい。"
items = [
 MC(U, "(1)", "but「しかし」で2つの文をつなぐ", "I went to the bookstore, (　) it was closed.", ["and", "but", "so", "or"], 2,
    "「本屋に行った」と「閉まっていた」は**反対の結果** → but。",
    [("そして", "反対の内容をつなげない"), ("しかし", "○"), ("だから", "行った理由ではない"), ("または", "意味が合わない")]),
 MC(U, "(2)", "plan to 〜「〜するつもりだ」", "We are planning (　) Hokkaido this winter.", ["visit", "visiting", "to visit", "visited"], 3,
    "plan のあと → **to ＋ 動詞の原形**。", [("", "原形だけは来ない"), ("", "plan は to 〜 をとる"), ("訪れること", "○"), ("", "過去形は来ない")], cont=True),
 MC(U, "(3)", "show ＋ 人 ＋ もの", "Could you (　) me your new photos?", ["show", "say", "speak", "talk"], 1,
    "me（人）＋ your new photos（もの）→ 「人にものを見せる」**show**。",
    [("見せる", "○"), ("言う", "say ＋ 人 ＋ もの の形はない"), ("話す", "形が合わない"), ("話す", "形が合わない")], cont=True, pos=4),
 MC(U, "(4)", "since ＋ 始まり", "He has been sick in bed (　) last Friday.", ["for", "since", "from", "during"], 2,
    "last Friday は**始まった時** → since。期間（three days など）なら for。",
    [("〜の間", "後ろが期間のとき"), ("〜から（ずっと）", "○"), ("〜から", "現在完了とは since"), ("〜の間に", "意味が合わない")], cont=True),
 MC(U, "(5)", "人 ＋ who（主格）", "The woman (　) is standing by the door is my aunt.", ["which", "who", "whose", "what"], 2,
    "前が**人**（The woman）、後ろが**動詞**（is standing）→ who。",
    [("ものに使う", "前は人"), ("（ドアのそばに立っている）", "○"), ("", "後ろに名詞がない"), ("", "前の名詞を説明できない")], cont=True, pos=3),
 MC(U, "(6)", "How often 〜?「どのくらいの回数」", "“How (　) do you play tennis?” “Twice a week.”", ["long", "many", "often", "much"], 3,
    "答えが **Twice a week**（週に2回）＝ 回数 → How often。",
    [("期間・長さ", "答えが期間ではない"), ("数", "How many ＋ 名詞"), ("どのくらいの頻度", "○"), ("量・値段", "意味が合わない")], cont=True),
 MC(U, "(7)", "have ＋ 過去分詞（経験）", "I have (　) that movie three times.", ["see", "saw", "seen", "seeing"], 3,
    "have のあと → **過去分詞**。three times（3回）→ 経験。see の過去分詞は seen。",
    [("", "原形"), ("", "過去形"), ("見たことがある", "○"), ("", "ing 形")], cont=True),
 MC(U, "(8)", "名詞 ＋ 過去分詞「〜された」", "This is a letter (　) in English.", ["write", "wrote", "writing", "written"], 4,
    "手紙は書か**れる** → 過去分詞 written が a letter を後ろから説明。",
    [("", "原形"), ("", "過去形"), ("書いている", "手紙は書かない"), ("書かれた", "○")], cont=True),
 MC(U, "(9)", "whose ＋ 名詞「その〜が」", "I know a boy (　) mother is a famous singer.", ["who", "whose", "which", "that"], 2,
    "（　）のあとに名詞 mother。「その男の子の母が有名な歌手」→ **whose**。",
    [("", "後ろが名詞なので×"), ("その〜が", "○"), ("", "前は人"), ("", "後ろが名詞なので×")], cont=True, pos=1),
 MC(U, "(10)", "be pleased with 〜「〜に満足している」", "My teacher was pleased (　) my report.", ["with", "at", "in", "of"], 1,
    "be pleased **with** 〜（〜が気に入る・満足する）。be surprised **at**、be interested **in** と区別して覚える。",
    [("〜に満足", "○"), ("", "surprised と組"), ("", "interested と組"), ("", "afraid・proud と組")], cont=True, pos=3),
]
QB1 = QB("適語（句）選択", LEAD, [q for q, _ in items], space=6)
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for _, b in items]
