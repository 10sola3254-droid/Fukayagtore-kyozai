# -*- coding: utf-8 -*-
from common import *

ASK6 = asklist([
    (1, "the daily schedule（　）aloud by the teacher", "予定表は読まれる → 受け身"),
    (2, "We enjoyed（　）a picnic", "enjoy のあとの形"),
    (3, "the most interesting（　）all school subjects", "最上級 ＋ of / in"),
])

q1 = qcard(1, "(1)", "", "受け身：is ＋ 過去分詞（～される）",
 prob(en("Every morning, the daily schedule（　　）aloud by the teacher.") + cho("ア is reading", "イ reads", "ウ is read", "エ read")) +
 askline("予定表が「読む」のか、「<b>読まれる</b>」のか。") +
 steps([("主語と動作の関係を考える。", chunks([("the daily schedule", "その日の予定は", 1), ("(　　) aloud", "声に出して？", 4), ("by the teacher", "先生によって", 2)])),
        "予定表は先生に<b>読まれる</b> → 受け身〈be動詞 ＋ 過去分詞〉。read の過去分詞は read（発音は「レッド」）。every morning で現在 → <b>is read</b>。"]) +
 ans("ウ　is read") +
 ox([("ア", "is reading　読んでいる", "×", "意味が合わない", "予定表が読むことになる"),
     ("イ", "reads　読む", "×", "意味が合わない", "予定表が読むことになる"),
     ("ウ", "is read　読まれる", "○", "○", "be動詞 ＋ 過去分詞 ＋ by ～"),
     ("エ", "read　読んだ", "×", "意味が合わない", "")], head=("", "選択肢", "", "理由")) +
 miss("by the teacher（先生によって）があったら、受け身を考える。"))

q2 = qcard(2, "(2)", "", "enjoy ～ing（～して楽しむ）",
 prob(en("We enjoyed（　　）a picnic in the park last weekend.") + cho("ア have", "イ having", "ウ had", "エ to have")) +
 askline("enjoyed（楽しんだ）のあとの形。") +
 bub("<b>enjoy ～ing</b> ＝ ～して楽しむ。enjoy のあとに to ～ は使わない（finish ～ing も同じ）。") +
 ans("イ　having") +
 ox([("ア", "have", "×", "形が合わない", "動詞が2つ続く"), ("イ", "having", "○", "○", "enjoy ～ing"),
     ("ウ", "had", "×", "形が合わない", "動詞が2つ続く"), ("エ", "to have", "×", "形が合わない", "enjoy to ～ は使わない")], head=("", "選択肢", "", "理由")) +
 miss("「過去の話だから had」と考えない。enjoyed がもう過去。"))

q3 = qcard(3, "(3)", "", "最上級 ＋ of ＋ 複数（～の中で）",
 prob(en("Many students find English the most interesting（　　）all school subjects.") + cho("ア at", "イ in", "ウ into", "エ of")) +
 askline("the most interesting（<b>最上級</b>）のあとの「～の中で」。") +
 tbl(("後ろの語", "使う語", "例"), [(">仲間の集まり（all ～、数）", "of", "of all school subjects"), ("場所・グループ", "in", "in Japan / in my class")]) +
 bub("all school subjects（全部の教科）は仲間の集まり → <b>of</b>。") +
 ans("エ　of") +
 ox([("ア", "at", "×", "形が合わない", ""), ("イ", "in", "×", "形が合わない", "in は場所・グループ"),
     ("ウ", "into", "×", "形が合わない", ""), ("エ", "of", "○", "○", "of all ～")], head=("", "選択肢", "", "理由")))

D6 = dict(n=6, title="文法の選択", pt="", head=ASK6 + INTRO6, qs=[q1, q2, q3])
