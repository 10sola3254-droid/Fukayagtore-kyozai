# -*- coding: utf-8 -*-
from common import *

ASK5 = asklist([
    (1, "where is your backpack? → where is（　）?", "2語を1語に"),
    (2, "If you practice …, you will … → Practice …,（　）you will …", "If → 命令文"),
    (3, "have lived … for two years → moved … two years（　）", "2年間 → 2年前"),
])

q1 = qcard(1, "(1)", "", "your backpack ＝ yours（あなたのもの）",
 prob(en("I have a new backpack for school; where is your backpack?<br>This is my new backpack for school; where is（　　）?")) +
 askline("2語の <b>your backpack</b> を<b>1語</b>で言う。") +
 steps([("2つの文を並べ、変わった所を見つける。", chunks([("where is", "どこにある？", 0), ("your backpack", "あなたのリュック", 3)]) + "<br>" + chunks([("where is", "どこにある？", 0), ("(　　)", "1語で", 4)])),
        "「あなたの＋もの」を1語で ＝ <b>yours</b>（あなたのもの）。"]) +
 tbl(("持ち主", "～の", "～のもの"), [("私", "my", "mine"), (">あなた", "your", "yours"), ("彼", "his", "his"), ("彼女", "her", "hers")]) +
 grp(ans("yours"), touan("この形で書けば正解", "This is my new backpack for school; where is（ <span class='fill'>yours</span> ）?")) +
 miss("× your（あとに名詞がないので yours）"))

q2 = qcard(2, "(2)", "", "If ～ ＝ 命令文, and ～（…しなさい、そうすれば～）",
 prob(en("If you practice speaking English every day, you will get better at it.<br>Practice speaking English every day,（　　）you will get better at it.")) +
 askline("If you が消えて <b>Practice</b> で始まる<b>命令文</b>になったときの、つなぎの語。") +
 steps([("2つの文を並べ、変わった所を見つける。",
         chunks([("If you", "もしあなたが", 3), ("practice … every day,", "毎日練習すれば", 0), ("you will get better at it", "上手になるだろう", 1)]) + "<br>" +
         chunks([("Practice … every day,", "毎日練習しなさい", 3), ("(　　)", "？", 4), ("you will get better at it", "上手になるだろう", 1)])),
        "「練習しなさい。<b>そうすれば</b>上手になる」→ <b>and</b>。"]) +
 tbl(("形", "意味"), [(">命令文, and ～.", "…しなさい、そうすれば～"), ("命令文, or ～.", "…しなさい、さもないと～")]) +
 grp(ans("and"), touan("この形で書けば正解", "Practice speaking English every day,（ <span class='fill'>and</span> ）you will get better at it.")) +
 miss("or にしない。or は「さもないと」で、反対の意味になる。"))

q3 = qcard(3, "(3)", "", "for two years ＝ two years ago",
 prob(en("I have lived in this city for two years since my dad's job brought us here.<br>I moved to this city two years（　　）for my dad's job, and we still live here.")) +
 askline("「2年間住んでいる」を「2年<b>前に</b>引っ越した」に言いかえる語。") +
 steps([("2つの文の「時」をくらべる。",
         chunks([("have lived in this city", "ずっと住んでいる", 1), ("for two years", "2年間", 3)]) + "<br>" +
         chunks([("moved to this city", "引っ越した", 1), ("two years (　　)", "2年？", 4)])),
        ("年表にすると、「2年前に引っ越して、今もいる」。", chunks([("2年前", "引っ越した（moved）", 2), ("→", "", 0), ("今", "まだ住んでいる（still live）", 1)])),
        "「今から～前」＝ <b>ago</b>。"]) +
 grp(ans("ago"), touan("この形で書けば正解", "I moved to this city two years（ <span class='fill'>ago</span> ）for my dad's job, and we still live here.")) +
 miss("× before（「今から～前」は ago）"))

D5 = dict(n=5, title="書きかえ（ほぼ同じ意味の文）", pt="", head=ASK5 + INTRO5, qs=[q1, q2, q3])
