# -*- coding: utf-8 -*-
from common import *

ASK5 = asklist([
    (1, "didn't have any money → had（　）money", "not any ＝ no"),
    (2, "When does the class start? Do you know? → Do you know when the class（　）?", "文の中の疑問文"),
    (3, "How can I get to ～? → Can you tell me the（　）to ～?", "～への行き方"),
])

q1 = qcard(1, "(1)", "", "not any ＝ no（1つも～ない）",
 prob(en("He didn't have any money when he wanted to buy something to drink.<br>He had（　　）money when he wanted to buy something to drink.")) +
 askline("<b>didn't</b>（否定）がなくなっても「お金が<b>なかった</b>」にする語。") +
 steps([("2つの文を並べ、変わった所を見つける。",
         chunks([("He", "彼は", 0), ("didn't have any", "少しも持っていなかった", 4), ("money", "お金を", 1)]) + "<br>" +
         chunks([("He", "彼は", 0), ("had (　　)", "持っていた？", 4), ("money", "お金を", 1)])),
        "money の前に「<b>0</b>」を表す語を置く。<b>not any ＝ no</b>（1つも～ない）。"]) +
 grp(ans("no"), touan("この形で書けば正解", "He had（ <span class='fill'>no</span> ）money when he wanted to buy something to drink.")) +
 miss("× not（had not money とは言わない）。名詞の前で「0」を表すのは no。"))

q2 = qcard(2, "(2)", "", "間接疑問：疑問詞 ＋ 主語 ＋ 動詞",
 prob(en("When does the class start? Do you know?<br>Do you know when the class（　　）?")) +
 askline("2つの文が1つになり、<b>does がなくなった</b>ときの動詞の形。") +
 steps([("2つの文を並べ、変わった所を見つける。",
         chunks([("When does", "いつ", 4), ("the class", "授業は", 1), ("start?", "始まる？", 2)]) + "<br>" +
         chunks([("Do you know", "知っていますか", 0), ("when", "いつ", 4), ("the class", "授業が", 1), ("(　　)?", "？", 2)])),
        "Do you know のあとに入ると、when のあとは〈<b>主語 ＋ 動詞</b>〉のふつうの語順。",
        "does がなくなったので、主語 the class（1つ・3人称）に合わせて start に <b>s</b> をつける。"]) +
 grp(ans("starts"), touan("この形で書けば正解", "Do you know when the class（ <span class='fill'>starts</span> ）?")) +
 miss("× start（does が消えた分、s をつける）"))

q3 = qcard(3, "(3)", "", "the way to ～（～への行き方）",
 prob(en("How can I get to Fukaya Station?<br>Can you tell me the（　　）to Fukaya Station?")) +
 askline("「どうすれば行けるか」を「～への<b>行き方</b>」と<b>1語</b>で言う。") +
 steps([("2つの文の意味をくらべる。",
         chunks([("How can I get to", "どうすれば行けますか", 3), ("Fukaya Station?", "深谷駅に", 1)]) + "<br>" +
         chunks([("Can you tell me", "教えてくれますか", 0), ("the (　　) to", "～への？", 4), ("Fukaya Station?", "深谷駅", 1)])),
        "<b>the way to ＋ 場所</b> ＝ ～への道・行き方。"]) +
 grp(ans("way"), touan("この形で書けば正解", "Can you tell me the（ <span class='fill'>way</span> ）to Fukaya Station?")) +
 miss("Can you tell me the way to ～? は道をたずねる決まった言い方。"))

D5 = dict(n=5, title="書きかえ（ほぼ同じ意味の文）", pt="", head=ASK5 + INTRO5, qs=[q1, q2, q3])
