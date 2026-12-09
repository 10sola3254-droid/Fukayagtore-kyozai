# -*- coding: utf-8 -*-
from ts import *

HOW = dougu("4問とも同じやり方", dt(["順番", "やること"], [["①", "日本文から「<b>だれが・どうする</b>」の骨組みを作る"], ["②", "残りの語を<b>まとまり</b>にして後ろにつける"], ["③", "答えは<b>記号</b>で書く（英語ではない）"]]))

HEAD = head(7, "並べかえ",
    "日本文の意味になるように、ア～エの語（句）を並べかえて<b>記号</b>で答える。",
    [("(1)", "あなたに助けてもらいたい", 2), ("(2)", "彼女にプレゼントをあげた", 2), ("(3)", "散歩させている友達", 2), ("(4)", "ずっとよい", 2)], extra=HOW)

q1 = card(7, 1, "want ＋ 人 ＋ to ～（人に～してほしい）",
 "数学は、私にとって難しいので、あなたに助けてもらいたい。<br>" + en("Math is hard for me, and I（ ア help　イ to　ウ you　エ want ）me."),
 "「あなたに助けて<b>もらいたい</b>」＝ want ＋ <b>人</b> ＋ to ～。",
 ("want ＋ 人 ＋ to ～ ＝ 人に～してほしい", tiles([("want", "ほしい", 4), ("you", "人", 1), ("to help", "助けることを", 2), ("me", "私を", 0)])),
 ("骨組み「私は～してほしい」→ I want。", "I のすぐあとは動詞の want。"),
 [("並べる", tiles([("I", "", 0), ("want", "エ", 4, "エ"), ("you", "ウ", 1, "ウ"), ("to", "イ", 2, "イ"), ("help", "ア", 2, "ア"), ("me.", "", 0)]))],
 "エ　ウ　イ　ア", ["I want to help you me とする。→ 人（you）は want のすぐあと。"], bun="Math is hard for me, and I want you to help me.")

q2 = card(7, 2, "give ＋ もの ＋ to ＋ 人",
 "妹の誕生日に、私は彼女にプレゼントをあげました。<br>" + en("For her birthday, I（ ア gave　イ my sister　ウ to　エ a present ）."),
 "語群に <b>to</b> がある → 〈gave ＋ <b>もの</b> ＋ to ＋ <b>人</b>〉の順。",
 ("give の2つの形", dt(["形", "例"], [["give ＋ 人 ＋ もの", "gave my sister a present（to なし）"], ["give ＋ もの ＋ <b>to</b> ＋ 人", "<span class='r'>gave a present to my sister</span>"]])),
 ("骨組み「私はあげた」→ I gave。", "語群に to があるので、もの → to → 人 の順。"),
 [("並べる", tiles([("I", "", 0), ("gave", "ア", 1, "ア"), ("a present", "エ もの", 2, "エ"), ("to", "ウ", 4, "ウ"), ("my sister", "イ 人", 2, "イ")]))],
 "ア　エ　ウ　イ", ["gave my sister to a present とする。→ to のあとは「人」。"], bun="For her birthday, I gave a present to my sister.")

q3 = card(7, 3, "人 ＋ who ＋ 動詞（～する人）",
 "私には、毎朝犬を散歩させている友達がいます。<br>" + en("I have a（ ア walks　イ her dog　ウ friend　エ who ）every morning."),
 "骨組み「私には<b>友達</b>がいる」のあとに、<b>who</b> で「犬を散歩させている」をつなぐ。",
 ("who ＝ 人を後ろから説明するつなぎの語", tiles([("a friend", "友達", 1), ("who", "その人は", 4), ("walks her dog", "犬を散歩させる", 2)]) + "<p>もの・動物なら which。</p>"),
 ("a のすぐあとに名詞 friend を置く。", "a のあとは名詞。"),
 [("骨組み", tiles([("I have a", "", 0), ("friend", "ウ 友達", 1, "ウ")])),
  ("who でつなぐ", tiles([("who", "エ", 4, "エ"), ("walks", "ア 散歩させる", 2, "ア"), ("her dog", "イ 犬を", 2, "イ"), ("every morning.", "毎朝", 0)]))],
 "ウ　エ　ア　イ", ["a who … とする。→ a のあとは名詞（friend）。"], bun="I have a friend who walks her dog every morning.")

q4 = card(7, 4, "much ＋ 比較級（ずっと～）",
 "私の新しいスマホは、前のものよりずっとよい。<br>" + en("My new smartphone（ ア than　イ much　ウ works　エ better ）my old one."),
 "主語のあとに動詞 works。「<b>ずっと</b>よい」＝ <b>much better</b>。",
 ("比較級を強める much", tiles([("much", "ずっと", 4), ("better", "よりよく", 2), ("than", "～より", 2)]) + "<p>very better とは言わない。</p>"),
 ("主語 My new smartphone のあとに動詞を置く → works。", "主語のすぐあとは動詞。"),
 [("並べる", tiles([("My new smartphone", "", 0), ("works", "ウ 動く", 1, "ウ"), ("much", "イ ずっと", 4, "イ"), ("better", "エ よく", 2, "エ"), ("than", "ア ～より", 2, "ア"), ("my old one.", "前のもの", 0)]))],
 "ウ　イ　エ　ア", ["better much とする。→ much は better の前。"], bun="My new smartphone works much better than my old one.")

CARDS = [HEAD, q1, q2, q3, q4]
