# -*- coding: utf-8 -*-
"""2025年度 第2回"""
from zu import *

S3 = [
    ("My family lived in Australia / {{when}} I was ten years old.", "私の家族はオーストラリアに住んでいた / 私が10歳のとき。"),
    ("The baggage {{hasn't arrived}} yet, / so I'm still waiting for it.", "荷物はまだ着いていない / だから私はまだそれを待っている。"),
    ("A: Do you like baseball? / B: Yes, I do, / but my sister {{doesn't}}.", "A：野球は好き？ / B：うん、好きだよ / でも姉（妹）は好きじゃない。"),
    ("My brother {{broke}} his leg / yesterday.", "兄（弟）は脚を骨折した / 昨日。"),
    ("His bicycle is / as expensive {{as}} mine.", "彼の自転車は / 私のと同じくらい高い。"),
]
W3 = [("baggage", "バギッジ", "（旅行の）荷物"), ("not ～ yet", "イェット", "まだ～ない"), ("wait for ～", "ウェイト", "～を待つ"), ("break - broke - broken", "ブロウク", "折る・こわす"),
      ("leg", "レッグ", "脚"), ("as ～ as …", "アズ", "…と同じくらい～"), ("expensive", "イクスペンスィヴ", "（値段が）高い"), ("bicycle", "バイスィクル", "自転車")]

ZU = {
 (3, 1): zukai(
    cap("（　）の後ろは I was ten years old（<b>主語 ＋ 動詞</b>）") +
    blocks([("My family lived in Australia", "住んでいた", "w"), ("（　　）", "～とき", "r"), ("I", "主語", "b"), ("was ten", "動詞", "o")]),
    timeline(spans=[(30, 60, "when I was ten（10歳のとき）", "r")], left="生まれた", right="今"),
    vs(("🕰", "when ＋ 主語 ＋ 動詞", "when I was ten", "○"), ("⏳", "during ＋ 名詞", "during the summer", ""), ("❓", "if ＋ 主語 ＋ 動詞", "もし～なら（意味が合わない）", "")),
    say("文（主語＋動詞）の前で「～とき」は when")),
 (3, 2): zukai(
    cap("yet（まだ）＋ still waiting（まだ待っている）→ 今も着いていない") +
    timeline(marks=[(10, "送った", "k"), (95, "まだ来ない ✕", "r")], spans=[(10, 95, "まだ着いていない（今まで）", "b")], left="", right="今"),
    blocks([("The baggage", "荷物は", "b"), ("hasn't", "have not", "r"), ("arrived", "過去分詞", "r"), ("yet", "まだ", "o")]),
    say("not ～ yet は現在完了（have / has ＋ 過去分詞）といっしょ", "⏱")),
 (3, 3): zukai(
    cap("Do you like ～? には do で答える。主語が my sister（1人・3人称）なら？") +
    table(["主語", "ふつう", "否定"], [["I ／ you ／ we ／ they", "do", "don't"], ["he ／ she ／ {{my sister}}", "does", "{{doesn't}}"]]),
    blocks([("Yes, I do,", "私は好き", "b"), ("but", "でも", "g"), ("my sister", "3人称", "o"), ("doesn't", "好きじゃない", "r")]),
    say("like（一般動詞）の文 → be動詞（isn't・aren't）は使わない")),
 (3, 4): zukai(
    cap("yesterday（昨日）→ <b>過去形</b>") +
    timeline(marks=[(40, "yesterday：broke", "r")], left="", right="今"),
    table(["原形", "過去形", "過去分詞"], [["break", "{{broke}}", "broken"]]),
    say("broken は have や be と使う形。1語で「折った」なら broke。")),
 (3, 5): zukai(
    cap("as ～ as … ＝ …と<b>同じくらい</b>～") +
    vs(("🚲 ＝ 🚲", "as expensive as mine", "私のと同じくらい高い", "○"), ("🚲 ＞ 🚲", "more expensive than mine", "私のより高い", "")),
    blocks([("as", "同じくらい", "r"), ("expensive", "高い", "o"), ("as", "～と", "r"), ("mine", "私の（自転車）", "b")]),
    say("前に as があれば、後ろも as。than は比べる er・more のとき。")),
 (4, 1): zukai(
    cap("too ～ to … ＝ <b>～すぎて…できない</b>") +
    blocks([("You are", "あなたは", "b"), ("too young", "幼すぎる", "r"), ("to live alone", "一人で暮らすには", "o")]),
    slots([("You", "5", "あなたは"), ("are", "1", "です"), ("too", "4", "～すぎる"), ("young", "6", "幼い"), ("to", "3", ""), ("live", "2", "暮らす")], cap_="最後の alone は（　）の外") +
    say("3番目＝too（4）、5番目＝to（3）→ 4－3", "🎯")),
 (4, 2): zukai(
    cap("by（～によって）は<b>前置詞</b>。前置詞の後ろの動詞は ～ing") +
    blocks([("help me", "助けて", "w"), ("by", "前置詞", "y"), ("moving", "～ing", "r"), ("the branch", "枝を", "o")]),
    table(["前置詞 ＋ ～ing", "意味"], [["by {{moving}}", "動かすことによって"], ["without hearing", "聞かずに"], ["before entering", "入る前に"]]),
    say("by to move・by move とは言わない")),
 (5, 1): zukai(
    cap("プラスチックは 見つける？ 見つけ<b>られる</b>？") +
    vs(("🔍", "人が find する", "する側", ""), ("🧴", "プラスチックは find される", "される側 → 受け身", "○")),
    blocks([("Plastic", "主語（される側）", "b"), ("is", "be動詞", "o"), ("found", "過去分詞", "r")]) +
    table(["原形", "過去形", "過去分詞"], [["find", "found", "{{found}}"]]),
    say("主語が「もの」＋ be動詞 → まず受け身を考える")),
 (5, 4): zukai(
    cap("文のはじめの To ～, は「<b>～するために</b>」が多い") +
    blocks([("To stop plastic waste", "ごみを止めるために", "r"), ("we have to know …", "知らなければならない", "b")]),
    vs(("🎯", "～するために", "gets up early <b>to walk</b> the dog", "○"), ("👈", "～するための", "something cold <b>to drink</b>", ""), ("🟰", "～すること", "is <b>to teach</b> ／ It is … <b>to know</b>", "")),
    say("「なぜ？」と聞いて答えになれば「～するために」", "🎯")),
 (5, 6): zukai(
    cap("「～しなければならない」＝ have to") +
    blocks([("We also", "私たちはまた", "b"), ("have to", "～しなければならない", "r"), ("reduce", "減らす", "o")]),
    cap("「私たちが使う」は「量」の<b>後ろ</b>") +
    arrow("the amount of plastic", "we use", "どんな量？"),
    slots([("have", "1", ""), ("to", "4", "～しなければ"), ("reduce", "2", "減らす"), ("the amount of plastic", "3", "プラスチックの量"), ("we", "6", "私たちが"), ("use", "5", "使う")]) +
    say("3番目＝reduce（2）、5番目＝we（6）→ 2－6", "🎯")),
}

CHK = [
 ("熟語・連語", "not ～ yet の意味は？", "まだ～ない", ["もう～した", "二度と～ない", "いつも～ない"], "The baggage hasn't arrived yet.", "荷物はまだ着いていない。", ""),
 ("熟語・連語", "wait for ～ の意味は？", "～を待つ", ["～をさがす", "～を運ぶ", "～を送る"], "I'm still waiting for it.", "私はまだそれを待っている。", ""),
 ("熟語・連語", "as expensive as ～ の意味は？", "～と同じくらい高い", ["～より高い", "～ほど高くない", "いちばん高い"], "His bicycle is as expensive as mine.", "彼の自転車は私のと同じくらい高い。", ""),
 ("熟語・連語", "too young to live alone の意味は？", "幼すぎて一人で暮らせない", ["一人で暮らせるほど大人だ", "幼いので一人で暮らしたい", "一人で暮らすと若くなる"], "You are too young to live alone.", "あなたは幼すぎて一人で暮らせない。", "too ～ to … ＝ ～すぎて…できない"),
 ("熟語・連語", "have to ～ の意味は？", "～しなければならない", ["～してもよい", "～したい", "～するつもりだ"], "We also have to reduce the amount of plastic we use.", "私たちは使うプラスチックの量を減らさなければならない。", ""),
 ("文法", "My family lived in Australia (　) I was ten.", "when", ["during", "for", "if"], "My family lived in Australia when I was ten years old.", "私が10歳のとき家族はオーストラリアに住んでいた。", "主語＋動詞の前で「～とき」は when"),
 ("文法", "The baggage (　) yet.", "hasn't arrived", ["didn't arrive", "isn't arriving", "won't arrive"], "The baggage hasn't arrived yet.", "荷物はまだ着いていない。", "not ～ yet は現在完了"),
 ("文法", "Yes, I do, but my sister (　).", "doesn't", ["don't", "isn't", "aren't"], "Yes, I do, but my sister doesn't.", "うん、好き。でも姉は好きじゃない。", "3人称（my sister）→ doesn't"),
 ("文法", "My brother (　) his leg yesterday.", "broke", ["broken", "breaks", "breaking"], "My brother broke his leg yesterday.", "兄は昨日脚を骨折した。", "break - broke - broken"),
 ("文法", "Please help me by (　) the branch.", "moving", ["move", "moved", "to move"], "Please help me by moving the branch.", "枝を動かして助けて。", "前置詞の後ろは ～ing"),
 ("文法", "Plastic is (　) everywhere.　「見つけられる」", "found", ["find", "finding", "to find"], "Plastic is found in the stomachs of dead dolphins.", "死んだイルカの胃の中でプラスチックが見つかる。", "受け身 ＝ be ＋ 過去分詞"),
 ("文法", "He gets up early to walk the dog. の to walk の意味は？", "散歩させるために", ["散歩させること", "散歩させるための", "散歩させて"], "My brother always gets up early to walk the dog.", "兄は犬を散歩させるためにいつも早起きする。", "目的 ＝ ～するために"),
]
