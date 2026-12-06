# -*- coding: utf-8 -*-
from core import *

ASK1 = asklist([
    (1, "会話を聞いて、質問に合う絵を選ぶ（各2点）", "質問の疑問詞（What／Where／Which）と、答えになる名詞", "No.1〜3"),
    (4, "場面を聞いて、その人が言うせりふを選ぶ（各2点）", "最後の文（But …／decides to …）", "No.4・5"),
    (6, "Jenny のスピーチを聞いて、質問3つに答える（各3点）", "朝／午後、tired の理由、最後の you should ～", "No.6"),
    (7, "Taro と Emily の会話を聞いて、英語で答える（各3点）", "答えの文の（　）の前後の語で、入る形が決まる", "No.7"),
])

W1 = words([
    ("free time", "フリー タイム", "ひまな時間"), ("bookstore", "ブックストア", "本屋"), ("look for ～", "ルック フォー", "～をさがす"),
    ("especially", "イスペシャリィ", "特に"), ("recommend", "レコメンド", "すすめる"), ("ask 人 to ～", "アスク", "人に～するよう頼む"),
    ("decide to ～", "ディサイド", "～しようと決める"), ("airport", "エアポート", "空港"), ("popular", "パピュラァ", "人気のある"),
    ("temple", "テンプル", "寺"), ("tea ceremony", "ティー セレモウニィ", "茶道"), ("get tired", "ゲット タイアド", "つかれる"),
    ("bitter", "ビタァ", "苦い"), ("should ～", "シュッド", "～するべきだ"), ("grandparents", "グランドペアレンツ", "祖父母"),
    ("grow", "グロウ", "育てる"), ("famous", "フェイマス", "有名な"), ("by ～ing", "バイ", "～することによって"),
])

HOW1 = ('<div class="lead"><b>このプリントの使い方（大問1）</b>　放送台本は、英文の上に<span class="b">発音（カタカナ）</span>、下に日本語訳をのせています。'
        '<span class="mk" style="background:#FFF2A3">色のついたところ</span>が答えの根拠、<span class="r">赤い太字</span>が答えになる語です。音声はGトレの「リスニング台本（音声つき）」で聞けます。</div>')

no1 = qcard(1, "No.1", "2点", "会話を聞いて、絵を選ぶ（スポーツ）",
 prob("Listen to each talk, and choose the best answer for each question.（会話と質問を聞いて、合う絵を A〜D から選ぶ）" + pic("no1.png", "115mm")) +
 pre("絵の4つを英語にしておく：A basketball　B soccer　C volleyball　D baseball") +
 lis("放送台本（No.1）",
  sl("Hi, John. / What do you do / in your free time?", "こんにちは、ジョン。 / 何をしているの / ひまなときに？", "ハイ ジャン / ワッドゥユー ドゥ / イン ユア フリー タイム", "A") +
  sl("I usually watch / sports.", "ふだんは見ているよ / スポーツを。", "アイ ユージュアリィ ワッチ / スポーツ", "John") + hint("sports（スポーツ全体）ではまだ決まらない。次を待つ。") +
  sl("Cool! / What sport / do you watch?", "いいね！ / 何のスポーツを / 見るの？", "クール / ワット スポート / ドゥ ユー ワッチ", "A") +
  sl("[[1:{{Basketball}}.]] / It's so exciting.", "バスケットボール。 / すごくわくわくするんだ。", "バスケットボール / イッツ ソウ イクサイティング", "John") +
  sl("Question: / Which sport / does John usually watch?", "質問： / どのスポーツを / ジョンはふだん見ますか。", "クウェスチョン / ウィッチ スポート / ダズ ジャン ユージュアリィ ワッチ", "質問")) +
 link(1, [("Which sport … watch?", "どのスポーツを見る？", "Basketball.", "バスケットボール", "→", "質問", "放送")]) +
 ans("A") + pic("no1a.png", "95mm") +
 miss("sports が聞こえた時点で決めない。「What sport?」のあとの<b>具体的なスポーツ名</b>で決める。"))

no2 = qcard(1, "No.2", "2点", "会話を聞いて、絵を選ぶ（場所）",
 prob("会話と質問を聞いて、合う絵を A〜D から選ぶ。" + pic("no2.png", "115mm")) +
 pre("絵の4つを英語にしておく：A station（駅）　B school　C park　D bookstore（本屋）") +
 lis("放送台本（No.2）",
  sl("Hey Cathy, / what are you going to do / after school today?", "ねえキャシー、 / 何をするつもり？ / 今日の放課後", "ヘイ キャシー / ワット アー ユー ゴウイング トゥ ドゥ / アフタァ スクール トゥデイ", "A") +
  sl("I don't have any plans. / Why?", "予定はないよ。 / どうして？", "アイ ドウント ハヴ エニィ プランズ / ワイ", "Cathy") +
  sl("I want to go / [[2:to the {{bookstore}}]] / near the station. / Will you come with me?", "行きたいんだ / 本屋に / 駅の近くの。 / いっしょに来てくれる？", "アイ ワントゥ ゴウ / トゥ ザ ブックストア / ニア ザ ステイション / ウィリュー カム ウィズ ミー", "A") +
  hint("want to は「ワントゥ」、Will you は「ウィリュー」とつながって聞こえる。") +
  sl("Sure.", "いいよ。", "シュア", "Cathy") +
  sl("Question: / Where are they going to go / after school?", "質問： / 2人はどこへ行きますか / 放課後に。", "クウェスチョン / ウェア アー ゼイ ゴウイング トゥ ゴウ / アフタァ スクール", "質問")) +
 link(2, [("Where … go?", "どこへ行く？", "go to the bookstore", "本屋へ行く", "→", "質問", "放送")]) +
 bub("行き先は <b>go to のあと</b>（the bookstore）。near the station（駅の近くの）は、本屋が<b>どこにあるか</b>の目印で、行き先ではない。") +
 ans("D") + pic("no2a.png", "95mm") +
 miss("station が聞こえたから A、にしない。near（～の近く）のあとは目印。"))

no3 = qcard(1, "No.3", "2点", "会話を聞いて、絵を選ぶ（物）",
 prob("会話と質問を聞いて、合うものを絵の A〜D から選ぶ。" + pic("no3.png", "90mm")) +
 pre("絵の4つを英語にしておく：A bike　B T-shirt（ライオン）　C train　D robot") +
 lis("放送台本（No.3）",
  sl("May I help you?", "いらっしゃいませ。", "メイ アイ ヘルプ ユー", "店員") +
  sl("Yes. / I'm looking for a present / for my little brother.", "はい。 / プレゼントをさがしています / 弟への。", "イエス / アイム ルッキング フォー ア プレズント / フォー マイ リトゥル ブラザァ", "客") +
  sl("Sure. / Does he like / trains or robots?", "かしこまりました。 / 弟さんは好きですか / 電車かロボットが。", "シュア / ダズィー ライク / トレインズ オア ロウバッツ", "店員") +
  sl("[[3:No, he doesn't.]] / He likes animals, / [[3:especially {{lions}}.]]", "いいえ。 / 動物が好きで、 / 特にライオンです。", "ノウ ヒー ダズント / ヒー ライクス アニマルズ / イスペシャリィ ライオンズ", "客") +
  sl("Question: / What will the shop staff / recommend?", "質問： / 店員は何を / すすめるでしょうか。", "クウェスチョン / ワット ウィル ザ シャップ スタッフ / レコメンド", "質問")) +
 link(3, [("What will the staff recommend?", "店員は何をすすめる？", "No（電車・ロボットは×）→ especially lions", "特にライオン", "→", "質問", "放送")]) +
 bub("trains or robots? に <b>No</b> → C・D は消える。especially（特に）のあとが<b>一番好きな物</b> → ライオンの絵のTシャツ。") +
 ans("B") + pic("no3a.png", "70mm") +
 miss("trains・robots が聞こえたから C・D、にしない。<b>No のあと</b>で決める。"))

no4 = qcard(1, "No.4", "2点", "場面を聞いて、その人のせりふを選ぶ（断る）",
 prob("Listen to each situation, and choose the best answer for each question.（場面を聞いて、その人が言うせりふを選ぶ）<br><span class='en'>A Can I go for lunch?　B How about going by ship?<br>C I'm sorry, but I can't go.　D I know a good zoo to visit.</span>") +
 pre("選択肢4つを先に訳しておく：A お昼に行ってもいい？　B 船で行くのはどう？　C ごめん、行けないの。　D いい動物園を知っている。") +
 lis("放送台本（No.4）",
  sl("James is going to go / to Hokkaido / during summer vacation / this year.", "ジェームズは行く予定です / 北海道へ / 夏休みの間に / 今年の。", "ジェイムズ イズ ゴウイング トゥ ゴウ / トゥ ホッカイドウ / デュアリング サマァ ヴェイケイション / ズィス イヤァ", "放送") +
  sl("He asked Rena / to go with him.", "彼はレナに頼みました / いっしょに行こうと。", "ヒー アスクト レナ / トゥ ゴウ ウィズ ヒム") +
  sl("[[4:But she {{can't go}}]] / because she has other plans.", "でも彼女は行けません / ほかの予定があるので。", "バット シー キャント ゴウ / ビコーズ シー ハズ アザァ プランズ") +
  sl("Question: / What will Rena say / to James?", "質問： / レナは何と言うでしょうか / ジェームズに。", "クウェスチョン / ワット ウィル レナ セイ / トゥ ジェイムズ", "質問")) +
 link(4, [("What will Rena say?", "レナは何と言う？", "But she can't go", "でも彼女は行けない", "→", "質問", "放送")]) +
 bub("<b>But のあと</b>がいちばん大事。「行けない」→ 断るせりふ C。B（船で行こう）は「行く」人のせりふなので×。") +
 ans("C") +
 ox([("A", "お昼に行ってもいい？", "×", "話", "昼食の話は出ない"), ("B", "船で行くのはどう？", "×", "逆", "行けない人は言わない"),
     ("C", "ごめん、行けないの。", "○", "○", "she can't go の言いかえ"), ("D", "いい動物園を知っている", "×", "話", "動物園の話は出ない")]) +
 miss("北海道・夏休みにつられて B にしない。But のあとの「行けるか・行けないか」で決める。"))

no5 = qcard(1, "No.5", "2点", "場面を聞いて、その人のせりふを選ぶ（店で）",
 prob("<span class='en'>A Excuse me, what's the most popular gift here?　B Excuse me, where is the restroom?<br>C Here you are.　D Can I get a ticket to Japan?</span>") +
 pre("選択肢4つを先に訳しておく：A 一番人気の贈り物は？　B トイレはどこ？　C はい、どうぞ。　D 日本行きのチケットを買えますか？") +
 lis("放送台本（No.5）",
  sl("Tom is at the airport / in the U.S.", "トムは空港にいます / アメリカの。", "タム イズ アット ジ エアポート / イン ザ ユーエス", "放送") +
  sl("He is going to Japan / to see a friend.", "彼は日本へ行くところです / 友達に会いに。", "ヒー イズ ゴウイング トゥ ジャパン / トゥ スィー ア フレンド") +
  sl("He decides to buy his friend / [[5:a {{popular present}}]] / at a shop.", "彼は友達に買うことにしました / 人気のプレゼントを / 店で。", "ヒー ディサイズ トゥ バイ ヒズ フレンド / ア パピュラァ プレズント / アット ア シャップ") +
  sl("Question: / What will Tom say / to the shop staff?", "質問： / トムは何と言うでしょうか / 店員に。", "クウェスチョン / ワット ウィル タム セイ / トゥ ザ シャップ スタッフ", "質問")) +
 link(5, [("say to the shop staff", "店員に何と言う？", "buy … a popular present at a shop", "店で人気のプレゼントを買う", "→", "質問", "放送")]) +
 bub("<b>decides to のあと</b>（決めたこと）＝店で人気のプレゼントを買う → 店員にたずねるのは「一番人気の贈り物は？」。popular present が the most popular gift に<b>言いかえ</b>。") +
 ans("A") +
 ox([("A", "一番人気の贈り物は何ですか？", "○", "○", "popular present → popular gift"), ("B", "トイレはどこですか？", "×", "話", "話に出ない"),
     ("C", "はい、どうぞ。", "×", "話", "物をわたすときの言葉"), ("D", "日本行きのチケットを買えますか？", "×", "人", "店員ではなく空港の係員に言うこと")]) +
 miss("airport・Japan につられて D にしない。<b>話す相手は店員</b>（to the shop staff）。"))

JENNY = ("Listen to Jenny. She's a student from New Zealand. Choose the best answer for questions 1, 2, and 3.<br>"
 "<span class='en'>(1) A She went to a school for tea ceremony teachers.　B She went to a place different from Kamakura.　C She went to a Japanese temple in Kamakura.　D She went to a shop that sells tea.<br>"
 "(2) A Because she walked a lot.　B Because she became relaxed.　C Because Kamakura is far away from her house.　D Because she was sitting seiza on the tatami for a long time.<br>"
 "(3) A She feels matcha is too bitter to drink.　B She says they should try tea ceremony.　C She says they should walk through the garden in the evening.　D She thinks eating sweets with matcha together doesn't taste good.</span>")

SCRIPT6 = lis("放送台本（No.6・Jenny のスピーチ）",
  sl("Hi, everyone, / I'm going to tell you / what I did / last weekend.", "みなさん、こんにちは。 / お話しします / 私がしたことを / 先週末に。", "ハイ エヴリワン / アイム ゴウイング トゥ テル ユー / ワット アイ ディド / ラスト ウィーケンド", "Jenny") +
  sl("Have you ever been / to Kamakura? / My family and I / had a wonderful experience there.", "行ったことがありますか / 鎌倉に。 / 家族と私は / そこですばらしい体験をしました。", "ハヴ ユー エヴァ ビーン / トゥ カマクラ / マイ ファミリィ アンド アイ / ハッド ア ワンダフル イクスピアリエンス ゼア") +
  sl("[[1:On Saturday morning,]] / [[1:we went to]] / [[1:{{a Japanese temple in Kamakura}}.]]", "土曜日の朝、 / 私たちは行きました / 鎌倉のお寺に。", "オン サタデイ モーニング / ウィ ウェント トゥ / ア ジャパニーズ テンプル イン カマクラ", label="Q") +
  sl("We walked / in the beautiful garden. / It was so quiet / and relaxing.", "私たちは歩きました / 美しい庭を。 / とても静かで / くつろげました。", "ウィ ウォークト / イン ザ ビューティフル ガードゥン / イット ワズ ソウ クワイエット / アンド リラクスィング") +
  sl("In the afternoon, / we went to a different place / and tried tea ceremony.", "午後は、 / 別の場所へ行き、 / 茶道を体験しました。", "イン ジ アフタヌーン / ウィ ウェント トゥ ア ディファレント プレイス / アンド トライド ティー セレモウニィ") +
  sl("The tea ceremony teacher / was wearing a beautiful kimono / and made matcha for us.", "茶道の先生は / 美しい着物を着ていて、 / 抹茶をたててくれました。", "ザ ティー セレモウニィ ティーチャァ / ワズ ウェアリング ア ビューティフル キモノ / アンド メイド マッチャ フォー アス") +
  sl("We also had sweets / with matcha. / The matcha was a little bitter, / but it was good.", "お菓子も食べました / 抹茶といっしょに。 / 抹茶は少し苦かったけれど、 / おいしかったです。", "ウィ オールソウ ハッド スウィーツ / ウィズ マッチャ / ザ マッチャ ワズ ア リトゥル ビタァ / バット イット ワズ グッド") +
  sl("[[2:I got tired]] / [[2:after {{sitting seiza on the tatami}}]] / [[2:{{for a long time}}]] / during the ceremony.", "私はつかれました / たたみの上で正座していたあとで / 長い時間 / 茶道の間。", "アイ ガッタイアド / アフタァ スィッティング セイザ オン ザ タタミ / フォー ア ロング タイム / デュアリング ザ セレモウニィ", label="Q") +
  hint("got tired は「ガッタイアド」とつながって聞こえる。") +
  sl("When you go to Kamakura, / [[3:you {{should try tea ceremony}}.]]", "鎌倉に行ったら、 / 茶道を体験するべきです。", "ウェン ユー ゴウ トゥ カマクラ / ユー シュッド トライ ティー セレモウニィ", label="Q") +
  sl("Question 1: / Where did Jenny go / last Saturday morning?", "質問1： / ジェニーはどこへ行きましたか / 先週の土曜日の朝に。", "クウェスチョン ワン / ウェア ディド ジェニィ ゴウ / ラスト サタデイ モーニング", "質問") +
  sl("Question 2: / Why did Jenny get tired / at the tea ceremony?", "質問2： / ジェニーはなぜつかれましたか / 茶道で。", "クウェスチョン トゥー / ワイ ディド ジェニィ ゲット タイアド / アット ザ ティー セレモウニィ") +
  sl("Question 3: / What does Jenny say / to the students?", "質問3： / ジェニーは何と言っていますか / 生徒たちに。", "クウェスチョン スリー / ワット ダズ ジェニィ セイ / トゥ ザ ステューデンツ"))

no6 = qcard(1, "No.6", "各3点", "スピーチを聞いて、3つの質問に答える",
 prob(JENNY) +
 pre("選択肢を先に読んで、(1)は<b>場所</b>、(2)は<b>理由</b>、(3)は<b>最後の呼びかけ</b>が聞かれると予想しておく（質問は最後に流れる）。") +
 SCRIPT6 +
 '<div class="two">' +
 link(1, [("Q1 Where … Saturday morning?", "土曜の朝、どこへ？", "we went to a Japanese temple in Kamakura", "鎌倉のお寺へ", "→", "質問", "放送")], cap="(1) 朝 と 午後 を区別する") +
 link(2, [("Q2 Why … get tired?", "なぜつかれた？", "after sitting seiza … for a long time", "長い時間正座したあと", "→", "質問", "放送")], cap="(2) tired のあとの after ～ が理由") +
 '</div>' +
 link(3, [("Q3 What does Jenny say to the students?", "生徒たちに何と言っている？", "you should try tea ceremony", "茶道を体験するべき", "→", "質問", "放送")], cap="(3) 最後の you should ～ が呼びかけ") +
 ans("(1) C　(2) D　(3) B") +
 ox([("(1) A", "茶道の先生の学校へ行った", "×", "ない", "茶道の先生はいたが、学校の話はない"), ("(1) B", "鎌倉とは別の場所へ行った", "×", "時", "別の場所は午後の話"), ("(1) C", "鎌倉のお寺へ行った", "○", "○", "Saturday morning … temple"), ("(1) D", "お茶を売る店へ行った", "×", "ない", "出てこない"),
     ("(2) A", "たくさん歩いたから", "×", "時", "歩いたのは朝の庭"), ("(2) B", "くつろいだから", "×", "逆", "relaxing は朝の庭の感想"), ("(2) C", "鎌倉が家から遠いから", "×", "ない", "出てこない"), ("(2) D", "長い時間の正座", "○", "○", "sitting seiza … for a long time"),
     ("(3) A", "抹茶は苦すぎて飲めない", "×", "逆", "a little bitter, but good（少し苦いがおいしい）"), ("(3) B", "茶道を体験するべき", "○", "○", "you should try tea ceremony"), ("(3) C", "夕方に庭を歩くべき", "×", "時", "歩いたのは朝"), ("(3) D", "お菓子と抹茶はいっしょだとおいしくない", "×", "ない", "We also had sweets with matcha. 味の不満は言っていない")]) +
 miss("(1) 「別の場所（B）」は午後の話。朝と午後を分けて聞く。(3) bitter が聞こえても A にしない（a little と too はちがう）。"))

TARO = ("Listen to Taro and Emily, a student from Australia, and read the questions. Then write the answer in English.<br>"
 "<span class='en'>(1) When will Taro's family open a new restaurant? → They will open the restaurant（　　　）.<br>"
 "(2) What kind of food will Taro's family use in their restaurant? → They will use the vegetables（　　　）Taro's grandparents.<br>"
 "(3) How will Taro make the curry and dessert at his family's restaurant famous? → By（　　　）of the restaurant and dishes on the website.</span>")

SCRIPT7 = lis("放送台本（No.7・Taro と Emily の会話）",
  sl("Hi, Emily.", "やあ、エミリー。", "ハイ エミリィ", "Taro") +
  sl("Hi, Taro. / I heard / your family will open / a new restaurant.", "こんにちは、太郎。 / 聞いたよ / 家族で開くって / 新しいレストランを。", "ハイ タロウ / アイ ハード / ユア ファミリィ ウィル オウプン / ア ニュー レストラント", "Emily") +
  sl("That's right. / We will open a new restaurant / in our town / [[1:{{next month}}.]]", "そうなんだ。 / 新しいレストランを開くよ / ぼくたちの町に / 来月。", "ザッツ ライト / ウィ ウィル オウプン ア ニュー レストラント / イン アワ タウン / ネクスト マンス", "Taro", label="Q") + hint("in our town は「場所」。When（いつ）の答えは next month。") +
  sl("My grandparents are farmers. / So, the restaurant will use / [[2:the fresh vegetables my grandparents {{grow}}]] / for all the dishes.", "祖父母は農家なんだ。 / だから、レストランは使うよ / 祖父母が育てる新鮮な野菜を / 全部の料理に。", "マイ グランドペアレンツ アー ファーマァズ / ソウ ザ レストラント ウィル ユーズ / ザ フレッシュ ヴェジタブルズ マイ グランドペアレンツ グロウ / フォー オール ザ ディッシズ", label="Q") +
  sl("I have already tried / some of the dishes. / I really like them.", "もう食べてみたよ / いくつかの料理を。 / すごく好きだよ。", "アイ ハヴ オールレディ トライド / サム オヴ ザ ディッシズ / アイ リーアリィ ライク ゼム") +
  sl("That sounds nice. / What kind of vegetables / will you use in the dishes?", "いいね。 / どんな野菜を / 料理に使うの？", "ザット サウンズ ナイス / ワット カインドオヴ ヴェジタブルズ / ウィル ユー ユーズ イン ザ ディッシズ", "Emily") +
  sl("We will use fresh corn, / carrots, tomatoes, / and pumpkins.", "新鮮なとうもろこし、 / にんじん、トマト、 / かぼちゃを使うよ。", "ウィ ウィル ユーズ フレッシュ コーン / キャロッツ トメイトウズ / アンド パンプキンズ", "Taro") +
  sl("What's your favorite dish?", "一番好きな料理は何？", "ワッツ ユア フェイヴァリット ディッシュ", "Emily") +
  sl("The vegetable curry! / We have a special recipe / for it.", "野菜カレー！ / 特別なレシピがあるんだ / それには。", "ザ ヴェジタブル カリィ / ウィ ハヴ ア スペシャル レサピィ / フォー イット", "Taro") +
  sl("Wow! / That sounds good.", "わあ！ / おいしそう。", "ワウ / ザット サウンズ グッド", "Emily") +
  sl("I have another favorite dish. / It's a dessert / made with fresh pumpkins. / It's so sweet / even without any sugar.", "もう1つ好きな料理があるよ。 / デザートなんだ / 新鮮なかぼちゃで作った。 / とても甘いんだ / 砂糖なしでも。", "アイ ハヴ アナザァ フェイヴァリット ディッシュ / イッツ ア ディザート / メイド ウィズ フレッシュ パンプキンズ / イッツ ソウ スウィート / イーヴン ウィズアウト エニィ シュガァ", "Taro") +
  sl("[[3:I'm going to {{put some pictures}}]] / [[3:of our restaurant and dishes]] / [[3:on our website.]] / I hope our curry and dessert will be famous.", "写真をのせるつもりなんだ / お店と料理の / ウェブサイトに。 / カレーとデザートが有名になるといいな。", "アイム ゴウイング トゥ プット サム ピクチャァズ / オヴ アワ レストラント アンド ディッシズ / オン アワ ウェブサイト / アイ ホウプ アワ カリィ アンド ディザート ウィル ビー フェイマス", label="Q") +
  sl("I hope so, too. / I really like vegetables, / so I will go to your restaurant / to try your favorite dishes.", "私もそう願ってる。 / 野菜が大好きだから、 / レストランに行くね / 好きな料理を食べに。", "アイ ホウプ ソウ トゥー / アイ リーアリィ ライク ヴェジタブルズ / ソウ アイ ウィル ゴウ トゥ ユア レストラント / トゥ トライ ユア フェイヴァリット ディッシズ", "Emily") +
  sl("I'm sure you will like them. / Please come and visit us.", "きっと気に入るよ。 / ぜひ来てね。", "アイム シュア ユー ウィル ライク ゼム / プリーズ カム アンド ヴィズィット アス", "Taro") +
  sl("Question 1: / When will Taro's family / open a new restaurant?", "質問1： / 太郎の家族はいつ / 新しいレストランを開きますか。", "クウェスチョン ワン / ウェン ウィル タロウズ ファミリィ / オウプン ア ニュー レストラント", "質問") +
  sl("Question 2: / What kind of food / will Taro's family use / in their restaurant?", "質問2： / どんな食べ物を / 太郎の家族は使いますか / レストランで。", "クウェスチョン トゥー / ワット カインドオヴ フード / ウィル タロウズ ファミリィ ユーズ / イン ゼア レストラント") +
  sl("Question 3: / How will Taro make the curry and dessert / at his family's restaurant / famous?", "質問3： / 太郎はどうやってカレーとデザートを～にしますか / 家族のレストランの / 有名に。", "クウェスチョン スリー / ハウ ウィル タロウ メイク ザ カリィ アンド ディザート / アット ヒズ ファミリィズ レストラント / フェイマス"))

no7 = qcard(1, "No.7", "各3点", "会話を聞いて、英語で答える",
 prob(TARO) +
 pre("答えの文の<b>（　）の前後</b>を先に読む：(1) open the restaurant（　）→ <b>いつ</b>　(2) the vegetables（　）Taro's grandparents → 野菜が祖父母に<b>どうされた</b>　(3) By（　）of … → <b>By のあとは ing 形</b>") +
 SCRIPT7 +
 link(1, [("open the restaurant（ いつ ）", "", "a new restaurant in our town next month", "町に、来月", "→", "答えの文", "放送")], cap="(1) When → 時を表す語。in our town は場所なので入れない") +
 link(2, [("the vegetables（　）Taro's grandparents", "祖父母に（　）野菜", "the vegetables my grandparents grow", "祖父母が育てる野菜", "→", "答えの文", "放送")], cap="(2) 後ろが Taro's grandparents → 「祖父母によって育てられた」＝ grown by") +
 link(3, [("By（　）of the restaurant and dishes", "お店と料理の（　）によって", "I'm going to put some pictures of our restaurant and dishes", "お店と料理の写真をのせる", "→", "答えの文", "放送")], cap="(3) How（どうやって）→ By ＋ ing 形。put → putting（t を重ねる）") +
 grp(ans("(1) next month　(2) grown by　(3) putting pictures"),
     touan("この形で書けば各3点", "(1) They will open the restaurant（ <span class='fill'>next month</span> ）.<br>(2) They will use the vegetables（ <span class='fill'>grown by</span> ）Taro's grandparents.<br>(3) By（ <span class='fill'>putting pictures</span> ）of the restaurant and dishes on the website.")) +
 gen([("(1) in our town", "next month", "When には「時」を答える"), ("(2) grow ／ grows", "grown by", "後ろに Taro's grandparents → 「～によって育てられた」"), ("(3) put pictures ／ puting", "putting pictures", "By のあとは ing 形。put は t を重ねる")]))

D1 = dict(n=1, title="放送を聞いて答える問題", pt="28点", head=ASK1 + W1 + HOW1, qs=[no1, no2, no3, no4, no5, no6, no7])
