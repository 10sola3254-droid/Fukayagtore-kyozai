# -*- coding: utf-8 -*-
from ts import *

HOW = dougu("3問とも同じやり方", dt(["順番", "やること"], [["①", "（　）の<b>前後</b>の語を見る"], ["②", "会話なら<b>答えの文</b>、ふつうの文なら <b>so・because</b> などをヒントにする"], ["③", "選択肢を1つずつ入れて、合わないものを消す"]]))

HEAD = head(6, "文法の選択",
    "英文の（　）に入る語（句）を選ぶ。",
    [("(1)", "How（　）？ 答えは時間の長さ", 3), ("(2)", "行ってしまって今いない", 2), ("(3)", "decide のあとの形", 3)], extra=HOW)

q1 = card(6, 1, "How long ～?（どのくらいの時間）",
 en("\"How（　　）will it take to finish this homework?\"　\"I think it'll take me about an hour.\"") + ch("ア about", "イ long", "ウ often", "エ soon"),
 "<b>答えの文</b>を見る。about an hour（約1時間）＝ 時間の長さ → それをたずねる言い方。",
 ("How ＋ 1語 の質問", dt(["質問", "たずねること", "答えの例"], [["<span class='r'>How long</span>", "<span class='r'>時間の長さ</span>", "about an hour"], ["How often", "回数", "twice a week"], ["How soon", "あとどれくらいで", "in ten minutes"]])),
 ("答えの文の about an hour に印をつける。", "答えが「時間の長さ」なら、質問は How long。"),
 [("2つの文を1語ずつ", wg("How|!(　　)|will it take|to finish this homework?", "どのくらい|？|かかるだろうか|この宿題を終えるのに", "この宿題を終えるのに、どのくらい（の時間）かかる？") +
   wg("I think|it'll take me|^about an hour.", "～と思う|私に～かかるだろう|約1時間", "1時間くらいかかると思う。")),
  ("当てはめる", "<p>時間の長さ → How <span class='r'>long</span>。</p>")],
 "イ　long", ["答えの文の about につられてアにする。→ How about は「～はどう？」。"])

q2 = card(6, 2, "have gone to（行ってしまって今いない）",
 en("My parents（　　）to a school reunion, so I'm home alone tonight.") + ch("ア have gone", "イ have been", "ウ go", "エ are"),
 "<b>so</b>（だから）のあとを見る。「今夜、家でひとり」→ 両親は出かけて<b>今いない</b>。",
 ("have gone と have been", dt(["形", "意味"], [["<span class='r'>have gone to ～</span>", "<span class='r'>～へ行ってしまった（今いない）</span>"], ["have been to ～", "～へ行ったことがある（経験）"]])),
 ("so のあとを日本語にする。", "結果（家でひとり）から、前の文の意味が決まる。"),
 [("文を1語ずつ", wg("My parents|!(　　)|to a school reunion,|*so|I'm home alone|tonight.", "両親は|？|同窓会へ|だから|家でひとりだ|今夜", "両親は同窓会へ（行ってしまった）ので、今夜はひとりだ。")),
  ("選択肢を消す", ox([("ア", "have gone（行ってしまった）", "○", "○", "今いない"), ("イ", "have been（行ったことがある）", "×", "話", "経験の意味"), ("ウ", "go", "×", "話", "毎日の習慣になる"), ("エ", "are", "×", "形", "are to ～ にならない")]))],
 "ア　have gone", ["have been を選ぶ。→ been は「行ったことがある（経験）」。今いないのは gone。"])

q3 = card(6, 3, "decide to ＋ 動詞の原形",
 en("David wants to improve his English skills. He decided（　　）an online course.") + ch("ア take", "イ taking", "ウ to take", "エ takes"),
 "decided（決めた）のすぐあとの形を選ぶ。",
 ("to のあとに動詞が来る語", tiles([("decide", "決める", 1), ("to", "", 4), ("take", "動詞の原形", 2)]) + "<p>want to・hope to・decide to は同じ形。ing は使わない。</p>"),
 ("（　）の前の decided に印をつける。", "decide のあとの形は決まっている。"),
 [("文を1語ずつ", wg("He|^decided|!(　　)|an online course.", "彼は|決めた|？|オンライン講座を", "彼はオンライン講座を（受けることに）決めた。")),
  ("選択肢を消す", ox([("ア", "take", "×", "形", "動詞が2つ続く"), ("イ", "taking", "×", "形", "decide のあとに ing はない"), ("ウ", "to take", "○", "○", "decide to ＋ 原形"), ("エ", "takes", "×", "形", "動詞が2つ続く")]))],
 "ウ　to take", ["enjoy ～ing と同じと思って taking にする。→ decide は to ＋ 原形。"])

CARDS = [HEAD, q1, q2, q3]
