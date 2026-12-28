# -*- coding: utf-8 -*-
"""DS＝書く問題のまちがいの選択肢、OS＝並べかえの英文（スラッシュ訳）、W＝大問3〜5で覚える単語、CHK＝覚えるチェッカー（熟語・連語・文法）"""
J, G = "熟語・連語", "文法"
DS = {(1, 3): ["spare", "good", "cheap"], (3, 1): ["Will", "Let's", "Do"], (3, 2): ["so", "very", "to"], (3, 3): ["for", "in", "until"], (3, 4): ["cheap", "cheapest", "less"]}
OS = {(1, 2): ("I thought about all the things / I did / during the summer vacation.", "私はすべてのことについて考えた / 私がした / 夏休みの間に。"),
      (4, 1): ("My father always stays / at home / on Sundays.", "私の父はいつもいる / 家に / 日曜日に。"), (4, 2): ("John has never tried natto / before.", "ジョンは一度も納豆を食べてみたことがない / 今までに。"),
      (4, 3): ("The man helped her / carry the box.", "その男性は彼女を手伝った / その箱を運ぶのを。"), (4, 4): ("That is all / I wanted to say.", "それはすべてです / 私が言いたかった。")}
W = {3: [("Shall we ～?", "～しませんか"), ("tired", "つかれた"), ("sick in bed", "病気で寝ている"), ("cost", "（お金が）かかる"), ("cheaper", "もっと安い")], 4: [("stay at home", "家にいる"), ("try", "ためす・食べてみる"), ("carry", "運ぶ")],
     5: [("order", "注文する"), ("iced coffee", "アイスコーヒー"), ("in a hurry", "急いで"), ("overseas", "海外"), ("include", "ふくむ"), ("add", "加える"), ("sparkling water", "炭酸水")]}
CHK = [
 (J, "for free の意味は？", "無料で", ["自由に", "ひまなときに", "高いねだんで"], "We could enter the museum for free.", "私たちは美術館に無料で入れた。", ""),
 (J, "The sun came out. の意味は？", "太陽が出た", ["太陽がしずんだ", "太陽がかくれた", "太陽がまぶしい"], "At around 2 p.m. the sun came out.", "午後2時ごろ太陽が出た。", "out ＝ 雲の外へ"),
 (J, "without thinking any more の意味は？", "それ以上考えずに", ["もっとよく考えて", "考えたあとで", "考えながら"], "Without thinking any more, we rented two bicycles.", "それ以上考えずに、自転車を2台借りた。", "without ～ing ＝ ～しないで"),
 (J, "an hour and a half の意味は？", "1時間半", ["30分", "半日", "1時間15分"], "I usually woke up an hour and a half earlier than this.", "ふだんは、これより1時間半早く起きていた。", ""),
 (J, "A picture is worth a thousand words. の意味は？", "1枚の絵は千の言葉の価値がある", ["写真は千円で売れる", "絵は言葉より安い", "絵をかくには千語が必要だ"], "A picture is worth a thousand words.", "1枚の絵は千の言葉の価値がある。", "worth ＝ ～の価値がある"),
 (J, "few people の意味は？", "ほとんど人がいない", ["少し人がいる", "たくさんの人", "新しい人たち"], "It is mostly swamp and rivers, so few people live there.", "ほとんどが沼と川なので、住む人はほとんどいない。", "a few は「少しいる」"),
 (J, "Here you are. の意味は？", "はい、どうぞ", ["ここはどこ？", "あなたはだれ？", "こちらへ来て"], "Here you are. One iced coffee.", "はい、どうぞ。アイスコーヒーです。", "物をわたすとき"),
 (J, "in a hurry の意味は？", "急いで", ["ゆっくり", "おこって", "だまって"], "I'm in a hurry.", "私は急いでいる。", ""),
 (G, "all the things (　) during the summer vacation　「私がした」", "I did", ["did I", "I doing", "to I did"], "I thought about all the things I did during the summer vacation.", "夏休みの間にしたすべてのことについて考えた。", "説明はうしろにつける"),
 (G, "(　) we play soccer after school?　「～しませんか」", "Shall", ["Will", "Did", "Have"], "Shall we play soccer after school?", "放課後にサッカーをしませんか。", "＝ Let's play soccer."),
 (G, "He was (　) tired to help his mother.", "too", ["so", "very", "enough"], "He was too tired to help his mother.", "彼はつかれすぎて、お母さんを手伝えなかった。", "too ～ to … ＝ ～すぎて…できない"),
 (G, "Mike has been sick in bed (　) last Sunday.", "since", ["for", "during", "in"], "Mike has been sick in bed since last Sunday.", "マイクはこの前の日曜日からずっと病気だ。", "since ＋ 始まった時、for ＋ 長さ"),
 (G, "The man helped her (　) the box.", "carry", ["carried", "carrying to", "carries"], "The man helped her carry the box.", "その男性は彼女が箱を運ぶのを手伝った。", "help ＋ 人 ＋ 動きのもとの形"),
 (G, "John has (　) tried natto before.", "never", ["ever not", "no", "not never"], "John has never tried natto before.", "ジョンは今までに納豆を食べてみたことがない。", "never は has と過去分詞の間"),
]
