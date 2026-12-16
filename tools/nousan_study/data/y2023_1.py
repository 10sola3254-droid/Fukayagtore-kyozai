# -*- coding: utf-8 -*-
"""2023年度 第1回"""
from zu import *

S3 = [
    ("He is known {{to}} everyone.", "彼はみんなに知られている。"),
    ("Have you finished your homework {{yet}}?", "もう宿題を終えましたか。"),
    ("This is the watch / {{broken}} by Ken.", "これは時計だ / ケンにこわされた。"),
    ("I had breakfast, / {{but}} I'm hungry.", "私は朝食を食べた / でもおなかがすいている。"),
    ("I don't know / where {{Emi lives}}.", "私は知らない / エミがどこに住んでいるか。"),
]
W3 = [("be known to ～", "ノウン", "～に知られている"), ("everyone", "エヴリワン", "みんな"), ("Have you ～ yet?", "イェット", "もう～しましたか"), ("finish", "フィニッシュ", "終える"),
      ("watch", "ワッチ", "うで時計"), ("break - broke - broken", "ブロウクン", "こわす"), ("hungry", "ハングリィ", "おなかがすいた")]

ZU = {
 (3, 1): zukai(
    cap("be known の後ろの前置詞で意味が変わる") +
    vs(("👥", "be known {{to}} ～", "～（人）に知られている", "○"), ("⭐", "be known for ～", "～で有名だ（理由）", "")),
    blocks([("He", "彼は", "b"), ("is known", "知られている", "o"), ("to", "～に", "r"), ("everyone", "みんな（人）", "b")]),
    say("後ろが「人」なら to、「有名な理由」なら for")),
 (3, 2): zukai(
    cap("Have you ～? の疑問文で「<b>もう</b>」は yet") +
    table(["文", "yet の意味"], [["疑問文 Have you ～ {{yet}}?", "もう～しましたか"], ["否定文 I haven't ～ yet.", "まだ～していない"]]),
    blocks([("Have you", "あなたは", "b"), ("finished", "終えた", "o"), ("your homework", "宿題を", "g"), ("yet?", "もう", "r")]),
    say("since（～から）・before（前に）は意味が合わない")),
 (3, 3): zukai(
    cap("時計は こわす？ こわさ<b>れた</b>？") +
    arrow("the watch", "broken by Ken", "どんな時計？"),
    vs(("👦", "ケンが break した", "する側", ""), ("⌚", "時計は break された", "される側 → broken", "○")),
    table(["原形", "過去形", "過去分詞"], [["break", "broke", "{{broken}}"]]) +
    say("名詞 ＋ 過去分詞 ＋ by 人 ＝「人に～された名詞」")),
 (3, 4): zukai(
    cap("前と後ろは<b>反対</b>の内容") +
    vs(("🍞", "朝食を食べた", "", ""), ("😋", "おなかがすいている", "", "")),
    table(["語", "つなぎ方"], [["{{but}}", "↔️ 反対（しかし）"], ["so", "➡️ 結果（だから）"], ["or", "🔀 どちらか（または）"]]),
    say("食べたのに、おなかがすいている → but", "↔️")),
 (3, 5): zukai(
    cap("ふつうの疑問文は does が前") +
    blocks([("Where", "疑問詞", "r"), ("does", "", "g"), ("Emi", "主語", "b"), ("live?", "動詞", "o")]),
    cap("文の中では <b>疑問詞 ＋ 主語 ＋ 動詞</b>（does は消えて lives）") +
    blocks([("I don't know", "知らない", "w"), ("where", "疑問詞", "r"), ("Emi", "主語", "b"), ("lives", "動詞", "o")]),
    say("know の後ろの where ～ は ふつうの順番", "🔄")),
 (4, 1): zukai(
    cap("前に was → was ＋ ～ing（～していた）") +
    blocks([("I", "私は", "b"), ("was", "過去", "r"), ("thinking", "～ing", "r"), ("of", "～のことを", "y"), ("what to eat", "何を食べるか", "o")]),
    vs(("💭", "was thinking of", "考えていた", "○"), ("❌", "was thought of", "考えられた（受け身）", "×")),
    say("think of ～ ＝ ～のことを考える")),
 (4, 2): zukai(
    cap("It is ～ for 人 to … ＝ <b>人にとって…するのは～だ</b>") +
    blocks([("it is", "（訳さない）", "g"), ("easier", "より簡単", "r"), ("for me", "私にとって", "b"), ("to eat", "食べるのは", "o"), ("this salad", "このサラダを", "w")]),
    slots([("it", "5", ""), ("is", "4", ""), ("easier", "1", "より簡単"), ("for", "3", "～にとって"), ("me", "6", "私"), ("to", "7", ""), ("eat", "2", "食べる")]) +
    say("3番目＝easier（1）、5番目＝me（6）→ 1－6", "🎯")),
 (4, 3): zukai(
    cap("like の後ろに〈主語 ＋ 動詞〉→ like は「<b>～のように</b>」") +
    vs(("❤️", "I like children.", "好き", ""), ("🟰", "like we do to a child", "子どもにするように", "○")),
    blocks([("The man talked to his wife", "妻に話した", "b"), ("like", "～のように", "r"), ("we do", "（＝ talk）私たちが話す", "o"), ("to a child", "子どもに", "g")]),
    say("do は前の talk のくり返し")),
 (5, 3): zukai(
    cap("to ＋ 動詞 は3つの使い方") +
    vs(("🎯", "～するために", "studied hard <b>to pass</b>", "○"), ("👈", "～するための", "nothing <b>to do</b>", ""), ("🟰", "～すること", "was <b>to be</b> ／ it is … <b>to study</b>", "")),
    blocks([("used them", "それらを使った", "b"), ("to carry goods", "品物を運ぶために", "r")]),
    say("「なぜ？」の答えになれば「～するために」", "🎯")),
 (5, 5): zukai(
    cap("「～がいる」＝ there are。「～している〇〇」＝ 名詞 ＋ ～ing") +
    blocks([("there", "", "g"), ("are now", "今いる", "b"), ("about one million wild camels", "およそ100万頭の野生のラクダ", "o"), ("living", "生息している", "r"), ("in Australia", "オーストラリアに", "g")]),
    slots([("are now", "2", "今いる"), ("about", "1", "およそ"), ("one million", "5", "100万"), ("wild camels", "6", "野生のラクダ"), ("living", "4", "生きている"), ("in", "3", "～に")]) +
    say("3番目＝one million（5）、5番目＝living（4）→ 5－4", "🎯")),
}

CHK = [
 ("熟語・連語", "be known to ～ の意味は？", "～に知られている", ["～で有名だ", "～を知っている", "～として知られている"], "He is known to everyone.", "彼はみんなに知られている。", "for なら「～で有名」"),
 ("熟語・連語", "think of ～ の意味は？", "～のことを考える", ["～を忘れる", "～を食べる", "～を選ぶ"], "I was thinking of what to eat.", "何を食べようか考えていた。", ""),
 ("熟語・連語", "back to back の意味は？", "背中合わせに", ["行ったり来たり", "もう一度", "向かい合って"], "I sat back to back with them.", "私は彼らと背中合わせにすわった。", ""),
 ("熟語・連語", "no longer ～ の意味は？", "もはや～ない", ["もっと長く", "長い間", "まだ～だ"], "Camels were no longer needed.", "ラクダはもはや必要とされなくなった。", ""),
 ("熟語・連語", "not many ～ の意味は？", "あまり多くない", ["とても多い", "1つもない", "いくつか"], "Not many people know this.", "これを知っている人はあまり多くない。", ""),
 ("熟語・連語", "more … than any other ～ の意味は？", "ほかのどの～よりも…（いちばん）", ["ほかの～と同じ", "ほかの～より少ない", "ほかに～はない"], "Australia has more camels than any other country.", "オーストラリアにはどの国よりも多くのラクダがいる。", "比較級で「いちばん」を表す"),
 ("文法", "Have you finished your homework (　)?", "yet", ["before", "either", "since"], "Have you finished your homework yet?", "もう宿題を終えた？", "疑問文の yet ＝ もう"),
 ("文法", "This is the watch (　) by Ken.", "broken", ["break", "breaking", "broke"], "This is the watch broken by Ken.", "これはケンにこわされた時計だ。", "名詞 ＋ 過去分詞"),
 ("文法", "I had breakfast, (　) I'm hungry.", "but", ["so", "or", "for"], "I had breakfast, but I'm hungry.", "朝食を食べたけど、おなかがすいている。", "反対 → but"),
 ("文法", "I don't know where (　).", "Emi lives", ["does Emi live", "did Emi live", "is Emi living"], "I don't know where Emi lives.", "エミがどこに住んでいるか知らない。", "文の中は 疑問詞＋主語＋動詞"),
 ("文法", "It is easier (　) me to eat this salad.", "for", ["to", "of", "with"], "It is easier for me to eat this salad with chopsticks.", "このサラダは箸のほうが食べやすい。", "It is ～ for 人 to …"),
 ("文法", "They used camels to carry goods. の to carry の意味は？", "運ぶために", ["運ぶこと", "運ぶための", "運んで"], "They used camels to carry goods.", "品物を運ぶためにラクダを使った。", "目的"),
]
