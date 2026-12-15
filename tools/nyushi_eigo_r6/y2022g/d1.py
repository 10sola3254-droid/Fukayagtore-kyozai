# -*- coding: utf-8 -*-
# 講師デスクのリスニング台本ページから listen2d1.py で作成（listen_g.html）
from core import *

ASK1 = asklist([
    (1, "会話を聞いて、質問に合う答え（絵）を選ぶ（各2点）", "質問の Which／What／Where と、答えになる語", "No.1〜3"),
    (4, "場面を聞いて、その人が言うせりふを選ぶ（各2点）", "場面の最後の文（したいこと・こまっていること）", "No.4・5"),
    (6, "ツアーガイドの話を聞いて、質問3つに答える（各3点）", "いちばん人気、時こく（今＋何分）、本当のこと", "No.6"),
    (7, "2人の会話を聞いて、英語で答える（各3点）", "答えの文の（　）の前後の語を先に読む", "No.7"),
])

W1 = words([('Can I have 〜?', '', '〜をください'), ('one more 〜', '', 'もう1つの〜'), ('I’m glad 〜', '', '〜でうれしい'), ('favorite', '', 'お気に入り'), ('not 〜 yet', '', 'まだ〜ない'), ('over there', '', 'あそこに'), ('floor', '', '階'), ('post office', '', '郵便局'), ('carry', '', '運ぶ'), ('heavy', '', '重い'), ('have just 〜', '', 'ちょうど〜したところ'), ('ask 人 to 〜', '', '人に〜するよう頼む'), ('have to 〜', '', '〜しなければならない'), ('free', '', 'ひまな'), ('take a walk', '', '散歩する'), ('on the way', '', 'とちゅうで'), ('whose', '', 'だれの'), ('what to do', '', '何をすべきか'), ('almost', '', 'もうすぐ'), ('arrive at 〜', '', '〜に着く'), ('popular', '', '人気がある')])

HOW1 = ('<div class="lead"><b>このプリントの使い方（大問1）</b>　放送台本は、英文の上に<span class="b">発音（カタカナ）</span>、下に日本語訳をのせています。'
        '<span class="mk" style="background:#FFF2A3">色のついたところ</span>が答えの根拠、<span class="r">赤い太字</span>が答えになる語です。</div>')

no1 = qcard(1, "No.1", "2点", "会話を聞いて、絵を選ぶ",
 prob("Listen to each talk, and choose the best answer for each question.（会話と質問を聞いて、答えを A〜D から選ぶ）" + pic('y22-no1.png', "115mm") + "") +
 lis("放送台本（No.1）",
  sl('Can I have [[1:{{one hamburger}}, two hot dogs and {{a cup of coffee}}]], please?', 'ハンバーガー1つ、ホットドッグ2つ、コーヒー1杯をください。', 'キャン アイ ハヴ ワン ハンバーガー トゥー ハット ドッグズ アンド ア カップ オヴ コーフィー プリーズ', '客') +
  sl("Sorry, [[1:but {{we don't have hot dogs}}]].", 'すみません、ホットドッグはないんです。', 'ソーリィ バット ウィー ドウント ハヴ ハット ドッグズ', '店員') +
  sl("Really? OK, then [[1:I'll have {{one more hamburger}}]], please.", '本当ですか。じゃあ、ハンバーガーをもう1つください。', 'リアリー オウケイ ゼン アイル ハヴ ワン モア ハンバーガー プリーズ', '客') +
  sl("Sure. That'll be six hundred yen.", 'かしこまりました。600円です。', 'シュア ザットル ビー スィックス ハンドレッド イェン', '店員') +
  sl('Question: What will the man have?', '質問：男性は何を買うでしょう。', 'クエスチョン ワット ウィル ザ マン ハヴ', '質問')) +
 bub('ホットドッグはない → かわりにハンバーガーをもう1つ。\u3000ハンバーガー2つ＋コーヒー1杯 → B') +
 ans('B') +
 miss('C は最初の注文（ホットドッグ入り）。「ない」と言われたあとの注文を聞く。'))

no2 = qcard(2, "No.2", "2点", "会話を聞いて、場所の絵を選ぶ",
 prob("Listen to each talk, and choose the best answer for each question.（会話と質問を聞いて、答えを A〜D から選ぶ）" + pic('y22-no2.png', "115mm") + "") +
 lis("放送台本（No.2）",
  sl("[[1:Look at the bird {{in this picture}}.]] It is really cute. [[1:I'm glad we came to {{see it}}.]] Is there anything you like, Mike?", 'この絵の鳥を見て。本当にかわいいね。見に来てよかった。何か気に入ったものはある、マイク？', 'ルック アット ザ バード イン ズィス ピクチャー イット イズ リアリー キュート アイム グラッド ウィー ケイム トゥ スィー イット イズ ゼア エニスィング ユー ライク マイク', 'A') +
  sl("Well, [[1:there are {{a lot of nice pictures}}]]. My favorite is the picture of a train and a mountain. It's wonderful.", 'そうだね、すてきな絵がたくさんあるね。ぼくのお気に入りは電車と山の絵だよ。すばらしい。', 'ウェル ゼア アー ア ロット オヴ ナイス ピクチャーズ マイ フェイヴァリット イズ ザ ピクチャー オヴ ア トレイン アンド ア マウンテン イッツ ワンダフル', 'Mike') +
  sl("Oh, I haven't seen it yet. Where is it?", 'あら、まだ見ていないわ。どこにあるの？', 'オウ アイ ハヴント スィーン イット イェット ウェア イズ イット', 'A') +
  sl('I saw it over there.', 'あそこで見たよ。', 'アイ ソー イット オウヴァー ゼア', 'Mike') +
  sl('Question: Where are they talking?', '質問：2人はどこで話していますか。', 'クエスチョン ウェア アー ゼイ トーキング', '質問')) +
 bub('絵（picture）がたくさんある場所で話している。\u3000かべに絵がかざってある C（美術館）') +
 ans('C') +
 miss('鳥・電車・山は「絵にかかれたもの」。外にいる A・B、電車の中の D はひっかけ。'))

no3 = qcard(3, "No.3", "2点", "会話を聞いて、絵を選ぶ",
 prob("Listen to each talk, and choose the best answer for each question.（会話と質問を聞いて、答えを A〜D から選ぶ）" + pic('y22-no3.png', "115mm") + "") +
 lis("放送台本（No.3）",
  sl("Mom, do you know where Dad is? I can't find him. He isn't on the second floor.", 'お母さん、お父さんがどこにいるか知ってる？見つからないんだ。2階にはいないよ。', 'マム ドゥ ユー ノウ ウェア ダッド イズ アイ キャント ファインド ヒム ヒー イズント オン ザ セカンド フロア', 'Michael') +
  sl('He went to the post office to send letters.', '手紙を出しに郵便局へ行ったわ。', 'ヒー ウェント トゥ ザ ポウスト オフィス トゥ センド レターズ', '母') +
  sl('Oh, really? I want to carry some chairs to the garden, but they are too heavy. I need his help.', 'え、そうなの？いすを庭に運びたいんだけど、重すぎるんだ。手伝ってほしいんだよ。', 'オウ リアリー アイ ワント トゥ キャリー サム チェアズ トゥ ザ ガーデン バット ゼイ アー トゥー ヘヴィ アイ ニード ヒズ ヘルプ', 'Michael') +
  sl('Oh, look. Your father just came back, Michael. See? [[1:He has just {{stopped his car}}.]]', 'あら、見て。お父さんがちょうど帰ってきたわよ、マイケル。ほら、ちょうど車を止めたところよ。', 'オウ ルック ユア ファーザー ジャスト ケイム バック マイケル スィー ヒー ハズ ジャスト ストップト ヒズ カー', '母') +
  sl("Question: Where is Michael's father?", '質問：マイケルのお父さんはどこにいますか。', 'クエスチョン ウェア イズ マイケルズ ファーザー', '質問')) +
 bub('お父さんは今帰ってきて、車を止めたところ。\u3000車をさしている A') +
 ans('A') +
 miss('「2階にはいない」と言っているので C（2階の窓）ではない。'))

no4 = qcard(4, "No.4", "2点", "場面を聞いて、せりふを選ぶ",
 prob("Listen to each situation, and choose the best answer for each question.（場面を聞いて、その人が言うせりふを選ぶ）<br><span class='en'>A Thank you for your help.　B How about tomorrow afternoon?　C Can you do it by yourself?　D Sorry, I’m busy all day.</span>") +
 lis("放送台本（No.4）",
  sl('Robert asks Ken to play soccer together tomorrow.', 'ロバートはケンに、明日いっしょにサッカーをしようとさそいます。', 'ラバート アスクス ケン トゥ プレイ サッカー トゥゲザー トゥモロウ', '放送') +
  sl('Ken has to help his mother at home tomorrow morning.', 'ケンは明日の朝、家でお母さんを手伝わなければなりません。', 'ケン ハズ トゥ ヘルプ ヒズ マザー アット ホウム トゥモロウ モーニング', '放送') +
  sl('But [[1:Ken is free {{in the afternoon}}, so he wants to play then.]]', 'でも午後はひまなので、そのときにしたいと思っています。', 'バット ケン イズ フリー イン ザ アフタヌーン ソウ ヒー ワンツ トゥ プレイ ゼン', '放送') +
  sl('Question: What will Ken say to Robert?', '質問：ケンはロバートに何と言うでしょう。', 'クエスチョン ワット ウィル ケン セイ トゥ ラバート', '質問')) +
 bub('朝は手伝い、午後はひま → 午後にサッカーをしたい。\u3000B「明日の午後はどう？」') +
 ans('B') +
 miss('D「一日中いそがしい」は合わない。'))

no5 = qcard(5, "No.5", "2点", "場面を聞いて、せりふを選ぶ",
 prob("Listen to each situation, and choose the best answer for each question.（場面を聞いて、その人が言うせりふを選ぶ）<br><span class='en'>A I’ve lost my key.　B I’ll look for it tomorrow.　C Mine is a little small.　D Let’s take it to the police station.</span>") +
 lis("放送台本（No.5）",
  sl('Mika is taking a walk with her father.', 'ミカはお父さんと散歩しています。', 'ミカ イズ テイキング ア ウォーク ウィズ ハー ファーザー', '放送') +
  sl("[[1:She has found {{a key}} on the way, but they {{don't know whose key it is}}.]]", 'とちゅうでかぎを見つけましたが、だれのかぎかわかりません。', 'シー ハズ ファウンド ア キー オン ザ ウェイ バット ゼイ ドウント ノウ フーズ キー イット イズ', '放送') +
  sl('Her father tells her what to do.', 'お父さんはどうすればいいかを伝えます。', 'ハー ファーザー テルズ ハー ワット トゥ ドゥ', '放送') +
  sl("Question: What will Mika's father say to Mika?", '質問：ミカのお父さんはミカに何と言うでしょう。', 'クエスチョン ワット ウィル ミカズ ファーザー セイ トゥ ミカ', '質問')) +
 bub('だれのかわからないかぎを拾った。\u3000D「警察に持っていこう」') +
 ans('D') +
 miss('A「かぎをなくした」は落とした人が言うこと。'))

no6 = qcard(6, "No.6", "各3点", "ガイドの話を聞いて、質問3つに答える",
 prob("Listen to the tour guide on the bus, and choose the best answer for questions 1, 2 and 3.（バスのツアーガイドの話を聞いて、質問1〜3の答えを選ぶ）<br><b>(1)</b> <span class='en'>Question 1 A The chocolate cake. B The ice cream cake. C The fruit cake. D The cheese cake.<br>A The chocolate cake.　B The ice cream cake.　C The fruit cake.　D The cheese cake.</span><br><b>(2)</b> <span class='en'><br>A At eleven fifty-five a.m.　B At noon.　C At one twenty-five p.m.　D At one thirty p.m.</span><br><b>(3)</b> <span class='en'><br>A Chinese food is more popular than Japanese food at the restaurant.　B People on the bus don’t have to get off the bus to order lunch.　C The restaurant is a great place to eat many different foods from all over the world.　D There are some famous shops in the restaurant.</span>") +
 lis("放送台本（No.6）",
  sl("[[2:It's {{eleven fifty-five}}]], so it's almost lunch time.", '11時55分なので、もうすぐ昼食の時間です。', 'イッツ イレヴン フィフティファイヴ ソウ イッツ オールモウスト ランチ タイム', 'ガイド', label="Q") +
  sl('We will arrive at the Saitama Restaurant soon. Let me tell you about the restaurant.', 'まもなくさいたまレストランに着きます。レストランについてお話しします。', 'ウィー ウィル アライヴ アット ザ サイタマ レストラン スーン レット ミー テル ユー アバウト ザ レストラン', 'ガイド', label="Q") +
  sl('The Japanese food at the restaurant is really popular, but if you want to have food from other countries, Saitama Restaurant is a great place.', 'レストランの日本料理はとても人気ですが、外国の料理を食べたいときも、さいたまレストランはすばらしい場所です。', 'ザ ジャパニーズ フード アット ザ レストラン イズ リアリー ポピュラー バット イフ ユー ワント トゥ ハヴ フード フロム アザー カントリィズ サイタマ レストラン イズ ア グレイト プレイス', 'ガイド', label="Q") +
  sl('[[3:You can eat {{many different foods from all over the world}}.]]', '世界じゅうのいろいろな料理が食べられます。', 'ユー キャン イート メニィ ディファレント フーズ フロム オール オウヴァー ザ ワールド', 'ガイド', label="Q") +
  sl('The cakes are really delicious, too. [[1:{{Most people order the chocolate cake}} at the restaurant.]]', 'ケーキもとてもおいしいです。レストランではほとんどの人がチョコレートケーキを注文します。', 'ザ ケイクス アー リアリー デリシャス トゥー モウスト ピープル オーダー ザ チョコレット ケイク アット ザ レストラン', 'ガイド', label="Q") +
  sl("You can also have fruit cake and ice cream. I'm sure you will like everything.", 'フルーツケーキやアイスクリームもあります。きっと全部気に入りますよ。', 'ユー キャン オールソウ ハヴ フルート ケイク アンド アイス クリーム アイム シュア ユー ウィル ライク エヴリスィング', 'ガイド', label="Q") +
  sl("We've just arrived at the restaurant. [[2:It's {{twelve o'clock}} now.]]", 'ちょうどレストランに着きました。今12時です。', 'ウィーヴ ジャスト アライヴド アット ザ レストラン イッツ トウェルヴ オクロック ナウ', 'ガイド', label="Q") +
  sl('[[2:Our bus will stay here for {{an hour and thirty minutes}}.]]', 'バスはここに1時間30分止まります。', 'アワー バス ウィル ステイ ヒア フォー アン アワー アンド サーティ ミニッツ', 'ガイド', label="Q") +
  sl("When you finish having lunch, you'll have some free time. You can go shopping if you want to, and near the restaurant, there is a famous shop that sells cheese cake.", '昼食が終わると自由時間があります。買い物に行ってもいいですし、レストランの近くにはチーズケーキを売る有名な店があります。', 'ウェン ユー フィニッシュ ハヴィング ランチ ユール ハヴ サム フリー タイム ユー キャン ゴウ シャッピング イフ ユー ワント トゥ アンド ニア ザ レストラン ゼア イズ ア フェイマス ショップ ザット セルズ チーズ ケイク', 'ガイド', label="Q") +
  sl('It is very popular. Please come back here by one twenty-five p.m. Thank you and have fun, everyone.', 'とても人気です。午後1時25分までにここにもどってきてください。ありがとうございました。楽しんでください。', 'イット イズ ヴェリー ポピュラー プリーズ カム バック ヒア バイ ワン トウェンティファイヴ ピーエム サンク ユー アンド ハヴ ファン エヴリワン', 'ガイド', label="Q") +
  sl('Question 1: What is the most popular cake at the Saitama Restaurant?', '質問1：さいたまレストランでいちばん人気のケーキは何ですか。', 'クエスチョン ワット イズ ザ モウスト ポピュラー ケイク アット ザ サイタマ レストラン', '質問', label="Q") +
  sl('Question 2: What time will the bus leave the restaurant?', '質問2：バスは何時にレストランを出発しますか。', 'クエスチョン ワット タイム ウィル ザ バス リーヴ ザ レストラン', '質問', label="Q") +
  sl('Question 3: Which is true about the Saitama Restaurant?', '質問3：さいたまレストランについて正しいものはどれですか。', 'クエスチョン ウィッチ イズ トゥルー アバウト ザ サイタマ レストラン', '質問', label="Q")) +
 bub('<b>(1)</b> Most people order the chocolate cake → いちばん人気') +
 bub('<b>(2)</b> 今12時（twelve o’clock）＋1時間30分 → 1時30分') +
 bub('<b>(3)</b> You can eat many different foods from all over the world. → C') +
 ans('(1) A\u3000(2) D\u3000(3) C') +
 miss('チーズケーキは「近くの有名な店」の話。<br>1時25分は「もどってくる時こく」。出発は1時30分。<br>有名な店はレストランの「近く」。D はひっかけ。'))

no7 = qcard(7, "No.7", "各3点", "会話を聞いて、英語で答える",
 prob("Listen to the talk between Kayo and John, a student from the US, and read the questions. Then write the answer in English for questions 1, 2 and 3.（会話を聞いて、質問1〜3に英語で答える）<br><b>(1)</b> <span class='en'>Question 1: How long has John studied Japanese? <br>Answer: He has studied it for ( ) years.</span><br><b>(2)</b> <span class='en'></span><br><b>(3)</b> <span class='en'></span>") +
 lis("放送台本（No.7）",
  sl("Good morning, Kayo. Sorry, I'm a little late.", 'おはよう、カヨ。少しおくれてごめん。', 'グッド モーニング カヨ ソーリィ アイム ア リトル レイト', 'John', label="Q") +
  sl("That's OK. What were you doing?", 'だいじょうぶ。何をしていたの？', 'ザッツ オウケイ ワット ワー ユー ドゥーイング', 'Kayo', label="Q") +
  sl("I was reading a Japanese newspaper. I read a Japanese newspaper every morning because [[it's a good way to {{learn Japanese}}]]. This morning, I found some difficult kanji, so I asked my host father how to read them.", '日本語の新聞を読んでいたんだ。日本語を学ぶのにいい方法だから、毎朝日本語の新聞を読んでいるんだ。今朝はむずかしい漢字があったから、ホストファーザーに読み方を聞いたよ。', 'アイ ワズ リーディング ア ジャパニーズ ニューズペイパー アイ リード ア ジャパニーズ ニューズペイパー エヴリィ モーニング ビコーズ イッツ ア グッド ウェイ トゥ ラーン ジャパニーズ ズィス モーニング アイ ファウンド サム ディフィカルト カンジ ソウ アイ アスクト マイ ホウスト ファーザー ハウ トゥ リード ゼム', 'John', label="Q") +
  sl('I see. How long have you studied Japanese?', 'なるほど。日本語はどのくらい勉強しているの？', 'アイ スィー ハウ ロング ハヴ ユー スタディド ジャパニーズ', 'Kayo', label="Q") +
  sl("[[1:I've studied it for {{three}} years.]] It's still difficult for me to read and write kanji. What do you usually do in the morning, Kayo?", '3年間勉強しているよ。漢字を読んだり書いたりするのはまだむずかしいんだ。カヨはふだん朝に何をしているの？', 'アイヴ スタディド イット フォー スリー イヤーズ イッツ スティル ディフィカルト フォー ミー トゥ リード アンド ライト カンジ ワット ドゥ ユー ユージュアリー ドゥ イン ザ モーニング カヨ', 'John', label="Q") +
  sl('I usually listen to an English program on the radio in the morning. [[2:I want to {{use English}} for my job in the future]], so [[2:I listen to it every day {{from Monday to Friday}}]].', 'ふだん朝はラジオで英語の番組を聞いているの。将来仕事で英語を使いたいから、月曜から金曜まで毎日聞いているのよ。', 'アイ ユージュアリー リスン トゥ アン イングリッシュ プログラム オン ザ レイディオウ イン ザ モーニング アイ ワント トゥ ユーズ イングリッシュ フォー マイ ジャブ イン ザ フューチャー ソウ アイ リスン トゥ イット エヴリィ デイ フロム マンデイ トゥ フライデイ', 'Kayo', label="Q") +
  sl("That's nice.", 'いいね。', 'ザッツ ナイス', 'John', label="Q") +
  sl("I think it's great to use your free time in the morning to learn something you like.", '朝の自由な時間を好きなことを学ぶのに使うのはすばらしいと思うわ。', 'アイ スィンク イッツ グレイト トゥ ユーズ ユア フリー タイム イン ザ モーニング トゥ ラーン サムスィング ユー ライク', 'Kayo', label="Q") +
  sl('I agree. By the way, are you free after school?', 'そう思う。ところで、放課後はひま？', 'アイ アグリー バイ ザ ウェイ アー ユー フリー アフター スクール', 'John', label="Q") +
  sl("Yes. What's up?", 'うん。どうしたの？', 'イエス ワッツ アップ', 'Kayo', label="Q") +
  sl("I have math homework, but I can't answer some questions. [[3:I need your help because {{you're good at math}}.]]", '数学の宿題があるんだけど、答えられない問題があるんだ。きみは数学が得意だから手伝ってほしいんだ。', 'アイ ハヴ マス ホウムワーク バット アイ キャント アンサー サム クエスチョンズ アイ ニード ユア ヘルプ ビコーズ ユア グッド アット マス', 'John', label="Q") +
  sl("OK. Actually I haven't finished it yet. Let's do it together.", 'いいよ。実は私もまだ終わっていないの。いっしょにやろう。', 'オウケイ アクチュアリィ アイ ハヴント フィニッシュト イット イェット レッツ ドゥ イット トゥゲザー', 'Kayo', label="Q") +
  sl('Thank you.', 'ありがとう。', 'サンク ユー', 'John', label="Q")) +
 bub('<b>(1)</b> I’ve studied it for three years.') +
 bub('<b>(2)</b> I want to use English for my job in the future') +
 bub('<b>(3)</b> I need your help because you’re good at math. → 主語 she に合わせて is good at') +
 ans('(1) three\u3000(2) use English\u3000(3) good at') +
 "")

D1 = dict(n=1, title="放送を聞いて答える問題", pt="28点", head=ASK1 + W1 + HOW1, qs=[no1, no2, no3, no4, no5, no6, no7])
