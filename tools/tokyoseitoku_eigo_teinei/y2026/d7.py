# -*- coding: utf-8 -*-
from ts import *

HOW = dougu("4問とも同じやり方", dt(["順番", "やること"], [["①", "日本文から「<b>だれが・どうする</b>」の骨組みを作る"], ["②", "残りの語を<b>まとまり</b>にして後ろにつける"], ["③", "答えは<b>記号</b>で書く（英語ではない）"]]))

HEAD = head(7, "並べかえ",
    "日本文の意味になるように、ア～エの語（句）を並べかえて<b>記号</b>で答える。",
    [("(1)", "～された窓", 2), ("(2)", "最も高い山の一つ", 2), ("(3)", "どの国へ行ったことがあるか", 2), ("(4)", "ミーという名の猫", 2)], extra=HOW)

q1 = card(7, 1, "～された…（名詞 ＋ 過去分詞）",
 "これは昨日壊された窓です。<br>" + en("（ア this　イ broken　ウ the window　エ is ）yesterday."),
 "骨組み「これは窓です」を作り、「昨日壊された」を<b>窓の後ろ</b>につける。",
 ("名詞 ＋ 過去分詞 ＋ 語句", tiles([("the window", "窓", 1), ("broken", "壊された", 4), ("yesterday", "昨日", 0)]) + "<p>「昨日壊された」のように語句がつくときは、名詞の<b>後ろ</b>から説明する。</p>"),
 ("日本文の「これは～です」を英語にする。", "This is ～ が骨組み。"),
 [("骨組み", tiles([("This", "ア これは", 1, "ア"), ("is", "エ です", 1, "エ"), ("the window", "ウ 窓", 1, "ウ")])),
  ("後ろにつける", tiles([("This is the window", "これは窓です", 0), ("broken", "壊された", 4, "イ"), ("yesterday.", "昨日", 0)]))],
 "ア　エ　ウ　イ", ["broken を the window の前に置く。→ yesterday がつくので後ろ。"], bun="This is the window broken yesterday.")

q2 = card(7, 2, "最も高い山の一つ（one of the ＋ 最上級）",
 "これは日本で最も高い山の一つです。<br>" + en("This is（ ア highest　イ the　ウ of　エ one ）mountains in Japan."),
 "「～の<b>一つ</b>」＝ <b>one of</b> ～。そのあとに the highest（最も高い）。",
 ("one of the ＋ 最上級 ＋ 複数", tiles([("one", "1つ", 4), ("of", "～の", 1), ("the highest", "最も高い", 2), ("mountains", "山（s がつく）", 0)])),
 ("（　）の後ろの mountains（s がつく）を見る。", "たくさんの山の中の「1つ」→ one of。"),
 [("並べる", tiles([("one", "エ", 4, "エ"), ("of", "ウ", 1, "ウ"), ("the", "イ", 1, "イ"), ("highest", "ア", 2, "ア"), ("mountains", "", 0)])),
  ("できた文", wg("This is|one|of|the highest|mountains|in Japan.", "これは～だ|1つ|～の中の|最も高い|山|日本で", "これは日本で最も高い山の一つだ。"))],
 "エ　ウ　イ　ア", ["the one of … と the を先に置く。→ one of the の順。"], bun="This is one of the highest mountains in Japan.")

q3 = card(7, 3, "どの国へ行ったことがあるか（現在完了の疑問文）",
 "あなたのお兄さんはどの国へ行ったことがありますか。<br>" + en("（ ア your brother　イ has　ウ what country　エ been ）to ?"),
 "「<b>どの国</b>」を文の最初に置き、そのあとを<b>疑問文の順番</b>（has が主語の前）にする。",
 ("行ったことがある ＝ have（has）been to ～", tiles([("Your brother", "お兄さんは", 1), ("has been to", "行ったことがある", 2), ("France", "フランスに", 3)]) + "<p>まず、ふつうの文で考える。</p>"),
 ("日本文の「どの国」＝ what country を最初に置く。", "疑問詞（what など）は文のいちばん前。"),
 [("ふつうの文 → 疑問文", tiles([("Your brother", "主語", 1), ("has", "", 2), ("been to", "", 2), ("France", "国", 3)]) + "<p>↓ 国を what country にして前へ、has を主語の前へ。</p>"),
  ("並べる", tiles([("What country", "ウ", 4, "ウ"), ("has", "イ", 2, "イ"), ("your brother", "ア", 1, "ア"), ("been", "エ", 2, "エ"), ("to ?", "", 0)]))],
 "ウ　イ　ア　エ", ["What country your brother has been to? とする。→ 疑問文なので has を主語の前に出す。"], bun="What country has your brother been to?")

q4 = card(7, 4, "ミーという名の猫（which で説明をつなぐ）",
 "彼女はミーという名の猫を飼っている。<br>" + en("She has（ ア called　イ a cat　ウ is　エ which ）Mie."),
 "骨組み「彼女は<b>猫を</b>飼っている」のあとに、which で「ミーと呼ばれている」をつなぐ。",
 ("which ＝ 前の物・動物を説明するつなぎの語", tiles([("a cat", "猫", 1), ("which", "それは", 4), ("is called Mie", "ミーと呼ばれている", 2)]) + "<p>be called ～ ＝ ～と呼ばれている。</p>"),
 ("骨組み She has のすぐあとに何を飼っているか（a cat）を置く。", "残りの3語で「ミーと呼ばれている」を作る。"),
 [("骨組み", tiles([("She has", "彼女は飼っている", 0), ("a cat", "イ 猫を", 1, "イ")])),
  ("which でつなぐ", tiles([("which", "エ", 4, "エ"), ("is", "ウ", 2, "ウ"), ("called", "ア", 2, "ア"), ("Mie.", "ミーと", 0)]))],
 "イ　エ　ウ　ア", ["a cat which called is とする。→ is called（呼ばれている）の順。"], bun="She has a cat which is called Mie.")

CARDS = [HEAD, q1, q2, q3, q4]
