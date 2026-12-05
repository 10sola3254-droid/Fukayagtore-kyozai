# -*- coding: utf-8 -*-
from core import *

KATA_PIC = K("放送の前に、絵を見て「何が聞かれそうか」を予想する", "質問の疑問詞（What／Where／Which…）を聞き取る", "根拠の語（スポーツ名・場所・物）で決める")
KATA_SIT = K("放送の前に、選択肢4つを読んで「場面」を予想する", "最後の文（But …／decides to …）を一番ていねいに聞く", "その場面で本人が言うせりふを選ぶ")

intro1 = '''<div class="intro"><div class="cap">大問1の聞き方（28点）</div>
''' + table(["問題", "形", "聞くポイント"], [
    ["No.1〜3", "会話を聞いて絵を選ぶ（各2点）", "質問の疑問詞と、答えになる名詞（スポーツ・場所・物）"],
    ["No.4・5", "場面を聞いて、その人のせりふを選ぶ（各2点）", "最後の文（But …／decides to …）"],
    ["No.6", "ジェニーのスピーチ・質問3つ（各3点）", "朝／午後、tired の理由、最後の呼びかけ"],
    ["No.7", "会話を聞いて英語で答える（各3点）", "答えの文の形（（　）の前後）を先に読んでおく"]]) + '''
<div style="margin-top:1mm"><b style="color:#1F4E79">この大問の重要表現</b></div>''' + table(["表現", "発音", "意味", "例文"], [
    ["free time", "フリー タイム", "ひまな時間", "What do you do in your free time?"],
    ["look for ～", "ルック フォー", "～をさがす", "I'm looking for a present."],
    ["especially", "イスペシャリィ", "特に", "He likes animals, especially lions."],
    ["ask 人 to ～", "アスク", "人に～するよう頼む", "He asked Rena to go with him."],
    ["decide to ～", "ディサイド", "～しようと決める", "He decides to buy a present."],
    ["get tired", "ゲット タイアド", "つかれる", "I got tired after the game."],
    ["I hope ～", "アイ ホウプ", "～だといいな", "I hope our curry will be famous."]]) + '''
<div style="margin-top:1mm"><b style="color:#1F4E79">単語表</b></div>''' + table(["単語", "発音", "意味", "単語", "発音", "意味"], [
    ["bookstore", "ブックストア", "本屋", "temple", "テンプル", "寺"],
    ["station", "ステイション", "駅", "tea ceremony", "ティー セレモウニィ", "茶道"],
    ["recommend", "レコメンド", "すすめる", "bitter", "ビタァ", "苦い"],
    ["vacation", "ヴェイケイション", "休み", "grandparents", "グランドペアレンツ", "祖父母"],
    ["airport", "エアポート", "空港", "grow", "グロウ", "育てる"],
    ["popular", "パピュラァ", "人気のある", "famous", "フェイマス", "有名な"]]) + '''
<div class="small" style="margin-top:0.8mm">放送台本は、英文の上に<b style="color:#1F4E79">発音（カタカナ）</b>、下に<b>日本語訳</b>をスラッシュ（／）で区切ってのせています。<span class="mk">黄色</span>が答えの根拠、<span class="r">赤い太字</span>が答えになる語です。音声はGトレの「リスニング台本（音声つき）」で聞けます。</div></div>'''

no1 = dict(no="No.1", pt="2点", ttl="会話を聞いて絵を選ぶ（スポーツ）",
 ask="ジョンがふだん見るスポーツはどれか、絵A〜Dから選ぶ。",
 prob="Listen to each talk, and choose the best answer for each question.（会話と質問を聞いて、答えとして最も適切な絵をA〜Dから選ぶ）" + pic("no1.png", "120mm"),
 ans="A", kata=KATA_PIC,
 first="聞かれているのは「どのスポーツ」。まず絵を見て、4つのスポーツ（バスケ・サッカー・バレー・野球）の英語を思いうかべる。→ 答えはスポーツ名で決まるから。",
 ss=[("絵のスポーツを英語にする", ["A basketball／B soccer", "C volleyball／D baseball ← 放送の前に準備"], wcards(["A basketball", "B soccer", "C volleyball", "D baseball"])),
     ("sports のあとを待つ", ["I usually watch sports. ← まだ決まらない", "What sport do you watch? ← 次が答え", "なぜ？：sports は「スポーツ全体」だから"], chain("Which sport?", "[[Basketball.]] It's so exciting.", "A（バスケ）")),
     ("絵と照らす", ["Basketball → 絵A ← 決めた", "確かめ：質問も Which sport does John usually watch?"], pic("no1a.png", "105mm"))],
 terms=["free time（フリー タイム）ひまな時間", "exciting（イクサイティング）わくわくする"],
 miss=["× sports が聞こえた時点で決める → ○ 次の具体的な語を待つ"],
 extra=script("放送台本（No.1・全文）",
  sl3("Hi, John. / What do you do / in your free time?", "こんにちは、ジョン。 / 何をしているの / ひまなときに？", "ハイ ジャン / ワッドゥユー ドゥ / イン ユア フリー タイム", "A") +
  sl3("I usually watch / sports.", "ふだんは見ているよ / スポーツを。", "アイ ユージュアリィ ワッチ / スポーツ", "John") + hint("sports だけではまだ答えが決まらない。") +
  sl3("Cool! / What sport / do you watch?", "いいね！ / 何のスポーツを / 見るの？", "クール / ワット スポート / ドゥ ユー ワッチ", "A") +
  sl3("[[{{Basketball}}.]] / It's so exciting.", "バスケットボール。 / すごくわくわくするんだ。", "バスケットボール / イッツ ソウ イクサイティング", "John") +
  sl3("Question: / Which sport / does John usually watch?", "質問： / どのスポーツを / ジョンはふだん見ますか。", "クウェスチョン / ウィッチ スポート / ダズ ジャン ユージュアリィ ワッチ", "質問")))

no2 = dict(no="No.2", pt="2点", ttl="会話を聞いて絵を選ぶ（場所）",
 ask="2人が放課後にどこへ行くか、絵A〜Dから選ぶ。",
 prob="会話と質問を聞いて、答えとして最も適切な絵をA〜Dから選ぶ。" + pic("no2.png", "120mm"),
 ans="D", kata=KATA_PIC,
 first="聞かれているのは「どこ」。まず絵の4つの場所（駅・学校・公園・本屋）を確かめる。→ 場所の名前を待って聞けるから。",
 ss=[("行き先を聞きとる", ["I want to go to the bookstore ← to のあとが行き先", "Will you come with me? → Sure."], chain("Where are they going?", "I want to go [[to the bookstore]]", "D（本屋）")),
     ("目印と区別する", ["near the station ← 本屋がある場所の目印", "なぜ？：行き先は to のあと。near は「～の近くの」"], chunks([("go to the bookstore", "行き先", 4), ("near the station", "目印（駅の近くの）", 1)])),
     ("絵と照らす", ["本屋 → 絵D ← 決めた", "確かめ：Cathy が Sure. → 2人で行く"], pic("no2a.png", "105mm"))],
 terms=["after school（アフタァ スクール）放課後", "near ～（ニア）～の近くの"],
 miss=["× station が聞こえたので A → ○ station は本屋の場所の目印"],
 extra=script("放送台本（No.2・全文）",
  sl3("Hey Cathy, / what are you going to do / after school today?", "ねえキャシー、 / 何をするつもり？ / 今日の放課後", "ヘイ キャシー / ワット アー ユー ゴウイング トゥ ドゥ / アフタァ スクール トゥデイ", "A") +
  sl3("I don't have any plans. / Why?", "予定はないよ。 / どうして？", "アイ ドウント ハヴ エニィ プランズ / ワイ", "Cathy") +
  sl3("I want to go / [[to the {{bookstore}}]] / near the station. / Will you come with me?", "行きたいんだ / 本屋に / 駅の近くの。 / いっしょに来てくれる？", "アイ ワントゥ ゴウ / トゥ ザ ブックストア / ニア ザ ステイション / ウィリュー カム ウィズ ミー", "A") +
  hint("want to は「ワントゥ」、Will you は「ウィリュー」とつながって聞こえる。") +
  sl3("Sure.", "いいよ。", "シュア", "Cathy") +
  sl3("Question: / Where are they going to go / after school?", "質問： / 2人はどこへ行きますか / 放課後に。", "クウェスチョン / ウェア アー ゼイ ゴウイング トゥ ゴウ / アフタァ スクール", "質問")))

no3 = dict(no="No.3", pt="2点", ttl="会話を聞いて絵を選ぶ（物）",
 ask="店員が弟へのプレゼントとして何をすすめるか、A〜Dから選ぶ。",
 prob="会話と質問を聞いて、答えとして最も適切なものを絵のA〜Dから選ぶ。" + pic("no3.png", "92mm"),
 ans="B", kata=KATA_PIC,
 first="聞かれているのは「すすめる物」。まず弟が好きな物を聞く。→ 店員は好きな物に合う品をすすめるから。",
 ss=[("消す物を聞く", ["Does he like trains or robots?", "No, he doesn't. ← 電車（C）もロボット（D）も×"], chunks([("A 自転車", "", 1), ("B ライオンのTシャツ", "", 1), ("<s>C 電車</s>", "No で消える", 4), ("<s>D ロボット</s>", "No で消える", 4)])),
     ("好きな物を聞く", ["He likes animals, especially lions. ← 特にライオン", "なぜ？：especially のあとが一番好きな物"], chain("What will the staff recommend?", "animals, [[especially lions]]", "ライオン")),
     ("絵と照らす", ["ライオンの絵のTシャツ → B ← 決めた", "確かめ：自転車（A）の話は出てこない"], pic("no3a.png", "70mm"))],
 terms=["look for ～（ルック フォー）～をさがす", "especially（イスペシャリィ）特に"],
 miss=["× trains・robots が聞こえたので C・D → ○ No のあとで決める"],
 extra=script("放送台本（No.3・全文）",
  sl3("May I help you?", "いらっしゃいませ。", "メイ アイ ヘルプ ユー", "店員") +
  sl3("Yes. / I'm looking for a present / for my little brother.", "はい。 / プレゼントをさがしています / 弟への。", "イエス / アイム ルッキング フォー ア プレズント / フォー マイ リトゥル ブラザァ", "客") +
  sl3("Sure. / Does he like / trains or robots?", "かしこまりました。 / 弟さんは好きですか / 電車かロボットが。", "シュア / ダズィー ライク / トレインズ オア ロウバッツ", "店員") +
  sl3("[[No, he doesn't.]] / He likes animals, / [[especially {{lions}}.]]", "いいえ。 / 動物が好きで、 / 特にライオンです。", "ノウ ヒー ダズント / ヒー ライクス アニマルズ / イスペシャリィ ライオンズ", "客") +
  sl3("Question: / What will the shop staff / recommend?", "質問： / 店員は何を / すすめるでしょうか。", "クウェスチョン / ワット ウィル ザ シャップ スタッフ / レコメンド", "質問")))

no4 = dict(no="No.4", pt="2点", ttl="場面に合う一言を選ぶ（断る）",
 ask="ジェームズにさそわれたレナが、何と言うかを選ぶ。",
 prob="Listen to each situation, and choose the best answer for each question.<br>A Can I go for lunch?　B How about going by ship?<br>C I'm sorry, but I can't go.　D I know a good zoo to visit.",
 ans="C", kata=KATA_SIT,
 first="聞かれているのは「レナの一言」。まず But のあとの文（レナが行けるか・行けないか）を聞く。→ 返事の中身がそこで決まるから。",
 ss=[("場面をつかむ", ["ジェームズ：夏休みに北海道へ行く", "He asked Rena to go with him. ← レナをさそった"], chunks([("James", "北海道へ行く", 1), ("asked Rena to go", "レナをさそう", 2)])),
     ("But のあとを聞く", ["But she can't go ← 行けない", "because she has other plans ← 理由"], chain("What will Rena say?", "But [[she can't go]]", "断るせりふ")),
     ("同じ内容の選択肢を選ぶ", ["I'm sorry, but I can't go. → C ← 言いかえ", "確かめ：B は「船で行こう」＝行く前提なので×"], oxtable([("A", "お昼に行ってもいい？", "×", "昼食の話はない"), ("B", "船で行くのはどう？", "×", "行けない人は言わない"), ("C", "ごめん、行けないの。", "○", "she can't go"), ("D", "いい動物園を知っている", "×", "動物園の話はない")]))],
 terms=["ask 人 to ～ 人に～するよう頼む", "other plans（アザァ プランズ）ほかの予定"],
 miss=["× 北海道・夏休みにつられて B → ○ But のあとで決める"],
 extra=script("放送台本（No.4・全文）",
  sl3("James is going to go / to Hokkaido / during summer vacation / this year.", "ジェームズは行く予定です / 北海道へ / 夏休みの間に / 今年の。", "ジェイムズ イズ ゴウイング トゥ ゴウ / トゥ ホッカイドウ / デュアリング サマァ ヴェイケイション / ズィス イヤァ", "放送") +
  sl3("He asked Rena / to go with him.", "彼はレナに頼みました / いっしょに行こうと。", "ヒー アスクト レナ / トゥ ゴウ ウィズ ヒム") +
  sl3("But [[she {{can't go}}]] / because she has other plans.", "でも彼女は行けません / ほかの予定があるので。", "バット シー キャント ゴウ / ビコーズ シー ハズ アザァ プランズ") +
  sl3("Question: / What will Rena say / to James?", "質問： / レナは何と言うでしょうか / ジェームズに。", "クウェスチョン / ワット ウィル レナ セイ / トゥ ジェイムズ", "質問")))

no5 = dict(no="No.5", pt="2点", ttl="場面に合う一言を選ぶ（店でたずねる）",
 ask="店でプレゼントを買うと決めたトムが、店員に何と言うかを選ぶ。",
 prob="A Excuse me, what's the most popular gift here?　B Excuse me, where is the restroom?<br>C Here you are.　D Can I get a ticket to Japan?",
 ans="A", kata=KATA_SIT,
 first="聞かれているのは「トムが店員に言うこと」。まず decides to のあと（トムが決めたこと）を聞く。→ したいことに合うせりふになるから。",
 ss=[("場面をつかむ", ["Tom is at the airport ← 空港にいる", "友達に会いに日本へ行く"], chunks([("at the airport", "空港", 1), ("going to Japan", "日本へ", 1), ("to see a friend", "友達に会いに", 2)])),
     ("decides to のあとを聞く", ["He decides to buy his friend a popular present at a shop.", "← 店で人気のプレゼントを買うと決めた"], chain("What will Tom say to the shop staff?", "buy … [[a popular present]]", "人気の品をたずねる")),
     ("同じ内容の選択肢を選ぶ", ["popular present → the most popular gift ← 言いかえ", "確かめ：D は空港のカウンターで言うこと"], oxtable([("A", "一番人気の贈り物は？", "○", "popular present"), ("B", "トイレはどこ？", "×", "話に出ない"), ("C", "はい、どうぞ。", "×", "物をわたすとき"), ("D", "日本行きのチケットを", "×", "店員に言わない")]))],
 terms=["decide to ～（ディサイド）～しようと決める", "gift＝present 贈り物"],
 miss=["× airport・Japan につられて D → ○ 話す相手は店員"],
 extra=script("放送台本（No.5・全文）",
  sl3("Tom is at the airport / in the U.S.", "トムは空港にいます / アメリカの。", "タム イズ アット ジ エアポート / イン ザ ユーエス", "放送") +
  sl3("He is going to Japan / to see a friend.", "彼は日本へ行くところです / 友達に会いに。", "ヒー イズ ゴウイング トゥ ジャパン / トゥ スィー ア フレンド") +
  sl3("He decides to buy his friend / [[a {{popular present}}]] / at a shop.", "彼は友達に買うことにしました / 人気のプレゼントを / 店で。", "ヒー ディサイズ トゥ バイ ヒズ フレンド / ア パピュラァ プレズント / アット ア シャップ") +
  sl3("Question: / What will Tom say / to the shop staff?", "質問： / トムは何と言うでしょうか / 店員に。", "クウェスチョン / ワット ウィル タム セイ / トゥ ザ シャップ スタッフ", "質問")))

JENNY_PROB = ("Listen to Jenny. She's a student from New Zealand. Choose the best answer for questions 1, 2, and 3.<br>"
 "(1) A A shop that sells tea.　B A place to wear kimono.　C A Japanese temple in Kamakura.　D A school for tea ceremony teachers.<br>"
 "(2) A Because she walked a lot.　B Because she became thirsty.　C Because Kamakura is far away from her house.　D Because she was sitting seiza on the tatami for a long time.<br>"
 "(3) A She thinks matcha is too bitter.　B She says they should try tea ceremony.　C She wants to have sweets with matcha someday.　D She says they should walk through the garden in the evening.")
KATA6 = K("放送の前に、3つの質問の選択肢を読んでおく（質問は最後に流れる）", "時（朝・午後）や感情（tired）の語で、話を区切って聞く", "選択肢の言いかえ（tired → 理由）を本文と照らす")

no6_1 = dict(no="No.6 (1)", pt="3点", ttl="スピーチを聞いて答える（朝に行った場所）",
 ask="ジェニーが先週の土曜日の朝にどこへ行ったか（Question 1：Where did Jenny go last Saturday morning?）。",
 prob=JENNY_PROB, ans="C", kata=KATA6,
 first="聞かれているのは「土曜の朝の場所」。まず On Saturday morning のあとを聞く。→ 時を表す語のあとに、その時にしたことが来るから。",
 ss=[("時間で話を区切る", ["土曜の朝 → お寺・庭", "午後 → 別の場所で茶道 ← 朝とは別"], table(["時", "したこと"], [["[[Saturday morning]]", "鎌倉のお寺へ・庭を歩く"], ["In the afternoon", "別の場所で茶道"]])),
     ("朝の文を照らす", ["we went to a Japanese temple in Kamakura → C", "確かめ：茶道（D）は午後の話"], chain("Where … Saturday morning?", "went to [[a Japanese temple in Kamakura]]", "C"))],
 terms=["temple（テンプル）寺", "tea ceremony（ティー セレモウニィ）茶道"],
 miss=["× 茶道が印象に残って D → ○ 朝と午後を区別する"])

no6_2 = dict(no="No.6 (2)", pt="3点", ttl="スピーチを聞いて答える（つかれた理由）",
 ask="ジェニーが茶道でつかれた理由（Question 2：Why did Jenny get tired at the tea ceremony?）。",
 prob=JENNY_PROB, ans="D", kata=KATA6,
 first="聞かれているのは「つかれた理由」。まず tired が出てくる文を待つ。→ 理由はその文の after ～ に入っているから。",
 ss=[("tired の文を見つける", ["I got tired after sitting seiza on the tatami for a long time", "← after のあとが理由"], chain("Why … get tired?", "[[after sitting seiza … for a long time]]", "D")),
     ("ほかの選択肢を消す", ["A walked → 朝の庭の話 ← 茶道ではない", "確かめ：B・C は放送に出ない"], oxtable([("A", "たくさん歩いた", "×", "朝の庭の話"), ("B", "のどがかわいた", "×", "出てこない"), ("C", "鎌倉が家から遠い", "×", "出てこない"), ("D", "長い時間の正座", "○", "sitting seiza … long time")]))],
 terms=["get tired（ゲット タイアド）つかれる", "for a long time 長い間"],
 miss=["× walked が聞こえて A → ○ tired の文で決める"])

no6_3 = dict(no="No.6 (3)", pt="3点", ttl="スピーチを聞いて答える（最後の呼びかけ）",
 ask="ジェニーが生徒たちに何と言っているか（Question 3：What does Jenny say to the students?）。",
 prob=JENNY_PROB, ans="B", kata=KATA6,
 first="聞かれているのは「聞き手への言葉」。まずスピーチの最後の you should ～ を聞く。→ 呼びかけはふつう最後に来るから。",
 ss=[("最後の文を聞く", ["When you go to Kamakura, you should try tea ceremony.", "← you should ～＝～するべき（すすめ）"], chain("What does Jenny say to the students?", "you [[should try tea ceremony]]", "B")),
     ("ほかの選択肢を消す", ["A：a little bitter（少し苦い）≠ too bitter（苦すぎる）", "C：お菓子はもう食べた ← someday ではない"], oxtable([("A", "抹茶は苦すぎる", "×", "a little bitter, but good"), ("B", "茶道を体験するべき", "○", "you should try"), ("C", "いつかお菓子を食べたい", "×", "もう食べた"), ("D", "夕方に庭を歩くべき", "×", "歩いたのは朝")]))],
 terms=["should ～（シュッド）～するべきだ", "bitter（ビタァ）苦い"],
 miss=["× bitter が聞こえて A → ○ a little と too のちがいに注意"],
 extra=script("放送台本（No.6・全文）",
  sl3("Hi, everyone, / I'm going to tell you / what I did / last weekend.", "みなさん、こんにちは。 / お話しします / 私がしたことを / 先週末に。", "ハイ エヴリワン / アイム ゴウイング トゥ テル ユー / ワット アイ ディド / ラスト ウィーケンド", "Jenny") +
  sl3("Have you ever been / to Kamakura?", "行ったことがありますか / 鎌倉に。", "ハヴ ユー エヴァ ビーン / トゥ カマクラ") +
  sl3("My family and I / had a wonderful experience / there.", "家族と私は / すばらしい体験をしました / そこで。", "マイ ファミリィ アンド アイ / ハッド ア ワンダフル イクスピアリエンス / ゼア") +
  sl3("[[On Saturday morning,]] / we went to / [[{{a Japanese temple in Kamakura}}.]]", "土曜日の朝、 / 私たちは行きました / 鎌倉のお寺に。", "オン サタデイ モーニング / ウィ ウェント トゥ / ア ジャパニーズ テンプル イン カマクラ") + hint("質問1の答え（C）。") +
  sl3("We walked / in the beautiful garden. / It was so quiet / and relaxing.", "私たちは歩きました / 美しい庭を。 / とても静かで / くつろげました。", "ウィ ウォークト / イン ザ ビューティフル ガードゥン / イット ワズ ソウ クワイエット / アンド リラクスィング") +
  sl3("In the afternoon, / we went to a different place / and tried tea ceremony.", "午後は、 / 別の場所へ行き、 / 茶道を体験しました。", "イン ジ アフタヌーン / ウィ ウェント トゥ ア ディファレント プレイス / アンド トライド ティー セレモウニィ") +
  sl3("The tea ceremony teacher / was wearing a beautiful kimono / and made matcha for us.", "茶道の先生は / 美しい着物を着ていて、 / 抹茶をたててくれました。", "ザ ティー セレモウニィ ティーチャァ / ワズ ウェアリング ア ビューティフル キモノ / アンド メイド マッチャ フォー アス") +
  sl3("We also had sweets / with matcha. / The matcha was a little bitter, / but it was good.", "お菓子も食べました / 抹茶といっしょに。 / 抹茶は少し苦かったけれど、 / おいしかったです。", "ウィ オールソウ ハッド スウィーツ / ウィズ マッチャ / ザ マッチャ ワズ ア リトゥル ビタァ / バット イット ワズ グッド") +
  sl3("[[I got tired]] / [[after {{sitting seiza on the tatami}}]] / [[{{for a long time}}]] / during the ceremony.", "私はつかれました / たたみの上で正座していたあとで / 長い時間 / 茶道の間。", "アイ ガッタイアド / アフタァ スィッティング セイザ オン ザ タタミ / フォー ア ロング タイム / デュアリング ザ セレモウニィ") + hint("質問2の答え（D）。got tired は「ガッタイアド」とつながる。") +
  sl3("When you go to Kamakura, / [[you {{should try tea ceremony}}.]]", "鎌倉に行ったら、 / 茶道を体験するべきです。", "ウェン ユー ゴウ トゥ カマクラ / ユー シュッド トライ ティー セレモウニィ") + hint("質問3の答え（B）。") +
  sl3("Question 1: / Where did Jenny go / last Saturday morning?", "質問1： / ジェニーはどこへ行きましたか / 先週の土曜日の朝に。", "クウェスチョン ワン / ウェア ディド ジェニィ ゴウ / ラスト サタデイ モーニング", "質問") +
  sl3("Question 2: / Why did Jenny get tired / at the tea ceremony?", "質問2： / ジェニーはなぜつかれましたか / 茶道で。", "クウェスチョン トゥー / ワイ ディド ジェニィ ゲット タイアド / アット ザ ティー セレモウニィ") +
  sl3("Question 3: / What does Jenny say / to the students?", "質問3： / ジェニーは何と言っていますか / 生徒たちに。", "クウェスチョン スリー / ワット ダズ ジェニィ セイ / トゥ ザ ステューデンツ")))

TARO_PROB = ("Listen to Taro and Emily, a student from Australia, and read the questions. Then write the answer in English.<br>"
 "(1) When will Taro's family open a new restaurant? → They will open the restaurant（　　　）.<br>"
 "(2) What kind of food will Taro's family use in their restaurant? → They will use the vegetables that his grandparents（　　　）.<br>"
 "(3) Why will Taro put the pictures of the restaurant and dishes on the website? → Because he hopes the curry and dessert at the restaurant will be（　　　）.")
KATA7 = K("放送の前に、答えの文の（　）の前後を読んで「入る語の種類」を決める", "（　）の前の語（open the restaurant／grandparents／will be）を放送の中で待つ", "主語・時制に合わせて書く（3人称単数の s など）")

no7_1 = dict(no="No.7 (1)", pt="3点", ttl="会話を聞いて英語で答える（いつ）",
 ask="太郎の家族が新しいレストランをいつ開くか。答えの文 They will open the restaurant（　）. に入る語句。",
 prob=TARO_PROB, ans="next month", kata=KATA7,
 first="聞かれているのは When（いつ）。まず open a new restaurant のあとの「時を表す語」を待つ。→ 場所（in our town）と時（next month）が続けて出るから。",
 ss=[("（　）に入る語の種類を決める", ["When → 時を表す語句が入る", "They will open the restaurant（時）."], chunks([("They will open the restaurant", "答えの文", 1), ("（ 時 ）", "いつ？", 4)])),
     ("場所と時を分ける", ["We will open a new restaurant / in our town / next month.", "in our town ＝場所 ← When の答えではない"], chain("When will … open?", "a new restaurant in our town [[next month]]", "next month"))],
 terms=["next month（ネクスト マンス）来月", "next week 来週／next year 来年"],
 miss=["× in our town と書く → ○ When には時を答える"],
 touan=("この形で書けば3点", "They will open the restaurant（ <span class='fill'>next month</span> ）.<br>答 <span class='r'>next month</span>"))

no7_2 = dict(no="No.7 (2)", pt="3点", ttl="会話を聞いて英語で答える（何を使う）",
 ask="どんな食べ物を使うか。答えの文 They will use the vegetables that his grandparents（　）. に入る1語。",
 prob=TARO_PROB, ans="grow", kata=KATA7,
 first="聞かれているのは「祖父母が野菜をどうするか」。まず my grandparents のあとの動詞を聞く。→ 答えの文の（　）が grandparents のすぐあとだから。",
 ss=[("（　）の前後を読む", ["the vegetables that his grandparents（動詞）", "← 祖父母が「～する」野菜"], chunks([("the vegetables", "野菜", 1), ("that his grandparents", "祖父母が", 2), ("（ 動詞 ）", "～する", 4)])),
     ("同じ形の文を聞く", ["the fresh vegetables my grandparents grow", "← 祖父母が育てる新鮮な野菜"], chain("What kind of food?", "vegetables my grandparents [[grow]]", "grow")),
     ("主語に合わせる", ["grandparents は複数 → grow（s はつけない）", "確かめ：野菜の名前（corn など）は（　）に入らない"], table(["主語", "動詞"], [["my grandmother（1人）", "grows"], ["[[my grandparents（2人）]]", "{{grow}}"]]))],
 terms=["grandparents（グランドペアレンツ）祖父母", "grow（グロウ）育てる"],
 miss=["× grows → ○ 主語が複数なので grow"],
 touan=("この形で書けば3点", "They will use the vegetables that his grandparents（ <span class='fill'>grow</span> ）.<br>答 <span class='r'>grow</span>"))

no7_3 = dict(no="No.7 (3)", pt="3点", ttl="会話を聞いて英語で答える（なぜ）",
 ask="写真をウェブサイトにのせる理由。答えの文 … will be（　）. に入る語。",
 prob=TARO_PROB, ans="famous", kata=KATA7,
 first="聞かれているのは Why（なぜ）。まず I hope … will be のあとを聞く。→ 答えの文が he hopes … will be（　）だから。",
 ss=[("（　）の前を手がかりにする", ["the curry and dessert … will be（形容詞）", "← カレーとデザートがどうなってほしいか"], chunks([("he hopes", "願う", 1), ("the curry and dessert", "カレーとデザートが", 2), ("will be（ ? ）", "～になる", 4)])),
     ("will be のあとを聞く", ["I hope our curry and dessert will be famous.", "← 有名になってほしい"], chain("Why … put the pictures?", "I hope … will be [[famous]]", "famous")),
     ("ひっかけを消す", ["sweet はデザートの説明 ← 理由ではない", "確かめ：写真をのせる → 有名になってほしい（つながる）"], table(["語", "何の話"], [["sweet", "デザートが甘い"], ["[[famous]]", "写真をのせる理由"]]))],
 terms=["famous（フェイマス）有名な", "I hope ～ ～だといいな"],
 miss=["× sweet と書く → ○ will be のあとの famous"],
 touan=("この形で書けば3点", "Because he hopes the curry and dessert at the restaurant will be（ <span class='fill'>famous</span> ）.<br>答 <span class='r'>famous</span>"),
 extra=script("放送台本（No.7・全文）",
  sl3("Hi, Emily.", "やあ、エミリー。", "ハイ エミリィ", "Taro") +
  sl3("Hi, Taro. / I heard / your family will open / a new restaurant.", "こんにちは、太郎。 / 聞いたよ / 家族で開くって / 新しいレストランを。", "ハイ タロウ / アイ ハード / ユア ファミリィ ウィル オウプン / ア ニュー レストラント", "Emily") +
  sl3("That's right. / We will open a new restaurant / in our town / [[{{next month}}.]]", "そうなんだ。 / 新しいレストランを開くよ / ぼくたちの町に / 来月。", "ザッツ ライト / ウィ ウィル オウプン ア ニュー レストラント / イン アワ タウン / ネクスト マンス", "Taro") + hint("(1)の答え。in our town は場所。") +
  sl3("My grandparents are farmers. / So, the restaurant will use / [[the fresh vegetables my grandparents {{grow}}]] / for all the dishes.", "祖父母は農家なんだ。 / だから、レストランは使うよ / 祖父母が育てる新鮮な野菜を / 全部の料理に。", "マイ グランドペアレンツ アー ファーマァズ / ソウ ザ レストラント ウィル ユーズ / ザ フレッシュ ヴェジタブルズ マイ グランドペアレンツ グロウ / フォー オール ザ ディッシズ") + hint("(2)の答え。") +
  sl3("I have already tried / some of the dishes. / I really like them.", "もう食べてみたよ / いくつかの料理を。 / すごく好きだよ。", "アイ ハヴ オールレディ トライド / サム オヴ ザ ディッシズ / アイ リーアリィ ライク ゼム") +
  sl3("That sounds nice. / What kind of vegetables / will you use in the dishes?", "いいね。 / どんな野菜を / 料理に使うの？", "ザット サウンズ ナイス / ワット カインドオヴ ヴェジタブルズ / ウィル ユー ユーズ イン ザ ディッシズ", "Emily") +
  sl3("We will use fresh corn, / carrots, tomatoes, / and pumpkins.", "新鮮なとうもろこし、 / にんじん、トマト、 / かぼちゃを使うよ。", "ウィ ウィル ユーズ フレッシュ コーン / キャロッツ トメイトウズ / アンド パンプキンズ", "Taro") +
  sl3("What's your favorite dish?", "一番好きな料理は何？", "ワッツ ユア フェイヴァリット ディッシュ", "Emily") +
  sl3("The vegetable curry! / We have a special recipe / for it.", "野菜カレー！ / 特別なレシピがあるんだ / それには。", "ザ ヴェジタブル カリィ / ウィ ハヴ ア スペシャル レサピィ / フォー イット", "Taro") +
  sl3("Wow! / That sounds good.", "わあ！ / おいしそう。", "ワウ / ザット サウンズ グッド", "Emily") +
  sl3("I have another favorite dish. / It's a dessert / made with fresh pumpkins. / It's so sweet / even without any sugar.", "もう1つ好きな料理があるよ。 / デザートなんだ / 新鮮なかぼちゃで作った。 / とても甘いんだ / 砂糖なしでも。", "アイ ハヴ アナザァ フェイヴァリット ディッシュ / イッツ ア ディザート / メイド ウィズ フレッシュ パンプキンズ / イッツ ソウ スウィート / イーヴン ウィズアウト エニィ シュガァ", "Taro") +
  sl3("I'm going to put some pictures / of our restaurant and dishes / on our website. / [[I hope our curry and dessert will be {{famous}}.]]", "写真をのせるつもりなんだ / お店と料理の / ウェブサイトに。 / カレーとデザートが有名になるといいな。", "アイム ゴウイング トゥ プット サム ピクチャァズ / オヴ アワ レストラント アンド ディッシズ / オン アワ ウェブサイト / アイ ホウプ アワ カリィ アンド ディザート ウィル ビー フェイマス") + hint("(3)の答え。") +
  sl3("I hope so, too. / I really like vegetables, / so I will go to your restaurant / to try your favorite dishes.", "私もそう願ってる。 / 野菜が大好きだから、 / レストランに行くね / 好きな料理を食べに。", "アイ ホウプ ソウ トゥー / アイ リーアリィ ライク ヴェジタブルズ / ソウ アイ ウィル ゴウ トゥ ユア レストラント / トゥ トライ ユア フェイヴァリット ディッシズ", "Emily") +
  sl3("I'm sure you will like them. / Please come and visit us.", "きっと気に入るよ。 / ぜひ来てね。", "アイム シュア ユー ウィル ライク ゼム / プリーズ カム アンド ヴィズィット アス", "Taro") +
  sl3("Question 1: / When will Taro's family / open a new restaurant?", "質問1： / 太郎の家族はいつ / 新しいレストランを開きますか。", "クウェスチョン ワン / ウェン ウィル タロウズ ファミリィ / オウプン ア ニュー レストラント", "質問") +
  sl3("Question 2: / What kind of food / will Taro's family use / in their restaurant?", "質問2： / どんな食べ物を / 太郎の家族は使いますか / レストランで。", "クウェスチョン トゥー / ワット カインドオヴ フード / ウィル タロウズ ファミリィ ユーズ / イン ゼア レストラント") +
  sl3("Question 3: / Why will Taro put the pictures / of the restaurant and dishes / on the website?", "質問3： / 太郎はなぜ写真をのせるのですか / お店と料理の / ウェブサイトに。", "クウェスチョン スリー / ワイ ウィル タロウ プット ザ ピクチャァズ / オヴ ザ レストラント アンド ディッシズ / オン ザ ウェブサイト")))

D1 = dict(n=1, title="放送を聞いて答える問題", pt="28点", intro=intro1,
          qs=[no1, no2, no3, no4, no5, no6_1, no6_2, no6_3, no7_1, no7_2, no7_3])
