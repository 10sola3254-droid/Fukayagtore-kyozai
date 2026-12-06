# -*- coding: utf-8 -*-
from common import *

ASK7 = asklist([
    (1, "私は猫の方が犬よりも好きです。", "like A better than B"),
    (2, "ごめん。ハサミをとってくれる？", "Can you ＋ pass ＋ 人 ＋ もの"),
    (3, "何か温かい飲み物はいかがですか？", "something ＋ 形容詞 ＋ to ～"),
    (4, "イングランドには何回行ったことがありますか？", "How many times ＋ 疑問文"),
])

q1 = qcard(1, "(1)", "", "like A better than B（BよりAが好き）",
 prob("私は猫の方が犬よりも好きです。あなたはどうですか？<br>" + en("I like（ ア better　イ cats　ウ dogs　エ than ）. How about you?")) +
 askline("「猫の方が犬<b>よりも</b>好き」の語順。") +
 steps(["骨組み「私は猫が好き」→ I like cats.",
        ("「～よりも」は better than ～ を後ろにつける。", chunks([("I like", "私は好き", 0), ("cats", "イ 猫が", 1), ("better", "ア よりよく", 4), ("than", "エ ～よりも", 2), ("dogs", "ウ 犬", 2)]))]) +
 grp(ans("イ　ア　エ　ウ"), touan("できあがる文", "I like cats better than dogs. How about you?")) +
 miss("× I like better cats（好きなもの cats は like のすぐあと）"))

q2 = qcard(2, "(2)", "", "Can you pass me ～?（～をとってくれる？）",
 prob("ごめん。ハサミをとってくれる？<br>" + en("Sorry, can（ ア me　イ the scissors　ウ pass　エ you ）?")) +
 askline("「～してくれる？」のお願いの文。「<b>私に</b>」「<b>ハサミを</b>」の順番。") +
 steps(["「～してくれる？」＝ Can you ～? → can のあとに エ you。",
        ("pass ＋ 人 ＋ もの ＝「人にものを手わたす」。", chunks([("can", "～してくれる？", 0), ("you", "エ あなたが", 1), ("pass", "ウ 手わたす", 4), ("me", "ア 私に", 3), ("the scissors", "イ ハサミを", 2)]))]) +
 grp(ans("エ　ウ　ア　イ"), touan("できあがる文", "Sorry, can you pass me the scissors?")) +
 miss("pass ＋ 人 ＋ もの（give と同じ形）。scissors（ハサミ）はいつも s がつく。"))

q3 = qcard(3, "(3)", "", "something ＋ 形容詞 ＋ to ～（何か～な…するもの）",
 prob("外はとても寒いですね。何か温かい飲み物はいかがですか？<br>" + en("It's very cold outside. Would you like（ ア drink　イ hot　ウ something　エ to ）?")) +
 askline("「<b>何か温かい飲み物</b>」の語順。") +
 steps(["「～はいかがですか」＝ Would you like ～? のあとに「何か」＝ ウ something。",
        ("something のときは、形容詞（hot）を<b>後ろ</b>に置き、そのあとに to drink（飲むための）。", chunks([("something", "ウ 何か", 4), ("hot", "イ 温かい", 1), ("to drink", "エ ア 飲むための", 2)]))]) +
 grp(ans("ウ　イ　エ　ア"), touan("できあがる文", "Would you like something hot to drink?")) +
 note("※学校の解答では、Would you like to drink something hot?（エ ア ウ イ）も正解です。") +
 miss("× hot something（something の前に形容詞を置かない）"))

q4 = qcard(4, "(4)", "", "How many times ～?（何回～？）",
 prob("イングランドには何回行ったことがありますか？ ― 2回ありますよ。<br>" + en("（ ア have　イ how　ウ times　エ many ）you been to England? ― I've been there twice.")) +
 askline("答えの twice（2回）から、<b>回数</b>をたずねる文。") +
 steps(["回数をたずねる ＝ <b>How many times</b>（イ エ ウ）。",
        ("そのあとは疑問文の語順（have ＋ 主語 ＋ 過去分詞）。", chunks([("How many times", "イ エ ウ 何回", 4), ("have", "ア", 1), ("you", "あなたは", 0), ("been to England?", "イングランドに行ったことがある", 2)]))]) +
 grp(ans("イ　エ　ウ　ア"), touan("できあがる文", "How many times have you been to England?")) +
 miss("have been to ～ ＝ ～に行ったことがある。twice ＝ 2回、once ＝ 1回。"))

D7 = dict(n=7, title="並べかえ", pt="", head=ASK7 + INTRO7, qs=[q1, q2, q3, q4])
