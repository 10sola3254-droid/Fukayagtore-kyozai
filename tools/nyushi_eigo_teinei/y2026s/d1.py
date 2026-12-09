# -*- coding: utf-8 -*-
from tk import *

HEAD = daimon(1, "放送を聞いて答える問題（リスニング）", "28点",
    "No.1〜3 は短い会話と質問、No.4・5 は場面の説明、No.6 は Jenny のスピーチ（鎌倉の旅行）、No.7 は Taro と Emily の会話（家族の新しいレストラン）。"
    "<br><b>リスニングは、放送の前に「何を聞くか」を決めた人が勝ち。</b>問題用紙の絵・選択肢を先に見て、聞く言葉を決めておく。",
    [("No.1〜3", "会話を聞いて、合う絵を選ぶ", "各2点", 3), ("No.4・5", "その人が言うせりふを選ぶ", "各2点", 3),
     ("No.6", "スピーチを聞いて、3つの質問に答える", "各3点", 2), ("No.7", "会話を聞いて、英語1〜2語を書く", "各3点", 2)],
    extra=dougu("リスニングの3つのコツ（全部の問題で使う）",
      dt(["いつ", "やること", "どうして？"], [
        ["放送の前", "絵・選択肢を見て、<b>英語で言っておく</b>（絵）／<b>意味を読んでおく</b>（選択肢）", "知っている言葉は聞きとれる"],
        ["放送の前", "「何を聞くか」を決めて、<b>待つ言葉</b>をメモする", "全部聞かなくても、その1か所で答えが出る"],
        ["放送中", "<b>But・No・especially・decides to</b> が聞こえたら、そのあとに集中", "大事なことは、この言葉のあとに来る"]]) +
      "<p>英語が全部わからなくても大丈夫。<b>1語聞きとれれば点になる</b>のがリスニングです。</p>" +
      dt(["よく出る目じるし", "意味", "そのあとに来るもの"], [["But", "でも", "本当のこと・反対のこと"], ["No", "いいえ", "前の物を消す"], ["especially", "特に", "いちばんの物"],
        ["decide(s) to ～", "～することに決める", "これからすること"], ["because", "なぜなら", "理由"], ["should ～", "～するべき", "すすめること"]])))

KANA_NOTE = '<p class="small">英文の上の小さいカタカナは、放送での聞こえ方です。音声はGトレの「リスニング台本（音声つき）」で聞けます。</p>'

no1 = (qhead("大問1 No.1", "会話を聞いて、絵を選ぶ（スポーツ）", "2点") +
 mondai("会話と質問を聞いて、答えに合う絵を A〜D から1つ選ぶ。" + pic("no1.png", "95mm")) +
 yaru("ジョンが<b>ふだん見るスポーツ</b>を、4つの絵から選ぶ。") +
 dougu("放送の前に、絵を英語で言っておく",
  dt(["絵", "英語", "聞こえ方"], [["A", "basketball", "バスケットボール"], ["B", "soccer", "サッカァ"], ["C", "volleyball", "ヴァリボール"], ["D", "baseball", "ベイスボール"]]) +
  "<p>放送では、この4つのうち<b>1つだけ</b>が聞こえる。それを聞きとれば答えになる。</p>") +
 first("放送が始まる前に、4つの絵の英語を心の中で言う。", "知っている言葉は聞きとれる。先に言っておくと、耳がその言葉を待てる。") +
 step(1, "sports（スポーツ）では、まだ決めない",
  wg("I|usually|watch|^sports.", "私は|ふだん|見る|スポーツを", "ぼくはふだんスポーツを見るよ。", "アイ|ユージュアリィ|ワッチ|スポーツ", "John") +
  "<p>sports は「スポーツ全部」。どのスポーツかは、まだわからない。<b>次を待つ。</b></p>") +
 step(2, "What sport?（何のスポーツ？）のすぐあとの1語",
  wg("What sport|do you watch?", "何のスポーツを|見るの？", "", "ワット スポート|ドゥ ユー ワッチ", "A") +
  wg("!Basketball.|It's|so|exciting.", "バスケットボール|それは|とても|わくわくする", "バスケットボール。すごくわくわくするんだ。", "バスケットボール|イッツ|ソウ|イクサイティング", "John") +
  KANA_NOTE) +
 kotae("A", note="basketball（バスケットボール）", img=("no1a.png", "62mm")) +
 machi(["sports が聞こえた所で、てきとうに選ぶ。→ 「What sport?」のあとの<b>スポーツの名前</b>で決める。"]))

no2 = (qhead("大問1 No.2", "会話を聞いて、絵を選ぶ（場所）", "2点") +
 mondai("会話と質問を聞いて、答えに合う絵を A〜D から1つ選ぶ。" + pic("no2.png", "95mm")) +
 yaru("2人が<b>放課後に行く場所</b>を選ぶ。") +
 dougu("行き先は「go to ～」の ～ の所",
  dt(["英語", "意味", "これは？"], [["go <b>to the bookstore</b>", "本屋<b>へ</b>行く", "<span class='r'>行き先</span>"], ["<b>near</b> the station", "駅の<b>近くの</b>", "目印（行き先ではない）"]]) +
  "<p>絵の英語：A station（駅）　B school（学校）　C park（公園）　D bookstore（本屋）</p>") +
 first("放送の前に、4つの場所の英語を言っておく。go to が聞こえたら、そのあとに集中。", "行き先は、go to のすぐあとに来るから。") +
 step(1, "go to のあとを聞く",
  wg("I want to|go|*to|!the bookstore|~near the station.", "～したい|行く|～へ|本屋|駅の近くの", "駅の近くの本屋に行きたいんだ。", "アイ ワントゥ|ゴウ|トゥ|ザ ブックストア|ニア ザ ステイション", "A") +
  "<p>行き先は <span class='r'>the bookstore</span>（本屋）。<span style='color:#999'>near the station</span> は「本屋がどこにあるか」の目印。</p>") +
 kotae("D", note="bookstore（本屋）", img=("no2a.png", "62mm")) +
 machi(["station（駅）が聞こえたから A にする。→ near（～の近くの）のあとは<b>目印</b>。行き先は go to のあと。"]))

no3 = (qhead("大問1 No.3", "会話を聞いて、絵を選ぶ（プレゼント）", "2点") +
 mondai("会話と質問を聞いて、店員がすすめる物を A〜D から1つ選ぶ。" + pic("no3.png", "62mm")) +
 yaru("弟へのプレゼントとして、<b>店員がすすめる物</b>を選ぶ。") +
 dougu("No と especially（特に）",
  dt(["目じるし", "意味", "どうする？"], [["<b>No</b>", "いいえ", "その前に聞かれた物は<b>消す</b>"], ["<b>especially</b>", "特に", "このあとが<b>いちばん好きな物</b>"]]) +
  "<p>絵の英語：A bike（自転車）　B T-shirt（ライオンのTシャツ）　C train（電車）　D robot（ロボット）</p>") +
 first("「trains or robots?」と聞かれたあとの <b>Yes か No</b> を聞く。", "No なら、電車（C）とロボット（D）は消える。2つまでしぼれる。") +
 step(1, "No → 電車とロボットを消す",
  wg("Does he like|^trains|or|^robots?", "彼は好きですか|電車|それとも|ロボット", "", "ダズィー ライク|トレインズ|オア|ロウバッツ", "店員") +
  wg("*No,|he doesn't.", "いいえ|好きではない", "", "ノウ|ヒー ダズント", "客") +
  "<p>C（電車）と D（ロボット）に <span class='r'>×</span>。残りは A と B。</p>") +
 step(2, "especially のあと",
  wg("He likes|animals,|*especially|!lions.", "彼は好き|動物が|特に|ライオン", "動物が好きで、特にライオンです。", "ヒー ライクス|アニマルズ|イスペシャリィ|ライオンズ", "客") +
  "<p>ライオン → ライオンの絵のTシャツ（B）。</p>") +
 kotae("B", note="ライオンのTシャツ", img=("no3a.png", "40mm")) +
 machi(["trains・robots が聞こえたから C・D にする。→ そのあとの <b>No</b> で消える。"]))

no4 = (qhead("大問1 No.4", "場面を聞いて、レナのせりふを選ぶ", "2点") +
 mondai("場面の説明と質問を聞いて、その人が言うせりふを A〜D から1つ選ぶ。<br>"
        "<span class='choices'><span>A Can I go for lunch?</span><span>B How about going by ship?</span><br><span>C I'm sorry, but I can't go.</span><span>D I know a good zoo to visit.</span></span>") +
 yaru("ジェームズに旅行にさそわれたレナが、<b>何と言うか</b>を選ぶ。") +
 dougu("But のあとが「本当のこと」",
  "<p>But（でも）のあとには、<b>前と反対の大事なこと</b>が来る。リスニングでは、But のあとを聞けばほとんど答えが決まる。</p>" +
  dt(["選択肢", "意味"], [["A Can I go for lunch?", "お昼を食べに行ってもいい？"], ["B How about going by ship?", "船で行くのはどう？"], ["C I'm sorry, but I can't go.", "ごめんね、行けないの。"], ["D I know a good zoo to visit.", "行くのにいい動物園を知ってるよ。"]])) +
 first("放送の前に、4つの選択肢の意味を読んでおく（上の表）。", "放送の内容と同じ意味の選択肢をさがすため。") +
 step(1, "But のあとを聞く",
  wg("He|asked|Rena|to go with him.", "彼は|頼んだ|レナに|いっしょに行こうと", "ジェームズはレナに、いっしょに（北海道へ）行こうとさそった。", "ヒー|アスクト|レナ|トゥ ゴウ ウィズ ヒム") +
  wg("*But|she|!can't go|because|she has|other plans.", "でも|彼女は|行けない|なぜなら|持っている|ほかの予定", "でも、ほかの予定があるので、彼女は行けない。", "バット|シー|キャント ゴウ|ビコーズ|シー ハズ|アザァ プランズ")) +
 step(2, "「行けない」と同じ意味の選択肢",
  "<p>can't go（行けない）→ C の <b>I can't go</b> と同じ言葉。</p>" +
  ox([("A", "お昼に行ってもいい？", "×", "話", "お昼の話は出ない"), ("B", "船で行くのはどう？", "×", "逆", "行く人のせりふ"),
      ("C", "ごめん、行けないの。", "○", "○", "can't go と同じ"), ("D", "いい動物園を知っている", "×", "話", "動物園の話は出ない")])) +
 kotae("C", note="I'm sorry, but I can't go.") +
 machi(["北海道・夏休みが聞こえて B（船で行こう）にする。→ <b>But のあと</b>の「行けない」で決める。"]))

no5 = (qhead("大問1 No.5", "場面を聞いて、トムのせりふを選ぶ", "2点") +
 mondai("場面の説明と質問を聞いて、その人が言うせりふを A〜D から1つ選ぶ。<br>"
        "<span class='choices'><span>A Excuse me, what's the most popular gift here?</span><span>B Excuse me, where is the restroom?</span><br><span>C Here you are.</span><span>D Can I get a ticket to Japan?</span></span>") +
 yaru("空港の店で、トムが<b>店員に何と言うか</b>を選ぶ。") +
 dougu("decides to ～（～することに決める）",
  "<p>decides to のあとが「これからすること」。そこを聞けば、何を言うかがわかる。</p>" +
  dt(["選択肢", "意味"], [["A … what's the most popular gift here?", "ここで一番人気の贈り物は何ですか？"], ["B … where is the restroom?", "トイレはどこですか？"], ["C Here you are.", "はい、どうぞ。"], ["D Can I get a ticket to Japan?", "日本行きのチケットを買えますか？"]])) +
 first("放送の前に選択肢の意味を読む。放送では decides to のあとに集中。", "トムが何をしたいかがわかれば、言うことも決まる。") +
 step(1, "decides to のあとを聞く",
  wg("He|*decides to|buy|his friend|!a popular present|at a shop.", "彼は|～することに決める|買う|友達に|人気のプレゼント|店で", "彼は、店で友達に人気のプレゼントを買うことに決めた。", "ヒー|ディサイズ トゥ|バイ|ヒズ フレンド|ア パピュラァ プレズント|アット ア シャップ")) +
 step(2, "言いかえを見つける",
  tiles([("popular present", "人気のプレゼント", 1), ("＝", "", 0), ("the most popular gift", "一番人気の贈り物", 1)]) +
  "<p>present（プレゼント）と gift（贈り物）は同じ意味。店員に「一番人気の贈り物は？」と聞く A。</p>" +
  ox([("A", "一番人気の贈り物は？", "○", "○", "popular present の言いかえ"), ("B", "トイレはどこ？", "×", "話", "話に出ない"),
      ("C", "はい、どうぞ。", "×", "話", "物をわたすときの言葉"), ("D", "日本行きのチケットを買える？", "×", "人", "店員ではなく空港の係の人に言う")])) +
 kotae("A") +
 machi(["airport（空港）・Japan が聞こえて D にする。→ 話す相手は<b>店員</b>（shop staff）。"]))

no6 = (qhead("大問1 No.6", "Jenny のスピーチを聞いて、3つの質問に答える", "各3点（9点）") +
 mondai("Jenny のスピーチを聞いて、質問 (1)〜(3) の答えを A〜D から選ぶ。<br>"
        "<span class='small'>(1) A 茶道の先生の学校へ行った　B 鎌倉とは別の場所へ行った　C 鎌倉の日本のお寺へ行った　D お茶を売る店へ行った<br>"
        "(2) A たくさん歩いたから　B くつろいだから　C 鎌倉が家から遠いから　D たたみの上で長い時間正座していたから<br>"
        "(3) A 抹茶は苦すぎて飲めない　B 茶道をやってみるべきだ　C 夕方に庭を歩くべきだ　D お菓子と抹茶はいっしょだとおいしくない</span>", "選択肢は英語で書いてあります。上は日本語にしたものです。") +
 yaru("質問は<b>スピーチのあと</b>に流れる。だから先に選択肢を読み、<b>3つの聞く所</b>を決めてから聞く。") +
 dougu("選択肢から「聞く所」を決める",
  dt(["質問", "選択肢を見ると…", "放送で待つ言葉"], [["(1)", "全部「場所」", "<b>Saturday morning</b>（土曜の朝）のあと"], ["(2)", "全部「Because（なぜなら）」", "<b>tired</b>（つかれた）のあと"], ["(3)", "「～するべき」が2つ", "<b>should</b>（～するべき）のあと"]])) +
 first("3つの「待つ言葉」（morning・tired・should）を、問題用紙にメモしておく。", "長いスピーチを全部聞く必要はない。この3か所だけ聞けば答えが出る。") +
 step(1, "(1) morning（朝）のあと",
  wg("*On Saturday morning,|we|went to|!a Japanese temple in Kamakura.", "土曜日の朝|私たちは|行った|鎌倉の日本のお寺", "土曜日の朝、鎌倉のお寺に行きました。", "オン サタデイ モーニング|ウィ|ウェント トゥ|ア ジャパニーズ テンプル イン カマクラ") +
  "<p>→ (1) は <span class='r'>C</span>。「別の場所（B）」へ行ったのは午後（In the afternoon）なので×。</p>") +
 step(2, "(2) tired（つかれた）のあと",
  wg("I|*got tired|after|!sitting seiza on the tatami|!for a long time.", "私は|つかれた|～のあと|たたみの上で正座する|長い時間", "たたみの上で長い時間正座したあと、つかれました。", "アイ|ガッタイアド|アフタァ|スィッティング セイザ オン ザ タタミ|フォー ア ロング タイム") +
  "<p>→ (2) は <span class='r'>D</span>。「たくさん歩いた（A）」「くつろいだ（B）」は朝の庭の話で、つかれた理由ではない。</p>") +
 step(3, "(3) should（～するべき）のあと",
  wg("When you go to Kamakura,|you|*should|!try tea ceremony.", "鎌倉に行ったら|あなたは|～するべき|茶道をやってみる", "鎌倉に行ったら、茶道をやってみるべきです。", "ウェン ユー ゴウ トゥ カマクラ|ユー|シュッド|トライ ティー セレモウニィ") +
  "<p>→ (3) は <span class='r'>B</span>。抹茶は「a little bitter（少し苦い）けどおいしい」なので、A（苦すぎて飲めない）は×。</p>") +
 kotae("(1) C　(2) D　(3) B") +
 machi(["(1)「別の場所（B）」にする。→ 朝はお寺、別の場所へ行ったのは午後。<b>morning</b> を聞く。",
        "(3) bitter（苦い）が聞こえて A にする。→ a little（少し）と too（～すぎる）はちがう。"]))

no7 = (qhead("大問1 No.7", "Taro と Emily の会話を聞いて、英語で答える", "各3点（9点）") +
 mondai("会話を聞いて、質問の答えの文の（　）に英語を書く。<br>"
        "<span class='en'>(1) They will open the restaurant（　　）.<br>(2) They will use the vegetables（　　）Taro's grandparents.<br>"
        "(3) By（　　）of the restaurant and dishes on the website.</span>",
        "(1) いつ開く？　(2) どんな食べ物を使う？　(3) どうやってカレーとデザートを有名にする？") +
 yaru("答えの文の<b>（　）の前後の語</b>を先に読み、放送で同じ話が出たら、<b>答えの文に合う形</b>にして書く。") +
 dougu("（　）の前後の語で、入る形が決まる",
  dt(["問題", "（　）の前後", "（　）に入るのは"], [["(1)", "open the restaurant（　）", "<b>いつ</b>（時の言葉）"], ["(2)", "the vegetables（　）Taro's grandparents", "祖父母<b>によって育てられた</b> → grown by"], ["(3)", "By（　）of …", "By のあとは <b>ing の形</b>"]])) +
 first("放送の前に、3つの（　）の前後に線を引く。", "放送の言葉をそのまま書くのではなく、答えの文に合う形に直す問題もあるから。") +
 step(1, "(1) open … restaurant のあと",
  wg("We will open|a new restaurant|~in our town|!next month.", "開く|新しいレストランを|ぼくたちの町に|来月", "来月、町に新しいレストランを開くよ。", "ウィ ウィル オウプン|ア ニュー レストラント|イン アワ タウン|ネクスト マンス", "Taro") +
  "<p>in our town は「場所」。聞かれているのは「いつ」→ <span class='r'>next month</span>。</p>" +
  boxes([("They will open the restaurant", "", "fix"), ("next", "次の", "a"), ("month", "月", "a"), (".", "", "fix")])) +
 step(2, "(2) 「祖父母が育てる」→「祖父母によって育てられた」",
  wg("the fresh vegetables|^my grandparents|!grow", "新鮮な野菜|祖父母が|育てる", "祖父母が育てる新鮮な野菜（を使う）", "ザ フレッシュ ヴェジタブルズ|マイ グランドペアレンツ|グロウ") +
  "<p>答えの文は、野菜のあとに Taro's grandparents が来る形。「祖父母<b>によって</b>育て<b>られた</b>野菜」にする。</p>" +
  dt(["形", "意味"], [["grow → <b>grown</b>（過去分詞）", "育てられた"], ["<b>by</b> ～", "～によって"]]) +
  boxes([("… the vegetables", "", "fix"), ("grown", "育てられた", "a"), ("by", "～によって", "a"), ("Taro's grandparents.", "", "fix")])) +
 step(3, "(3) How（どうやって）→ By ＋ ing",
  wg("I'm going to|!put|!some pictures|^of our restaurant and dishes|on our website.", "～するつもり|のせる|写真を|お店と料理の|ウェブサイトに", "お店と料理の写真を、ウェブサイトにのせるつもりなんだ。", "アイム ゴウイング トゥ|プット|サム ピクチャァズ|オヴ アワ レストラント アンド ディッシズ|オン アワ ウェブサイト") +
  "<p>By のあとは ing の形。put → <b>putting</b>（t を2つ）。</p>" +
  boxes([("By", "", "fix"), ("putting", "のせること", "a"), ("pictures", "写真", "a"), ("of the restaurant and dishes …", "", "fix")])) +
 kotae("(1) next month　(2) grown by　(3) putting pictures",
  ["(1) They will open the restaurant（ <span class='r'>next month</span> ）.", "(2) They will use the vegetables（ <span class='r'>grown by</span> ）Taro's grandparents.",
   "(3) By（ <span class='r'>putting pictures</span> ）of the restaurant and dishes on the website."]) +
 machi(["(1) in our town と書く。→ When（いつ）には「時」を書く。", "(2) grow・grows と書く。→ 後ろに Taro's grandparents があるので「～によって育てられた」＝ grown by。", "(3) put・puting と書く。→ By のあとは ing。put は t を重ねて putting。"]))

CARDS = [HEAD, no1, no2, no3, no4, no5, no6, no7]
