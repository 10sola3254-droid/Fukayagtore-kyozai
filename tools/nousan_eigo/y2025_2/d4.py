# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "下線部㋐の並べかえ（3番目と5番目）", "日本文「あなたは幼すぎて一人で暮らすなんてできない」"),
    (2, "（㋑）by のあとの動詞の形", "前置詞 by ＋ ～ing"),
    (3, "下線部㋒ that が指すこと", "直前の火のたのみ"),
    (4, "（㋓）風が～できなくなる", "たのんでいるのは<b>風</b>"),
    (5, "（㋔）料理人がしたこと", "前：王様に出せない／後ろ：風がつかまえた"),
    (6, "下線部㋕ a weather vane の説明", "最後の文 which way the wind is blowing"),
    (7, "本文と<b>合わない</b>英文", "家を出る前の母の言葉"),
])

W = words([
    ("chick", "チック", "ひよこ"), ("wing", "ウィング", "つばさ"), ("tail", "テイル", "尾"),
    ("make fun of ～", "メイク ファン", "～をからかう"), ("hate", "ヘイト", "ひどくいやがる"), ("advice", "アドヴァイス", "忠告"),
    ("be sure to ～", "シュア", "必ず～する"), ("branch", "ブランチ", "枝"), ("block", "ブロック", "ふさぐ"),
    ("burn", "バーン", "燃える"), ("stick", "スティック", "棒・小枝"), ("palace", "パレス", "宮殿"),
    ("cook", "クック", "料理人"), ("pot", "ポット", "なべ"), ("panic", "パニック", "あわてる"),
    ("serve", "サーヴ", "（料理を）出す"), ("ugly", "アグリィ", "みにくい"), ("weather vane", "ウェザァ ヴェイン", "風見鶏（風向計）"),
])

P = passage("本文（半分のひよこ メディオ・ポリート）",
 para("第1段落：家を出るメディオ") +
 sl("There was once a chick / that was born with only half a body.", "むかし、ひよこがいた / 体が半分しかない状態で生まれた。") +
 sl("He had one leg, one wing, one eye, / half a tail, and half a beak.", "彼には足1本、つばさ1枚、目1つ / 半分の尾、半分のくちばししかなかった。") +
 sl("He looked as if he had been cut in half.", "彼はまるで半分に切られたように見えた。") +
 sl("So, / his brothers called him Medio Pollito, / which means \"Half Chick\" in Spanish.", "だから / 兄弟は彼をメディオ・ポリートと呼んだ / スペイン語で「半分のひよこ」という意味だ。") +
 sl("His mother helped him a lot, / but his brothers made fun of him.", "母親は彼をたくさん助けたが / 兄弟は彼をからかった。") +
 sl("He could not run fast like his brothers / because he only had one foot.", "彼は兄弟のように速く走れなかった / 足が1本しかなかったので。") +
 sl("He hated being different.", "彼は自分がちがうことがいやだった。") +
 sl("He wanted to do all the things / his brothers could do.", "彼は何でもしたかった / 兄弟ができることは。") +
 sl("One day, / he said to his mother, / \"I'm going to live in the city.\"", "ある日 / 彼は母親に言った / 「都会に住むんだ」") +
 sl("She said, / \"[[1:<u>( are ／ live ／ to ／ too ／ you ／ young ) alone.</u>]]\"", "母は言った / 「あなたは幼すぎて一人で暮らすなんてできないわ」") +
 sl("But [[7:Medio would not listen to her advice]] / and decided to leave home.", "しかしメディオは母の忠告を聞こうとせず / 家を出ることにした。") +
 sl("\"I am going to visit the king, / and I will become rich,\" / he said.", "「王様をたずねて / お金持ちになるんだ」と / 彼は言った。") +
 sl("His mother said, / \"Be sure to be kind / to everyone you meet.\"", "母は言った / 「必ず親切にしなさい / 会う人みんなに」") +
 sl("But [[7:he left home without hearing her.]]", "しかし彼は母の言うことを聞かずに家を出た。") +
 para("第2段落：水のたのみ") +
 sl("He first came to a river / blocked by a large branch.", "彼はまず川に来た / 大きな枝でふさがれた。") +
 sl("\"Oh, Medio, / please help me / [[2:by ( ㋑ ) the branch,]] / or I won't be able to flow,\" / the water cried.", "「ああメディオ / 助けて / 枝を（㋑）ことで / さもないと流れられない」と / 水がさけんだ。") +
 sl("\"No!\" Medio said. / \"I am going to the King's Palace. / I don't have time for that.\"", "「いやだ！」とメディオは言った。 / 「王様の宮殿に行くんだ。 / そんな時間はない」") +
 para("第3段落：火のたのみ") +
 sl("Then he came to some burning grass.", "それから彼は燃えている草のところに来た。") +
 sl("[[3:\"Oh, Medio, / please put some sticks on me, / or I'll stop burning,\"]] / the fire cried.", "「ああメディオ / 私の上に小枝をのせて / さもないと燃えるのが止まってしまう」と / 火がさけんだ。") +
 sl("\"No!\" Medio said. / \"I am going to the King's Palace. / I don't have time for [[3:<u>that</u>]].\"", "「いやだ！」とメディオは言った。 / 「王様の宮殿に行くんだ。 / そんな時間はない」") +
 para("第4段落：風のたのみ") +
 sl("As he got closer to the city, / he came to a tree / making a strange sound.", "都会に近づくと / 彼は木のところに来た / 変な音を立てている。") +
 sl("[[4:It was the wind]] / asking him for help.", "それは風だった / 彼に助けを求めている。") +
 sl("\"Oh, Medio, / please climb up here / and get me out of these leaves, / [[4:or I won't be able to ( ㋓ ),\"]] / the wind cried.", "「ああメディオ / ここに登って / 葉っぱの中から出して / さもないと（㋓）できない」と / 風がさけんだ。") +
 sl("\"No!\" Medio said. / \"I am going to the King's Palace. / I don't have time for that.\"", "「いやだ！」とメディオは言った。 / 「王様の宮殿に行くんだ。 / そんな時間はない」") +
 para("第5〜7段落：宮殿でスープにされる") +
 sl("As he came to the King's Palace, / he saw a cook coming up to him.", "王様の宮殿に来ると / 料理人が近づいてくるのが見えた。") +
 sl("\"Hello, I am Medi...\" / But before he finished introducing himself, / the cook caught him / and put him into a pot of water.", "「こんにちは、ぼくはメディ…」 / しかし自己紹介を終える前に / 料理人は彼をつかまえ / なべの水に入れた。") +
 sl("He said to Medio, / [[7:\"The king wants to have chicken soup for dinner.\"]]", "彼はメディオに言った / 「王様は夕食にチキンスープを食べたいんだ」") +
 sl("[[7:Medio began to panic.]]", "メディオはパニックになった。") +
 sl("\"Oh, water, / please don't wet me like this,\" / he cried.", "「ああ水よ / こんなふうにぬらさないで」と / 彼はさけんだ。") +
 sl("But the water replied, / \"You didn't help me when I was in trouble, / so I won't help you.\"", "しかし水は答えた / 「私が困っていたとき助けてくれなかった / だから君を助けない」") +
 sl("Then the fire on the stove / began to heat the water.", "それからかまどの火が / 水を温めはじめた。") +
 sl("\"Oh, fire, / please don't burn me like this,\" / he cried.", "「ああ火よ / こんなふうに焼かないで」と / 彼はさけんだ。") +
 sl("But the fire replied, / \"You didn't help me when I was in trouble, / so I won't help you.\"", "しかし火は答えた / 「私が困っていたとき助けてくれなかった / だから君を助けない」") +
 para("第8段落：外に出されて") +
 sl("The pain was so bad / that Medio thought he would die.", "痛みがとてもひどかったので / メディオは死んでしまうと思った。") +
 sl("Just then, / the cook raised the lid of the pot / to check the taste of the soup.", "ちょうどそのとき / 料理人はなべのふたを上げた / スープの味を確かめるために。") +
 sl("When he saw the ugly chick, / he said, / [[5:\"I can't serve such an ugly chick to the king.\"]]", "みにくいひよこを見て / 彼は言った / 「こんなみにくいひよこを王様に出せない」") +
 sl("[[5:( ㋔ )]]", "（㋔）") +
 sl("[[5:The wind caught him]] / and took him so fast / that he could not breathe.", "風が彼をつかまえ / とても速く運んだので / 彼は息ができなかった。") +
 sl("\"Oh, wind, / please don't carry me like this,\" / he cried.", "「ああ風よ / こんなふうに運ばないで」と / 彼はさけんだ。") +
 sl("But the wind replied, / \"You didn't help me when I was in trouble, / so I won't help you.\"", "しかし風は答えた / 「私が困っていたとき助けてくれなかった / だから君を助けない」") +
 sl("[[7:The wind lifted Medio up in the air]] / [[7:and put him on the top of the church tower.]]", "風はメディオを空中に持ち上げ / 教会の塔のてっぺんに置いた。") +
 para("第9段落：風見鶏になったメディオ") +
 sl("If you look at the top of a church tower, / you will see [[6:<u>a weather vane</u>]] / in the shape of half a chicken.", "教会の塔のてっぺんを見ると / 風見鶏が見える / 半分のニワトリの形をした。") +
 sl("It is Medio Pollito, / the chick who would not help others.", "それはメディオ・ポリートだ / 人を助けようとしなかったひよこ。") +
 sl("Now, / [[6:he shows everyone / which way the wind is blowing.]]", "今では / 彼はみんなに示している / 風がどちらにふいているかを。") +
 note("〔注〕chick ニワトリの子ども／beak くちばし／as if ～ まるで～のように／flow 流れる／the lid of the pot なべのふた／breathe 呼吸する"))

q1 = qcard(1, "問1", "", "並べかえ too ～ to …（3番目と5番目）",
 prob("下線部㋐の（　）内の語を日本文に合うように並べかえるとき、3番目と5番目にくるもの。<br>「あなたは幼すぎて一人で暮らすなんてできないわ。」<br>" + en("( 1 are　2 live　3 to　4 too　5 you　6 young ) alone.") + ch("① 4－2", "② 4－3", "③ 6－3", "④ 6－4")) +
 askline("「<b>～すぎて…できない</b>」＝ too ～ to …。") +
 steps([("骨組み「あなたは幼い」", chunks([("You", "5 あなたは", 1), ("are", "1 です", 1), ("young", "6 幼い", 1)])),
        ("「幼すぎて一人で暮らせない」＝ <b>too</b> young <b>to</b> live alone", chunks([("too", "4 ～すぎる", 4), ("young", "6", 1), ("to", "3", 4), ("live", "2 暮らす", 2), ("alone", "一人で", 0)])),
        ("全部並べてから数える：You(1) are(2) {{too}}(3) young(4) {{to}}(5) live(6)", None)]) +
 ans("②　4－3", "You are too young to live alone.") +
 miss("too ～ to … は not がなくても「…<b>できない</b>」の意味になる。"))

q2 = qcard(2, "問2", "", "（㋑）by ＋ ～ing",
 prob("本文中の空欄（㋑）に入る最も適当なもの。" + ch("① move", "② moved", "③ moving", "④ to move")) +
 askline("by（～によって）のすぐ後ろに来る動詞の形。") +
 chunks([("please help me", "助けて", 0), ("by", "～することで", 3), ("moving", "動かす", 4), ("the branch", "枝を", 0)]) +
 bub("by ／ in ／ for ／ without などの<b>前置詞</b>の後ろに動詞を置くときは <b>～ing</b> の形。") +
 ans("③　moving") +
 ox([("①", "move（原形）", "×", "形が合わない", "前置詞の後ろに原形は置けない"), ("②", "moved（過去形）", "×", "形が合わない", ""),
     ("③", "moving（～ing）", "○", "○", "by ＋ ～ing ＝ ～することによって"), ("④", "to move", "×", "形が合わない", "by to ～ とは言わない")], head=("", "選択肢", "", "理由")) +
 miss("本文の最後の段落 without hearing her も同じ形（前置詞 ＋ ～ing）。"))

q3 = qcard(3, "問3", "", "that が指すこと",
 prob("下線部㋒が指す内容。<br>① 燃えている草に水をかけて火を消すこと。　② 燃えている草を棒でたたいて火を消すこと。<br>③ 燃えている草で棒の先端に火をつけること。　④ 燃えている草に小枝を入れて火を絶やさないこと。") +
 askline("「<b>そんなこと</b>をする時間はない」の「そんなこと」＝ 直前に<b>火</b>がたのんだこと。") +
 link(3, [("that", "そんなこと", "please put some sticks on me, or I'll stop burning", "私の上に小枝をのせて、さもないと燃えるのが止まってしまう")]) +
 bub("火は「消して」ではなく「<b>燃え続けたい</b>」。小枝（sticks）をのせてほしいとたのんでいる。") +
 ans("④") +
 ox([("①", "水をかけて火を消す", "×", "逆", "火は消えたくない（stop burning がこわい）"), ("②", "棒でたたいて火を消す", "×", "逆", "火は消えたくない"),
     ("③", "棒の先に火をつける", "×", "本文にない", ""), ("④", "小枝を入れて火を絶やさない", "○", "○", "put some sticks on me, or I'll stop burning")]) +
 miss("命令文, or ～ ＝「…しなさい、さもないと～」。or のあとは「困ること」。"))

q4 = qcard(4, "問4", "", "（㋓）風ができなくなること",
 prob("本文中の空欄（㋓）に入る最も適当なもの。" + ch("① blow", "② run", "③ swim", "④ walk")) +
 askline("葉っぱにつかまっている<b>風</b>が「～できなくなる」と言っている。") +
 link(4, [("or I won't be able to ( ㋓ )", "さもないと（㋓）できない", "It was the wind asking him for help.", "それは助けを求める風だった")]) +
 bub("風がすることは「<b>ふく</b>」＝ blow。水は flow（流れる）、火は burn（燃える）と同じ形でそろっている。") +
 ans("①　blow") +
 ox([("①", "blow ふく", "○", "○", "風がすること"), ("②", "run 走る", "×", "話に合わない", "風は走らない"),
     ("③", "swim 泳ぐ", "×", "話に合わない", ""), ("④", "walk 歩く", "×", "話に合わない", "")], head=("", "選択肢の意味", "", "理由")) +
 miss("水 → flow、火 → burn、風 → blow。たのむ相手ごとに「できなくなること」がそろっている。"))

q5 = qcard(5, "問5", "", "（㋔）料理人がしたこと",
 prob("本文中の空欄（㋔）に入る最も適当なもの。" + chl("① The cook hurried to the king and told him not to eat Medio.", "② The cook put Medio into the garbage and shut the lid.", "③ The cook put Medio on the board and cut him into small pieces.", "④ The cook threw Medio outside.")) +
 askline("（㋔）の<b>前</b>と<b>後ろ</b>をつなぐ。前：王様に出せない。後ろ：<b>風が</b>彼をつかまえた。") +
 link(5, [("( ㋔ )", "料理人がしたこと", "I can't serve such an ugly chick to the king. ／ The wind caught him", "こんなみにくいひよこは王様に出せない／風が彼をつかまえた", "→", "空所", "前と後ろ")]) +
 bub("風につかまるには<b>外</b>にいなければならない → 料理人はメディオを<b>外に投げた</b>。") +
 ans("④") +
 ox([("①", "王様のところへ急ぎ、食べないでと言った", "×", "本文にない", "風につかまる話につながらない"), ("②", "ごみ箱に入れてふたをした", "×", "話に合わない", "ふたをしたら風につかまらない"),
     ("③", "まな板にのせて細かく切った", "×", "話に合わない", "その後も話し続けている"), ("④", "メディオを外に投げた", "○", "○", "次の文 The wind caught him")]) +
 miss("空所に文を入れる問題は、<b>後ろの文</b>とつながるかを必ず確かめる。"))

q6 = qcard(6, "問6", "", "a weather vane とは",
 prob("下線部㋕ a weather vane の説明。" + ch("① 温度を示すもの", "② 風向を示すもの", "③ 雨量を示すもの", "④ 湿度を示すもの")) +
 askline("知らない語の意味を、<b>本文の説明</b>から決める。") +
 link(6, [("a weather vane", "（知らない語）", "he shows everyone which way the wind is blowing", "彼はみんなに、風がどちらにふいているかを示している")]) +
 bub("which way the wind is blowing ＝「風が<b>どちらに</b>ふいているか」＝ 風の向き。") +
 ans("②　風向を示すもの") +
 ox([("①", "温度", "×", "本文にない", ""), ("②", "風向（風の向き）", "○", "○", "which way the wind is blowing"),
     ("③", "雨量", "×", "本文にない", ""), ("④", "湿度", "×", "本文にない", "")], head=("", "選択肢", "", "理由")) +
 miss("知らない語は、あとの文に説明があることが多い。ここでは同じ段落の最後の文。"))

q7 = qcard(7, "問7", "", "本文と合わない英文",
 prob("本文中の内容と<u>一致しないもの</u>。" + chl("① Medio listened carefully to his mother's advice before he left for the King's Palace.", "② Medio was very surprised to hear that he would be eaten by the king.",
      "③ Medio felt scared when the water, fire, and wind didn't help him.", "④ Medio was carried to the top of the church tower by the wind.")) +
 askline("4つのうち<b>本文と合わない</b>ものを1つ選ぶ（合うものを3つ消す）。") +
 link(7, [("listened carefully to his mother's advice", "母の忠告を注意深く聞いた", "would not listen to her advice ／ left home without hearing her", "忠告を聞こうとしなかった／聞かずに家を出た", "⇔")], cap="問題の言葉 と 本文の言葉 をくらべる") +
 ans("①") +
 ox([("①", "宮殿に行く前、母の忠告をよく聞いた", "○", "本文と逆", "would not listen to her advice"),
     ("②", "王様に食べられると聞いて、とてもおどろいた", "×", "本文と同じ", "chicken soup for dinner → began to panic"),
     ("③", "水・火・風が助けてくれず、こわくなった", "×", "本文と同じ", "please don't wet ／ burn ／ carry me like this"),
     ("④", "風によって教会の塔のてっぺんに運ばれた", "×", "本文と同じ", "The wind lifted Medio … on the top of the church tower")], head=("", "選択肢の意味", "答え", "本文と合う？ ／ 本文のどこ")) +
 miss("「一致しないもの」を選ぶ問題。②の surprised は本文の panic（あわてた）の言いかえ。"))

D4 = dict(n=4, title="長文読解（物語：半分のひよこ）", pt="", head=ASK + W + INTROL + P, qs=[q1, q2, q3, q4, q5, q6, q7])
