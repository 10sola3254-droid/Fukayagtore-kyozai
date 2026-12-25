# -*- coding: utf-8 -*-
from common import *

HEAD = howto("この大問の解き方", "① 日本文の<b>主語（～は・～が）</b>と<b>動詞</b>を決める　② 文の型（want ＋ 人 ＋ to ～・be good at ～ing など）を見ぬく　③ <b>全部並べてから</b>数える。(3)だけ「<b>5番目</b>」。")

q1 = qcard(1, "(1)", "", "want ＋ 人 ＋ to ～（人に～してもらいたい）",
 prob("（　）内の語句を並べかえ、日本文に合う英文を作り、〔　〕に指示された語順にくる語の記号を書きなさい。<br>私は山本先生に数学を教えてもらいたい。〔4番目〕<br>I ( ア. math　イ. teach　ウ. to　エ. want　オ. Ms. Yamamoto　カ. me ).") +
 askline("「（人）に～してもらいたい」＝ <b>want ＋ 人 ＋ to ＋ 動詞の原形</b>。") +
 steps(["<b>want Ms. Yamamoto to teach</b>（山本先生に教えてもらいたい）。", "<b>teach ＋ 人 ＋ もの</b>（人にものを教える）→ teach <b>me</b> <b>math</b>。"], cap="並べ方") +
 chunks([("I", "主語", 0), ("want", "①", 1), ("Ms. Yamamoto", "②", 2), ("to", "③", 3), ("teach", "④", 4), ("me", "⑤", 2), ("math.", "⑥", 2)]) +
 ans("イ　teach（4番目）") +
 miss("I want to teach ～ とすると「<b>私が</b>教えたい」になってしまう。教える人（山本先生）を want のすぐ後ろに置く。Ms. Yamamoto は2語で<b>1つ</b>。"))

q2 = qcard(2, "(2)", "", "must ～ ／ take off（ぬぐ）",
 prob("ここでくつを脱がなければいけません。〔4番目〕<br>( ア. your　イ. off　ウ. you　エ. take　オ. must ) shoes here.") +
 askline("「～しなければならない」＝ <b>must ＋ 動詞の原形</b>。「ぬぐ」＝ <b>take off</b>。") +
 chunks([("You", "①", 1), ("must", "②", 1), ("take", "③", 2), ("off", "④", 4), ("your", "⑤", 3), ("shoes here.", "", 0)]) +
 ans("イ　off（4番目）") +
 miss("日本文に主語はないが、英語では <b>You</b> がいる。take your off shoes とはならべない（your は shoes のすぐ前）。反対は put on（はく・着る）。"))

q3 = qcard(3, "(3)", "", "be good at ～ing（～するのが得意）",
 prob("私の父はピザを作るのが得意です。〔<b>5番目</b>〕<br>My ( ア. pizza　イ. is　ウ. good　エ. making　オ. father　カ. at ).") +
 askline("「～するのが得意だ」＝ <b>be good at ～ing</b>。at の後ろの動詞は <b>ing 形</b>。") +
 chunks([("My", "", 0), ("father", "①", 1), ("is", "②", 1), ("good", "③", 2), ("at", "④", 2), ("making", "⑤", 4), ("pizza.", "⑥", 3)]) +
 ans("エ　making（5番目）") +
 miss("ここは<b>5番目</b>。ほかの問題と同じ4番目（at）を答えない。at などの前置詞の後ろは to make ではなく making。"))

q4 = qcard(4, "(4)", "", "No one ～（だれも～ない）",
 prob("誰もその問題を解決することができませんでした。〔4番目〕<br>No ( ア. could　イ. problem　ウ. one　エ. solve　オ. the ).") +
 askline("「だれも～ない」＝ <b>No one</b> を主語にする。動詞は<b>否定にしない</b>。") +
 steps(["主語：<b>No one</b>（だれも～ない）。", "「～できた」＝ <b>could ＋ 動詞の原形</b> → could <b>solve</b>。", "何を？ → <b>the problem</b>（その問題）。"], cap="並べ方") +
 chunks([("No", "", 0), ("one", "①", 1), ("could", "②", 2), ("solve", "③", 2), ("the", "④", 4), ("problem.", "⑤", 3)]) +
 ans("オ　the（4番目）") +
 miss("No one がもう「～ない」の意味をもつので、couldn't にしない（語群にも not はない）。No one ＝ Nobody。"))

D4 = {"n": 4, "title": "並べかえ", "pt": "", "head": HEAD, "qs": [q1, q2, q3, q4]}
