# -*- coding: utf-8 -*-
from common import *

HEAD = howto("この大問の解き方", "① 日本文の<b>主語（～は・～が）</b>と<b>動詞</b>を決める　② 文の型（比較級 ＋ than any other ～・too … to ～ など）を見ぬく　③ <b>全部並べてから</b>数える。(2)だけ「<b>4番目</b>」。")

q1 = qcard(1, "(1)", "", "比較級 ＋ than any other ＋ 単数形",
 prob("（　）内の語句を並べかえ、日本文に合う英文を作り、〔　〕に指示された語順にくる語の記号を書きなさい。<br>マイクはクラスのほかのどの生徒よりも背が高いです。〔5番目〕<br>Mike ( ア. student　イ. any　ウ. taller　エ. other　オ. is　カ. than ) in his class.") +
 askline("「<b>ほかのどの</b>～<b>よりも</b>…」＝ <b>比較級 ＋ than any other ＋ 名詞の単数形</b>。") +
 chunks([("Mike", "主語", 0), ("is", "①", 1), ("taller", "②", 2), ("than", "③", 2), ("any", "④", 3), ("other", "⑤", 4), ("student", "⑥", 3), ("in his class.", "", 0)]) +
  ans("エ　other（5番目）") +
 miss("other any ではなく <b>any other</b> の順。後ろの名詞は<b>単数形</b> student。意味は Mike is the tallest student in his class. と同じ。"))

q2 = qcard(2, "(2)", "", "too … to ～（…すぎて～できない）",
 prob("そのスープは熱すぎて飲めません。〔<b>4番目</b>〕<br>The soup ( ア. drink　イ. to　ウ. hot　エ. is　オ. too ).") +
 askline("「…すぎて～できない」＝ <b>too ＋ 形容詞 ＋ to ＋ 動詞の原形</b>。") +
 chunks([("The soup", "主語", 0), ("is", "①", 1), ("too", "②", 2), ("hot", "③", 2), ("to", "④", 4), ("drink.", "⑤", 3)]) +
 ans("イ　to（4番目）") +
 miss("ここは<b>4番目</b>。not がないのに「飲め<b>ない</b>」の意味になる。so hot that I can't drink it と同じ。"))

q3 = qcard(3, "(3)", "", "関係代名詞 who（～する人）",
 prob("私にはイタリアに住んでいる友達がいます。〔5番目〕<br>( ア. a friend　イ. Italy　ウ. lives　エ. who　オ. in　カ. have　キ. I ).") +
 askline("まず「私には友達がいます」（I have a friend）。そのあと「<b>イタリアに住んでいる</b>」を <b>who ＋ 動詞</b>で後ろから友達につなぐ。") +
  chunks([("I", "①", 1), ("have", "②", 1), ("a friend", "③", 2), ("who", "④", 3), ("lives", "⑤", 4), ("in", "⑥", 3), ("Italy.", "⑦", 3)]) +
 ans("ウ　lives（5番目）") +
 miss("a friend は2語で<b>1つ</b>と数える。friend は1人なので live ではなく live<b>s</b>（語群もこの形）。"))

q4 = qcard(4, "(4)", "", "how to ～（～のしかた）",
 prob("彼女は駅への行き方を知っています。〔5番目〕<br>( ア. to　イ. she　ウ. how　エ. knows　オ. to　カ. get ) the station.") +
 askline("「～のしかた」＝ <b>how to ＋ 動詞の原形</b>。「～に着く・行く」＝ <b>get to ～</b>。to が<b>2つ</b>ある。") +
 chunks([("She", "①", 1), ("knows", "②", 1), ("how", "③", 2), ("to", "④", 2), ("get", "⑤", 4), ("to", "⑥", 3), ("the station.", "", 0)]) +
 ans("カ　get（5番目）") +
 miss("how to の to と、get to（～に着く）の to は別の役目。get the station とはしない。"))

D4 = {"n": 4, "title": "並べかえ", "pt": "", "head": HEAD, "qs": [q1, q2, q3, q4]}
