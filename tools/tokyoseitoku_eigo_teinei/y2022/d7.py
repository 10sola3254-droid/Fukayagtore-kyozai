# -*- coding: utf-8 -*-
from ts import *

HOW = dougu("4問とも同じやり方", dt(["順番", "やること"], [["①", "日本文から「<b>だれが・どうする</b>」の骨組みを作る"], ["②", "残りの語を<b>まとまり</b>にして後ろにつける"], ["③", "答えは<b>記号</b>で書く（英語ではない）"]]))

HEAD = head(7, "並べかえ",
    "日本文の意味になるように、ア～エの語（句）を並べかえて<b>記号</b>で答える。",
    [("(1)", "気を付けなければならない", 2), ("(2)", "ピアノを弾くことは", 2), ("(3)", "英語を話す多くの人々", 3), ("(4)", "犬をシロと呼ぶ", 2)], extra=HOW)

q1 = card(7, 1, "have to be careful（気をつけなければならない）",
 "火を使うときには気を付けなければならない。<br>" + en("You（ ア to　イ be　ウ have　エ careful ）when you use fire."),
 "「～しなければならない」＝ <b>have to ＋ 動詞の原形</b>。「気をつける」＝ <b>be careful</b>。",
 ("have to ＋ be ＋ 形容詞", tiles([("have to", "～しなければならない", 4), ("be", "～である", 1), ("careful", "注意深い", 2)])),
 ("You のすぐあとに have を置く。", "have to のあとは動詞の原形 be。"),
 [("並べる", tiles([("You", "", 0), ("have", "ウ", 4, "ウ"), ("to", "ア", 4, "ア"), ("be", "イ", 1, "イ"), ("careful", "エ", 2, "エ")]))],
 "ウ　ア　イ　エ", ["have to careful とする。→ careful は形容詞なので be が必要。"], bun="You have to be careful when you use fire.")

q2 = card(7, 2, "～ing が主語（～することは）",
 "ピアノを弾くことは私にとってとても楽しい。<br>" + en("（ ア the piano　イ a lot of fun　ウ is　エ playing ）for me."),
 "主語「<b>ピアノを弾くこと</b>は」＝ <b>playing the piano</b>。～ing で「～すること」。",
 ("～ing ＝ ～すること（主語になる）", tiles([("Playing the piano", "ピアノを弾くことは", 4), ("is", "です", 1), ("a lot of fun", "とても楽しい", 2)])),
 ("文の最初に playing を置く。", "「～することは」が主語なので、文の最初。"),
 [("並べる", tiles([("Playing", "エ", 4, "エ"), ("the piano", "ア", 4, "ア"), ("is", "ウ", 1, "ウ"), ("a lot of fun", "イ", 2, "イ"), ("for me.", "", 0)]))],
 "エ　ア　ウ　イ", ["the piano is … から始める。→ 「ピアノは楽しい」ではなく「ピアノを<b>弾くこと</b>は」。"], bun="Playing the piano is a lot of fun for me.")

q3 = card(7, 3, "名詞 ＋ ～ing ＋ 語句（～している…）",
 "マレーシアでは英語を話す多くの人々に会えるでしょう。<br>" + en("In Malaysia, you will（ ア many people　イ meet　ウ speaking　エ English ）."),
 "骨組み「あなたは<b>会う</b>だろう」→ will <b>meet</b>。「人々」の<b>後ろ</b>に「英語を話している」をつける。",
 ("日本語と英語の順番のちがい", dt(["日本語", "英語"], [["英語を話す → 人々", "人々 ← 英語を話している"], ["", "<span class='r'>many people speaking English</span>"]])),
 ("will のすぐあとに meet を置く。", "will のあとは動詞の原形。"),
 [("並べる", tiles([("you will", "", 0), ("meet", "イ", 1, "イ"), ("many people", "ア", 2, "ア"), ("speaking", "ウ", 4, "ウ"), ("English", "エ", 4, "エ")]))],
 "イ　ア　ウ　エ", ["日本語の順に speaking English many people とする。→ 説明は名詞の後ろ。"], bun="In Malaysia, you will meet many people speaking English.")

q4 = card(7, 4, "call A B（AをBと呼ぶ）",
 "私たちは私たちの犬をシロと呼びます。<br>" + en("We（ ア Shiro　イ our　ウ call　エ dog ）."),
 "<b>call A B</b> ＝ AをBと呼ぶ。「<b>を</b>」の A が先、「<b>と</b>」の B があと。",
 ("call A B", tiles([("call", "呼ぶ", 1), ("our dog", "A（犬を）", 4), ("Shiro", "B（シロと）", 2)])),
 ("We のすぐあとに call を置く。", "「私たちは呼ぶ」が骨組み。"),
 [("並べる", tiles([("We", "", 0), ("call", "ウ", 1, "ウ"), ("our", "イ", 4, "イ"), ("dog", "エ", 4, "エ"), ("Shiro", "ア", 2, "ア")]))],
 "ウ　イ　エ　ア", ["call Shiro our dog とする。→「犬を」が先、「シロと」があと。"], bun="We call our dog Shiro.")

CARDS = [HEAD, q1, q2, q3, q4]
