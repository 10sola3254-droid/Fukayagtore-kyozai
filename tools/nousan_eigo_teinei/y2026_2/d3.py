# -*- coding: utf-8 -*-
from nt import *
import nt
s = Src(nt.KEY, 3)

HEAD = daimon2(3, "（　）に入る語を選ぶ（文法）",
    "英文の（　）に入る語を4つから選ぶ。本文を読む問題ではないので、<b>（　）のまわりの2〜3語</b>だけ見ればよい。",
    [("(1)", "5番目の月", 3), ("(2)", "「滞在中に」の「中に」", 2), ("(3)", "「雨が降った」の形", 2), ("(4)", "「私のもの」", 2), ("(5)", "回数をたずねる How ～?", 3)],
    extra=dougu("この大問の解き方（3つのチェック）",
      dt(["チェック", "見る所", "例"], [["① （　）のすぐ後ろ", "名前（名詞）？ 文（主語＋動詞）？", "（　）my stay"],
                                    ["② 答えの文", "会話なら、答えを先に見る", "Once a year.（回数）"],
                                    ["③ 意味", "日本語にして合うか", "fifth ＝ 5番目"]]) +
      "<p>1つでも合わない選択肢は×。<b>消していって</b>、残ったものが答え。</p>"))

q1 = (qhead("大問3 (1)", "5番目の月", "") + mondai(s.prob(1)) +
 yaru("「1年の<b>5番目</b>の月」を選ぶ。") +
 dougu("月の名前", dt(["4月", "5月", "6月", "7月"], [["April", "<span class='r'>May</span>", "June", "July"]]) + "<p>fifth ＝ 5番目の（five → fifth）。</p>") +
 first("fifth を日本語にする。", "「5番目」とわかれば、5月をさがすだけ。") +
 step(1, "文の意味", wg("( ? )|is|*the fifth month|of the year.", "（？）は|～である|5番目の月|1年の", "（？）は1年の5番目の月です。")) +
 step(2, "選択肢を消す", oxs(s, 1)) +
 kotae("④　May", note="5月") +
 machi(["June（6月）と July（7月）とまちがえる。→ 5月は <b>May</b>（メイ）。June ＝ 6月、July ＝ 7月。"]))

q2 = (qhead("大問3 (2)", "「滞在中に」の「中に」", "") + mondai(s.prob(2)) +
 yaru("「オーストラリア<b>滞在中に</b>友だちがたくさんできた」の「～の間に」を選ぶ。") +
 dougu("during と while（どちらも「～の間」）",
  dt(["語", "後ろに来るもの", "例"], [["<span class='r'>during</span>", "<b>名前</b>（名詞）", "during <b>my stay</b>（滞在の間）"], ["while", "<b>文</b>（主語＋動詞）", "while <b>I stayed</b> ～"], ["when", "<b>文</b>（主語＋動詞）", "when <b>I was</b> ～"]])) +
 first("（　）のすぐ後ろが「名前」か「文」かを見る。", "my stay は my（私の）がついているので名前。文ではない。") +
 step(1, "（　）の後ろ", wg("I made a lot of friends|( ? )|^my stay|in Australia.", "友だちがたくさんできた|（？）|私の滞在|オーストラリアでの", "オーストラリアでの滞在（？）、友だちがたくさんできた。") +
  "<p>my stay ＝ 名前 → during。</p>") +
 step(2, "選択肢を消す", oxs(s, 2)) +
 kotae("②　during", note="～の間") +
 machi(["while にする。→ while の後ろは<b>文</b>（I stayed など）。my stay は名前なので during。"]))

q3 = (qhead("大問3 (3)", "「雨が降った」の形", "") + mondai(s.prob(3)) +
 yaru("「昨夜は<b>雨がたくさん降った</b>」の正しい形を選ぶ。") +
 dougu("天気の文は It で始める", dt(["言い方", "意味", "rain は？"], [["<span class='r'>It rained.</span>", "<span class='r'>雨が降った。</span>", "動詞（降る）"], ["It was rainy.", "雨（の天気）だった。", "rainy ＝ 雨の"], ["It was rain.", "×", "rain が名前になってしまう"]])) +
 first("主語を決める：天気の文の主語は It。", "We（私たち）は雨を降らせない。③④に×。") +
 step(1, "It ＋ 動詞", wg("*It|!rained|a lot|last night.", "（天気）|雨が降った|たくさん|昨夜", "昨夜は雨がたくさん降った。") + "<p>last night（昨夜）なので過去形 rained。</p>") +
 step(2, "選択肢を消す", oxs(s, 3)) +
 kotae("①　It rained", note="雨が降った") +
 machi(["② It was rain にする。→ It was なら rain<b>y</b>（雨の）。rain だけだと「雨という物だった」になる。"]))

q4 = (qhead("大問3 (4)", "「私のもの」", "") + mondai(s.prob(4)) +
 yaru("「あなたの答えは<b>私の答え</b>とちがう」の「私の答え」を1語で言う形を選ぶ。") +
 dougu("I・my・me・mine", dt(["形", "意味", "例"], [["I", "私は", "I am ～"], ["my", "私の（後ろに名前）", "my answer"], ["me", "私を・私に", "help me"], ["<span class='r'>mine</span>", "<span class='r'>私のもの</span>", "mine ＝ my answer"]])) +
 first("くらべている物を見る。", "「答え」と「答え」をくらべている。my answer を1語にすると mine。") +
 step(1, "何と何をくらべる？", wg("^Your answer|is different from|( ? ).", "あなたの答え|～とちがう|（？）", "あなたの答えは（？）とちがう。") +
  "<p>（　）の後ろに名前がない → my は×（my のあとには名前が必要）。</p>") +
 step(2, "選択肢を消す", oxs(s, 4)) +
 kotae("③　mine", note="私のもの（私の答え）") +
 machi(["me にする。→「答え」と「私（人）」はくらべない。「答え」と「答え」→ mine。"]))

q5 = (qhead("大問3 (5)", "回数をたずねる How ～?", "") + mondai(s.prob(5)) +
 yaru("答えが「<b>1年に1回</b>」。回数をたずねる How ～? を選ぶ。") +
 dougu("How ＋ 1語 で聞くことが変わる", dt(["たずね方", "聞くこと", "答えの例"], [["How long", "長さ・期間", "For two weeks."], ["How many", "数（後ろに名前）", "Three books."], ["How much", "値段・量", "500 yen."], ["<span class='r'>How often</span>", "<span class='r'>回数</span>", "<span class='r'>Once a year.</span>"]])) +
 first("先に<b>答えの文</b>を見る。", "答えが回数（once ＝ 1回）なら How often。") +
 step(1, "答えの文", wg("!Once|a year.", "1回|1年に", "1年に1回です。")) +
 step(2, "選択肢を消す", oxs(s, 5)) +
 kotae("④　often", note="How often ～? ＝ どのくらいの回数") +
 machi(["How many にする。→ How many の後ろには名前（books など）が必要。回数は How <b>often</b>。"]))

CARDS = [HEAD, q1, q2, q3, q4, q5]
