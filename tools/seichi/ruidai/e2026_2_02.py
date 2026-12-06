# -*- coding: utf-8 -*-
# 類題プリント 2026年度 第2回 英語 大問B（適語（句）選択）
from etool import *

META = EMETA(2026, 2, "B", "適語（句）選択")
U = "適語選択"

QA1 = QA(1, "時を表す語から動詞の形を決める", "every・for・since・last に印",
         "（　）に入る語句を〔　〕から選びなさい。",
         [("(1)", "My father (　) a newspaper every morning.　〔reads・is reading〕"),
          ("(2)", "We (　) here for three years.　〔live・have lived〕"),
          ("(3)", "Don't (　) noisy in the library.　〔be・are〕")], space=10)
AA1 = AP(U, "A 型の確認①", "時を表す語から動詞の形を決める", "(1) every morning　(2) for three years　(3) Don't (　) noisy",
  "(1) reads　(2) have lived　(3) be",
  [("印をつけた語と形の組",
    TABLE(["印をつける語", "動詞の形", "例"],
          [["every 〜（毎〜）", "現在形（習慣）。主語が3人称単数なら -s", "My father **reads** …"],
           ["for ＋ 期間・since ＋ 始まり", "have ＋ 過去分詞（ずっと）", "We **have lived** …"],
           ["Don't ＋ （　）＋ 形容詞", "be（原形）", "Don't **be** noisy."]])),
   ("たしかめ", ["noisy（うるさい）は形容詞 → 動詞がないので be が必要。命令文はいつも原形 → be。"])],
  miss=[("(3) を are にする", "Don't のあとは原形 → be")])

QA2 = QA(2, "答えの文・前後の文から語を決める", "答えや前後の意味を見る",
         "（　）に入る語を〔　〕から選びなさい。",
         [("(1)", "“(　) do you go to school?” “By train.”　〔How・Why〕"),
          ("(2)", "I didn't eat lunch. My brother didn't, (　).　〔too・either〕"),
          ("(3)", "Tomorrow is Sunday. You (　) get up early.　〔must・don't have to〕")], space=10)
AA2 = AP(U, "A 型の確認②", "答えの文・前後の文から語を決める", "(1) By train.　(2) 否定文の「〜も」　(3) 日曜日", "(1) How　(2) either　(3) don't have to",
  [("ヒントの場所",
    TABLE(["", "ヒント", "答え"], [["(1)", "答えが By train.（電車で）＝ 方法", "**How**（どうやって）"],
                                 ["(2)", "否定文（didn't）の「〜も」", "**either**（肯定文なら too）"],
                                 ["(3)", "明日は日曜日 → 早起きは必要ない", "**don't have to**（〜しなくてよい）"]]))],
  miss=[("(3) を must not にする", "must not は「〜してはいけない」。日曜は「しなくてよい」")])

LEAD = "次の英文の（　）に入る最も適切なものを、それぞれ①〜④から1つずつ選びなさい。"
items = [
 MC(U, "(1)", "Don't ＋ be ＋ 形容詞", "Don't (　) afraid of making mistakes.", ["is", "be", "are", "being"], 2,
    "Don't のあと → 動詞の**原形**。afraid（こわがって）は形容詞 → **be**。",
    [("", "原形ではない"), ("（〜で）あってはいけない", "○"), ("", "原形ではない"), ("", "Don't のあとに ing は来ない")]),
 MC(U, "(2)", "since ＋ 始まり → 現在完了", "Mr. Sato (　) English at this school since 2019.",
    ["teaches", "taught", "has taught", "is teaching"], 3, "**since 2019**（2019年から）→ have/has ＋ 過去分詞。",
    [("教えている", "since と使えない"), ("教えた", "since と使えない"), ("ずっと教えている", "○"), ("教えているところ", "since と使えない")], cont=True),
 MC(U, "(3)", "毎日の習慣 → 現在形（3単現）", "My sister (　) her dog in the park every evening.",
    ["walks", "walk", "walking", "to walk"], 1, "**every evening** → 習慣 → 現在形。主語 My sister は3人称単数 → **-s**。",
    [("散歩させる", "○"), ("", "3人称単数の -s がない"), ("", "動詞がない文になる"), ("", "動詞がない文になる")], cont=True),
 MC(U, "(4)", "人 ＋ that（目的格）", "The boy (　) I saw at the station was Ken's brother.",
    ["which", "what", "that", "where"], 3, "前が**人**（The boy）、後ろが「主語＋動詞」（I saw）→ **that**（who も可）。",
    [("もののとき", "前は人"), ("", "前の名詞を説明できない"), ("（私が見た）", "○"), ("場所", "前は人")], cont=True),
 MC(U, "(5)", "理由をつなぐ because", "I stayed home yesterday (　) it was raining hard.",
    ["but", "because", "if", "or"], 2, "「家にいた」←「雨が強く降っていた」＝ **理由** → because。",
    [("しかし", "前後が反対の内容ではない"), ("〜なので", "○ 理由"), ("もし〜なら", "昨日のこと・意味が合わない"), ("または", "意味が合わない")], cont=True),
 MC(U, "(6)", "don't have to「〜しなくてよい」", "I already finished my homework. I (　) do it tonight.",
    ["must", "have to", "don't have to", "can"], 3, "前の文「もう宿題は終わった」→ 今夜は**しなくてよい**。",
    [("しなければならない", "終わっているので×"), ("しなければならない", "終わっているので×"), ("しなくてよい", "○"), ("できる", "意味が合わない")], cont=True),
 MC(U, "(7)", "答えが For two weeks. → How long", "“(　) will you stay in Canada?” “For two weeks.”",
    ["How long", "How many", "How much", "How old"], 1, "答えが **For two weeks.**（2週間）＝ **期間** → How long。",
    [("どのくらいの間", "○"), ("いくつ", "数をたずねる"), ("いくら", "値段・量"), ("何歳", "年れい")], cont=True),
 MC(U, "(8)", "hope to ＋ 動詞の原形", "I hope (　) a doctor in the future.", ["become", "to become", "becoming", "became"], 2,
    "hope のあと → **to ＋ 動詞の原形**（〜したいと思う）。",
    [("", "hope のあとに原形だけは来ない"), ("〜になることを望む", "○"), ("", "hope は 〜ing をとらない"), ("", "過去形は来ない")], cont=True),
 MC(U, "(9)", "否定文の「〜も」は either", "Tom can't swim. His sister can't swim, (　).", ["too", "also", "either", "so"], 3,
    "can't の**否定文**で「〜も（できない）」→ **either**。",
    [("〜も", "肯定文のとき"), ("〜も", "文の最後に置かない"), ("〜も（否定文）", "○"), ("だから", "意味が合わない")], cont=True),
 MC(U, "(10)", "As soon as 〜「〜するとすぐに」", "(　) the bell rang, the students ran out of the classroom.",
    ["Before", "Until", "As soon as", "Though"], 3, "「ベルが鳴る」→**すぐに**「生徒が走り出た」→ As soon as。",
    [("〜の前に", "鳴る前に走り出るのは変"), ("〜まで", "意味が合わない"), ("〜するとすぐに", "○"), ("〜だけれども", "意味が合わない")], cont=True),
]
QB1 = QB("適語（句）選択", LEAD, [q for q, _ in items], space=6)
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for _, b in items]
