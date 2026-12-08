# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "The cat（　）Tama is lying … ― タマと呼ばれるねこ", "文の動詞は is", "1"),
    (2, "（　）you tell me …? ― 教えてくれませんか", "<b>たのむ</b>言い方", "2"),
    (3, "I（　）TV when my father came home", "came ＝ 過去のある時", "3"),
    (4, "I am（　）tired to study ― 疲れすぎて", "後ろの <b>to</b>", "4"),
    (5, "give（　）― あなたにカメラを", "give ＋ 人 ＋ もの", "5"),
])

q1 = qcard(1, "1", "", "名詞 ＋ 過去分詞（～と呼ばれる）",
 prob("The cat (　　) Tama is lying under the table." + ch("① called", "② to call", "③ was called", "④ which called")) +
 askline("「タマと<b>呼ばれる</b>ねこ」。文の動詞は is lying がもうある。") +
 chunks([("The cat", "ねこ", 1), ("called Tama", "タマと呼ばれる", 4), ("is lying", "横になっている", 2), ("under the table", "テーブルの下で", 0)]) +
 ans("①　called") +
 ox([("①", "called 呼ばれる", "○", "○", "The cat called Tama ＝ タマと呼ばれるねこ"), ("②", "to call 呼ぶための", "×", "意味が合わない", "ねこが「呼ぶ」側になる"),
     ("③", "was called", "×", "形が合わない", "動詞が is と2つになる"), ("④", "which called", "×", "形が合わない", "ねこが（タマを）呼んだことになる。which <b>is</b> called なら○")], head=("", "選択肢", "", "理由")) +
 miss("1つの文に動詞は1つ。後ろに is があるので、（　）は名詞を説明する形（called）。"))

q2 = qcard(2, "2", "", "Will you ～?（～してくれませんか）",
 prob("(　　) you tell me more about the accident?" + ch("① May", "② Shall", "③ Why", "④ Will")) +
 askline("「事故についてもっと<b>教えてくれませんか</b>」。相手に<b>たのむ</b>言い方。") +
 tbl(["言い方", "意味"], [[">Will you ～?", "～してくれませんか（たのむ）"], ["May I ～?", "～してもいいですか（主語は I）"], ["Shall I ～? ／ Shall we ～?", "～しましょうか（主語は I ／ we）"]]) +
 ans("④　Will") +
 ox([("①", "May", "×", "形が合わない", "May I ～? の形（May you とは言わない）"), ("②", "Shall", "×", "形が合わない", "Shall I ／ Shall we の形"),
     ("③", "Why", "×", "意味が合わない", "「なぜ教えるのか」になる"), ("④", "Will", "○", "○", "Will you ～? ＝ ～してくれませんか")], head=("", "選択肢", "", "理由")) +
 miss("May と Shall は主語が I（we）のときの形。you にたのむなら Will you ～? ／ Can you ～?"))

q3 = qcard(3, "3", "", "過去進行形（～していた）",
 prob("I (　　) TV when my father came home." + ch("① has watched", "② is watching", "③ was watching", "④ will watch")) +
 askline("「父が帰ってきた<b>とき</b>、テレビを<b>見ていた</b>」。came ＝ 過去。") +
 steps(["when my father <b>came</b> home → 過去のある時。", "その時に「～している最中だった」→ 過去進行形 <b>was ＋ ～ing</b>。"], cap="2つの手がかり") +
 ans("③　was watching") +
 ox([("①", "has watched", "×", "形が合わない", "主語 I に has は使わない／when ＋ 過去と使わない"), ("②", "is watching", "×", "時がちがう", "現在"),
     ("③", "was watching 見ていた", "○", "○", "過去進行形"), ("④", "will watch", "×", "時がちがう", "未来")], head=("", "選択肢", "", "理由")) +
 miss("when のあとの動詞（came）で時を決める。"))

q4 = qcard(4, "4", "", "too ～ to …（～すぎて…できない）",
 prob("I am (　　) tired to study hard." + ch("① much", "② so", "③ too", "④ very")) +
 askline("「<b>疲れすぎて</b>一生けんめい勉強できない」。後ろの <b>to</b> とセットの語。") +
 chunks([("I am", "私は", 0), ("too", "～すぎて", 4), ("tired", "疲れている", 1), ("to study hard", "一生けんめい勉強できない", 2)]) +
 ans("③　too") +
 ox([("①", "much", "×", "形が合わない", "much tired とは言わない"), ("②", "so", "×", "形が合わない", "so ～ that … とセット"),
     ("③", "too", "○", "○", "too ～ to … のセット"), ("④", "very", "×", "形が合わない", "very tired to study では意味が通らない")], head=("", "選択肢", "", "理由")) +
 miss("too ～ to … は not がなくても「できない」。so ～ that … can't と同じ意味。"))

q5 = qcard(5, "5", "", "give ＋ 人 ＋ もの",
 prob("I will give (　　) on your birthday." + chl("① a camera for you", "② a camera with you", "③ a camera you", "④ you a camera")) +
 askline("「あなたに<b>カメラをあげる</b>」の語順。") +
 tbl(["形", "例"], [[">give ＋ <b>人</b> ＋ <b>もの</b>", "give you a camera"], ["give ＋ <b>もの</b> ＋ <b>to</b> ＋ 人", "give a camera to you"]]) +
 ans("④　you a camera") +
 ox([("①", "a camera for you", "×", "形が合わない", "give は to を使う（for は buy ／ make）"), ("②", "a camera with you", "×", "形が合わない", ""),
     ("③", "a camera you", "×", "語順がちがう", "もの → 人 なら to が必要"), ("④", "you a camera", "○", "○", "give ＋ 人 ＋ もの")], head=("", "選択肢", "", "理由")) +
 miss("人を後ろにするなら to が必要（give a camera <b>to</b> you）。for を使うのは buy ／ make。"))

D3 = dict(n=3, title="適語（句）選択", pt="", head=ASK + INTRO3, qs=[q1, q2, q3, q4, q5])
