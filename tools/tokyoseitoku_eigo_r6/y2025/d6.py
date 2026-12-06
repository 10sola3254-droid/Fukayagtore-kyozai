# -*- coding: utf-8 -*-
from common import *

ASK6 = asklist([
    (1, "\"How（　）will it take …?\" \"… about an hour.\"", "答えの文（時間の長さ）"),
    (2, "My parents（　）to a school reunion, so I'm home alone tonight.", "so のあと（今いない）"),
    (3, "He decided（　）an online course.", "decide のあとの形"),
])

q1 = qcard(1, "(1)", "", "How long ～?（どのくらい長く）",
 prob(en("\"How（　　）will it take to finish this homework?\"　\"I think it'll take me about an hour.\"") + cho("ア about", "イ long", "ウ often", "エ soon")) +
 askline("答えの文 about an hour（約1時間）＝ <b>時間の長さ</b>をたずねる疑問詞。") +
 tbl(("疑問詞", "たずねること", "答えの例"), [(">How long", "時間の長さ", "about an hour"), ("How often", "回数・ひんど", "twice a week"), ("How soon", "あとどれくらいで", "in ten minutes")]) +
 ans("イ　long") +
 ox([("ア", "about", "×", "形が合わない", "How about は「～はどう？」"),
     ("イ", "long", "○", "○", "How long ＝ どのくらいの時間"),
     ("ウ", "often", "×", "答えと合わない", "回数をたずねる"),
     ("エ", "soon", "×", "答えと合わない", "「あとどれくらいで」")], head=("", "選択肢", "", "理由")) +
 miss("答えの文に about があるので about を選ばない。答えの文の「内容」（時間の長さ）を見る。"))

q2 = qcard(2, "(2)", "", "have gone to ～（行ってしまって今いない）",
 prob(en("My parents（　　）to a school reunion, so I'm home alone tonight.") + cho("ア have gone", "イ have been", "ウ go", "エ are")) +
 askline("so のあと「だから今夜、私は家でひとり」→ 両親は出かけて<b>今いない</b>。") +
 tbl(("形", "意味"), [(">have gone to ～", "～へ行ってしまった（今ここにいない）"), ("have been to ～", "～へ行ったことがある（経験）")]) +
 ans("ア　have gone") +
 ox([("ア", "have gone　行ってしまった", "○", "○", "今いない → 家でひとり"),
     ("イ", "have been　行ったことがある", "×", "意味が合わない", "経験で、今いないことにならない"),
     ("ウ", "go　行く", "×", "意味が合わない", "毎日の習慣になる"),
     ("エ", "are　～である", "×", "形が合わない", "are to ～ にならない")], head=("", "選択肢", "", "理由")) +
 miss("have been to（経験）と have gone to（行ってしまった）を区別する。"))

q3 = qcard(3, "(3)", "", "decide to ＋ 動詞の原形",
 prob(en("David wants to improve his English skills. He decided（　　）an online course.") + cho("ア take", "イ taking", "ウ to take", "エ takes")) +
 askline("decided（決めた）のあとの形。") +
 bub("<b>decide to ＋ 動詞の原形</b> ＝ ～することに決める。decide のあとに ing の形は使わない（want to・hope to も同じ形）。") +
 ans("ウ　to take") +
 ox([("ア", "take", "×", "形が合わない", "動詞が2つ続く"),
     ("イ", "taking", "×", "形が合わない", "decide のあとに ing は使わない"),
     ("ウ", "to take", "○", "○", "decide to ＋ 原形"),
     ("エ", "takes", "×", "形が合わない", "動詞が2つ続く")], head=("", "選択肢", "", "理由")))

D6 = dict(n=6, title="文法の選択", pt="", head=ASK6 + INTRO6, qs=[q1, q2, q3])
