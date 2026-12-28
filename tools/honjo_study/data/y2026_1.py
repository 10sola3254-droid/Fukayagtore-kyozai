# -*- coding: utf-8 -*-
"""DS＝書く問題のまちがいの選択肢、OS＝並べかえの英文（スラッシュ訳）、W＝大問3〜5で覚える単語、CHK＝覚えるチェッカー（熟語・連語・文法）"""
J, G = "熟語・連語", "文法"
DS = {(1, 3): ["across", "on", "after"], (3, 1): ["write", "eat", "buy"], (3, 2): ["teach", "teaching", "taught"], (3, 3): ["birth", "born", "age"], (3, 4): ["two", "four", "third"]}
OS = {(1, 7): ("I have never seen / such beautiful flowers.", "私は一度も見たことがない / こんなに美しい花を。"),
      (4, 1): ("Tell me / who took / these pictures.", "私に教えて / だれがとったのか / これらの写真を。"), (4, 2): ("You may use / this room.", "あなたたちは使ってもいい / この部屋を。"),
      (4, 3): ("What a beautiful mountain / this is!", "なんて美しい山なんだろう / これは。"), (4, 4): ("The book / I bought last month / is very funny.", "本は / 私が先月買った / とても面白い。")}
W = {3: [("nothing to ～", "～するものが何もない"), ("birthday", "誕生日"), ("German", "ドイツ語"), ("French", "フランス語"), ("language", "言語")], 4: [("tell", "教える・話す"), ("may", "～してもよい"), ("funny", "おもしろい")],
     5: [("terrible", "ひどい"), ("hand in ～", "～を提出する"), ("essay", "作文"), ("get angry", "おこる"), ("panic", "あわてる"), ("print out ～", "～を印刷する"), ("lend", "貸す"), ("coin", "硬貨"), ("thirsty", "のどがかわいた")]}
CHK = [
 (J, "thanks to ～ の意味は？", "～のおかげで", ["～にもかかわらず", "～の前に", "～の代わりに"], "Thanks to this situation, we decided to visit Kamakura.", "この状況のおかげで、鎌倉を訪れることに決めた。", "Thank you の「感謝」と同じなかま"),
 (J, "look forward to ～ing の意味は？", "～するのを楽しみに待つ", ["～するのをわすれる", "～するのをやめる", "～するのをこわがる"], "I'm looking forward to seeing you.", "あなたに会うのを楽しみにしている。", "to のあとが ～ing になる"),
 (J, "get off ～ の意味は？", "（電車・バスを）降りる", ["（電車・バスに）乗る", "起きる", "着く"], "We got off the train.", "私たちは電車を降りた。", "反対は get on（乗る）"),
 (J, "depend on ～ の意味は？", "～しだいだ・～による", ["～に似ている", "～をあやまる", "～を見つめる"], "It depends on what language you are using.", "それは、どの言語を使っているかによる。", ""),
 (J, "shake hands の意味は？", "あくしゅする", ["手をふる", "手をあらう", "手をつなぐ"], "They shook hands.", "彼らはあくしゅした。", "shake（ふる）の過去の形は shook"),
 (J, "That's too bad. の意味は？", "それは気の毒に", ["それはとてもいいね", "それはまちがいだ", "それは高すぎる"], "That's too bad. What's wrong?", "それは気の毒に。どうしたの？", "相手のよくない話を聞いたとき"),
 (J, "It can't be helped. の意味は？", "しかたがない", ["助けてください", "手伝えない", "心配ない"], "It can't be helped. I'll lend you ¥20 now.", "しかたがないね。今、20円貸すよ。", "決まった言い方"),
 (J, "not only A but also B の意味は？", "AだけでなくBも", ["AではなくB", "AもBも～ない", "AかBのどちらか"], "a symbol of freedom not only in America but also globally", "アメリカだけでなく世界中でも、自由のシンボル", ""),
 (G, "(　) I became a high school student this year, I'm busy.　「今年、高校生になった<b>ので</b>」", "Since", ["But", "Unless", "Until"], "Since I became a high school student this year, I'm busy.", "今年、高校生になったので、いそがしい。", "since には「～から」と「～なので」がある"),
 (G, "I have never (　) such beautiful flowers.", "seen", ["see", "saw", "seeing"], "I have never seen such beautiful flowers.", "こんなに美しい花は見たことがない。", "have never ＋ 過去分詞 ＝ 一度も～したことがない"),
 (G, "The woman had nothing (　).　「読むものが何もない」", "to read", ["reading", "read", "reads"], "The woman had nothing to read.", "その女性には読むものが何もなかった。", "to ＋ 動き が、うしろから nothing を説明する"),
 (G, "Tell me who (　) these pictures.　「だれがとったのか」", "took", ["did take", "taking", "to take"], "Tell me who took these pictures.", "だれがこれらの写真をとったのか教えて。", "文の中の疑問文は「だれが ＋ 動き」の順"),
 (G, "(　) a beautiful mountain this is!　「なんて美しい山」", "What", ["How", "Which", "Very"], "What a beautiful mountain this is!", "これはなんて美しい山なんでしょう。", "うしろに「もの」があれば What、ようすだけなら How"),
 (G, "The book I bought last month (　) very funny.", "is", ["it is", "are", "be"], "The book I bought last month is very funny.", "私が先月買った本はとても面白い。", "I bought last month は The book の説明"),
]
EX = {'last': ('It only lasts for four to five weeks.', '梅雨は4〜5週間しか続かない。')}
