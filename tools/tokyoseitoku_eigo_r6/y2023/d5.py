# -*- coding: utf-8 -*-
from common import *

ASK5 = asklist([
    (1, "so hungry that I can't concentrate →（　）hungry to concentrate", "so ～ that … can't ＝ too ～ to …"),
    (2, "go to school on foot → I have to（　）to school", "go on foot を1語で"),
    (3, "a good cook → good（　）cooking", "be good at ～"),
])

q1 = qcard(1, "(1)", "", "so ～ that … can't ＝ too ～ to …（～すぎて…できない）",
 prob(en("I'm so hungry that I can't concentrate. Let's eat out right now.<br>I'm（　　）hungry to concentrate. Let's eat out right now.")) +
 askline("<b>so … that I can't</b> がなくなり、<b>to</b> が出てきたときの語。") +
 steps([("2つの文を並べ、変わった所を見つける。",
         chunks([("I'm", "私は", 0), ("so hungry", "とてもおなかがすいている", 3), ("that I can't", "ので～できない", 4), ("concentrate", "集中する", 1)]) + "<br>" +
         chunks([("I'm", "私は", 0), ("(　　) hungry", "？おなかがすいている", 3), ("to", "～するには", 4), ("concentrate", "集中する", 1)])),
        "「おなかがすき<b>すぎて</b>集中<b>できない</b>」＝ <b>too ＋ 形容詞 ＋ to ＋ 動詞の原形</b>。"]) +
 tbl(("形", "意味"), [("so ～ that 人 can't …", "とても～なので…できない"), (">too ～ to …", "～すぎて…できない")]) +
 grp(ans("too"), touan("この形で書けば正解", "I'm（ <span class='fill'>too</span> ）hungry to concentrate. Let's eat out right now.")) +
 miss("too だけで「できない」の意味をふくむ。not はいらない。"))

q2 = qcard(2, "(2)", "", "go on foot ＝ walk（歩いて行く）",
 prob(en("I have to go to school on foot today, because I've lost my bike key.<br>I've lost my bike key, so I have to（　　）to school today.")) +
 askline("<b>go … on foot</b>（歩いて行く）を<b>1語</b>で言う。") +
 steps([("2つの文を並べ、変わった所を見つける。",
         chunks([("I have to", "～しなければならない", 0), ("go", "行く", 3), ("to school", "学校へ", 1), ("on foot", "歩いて", 4)]) + "<br>" +
         chunks([("I have to", "～しなければならない", 0), ("(　　)", "？", 3), ("to school", "学校へ", 1)])),
        "on foot（歩いて）がなくなった → 「歩いて行く」を1語で ＝ <b>walk</b>。have to のあとなので原形のまま。"]) +
 grp(ans("walk"), touan("この形で書けば正解", "I've lost my bike key, so I have to（ <span class='fill'>walk</span> ）to school today.")) +
 miss("because（理由）と so（だから）で、文の前後が入れかわっているだけ。意味は同じ。"))

q3 = qcard(3, "(3)", "", "a good cook ＝ good at cooking（料理が上手）",
 prob(en("My father is a good cook. He bakes delicious cakes!<br>My father is good（　　）cooking. He bakes delicious cakes!")) +
 askline("「上手な料理人だ」を「<b>料理するのが上手だ</b>」に言いかえる語。") +
 steps([("2つの文を並べ、変わった所を見つける。",
         chunks([("My father is", "父は", 0), ("a good cook", "上手な料理人だ", 3)]) + "<br>" +
         chunks([("My father is", "父は", 0), ("good (　　) cooking", "料理が上手だ", 4)])),
        "「～が上手だ」＝ <b>be good at ～</b>。at のあとなので cook が <b>cooking</b>（ing の形）になっている。"]) +
 grp(ans("at"), touan("この形で書けば正解", "My father is good（ <span class='fill'>at</span> ）cooking. He bakes delicious cakes!")) +
 miss("cook は「料理する」のほかに「料理人」の意味もある。a good cook ＝ 料理が上手な人（cooker ではない）。"))

D5 = dict(n=5, title="書きかえ（ほぼ同じ意味の文）", pt="", head=ASK5 + INTRO5, qs=[q1, q2, q3])
