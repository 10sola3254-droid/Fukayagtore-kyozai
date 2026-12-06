# -*- coding: utf-8 -*-
from common import *

ASK7 = asklist([
    (1, "数学は、私にとって難しいので、あなたに助けてもらいたい。", "want ＋ 人 ＋ to ～"),
    (2, "妹の誕生日に、私は彼女にプレゼントをあげました。", "give ＋ もの ＋ to ＋ 人"),
    (3, "私には、毎朝犬を散歩させている友達がいます。", "人 ＋ who ＋ 動詞"),
    (4, "私の新しいスマホは、前のものよりずっとよい。", "much ＋ 比較級"),
])

q1 = qcard(1, "(1)", "", "want ＋ 人 ＋ to ～（人に～してほしい）",
 prob("数学は、私にとって難しいので、あなたに助けてもらいたい。<br>" + en("Math is hard for me, and I（ ア help　イ to　ウ you　エ want ）me.")) +
 askline("「あなたに助けて<b>ほしい</b>」の語順。") +
 steps(["骨組み「私は～してほしい」→ I want。",
        ("want ＋ 人 ＋ to ＋ 動詞の原形 ＝「人に～してほしい」。", chunks([("I", "私は", 0), ("want", "エ ～してほしい", 4), ("you", "ウ あなたに", 1), ("to help", "イ ア 助けることを", 2), ("me", "私を", 0)]))]) +
 grp(ans("エ　ウ　イ　ア"), touan("できあがる文", "Math is hard for me, and I want you to help me.")) +
 miss("× I want to help you me（「人」は want のすぐあと）"))

q2 = qcard(2, "(2)", "", "give ＋ もの ＋ to ＋ 人",
 prob("妹の誕生日に、私は彼女にプレゼントをあげました。<br>" + en("For her birthday, I（ ア gave　イ my sister　ウ to　エ a present ）.")) +
 askline("「<b>何を</b>」「<b>だれに</b>」の順番。語群に <b>to</b> がある。") +
 steps(["骨組み「私はあげた」→ I gave。",
        ("to がある → give ＋ もの ＋ <b>to</b> ＋ 人。", chunks([("I", "私は", 0), ("gave", "ア あげた", 1), ("a present", "エ プレゼントを", 2), ("to", "ウ ～に", 4), ("my sister", "イ 妹", 3)]))]) +
 grp(ans("ア　エ　ウ　イ"), touan("できあがる文", "For her birthday, I gave a present to my sister.")) +
 miss("give ＋ 人 ＋ もの（gave my sister a present）なら to はいらない。to があるので「もの」が先。"))

q3 = qcard(3, "(3)", "", "人 ＋ who ＋ 動詞（～する人）",
 prob("私には、毎朝犬を散歩させている友達がいます。<br>" + en("I have a（ ア walks　イ her dog　ウ friend　エ who ）every morning.")) +
 askline("「友達がいる」に「毎朝犬を散歩させている」という説明をつなぐ。") +
 steps(["骨組み「私には友達がいる」→ I have a friend.（a のあとに ウ friend）",
        ("who で friend に説明をつなぐ。who のすぐあとに動詞。", chunks([("I have a friend", "ウ 友達がいる", 1), ("who", "エ （その友達は）", 4), ("walks", "ア 散歩させる", 2), ("her dog", "イ 犬を", 2), ("every morning", "毎朝", 0)]))]) +
 grp(ans("ウ　エ　ア　イ"), touan("できあがる文", "I have a friend who walks her dog every morning.")) +
 miss("who は「人」を後ろから説明するつなぎの語。もの・動物なら which。"))

q4 = qcard(4, "(4)", "", "much ＋ 比較級（ずっと～）",
 prob("私の新しいスマホは、前のものよりずっとよい。<br>" + en("My new smartphone（ ア than　イ much　ウ works　エ better ）my old one.")) +
 askline("「ずっとよい」を「<b>ずっとよく動く</b>」と読みかえる。") +
 steps(["主語 My new smartphone のあとに動詞 → works（動く）。",
        ("「ずっと」の much は比較級 better の前。", chunks([("My new smartphone", "新しいスマホは", 0), ("works", "ウ 動く", 1), ("much", "イ ずっと", 4), ("better", "エ よりよく", 2), ("than", "ア ～より", 2), ("my old one", "前のもの", 0)]))]) +
 grp(ans("ウ　イ　エ　ア"), touan("できあがる文", "My new smartphone works much better than my old one.")) +
 miss("× very better（比較級を強めるのは much）"))

D7 = dict(n=7, title="並べかえ", pt="", head=ASK7 + INTRO7, qs=[q1, q2, q3, q4])
