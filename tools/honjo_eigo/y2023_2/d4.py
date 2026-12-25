# -*- coding: utf-8 -*-
from common import *

HEAD = howto("この大問の解き方", "① 日本文の<b>主語（～は・～が）</b>と<b>動詞</b>を決める　② 文の型（be filled with ～・more ～ than・名詞 ＋ 主語 ＋ 動詞・how to ～ など）を見ぬく　③ <b>全部並べてから</b>数える。問題ごとに「何番目」がちがう。")

q1 = qcard(1, "(1)", "", "be filled with ～（～でいっぱいだ）",
 prob("（　）内の語句を並べかえ、日本文に合う英文を作り、〔　〕に指示された語順にくる語句の記号を書きなさい。<br>その映画館は若者たちでいっぱいでした。〔4番目〕<br>( ア. young people　イ. filled　ウ. the　エ. with　オ. movie theater　カ. was ).") +
 askline("「～でいっぱいだ」＝ <b>be filled with ～</b>。") +
 chunks([("The", "①", 1), ("movie theater", "②", 1), ("was", "③", 2), ("filled", "④", 4), ("with", "⑤", 3), ("young people.", "⑥", 3)]) +
 ans("イ　filled（4番目）") +
 miss("movie theater・young people はそれぞれ2語で<b>1つ</b>と数える。the は文のはじめなので大文字 The にする。"))

q2 = qcard(2, "(2)", "", "more ～ than …（長い形容詞の比較級）",
 prob("あのゲームはこのゲームより面白いです。〔<b>6番目</b>〕<br>( ア. than　イ. more　ウ. one　エ. interesting　オ. that game　カ. this　キ. is ).") +
 askline("interesting のような長い語は <b>more ＋ 形容詞 ＋ than</b>。「このゲーム」は game をくり返さず <b>this one</b>。") +
 chunks([("That game", "①", 1), ("is", "②", 1), ("more", "③", 2), ("interesting", "④", 2), ("than", "⑤", 3), ("this", "⑥", 4), ("one.", "⑦", 3)]) +
 ans("カ　this（6番目）") +
 miss("主語は「<b>あの</b>ゲーム」＝ that game。this one を主語にすると意味が逆になる。one は前に出た名詞（game）の代わり。"))

q3 = qcard(3, "(3)", "", "名詞 ＋ 主語 ＋ 動詞（後ろから説明）",
 prob("これは彼女が昨日買った車です。〔<b>5番目</b>〕<br>( ア. car　イ. this　ウ. bought　エ. the　オ. she　カ. is ) yesterday.") +
 askline("まず「これは車です」＝ This is the car。そのあと「<b>彼女が買った</b>」を car のすぐ後ろに置く。") +
 chunks([("This", "①", 1), ("is", "②", 1), ("the", "③", 2), ("car", "④", 2), ("she", "⑤", 4), ("bought", "⑥", 3), ("yesterday.", "", 0)]) +
 ans("オ　she（5番目）") +
 miss("car と she の間には that（which）が省かれている。This is she bought the car とはならべない。"))

q4 = qcard(4, "(4)", "", "tell ＋ 人 ＋ how to ～",
 prob("この本を読めば数学の勉強方法がわかります。〔<b>5番目</b>〕<br>This book ( ア. you　イ. to　ウ. how　エ. tells　オ. math　カ. study ).") +
 askline("主語が This book。「この本は<b>あなたに</b>数学の勉強のしかたを<b>教える</b>」と言いかえる。「～のしかた」＝ how to ～。") +
 steps(["<b>tells you</b>（あなたに教える）。tell ＋ 人 ＋ こと。", "<b>how to study math</b>（数学の勉強のしかた）。"], cap="並べ方") +
 chunks([("This book", "", 0), ("tells", "①", 1), ("you", "②", 1), ("how", "③", 2), ("to", "④", 2), ("study", "⑤", 4), ("math.", "⑥", 3)]) +
 ans("カ　study（5番目）") +
 miss("日本文には「あなた」も「教える」もない。英語は<b>物（本）を主語</b>にして「本が教える」と言える。"))

D4 = {"n": 4, "title": "並べかえ", "pt": "", "head": HEAD, "qs": [q1, q2, q3, q4]}
