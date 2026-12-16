# -*- coding: utf-8 -*-
from tk import *

HEAD = daimon(1, "放送を聞いて答える問題（リスニング）", "28点",
    "No.1〜3 は短い会話と質問（何を買う・どこで話している・お父さんはどこ）、No.4・5 は場面の説明、No.6 はバスのツアーガイドの話（レストラン）、No.7 は Kayo と留学生 John の会話（朝にしていること）。"
    "<br><b>リスニングは、放送の前に「何を聞くか」を決めた人が勝ち。</b>",
    [("No.1〜3", "会話を聞いて、合う絵を選ぶ", "各2点", 3), ("No.4・5", "場面を聞いて、せりふを選ぶ", "各2点", 3),
     ("No.6", "ガイドの話を聞いて、3つの質問に答える", "各3点", 2), ("No.7", "会話を聞いて、答えの文の（　）に英語を書く", "各3点", 2)],
    first_=True,
    extra=lis_tips([["Sorry, but ～", "ごめん、でも～", "できないこと"], ["then", "それなら", "かわりのもの"]]))

KANA_NOTE = '<p class="small">英文の上の小さいカタカナは、放送での聞こえ方です。音声は講師デスクの「リスニング台本（音声つき）」で聞けます。</p>'

no1 = (qhead("大問1 No.1", "会話を聞いて、男性が買うものを選ぶ", "2点") +
 mondai("会話と質問を聞いて、男性が買うものを A〜D から1つ選ぶ。" + pic("y22-no1.png", "95mm")) +
 yaru("店員とのやりとりのあと、男性が<b>最後に何を注文したか</b>を選ぶ。") +
 dougu("絵の言葉", dt(["英語", "意味", "聞こえ方"], [["hamburger", "ハンバーガー", "ハンバーガー"], ["hot dog", "ホットドッグ", "ハット ドッグ"], ["a cup of coffee", "コーヒー1杯", "ア カップ オヴ コーフィ"], ["one more ～", "もう1つの～", "ワン モア"]]) +
  "<p>絵のちがいは<b>ハンバーガーの数</b>と<b>ホットドッグがあるか</b>。</p>") +
 first("店員の <b>Sorry, but</b>（ごめんなさい、でも）のあとを待つ。", "最初の注文がそのまま通らない、という合図。") +
 step(1, "最初の注文",
  wg("Can I have|one hamburger,|two hot dogs|and a cup of coffee?", "～をください|ハンバーガー1つ|ホットドッグ2つ|コーヒー1杯", "ハンバーガー1つ、ホットドッグ2つ、コーヒー1杯をください。",
     "キャナイ ハヴ|ワン ハンバーガー|トゥー ハット ドッグズ|アンド ア カップ オヴ コーフィ", "客") + KANA_NOTE) +
 step(2, "ホットドッグはない → かわり",
  wg("*Sorry, but|!we don't have hot dogs.", "ごめんなさい、でも|ホットドッグはない", "ホットドッグはないんです。", "ソーリィ バット|ウィ ドウント ハヴ ハット ドッグズ", "店員") +
  wg("*then|!I'll have|!one more hamburger.", "それなら|～にします|ハンバーガーをもう1つ", "じゃあ、ハンバーガーをもう1つください。", "ゼン|アイル ハヴ|ワン モア ハンバーガー", "客") +
  "<p>ハンバーガー <b>2つ</b> ＋ コーヒー 1杯 → <b>B</b>。</p>") +
 kotae("B", note="ハンバーガー2つとコーヒー") +
 machi(["最初の注文（ホットドッグ入り）の絵にする。→ ない、と言われたあとの注文を聞く。"]))

no2 = (qhead("大問1 No.2", "会話を聞いて、話している場所を選ぶ", "2点") +
 mondai("会話と質問を聞いて、2人が話している場所を A〜D から1つ選ぶ。" + pic("y22-no2.png", "95mm")) +
 yaru("「<b>どこで</b>話しているか」を選ぶ。鳥・電車・山の言葉にまどわされない。") +
 dougu("場所の言葉", dt(["英語", "意味", "聞こえ方"], [["picture", "絵・写真", "ピクチャァ"], ["in this picture", "この絵の中の", "イン ズィス ピクチャァ"], ["a lot of nice pictures", "すてきな絵がたくさん", "ア ラット オヴ ナイス ピクチャァズ"]]) +
  "<p>A・B は外、C は絵がかざってある部屋（美術館）、D は電車の中。</p>") +
 first("<b>picture</b> が何回出るかを数える。", "何回も出る言葉が、その場所を表す。") +
 step(1, "鳥は「絵の中」",
  wg("Look at|the bird|!in this picture.", "見て|鳥を|この絵の中の", "この絵の中の鳥を見て。", "ルッカット|ザ バード|イン ズィス ピクチャァ", "女の子")) +
 step(2, "絵がたくさんある場所",
  wg("there are|!a lot of nice pictures.", "～がある|すてきな絵がたくさん", "すてきな絵がたくさんあるね。", "ゼア アー|ア ラット オヴ ナイス ピクチャァズ", "Mike") +
  "<p>鳥も電車も山も、みんな<b>絵にかかれたもの</b>。絵がたくさんある場所 → <b>C</b>。</p>") +
 kotae("C", note="美術館") +
 machi(["bird が聞こえて外の絵（A・B）にする。→ 鳥は絵の中。", "train が聞こえて D にする。→ 電車も絵の中。"]))

no3 = (qhead("大問1 No.3", "会話を聞いて、お父さんがいる場所を選ぶ", "2点") +
 mondai("会話と質問を聞いて、マイケルのお父さんがいる場所を A〜D から1つ選ぶ。" + pic("y22-no3.png", "95mm")) +
 yaru("いろいろな場所が出てくる。<b>いま</b>お父さんがいる場所を選ぶ。") +
 dougu("場所の言葉", dt(["英語", "意味"], [["second floor", "2階"], ["post office", "郵便局"], ["garden", "庭"], ["just came back", "ちょうど帰ってきた"], ["stopped his car", "車を止めた"]])) +
 first("最後の母のことば <b>Look.</b>（見て）のあとを待つ。", "いま見えている場所を言うのは、会話の最後。") +
 step(1, "前半はちがう場所",
  "<p>2階には<b>いない</b>。郵便局に<b>行った</b>（さっきまで）。いすを庭に運びたい（マイケルのしたいこと）。</p>") +
 step(2, "いま：車を止めたところ",
  wg("*Look.|Your father|!just came back.|He has just|!stopped his car.", "見て|お父さんが|ちょうど帰ってきた|ちょうど～した|車を止めた", "見て、お父さんがちょうど帰ってきた。車を止めたところよ。",
     "ルック|ユア ファーザァ|ヂャスト ケイム バック|ヒー ハズ ヂャスト|スタップト ヒズ カー", "母") +
  "<p>車のところ → <b>A</b>。</p>") +
 kotae("A", note="車のそば") +
 machi(["post office が聞こえて郵便局にする。→ それは「さっき行った」場所。", "second floor で C にする。→ 2階には「いない」。"]))

no4 = (qhead("大問1 No.4", "場面を聞いて、ケンのせりふを選ぶ", "2点") +
 mondai("場面の説明と質問を聞いて、ケンがロバートに言うせりふを A〜D から1つ選ぶ。<br>"
        "<span class='en'>A Thank you for your help.　B How about tomorrow afternoon?<br>C Can you do it by yourself?　D Sorry, I'm busy all day.</span>") +
 yaru("ケンの<b>したいこと</b>を聞いて、それを言うせりふを選ぶ。") +
 dougu("選択肢の意味", dt(["", "英語", "意味"], [["A", "Thank you for your help.", "手伝ってくれてありがとう"], ["B", "How about tomorrow afternoon?", "明日の午後はどう？"],
                                              ["C", "Can you do it by yourself?", "自分でできる？"], ["D", "Sorry, I'm busy all day.", "ごめん、一日中いそがしい"]])) +
 first("<b>But</b>（でも）と <b>so</b>（だから）のあとを待つ。", "場面の説明は、最後の文にしたいことが来る。") +
 step(1, "最後の文",
  wg("*But|Ken is free|!in the afternoon,|*so|he wants to play|!then.", "でも|ケンはひま|午後は|だから|サッカーをしたい|そのときに", "でも午後はひまなので、そのときにしたい。",
     "バット|ケン イズ フリー|イン ズィ アフタヌーン|ソウ|ヒー ワンツ トゥ プレイ|ゼン") +
  "<p>午後にサッカーしよう → <b>B</b>「明日の午後はどう？」</p>") +
 kotae("B") +
 machi(["朝はいそがしいので D にする。→ 午後はひま。一日中ではない。"]))

no5 = (qhead("大問1 No.5", "場面を聞いて、お父さんのせりふを選ぶ", "2点") +
 mondai("場面の説明と質問を聞いて、ミカのお父さんが言うせりふを A〜D から1つ選ぶ。<br>"
        "<span class='en'>A I've lost my key.　B I'll look for it tomorrow.<br>C Mine is a little small.　D Let's take it to the police station.</span>") +
 yaru("拾ったかぎを<b>どうするか</b>、お父さんの言うことを選ぶ。") +
 dougu("選択肢の意味", dt(["", "英語", "意味"], [["A", "I've lost my key.", "かぎをなくした"], ["B", "I'll look for it tomorrow.", "明日さがす"],
                                              ["C", "Mine is a little small.", "私のは少し小さい"], ["D", "Let's take it to the police station.", "警察に持っていこう"]])) +
 first("<b>found</b>（見つけた）と <b>don't know</b>（わからない）を聞く。", "拾った物で持ち主がわからない → 警察。") +
 step(1, "かぎを拾った",
  wg("She has found|!a key|on the way,|*but|they don't know|!whose key it is.", "見つけた|かぎを|とちゅうで|でも|わからない|だれのかぎか", "とちゅうでかぎを見つけたが、だれのかぎかわからない。",
     "シー ハズ ファウンド|ア キー|オン ザ ウェイ|バット|ゼイ ドウント ノウ|フーズ キー イット イズ") +
  "<p>持ち主のわからない落とし物 → <b>D</b>。</p>") +
 kotae("D") +
 machi(["key が聞こえて A にする。→ A は「なくした人」のせりふ。"]))

no6 = (qhead("大問1 No.6", "ガイドの話を聞いて、質問3つに答える", "各3点") +
 mondai("バスのツアーガイドの話を聞いて、質問1〜3の答えを選ぶ。<br>"
        "<b>(1)</b> <span class='en'>A The chocolate cake.　B The ice cream cake.　C The fruit cake.　D The cheese cake.</span><br>"
        "<b>(2)</b> <span class='en'>A At eleven fifty-five a.m.　B At noon.　C At one twenty-five p.m.　D At one thirty p.m.</span><br>"
        "<b>(3)</b> <span class='en'>A Chinese food is more popular than Japanese food at the restaurant.　B People on the bus don't have to get off the bus to order lunch.<br>"
        "C The restaurant is a great place to eat many different foods from all over the world.　D There are some famous shops in the restaurant.</span>",
        "質問1：レストランで一番人気のケーキは？　質問2：バスは何時にレストランを出発する？　質問3：さいたまレストランについて正しいのは？") +
 yaru("(1) <b>most people</b>（ほとんどの人）のケーキ　(2) <b>今の時こく＋止まる時間</b>　(3) 合う文を選ぶ。") +
 dougu("時こくの計算", dt(["聞く言葉", "意味"], [["It's twelve o'clock now.", "今 12時"], ["stay here for an hour and thirty minutes", "1時間30分 ここに止まる"]]) +
  "<p>12時 ＋ 1時間30分 ＝ <b>1時30分</b>。時こくは<b>2つ聞いて計算</b>する問題が多い。</p>") +
 first("選択肢 (2) の時こく 4 つを、放送の前に読んでおく。", "数字は聞きのがしやすい。先に読んでおけば待てる。") +
 step(1, "(1) 一番人気のケーキ",
  wg("!Most people|order|!the chocolate cake", "ほとんどの人が|注文する|チョコレートケーキを", "ほとんどの人がチョコレートケーキを注文する。", "モウスト ピープル|オーダァ|ザ チャコレット ケイク") +
  "<p>→ <b>A</b>。チーズケーキは「近くの有名な店」の話。</p>") +
 step(2, "(2) 出発の時こく",
  wg("!It's twelve o'clock now.|Our bus will stay here|!for an hour and thirty minutes.", "今12時です|バスはここに止まります|1時間30分", "今12時。バスは1時間30分ここに止まる。",
     "イッツ トゥエルヴ オクラック ナウ|アワ バス ウィル ステイ ヒア|フォー アン アウァ アンド サーティ ミニッツ") +
  "<p>12:00 ＋ 1:30 ＝ <b>1:30</b> → <b>D</b>。1時25分は「バスにもどってくる時こく」。</p>") +
 step(3, "(3) 正しい文",
  wg("You can eat|!many different foods|!from all over the world.", "食べられる|いろいろな料理を|世界じゅうの", "世界じゅうのいろいろな料理が食べられる。", "ユー キャン イート|メニィ ディファレント フーズ|フラム オール オウヴァ ザ ワールド") +
  ox([("A", "中華料理が日本料理より人気", "×", "逆", "人気なのは日本料理"), ("B", "バスをおりずに注文できる", "×", "ない", "そんな話はない"),
      ("C", "世界じゅうのいろいろな料理が食べられる", "○", "○", "放送と同じ"), ("D", "レストランの中に有名な店がある", "×", "ない", "店はレストランの「近く」")])) +
 kotae("(1) A　(2) D　(3) C") +
 machi(["(2) で 1時25分（C）にする。→ それはバスにもどる時こく。出発は 1時30分。", "(2) で 11時55分（A）にする。→ それは話しはじめの時こく。"]))

no7 = (qhead("大問1 No.7", "会話を聞いて、答えの文の（　）に英語を書く", "各3点") +
 mondai("Kayo と、アメリカからの留学生 John の会話を聞いて、質問1〜3の答えを英語で書く。<br>"
        "<b>(1)</b> <span class='en'>How long has John studied Japanese?　→ He has studied it for（　）years.</span><br>"
        "<b>(2)</b> <span class='en'>Why does Kayo listen to the English program on the radio?　→ Because she wants to（　）for her job in the future.</span><br>"
        "<b>(3)</b> <span class='en'>Why did John ask Kayo to help him with his math homework?　→ Because she is（　）math.</span>") +
 yaru("答えの文の（　）の<b>前とうしろの言葉</b>を、放送の中でさがして待つ。") +
 dougu("待つ言葉の表", dt(["問題", "（　）の前後", "放送で待つ言葉"], [["(1)", "for（　）years", "I've studied it for ～ years."], ["(2)", "wants to（　）for her job", "I want to ～ for my job"], ["(3)", "she is（　）math", "you're ～ math"]]) +
  "<p>放送の I・you は、答えの文では he・she にかわる。</p>") +
 first("3 つの（　）の前後に線を引いてから聞く。", "前後の言葉が聞こえたら、その間の言葉を書くだけ。") +
 step(1, "(1) 何年？",
  wg("I've studied it|*for|!three|*years.", "勉強している|～の間|3|年", "3年間勉強しているよ。", "アイヴ スタディド イット|フォー|スリー|イヤーズ", "John") + boxes([("for", "", "fix"), ("three", "3", "a"), ("years.", "", "fix")])) +
 step(2, "(2) 何をしたい？",
  wg("I want to|!use English|*for my job|in the future", "～したい|英語を使う|仕事で|将来", "将来、仕事で英語を使いたい。", "アイ ワント トゥ|ユーズ イングリッシュ|フォー マイ ヂャブ|イン ザ フューチャァ", "Kayo") +
  boxes([("wants to", "", "fix"), ("use", "使う", "a"), ("English", "英語", "a"), ("for her job", "", "fix")])) +
 step(3, "(3) なぜ手伝って？",
  wg("I need your help|*because|you're|!good at|math.", "手伝ってほしい|なぜなら|きみは|得意|数学が", "きみは数学が得意だから手伝ってほしい。", "アイ ニード ユア ヘルプ|ビコーズ|ユア|グッド アット|マス", "John") +
  boxes([("she is", "", "fix"), ("good", "得意な", "a"), ("at", "～が", "a"), ("math.", "", "fix")])) +
 kotae("(1) three　(2) use English　(3) good at") +
 machi(["(1) に 3 と数字で書く。→ 英語で three と書く。", "(3) に good だけ書く。→ good at（～が得意）で 1 つ。", "(2) に learn English と書く。→ learn は新聞の話。Kayo は use English。"]))

CARDS = [HEAD, no1, no2, no3, no4, no5, no6, no7]
