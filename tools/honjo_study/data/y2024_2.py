# -*- coding: utf-8 -*-
"""DS＝書く問題のまちがいの選択肢、OS＝並べかえの英文（スラッシュ訳）、W＝大問3〜5で覚える単語、CHK＝覚えるチェッカー（熟語・連語・文法）"""
J, G = "熟語・連語", "文法"
DS = {(1, 2): ["cold", "early", "warm"], (3, 1): ["go", "goes", "going"], (3, 2): ["four", "six", "fifth"], (3, 3): ["will", "doesn't", "isn't"], (3, 4): ["old", "years", "tall"]}
OS = {(1, 6): ("It took me a long time / to finish my project.", "長い時間がかかった / 私の課題を終えるのに。"),
      (4, 1): ("The museum was filled / with people.", "その美術館はいっぱいだった / 人々で。"), (4, 2): ("My brother has just finished / reading the book.", "私の兄はちょうど終えたところだ / その本を読むことを。"),
      (4, 3): ("My hobby is / to take pictures of animals.", "私の趣味は～です / 動物の写真を撮ること。"), (4, 4): ("Is there anything / I can do for you?", "何かありますか / あなたのために私にできる。")}
W = {3: [("theater", "映画館・劇場"), ("in total", "合計で"), ("aunt", "おば"), ("age", "年齢")], 4: [("be filled with ～", "～でいっぱいだ"), ("hobby", "趣味"), ("take pictures", "写真を撮る")],
     5: [("lose", "なくす"), ("a moment ago", "ちょっと前に"), ("look for ～", "～をさがす"), ("probably", "たぶん"), ("drop", "落とす"), ("indoor shoes", "上ばき"), ("worry", "心配する"), ("saying", "ことわざ"), ("in the end", "最後には")]}
CHK = [
 (J, "On the other hand の意味は？", "いっぽうで（反対に）", ["手の上に", "それだけでなく", "手伝って"], "On the other hand, only two of the cars were orange.", "いっぽうで、オレンジの車はたった2台だった。", "反対のことをならべるとき"),
 (J, "take care of ～ の意味は？", "～の世話をする", ["～をこわす", "～に気づく", "～をほめる"], "My grandparents often took care of me.", "祖父母がよく私の世話をしてくれた。", ""),
 (J, "be proud of ～ の意味は？", "～をほこりに思う", ["～におどろく", "～をおこる", "～がこわい"], "Well done. I'm proud of you.", "よくやった。おまえをほこりに思うよ。", ""),
 (J, "according to ～ の意味は？", "～によると", ["～のために", "～のかわりに", "～の前に"], "According to a survey in 2014, 48.5% of cars in Japan were white.", "2014年の調査によると、日本の車の48.5％が白だった。", ""),
 (J, "once a month の意味は？", "月に1回", ["1か月ずっと", "来月に", "月の初めに"], "You must check the miso once a month.", "月に1回、みそを確かめなければならない。", ""),
 (J, "What's wrong? の意味は？", "どうしたの？", ["何がほしいの？", "だれのせい？", "なんて悪い！"], "What's wrong? Did you lose something?", "どうしたの？何かなくしたの？", "こまっている人に声をかけるとき"),
 (J, "What do you mean? の意味は？", "どういう意味？", ["何をしているの？", "何歳ですか？", "何が好き？"], "What do you mean? — It means everything is okay in the end.", "どういう意味？— 最後にはすべてうまくいくという意味だよ。", "mean ＝ 意味する"),
 (J, "All's well that ends well. の意味は？", "終わりよければすべてよし", ["早起きは三文の得", "急がば回れ", "時は金なり"], "All's well that ends well.", "終わりよければすべてよし。", "英語のことわざ"),
 (G, "It took me a long time (　) my project.", "to finish", ["finish", "finished", "finishes"], "It took me a long time to finish my project.", "課題を終えるのに長い時間がかかった。", "It takes 人 時間 to ～"),
 (G, "White paint is less expensive than (　) color.　「ほかのどの色より」", "any other", ["other any", "all", "the other any"], "White paint is less expensive than any other color.", "白の塗料は、ほかのどの色より安い。", "＝ いちばん安い"),
 (G, "He will come back soon, (　) he?", "won't", ["will", "isn't", "doesn't"], "Your brother will come back soon, won't he?", "お兄さんはもうすぐ帰ってくるよね。", "will の文には won't をつける"),
 (G, "My brother has just finished (　) the book.", "reading", ["to read", "read", "reads"], "My brother has just finished reading the book.", "兄はちょうどその本を読み終えたところだ。", "finish のあとは ～ing"),
 (G, "The museum was filled (　) people.", "with", ["by", "of", "for"], "The museum was filled with people.", "その美術館は人々でいっぱいだった。", "be filled with ～"),
 (G, "Is there anything (　) for you?　「私にできる」", "I can do", ["can I do", "do I can", "I do can"], "Is there anything I can do for you?", "あなたのために何か私にできることはありますか。", "説明の中は「だれが ＋ 動き」の順"),
]
EX = {'study': ('There are some studies that show miso has a good effect on our health.', 'みそが健康によい効果を持つと示す研究がいくつかある。')}
