# -*- coding: utf-8 -*-
"""2024年度 第2回"""
from zu import *

S3 = [
    ("My family {{lived}} in London / five years ago.", "私の家族はロンドンに住んでいた / 5年前に。"),
    ("The shoes {{you are wearing}} / look expensive.", "あなたがはいているくつは / 高そうに見える。"),
    ("John is my grandmother's son. / He is my {{uncle}}.", "ジョンは祖母の息子だ。 / 彼は私のおじだ。"),
    ("Where was my key {{found}}?", "私のかぎはどこで見つかったのですか。"),
    ("Please walk / as {{fast}} as you can.", "歩いてください / できるだけ速く。"),
]
W3 = [("～ ago", "アゴウ", "～前に"), ("wear", "ウェア", "身につけている・はいている"), ("look ～", "ルック", "～に見える"), ("expensive", "イクスペンスィヴ", "（値段が）高い"),
      ("grandmother", "グランマザァ", "祖母"), ("uncle", "アンクル", "おじ"), ("key", "キー", "かぎ"), ("as ～ as you can", "アズ", "できるだけ～")]

ZU = {
 (3, 1): zukai(
    cap("five years ago（5年<b>前</b>）→ 過去形") +
    timeline(marks=[(25, "5年前：lived", "r")], left="", right="今"),
    vs(("🕰", "lived", "過去形（ago といっしょ）", "○"), ("⏱", "have lived", "今まで住んでいる（ago とは使えない）", "×")),
    say("ago・yesterday・last ～ があれば過去形", "🕰")),
 (3, 2): zukai(
    cap("The shoes を<b>後ろから</b>説明する") +
    arrow("The shoes", "you are wearing", "どんなくつ？"),
    blocks([("The shoes you are wearing", "主語のかたまり", "b"), ("look", "見える", "g"), ("expensive", "高そう", "o")]),
    say("名詞 ＋ 主語 ＋ 動詞 ＝「（主語）が～している名詞」。that がなくてもよい。")),
 (3, 3): zukai(
    cap("家族の図でたどる") +
    strip([("grandmother", "祖母", "b"), ("son", "その息子", "y"), ("＝ John", "親の兄弟", "r")]),
    table(["男", "女", "意味"], [["{{uncle}}", "aunt", "おじ ／ おば"], ["brother", "sister", "兄弟 ／ 姉妹"], ["son", "daughter", "息子 ／ 娘"]]),
    say("祖母の息子（お父さんかお母さんの兄弟）は おじ ＝ uncle", "👨‍👩‍👦")),
 (3, 4): zukai(
    cap("かぎは 見つける？ 見つけ<b>られる</b>？") +
    vs(("🔍", "人が find する", "する側", ""), ("🔑", "かぎは find される", "される側 → 受け身", "○")),
    blocks([("Where", "どこで", "g"), ("was", "be動詞", "o"), ("my key", "主語", "b"), ("found", "過去分詞", "r"), ("?", "", "w")]),
    say("受け身の疑問文 ＝ be動詞 ＋ 主語 ＋ 過去分詞（find - found - {{found}}）")),
 (3, 5): zukai(
    cap("as ～ as you can ＝ <b>できるだけ～</b>") +
    blocks([("as", "", "r"), ("fast", "速く（もとの形）", "o"), ("as", "", "r"), ("you can", "あなたができる", "b")]),
    vs(("🏃", "as fast as", "as と as の間は もとの形", "○"), ("❌", "as faster as", "er はつけない", "×")),
    say("as と as の間は er・more をつけない")),
 (4, 2): zukai(
    cap("骨組み「それは 若い男の人 だった」") +
    blocks([("It", "それは", "b"), ("was", "だった", "g"), ("a young man", "若い男の人", "o")]),
    arrow("a young man", "wearing an old coat", "何をしている人？"),
    slots([("It", "3", "それは"), ("was", "5", "だった"), ("a", "1", ""), ("young man", "7", "若い男の人"), ("wearing", "6", "着ている"), ("an", "2", ""), ("old coat", "4", "古い上着")]) +
    say("3番目＝a（1）、5番目＝wearing（6）→ 1－6。old の前は an", "🎯")),
 (4, 4): zukai(
    cap("疑問詞 ＋ to ～ のセット") +
    table(["形", "意味"], [["{{what}} to do", "何をすべきか"], ["how to do", "どのようにすべきか"], ["when to do", "いつすべきか"], ["where to go", "どこへ行くべきか"]]),
    blocks([("I've decided", "決めた", "b"), ("what", "何を", "r"), ("to do", "すべきか", "o")]),
    say("do の「何を」がない → what")),
 (4, 5): zukai(
    cap("若者は代金を<b>はらわなかった</b>") +
    vs(("💸", "by paying", "はらうことで", ""), ("🙅", "without paying", "はらわないで", "○")),
    blocks([("took the smells", "においを取った", "b"), ("without", "～しないで", "r"), ("paying", "～ing", "o")]),
    say("前置詞（without・by）の後ろは ～ing")),
 (5, 3): zukai(
    cap("「～できた」＝ were able to ～") +
    blocks([("people", "人々は", "b"), ("were able", "できた", "r"), ("to find", "見つけること", "o")]),
    arrow("places", "to buy masks", "何のための場所？"),
    slots([("people", "3", "人々は"), ("were", "7", ""), ("able", "1", "できた"), ("to find", "6", "見つける"), ("places", "4", "場所"), ("to buy", "5", "買うための"), ("masks", "2", "マスク")]) +
    say("3番目＝able（1）、5番目＝places（4）→ 1－4", "🎯")),
}

CHK = [
 ("熟語・連語", "as fast as you can の意味は？", "できるだけ速く", ["あなたと同じくらい速く", "あなたより速く", "速くできるなら"], "Please walk as fast as you can.", "できるだけ速く歩いてください。", ""),
 ("熟語・連語", "what to do の意味は？", "何をすべきか", ["どうやってするか", "いつするか", "何をしたか"], "I've decided what to do.", "何をすべきか決めた。", "疑問詞 ＋ to ～"),
 ("熟語・連語", "without paying の意味は？", "はらわないで", ["はらうことで", "はらったあとで", "はらうために"], "He took the smells without paying for them.", "彼は代金をはらわずににおいを取った。", ""),
 ("熟語・連語", "be able to ～ の意味は？", "～できる", ["～したい", "～しなければならない", "～してもよい"], "People were able to find places to buy masks.", "人々はマスクを買える場所を見つけられた。", ""),
 ("熟語・連語", "look expensive の意味は？", "高そうに見える", ["高いものをさがす", "高いところを見る", "安そうに見える"], "The shoes you are wearing look expensive.", "あなたがはいているくつは高そうだ。", "look ＋ ようす ＝ ～に見える"),
 ("文法", "My family (　) in London five years ago.", "lived", ["have lived", "live", "lives"], "My family lived in London five years ago.", "家族は5年前ロンドンに住んでいた。", "ago → 過去形"),
 ("文法", "The shoes (　) look expensive.", "you are wearing", ["are wearing", "that are wearing", "that you are worn"], "The shoes you are wearing look expensive.", "あなたがはいているくつは高そうだ。", "名詞 ＋ 主語 ＋ 動詞"),
 ("文法", "祖母の息子 ＝ (　)", "uncle", ["aunt", "brother", "child"], "John is my grandmother's son. He is my uncle.", "ジョンは祖母の息子。私のおじだ。", ""),
 ("文法", "Where was my key (　)?", "found", ["find", "finding", "to find"], "Where was my key found?", "私のかぎはどこで見つかったの？", "受け身の疑問文"),
 ("文法", "It was a young man (　) an old coat.", "wearing", ["wears", "wore", "worn"], "It was a young man wearing an old coat.", "それは古い上着を着た若い男の人だった。", "人 ＋ ～ing ＝ ～している人"),
 ("文法", "(　) old coat", "an", ["a", "the a", "one a"], "an old coat", "古い上着", "母音（ア・イ・ウ・エ・オ）で始まる語の前は an"),
]
