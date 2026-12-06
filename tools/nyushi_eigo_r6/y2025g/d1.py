# -*- coding: utf-8 -*-
from core import *

ASK1 = asklist([
    (1, "会話を聞いて、質問に合う絵を選ぶ（各2点）", "質問の疑問詞（Where／What time）と、答えになる語", "No.1〜3"),
    (4, "場面を聞いて、その人が言うせりふを選ぶ（各2点）", "最後の文（But …／She realizes …）", "No.4・5"),
    (6, "ALT のホワイト先生の話を聞いて、質問3つに答える（各3点）", "special の理由、博物館でできること、最後のまとめ", "No.6"),
    (7, "Tomoko と Jack の会話を聞いて、英語で答える（各3点）", "答えの文の（　）の前後の語を先に読む", "No.7"),
])

W1 = words([
    ("gym", "ヂム", "体育館"), ("after school", "アフタァ スクール", "放課後"), ("field trip", "フィールド トリップ", "校外学習"),
    ("leave the house", "リーヴ", "家を出る"), ("change trains", "チェインヂ", "乗りかえる"), ("the third stop", "サード", "3つ目の駅"),
    ("broken", "ブロウクン", "こわれた"), ("drive 人 there", "ドライヴ", "人をそこへ車で送る"), ("realize", "リーアライズ", "気づく"),
    ("left（leave）", "レフト", "置き忘れた"), ("school trip", "スクール トリップ", "修学旅行"), ("advice", "アドヴァイス", "アドバイス"),
    ("history museum", "ヒストリィ ミューズィアム", "歴史博物館"), ("tourist", "トゥアリスト", "観光客"), ("practice", "プラクティス", "練習する"),
    ("because of ～", "ビコーズ オヴ", "～のために"), ("move out", "ムーヴ アウト", "引っ越して出ていく"), ("present", "プレズント", "プレゼント"),
])

HOW1 = ('<div class="lead"><b>このプリントの使い方（大問1）</b>　放送台本は、英文の上に<span class="b">発音（カタカナ）</span>、下に日本語訳をのせています。'
        '<span class="mk" style="background:#FFF2A3">色のついたところ</span>が答えの根拠、<span class="r">赤い太字</span>が答えになる語です。音声はGトレの「リスニング台本（音声つき）」で聞けます。</div>')

no1 = qcard(1, "No.1", "2点", "会話を聞いて、絵を選ぶ（場所）",
 prob("Listen to each talk, and choose the best answer for each question.（会話と質問を聞いて、合う絵を A〜D から選ぶ）" + pic("y25g-no1.png", "115mm")) +
 pre("絵の4つを英語にしておく：A hospital（病院）　B gym（体育館）　C house（家）　D park（公園）") +
 lis("放送台本（No.1）",
  sl("Hi, Akira. / Can I talk to you now?", "こんにちは、アキラ。 / 今、話してもいい？", "ハイ アキラ / キャナイ トーク トゥ ユー ナウ", "Sara") +
  sl("Hi, Sara. / Sure. / What's up?", "やあ、サラ。 / いいよ。 / どうしたの？", "ハイ サラ / シュア / ワッツ アップ", "Akira") +
  sl("Well, I'm interested in basketball. / I heard / you are in the basketball club.", "ええと、バスケットボールに興味があるの。 / 聞いたよ / あなたはバスケ部だって。", "ウェル アイム インタレスティッド イン バスケットボール / アイ ハード / ユー アー イン ザ バスケットボール クラブ", "Sara") +
  sl("I want you to teach me basketball. / Do you have time?", "バスケを教えてほしいの。 / 時間ある？", "アイ ワンチュー トゥ ティーチ ミー バスケットボール / ドゥ ユー ハヴ タイム", "Sara") +
  hint("basketball club は「部活」。場所はまだ出てこない。") +
  sl("Of course. / [[1:Meet me in the {{gym}}]] / after school.", "もちろん。 / 体育館で会おう / 放課後に。", "オヴ コース / ミート ミー イン ザ ヂム / アフタァ スクール", "Akira") +
  sl("Question: / Where is Akira going to meet Sara?", "質問： / アキラはどこでサラと会うつもりですか。", "クウェスチョン / ウェア イズ アキラ ゴウイング トゥ ミート サラ", "質問")) +
 link(1, [("Where … meet Sara?", "どこで会う？", "Meet me in the gym", "体育館で会おう", "→", "質問", "放送")]) +
 bub("場所は <b>in のあと</b>（the gym）。basketball はバスケットボールの話で、会う場所ではない。") +
 ans("B") + pic("y25g-no1a.png", "95mm") +
 miss("basketball が何回も聞こえても、それは「何をするか」。<b>Where（どこ）</b>には場所の語 gym で答える。"))

no2 = qcard(1, "No.2", "2点", "会話を聞いて、絵を選ぶ（時刻）",
 prob("会話と質問を聞いて、合う時計を A〜D から選ぶ。" + pic("y25g-no2.png", "115mm")) +
 pre("時刻を英語にしておく：A four thirty　B five　C five thirty　D six") +
 lis("放送台本（No.2）",
  sl("Mom, / I need to get up early / for the field trip tomorrow.", "お母さん、 / 早く起きないといけないんだ / 明日は校外学習だから。", "マム / アイ ニード トゥ ゲタップ アーリィ / フォー ザ フィールド トリップ トゥマロウ", "Nick") +
  sl("What time will you get up, Nick? / Around five thirty?", "何時に起きるの、ニック？ / 5時半ごろ？", "ワット タイム ウィル ユー ゲタップ ニック / アラウンド ファイヴ サーティ", "Mom") +
  sl("Maybe that's too late. / [[2:I'm going to leave the house at {{six}},]] / so I'll get up at five.", "それだと遅すぎるかも。 / 6時に家を出るから、 / 5時に起きるよ。", "メイビー ザッツ トゥー レイト / アイム ゴウイング トゥ リーヴ ザ ハウス アット スィクス / ソウ アイル ゲタップ アット ファイヴ", "Nick") +
  sl("OK. / I have to get up / before four thirty.", "わかった。 / 私は起きないとね / 4時半より前に。", "オウケイ / アイ ハフトゥ ゲタップ / ビフォー フォー サーティ", "Mom") +
  sl("Question: / What time is Nick going to leave the house?", "質問： / ニックは何時に家を出るつもりですか。", "クウェスチョン / ワット タイム イズ ニック ゴウイング トゥ リーヴ ザ ハウス", "質問")) +
 link(2, [("What time … leave the house?", "何時に家を出る？", "leave the house at six", "6時に家を出る", "→", "質問", "放送")]) +
 bub("時刻が4つ出る。<b>何をする時刻か</b>をメモ：5:30＝お母さんの案、<b>6:00＝家を出る</b>、5:00＝起きる、4:30＝お母さんが起きる。") +
 ans("D") + pic("y25g-no2a.png", "95mm") +
 miss("最後に聞こえた four thirty や、起きる時刻 five にしない。質問の <b>leave the house</b> と同じ語のある文で決める。"))

no3 = qcard(1, "No.3", "2点", "会話を聞いて、地図の駅を選ぶ（道案内）",
 prob("会話と質問を聞いて、さくら駅の場所を地図の A〜D から選ぶ。" + pic("y25g-no3.png", "100mm")) +
 pre("地図を見て、今いる駅（Saitama Chuo Station）に指をおいておく。") +
 lis("放送台本（No.3）",
  sl("Excuse me, / could you tell me / how to get to Sakura Station?", "すみません、 / 教えていただけますか / さくら駅への行き方を。", "イクスキューズ ミー / クッジュー テル ミー / ハウ トゥ ゲット トゥ サクラ ステイション", "A") +
  sl("Sure. / We are at Saitama Chuo Station.", "いいですよ。 / ここはさいたま中央駅です。", "シュア / ウィ アー アット サイタマ チュウオウ ステイション", "B") +
  sl("From here, / [[3:take the Blue Line to Tsutsuji Station]] / and change trains there.", "ここから、 / 青線でつつじ駅まで行き、 / そこで乗りかえてください。", "フロム ヒア / テイク ザ ブルー ライン トゥ ツツジ ステイション / アンド チェインヂ トレインズ ゼア", "B") +
  sl("I see. / Which line should I take / from Tsutsuji Station?", "わかりました。 / 何線に乗ればいいですか / つつじ駅からは。", "アイ スィー / ウィッチ ライン シュッダイ テイク / フロム ツツジ ステイション", "A") +
  sl("[[3:Take the Purple Line.]] / [[3:Sakura Station is {{the third stop}}]] / from Tsutsuji Station.", "紫線に乗ってください。 / さくら駅は3つ目の駅です / つつじ駅から。", "テイク ザ パープル ライン / サクラ ステイション イズ ザ サード スタップ / フロム ツツジ ステイション", "B") +
  sl("Question: / Where is Sakura Station?", "質問： / さくら駅はどこですか。", "クウェスチョン / ウェア イズ サクラ ステイション", "質問")) +
 steps([("青線（Blue Line）でつつじ駅へ。", ""), ("つつじ駅で紫線（Purple Line）に乗りかえる。", ""), ("つつじ駅から<b>3つ目</b>（the third stop）の駅 → D。", "")], cap="指で地図をたどる") +
 ans("D") + pic("y25g-no3a.png", "100mm") +
 miss("紫線には、つつじ駅の左上（A のほう）にも駅がある。「3つ目」なので<b>駅が3つある右下の方向</b>。"))

no4 = qcard(1, "No.4", "2点", "場面を聞いて、その人のせりふを選ぶ（頼む）",
 prob("Listen to each situation, and choose the best answer for each question.（場面を聞いて、その人が言うせりふを選ぶ）<br><span class='en'>A Will you get the movie tickets?　B Don't buy a new bike.<br>C Can you take me to the theater?　D Meet my friends at the theater.</span>") +
 pre("選択肢4つを先に訳しておく：A 映画のチケットを買ってくれる？　B 新しい自転車を買わないで。　C 映画館に連れて行ってくれる？　D 映画館で友達に会って。") +
 lis("放送台本（No.4）",
  sl("Tomorrow afternoon, / Rachel is going to see a movie / with her friends.", "明日の午後、 / レイチェルは映画を見に行く予定です / 友達と。", "トゥマロウ アフタヌーン / レイチェル イズ ゴウイング トゥ スィー ア ムーヴィ / ウィズ ハー フレンズ", "放送") +
  sl("They are meeting at the theater / at two o'clock.", "映画館で待ち合わせています / 2時に。", "ゼイ アー ミーティング アット ザ スィアタァ / アット トゥー オクラック") +
  sl("[[4:But her bike is broken,]] / [[4:so she is going to ask her father]] / [[4:to {{drive her there}}.]]", "でも自転車がこわれているので、 / お父さんに頼むつもりです / そこまで車で送ってくれるよう。", "バット ハー バイク イズ ブロウクン / ソウ シー イズ ゴウイング トゥ アスク ハー ファーザァ / トゥ ドライヴ ハー ゼア") +
  sl("Question: / What will Rachel say / to her father?", "質問： / レイチェルは何と言うでしょうか / お父さんに。", "クウェスチョン / ワット ウィル レイチェル セイ / トゥ ハー ファーザァ", "質問")) +
 link(4, [("What will Rachel say to her father?", "お父さんに何と言う？", "ask her father to drive her there", "お父さんに映画館まで車で送ってと頼む", "→", "質問", "放送")]) +
 bub("<b>But のあと</b>がいちばん大事。drive her there（そこへ車で送る）＝ take me to the theater（映画館に連れて行く）の<b>言いかえ</b>。") +
 ans("C") +
 ox([("A", "映画のチケットを買ってくれる？", "×", "話", "チケットの話は出ない"), ("B", "新しい自転車を買わないで", "×", "話", "自転車を買う話は出ない"),
     ("C", "映画館に連れて行ってくれる？", "○", "○", "drive her there の言いかえ"), ("D", "映画館で友達に会って", "×", "人", "友達に会うのはレイチェル自身")]) +
 miss("bike が聞こえたから B、theater が聞こえたから D、にしない。<b>お父さんに頼むこと</b>で決める。"))

no5 = qcard(1, "No.5", "2点", "場面を聞いて、その人のせりふを選ぶ（忘れ物）",
 prob("<span class='en'>A Excuse me, is that your smartphone?　B Excuse me, how did you come here?<br>C Do you know where the police station is?　D What is my smartphone like?</span>") +
 pre("選択肢4つを先に訳しておく：A すみません、それはあなたのスマホですか？　B どうやってここに来ましたか？　C 交番はどこか知っていますか？　D 私のスマホはどんなもの？") +
 lis("放送台本（No.5）",
  sl("Meg is at a park / to walk her dog.", "メグは公園にいます / 犬の散歩で。", "メグ イズ アット ア パーク / トゥ ウォーク ハー ドッグ", "放送") +
  sl("She sees a man, / and he walks away / from the bench.", "男の人が見え、 / その人は歩いて離れていきます / ベンチから。", "シー スィーズ ア マン / アンド ヒー ウォークス アウェイ / フロム ザ ベンチ") +
  sl("[[5:She realizes]] / [[5:the man {{left his smartphone}} on the bench.]]", "メグは気づきます / その男の人がベンチにスマホを置き忘れたことに。", "シー リーアライズィズ / ザ マン レフト ヒズ スマートフォウン オン ザ ベンチ") +
  sl("Question: / What is Meg going to ask the man?", "質問： / メグは男の人に何とたずねるでしょうか。", "クウェスチョン / ワット イズ メグ ゴウイング トゥ アスク ザ マン", "質問")) +
 link(5, [("ask the man", "男の人に何とたずねる？", "the man left his smartphone", "男の人がスマホを置き忘れた", "→", "質問", "放送")]) +
 bub("left は leave（<b>置き忘れる</b>）の過去形。持ち主が目の前にいるので、まず「<b>それ、あなたのスマホですか？</b>」とたずねる。") +
 ans("A") +
 ox([("A", "それはあなたのスマホですか？", "○", "○", "left his smartphone → your smartphone"), ("B", "どうやってここに来ましたか？", "×", "話", "来た方法の話は出ない"),
     ("C", "交番はどこか知っていますか？", "×", "人", "持ち主が目の前にいる"), ("D", "私のスマホはどんなもの？", "×", "人", "スマホは男の人のもの")]) +
 miss("left を「左」と聞かない。ここでは leave（置き忘れる）の過去形。"))

WHITE = ("Listen to Ms. White. She's an ALT at a junior high school. Choose the best answer for questions 1, 2 and 3.<br>"
 "<span class='en'>(1) A Because the students will have the school trip.　B Because the students will go to Kyoto.　C Because the students will have an English class.　D Because the students will visit other countries.<br>"
 "(2) A They can get a lot of special advice about other countries.　B They will buy old money and cars there.　C They can learn about Japanese history there.　D They will find that the history museum is not in Tokyo.<br>"
 "(3) A To ask the tourists about Japanese history.　B To practice their English during the trip.　C To teach Japanese to a lot of tourists from other countries.　D To tell people where the students come from.</span>")

SCRIPT6 = lis("放送台本（No.6・ホワイト先生の話）",
  sl("Hello, everyone. / [[1:I know next month will be {{special}} for you.]]", "みなさん、こんにちは。 / 来月はみなさんにとって特別ですね。", "ハロウ エヴリワン / アイ ノウ ネクスト マンス ウィル ビー スペシャル フォー ユー", "White", label="Q") +
  sl("[[1:Are you ready / for the {{school trip}} to Tokyo?]]", "準備はできていますか / 東京への修学旅行の。", "アー ユー レディ / フォー ザ スクール トリップ トゥ トウキョウ", label="Q") +
  sl("Before you go, / I want to give you some advice.", "行く前に、 / アドバイスをしたいと思います。", "ビフォー ユー ゴウ / アイ ワントゥ ギヴ ユー サム アドヴァイス") +
  sl("There are a lot of wonderful places / to visit in Tokyo.", "すばらしい場所がたくさんあります / 東京には訪れるべき。", "ゼア アー ア ラット オヴ ワンダフル プレイスィズ / トゥ ヴィズィット イン トウキョウ") +
  sl("You should go to the history museum / that I talked about / in the last lesson.", "歴史博物館に行くといいですよ / 私が話した / 前の授業で。", "ユー シュッド ゴウ トゥ ザ ヒストリィ ミューズィアム / ザット アイ トークト アバウト / イン ザ ラスト レッスン") +
  sl("You can see many things / from Japanese history, / for example, / old money, toys, cars and planes.", "たくさんのものが見られます / 日本の歴史の、 / たとえば、 / 昔のお金、おもちゃ、車、飛行機です。", "ユー キャン スィー メニィ スィングズ / フロム ジャパニーズ ヒストリィ / フォー イグザンプル / オウルド マニィ トイズ カーズ アンド プレインズ") +
  sl("I'm sure / you will have a good time there / [[2:because you can {{learn about Japanese history}}.]]", "きっと / そこで楽しめると思います / 日本の歴史について学べるので。", "アイム シュア / ユー ウィル ハヴ ア グッド タイム ゼア / ビコーズ ユー キャン ラーン アバウト ジャパニーズ ヒストリィ", label="Q") +
  sl("In Tokyo, / you can see a lot of tourists / from other countries.", "東京では、 / たくさんの観光客を見かけます / 外国からの。", "イン トウキョウ / ユー キャン スィー ア ラット オヴ トゥアリスツ / フロム アザァ カントリィズ") +
  sl("I think / some of the English expressions / you learned in my class / will help you / when you talk with them.", "思います / 英語の表現のいくつかが / 私の授業で習った / 役立つと / 彼らと話すときに。", "アイ スィンク / サム オヴ ズィ イングリッシュ イクスプレッションズ / ユー ラーンド イン マイ クラス / ウィル ヘルプ ユー / ウェン ユー トーク ウィズ ゼム") +
  sl("You can start with / \"Hi, how are you?\" / or \"Excuse me, where are you from?\" / Then, you can ask about their plans.", "～から始めるといいです / 「こんにちは、お元気ですか？」 / や「すみません、どちらから来ましたか？」。 / それから、予定をたずねてみましょう。", "ユー キャン スタート ウィズ / ハイ ハウ アー ユー / オア イクスキューズ ミー ウェア アー ユー フラム / ゼン ユー キャン アスク アバウト ゼア プランズ") +
  sl("[[3:I think your school trip will be]] / [[3:{{a good chance to practice your English}}.]] / Just enjoy using English. / You can do it.", "修学旅行は～になると思います / 英語を練習するよいチャンスに。 / とにかく英語を使うことを楽しんで。 / あなたたちならできます。", "アイ スィンク ユア スクール トリップ ウィル ビー / ア グッド チャンス トゥ プラクティス ユア イングリッシュ / ヂャスト エンヂョイ ユーズィング イングリッシュ / ユー キャン ドゥ イット", label="Q") +
  sl("Question 1: / Why will next month be special?", "質問1： / 来月はなぜ特別なのですか。", "クウェスチョン ワン / ワイ ウィル ネクスト マンス ビー スペシャル", "質問") +
  sl("Question 2: / What can the students do / in the history museum?", "質問2： / 生徒たちは何ができますか / 歴史博物館で。", "クウェスチョン トゥー / ワット キャン ザ ステューデンツ ドゥ / イン ザ ヒストリィ ミューズィアム") +
  sl("Question 3: / What is Ms. White's advice / to the students?", "質問3： / ホワイト先生のアドバイスは何ですか / 生徒たちへの。", "クウェスチョン スリー / ワット イズ ミズ ホワイツ アドヴァイス / トゥ ザ ステューデンツ"))

no6 = qcard(1, "No.6", "各3点", "先生の話を聞いて、3つの質問に答える",
 prob(WHITE) +
 pre("選択肢を先に読んで、(1)は<b>特別な理由</b>、(2)は<b>博物館でできること</b>、(3)は<b>先生のアドバイス</b>が聞かれると予想しておく（質問は最後に流れる）。") +
 SCRIPT6 +
 '<div class="two">' +
 link(1, [("Q1 Why … special?", "来月はなぜ特別？", "the school trip to Tokyo", "東京への修学旅行", "→", "質問", "放送")], cap="(1) special のすぐあとの文") +
 link(2, [("Q2 What … in the history museum?", "博物館で何ができる？", "you can learn about Japanese history", "日本の歴史を学べる", "→", "質問", "放送")], cap="(2) can のあとがすること") +
 '</div>' +
 link(3, [("Q3 Ms. White's advice", "先生のアドバイスは？", "a good chance to practice your English", "英語を練習するよいチャンス", "→", "質問", "放送")], cap="(3) 最後のまとめ（I think …）") +
 ans("(1) A　(2) C　(3) B") +
 ox([("(1) A", "修学旅行があるから", "○", "○", "the school trip to Tokyo"), ("(1) B", "京都へ行くから", "×", "ない", "行き先は Tokyo"), ("(1) C", "英語の授業があるから", "×", "話", "特別な理由ではない"), ("(1) D", "外国を訪れるから", "×", "ない", "外国へは行かない"),
     ("(2) A", "外国についての特別なアドバイス", "×", "話", "博物館でのことではない"), ("(2) B", "昔のお金や車を買う", "×", "逆", "see（見る）であって buy（買う）ではない"), ("(2) C", "日本の歴史を学べる", "○", "○", "learn about Japanese history"), ("(2) D", "博物館は東京にない", "×", "ない", "そうは言っていない"),
     ("(3) A", "観光客に日本の歴史をたずねる", "×", "話", "歴史は博物館の話"), ("(3) B", "旅行中に英語を練習する", "○", "○", "a good chance to practice your English"), ("(3) C", "観光客に日本語を教える", "×", "逆", "使うのは英語"), ("(3) D", "自分たちの出身を伝える", "×", "人", "where are you from? は相手にたずねる例")]) +
 miss("(2) old money, cars が聞こえても「買う」とは言っていない。(3) where are you from? は<b>相手に</b>たずねる言葉。"))

TOMOKO = ("Listen to the talk between Tomoko and Jack, a student from Canada, and read the questions. Then write the answer in English.<br>"
 "<span class='en'>(1) When did Tomoko go to Nagano? → She went there（　　　）.<br>"
 "(2) Why did Tomoko's family move out from her grandfather's house? → Because of her（　　　）.<br>"
 "(3) What will Tomoko do for her grandfather? → She will give her grandfather a（　　　）.</span>")

SCRIPT7 = lis("放送台本（No.7・Tomoko と Jack の会話）",
  sl("Hi, Jack. / Look at this.", "こんにちは、ジャック。 / これを見て。", "ハイ ヂャック / ルック アット ズィス", "Tomoko") +
  sl("Oh, / is that a new watch?", "おお、 / それは新しい腕時計？", "オウ / イズ ザット ア ニュー ワッチ", "Jack") +
  sl("Yes. That's right. / This is my birthday present / from my grandfather.", "うん、そうなの。 / これは誕生日プレゼントなの / おじいちゃんからの。", "イエス ザッツ ライト / ズィス イズ マイ バースデイ プレズント / フラム マイ グランドファーザァ", "Tomoko") +
  sl("That's such a nice watch, Tomoko. / Your grandfather is so nice.", "すごくすてきな腕時計だね、トモコ。 / おじいさん、とても優しいね。", "ザッツ サッチ ア ナイス ワッチ トモコ / ユア グランドファーザァ イズ ソウ ナイス", "Jack") +
  sl("Yes, he is. / [[1:{{Last weekend}}, my family went to Nagano]] / to see my grandfather.", "うん。 / 先週末、家族で長野へ行ったの / おじいちゃんに会いに。", "イエス ヒー イズ / ラスト ウィーケンド マイ ファミリィ ウェント トゥ ナガノ / トゥ スィー マイ グランドファーザァ", "Tomoko", label="Q") +
  sl("When I was younger, / my family lived with him. / [[2:But because of my {{father's job}},]] / [[2:we moved out.]]", "小さいころは、 / 家族でおじいちゃんと住んでいたの。 / でも父の仕事の都合で、 / 引っ越したんだ。", "ウェン アイ ワズ ヤンガァ / マイ ファミリィ リヴド ウィズ ヒム / バット ビコーズ オヴ マイ ファーザァズ ヂャブ / ウィ ムーヴド アウト", label="Q") +
  sl("Actually, I didn't see him / for several years. / So, I was happy / to see him again.", "実は、おじいちゃんに会っていなかったの / 何年も。 / だから、うれしかった / また会えて。", "アクチュアリィ アイ ディドゥント スィー ヒム / フォー セヴラル イヤァズ / ソウ アイ ワズ ハピィ / トゥ スィー ヒム アゲン") +
  sl("That sounds great. / How did you spend the time / in Nagano last weekend?", "それはいいね。 / どう過ごしたの / 先週末の長野では？", "ザット サウンズ グレイト / ハウ ディッジュー スペンド ザ タイム / イン ナガノ ラスト ウィーケンド", "Jack") +
  sl("Well, we went to his house / and had lunch together. / He made a lot of nice dishes for us.", "ええと、おじいちゃんの家に行って / いっしょにお昼を食べたよ。 / おいしい料理をたくさん作ってくれたの。", "ウェル ウィ ウェント トゥ ヒズ ハウス / アンド ハッド ランチ トゥゲザァ / ヒー メイド ア ラット オヴ ナイス ディッシズ フォー アス", "Tomoko") +
  sl("We also visited some famous places / with him after lunch. / Then, he bought me this nice watch. / I had a really good time with him.", "有名な場所にも行ったよ / お昼のあと、おじいちゃんと。 / それから、このすてきな腕時計を買ってくれたの。 / 本当に楽しかった。", "ウィ オールソウ ヴィズィティッド サム フェイマス プレイスィズ / ウィズ ヒム アフタァ ランチ / ゼン ヒー ボート ミー ズィス ナイス ワッチ / アイ ハッド ア リーアリィ グッド タイム ウィズ ヒム") +
  sl("That's great. / [[3:You should give a nice {{present}} to your grandfather]] / if he comes to see you.", "よかったね。 / おじいさんにすてきなプレゼントをあげるといいよ / 会いに来てくれたら。", "ザッツ グレイト / ユー シュッド ギヴ ア ナイス プレズント トゥ ユア グランドファーザァ / イフ ヒー カムズ トゥ スィー ユー", "Jack", label="Q") +
  sl("That's a good idea. / [[3:I'll do that.]]", "いい考えだね。 / そうする。", "ザッツ ア グッド アイディーア / アイル ドゥ ザット", "Tomoko", label="Q") +
  hint("I'll do that.（そうする）＝ Jack が言った「プレゼントをあげる」こと。") +
  sl("Question 1: / When did Tomoko go to Nagano?", "質問1： / トモコはいつ長野へ行きましたか。", "クウェスチョン ワン / ウェン ディド トモコ ゴウ トゥ ナガノ", "質問") +
  sl("Question 2: / Why did Tomoko's family move out / from her grandfather's house?", "質問2： / トモコの家族はなぜ引っ越したのですか / おじいさんの家から。", "クウェスチョン トゥー / ワイ ディド トモコズ ファミリィ ムーヴ アウト / フラム ハー グランドファーザァズ ハウス") +
  sl("Question 3: / What will Tomoko do / for her grandfather?", "質問3： / トモコは何をするでしょうか / おじいさんのために。", "クウェスチョン スリー / ワット ウィル トモコ ドゥ / フォー ハー グランドファーザァ"))

no7 = qcard(1, "No.7", "各3点", "会話を聞いて、英語で答える",
 prob(TOMOKO) +
 pre("答えの文の<b>（　）の前後</b>を先に読む：(1) went there（　）→ <b>いつ</b>　(2) Because of her（　）→ <b>理由（名詞）</b>　(3) give her grandfather a（　）→ <b>あげる物（1つ）</b>") +
 SCRIPT7 +
 link(1, [("She went there（ いつ ）", "", "Last weekend, my family went to Nagano", "先週末、長野へ行った", "→", "答えの文", "放送")], cap="(1) When → 時を表す語。weekend まで書く") +
 link(2, [("Because of her（ 名詞 ）", "彼女の～のために", "because of my father's job", "父の仕事のために", "→", "答えの文", "放送")], cap="(2) 放送の my は答えの文では her。father's（～の）を忘れない") +
 link(3, [("give her grandfather a（ ？ ）", "おじいさんに何をあげる？", "You should give a nice present … / I'll do that.", "プレゼントをあげるといい／そうする", "→", "答えの文", "放送")], cap="(3) do that ＝ プレゼントをあげること") +
 grp(ans("(1) last weekend　(2) father's job　(3) present"),
     touan("この形で書けば各3点", "(1) She went there（ <span class='fill'>last weekend</span> ）.<br>(2) Because of her（ <span class='fill'>father's job</span> ）.<br>(3) She will give her grandfather a（ <span class='fill'>present</span> ）.")) +
 gen([("(1) last week", "last weekend", "week（週）と weekend（週末）はちがう"), ("(2) father job", "father's job", "「父の」は father's"), ("(3) presents", "present", "a のあとは1つ（s をつけない）")]))

D1 = dict(n=1, title="放送を聞いて答える問題", pt="28点", head=ASK1 + W1 + HOW1, qs=[no1, no2, no3, no4, no5, no6, no7])
