# -*- coding: utf-8 -*-
from common import *

HEAD = howto("この大問の解き方", "① 日本文の<b>主語（～は・～が）</b>と<b>動詞</b>を決める　② 文の型（疑問文の語順・Have you ever ～?・enough to ～ など）を見ぬく　③ <b>全部並べてから</b>数える。(3)だけ「<b>5番目</b>」。")

q1 = qcard(1, "(1)", "", "What do you do ～?（do が2つ）",
 prob("（　）内の語句を並べかえ、日本文に合う英文を作り、〔　〕に指示された語順にくる語句の記号を書きなさい。<br>あなたは放課後に何をしますか。〔4番目〕<br>What ( ア. school　イ. do　ウ. do　エ. after　オ. you )?") +
 askline("do が<b>2つ</b>ある。1つ目は疑問文を作る do、2つ目は「<b>する</b>」という動詞の do。") +
 chunks([("What", "何を", 0), ("do", "①", 1), ("you", "②", 1), ("do", "③ する", 2), ("after", "④", 4), ("school?", "⑤", 3)]) +
 ans("エ　after（4番目）") +
 miss("イ・ウ はどちらも do なので、1番目と3番目はどちらの記号でもよい。数えるのは4番目の <b>after</b>。after school ＝ 放課後に。"))

q2 = qcard(2, "(2)", "", "Have you ever been to ～?",
 prob("あなたはハワイに行ったことがありますか。〔4番目〕<br>( ア. you　イ. been　ウ. Hawaii　エ. to　オ. have　カ. ever )?") +
 askline("「～に行ったことがありますか」＝ <b>Have you ever been to ～?</b>") +
 chunks([("Have", "①", 1), ("you", "②", 1), ("ever", "③", 2), ("been", "④", 4), ("to", "⑤", 3), ("Hawaii?", "⑥", 3)]) +
 ans("イ　been（4番目）") +
 miss("ever（今までに）は<b>過去分詞 been の前</b>。Have you been ever ～ とはならべない。"))

q3 = qcard(3, "(3)", "", "come between A and B（AとBの間に来る）",
 prob("週の中で火曜日は月曜日と水曜日にはさまれています。〔<b>5番目</b>〕<br>In the ( ア. comes　イ. and　ウ. Monday　エ. week　オ. Tuesday　カ. between ) Wednesday.") +
 askline("はじめの In the の後ろは <b>week</b>（週の中で）。「AとBの間に」＝ <b>between A and B</b>。") +
 steps(["In the <b>week</b>（週の中で）。", "主語と動詞：<b>Tuesday comes</b>（火曜日は来る）。", "<b>between Monday and</b> Wednesday（月曜日と水曜日の間に）。"], cap="並べ方") +
 chunks([("In the", "", 0), ("week", "①", 1), ("Tuesday", "②", 2), ("comes", "③", 2), ("between", "④", 3), ("Monday", "⑤", 4), ("and", "⑥", 3), ("Wednesday.", "", 0)]) +
 ans("ウ　Monday（5番目）") +
 miss("ここは<b>5番目</b>。「はさまれている」を受け身にしなくても、come between ～（～の間に来る）で言える。"))

q4 = qcard(4, "(4)", "", "形容詞 ＋ enough to ～（～できるほど十分…）",
 prob("その教室は会議を開くことができるほど十分に広いです。〔4番目〕<br>The ( ア. enough　イ. classroom　ウ. hold　エ. large　オ. is　カ. to ) the meeting.") +
 askline("「～できるほど十分に…」＝ <b>形容詞 ＋ enough ＋ to ＋ 動詞の原形</b>。enough は形容詞の<b>後ろ</b>。") +
 chunks([("The", "", 0), ("classroom", "①", 1), ("is", "②", 1), ("large", "③", 2), ("enough", "④", 4), ("to", "⑤", 3), ("hold", "⑥", 3), ("the meeting.", "", 0)]) +
 ans("ア　enough（4番目）") +
 miss("enough large ではなく <b>large enough</b> の順。hold a meeting ＝「会議を開く」（hold は「持つ」だけではない）。"))

D4 = {"n": 4, "title": "並べかえ", "pt": "", "head": HEAD, "qs": [q1, q2, q3, q4]}
