# -*- coding: utf-8 -*-
from tk import *

HEAD = daimon(1, "放送を聞いて答える問題（リスニング）", "28点",
    "No.1〜3 は短い会話と質問（博物館への行き方・ケビンがきのうしていたこと・机を置く場所）、No.4・5 は場面の説明、No.6 は新しいおかし屋さんの紹介、No.7 はミホと ALT のフォード先生の会話（学校新聞のインタビュー）。"
    "<br><b>リスニングは、放送の前に「何を聞くか」を決めた人が勝ち。</b>",
    [("No.1〜3", "会話を聞いて、合う絵を選ぶ", "各2点", 3), ("No.4・5", "場面を聞いて、せりふを選ぶ", "各2点", 3),
     ("No.6", "お店の紹介を聞いて、3つの質問に答える", "各3点", 2), ("No.7", "会話を聞いて、答えの文の（　）に英語を書く", "各3点", 2)],
    first_=True,
    extra=lis_tips([["But ～", "でも～", "本当の答え"], ["yesterday / today", "きのう／今日", "いつのことか"]]))

KANA_NOTE = '<p class="small">英文の上の小さいカタカナは、放送での聞こえ方です。音声は講師デスクの「リスニング台本（音声つき）」で聞けます。</p>'

no1 = (qhead("大問1 No.1", "会話を聞いて、メアリーの行き方を選ぶ", "2点") +
 mondai("会話と質問を聞いて、メアリーが博物館へ行った方法を A〜D から1つ選ぶ。" + pic("y21-no1.png", "95mm")) +
 yaru("「<b>メアリーが</b>どうやって行ったか」を選ぶ。ビルへのアドバイスとまぜない。") +
 dougu("乗り物の言葉", dt(["英語", "意味", "聞こえ方"], [["take a bus", "バスに乗る", "テイク ア バス"], ["by bike", "自転車で", "バイ バイク"], ["How can I get there?", "どうやって行けるの？", "ハウ キャナイ ゲット ゼア"]])) +
 first("<b>But</b>（でも）のあとを待つ。", "But のあとに、本当にしたことが来る。") +
 step(1, "バスは「乗れるよ」というアドバイス",
  wg("You can|take a bus|from the station.", "～できる|バスに乗る|駅から", "駅からバスに乗れるよ。", "ユー キャン|テイク ア バス|フラム ザ ステイション", "Mary") + KANA_NOTE) +
 step(2, "メアリーは自転車",
  wg("*But|I went there|!by bike.", "でも|私はそこへ行った|自転車で", "でも私は自転車で行ったよ。", "バット|アイ ウェント ゼア|バイ バイク", "Mary") +
  "<p>自転車 → <b>D</b>。</p>") +
 kotae("D", note="自転車") +
 machi(["bus が聞こえてバスの絵にする。→ バスはビルへのアドバイス。メアリーは自転車。"]))

no2 = (qhead("大問1 No.2", "会話を聞いて、ケビンがきのうしていたことを選ぶ", "2点") +
 mondai("会話と質問を聞いて、ケビンが<b>きのう</b>していたことを A〜D から1つ選ぶ。" + pic("y21-no2.png", "95mm")) +
 yaru("サッカー・野球・犬の散歩が出てくる。<b>yesterday（きのう）</b>のことを選ぶ。") +
 dougu("「いつ」の言葉", dt(["英語", "意味"], [["yesterday", "きのう"], ["today", "今日"], ["was practicing", "練習していた（過去）"], ["is walking", "散歩している（今）"]])) +
 first("質問の <b>yesterday</b> に線を引いておく。", "今日のことはひっかけ。") +
 step(1, "きのう",
  wg("I saw Kevin|!yesterday.|He was|!practicing soccer.", "ケビンを見た|きのう|彼は～していた|サッカーの練習を", "きのうケビンを見た。サッカーの練習をしていた。", "アイ ソー ケヴィン|イエスタデイ|ヒー ワズ|プラクティスィング サッカァ", "A") +
  "<p>サッカー → <b>B</b>。</p>") +
 step(2, "犬の散歩は「今日」",
  wg("he is walking|with his dog|*today.", "散歩している|犬と|今日は", "今日は犬と散歩しているね。", "ヒー イズ ウォーキング|ウィズ ヒズ ドッグ|トゥデイ", "B")) +
 kotae("B", note="サッカーの練習") +
 machi(["dog が聞こえて犬の絵にする。→ それは「今日」。", "baseball で野球にする。→ 「野球も得意だよね」と言っただけ。"]))

no3 = (qhead("大問1 No.3", "会話を聞いて、机を置きたい場所を選ぶ", "2点") +
 mondai("会話と質問を聞いて、ジュディが机を置きたい場所を A〜D から1つ選ぶ。" + pic("y21-no3.png", "95mm")) +
 yaru("場所のヒントが<b>2つ</b>出る。両方に合う絵を選ぶ。") +
 dougu("場所の言葉", dt(["英語", "意味", "聞こえ方"], [["in the corner", "すみに", "イン ザ コーナァ"], ["by the window", "窓のそばに", "バイ ザ ウィンドウ"], ["by the bed", "ベッドのそばに", "バイ ザ ベッド"], ["by the plant", "植物のそばに", "バイ ザ プラント"]])) +
 first("<b>No.</b>（ちがう）のあとを待つ。", "No のあとで、もう一度場所を言い直す。") +
 step(1, "ヒント1：窓のそばのすみ",
  wg("I want to put it|!in the corner|!by the window.", "それを置きたい|すみに|窓のそばの", "窓のそばのすみに置きたい。", "アイ ワント トゥ プット イット|イン ザ コーナァ|バイ ザ ウィンドウ", "Judy")) +
 step(2, "ヒント2：ベッドではなく植物のそば",
  wg("*No.|There,|!by the plant.", "ちがう|あそこ|植物のそば", "ちがうの。あそこ、植物のそば。", "ノウ|ゼア|バイ ザ プラント", "Judy") +
  "<p>窓のそば ＋ 植物のそば → <b>B</b>。</p>") +
 kotae("B", note="窓のそば・植物のそば") +
 machi(["by the bed で A にする。→ ジュディは No. と答えている。"]))

no4 = (qhead("大問1 No.4", "場面を聞いて、お母さんのせりふを選ぶ", "2点") +
 mondai("場面の説明と質問を聞いて、ピーターのお母さんが言うせりふを A〜D から1つ選ぶ。<br>"
        "<span class='en'>A Here you are.　B Thanks.　C You, too.　D Give me some water, please.</span>") +
 yaru("お母さんが<b>何をする場面か</b>を聞いて、そのときの決まり文句を選ぶ。") +
 dougu("選択肢の意味", dt(["", "英語", "意味"], [["A", "Here you are.", "はい、どうぞ（物をわたすとき）"], ["B", "Thanks.", "ありがとう"], ["C", "You, too.", "あなたもね"], ["D", "Give me some water, please.", "水をちょうだい"]])) +
 first("最後の文 <b>She gives him ～</b> を待つ。", "場面の説明は、最後の文にすることが来る。") +
 step(1, "最後の文",
  wg("She|!gives him|some water.", "お母さんは|彼にあげる|水を", "お母さんは彼に水をあげる。", "シー|ギヴズ ヒム|サム ウォータァ") +
  "<p>物をわたすときは <b>Here you are.</b> → <b>A</b>。</p>") +
 kotae("A") +
 machi(["water が聞こえて D にする。→ D はピーターが言うせりふ。", "B にする。→ ありがとうは、もらう人が言う。"]))

no5 = (qhead("大問1 No.5", "場面を聞いて、エミのせりふを選ぶ", "2点") +
 mondai("場面の説明と質問を聞いて、エミが女の人に言うせりふを A〜D から1つ選ぶ。<br>"
        "<span class='en'>A Sorry, I don't know.　B You should go alone.　C I will go with you.　D Will you change trains at the station?</span>") +
 yaru("エミが<b>決めたこと</b>を聞いて、それを言うせりふを選ぶ。") +
 dougu("選択肢の意味", dt(["", "英語", "意味"], [["A", "Sorry, I don't know.", "ごめんなさい、知りません"], ["B", "You should go alone.", "ひとりで行くべきです"], ["C", "I will go with you.", "いっしょに行きますよ"], ["D", "Will you change trains at the station?", "駅で乗りかえますか"]])) +
 first("<b>so</b>（だから）のあとを待つ。", "so のあとに、エミがすることが来る。") +
 step(1, "最後の文",
  wg("Emi is also going there,|*so|Emi has decided|!to take the woman|!to the station.", "エミもそこへ行く|だから|エミは決めた|女の人を連れて行くことに|駅へ", "エミも駅へ行くので、女の人を駅へ連れて行くことにした。",
     "エミ イズ オールソウ ゴウイング ゼア|ソウ|エミ ハズ ディサイディド|トゥ テイク ザ ウーマン|トゥ ザ ステイション") +
  "<p>連れて行く → <b>C</b>「いっしょに行きますよ」。</p>") +
 kotae("C") +
 machi(["station が聞こえて D にする。→ 乗りかえの話はない。", "B にする。→ 反対の意味。"]))

no6 = (qhead("大問1 No.6", "おかし屋さんの紹介を聞いて、質問3つに答える", "各3点") +
 mondai("新しいおかし屋さん Sweet Saitama の紹介を聞いて、質問1〜3の答えを選ぶ。<br>"
        "<b>(1)</b> <span class='en'>A On the shopping street near Keyaki Station.　B In the soccer stadium.　C In the building of Keyaki Station.　D On the way to a flower shop.</span><br>"
        "<b>(2)</b> <span class='en'>A One day.　B Two days.　C Three days.　D Four days.</span><br>"
        "<b>(3)</b> <span class='en'>A The new candy shop sells flowers from other countries.　B The new candy shop opens at seven a.m.<br>C The special ice cream is the most popular at the new candy shop.　D The new candy shop is closed on Mondays and Tuesdays.</span>",
        "質問1：お店はどこ？　質問2：特別オープンイベントは何日間？　質問3：お店について正しいのは？") +
 yaru("(1) 場所　(2) <b>始まる日と終わる日</b>から数える　(3) 合う文を選ぶ。") +
 dougu("日数の数え方", dt(["聞く言葉", "意味"], [["started ～ yesterday", "きのう始まった"], ["finishes tomorrow", "明日終わる"]]) +
  "<p>きのう・今日・明日 ＝ <b>3日間</b>。日数は<b>2つ聞いて数える</b>問題。</p>") +
 first("(2) の選択肢が「日数」なので、<b>yesterday・tomorrow</b> を待つ。", "日数そのものは放送で言わない。") +
 step(1, "(1) お店の場所",
  wg("A new candy shop|just opened yesterday|!on the shopping street|!near Keyaki Station.", "新しいおかし屋が|きのうオープンした|商店街に|けやき駅の近くの", "けやき駅の近くの商店街に、きのうオープンした。",
     "ア ニュー キャンディ ショップ|ヂャスト オウプンド イエスタデイ|オン ザ シャッピング ストリート|ニア ケヤキ ステイション") +
  "<p>→ <b>A</b>。スタジアムは「行くとちゅう」にあるだけ。</p>") +
 step(2, "(2) イベントの日数",
  wg("They started|a special opening event|!yesterday.", "始めた|特別オープンイベントを|きのう", "きのう特別オープンイベントを始めた。", "ゼイ スターティド|ア スペシャル オウプニング イヴェント|イエスタデイ") +
  wg("This event|!finishes tomorrow.", "このイベントは|明日終わる", "このイベントは明日終わる。", "ズィス イヴェント|フィニッシズ トゥモロウ") +
  "<p>きのう → 今日 → 明日 ＝ <b>3日</b> → <b>C</b>。</p>") +
 step(3, "(3) 正しい文",
  wg("The shop is open|!from Wednesday|!to Sunday.", "お店は開いている|水曜日から|日曜日まで", "お店は水曜日から日曜日まで開いている。", "ザ ショップ イズ オウプン|フラム ウェンズデイ|トゥ サンデイ") +
  ox([("A", "外国の花を売っている", "×", "ない", "売っているのはキャンディーでできた花"), ("B", "午前7時に開く", "×", "逆", "午前10時〜午後7時"),
      ("C", "特別なアイスがいちばん人気", "×", "ない", "人気なのはキャンディーの花"), ("D", "月曜と火曜は休み", "○", "○", "水〜日に開く → 月・火は休み")])) +
 kotae("(1) A　(2) C　(3) D") +
 machi(["(2) で B（2日）にする。→ きのう・今日・明日で3日。", "(3) で B にする。→ seven は「閉まる時こく」。"]))

no7 = (qhead("大問1 No.7", "会話を聞いて、答えの文の（　）に英語を書く", "各3点") +
 mondai("ミホと、ロンドン出身の ALT フォード先生の会話を聞いて、質問1〜3の答えを英語で書く。<br>"
        "<b>(1)</b> <span class='en'>When is Mr. Ford happy?　→ He is happy when students（　）him in English.</span><br>"
        "<b>(2)</b> <span class='en'>Where does Mr. Ford often go to enjoy bird watching in Japan?　→ He goes to the（　）near his house.</span><br>"
        "<b>(3)</b> <span class='en'>What did Mr. Ford want to be when he was a junior high school student?　→ He wanted to be（　）.</span>") +
 yaru("答えの文の（　）の<b>前とうしろの言葉</b>を、放送の中でさがして待つ。") +
 dougu("待つ言葉の表", dt(["問題", "（　）の前後", "放送で待つ言葉"], [["(1)", "students（　）him", "I'm happy when students ～ me"], ["(2)", "the（　）near his house", "at the ～ near my house"], ["(3)", "wanted to be（　）", "I wanted to be ～, then"]]) +
  "<p>放送の me・my は、答えの文では him・his にかわる。</p>") +
 first("3 つの（　）の前後に線を引いてから聞く。", "前後の言葉が聞こえたら、その間の言葉を書くだけ。") +
 step(1, "(1) いつうれしい？",
  wg("I'm happy|*when|students|!talk to|me|in English.", "うれしい|～とき|生徒が|話しかける|私に|英語で", "生徒が英語で話しかけてくれるとうれしい。", "アイム ハピィ|ウェン|ステューデンツ|トーク トゥ|ミー|イン イングリッシュ", "Mr. Ford") +
  boxes([("students", "", "fix"), ("talk", "話す", "a"), ("to", "～に", "a"), ("him", "", "fix")])) +
 step(2, "(2) どこへ行く？",
  wg("I often go bird watching|*at the|!lake|*near my house.", "よくバードウォッチングに行く|～で|湖|家の近くの", "家の近くの湖によくバードウォッチングに行く。", "アイ オーフン ゴウ バード ワッチング|アット ザ|レイク|ニア マイ ハウス", "Mr. Ford") +
  boxes([("the", "", "fix"), ("lake", "湖", "a"), ("near his house.", "", "fix")])) +
 step(3, "(3) 中学生のとき、何になりたかった？",
  wg("I wanted to be|!a doctor,|*then.", "～になりたかった|医者に|そのころ", "そのころは医者になりたかった。", "アイ ワンティッド トゥ ビー|ア ダクタァ|ゼン", "Mr. Ford") +
  "<p>then ＝ 中学生のころ。そのあとの teacher は<b>高校生のとき</b>の話。</p>" +
  boxes([("wanted to be", "", "fix"), ("a", "1人の", "a"), ("doctor", "医者", "a")])) +
 kotae("(1) talk to　(2) lake　(3) a doctor") +
 machi(["(3) に a teacher と書く。→ 先生になりたいと思ったのは高校生のとき。", "(3) に doctor だけ。→ a doctor（a をわすれない）。", "(1) に talk だけ。→ him の前なので talk to。"]))

CARDS = [HEAD, no1, no2, no3, no4, no5, no6, no7]
