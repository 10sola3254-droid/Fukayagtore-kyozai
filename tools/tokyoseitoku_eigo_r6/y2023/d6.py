# -*- coding: utf-8 -*-
from common import *

ASK6 = asklist([
    (1, "your favorite book（　）in English", "本は「書かれる」"),
    (2, "（　）I take off my shoes here? ― No, you don't have to.", "答えの文がヒント"),
    (3, "If you（　）free tomorrow", "if のあとは未来でも現在形"),
])

q1 = qcard(1, "(1)", "", "名詞 ＋ 過去分詞（～された…）",
 prob(en("What is your favorite book（　　）in English? ― Harry Potter!") + cho("ア is writing", "イ is written", "ウ writing", "エ written")) +
 askline("本が「書く」のか、「<b>書かれた</b>」のか。") +
 steps([("文の骨組みを見る。動詞は is（もう1つ入れられない）。", chunks([("What", "何", 0), ("is", "ですか", 0), ("your favorite book", "あなたの好きな本", 1), ("(　　) in English?", "英語で？", 4)])),
        ("本は「書く」のではなく<b>書かれる</b> → 過去分詞 <b>written</b> が後ろから説明する。", chunks([("your favorite book", "あなたの好きな本", 1), ("written in English", "英語で書かれた", 4)]))]) +
 ans("エ　written") +
 ox([("ア", "is writing", "×", "形が合わない", "is が2つになる"), ("イ", "is written", "×", "形が合わない", "is が2つになる"),
     ("ウ", "writing　書いている", "×", "意味が合わない", "本が書くことになる"), ("エ", "written　書かれた", "○", "○", "名詞 ＋ 過去分詞")], head=("", "選択肢", "", "理由")) +
 miss("「もの ＋ ～された」は過去分詞、「人 ＋ ～している」は ing。"))

q2 = qcard(2, "(2)", "", "Must I ～? ― No, you don't have to.",
 prob(en("（　　）I take off my shoes here? ― No, you don't have to.") + cho("ア Have", "イ Must", "ウ Shall", "エ Will")) +
 askline("答え <b>No, you don't have to.</b>（その必要はありません）に合う質問。") +
 tbl(("質問", "答え方"), [(">Must I ～?（～しなければなりませんか）", "Yes, you must. ／ No, you don't have to."),
     ("Shall I ～?（～しましょうか）", "Yes, please. ／ No, thank you."), ("Will you ～?（～してくれますか）", "Sure. ／ Sorry, I can't.")]) +
 bub("「ここでくつをぬがなければなりませんか」→「いいえ、その必要はありません」。") +
 ans("イ　Must") +
 ox([("ア", "Have", "×", "形が合わない", "Have I take は文にならない"), ("イ", "Must", "○", "○", "Must I ～? ― No, you don't have to."),
     ("ウ", "Shall", "×", "意味が合わない", "答えは No, thank you. になる"), ("エ", "Will", "×", "意味が合わない", "")], head=("", "選択肢", "", "理由")) +
 miss("Must I ～? に No で答えるときは must not（してはいけない）ではなく don't have to（しなくてよい）。"))

q3 = qcard(3, "(3)", "", "if のあとは未来のことでも現在形",
 prob(en("If you（　　）free tomorrow, can you go to Hanazono Outlet Mall with me? ― Sure!") + cho("ア are", "イ be", "ウ will", "エ will be")) +
 askline("<b>If</b>（もし～なら）のまとまりの中の動詞の形。") +
 bub("tomorrow（明日）の話でも、<b>if のまとまりの中では現在形</b>。主語は you → <b>are</b>。") +
 ans("ア　are") +
 ox([("ア", "are", "○", "○", "if ＋ 主語 ＋ 現在形"), ("イ", "be", "×", "形が合わない", "原形は主語のあとに置けない"),
     ("ウ", "will", "×", "形が合わない", "free の前に be がない"), ("エ", "will be", "×", "時", "if の中は未来でも現在形")], head=("", "選択肢", "", "理由")) +
 miss("tomorrow につられて will be を選ばない。"))

D6 = dict(n=6, title="文法の選択", pt="", head=ASK6 + INTRO6, qs=[q1, q2, q3])
