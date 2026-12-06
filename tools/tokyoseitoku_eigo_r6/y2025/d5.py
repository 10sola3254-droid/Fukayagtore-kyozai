# -*- coding: utf-8 -*-
from common import *

ASK5 = asklist([
    (1, "Riding a horse is more difficult than riding a bicycle. → Riding a bicycle is（　）than …", "主語が入れかわる → 反対の意味"),
    (2, "Emma …, and Alex does, too. → （　）Emma and Alex …", "AもBも両方"),
    (3, "It is surprising to hear … → We are（　）to hear …", "主語が「こと」→「人」"),
])

q1 = qcard(1, "(1)", "", "主語が入れかわったら「反対の意味」の比較級",
 prob(en("Riding a horse is more difficult than riding a bicycle.<br>Riding a bicycle is（　　）than riding a horse.")) +
 askline("「馬」と「自転車」が入れかわった文で、同じ意味にする語。") +
 steps([("2つの文を並べ、変わった所を見つける。",
         chunks([("Riding a horse", "馬に乗ること", 1), ("is more difficult", "より難しい", 3), ("than", "～より", 0), ("riding a bicycle", "自転車に乗ること", 2)]) + "<br>" +
         chunks([("Riding a bicycle", "自転車に乗ること", 2), ("is (　　)", "？", 4), ("than", "～より", 0), ("riding a horse", "馬に乗ること", 1)])),
        "「馬は自転車より<b>難しい</b>」＝「自転車は馬より<b>簡単だ</b>」。difficult の反対は easy。than があるので比較級 → easy の y を i にかえて er → <b>easier</b>。"]) +
 grp(ans("easier"), touan("この形で書けば正解", "Riding a bicycle is（ <span class='fill'>easier</span> ）than riding a horse.<br><span class='wc'>自転車に乗ることは、馬に乗ることより簡単だ</span>")) +
 miss("× more easy（easy は er の形）　× easyer（y を i にかえる）"))

q2 = qcard(2, "(2)", "", "both A and B（AもBも両方）",
 prob(en("Emma enjoys jogging in the morning, and Alex does, too.<br>（　　）Emma and Alex like jogging in the morning.")) +
 askline("主語が「エマとアレックス」の<b>2人</b>になった文の、最初の語。") +
 steps(["上の文：「エマは朝のジョギングを楽しむ。アレックスも<b>そうだ</b>」→ 2人とも好き。",
        ("「AもBも両方」＝ <b>both A and B</b>。文の最初なので大文字で Both。",
         chunks([("Both", "両方とも", 4), ("Emma", "エマ", 1), ("and", "と", 0), ("Alex", "アレックス", 1), ("like jogging", "ジョギングが好き", 0)]))]) +
 grp(ans("Both"), touan("この形で書けば正解", "（ <span class='fill'>Both</span> ）Emma and Alex like jogging in the morning.")) +
 miss("文の最初は大文字（both → Both）。"))

q3 = qcard(3, "(3)", "", "「驚かせる」surprising と「驚いている」surprised",
 prob(en("It is surprising to hear that Saki won the first prize.<br>We are（　　）to hear that Saki won the first prize.")) +
 askline("主語が It（聞くこと）から <b>We（人）</b>に変わったときの形。") +
 steps([("2つの文を並べ、主語の変化を見る。",
         chunks([("It", "それは（こと）", 1), ("is surprising", "驚くべきことだ", 3), ("to hear …", "…と聞くことは", 0)]) + "<br>" +
         chunks([("We", "私たちは（人）", 2), ("are (　　)", "？", 4), ("to hear …", "…と聞いて", 0)])),
        "人が主語で「驚いている」のは <b>surprised</b>（ed の形）。"]) +
 ox([("", "surprising　（ものが人を）驚かせるような", "", "こと・ものが主語", "It is surprising"),
     ("", "surprised　（人が）驚いている", "", "人が主語", "We are surprised")], head=("", "形", "", "使い方")) +
 grp(ans("surprised"), touan("この形で書けば正解", "We are（ <span class='fill'>surprised</span> ）to hear that Saki won the first prize.<br><span class='wc'>サキが1等をとったと聞いて、私たちは驚いている</span>")) +
 miss("excited ／ exciting、interested ／ interesting も同じ。人が主語なら ed。"))

D5 = dict(n=5, title="書きかえ（ほぼ同じ意味の文）", pt="", head=ASK5 + INTRO5, qs=[q1, q2, q3])
