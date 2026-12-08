# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "He is known（　）everyone ― みんなに知られている", "be known とセットの語", "1"),
    (2, "Have you finished …（　）? ― もう終えた？", "現在完了の疑問文の最後", "2"),
    (3, "the watch（　）by Ken ― ケンにこわされた", "by ＝ ～によって", "3"),
    (4, "I had breakfast,（　）I'm hungry", "前と後ろは反対の内容か", "4"),
    (5, "I don't know where（　）", "文の中の疑問文の語順", "5"),
])

q1 = qcard(1, "1", "", "be known to ～（～に知られている）",
 prob("He is known (　　) everyone." + ch("① at", "② for", "③ on", "④ to")) +
 askline("「彼は<b>みんなに</b>知られている」。known の後ろに<b>人</b>（everyone）。") +
 tbl(["形", "意味", "後ろに来るもの"], [[">be known to ～", "～に知られている", "<b>人</b>（everyone など）"], ["be known for ～", "～で知られている", "<b>理由</b>（kindness など）"]]) +
 ans("④　to") +
 ox([("①", "at", "×", "形が合わない", ""), ("②", "for（～で知られている）", "×", "意味が合わない", "後ろが人なので for ではない"),
     ("③", "on", "×", "形が合わない", ""), ("④", "to（～に知られている）", "○", "○", "known to everyone")], head=("", "選択肢", "", "理由")) +
 miss("be known by ～ も見かけるが、「みんなに知られている」は be known <b>to</b>。for は「理由」。"))

q2 = qcard(2, "2", "", "現在完了の疑問文 ＋ yet（もう）",
 prob("Have you finished your homework (　　)?" + ch("① before", "② either", "③ since", "④ yet")) +
 askline("「<b>もう</b>宿題を終えましたか」。Have you ～? の文の最後に置く語。") +
 tbl(["語", "使う文", "意味"], [[">yet", "疑問文 ／ 否定文", "もう（？）／まだ（～ない）"], ["already", "ふつうの文", "もう・すでに"], ["either", "否定文", "～もまた（…ない）"]]) +
 ans("④　yet") +
 ox([("①", "before 以前に", "×", "意味が合わない", "「以前に終えたか」は不自然"), ("②", "either ～も", "×", "形が合わない", "否定文で使う"),
     ("③", "since ～から", "×", "形が合わない", "後ろに始まった時が必要"), ("④", "yet もう", "○", "○", "疑問文の yet ＝ もう")], head=("", "選択肢の意味", "", "理由")) +
 miss("yet は疑問文で「もう」、否定文で「まだ」。どちらも文の<b>最後</b>に置く。"))

q3 = qcard(3, "3", "", "名詞 ＋ 過去分詞（～された…）",
 prob("This is the watch (　　) by Ken." + ch("① break", "② breaking", "③ broke", "④ broken")) +
 askline("「これはケン<b>によってこわされた</b>時計だ」。by Ken（ケンによって）。") +
 chunks([("This is", "これは～だ", 0), ("the watch", "時計", 1), ("broken", "こわされた", 4), ("by Ken", "ケンによって", 2)]) +
 ans("④　broken") +
 ox([("①", "break（原形）", "×", "形が合わない", "動詞が is と2つになる"), ("②", "breaking こわしている", "×", "形が合わない", "時計がこわしていることになる"),
     ("③", "broke（過去形）", "×", "形が合わない", "動詞が is と2つになる"), ("④", "broken こわされた", "○", "○", "名詞 ＋ 過去分詞 ＋ by ～")], head=("", "選択肢", "", "理由")) +
 miss("by ～（～によって）があれば「される」側。時計はこわされる側なので過去分詞。"))

q4 = qcard(4, "4", "", "but（しかし）",
 prob("I had breakfast, (　　) I'm hungry." + ch("① but", "② for", "③ or", "④ so")) +
 askline("「朝食を食べた」と「おなかがすいている」は、ふつうは<b>反対</b>のこと。") +
 chunks([("I had breakfast", "朝食を食べた", 1), ("but", "しかし", 4), ("I'm hungry", "おなかがすいている", 2)]) +
 ans("①　but") +
 ox([("①", "but しかし", "○", "○", "食べた ⇔ おなかがすいている"), ("②", "for というのは～だから", "×", "つながりが合わない", "空腹は朝食の理由ではない"),
     ("③", "or または", "×", "つながりが合わない", ""), ("④", "so だから", "×", "つながりが合わない", "食べた<b>から</b>空腹、は逆")], head=("", "選択肢の意味", "", "理由")) +
 miss("前と後ろを日本語にして「だから？ しかし？」を当てはめる。"))

q5 = qcard(5, "5", "", "文の中の疑問文（疑問詞 ＋ 主語 ＋ 動詞）",
 prob("I don't know where (　　)." + ch("① Emi lives", "② did Emi live", "③ does Emi live", "④ is Emi living")) +
 askline("「エミが<b>どこに住んでいるか</b>知らない」。know の後ろに入った疑問文の語順。") +
 steps([("ふつうの疑問文：Where <b>does</b> Emi live?", chunks([("Where", "どこに", 3), ("does", "", 0), ("Emi", "主語", 1), ("live", "住む", 2)])),
        ("文の中に入ると <b>疑問詞 ＋ 主語 ＋ 動詞</b>（does は消え、lives になる）", chunks([("where", "どこに", 3), ("Emi", "主語", 1), ("lives", "住んでいる", 2)]))]) +
 ans("①　Emi lives") +
 ox([("①", "Emi lives", "○", "○", "主語 ＋ 動詞の順"), ("②", "did Emi live", "×", "語順がちがう", "疑問文の順のまま"),
     ("③", "does Emi live", "×", "語順がちがう", "疑問文の順のまま"), ("④", "is Emi living", "×", "語順がちがう", "疑問文の順のまま")], head=("", "選択肢", "", "理由")) +
 miss("know ／ tell などの後ろに疑問詞が来たら「主語 ＋ 動詞」の順。does が消えると、lives の s がもどってくる。"))

D3 = dict(n=3, title="適語（句）選択", pt="", head=ASK + INTRO3, qs=[q1, q2, q3, q4, q5])
