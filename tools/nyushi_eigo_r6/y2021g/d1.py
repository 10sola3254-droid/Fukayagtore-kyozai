# -*- coding: utf-8 -*-
# 講師デスクのリスニング台本ページから listen2d1.py で作成（listen_g.html）
from core import *

ASK1 = asklist([
    (1, "会話を聞いて、質問に合う答え（絵）を選ぶ（各2点）", "質問の Which／What／Where と、答えになる語", "No.1〜3"),
    (4, "場面を聞いて、その人が言うせりふを選ぶ（各2点）", "場面の最後の文（したいこと・こまっていること）", "No.4・5"),
    (6, "おかし屋さんの紹介を聞いて、質問3つに答える（各3点）", "場所、イベントの日数（きのう〜明日）、本当のこと", "No.6"),
    (7, "2人の会話を聞いて、英語で答える（各3点）", "答えの文の（　）の前後の語を先に読む", "No.7"),
])

W1 = words([('museum', '', '博物館'), ('How can I get there?', '', 'どうやって行けますか'), ('by bike', '', '自転車で'), ('on the way to 〜', '', '〜へ行くとちゅう'), ('put', '', '置く'), ('corner', '', 'すみ'), ('by 〜', '', '〜のそばに'), ('plant', '', '植物'), ('have just 〜', '', 'ちょうど〜したところ'), ('thirsty', '', 'のどがかわいた'), ('something to drink', '', '何か飲み物'), ('the way to 〜', '', '〜への道'), ('decide to 〜', '', '〜することに決める'), ('take 人 to 〜', '', '人を〜へ連れて行く'), ('candy shop', '', 'おかし屋'), ('shopping street', '', '商店街'), ('sell', '', '売る'), ('made from 〜', '', '〜でできた'), ('especially', '', 'とくに'), ('training', '', '訓練'), ('by hand', '', '手で')])

HOW1 = ('<div class="lead"><b>このプリントの使い方（大問1）</b>　放送台本は、英文の上に<span class="b">発音（カタカナ）</span>、下に日本語訳をのせています。'
        '<span class="mk" style="background:#FFF2A3">色のついたところ</span>が答えの根拠、<span class="r">赤い太字</span>が答えになる語です。</div>')

no1 = qcard(1, "No.1", "2点", "会話を聞いて、絵を選ぶ",
 prob("Listen to each talk, and choose the best answer for each question.（会話と質問を聞いて、答えを A〜D から選ぶ）" + pic('y21-no1.png', "115mm") + "") +
 lis("放送台本（No.1）",
  sl('Hi, Bill. I went to the car museum and saw many cars last week.', 'こんにちは、ビル。先週、車の博物館に行ってたくさんの車を見たよ。', 'ハイ ビル アイ ウェント トゥ ザ カー ミュージーアム アンド ソー メニィ カーズ ラスト ウィーク', 'Mary') +
  sl('Oh, really? I love cars, Mary. I want to go there, too. How can I get there?', 'へえ、本当？ぼくは車が大好きなんだ、メアリー。ぼくも行きたいな。どうやって行けるの？', 'オウ リアリー アイ ラヴ カーズ メアリー アイ ワント トゥ ゴウ ゼア トゥー ハウ キャン アイ ゲット ゼア', 'Bill') +
  sl('You can take a bus from the station. But [[1:I {{went there by bike}}.]]', '駅からバスに乗れるよ。でも私は自転車で行ったよ。', 'ユー キャン テイク ア バス フロム ザ ステイション バット アイ ウェント ゼア バイ バイク', 'Mary') +
  sl('OK. Thanks.', 'わかった。ありがとう。', 'オウケイ サンクス', 'Bill') +
  sl('Question: How did Mary go to the museum?', '質問：メアリーはどうやって博物館へ行きましたか。', 'クエスチョン ハウ ディッド メアリー ゴウ トゥ ザ ミュージーアム', '質問')) +
 bub('メアリーは I went there by bike. と言っている。\u3000自転車 → D') +
 ans('D') +
 miss('「バスに乗れるよ」はビルへのアドバイス。B はひっかけ。'))

no2 = qcard(2, "No.2", "2点", "会話を聞いて、場所の絵を選ぶ",
 prob("Listen to each talk, and choose the best answer for each question.（会話と質問を聞いて、答えを A〜D から選ぶ）" + pic('y21-no2.png', "115mm") + "") +
 lis("放送台本（No.2）",
  sl('[[1:I saw Kevin {{yesterday}}]] when I was walking on the way to a hamburger shop. [[1:He was {{practicing soccer}}.]]', 'きのう、ハンバーガー店へ歩いて行くとちゅうでケビンを見たよ。サッカーの練習をしていたよ。', 'アイ ソー ケヴィン イエスタデイ ウェン アイ ワズ ウォーキング オン ザ ウェイ トゥ ア ハンバーガー ショップ ヒー ワズ プラクティスィング サッカー', 'A') +
  sl('He is good at baseball, too, right?', '彼は野球も得意だよね？', 'ヒー イズ グッド アット ベイスボール トゥー ライト', 'B') +
  sl('Yes, he is. Look, Kevin is over there.', 'うん。見て、ケビンがあそこにいるよ。', 'イエス ヒー イズ ルック ケヴィン イズ オウヴァー ゼア', 'A') +
  sl('Oh, he is walking with his dog today.', 'あ、今日は犬と散歩しているね。', 'オウ ヒー イズ ウォーキング ウィズ ヒズ ドッグ トゥデイ', 'B') +
  sl('Question: What was Kevin doing yesterday?', '質問：ケビンはきのう何をしていましたか。', 'クエスチョン ワット ワズ ケヴィン ドゥーイング イエスタデイ', '質問')) +
 bub('きのう → He was practicing soccer.\u3000サッカーをしている B') +
 ans('B') +
 miss('犬の散歩（D）は「今日」のこと。いつのことかを聞きわける。'))

no3 = qcard(3, "No.3", "2点", "会話を聞いて、絵を選ぶ",
 prob("Listen to each talk, and choose the best answer for each question.（会話と質問を聞いて、答えを A〜D から選ぶ）" + pic('y21-no3.png', "115mm") + "") +
 lis("放送台本（No.3）",
  sl('Judy, where do you want to put your new desk?', 'ジュディ、新しい机をどこに置きたいの？', 'ジューディ ウェア ドゥ ユー ワント トゥ プット ユア ニュー デスク', 'A') +
  sl('[[1:I want to put it {{in the corner by the window}}.]]', '窓のそばのすみに置きたいの。', 'アイ ワント トゥ プット イット イン ザ コーナー バイ ザ ウィンドウ', 'Judy') +
  sl('Oh, you want to put it by the bed?', 'ああ、ベッドのそばに置きたいの？', 'オウ ユー ワント トゥ プット イット バイ ザ ベッド', 'A') +
  sl('[[1:No. There {{by the plant}}.]]', 'ちがうの。あそこ、植物のそばよ。', 'ナンバー ゼア バイ ザ プラント', 'Judy') +
  sl('Question: Where does Judy want to put her desk?', '質問：ジュディは机をどこに置きたいですか。', 'クエスチョン ウェア ダズ ジューディ ワント トゥ プット ハー デスク', '質問')) +
 bub('窓のそばのすみ ＋ ベッドのそばではない ＋ 植物のそば。\u3000すべて合うのは B') +
 ans('B') +
 miss('A は窓のそばだがベッドのそば。No. と言っている。'))

no4 = qcard(4, "No.4", "2点", "場面を聞いて、せりふを選ぶ",
 prob("Listen to each situation, and choose the best answer for each question.（場面を聞いて、その人が言うせりふを選ぶ）<br><span class='en'>A Here you are.　B Thanks.　C You, too.　D Give me some water, please.</span>") +
 lis("放送台本（No.4）",
  sl('Peter has just come home by bike.', 'ピーターは自転車でちょうど帰ってきました。', 'ピーター ハズ ジャスト カム ホウム バイ バイク', '放送') +
  sl('He is really thirsty and asks his mother to give him something to drink.', 'とてものどがかわいていて、お母さんに何か飲み物をくれるよう頼みます。', 'ヒー イズ リアリー サースティ アンド アスクス ヒズ マザー トゥ ギヴ ヒム サムスィング トゥ ドリンク', '放送') +
  sl('[[1:She {{gives him some water}}.]]', 'お母さんは彼に水をあげます。', 'シー ギヴズ ヒム サム ウォーター', '放送') +
  sl("Question: What will Peter's mother say to him?", '質問：ピーターのお母さんは彼に何と言うでしょう。', 'クエスチョン ワット ウィル ピーターズ マザー セイ トゥ ヒム', '質問')) +
 bub('お母さんが水をわたす場面。\u3000物をわたすときの決まり文句 A「はい、どうぞ」') +
 ans('A') +
 miss('D「水をちょうだい」はピーターが言うこと。'))

no5 = qcard(5, "No.5", "2点", "場面を聞いて、せりふを選ぶ",
 prob("Listen to each situation, and choose the best answer for each question.（場面を聞いて、その人が言うせりふを選ぶ）<br><span class='en'>A Sorry, I don’t know.　B You should go alone.　C I will go with you.　D Will you change trains at the station?</span>") +
 lis("放送台本（No.5）",
  sl('Emi is walking on the street.', 'エミは通りを歩いています。', 'エミ イズ ウォーキング オン ザ ストリート', '放送') +
  sl('A woman asks her the way to the station.', '女の人がエミに駅への道をたずねます。', 'ア ウーマン アスクス ハー ザ ウェイ トゥ ザ ステイション', '放送') +
  sl('[[1:Emi is also going there, so Emi has decided to {{take the woman to the station}}.]]', 'エミもそこへ行くところなので、女の人を駅へ連れて行くことにしました。', 'エミ イズ オールソウ ゴウイング ゼア ソウ エミ ハズ ディサイディド トゥ テイク ザ ウーマン トゥ ザ ステイション', '放送') +
  sl('Question: What will Emi say to the woman?', '質問：エミは女の人に何と言うでしょう。', 'クエスチョン ワット ウィル エミ セイ トゥ ザ ウーマン', '質問')) +
 bub('エミも駅へ行くので、女の人を連れて行く。\u3000C「いっしょに行きますよ」') +
 ans('C') +
 miss('B「ひとりで行くべきです」は反対の意味。'))

no6 = qcard(6, "No.6", "各3点", "おかし屋さんの紹介を聞いて、質問3つに答える",
 prob("Listen to the talk about a new candy shop, Sweet Saitama, and choose the best answer for questions 1, 2 and 3.（新しいおかし屋さんの話を聞いて、質問1〜3の答えを選ぶ）<br><b>(1)</b> <span class='en'>Question 1<br>A On the shopping street near Keyaki Station.　B In the soccer stadium.　C In the building of Keyaki Station.　D On the way to a flower shop.</span><br><b>(2)</b> <span class='en'>Question 2<br>A One day.　B Two days.　C Three days.　D Four days.</span><br><b>(3)</b> <span class='en'>Question 3<br>A The new candy shop sells flowers from other countries.　B The new candy shop opens at seven a.m.　C The special ice cream is the most popular at the new candy shop.　D The new candy shop is closed on Mondays and Tuesdays.</span>") +
 lis("放送台本（No.6）",
  sl('[[1:A new candy shop, Sweet Saitama, just opened yesterday {{on the shopping street near Keyaki Station}}.]]', '新しいおかし屋さん「スイートサイタマ」が、きのう、けやき駅の近くの商店街にオープンしたばかりです。', 'ア ニュー キャンディ ショップ スウィート サイタマ ジャスト オウプンド イエスタデイ オン ザ シャッピング ストリート ニア ケヤキ ステイション', '放送', label="Q") +
  sl('It is on the way to the soccer stadium.', 'サッカースタジアムへ行くとちゅうにあります。', 'イット イズ オン ザ ウェイ トゥ ザ サッカー ステイディアム', '放送', label="Q") +
  sl('The shop sells things like candy, chocolate, and ice cream from many countries.', '店では、いろいろな国のキャンディー、チョコレート、アイスクリームなどを売っています。', 'ザ ショップ セルズ スィングズ ライク キャンディ チョコレット アンド アイス クリーム フロム メニィ カントリィズ', '放送', label="Q") +
  sl('The flowers made from candy are especially popular.', 'キャンディーでできた花がとくに人気です。', 'ザ フラワーズ メイド フロム キャンディ アー イスペシャリー ポピュラー', '放送', label="Q") +
  sl('The people working at the shop had training. They can make them by hand.', '店で働く人たちは訓練を受けました。手で花を作ることができます。', 'ザ ピープル ワーキング アット ザ ショップ ハッド トレイニング ゼイ キャン メイク ゼム バイ ハンド', '放送', label="Q") +
  sl('You can see their work through the window of the shop from eleven a.m. to three p.m.', '午前11時から午後3時まで、店の窓から作業を見ることができます。', 'ユー キャン スィー ゼア ワーク スルー ザ ウィンドウ オヴ ザ ショップ フロム イレヴン エイエム トゥ スリー ピーエム', '放送', label="Q") +
  sl('[[2:They started a special opening event {{yesterday}}]], so a lot of people are at the shop today.', 'きのう特別オープンイベントを始めたので、今日はたくさんの人が店にいます。', 'ゼイ スターティド ア スペシャル オウプニング イヴェント イエスタデイ ソウ ア ロット オヴ ピープル アー アット ザ ショップ トゥデイ', '放送', label="Q") +
  sl('If you buy something at the shop, you can get a piece of chocolate as a present.', '店で何か買うと、プレゼントとしてチョコレートを1つもらえます。', 'イフ ユー バイ サムスィング アット ザ ショップ ユー キャン ゲット ア ピース オヴ チョコレット アズ ア プレズント', '放送', label="Q") +
  sl('[[This event finishes {{tomorrow}}.]]', 'このイベントは明日終わります。', 'ズィス イヴェント フィニッシズ トゥモロウ', '放送', label="Q") +
  sl('[[3:The shop is open {{from Wednesday to Sunday}}]], from ten a.m. to seven p.m.', '店は水曜日から日曜日まで、午前10時から午後7時まで開いています。', 'ザ ショップ イズ オウプン フロム ウェンズデイ トゥ サンデイ フロム テン エイエム トゥ セヴン ピーエム', '放送', label="Q") +
  sl('Visit Sweet Saitama for a sweet time.', 'あまい時間をすごしにスイートサイタマへどうぞ。', 'ヴィズィット スウィート サイタマ フォー ア スウィート タイム', '放送', label="Q") +
  sl('Question 1: Where is the new candy shop?', '質問1：新しいおかし屋はどこにありますか。', 'クエスチョン ウェア イズ ザ ニュー キャンディ ショップ', '質問', label="Q") +
  sl('Question 2: How many days is the special opening event for?', '質問2：特別オープンイベントは何日間ですか。', 'クエスチョン ハウ メニィ デイズ イズ ザ スペシャル オウプニング イヴェント フォー', '質問', label="Q") +
  sl('Question 3: Which is true about the new candy shop?', '質問3：新しいおかし屋について正しいものはどれですか。', 'クエスチョン ウィッチ イズ トゥルー アバウト ザ ニュー キャンディ ショップ', '質問', label="Q")) +
 bub('<b>(1)</b> on the shopping street near Keyaki Station → A') +
 bub('<b>(2)</b> きのう始まる → 今日 → 明日終わる ＝ 3日間') +
 bub('<b>(3)</b> 水曜〜日曜に開いている → 月・火は休み D') +
 ans('(1) A\u3000(2) C\u3000(3) D') +
 miss('スタジアムへ行く「とちゅう」にある。スタジアムの中ではない。<br>人気なのは「キャンディーの花」。開店は午前10時。'))

no7 = qcard(7, "No.7", "各3点", "会話を聞いて、英語で答える",
 prob("Listen to the talk between Miho and Mr. Ford, an ALT from London, and read the questions. Then write the answer in English for questions 1, 2 and 3.（ミホとフォード先生の会話を聞いて、質問1〜3に英語で答える）<br><b>(1)</b> <span class='en'>Question 1: When is Mr. Ford happy?<br>Answer: He is happy when students ( ) him in English.</span><br><b>(2)</b> <span class='en'>Question 2: Where does Mr. Ford often go to enjoy bird watching in Japan?<br>Answer: He goes to the ( ) near his house.</span><br><b>(3)</b> <span class='en'>Question 3: What did Mr. Ford want to be when he was a junior high school student?<br>Answer: He wanted to be ( ).</span>") +
 lis("放送台本（No.7）",
  sl("Excuse me, Mr. Ford. May I ask you some questions for the school newspaper? I'm going to write about you.", 'すみません、フォード先生。学校新聞のためにいくつか質問してもいいですか。先生のことを書くつもりです。', 'イクスキューズ ミー ミスター フォード メイ アイ アスク ユー サム クエスチョンズ フォー ザ スクール ニューズペイパー アイム ゴウイング トゥ ライト アバウト ユー', 'Miho', label="Q") +
  sl('Of course, Miho.', 'もちろんだよ、ミホ。', 'オヴ コース ミホ', 'Mr. Ford', label="Q") +
  sl('Thanks. Do you enjoy teaching English here?', 'ありがとうございます。ここで英語を教えるのは楽しいですか。', 'サンクス ドゥ ユー エンジョイ ティーチング イングリッシュ ヒア', 'Miho', label="Q") +
  sl("Yes. [[1:I'm happy when {{students talk to me}} in English.]]", 'うん。生徒が英語で話しかけてくれるとうれしいよ。', 'イエス アイム ハピー ウェン ステューデンツ トーク トゥ ミー イン イングリッシュ', 'Mr. Ford', label="Q") +
  sl('I also enjoy talking with you in English. What do you like to do on weekends?', '私も先生と英語で話すのが楽しいです。週末は何をするのが好きですか。', 'アイ オールソウ エンジョイ トーキング ウィズ ユー イン イングリッシュ ワット ドゥ ユー ライク トゥ ドゥ オン ウィークエンズ', 'Miho', label="Q") +
  sl('I really like bird watching. When I was in London, many birds flew into my garden, and I enjoyed watching them.', 'バードウォッチングが大好きなんだ。ロンドンにいたとき、たくさんの鳥が庭に飛んできて、見るのを楽しんだよ。', 'アイ リアリー ライク バード ワッチング ウェン アイ ワズ イン ランドン メニィ バーズ フルー イントゥ マイ ガーデン アンド アイ エンジョイド ワッチング ゼム', 'Mr. Ford', label="Q") +
  sl('Do you enjoy bird watching in Japan?', '日本でもバードウォッチングを楽しんでいますか。', 'ドゥ ユー エンジョイ バード ワッチング イン ジャパン', 'Miho', label="Q") +
  sl("Yes. [[2:I often go bird watching at the {{lake near my house}}.]] There are many kinds of birds. I always take a lot of pictures of them there. It's very interesting.", 'うん。家の近くの湖によくバードウォッチングに行くよ。いろいろな種類の鳥がいるんだ。いつもそこでたくさん写真をとるよ。とてもおもしろいよ。', 'イエス アイ オーフン ゴウ バード ワッチング アット ザ レイク ニア マイ ハウス ゼア アー メニィ カインズ オヴ バーズ アイ オールウェイズ テイク ア ロット オヴ ピクチャーズ オヴ ゼム ゼア イッツ ヴェリー インタレスティング', 'Mr. Ford', label="Q") +
  sl('That sounds fun. By the way, what did you want to be when you were a junior high school student?', '楽しそうですね。ところで、中学生のときは何になりたかったですか。', 'ザット サウンズ ファン バイ ザ ウェイ ワット ディッド ユー ワント トゥ ビー ウェン ユー ワー ア ジュニア ハイ スクール ステューデント', 'Miho', label="Q") +
  sl('Well, [[3:I wanted to be {{a doctor}}, then.]] But when I was a high school student, I had a wonderful teacher, so I wanted to be a teacher like him.', 'そうだね、そのころは医者になりたかったんだ。でも高校生のとき、すばらしい先生に出会って、その先生のような教師になりたいと思ったんだ。', 'ウェル アイ ワンティッド トゥ ビー ア ダクター ゼン バット ウェン アイ ワズ ア ハイ スクール ステューデント アイ ハッド ア ワンダフル ティーチャー ソウ アイ ワンティッド トゥ ビー ア ティーチャー ライク ヒム', 'Mr. Ford', label="Q") +
  sl("Oh, really? Thank you very much. I'll be able to write a good story.", 'そうなんですか。ありがとうございました。いい記事が書けそうです。', 'オウ リアリー サンク ユー ヴェリー マッチ アイル ビー エイブル トゥ ライト ア グッド ストーリィ', 'Miho', label="Q")) +
 bub('<b>(1)</b> I’m happy when students talk to me in English. → me を him にかえる') +
 bub('<b>(2)</b> I often go bird watching at the lake near my house.') +
 bub('<b>(3)</b> I wanted to be a doctor, then.（then＝中学生のころ）') +
 ans('(1) talk to\u3000(2) lake\u3000(3) a doctor') +
 "")

D1 = dict(n=1, title="放送を聞いて答える問題", pt="28点", head=ASK1 + W1 + HOW1, qs=[no1, no2, no3, no4, no5, no6, no7])
