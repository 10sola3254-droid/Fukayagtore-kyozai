# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "1年の5番目の月", "fifth ＝ 5番目", "1"),
    (2, "（　）my stay ― 滞在の「間」", "後ろが<b>名詞</b>か<b>文</b>か", "2"),
    (3, "（　）a lot last night ― 雨が降った", "天気の主語 it", "3"),
    (4, "different from（　）― 私の答え", "my answer ＝ 1語で", "4"),
    (5, "How（　）…? ― Once a year.", "答えが「回数」", "5"),
])

q1 = qcard(1, "1", "", "月の名前",
 prob("(　　) is the fifth month of the year." + ch("① April", "② July", "③ June", "④ May")) +
 askline("fifth ＝「<b>5番目の</b>」。1年の5番目の月。") +
 ans("④　May") +
 ox([("①", "April 4月", "×", "順番がちがう", ""), ("②", "July 7月", "×", "順番がちがう", ""),
     ("③", "June 6月", "×", "順番がちがう", ""), ("④", "May 5月", "○", "○", "fifth ＝ 5番目")], head=("", "選択肢の意味", "", "理由")) +
 miss("June（6月）と July（7月）はつづりが似ている。Jun ＝ 6、Jul ＝ 7。"))

q2 = qcard(2, "2", "", "during ＋ 名詞（～の間）",
 prob("I made a lot of friends (　　) my stay in Australia." + ch("① among", "② during", "③ when", "④ while")) +
 askline("「オーストラリア<b>滞在中に</b>」。（　）の後ろは my stay（<b>名詞</b>）。") +
 tbl(["語", "後ろに来るもの", "例"], [[">during", "<b>名詞</b>（～の間）", "during my stay（滞在の間）"], ["while ／ when", "<b>主語＋動詞</b>（～する間／～するとき）", "while I was staying …"]]) +
 ans("②　during") +
 ox([("①", "among ～の中で（3つ以上）", "×", "意味が合わない", "「間」でも、時間の間ではない"), ("②", "during ～の間", "○", "○", "during ＋ my stay（名詞）"),
     ("③", "when ～するとき", "×", "形が合わない", "後ろに主語＋動詞が必要"), ("④", "while ～する間", "×", "形が合わない", "後ろに主語＋動詞が必要")], head=("", "選択肢の意味", "", "理由")) +
 miss("意味が同じ「～の間」でも、while の後ろは文。stay を動詞と思わない（my がついているので名詞）。"))

q3 = qcard(3, "3", "", "天気の it ＋ rain（雨が降る）",
 prob("(　　) a lot last night." + ch("① It rained", "② It was rain", "③ We rained", "④ We were rainy")) +
 askline("「昨夜は雨がたくさん<b>降った</b>」。天気の文の主語と動詞。") +
 steps(["天気・時刻・寒暖を言う文の主語は <b>it</b>（「それ」とは訳さない）。",
        "rain は「雨が降る」という<b>動詞</b>にもなる → 過去形 rained。"], cap="2つの手がかり") +
 ans("①　It rained") +
 ox([("①", "It rained 雨が降った", "○", "○", "天気の it ＋ 動詞 rain の過去形"), ("②", "It was rain", "×", "形が合わない", "「それは雨（という名詞）だった」になる"),
     ("③", "We rained", "×", "形が合わない", "人は雨を降らせない"), ("④", "We were rainy", "×", "形が合わない", "rainy は天気を説明する語。人には使わない")], head=("", "選択肢", "", "理由")) +
 miss("It was rainy.（雨だった）なら正しい。② was rain は rain が名詞なので×。"))

q4 = qcard(4, "4", "", "所有代名詞 mine（私のもの）",
 prob("Your answer is different from (　　)." + ch("① I", "② me", "③ mine", "④ my")) +
 askline("「あなたの答えは<b>私の答え</b>とちがう」。my answer を<b>1語</b>で言う形。") +
 chunks([("Your answer", "あなたの答え", 1), ("is different from", "～とちがう", 0), ("mine", "＝ my answer 私のもの", 4)]) +
 ans("③　mine") +
 ox([("①", "I 私は", "×", "形が合わない", "主語の形"), ("②", "me 私を・私に", "×", "意味が合わない", "答えと「私（人）」はくらべない"),
     ("③", "mine 私のもの", "○", "○", "mine ＝ my answer"), ("④", "my 私の", "×", "形が合わない", "後ろに名詞が必要（my answer）")], head=("", "選択肢の意味", "", "理由")) +
 miss("くらべるのは「答え」と「答え」。me にすると「答え」と「私」をくらべることになる。"))

q5 = qcard(5, "5", "", "How often ～?（どのくらいの回数）",
 prob("\"How (　　) do you go to the movies?\"　\"Once a year.\"" + ch("① long", "② many", "③ much", "④ often")) +
 askline("答えが「<b>1年に1回</b>」＝ 回数（ひん度）。それをたずねる How ～?") +
 tbl(["たずね方", "意味", "答えの例"], [[">How often", "どのくらいの<b>回数</b>", "Once a year.（1年に1回）"], ["How long", "どのくらいの<b>長さ</b>", "For two hours.（2時間）"], ["How many", "いくつ（数）", "Three.（3つ）"], ["How much", "いくら（値段・量）", "500 yen.（500円）"]]) +
 ans("④　often") +
 ox([("①", "How long どのくらいの長さ", "×", "答えと合わない", "答えが期間ではない"), ("②", "How many いくつ", "×", "答えと合わない", "後ろに名詞が必要（How many books）"),
     ("③", "How much いくら", "×", "答えと合わない", "値段・量ではない"), ("④", "How often 何回", "○", "○", "Once a year（回数）")], head=("", "選択肢の意味", "", "理由")) +
 miss("先に<b>答えの文</b>を見る。once（1回）・twice（2回）・～ times なら How often。"))

D3 = dict(n=3, title="適語（句）選択", pt="", head=ASK + INTRO3, qs=[q1, q2, q3, q4, q5])
