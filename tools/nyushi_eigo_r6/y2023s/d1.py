# -*- coding: utf-8 -*-
from core import *

ASK1 = asklist([
    (1, "会話を聞いて、質問に合う絵・表を選ぶ（各2点）", "質問の Which picture／Which lunch／What day と、答えになる語", "No.1〜3"),
    (4, "場面を聞いて、その人が言うせりふを選ぶ（各2点）", "場面の最後の文（because of that／asks him to …）", "No.4・5"),
    (6, "ALT のブラウン先生の話を聞いて、質問3つに答える（各3点）", "回数（twice）、最初にしたこと（First）、話の全体", "No.6"),
    (7, "Tomoki と Alice の会話を聞いて、英語で答える（各3点）", "答えの文の（　）の前後の語を先に読む（間接疑問・過去形）", "No.7"),
])

W1 = words([
    ("stadium", "ステイディアム", "競技場"), ("excited", "イクサイティッド", "わくわくした"), ("sausage", "ソースィヂ", "ソーセージ"),
    ("strawberry", "ストローベリィ", "いちご"), ("just before ～", "ヂャスト ビフォー", "～の直前に"), ("right after ～", "ライト アフタァ", "～の直後に"),
    ("until late", "アンティル レイト", "おそくまで"), ("sleepy", "スリーピィ", "ねむい"), ("on one's way to ～", "オン ウェイ", "～へ行くとちゅう"),
    ("twice a month", "トワイス ア マンス", "1か月に2回"), ("badminton", "バドミントン", "バドミントン"), ("cherry blossoms", "チェリィ ブラッサムズ", "桜の花"),
    ("relax", "リラックス", "くつろぐ"), ("next to ～", "ネクスト トゥ", "～のとなりに"), ("get off", "ゲット オフ", "（乗り物を）降りる"),
    ("keep in touch with ～", "キープ イン タッチ", "～と連絡をとり続ける"), ("friendship", "フレンドシップ", "友情"), ("e-mail address", "イーメイル アドレス", "メールアドレス"),
])

HOW1 = ('<div class="lead"><b>このプリントの使い方（大問1）</b>　放送台本は、英文の上に<span class="b">発音（カタカナ）</span>、下に日本語訳をのせています。'
        '<span class="mk" style="background:#FFF2A3">色のついたところ</span>が答えの根拠、<span class="r">赤い太字</span>が答えになる語です。</div>')

no1 = qcard(1, "No.1", "2点", "会話を聞いて、絵を選ぶ（どの写真？）",
 prob("Listen to each talk, and choose the best answer for each question.（会話と質問を聞いて、合う絵を A〜D から選ぶ）" + pic("y23g-no1.png", "115mm")) +
 pre("絵の4つを英語にしておく：A テレビでサッカーを見ている　B 競技場（stadium）で応援している　C サッカーをしている　D 競技場の前で2人") +
 lis("放送台本（No.1）",
  sl("Nancy, look at this picture. / It's me.", "ナンシー、この写真を見て。 / これ、ぼくだよ。", "ナンスィ ルック アット ズィス ピクチャァ / イッツ ミー", "Yuji") +
  sl("My friend took it / [[1:when we were {{watching a soccer game in the stadium}}.]]", "友達がとってくれたんだ / 競技場でサッカーの試合を見ていたときに。", "マイ フレンド トゥック イット / ウェン ウィ ワァ ワッチング ア サカァ ゲイム イン ザ ステイディアム") +
  sl("Oh, / [[1:you look very excited, Yuji.]]", "わあ、 / とてもわくわくしているね、ユウジ。", "オウ / ユー ルック ヴェリィ イクサイティッド ユウジ", "Nancy") +
  sl("Yes. / I really enjoyed / watching my favorite soccer player.", "うん。 / 本当に楽しんだよ / 大好きなサッカー選手を見るのを。", "イエス / アイ リーアリィ エンヂョイド / ワッチング マイ フェイヴァリット サカァ プレイアァ", "Yuji") +
  sl("That's great.", "よかったね。", "ザッツ グレイト", "Nancy") +
  sl("Question: / Which picture are they talking about?", "質問： / 2人はどの写真について話していますか。", "クウェスチョン / ウィッチ ピクチャァ アー ゼイ トーキング アバウト", "質問")) +
 link(1, [("Which picture …?", "どの写真？", "watching a soccer game in the stadium", "競技場でサッカーの試合を見ている", "→", "質問", "放送")]) +
 bub("<b>watching</b>（見ている）＋<b>in the stadium</b>（競技場で）の2つがそろうのは B だけ。excited（わくわく）も B の絵に合う。") +
 ans("B") + pic("y23g-no1a.png", "95mm") +
 miss("soccer だけで C（サッカーをしている）にしない。<b>見ている</b>のか、<b>テレビ</b>か<b>競技場</b>かまで聞き分ける。"))

no2 = qcard(1, "No.2", "2点", "会話を聞いて、絵を選ぶ（どのお弁当？）",
 prob("会話と質問を聞いて、エリカのお弁当を A〜D から選ぶ。" + pic("y23g-no2.png", "115mm")) +
 pre("4つのちがいを先に見ておく：<b>ソーセージ</b>があるか、<b>いちご</b>があるか。") +
 lis("放送台本（No.2）",
  sl("[[2:Your lunch looks good, Erika.]] / [[2:{{The sausages}} look delicious.]]", "きみのお弁当おいしそうだね、エリカ。 / ソーセージがおいしそう。", "ユア ランチ ルックス グッド エリカ / ザ ソースィヂズ ルック ディリシャス", "Tony") +
  sl("Thank you, Tony. / Yours looks good, too. / It has strawberries, / [[2:but {{I don't have any}}.]]", "ありがとう、トニー。 / あなたのもおいしそう。 / いちごが入っているね、 / でも私のには1つもないの。", "サンキュー トウニィ / ユアズ ルックス グッド トゥー / イット ハズ ストローベリィズ / バット アイ ドウント ハヴ エニィ", "Erika") +
  sl("Actually, / I bought them at the supermarket yesterday. / They are so sweet.", "実は、 / きのうスーパーで買ったんだ。 / とてもあまいよ。", "アクチュアリィ / アイ ボート ゼム アット ザ スーパァマーケット イエスタデイ / ゼイ アー ソウ スウィート", "Tony") +
  sl("That's nice. / I like strawberries, / so I'll buy some later.", "いいね。 / 私はいちごが好きだから、 / あとで買おう。", "ザッツ ナイス / アイ ライク ストローベリィズ / ソウ アイル バイ サム レイタァ", "Erika") +
  sl("Question: / Which is Erika's lunch?", "質問： / エリカのお弁当はどれですか。", "クウェスチョン / ウィッチ イズ エリカズ ランチ", "質問")) +
 steps([("トニーがエリカに「<b>ソーセージ</b>がおいしそう」→ エリカのお弁当には<b>ソーセージがある</b>（A・D）。", ""),
        ("エリカ「（いちごは）<b>私は1つも持っていない</b>」→ <b>いちごがない</b>（A・C）。", ""),
        ("両方に合うのは <b>A</b>。", "")], cap="2つの条件でしぼる") +
 ans("A") + pic("y23g-no2a.png", "95mm") +
 miss("Yours（あなたのもの）＝トニーのお弁当。いちごが入っているのは<b>トニーのお弁当</b>。だれのお弁当の話かに注意。"))

no3 = qcard(1, "No.3", "2点", "会話を聞いて、時間割の曜日を選ぶ",
 prob("会話と質問を聞いて、2人が話している曜日を時間割の A〜D から選ぶ。" + pic("y23g-no3.png", "105mm")) +
 pre("時間割を見ながら聞く。<b>英語・数学・理科・音楽</b>が何時間目かに印をつける。") +
 lis("放送台本（No.3）",
  sl("Today, / [[3:we had English class {{just before lunch}},]] / and we sang an English song. / It was fun.", "今日は、 / 昼食の直前に英語の授業があって、 / 英語の歌を歌ったね。 / 楽しかった。", "トゥデイ / ウィ ハッド イングリッシュ クラス ヂャスト ビフォー ランチ / アンド ウィ サング アン イングリッシュ ソング / イット ワズ ファン", "A") +
  sl("Yes. / But for me, / math class was more interesting.", "うん。 / でもぼくには、 / 数学の授業のほうがおもしろかった。", "イエス / バット フォー ミー / マス クラス ワズ モア インタレスティング", "B") +
  sl("Oh, really? / For me, / [[3:science class {{right after math class}}]] / was also interesting.", "へえ、そうなの？ / 私には、 / 数学のすぐあとの理科の授業も / おもしろかった。", "オウ リーアリィ / フォー ミー / サイエンス クラス ライト アフタァ マス クラス / ワズ オールソウ インタレスティング", "A") +
  sl("I know you like science, / but you like music the most, right? / [[3:You enjoyed {{music class in the afternoon}}.]]", "理科が好きなのは知っているよ、 / でも音楽がいちばん好きでしょ？ / 午後の音楽の授業を楽しんでいたね。", "アイ ノウ ユー ライク サイエンス / バット ユー ライク ミューズィック ザ モウスト ライト / ユー エンヂョイド ミューズィック クラス イン ズィ アフタヌーン", "B") +
  sl("Question: / What day are they talking about?", "質問： / 2人は何曜日について話していますか。", "クウェスチョン / ワット デイ アー ゼイ トーキング アバウト", "質問")) +
 steps([("4時間目（昼食の直前）が<b>英語</b> → A・C・D（B は国語なので×）。", ""),
        ("<b>数学のすぐあとに理科</b> → A（2→3時間目）、C（1→2時間目）。D は理科のあとに数学なので×。", ""),
        ("<b>午後に音楽</b> → C（5時間目）だけ。A は美術なので×。", "")], cap="3つの条件で1つずつ消す") +
 ans("C") + pic("y23g-no3a.png", "100mm") +
 miss("right after ～ は「～の<b>すぐあと</b>」。順番を逆にしない（D は理科 → 数学の順）。"))

no4 = qcard(1, "No.4", "2点", "場面を聞いて、その人のせりふを選ぶ（ねむい友達に）",
 prob("Listen to each situation, and choose the best answer for each question.（場面を聞いて、その人が言うせりふを選ぶ）<br><span class='en'>A What time did you go to bed last night?　B Where did you play video games?<br>C You have to watch TV every day.　D You should get up early every day.</span>") +
 pre("選択肢4つを先に訳しておく：A きのうの夜は何時に寝たの？　B どこでテレビゲームをしたの？　C 毎日テレビを見なければいけないよ。　D 毎日早起きしたほうがいいよ。") +
 lis("放送台本（No.4）",
  sl("Kenta talks to Jane / at school in the morning.", "ケンタはジェーンに話しかけます / 朝、学校で。", "ケンタ トークス トゥ ヂェイン / アット スクール イン ザ モーニング", "放送") +
  sl("[[4:She tells him / that she studied for the test / {{until late last night}}.]]", "ジェーンはケンタに言います / テスト勉強をしたと / きのうの夜おそくまで。", "シー テルズ ヒム / ザット シー スタディド フォー ザ テスト / アンティル レイト ラスト ナイト") +
  sl("[[4:She also tells him / she's really sleepy / because of that.]]", "またジェーンは言います / とてもねむいと / そのせいで。", "シー オールソウ テルズ ヒム / シーズ リーアリィ スリーピィ / ビコーズ オヴ ザット") +
  sl("Question: / What will Kenta say to Jane?", "質問： / ケンタはジェーンに何と言うでしょうか。", "クウェスチョン / ワット ウィル ケンタ セイ トゥ ヂェイン", "質問")) +
 link(4, [("What will Kenta say to Jane?", "ケンタは何と言う？", "studied … until late last night / really sleepy", "きのう夜おそくまで勉強した／とてもねむい", "→", "質問", "放送")]) +
 bub("夜おそくまで勉強してねむい友達に、自然に言うのは「<b>きのうの夜は何時に寝たの？</b>」。") +
 ans("A") +
 ox([("A", "きのうの夜は何時に寝たの？", "○", "○", "until late last night → 何時に寝たか"), ("B", "どこでテレビゲームをしたの？", "×", "話", "ゲームではなくテスト勉強"),
     ("C", "毎日テレビを見なければいけない", "×", "話", "テレビの話は出ない"), ("D", "毎日早起きしたほうがいい", "×", "話", "問題は寝るのがおそかったこと")]) +
 miss("sleepy（ねむい）から「早起き」の D を選ばない。ジェーンは<b>おそくまで勉強</b>していた。"))

no5 = qcard(1, "No.5", "2点", "場面を聞いて、その人のせりふを選ぶ（道に迷った友達に）",
 prob("<span class='en'>A Great. Thank you for the map.　B No. I don't need anything.<br>C Hello. Can I speak to Cathy?　D Wait there. I'll come to you.</span>") +
 pre("選択肢4つを先に訳しておく：A いいね。地図をありがとう。　B いや、何もいらないよ。　C もしもし、キャシーさんをお願いします。　D そこで待っていて。そっちへ行くよ。") +
 lis("放送台本（No.5）",
  sl("Cathy is on her way to Tom's house, / [[5:but she {{cannot find his house}}.]]", "キャシーはトムの家に向かっているとちゅうですが、 / 家が見つかりません。", "キャスィ イズ オン ハー ウェイ トゥ タムズ ハウス / バット シー キャナット ファインド ヒズ ハウス", "放送") +
  sl("[[5:She calls Tom]] / and tells him / what she can see around her.", "キャシーはトムに電話をして / 伝えます / まわりに何が見えるかを。", "シー コールズ タム / アンド テルズ ヒム / ワット シー キャン スィー アラウンド ハー") +
  sl("Then / [[5:she asks him / to tell her / how to get to his house.]]", "それから / トムにたのみます / 教えてほしいと / 家への行き方を。", "ゼン / シー アスクス ヒム / トゥ テル ハー / ハウ トゥ ゲット トゥ ヒズ ハウス") +
  sl("Question: / What will Tom say to Cathy?", "質問： / トムはキャシーに何と言うでしょうか。", "クウェスチョン / ワット ウィル タム セイ トゥ キャスィ", "質問")) +
 link(5, [("What will Tom say to Cathy?", "トムは何と言う？", "cannot find his house / what she can see around her", "家が見つからない／まわりに見えるものを伝えた", "→", "質問", "放送")]) +
 bub("キャシーは<b>見えるもの</b>を伝えたので、トムは場所がわかる。だから「<b>そこで待っていて。迎えに行くよ</b>」。") +
 ans("D") +
 ox([("A", "地図をありがとう", "×", "人", "地図をわたしていない。お礼を言うのはキャシーの立場"), ("B", "何もいらないよ", "×", "話", "たのまれたことに答えていない"),
     ("C", "キャシーさんをお願いします", "×", "人", "電話をかけたのはキャシー。トムはもう話している"), ("D", "そこで待っていて。そっちへ行くよ", "○", "○", "見えるものを聞いて場所がわかった")]) +
 miss("calls（電話する）から C を選ばない。電話をかけたのは<b>キャシー</b>で、答えるのはトム。"))

BROWN = ("Listen to Ms. Brown. She's an ALT at a junior high school. Choose the best answer for questions 1, 2 and 3.<br>"
 "<span class='en'>(1) A Once a month.　B Twice a month.　C More than twice a month.　D Every four months.<br>"
 "(2) A She enjoyed cycling.　B She had lunch.　C She talked to other families.　D She played badminton.<br>"
 "(3) A She wants her students to talk about their experiences at the park.　B It's important for her to think about the weather every day.　C She is telling the students how her family spent time at the park last Sunday.　D The best way to spend time with her family is to be at home.</span>")

SCRIPT6 = lis("放送台本（No.6・ブラウン先生の話）",
  sl("Hello, everyone. / Before starting English class, / let's talk about last weekend.", "みなさん、こんにちは。 / 英語の授業を始める前に、 / 先週末について話しましょう。", "ハロウ エヴリワン / ビフォー スターティング イングリッシュ クラス / レッツ トーク アバウト ラスト ウィーケンド", "Brown", label="Q") +
  sl("Did you have a good weekend? / I had a good weekend, / [[3:so {{let me tell you about it}}.]]", "よい週末でしたか。 / 私はよい週末でした、 / だから話をさせてください。", "ディッジュー ハヴ ア グッド ウィーケンド / アイ ハッド ア グッド ウィーケンド / ソウ レット ミー テル ユー アバウト イット", label="Q") +
  sl("[[3:{{Last Sunday}}, / I went to Kobaton Park with my family]] / because the weather was nice.", "この前の日曜日、 / 家族でコバトン公園に行きました / 天気がよかったので。", "ラスト サンデイ / アイ ウェント トゥ コバトン パーク ウィズ マイ ファミリィ / ビコーズ ザ ウェザァ ワズ ナイス", label="Q") +
  sl("[[1:We go there {{twice a month}}.]] / It's one of the largest parks in my town. / There are many things you can enjoy.", "私たちはそこへ1か月に2回行きます。 / 町でいちばん大きな公園の1つです。 / 楽しめることがたくさんあります。", "ウィ ゴウ ゼア トワイス ア マンス / イッツ ワン オヴ ザ ラーヂェスト パークス イン マイ タウン / ゼア アー メニィ スィングズ ユー キャン エンヂョイ", label="Q") +
  sl("[[2:{{First}}, I played badminton]] / with my children.", "まず、バドミントンをしました / 子どもたちと。", "ファースト アイ プレイド バドミントン / ウィズ マイ チルドレン", label="Q") +
  sl("The park has a large space / to play sports.", "公園には広い場所があります / スポーツをするための。", "ザ パーク ハズ ア ラーヂ スペイス / トゥ プレイ スポーツ", label="Q") +
  sl("After that, / we had lunch / under the cherry blossoms.", "そのあと、 / 昼食を食べました / 桜の花の下で。", "アフタァ ザット / ウィ ハッド ランチ / アンダァ ザ チェリィ ブラッサムズ", label="Q") +
  sl("They were beautiful, / and the sandwiches my children made / were so good!", "桜はきれいで、 / 子どもたちが作ったサンドイッチは / とてもおいしかった！", "ゼイ ワァ ビューティフル / アンド ザ サンドウィッチィズ マイ チルドレン メイド / ワァ ソウ グッド", label="Q") +
  sl("After lunch, / we enjoyed cycling around the park.", "昼食のあと、 / 公園をサイクリングして楽しみました。", "アフタァ ランチ / ウィ エンヂョイド サイクリング アラウンド ザ パーク", label="Q") +
  sl("Spending time at the park on weekends / helps me relax.", "週末に公園で過ごすことは / 私がくつろぐのに役立ちます。", "スペンディング タイム アット ザ パーク オン ウィーケンズ / ヘルプス ミー リラックス", label="Q") +
  sl("OK, now, / I want you to make pairs / and talk about last weekend in English.", "では、 / ペアになって / 先週末について英語で話してください。", "オウケイ ナウ / アイ ワンチュー トゥ メイク ペアズ / アンド トーク アバウト ラスト ウィーケンド イン イングリッシュ", label="Q") +
  sl("I'll give you a few minutes. / If you have any questions, please ask me. / Are you ready?", "数分あげます。 / 質問があれば聞いてください。 / 準備はいいですか。", "アイル ギヴ ユー ア フュー ミニッツ / イフ ユー ハヴ エニィ クウェスチョンズ プリーズ アスク ミー / アー ユー レディ", label="Q") +
  sl("Question 1: / How many times does Ms. Brown's family go to Kobaton Park / in a month?", "質問1： / ブラウン先生の家族は何回コバトン公園に行きますか / 1か月に。", "クウェスチョン ワン / ハウ メニィ タイムズ ダズ ミズ ブラウンズ ファミリィ ゴウ トゥ コバトン パーク / イン ア マンス", "質問") +
  sl("Question 2: / What did Ms. Brown do first in the park?", "質問2： / ブラウン先生は公園で最初に何をしましたか。", "クウェスチョン トゥー / ワット ディド ミズ ブラウン ドゥ ファースト イン ザ パーク") +
  sl("Question 3: / Which is true about Ms. Brown's story?", "質問3： / ブラウン先生の話について正しいのはどれですか。", "クウェスチョン スリー / ウィッチ イズ トゥルー アバウト ミズ ブラウンズ ストーリィ"))

no6 = qcard(1, "No.6", "各3点", "先生の話を聞いて、3つの質問に答える",
 prob(BROWN) +
 pre("選択肢を先に読んで、(1)は<b>回数</b>、(2)は<b>最初にしたこと</b>、(3)は<b>話の内容</b>が聞かれると予想しておく（質問は最後に流れる）。") +
 SCRIPT6 +
 '<div class="two">' +
 link(1, [("Q1 How many times … in a month?", "1か月に何回？", "We go there twice a month.", "1か月に2回行く", "→", "質問", "放送")], cap="(1) twice ＝ 2回") +
 link(2, [("Q2 What … do first?", "最初に何をした？", "First, I played badminton", "まずバドミントンをした", "→", "質問", "放送")], cap="(2) First のあとがすること") +
 '</div>' +
 link(3, [("Q3 Which is true?", "正しいのはどれ？", "Last Sunday, I went to Kobaton Park … let me tell you about it", "先週の日曜に公園へ行った話をさせて", "＝", "選択肢C", "放送")], cap="(3) 話の全体：先週の日曜日に家族で公園で過ごした話") +
 ans("(1) B　(2) D　(3) C") +
 ox([("(1) A", "1か月に1回", "×", "数", "once は1回"), ("(1) B", "1か月に2回", "○", "○", "twice a month"), ("(1) C", "1か月に2回より多い", "×", "数", "ちょうど2回"), ("(1) D", "4か月ごと", "×", "数", "every four months ではない"),
     ("(2) A", "サイクリングを楽しんだ", "×", "時", "サイクリングは昼食のあと（最後）"), ("(2) B", "昼食を食べた", "×", "時", "昼食はバドミントンのあと"), ("(2) C", "ほかの家族と話した", "×", "ない", "そうは言っていない"), ("(2) D", "バドミントンをした", "○", "○", "First, I played badminton"),
     ("(3) A", "生徒に公園での経験を話してほしい", "×", "話", "話してほしいのは先週末のこと（公園とは限らない）"), ("(3) B", "毎日天気を考えることが大切", "×", "ない", "天気がよかったから行っただけ"), ("(3) C", "家族が先週の日曜に公園でどう過ごしたかを話している", "○", "○", "Last Sunday … let me tell you about it"), ("(3) D", "家族と過ごす一番の方法は家にいること", "×", "逆", "公園で過ごすとくつろげる")]) +
 miss("(1) More than twice（2回より多い）にまどわされない。twice ＝ちょうど2回。(3)A は「公園での経験」ではなく<b>先週末</b>について話してほしい。"))

TOMOKI = ("Listen to the talk between Tomoki and Alice, a student from the U.S., and read the questions. Then write the answer in English for questions 1, 2 and 3.<br>"
 "<span class='en'>(1) What did Alice ask Tomoki when he showed the pictures to her? → She（　　　）the man in the pictures was.<br>"
 "(2) How long did Tomoki and his friend, David, talk on the bus? → They kept talking until Tomoki（　　　）the bus.<br>"
 "(3) Why did Alice feel that Tomoki's experience in the U.S. was wonderful? → Because she felt the word \"Konnichiwa\" created a（　　　）Tomoki and David.</span>")

SCRIPT7 = lis("放送台本（No.7・Tomoki と Alice の会話）",
  sl("Alice, look at these pictures. / I took them / when I traveled to the U.S. / last summer.", "アリス、これらの写真を見て。 / とったんだ / アメリカを旅行したときに / 去年の夏。", "アリス ルック アット ズィーズ ピクチャァズ / アイ トゥック ゼム / ウェン アイ トラヴェルド トゥ ザ ユーエス / ラスト サマァ", "Tomoki", label="Q") +
  sl("Wow. / You took so many. / Wait, / [[1:{{who is this man}}, Tomoki?]]", "わあ。 / たくさんとったね。 / 待って、 / この男の人はだれ、トモキ？", "ワウ / ユー トゥック ソウ メニィ / ウェイト / フー イズ ズィス マン トモキ", "Alice") +
  sl("He's my American friend, David.", "アメリカ人の友達、デイビッドだよ。", "ヒーズ マイ アメリカン フレンド デイヴィッド", "Tomoki") +
  sl("When I was on the bus in San Francisco, / he was standing next to me / and said with a smile, / \"Konnichiwa.\"", "サンフランシスコでバスに乗っていたとき、 / 彼はぼくのとなりに立っていて / 笑顔で言ったんだ / 「こんにちは」って。", "ウェン アイ ワズ オン ザ バス イン サン フランスィスコウ / ヒー ワズ スタンディング ネクスト トゥ ミー / アンド セッド ウィズ ア スマイル / コンニチワ", label="Q") +
  sl("Then, / [[2:we started talking to each other in English]] / [[2:until I {{got off}} the bus.]]", "それから、 / ぼくたちは英語で話し始めたんだ / ぼくがバスを降りるまで。", "ゼン / ウィ スターティッド トーキング トゥ イーチ アザァ イン イングリッシュ / アンティル アイ ガット オフ ザ バス") +
  sl("Did you enjoy talking with him?", "彼と話して楽しかった？", "ディッジュー エンヂョイ トーキング ウィズ ヒム", "Alice") +
  sl("Yes. / We talked about our hobbies and hometowns.", "うん。 / 趣味やふるさとについて話したよ。", "イエス / ウィ トークト アバウト アワ ハビィズ アンド ホウムタウンズ", "Tomoki") +
  sl("That's good.", "いいね。", "ザッツ グッド", "Alice") +
  sl("Actually, / I have an interesting story.", "実は、 / おもしろい話があるんだ。", "アクチュアリィ / アイ ハヴ アン インタレスティング ストーリィ", "Tomoki") +
  sl("Oh, what is it?", "へえ、何？", "オウ ワット イズ イット", "Alice") +
  sl("The next day, / I went to the airport in San Francisco / to go back to Japan, / and I saw him there!", "次の日、 / サンフランシスコの空港に行ったんだ / 日本に帰るために、 / そしたらそこで彼に会ったんだ！", "ザ ネクスト デイ / アイ ウェント トゥ ズィ エアポート イン サン フランスィスコウ / トゥ ゴウ バック トゥ ヂャパン / アンド アイ ソー ヒム ゼア", "Tomoki", label="Q") +
  sl("I was really surprised / to see him again.", "本当におどろいたよ / また彼に会えて。", "アイ ワズ リーアリィ サプライズド / トゥ スィー ヒム アゲン", label="Q") +
  sl("He said, / \"When you get a chance to visit the U.S. again, / you can come and see me.\" / Then he gave me his e-mail address.", "彼は言ったんだ、 / 「またアメリカに来る機会があったら、 / 会いに来ていいよ」って。 / それからメールアドレスをくれたんだ。", "ヒー セッド / ウェン ユー ゲット ア チャンス トゥ ヴィズィット ザ ユーエス アゲン / ユー キャン カム アンド スィー ミー / ゼン ヒー ゲイヴ ミー ヒズ イーメイル アドレス") +
  sl("Wow!", "わあ！", "ワウ", "Alice") +
  sl("I've kept in touch with him / since then. / I send him an e-mail once a week.", "ずっと彼と連絡をとっているよ / そのときから。 / 週に1回メールを送っているんだ。", "アイヴ ケプト イン タッチ ウィズ ヒム / スィンス ゼン / アイ センド ヒム アン イーメイル ワンス ア ウィーク", "Tomoki") +
  sl("[[3:You had a wonderful experience in the U.S.]] / [[3:\"Konnichiwa\" created {{a friendship}}]] / [[3:{{between}} you and him!]]", "アメリカですばらしい経験をしたね。 / 「こんにちは」が友情を生んだんだね / あなたと彼の間に！", "ユー ハッド ア ワンダフル イクスピアリエンス イン ザ ユーエス / コンニチワ クリエイティッド ア フレンドシップ / ビトウィーン ユー アンド ヒム", "Alice", label="Q"))

no7 = qcard(1, "No.7", "各3点", "会話を聞いて、英語で答える",
 prob(TOMOKI) +
 pre("答えの文の<b>（　）の前後</b>を先に読む：(1) She（　）the man … was → <b>たずねた＋疑問詞</b>　(2) until Tomoki（　）the bus → <b>バスを～するまで</b>（過去形）　(3) created a（　）Tomoki and David → <b>名詞＋「～の間に」</b>") +
 SCRIPT7 +
 link(1, [("She（ ？ ）the man … was", "", "who is this man, Tomoki?", "この男の人はだれ？", "→", "答えの文", "放送")], cap="(1) 「だれか」をたずねた → asked who（間接疑問なので who the man was の語順）") +
 link(2, [("until Tomoki（ ？ ）the bus", "", "until I got off the bus", "ぼくがバスを降りるまで", "→", "答えの文", "放送")], cap="(2) 放送の I は答えの文では Tomoki") +
 link(3, [("created a（ ？ ）Tomoki and David", "", "\"Konnichiwa\" created a friendship between you and him", "あなたと彼の間に友情を生んだ", "→", "答えの文", "放送")], cap="(3) friendship ＋ between（～の間に）まで書く") +
 grp(ans("(1) asked who　(2) got off　(3) friendship between"),
     touan("この形で書けば各3点", "(1) She（ <span class='fill'>asked who</span> ）the man in the pictures was.<br>(2) They kept talking until Tomoki（ <span class='fill'>got off</span> ）the bus.<br>(3) … created a（ <span class='fill'>friendship between</span> ）Tomoki and David.")) +
 gen([("(1) asked who is", "asked who", "うしろに was があるので is はいらない"), ("(2) get off", "got off", "過去の話なので過去形"), ("(3) friendship", "friendship between", "（　）のあとが Tomoki and David なので between が必要")]))

D1 = dict(n=1, title="放送を聞いて答える問題", pt="28点", head=ASK1 + W1 + HOW1, qs=[no1, no2, no3, no4, no5, no6, no7])
