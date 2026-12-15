# -*- coding: utf-8 -*-
from core import *

ASK3 = asklist([
    (1, "〔 afraid / didn't even / swimming / look / into / of / it 〕の並べかえ", "look ＋ 形容詞（～に見える）、afraid of ～ing"),
    (2, "空欄 ①〜③ に入る文（ア〜カ）", "前後の文の話題（2つ目の関係・相利共生の意味・ハゼとエビの長所短所）"),
    (3, "空欄 A・B に入る動詞を選び、形をかえる", "an animal（　）to eat ＝ 食べようとしている、the house（　）by ～ ＝ ～によって作られた"),
    (4, "I learned this の this がさすもの（日本語）", "前の文 But some different kinds of animals …"),
    (5, "ホンソメワケベラにとって大きな魚との関係がよい理由（英語）", "This relationship is also good for the cleaner fish. のあと"),
    (6, "まとめ文の（1）〜（3）に2語ずつ", "安全だった／速く泳ぐ魚／～を見つけるために"),
])

W3 = words([
    ("aquarium", "アクウェアリアム", "水族館"), ("colorful", "カラフル", "色彩豊かな"), ("tank", "タンク", "水槽"),
    ("be worried about ～", "ワリィド", "～を心配する"), ("care about ～", "ケア", "～を気にする"), ("be afraid of ～", "アフレイド", "～をこわがる"),
    ("staff member", "スタッフ", "従業員"), ("safe", "セイフ", "安全な"), ("parasite", "パラサイト", "寄生虫"),
    ("diseased", "ディズィーズド", "病気の"), ("healthy", "ヘルスィ", "健康な"), ("relationship", "リレイションシップ", "関係"),
    ("shrimp", "シュリンプ", "エビ"), ("goby", "ゴウビィ", "ハゼ（魚）"), ("dig", "ディッグ", "掘る"),
    ("mutualism", "ミューチュアリズム", "相利共生"), ("benefit", "ベネフィット", "利益を得る"), ("on the other hand", "アザァ ハンド", "これに対して"),
    ("repair", "リペア", "修理する"), ("sign", "サイン", "合図"), ("hide", "ハイド", "隠す"),
    ("diversity", "ダイヴァースィティ", "多様性"),
])

P3 = passage("本文（Tomoko の英文）",
 para("第1段落：水族館が好き") +
 sl("I like visiting aquariums.", "私は水族館に行くのが好きです。") +
 sl("I have visited a lot of aquariums / and seen many different sea animals.", "たくさんの水族館を訪れて、 / いろいろな海の動物を見てきました。") +
 sl("There are always a lot of colorful fish / in the fish tanks.", "いつも色とりどりの魚がたくさんいます / 水槽の中に。") +
 sl("I am always happy / when I see them in aquariums.", "私はいつも幸せです / 水族館で魚を見ると。") +
 para("第2段落：大きな魚と小さな魚") +
 sl("Last summer, / I went to an aquarium with my family.", "去年の夏、 / 家族と水族館に行きました。") +
 sl("I had a great time / and watched the fish as I always do.", "とても楽しくすごし、 / いつものように魚を見ました。") +
 sl("I found two interesting fish / in the corner of a large fish tank.", "おもしろい魚を2匹見つけました / 大きな水槽のすみで。") +
 sl("One was gray / and about as large as my tennis racket. / It opened its large mouth.", "1匹は灰色で / 私のテニスラケットくらいの大きさでした。 / 大きな口を開けていました。") +
 sl("The other was blue / and had a black line running along its side. / It was about ten centimeters long.", "もう1匹は青くて / 横に黒い線が走っていました。 / 長さは約10センチでした。") +
 sl("It was swimming around the head of the large fish.", "それは大きな魚の頭のまわりを泳いでいました。") +
 sl("[[6:I was worried about the small fish.]] / [[6:It would be easy for the large fish / to eat the small fish.]]", "私は小さな魚が心配でした。 / 大きな魚にとって簡単でしょう / 小さな魚を食べるのは。") +
 sl("But I didn't think / the small fish cared about this.", "でも私は思いませんでした / 小さな魚がこのことを気にしているとは。") +
 sl("[[1:Actually,〔 afraid ／ didn't even ／ swimming ／ look ／ into ／ of ／ it 〕the large fish's mouth.]]", "実際、（それは大きな魚の口に泳いで入ることをこわがっているようにさえ見えませんでした）。") +
 sl("Soon after it swam in, / it quickly swam out.", "泳いで入ってすぐ、 / すばやく泳いで出てきました。") +
 sl("I was surprised to see this.", "私はこれを見ておどろきました。") +
 sl("I found a staff member at the aquarium, / and asked her a question.", "水族館の係の人を見つけて、 / 質問しました。") +
 sl("I said, / \"Is it safe for the small fish / to swim around the large fish? / The large fish may eat the small fish.\"", "私は言いました、 / 「小さな魚にとって安全ですか / 大きな魚のまわりを泳ぐのは。 / 大きな魚が小さな魚を食べるかもしれません」。") +
 sl("[[6:She said, \"Don't worry.]] / The small fish is a bluestreak cleaner wrasse.", "係の人は言いました、「心配いりません。 / 小さな魚はホンソメワケベラです。") +
 sl("It eats parasites and diseased parts on other fish, / so it is called a cleaner fish.", "ほかの魚の寄生虫や病気の部分を食べるので、 / そうじ魚とよばれています。") +
 sl("[[6:This small cleaner fish keeps the large fish healthy.]] / [[6:The large fish knows this, / so it will not eat the cleaner fish.\"]]", "この小さなそうじ魚は大きな魚を健康に保ちます。 / 大きな魚はこれを知っているので、 / そうじ魚を食べないのです」。") +
 sl("I said, / \"I've never heard about cleaner fish. / This is a very interesting relationship. / Thank you very much.\"", "私は言いました、 / 「そうじ魚のことは聞いたことがありませんでした。 / とてもおもしろい関係ですね。 / ありがとうございました」。") +
 para("第3段落：ハゼとエビ") +
 sl("[[2:【 ① 】]] / [[2:There was a yellow fish in another fish tank.]]", "【①】 / 別の水槽に黄色い魚がいました。") +
 sl("It came out of a hole in the ground, / and then a shrimp followed it.", "それは地面の穴から出てきて、 / それからエビがあとについてきました。") +
 sl("I read the explanation on the wall by the tank.", "私は水槽のそばのかべの説明を読みました。") +
 sl("I learned that the fish was a kind of goby.", "その魚はハゼの一種だとわかりました。") +
 sl("The shrimp was digging a hole / and the goby just stayed near the shrimp.", "エビは穴を掘っていて、 / ハゼはエビの近くにただいました。") +
 sl("It was very interesting to see them together.", "いっしょにいるのを見るのはとてもおもしろかったです。") +
 sl("Then, both of them got in the hole again.", "それから、どちらも穴にまた入りました。") +
 sl("I thought they were good friends. / Why did they stay together?", "仲よしなんだと思いました。 / どうしていっしょにいたのでしょう。") +
 sl("I wanted to learn more about these relationships, / so I used the Internet to learn about them.", "こうした関係についてもっと知りたかったので、 / インターネットで調べました。") +
 para("第4段落：相利共生（ホンソメワケベラと大きな魚）") +
 sl("[[2:I learned that such relationships are called mutualisms.]] / [[2:【 ② 】]]", "こうした関係は相利共生とよばれることを知りました。 / 【②】") +
 sl("[[2:This means / that each side benefits from the relationship / in some way.]]", "これは意味します / それぞれがその関係から利益を得ることを / 何らかの点で。") +
 sl("In the relationship / between the bluestreak cleaner wrasse and the large fish, / the large fish is cleaned by the cleaner fish.", "関係では / ホンソメワケベラと大きな魚の、 / 大きな魚はそうじ魚にそうじしてもらいます。") +
 sl("This is good for the large fish.", "これは大きな魚にとってよいことです。") +
 sl("[[5:This relationship is also good for the cleaner fish.]]", "この関係はそうじ魚にとってもよいのです。") +
 sl("[[5:The large fish goes to the cleaner fish for help, / so {{the cleaner fish can get food easily}} / {{just by swimming around the large fish}}.]]", "大きな魚は助けを求めてそうじ魚のところへ行くので、 / そうじ魚は簡単にえさを手に入れられます / 大きな魚のまわりを泳ぐだけで。") +
 sl("Both benefit from each other.", "どちらもおたがいから利益を得ています。") +
 para("第5段落：ハゼとエビの関係") +
 sl("Then, / what about the relationship between the goby and the shrimp?", "では、 / ハゼとエビの関係はどうでしょう。") +
 sl("Both of them live in a hole together / at the bottom of the sea. / The hole is their house.", "どちらも穴の中にいっしょに住んでいます / 海の底の。 / 穴は彼らの家です。") +
 sl("[[2:The shrimp is very good at digging holes, / but doesn't have good eyes / and cannot swim well.]]", "エビは穴を掘るのがとても得意ですが、 / 目がよくなく / うまく泳げません。") +
 sl("[[2:On the other hand, / the goby can see well.]] / [[6:It can {{swim fast}}, / but it cannot swim very far.]] / [[2:【 ③ 】]]", "これに対して、 / ハゼはよく見えます。 / 速く泳げますが、 / あまり遠くまでは泳げません。 / 【③】") +
 sl("The shrimp sometimes needs to repair their house.", "エビはときどき家を修理する必要があります。") +
 sl("When the shrimp comes out, / the goby comes out, too.", "エビが出てくると、 / ハゼも出てきます。") +
 sl("The shrimp always stays near the goby, / and keeps touching the goby's body / to get a sign from the goby.", "エビはいつもハゼの近くにいて、 / ハゼの体にさわり続けます / ハゼから合図を受けとるために。") +
 sl("[[6:The goby looks around carefully.]]", "ハゼは注意深くまわりを見ます。") +
 sl("[[6:As soon as the goby finds a dangerous animal, / it gives a sign to the shrimp.]]", "ハゼは危険な動物を見つけるとすぐに、 / エビに合図を送ります。") +
 sl("[[3:When the shrimp gets this sign, / it also knows / that an animal【 A 】to eat them / is coming.]]", "エビはこの合図を受けとると、 / エビもわかります / 自分たちを【A】動物が / 来ていることが。") +
 sl("Both of them quickly get inside their house.", "どちらもすばやく家の中に入ります。") +
 sl("The shrimp can stay safe with the goby's help, / [[3:and the goby can hide itself / in the house【 B 】by the shrimp.]]", "エビはハゼの助けで安全でいられ、 / ハゼは身を隠せます / エビに【B】家の中に。") +
 para("第6段落：まとめ") +
 sl("In the natural world, / some animals eat / and some are eaten.", "自然の世界では、 / 食べる動物もいれば / 食べられる動物もいます。") +
 sl("I didn't think of other relationships among sea animals.", "海の動物のあいだのほかの関係は考えたことがありませんでした。") +
 sl("[[4:But {{some different kinds of animals live together}} / {{by helping each other}}.]]", "でも、いくつかのちがう種類の動物は、いっしょに生きています / おたがいに助け合って。") +
 sl("[[4:I learned this]] / after watching the sea animals at the aquarium.", "私はこれを知りました / 水族館で海の動物を見たあとに。") +
 sl("I want to learn even more about sea animals. / I am looking forward to learning about diversity in the sea.", "海の動物についてもっと知りたいです。 / 海の多様性について学ぶのを楽しみにしています。") +
 '<div class="note2">〔注〕aquarium 水族館／tank 水槽／bluestreak cleaner wrasse ホンソメワケベラ／parasite 寄生虫／relationship 関係／shrimp エビ／goby ハゼ／mutualism 相利共生／benefit 利益を得る／on the other hand これに対して／repair ～を修理する／hide ～を隠す／diversity 多様性</div>')

q1 = qcard(3, "問1", "3点", "語句を並べかえる",
 prob("〔 afraid / didn't even / swimming / look / into / of / it 〕内のすべての語句を、本文の流れに合うように、正しい順序に並べかえて書きなさい。<br><span class='en'>Actually,〔　　　　　　〕the large fish's mouth.</span>") +
 askline("前の文「小さな魚は気にしていないと思った」→「実際、大きな魚の口に<b>泳いで入るのをこわがっているようにさえ見えなかった</b>」。") +
 steps([("主語は it（小さな魚）。否定は <b>didn't even ＋ 動詞の原形</b>（～さえしなかった）→ it didn't even look。", chunks([("it didn't even look", "① ～にさえ見えなかった", 1), ("afraid of", "② ～をこわがって", 2), ("swimming into", "③ 泳いで入ること", 3)])),
        "<b>look ＋ 形容詞</b>＝「～に見える」→ look afraid。<b>be afraid of ～</b> の of のあとは名詞か <b>～ing</b> → of swimming。",
        "swimming <b>into</b> the large fish's mouth＝大きな魚の口の中へ泳いで入る。"]) +
 grp(ans("it didn't even look afraid of swimming into"),
     touan("この形で書けば3点", "Actually,〔 <span class='fill'>it didn't even look afraid of swimming into</span> 〕the large fish's mouth.")) +
 miss("× it didn't even look swimming into … afraid of（afraid of のあとに swimming）　× look of afraid（look のあとは形容詞 afraid）"))

q2 = qcard(3, "問2", "各3点", "空欄 ①〜③ に入る文を選ぶ",
 prob("空欄 ①～③ にあてはまる最も適切な文を、次のア～カの中から一つずつ選びなさい。なお、同じ記号を2度以上使うことはありません。<br>"
      "<span class='en'>ア After watching them, I found another interesting relationship between two sea animals at the aquarium.<br>イ In this relationship, one gets something from the other, but the other gets nothing.<br>"
      "ウ Each of them has both good points and bad points, so they support each other to stay safe.<br>エ Later, another relationship between two fish was found, and this surprised a lot of scientists.<br>"
      "オ In these relationships, one animal always has to follow the stronger one to live in peace.<br>カ In relationships like these, two or more different kinds of animals may give food, safe places, or care to each other.</span>") +
 askline("それぞれの空欄の<b>前と後ろ</b>の話題をつかむ。") +
 link(2, [("① 前：大きな魚とそうじ魚の話", "後ろ：別の水槽に黄色い魚がいた", "ア After watching them, I found another interesting relationship …", "それらを見たあと、別のおもしろい関係を見つけた", "→", "①", "選択肢"),
          ("② 前：相利共生とよばれる", "後ろ：This means each side benefits", "カ In relationships like these, … give food, safe places, or care to each other.", "えさ・安全な場所・世話をあたえ合う", "→", "②", "選択肢"),
          ("③ 前：エビは目が悪い／ハゼは目がよいが遠くまで泳げない", "後ろ：合図で助け合う", "ウ Each of them has both good points and bad points, so they support each other …", "長所と短所があるので支え合う", "→", "③", "選択肢")]) +
 bub("① <b>another</b>（もう1つの）関係 → 次の段落でハゼとエビの話が始まる。② 相利共生の説明 → <b>each other</b>（おたがいに）。③ 長所（得意）と短所（苦手）が並んだあと → だから<b>支え合う</b>。") +
 ans("① ア　② カ　③ ウ") +
 ox([("イ", "片方だけが得をする関係", "×", "逆", "相利共生は「どちらも」利益を得る"),
     ("エ", "あとで別の関係が見つかり科学者がおどろいた", "×", "話", "科学者の話は出ない"),
     ("オ", "強いほうにいつも従う", "×", "話", "助け合う関係で、強い・弱いの話ではない")]) +
 miss("③の前は <b>good at</b>／<b>doesn't have good eyes</b>／<b>can see well</b>／<b>cannot swim very far</b>…と、得意と苦手が並んでいる。それをまとめるのがウ。"))

q3 = qcard(3, "問3", "各3点", "空欄 A・B に動詞を選び、形をかえて書く",
 prob("空欄 A、B にあてはまる最も適切なものを、次の中から一つずつ選び、それぞれ正しい形にかえて書きなさい。<br><span class='en'>forget　grow　hold　make　sound　stop　send　try</span>") +
 askline("A：an animal【A】to eat them（自分たちを<b>食べようとしている</b>動物）　B：the house【B】by the shrimp（エビに<b>よって作られた</b>家）") +
 steps([("A：名詞 an animal を<b>うしろから説明</b>。「～している…」は <b>～ing</b>。try to ～＝～しようとする → <b>trying</b>（to eat them に続く）。", chunks([("an animal", "動物", 1), ("trying to eat them", "自分たちを食べようとしている", 2)])),
        ("B：名詞 the house をうしろから説明。「～された…」は<b>過去分詞</b>。by the shrimp（エビによって）→ make の過去分詞 <b>made</b>。", chunks([("the house", "家", 1), ("made by the shrimp", "エビによって作られた", 2)]))]) +
 grp(ans("A trying　B made"), touan("この形で書けば各3点", "an animal <span class='fill'>trying</span> to eat them ／ the house <span class='fill'>made</span> by the shrimp")) +
 gen([("A try ／ tried", "trying", "名詞を説明する「～している」は ～ing"), ("B make ／ making", "made", "by ～（～によって）がある → 過去分詞"),
      ("B dug", "made", "dig は選択肢にない。エビは穴を掘る＝家を作る")]))

q4 = qcard(3, "問4", "3点", "this がさす内容を日本語で書く",
 prob("下線部 <span class='en'>I learned this</span> の this は何をさしていますか。日本語で書きなさい。") +
 askline("this（これ）は、ふつう<b>すぐ前の文</b>の内容をさす。") +
 link(4, [("I learned this", "これを知った", "But some different kinds of animals live together by helping each other.", "でもいくつかのちがう種類の動物は、おたがいに助け合っていっしょに生きている", "←前の文", "下線部", "本文")]) +
 steps([("some different kinds of animals＝いくつかのちがう種類の動物、live together＝いっしょに生きる、by helping each other＝おたがいに助け合うことによって。", ""),
        ("文の終わりを「～こと。」にする。", "")]) +
 grp(ans("いくつかの異なる種類の動物が、おたがいに助け合って一緒に生きていること。"),
     touan("この形で書けば3点", "<span class='fill'>いくつかの異なる種類の動物は、おたがいに助け合うことによって、一緒に生きているということ。</span>")) +
 gen([("食べる動物と食べられる動物がいること。", "助け合って一緒に生きている", "But（でも）のあとの文をさす"), ("ハゼとエビが仲がよいこと。", "異なる種類の動物（一般）", "1つの例ではなく、まとめの文")]))

q5 = qcard(3, "問5", "4点", "英語の質問に英語で答える",
 prob("本文の内容に関する次の質問に、英語で答えなさい。<br><span class='en'>Why is the relationship with the large fish good for the bluestreak cleaner wrasse?</span>") +
 askline("大きな魚との関係が、<b>ホンソメワケベラ（そうじ魚）にとって</b>よいのはなぜか。") +
 link(5, [("good for the bluestreak cleaner wrasse", "ホンソメワケベラにとってよい", "This relationship is also good for the cleaner fish.", "この関係はそうじ魚にとってもよい", "＝", "質問", "本文"),
          ("Why?", "", "so the cleaner fish can get food easily just by swimming around the large fish", "大きな魚のまわりを泳ぐだけで簡単にえさが得られる", "→", "質問", "本文")]) +
 bub("Why の質問には <b>Because ～.</b> で答える。the cleaner fish は <b>it</b> にかえる。") +
 grp(ans("Because it can get food easily just by swimming around the large fish."),
     touan("この形で書けば4点", "<span class='fill'>Because it can get food easily just by swimming around the large fish.</span>")) +
 gen([("Because the large fish is cleaned.", "it can get food easily", "それは大きな魚にとってよいこと"), ("Because it eats parasites.", "get food easily", "「簡単に」えさが得られる点まで書く"),
      ("it can gets", "can get", "can のあとは原形")]))

q6 = qcard(3, "問6", "各3点", "まとめの文の（1）〜（3）に2語ずつ書く",
 prob("次の英文は、本文の内容をまとめたものです。次の（1）～（3）に適切な英語を、それぞれ2語で書きなさい。<br><span class='en'>When Tomoko visited the aquarium, she found two interesting relationships between different kinds of animals. One was the relationship between a small fish and a large fish. "
      "It would be dangerous for the small fish to swim near the large fish, but the small fish（ 1 ）because the large fish knew the small fish would help it. The other was the relationship between a goby and a shrimp. "
      "The goby has good eyes. It is a（ 2 ）but isn't able to swim far. It looks around carefully（ 3 ）any dangerous animals. The shrimp doesn't see or swim well, but it is good at digging holes. The two animals help each other. These relationships are called mutualisms.</span>") +
 askline("まとめ文は本文の<b>言いかえ</b>。品詞（どんな形が入るか）を先に考える。") +
 link(6, [("(1) dangerous …, but the small fish（ 1 ）", "危険だが、小さな魚は（1）", "Don't worry. … it will not eat the cleaner fish.", "心配いらない。食べない", "→", "まとめ", "本文"),
          ("(2) It is a（ 2 ）but isn't able to swim far", "ハゼは（2）だが遠くまで泳げない", "It can swim fast, but it cannot swim very far.", "速く泳げるが遠くまでは泳げない", "＝", "まとめ", "本文"),
          ("(3) looks around carefully（ 3 ）any dangerous animals", "危険な動物を（3）注意深く見る", "As soon as the goby finds a dangerous animal …", "危険な動物を見つけるとすぐ", "→", "まとめ", "本文")]) +
 steps([("(1) dangerous（危険）の反対 → <b>was safe</b>（安全だった）。過去の話なので was。", ""),
        ("(2) a のあとは名詞。can swim fast（速く泳げる）を名詞で → a <b>fast swimmer</b>（速く泳ぐもの）。", ""),
        ("(3) 「～を見つけるために」→ 目的の <b>to find</b>（to ＋ 動詞の原形）。", "")]) +
 grp(ans("(1) was safe　(2) fast swimmer　(3) to find"),
     touan("この形で書けば各3点", "the small fish（ <span class='fill'>was safe</span> ）／ It is a（ <span class='fill'>fast swimmer</span> ）／ carefully（ <span class='fill'>to find</span> ）any dangerous animals")) +
 gen([("(1) is safe", "was safe", "まとめ文は過去（knew）"), ("(2) swim fast", "fast swimmer", "a のあとは名詞"), ("(3) find", "to find", "2語。目的は to ～")]))

D3 = dict(n=3, title="Tomoko の英文（海の動物の相利共生）", pt="34点", head=ASK3 + W3 + P3, qs=[q1, q2, q3, q4, q5, q6])
