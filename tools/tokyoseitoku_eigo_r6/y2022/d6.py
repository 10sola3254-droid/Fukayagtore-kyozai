# -*- coding: utf-8 -*-
from common import *

ASK6 = asklist([
    (1, "Michael（　）by many people.", "by ＝ ～によって → 受け身"),
    (2, "（　）do you like better, soccer or baseball?", "2つから選ぶ"),
    (3, "The boy（　）along the street is my son.", "動詞は is → 後ろから説明"),
])

q1 = qcard(1, "(1)", "", "受け身：was ＋ 過去分詞 ＋ by ～",
 prob(en("Michael（　　）by many people.") + cho("ア is loving", "イ loved", "ウ loves", "エ was loved")) +
 askline("<b>by many people</b>（多くの人によって）がある文の動詞の形。") +
 steps([("空所のあとを見る。", chunks([("Michael", "マイケルは", 1), ("(　　)", "？", 4), ("by many people", "多くの人によって", 2)])),
        "by ～ があるので「～<b>される</b>」受け身 ＝ <b>be動詞 ＋ 過去分詞</b>。選択肢でこの形は was loved だけ。"]) +
 ans("エ　was loved") +
 ox([("ア", "is loving", "×", "形が合わない", "～している（進行形）"), ("イ", "loved　愛した", "×", "形が合わない", "be動詞がない"),
     ("ウ", "loves　愛する", "×", "形が合わない", "by とつながらない"), ("エ", "was loved　愛された", "○", "○", "be動詞 ＋ 過去分詞 ＋ by")], head=("", "選択肢", "", "理由")) +
 miss("loved だけでは「愛した」。「愛された」には be動詞（was）が必要。"))

q2 = qcard(2, "(2)", "", "Which ～ better, A or B?",
 prob(en("（　　）do you like better, soccer or baseball?") + cho("ア How", "イ What", "ウ Where", "エ Which")) +
 askline("<b>soccer or baseball</b>（サッカーか野球か）の<b>2つから選ぶ</b>質問。") +
 bub("<b>Which do you like better, A or B?</b> ＝ AとBではどちらが好きですか。") +
 ans("エ　Which") +
 ox([("ア", "How　どのように", "×", "意味が合わない", ""), ("イ", "What　何", "×", "意味が合わない", "決まった中から選ぶときは Which"),
     ("ウ", "Where　どこ", "×", "意味が合わない", ""), ("エ", "Which　どちら", "○", "○", "Which ～ better, A or B?")], head=("", "選択肢の意味", "", "理由")))

q3 = qcard(3, "(3)", "", "名詞 ＋ ～ing ＋ 語句（～している…）",
 prob(en("The boy（　　）along the street is my son.") + cho("ア is running", "イ ran", "ウ running", "エ runs")) +
 askline("この文の動詞はどれか。空所は The boy を説明する所か。") +
 steps([("文の骨組みを見る。動詞は is。", chunks([("The boy", "その男の子は", 1), ("(　　) along the street", "通りを？", 4), ("is", "です", 0), ("my son", "私の息子", 2)])),
        ("空所から street までは The boy を<b>後ろから説明</b>するまとまり。「走っている男の子」＝ 名詞 ＋ <b>～ing</b>。", chunks([("The boy", "その男の子", 1), ("running along the street", "通りを走っている", 4)]))]) +
 ans("ウ　running") +
 ox([("ア", "is running", "×", "形が合わない", "動詞が2つになる"), ("イ", "ran", "×", "形が合わない", "動詞が2つになる"),
     ("ウ", "running", "○", "○", "名詞 ＋ ～ing ＋ 語句"), ("エ", "runs", "×", "形が合わない", "動詞が2つになる")], head=("", "選択肢", "", "理由")))

D6 = dict(n=6, title="文法の選択", pt="", head=ASK6 + INTRO6, qs=[q1, q2, q3])
