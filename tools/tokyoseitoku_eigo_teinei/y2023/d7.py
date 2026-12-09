# -*- coding: utf-8 -*-
from ts import *

HOW = dougu("4問とも同じやり方", dt(["順番", "やること"], [["①", "日本文から「<b>だれが・どうする</b>」の骨組みを作る"], ["②", "残りの語を<b>まとまり</b>にして後ろにつける"], ["③", "答えは<b>記号</b>で書く（英語ではない）"]]))

HEAD = head(7, "並べかえ",
    "日本文の意味になるように、ア～エの語（句）を並べかえて<b>記号</b>で答える。",
    [("(1)", "猫の方が犬よりも好き", 2), ("(2)", "ハサミをとってくれる？", 2), ("(3)", "何か温かい飲み物", 2), ("(4)", "何回行ったことがある？", 2)], extra=HOW)

q1 = card(7, 1, "like A better than B（BよりAが好き）",
 "私は猫の方が犬よりも好きです。あなたはどうですか？<br>" + en("I like（ ア better　イ cats　ウ dogs　エ than ）. How about you?"),
 "骨組み「私は<b>猫が</b>好き」を作り、「犬<b>よりも</b>」を後ろにつける。",
 ("like A better than B", tiles([("like", "好き", 0), ("cats", "A", 1), ("better", "よりよく", 4), ("than", "～より", 2), ("dogs", "B", 2)])),
 ("I like のすぐあとに、好きな物（cats）を置く。", "好きな物が先、くらべる物は than のあと。"),
 [("並べる", tiles([("I like", "", 0), ("cats", "イ 猫", 1, "イ"), ("better", "ア", 4, "ア"), ("than", "エ", 2, "エ"), ("dogs", "ウ 犬", 2, "ウ")]))],
 "イ　ア　エ　ウ", ["I like dogs better than cats とする。→ 好きなのは猫。猫が先。"], bun="I like cats better than dogs. How about you?")

q2 = card(7, 2, "Can you pass me ～?（～をとってくれる？）",
 "ごめん。ハサミをとってくれる？<br>" + en("Sorry, can（ ア me　イ the scissors　ウ pass　エ you ）?"),
 "「～してくれる？」＝ Can <b>you</b> ～?。そのあとに〈pass ＋ <b>人</b> ＋ <b>もの</b>〉。",
 ("pass ＋ 人 ＋ もの ＝ 人にものをわたす", tiles([("pass", "わたす", 1), ("me", "人（私に）", 2), ("the scissors", "もの（ハサミを）", 2)])),
 ("can のすぐあとに you を置く。", "Can you ～? は「～してくれる？」の決まった形。"),
 [("並べる", tiles([("can", "", 0), ("you", "エ", 4, "エ"), ("pass", "ウ", 1, "ウ"), ("me", "ア", 2, "ア"), ("the scissors", "イ", 2, "イ")]))],
 "エ　ウ　ア　イ", ["can me pass … とする。→ can のあとは you（だれがするか）。"], bun="Sorry, can you pass me the scissors?")

q3 = card(7, 3, "something ＋ 形容詞 ＋ to ～",
 "外はとても寒いですね。何か温かい飲み物はいかがですか？<br>" + en("It's very cold outside. Would you like（ ア drink　イ hot　ウ something　エ to ）?"),
 "「何か<b>温かい</b>飲み物」＝ something <b>hot</b> to drink。形容詞は something の<b>後ろ</b>。",
 ("something ＋ 形容詞 ＋ to ～", tiles([("something", "何か", 4), ("hot", "温かい", 1), ("to drink", "飲むための", 2)]) + "<p>hot something とは言わない。</p>"),
 ("Would you like（～はいかが？）のあとに something を置く。", "「何か」が先、くわしい説明は後ろ。"),
 [("並べる", tiles([("something", "ウ", 4, "ウ"), ("hot", "イ", 1, "イ"), ("to", "エ", 2, "エ"), ("drink", "ア", 2, "ア")]))],
 "ウ　イ　エ　ア", ["hot something とする。→ something のときは形容詞を後ろに。"], bun="Would you like something hot to drink?", note="エ ア ウ イ（to drink something hot）も正解")

q4 = card(7, 4, "How many times ～?（何回～？）",
 "イングランドには何回行ったことがありますか？ ― 2回ありますよ。<br>" + en("（ ア have　イ how　ウ times　エ many ）you been to England? ― I've been there twice."),
 "回数をたずねる ＝ <b>How many times</b>。そのあとは疑問文の順（have ＋ 主語）。",
 ("How many times ＝ 何回", tiles([("How", "どれくらい", 4), ("many", "多くの", 4), ("times", "回", 4)]) + "<p>答えの twice（2回）が回数なのがヒント。</p>"),
 ("答えの文の twice（2回）を見る。", "回数の答え → 質問は How many times。"),
 [("並べる", tiles([("How", "イ", 4, "イ"), ("many", "エ", 4, "エ"), ("times", "ウ", 4, "ウ"), ("have", "ア", 1, "ア"), ("you been to England?", "", 0)]))],
 "イ　エ　ウ　ア", ["How many have times … とする。→ How many times はひとまとまり。"], bun="How many times have you been to England?")

CARDS = [HEAD, q1, q2, q3, q4]
