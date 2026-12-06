# -*- coding: utf-8 -*-
# 類題プリント 2026年度 第1回 英語 大問B（適語（句）選択）
from etool import *

META = EMETA(2026, 1, "B", "適語（句）選択")
U = "適語選択"

QA1 = QA(1, "主語の中心と「いつ」を見て形を決める", "主語・時を先に見る",
         "（　）に入る語を〔　〕から選びなさい。",
         [("(1)", "One of the boys (　) my brother.　〔is・are〕"),
          ("(2)", "My parents (　) in Tokyo last year.　〔are・were〕"),
          ("(3)", "Each student (　) a computer at this school.　〔has・have〕")], space=10)
AA1 = AP(U, "A 型の確認①", "主語の中心と「いつ」を見て形を決める",
  "(1) One of the boys (　) my brother.　(2) My parents (　) in Tokyo last year.　(3) Each student (　) a computer …",
  "(1) is　(2) were　(3) has",
  [("① 主語の中心（だれが・何が）に線を引く",
    TABLE(["文", "主語の中心", "1人？2人以上？"], [["(1)", "**One** of the boys", "1人"], ["(2)", "My **parents**", "2人"], ["(3)", "**Each** student", "1人ずつ"]])),
   ("② 時を表す語を見る",
    ["(1)(3) は時の語がない → 今のこと（現在形）。(2) は **last year** → 過去。",
     "(1) 1人・今 → **is**　(2) 2人・過去 → **were**　(3) 1人・今 → **has**"])],
  miss=[("(1) で boys につられて are にする", "主語の中心は One（1人）"), ("(3) で student のあとだから have", "Each ＋ 単数 → 3人称単数 has")])

QA2 = QA(2, "（　）の後ろの語を見て決める", "後ろの語がヒント",
         "（　）に入る語を〔　〕から選びなさい。",
         [("(1)", "I have known him (　) 2020.　〔for・since〕"),
          ("(2)", "The bag was (　) heavy that I couldn't carry it.　〔so・too〕"),
          ("(3)", "Kyoto is famous (　) its old temples.　〔for・as〕")], space=10)
AA2 = AP(U, "A 型の確認②", "（　）の後ろの語を見て決める",
  "(1) I have known him (　) 2020.　(2) The bag was (　) heavy that …　(3) Kyoto is famous (　) its old temples.",
  "(1) since　(2) so　(3) for",
  [("後ろの語と組になる形を思い出す",
    TABLE(["後ろにあるもの", "組になる形", "意味"],
          [["2020（始まった時）", "**since** 2020", "2020年から（ずっと）"], ["that I couldn't …", "**so** 〜 that …", "とても〜なので…"],
           ["its old temples", "be famous **for** 〜", "〜で有名だ"]])),
   ("for と since のちがい", ["for ＋ **期間**（for three years 3年間）、since ＋ **始まった時**（since 2020 2020年から）。"])],
  miss=[("(2) を too にする", "too は「too 〜 to …」。後ろが that なら so")])

LEAD = "次の英文の（　）に入る最も適切なものを、それぞれ①〜④から1つずつ選びなさい。"
items = [
 MC(U, "(1)", "主語の中心が1人・過去", "Each of the players (　) very tired after the game last night.",
    ["was", "were", "is", "are"], 1, "主語の中心は **Each**（1人ずつ）、**last night** → 過去。1人・過去 → was。",
    [("疲れていた（1人）", "Each ＋ last night"), ("疲れていた（複数）", "players につられた形"), ("疲れている（今）", "last night と合わない"), ("疲れている（今・複数）", "時も数も合わない")],
    miss=[("すぐ前の players を見て were", "主語の中心は Each")]),
 MC(U, "(2)", "「〜のもの」は mine", "This umbrella is not yours. It's (　).",
    ["my", "me", "mine", "I"], 3, "is のあとに名詞がない → 「私の**もの**」＝ mine。",
    [("私の（＋名詞が必要）", "後ろに名詞がない"), ("私を・私に", "意味が合わない"), ("私のもの", "○"), ("私は", "形が合わない")], cont=True),
 MC(U, "(3)", "a ＋ 形容詞 ＋ 名詞（人）", "Ken is a very fast (　). He won the race.",
    ["runs", "run", "running", "runner"], 4, "a very fast のあと → **名詞（人）**。「走る人」＝ runner。",
    [("走る（動詞）", "a のあとに動詞は来ない"), ("走る（原形）", "人を表さない"), ("走っている", "名詞（人）ではない"), ("走る人・選手", "○")], cont=True),
 MC(U, "(4)", "for ＋ 期間 → 現在完了", "We (　) this town for ten years.",
    ["live", "lived", "have lived in", "are living"], 3, "for ten years（10年間ずっと）→ **have ＋ 過去分詞**。live in 〜 で「〜に住む」。",
    [("住んでいる", "「ずっと」を表せない"), ("住んでいた", "for 〜 と今まで続く話に合わない"), ("ずっと住んでいる", "○（in も必要）"), ("住んでいるところ", "in がなく、続いた期間も表せない")],
    miss=[("have lived だけを探す", "this town の前に in が必要 → have lived in")], cont=True),
 MC(U, "(5)", "命令文, or 〜「さもないと」", "Hurry up, (　) you will miss the bus.",
    ["and", "or", "but", "so"], 2, "後ろ「バスに乗りおくれる」は**悪いこと** → 命令文, **or** 〜（さもないと）。",
    [("そうすれば乗りおくれる", "後ろが悪いことなので×"), ("さもないと乗りおくれる", "○"), ("しかし", "命令文, but … の形は使わない"), ("だから", "意味が合わない")], cont=True),
 MC(U, "(6)", "Which … like better, A or B?", "Which do you like (　), summer or winter?",
    ["good", "well", "better", "best"], 3, "2つ（summer と winter）を比べて「どちらがより好きか」→ like **better**。",
    [("良い", "比べる形ではない"), ("よく", "比べる形ではない"), ("より好き", "○ 2つを比べる"), ("いちばん好き", "3つ以上を比べるとき")], cont=True),
 MC(U, "(7)", "want to ＋ 動詞の原形", "My sister wants (　) a nurse in the future.",
    ["be", "to be", "being", "is"], 2, "want のあと → **to ＋ 動詞の原形**（〜したい）。",
    [("なる（原形だけ）", "want のあとに原形だけは来ない"), ("なること", "○ want to be"), ("なること（ing）", "want は to 〜 をとる"), ("である", "動詞が2つ並ぶ")], cont=True),
 MC(U, "(8)", "so 〜 that …", "The question was (　) easy that everyone answered it.",
    ["very", "too", "so", "such"], 3, "後ろに **that** → **so** 〜 that …（とても〜なので…）。",
    [("とても", "that と組にならない"), ("〜すぎる", "too 〜 to … の形"), ("とても〜なので", "○"), ("such", "such のあとは a/an ＋ 名詞")], cont=True),
 MC(U, "(9)", "be known for 〜「〜で知られる」", "This restaurant is (　) for its delicious curry.",
    ["known", "knowing", "know", "knew"], 1, "後ろに **for** → be **known for** 〜（〜で知られている）。",
    [("知られている", "○ be known for"), ("知っている（ing）", "be のあとで意味が合わない"), ("知る（原形）", "be のあとに原形は来ない"), ("知った（過去形）", "be のあとに過去形は来ない")], cont=True),
 MC(U, "(10)", "もの ＋ which ＋ 動詞", "The bus (　) goes to the station leaves at 8:10.",
    ["who", "which", "what", "where"], 2, "前が**もの**（The bus）、後ろが**動詞**（goes）→ **which**（that も可）。",
    [("人のとき", "前は The bus（もの）"), ("もの ＋ 動詞", "○"), ("〜すること・もの", "前の名詞を説明できない"), ("場所 ＋ 主語 ＋ 動詞", "後ろに主語がない")], cont=True),
]
QB1 = QB("適語（句）選択", LEAD, [q for q, _ in items], space=6)
SEQ = [("q", QA1), ("a", AA1), ("q", QA2), ("a", AA2), ("q", QB1)] + [("a", b) for _, b in items]
