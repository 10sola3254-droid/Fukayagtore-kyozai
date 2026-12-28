# -*- coding: utf-8 -*-
"""DS＝書く問題のまちがいの選択肢、OS＝並べかえの英文（スラッシュ訳）、W＝大問3〜5で覚える単語、CHK＝覚えるチェッカー（熟語・連語・文法）"""
J, G = "熟語・連語", "文法"
DS = {(1, 2): ["fall", "travel", "walk"], (3, 1): ["good", "well", "best"], (3, 2): ["back", "next", "before"], (3, 3): ["Sunday", "Saturday", "Tuesday"], (3, 4): ["Study", "Studied", "Studies"]}
OS = {(1, 6): ("However, / making it outdoors on a fire / made the curry taste more delicious.", "しかし、 / 外で火を使って作ることが / カレーをもっとおいしい味にした。"),
      (4, 1): ("They are afraid of / snakes.", "彼らは～を怖がる / ヘビを。"), (4, 2): ("Will you lend me / your pencil?", "私に貸してくれませんか / あなたの鉛筆を。"),
      (4, 3): ("He always wears / something yellow.", "彼はいつも身に着けている / 何か黄色いものを。"), (4, 4): ("The song / sung by that group / is popular.", "曲は / あのグループによって歌われている / 人気がある。")}
W = {3: [("behind ～", "～のうしろに"), ("in front of ～", "～の前に"), ("yesterday", "きのう"), ("important", "大切な")], 4: [("be afraid of ～", "～を怖がる"), ("lend", "貸す"), ("wear", "身に着ける"), ("popular", "人気がある")],
     5: [("sneakers", "スニーカー"), ("smell good", "よいにおいがする"), ("expensive", "（ねだんが）高い"), ("travel around the world", "世界中を旅行する"), ("ticket", "チケット"), ("French fries", "フライドポテト"), ("by the way", "ところで")]}
CHK = [
 (J, "by themselves の意味は？", "自分たちだけで", ["みんなの前で", "少しずつ", "急いで"], "I was worried about them going by themselves.", "私は、彼らが自分たちだけで行くのを心配した。", "on our own も「自分たちだけで」"),
 (J, "How about ～? の意味は？", "～はどうですか", ["～はいくらですか", "～はどこですか", "～はいつですか"], "How about this campsite in Chichibu?", "秩父のこのキャンプ場はどう？", "What about ～? も同じ意味"),
 (J, "make sure to ～ の意味は？", "必ず～しなさい", ["～してはいけない", "～しなくてもよい", "～したことがある"], "Make sure to leave the area the same as when you arrive.", "必ず、着いたときと同じようにしておきなさい。", ""),
 (J, "trip over の意味は？", "つまずいてころぶ", ["旅行する", "とびこえる", "さがす"], "Don't trip over.", "つまずかないでね。", "trip には「旅行」と「つまずく」がある"),
 (J, "Many hands make light work. の意味は？", "人手が多いと仕事が楽になる", ["手をきれいにすると気持ちがよい", "明るい所で働くとよい", "手が大きいと力が強い"], "Many hands make light work.", "多くの手は仕事を軽くする。", "この light は「軽い」"),
 (J, "in contrast の意味は？", "対照的に（反対に）", ["そのうえ", "たとえば", "だから"], "In contrast, kyogen plays are funny and short.", "対照的に、狂言はおもしろくて短い。", ""),
 (J, "By the way の意味は？", "ところで", ["とちゅうで", "この方法で", "ついに"], "By the way, I'm hungry.", "ところで、おなかがすいたよ。", "話を変えるとき。on the way は「とちゅうで」"),
 (J, "be afraid of ～ の意味は？", "～を怖がる", ["～が好きだ", "～にあきる", "～をほこりに思う"], "They are afraid of snakes.", "彼らはヘビを怖がる。", ""),
 (J, "in front of ～ の意味は？", "～の前に", ["～のうしろに", "～のとなりに", "～の下に"], "Jim is standing in front of Cathy.", "ジムはキャシーの前に立っている。", "反対は behind（うしろに）"),
 (G, "This is their first time going away (　) any parents.", "without", ["with", "from", "for"], "This is their first time going away without any parents.", "親なしで出かけるのは、これがはじめてだ。", "without ＝ ～なしで"),
 (G, "It made the curry (　) more delicious.", "taste", ["tastes", "tasted", "to taste"], "It made the curry taste more delicious.", "それがカレーをもっとおいしい味にした。", "make ＋ もの ＋ 動きのもとの形"),
 (G, "Masa likes apples (　) than oranges.", "better", ["good", "best", "well"], "Masa likes apples better than oranges.", "マサはオレンジよりリンゴが好きだ。", "like A better than B ＝ BよりAが好き"),
 (G, "(　) is important.　「勉強すること」", "Studying", ["Study", "Studied", "Studies"], "Studying is important.", "勉強することは大切だ。", "～ing で「～すること」"),
 (G, "He always wears (　).　「何か黄色いもの」", "something yellow", ["yellow something", "some yellow thing is", "something is yellow"], "He always wears something yellow.", "彼はいつも何か黄色いものを身に着けている。", "something は、ようすの言葉がうしろ"),
 (G, "The song (　) by that group is popular.", "sung", ["sang", "sing", "singing"], "The song sung by that group is popular.", "あのグループによって歌われている曲は人気がある。", "sing – sang – sung。「歌われている」は過去分詞"),
]
