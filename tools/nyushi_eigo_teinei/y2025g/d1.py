# -*- coding: utf-8 -*-
from tk import *

HEAD = daimon(1, "放送を聞いて答える問題（リスニング）", "28点",
    "No.1〜3 は短い会話と質問（場所・時刻・道案内）、No.4・5 は場面の説明、No.6 は ALT のホワイト先生の話（東京への修学旅行）、No.7 は Tomoko と Jack の会話（おじいさんの誕生日プレゼント）。"
    "<br><b>リスニングは、放送の前に「何を聞くか」を決めた人が勝ち。</b>",
    [("No.1〜3", "会話を聞いて、合う絵を選ぶ", "各2点", 3), ("No.4・5", "その人が言うせりふを選ぶ", "各2点", 3),
     ("No.6", "先生の話を聞いて、3つの質問に答える", "各3点", 2), ("No.7", "会話を聞いて、英語1〜2語を書く", "各3点", 2)],
    extra=lis_tips([["realize(s)", "気づく", "気づいたこと"]]))

KANA_NOTE = '<p class="small">英文の上の小さいカタカナは、放送での聞こえ方です。音声はGトレの「リスニング台本（音声つき）」で聞けます。</p>'

no1 = (qhead("大問1 No.1", "会話を聞いて、絵を選ぶ（場所）", "2点") +
 mondai("会話と質問を聞いて、答えに合う絵を A〜D から1つ選ぶ。" + pic("y25g-no1.png", "95mm")) +
 yaru("アキラが<b>サラと会う場所</b>を選ぶ。") +
 dougu("場所は「in the ～」の ～",
  dt(["絵", "英語", "聞こえ方"], [["A", "hospital（病院）", "ハスピタル"], ["B", "gym（体育館）", "ヂム"], ["C", "house（家）", "ハウス"], ["D", "park（公園）", "パーク"]]) +
  "<p>質問の <b>Where</b>（どこ）には、場所の言葉で答える。</p>") +
 first("4つの場所の英語を心の中で言ってから聞く。", "場所の言葉が1つ聞こえたら、それが答えになる。") +
 step(1, "basketball はスポーツの話。場所ではない",
  wg("I want you to|teach me|~basketball.", "あなたに～してほしい|私に教える|バスケットボールを", "バスケを教えてほしいの。", "アイ ワンチュー トゥ|ティーチ ミー|バスケットボール", "Sara")) +
 step(2, "Meet me in the ～（～で会おう）",
  wg("Meet me|*in|!the gym|after school.", "私と会おう|～で|体育館|放課後", "放課後、体育館で会おう。", "ミート ミー|イン|ザ ヂム|アフタァ スクール", "Akira") + KANA_NOTE) +
 kotae("B", note="gym（体育館）", img=("y25g-no1a.png", "62mm")) +
 machi(["basketball が何回も聞こえて、ボールの絵を探してしまう。→ Where には<b>場所</b>（gym）で答える。"]))

no2 = (qhead("大問1 No.2", "会話を聞いて、時計を選ぶ（時刻）", "2点") +
 mondai("会話と質問を聞いて、答えに合う時計を A〜D から1つ選ぶ。" + pic("y25g-no2.png", "95mm")) +
 yaru("ニックが<b>家を出る時刻</b>を選ぶ。") +
 dougu("時刻は「何をする時刻か」をメモする",
  dt(["時計", "英語"], [["A 4:30", "four thirty"], ["B 5:00", "five"], ["C 5:30", "five thirty"], ["D 6:00", "six"]]) +
  "<p>時刻が4つも出てくる。<b>leave the house</b>（家を出る）と同じ文の時刻をさがす。</p>") +
 first("質問の <b>leave the house</b>（家を出る）を待つ言葉にする。", "時刻だけ聞いても4つあって決められない。") +
 step(1, "leave the house の文",
  wg("I'm going to|^leave the house|*at|!six,|so|I'll get up|at five.", "～するつもり|家を出る|～に|6時|だから|起きる|5時に", "6時に家を出るから、5時に起きるよ。", "アイム ゴウイング トゥ|リーヴ ザ ハウス|アット|スィクス|ソウ|アイル ゲタップ|アット ファイヴ", "Nick")) +
 step(2, "ほかの時刻は何の時刻？",
  dt(["時刻", "何の時刻？"], [["5:30", "お母さんの案（おそすぎる）"], ["<span class='r'>6:00</span>", "<span class='r'>家を出る</span>"], ["5:00", "ニックが起きる"], ["4:30", "お母さんが起きる"]])) +
 kotae("D", note="6時", img=("y25g-no2a.png", "62mm")) +
 machi(["最後に聞こえた four thirty にする。→ 質問の leave the house と同じ文の時刻で決める。"]))

no3 = (qhead("大問1 No.3", "会話を聞いて、地図の駅を選ぶ（道案内）", "2点") +
 mondai("会話と質問を聞いて、さくら駅の場所を地図の A〜D から1つ選ぶ。" + pic("y25g-no3.png", "85mm")) +
 yaru("説明のとおりに、<b>地図を指でたどって</b>さくら駅を見つける。") +
 dougu("道案内の言葉",
  dt(["英語", "意味"], [["take the ～ Line", "～線に乗る"], ["change trains", "乗りかえる"], ["the third stop", "3つ目の駅"]])) +
 first("今いる駅（Saitama Chuo Station）に指をおく。", "道案内は、指で動かしながら聞くとまちがえない。") +
 step(1, "青線でつつじ駅へ → 乗りかえ",
  wg("take|the Blue Line|to Tsutsuji Station|and|*change trains|there.", "乗る|青線に|つつじ駅まで|そして|乗りかえる|そこで", "青線でつつじ駅まで行き、そこで乗りかえてください。", "テイク|ザ ブルー ライン|トゥ ツツジ ステイション|アンド|チェインヂ トレインズ|ゼア", "B")) +
 step(2, "紫線で3つ目",
  wg("Take|the Purple Line.|Sakura Station is|!the third stop|from Tsutsuji Station.", "乗る|紫線に|さくら駅は|3つ目の駅|つつじ駅から", "紫線に乗ってください。さくら駅はつつじ駅から3つ目です。", "テイク|ザ パープル ライン|サクラ ステイション イズ|ザ サード スタップ|フラム ツツジ ステイション", "B") +
  "<p>紫線で、つつじ駅から<b>駅が3つある方向</b>へ3つ進む → D。</p>") +
 kotae("D", img=("y25g-no3a.png", "62mm")) +
 machi(["紫線の反対の方向（A のほう）に進む。→ 3つ目まで駅がある方向をたどる。"]))

no4 = (qhead("大問1 No.4", "場面を聞いて、レイチェルのせりふを選ぶ", "2点") +
 mondai("場面の説明と質問を聞いて、その人が言うせりふを A〜D から1つ選ぶ。<br>"
        "<span class='choices'><span>A Will you get the movie tickets?</span><span>B Don't buy a new bike.</span><br><span>C Can you take me to the theater?</span><span>D Meet my friends at the theater.</span></span>") +
 yaru("レイチェルが<b>お父さんに頼むこと</b>を選ぶ。") +
 dougu("But のあと ＋ 言いかえ",
  dt(["選択肢", "意味"], [["A Will you get the movie tickets?", "映画のチケットを買ってくれる？"], ["B Don't buy a new bike.", "新しい自転車を買わないで。"], ["C Can you take me to the theater?", "映画館に連れて行ってくれる？"], ["D Meet my friends at the theater.", "映画館で友達に会って。"]]) +
  "<p>drive 人 there（人をそこへ車で送る）＝ take 人 to ～（人を～へ連れて行く）</p>") +
 first("選択肢の意味を読む。放送では <b>But</b> のあとに集中。", "But のあとに「こまったこと」と「頼むこと」が来る。") +
 step(1, "But のあと",
  wg("*But|her bike|is broken,|so|she is going to|ask her father|!to drive her there.", "でも|彼女の自転車は|こわれている|だから|～するつもり|お父さんに頼む|そこまで車で送ってと", "でも自転車がこわれているので、お父さんに映画館まで車で送ってと頼むつもり。", "バット|ハー バイク|イズ ブロウクン|ソウ|シー イズ ゴウイング トゥ|アスク ハー ファーザァ|トゥ ドライヴ ハー ゼア")) +
 step(2, "同じ意味の選択肢",
  ox([("A", "チケットを買ってくれる？", "×", "話", "チケットの話は出ない"), ("B", "新しい自転車を買わないで", "×", "話", "買う話は出ない"),
      ("C", "映画館に連れて行ってくれる？", "○", "○", "drive her there の言いかえ"), ("D", "映画館で友達に会って", "×", "人", "友達に会うのはレイチェル")])) +
 kotae("C") +
 machi(["bike が聞こえて B にする。→ お父さんに<b>頼むこと</b>で決める。"]))

no5 = (qhead("大問1 No.5", "場面を聞いて、メグのせりふを選ぶ", "2点") +
 mondai("場面の説明と質問を聞いて、その人が言うせりふを A〜D から1つ選ぶ。<br>"
        "<span class='choices'><span>A Excuse me, is that your smartphone?</span><span>B Excuse me, how did you come here?</span><br><span>C Do you know where the police station is?</span><span>D What is my smartphone like?</span></span>") +
 yaru("メグが<b>男の人にたずねること</b>を選ぶ。") +
 dougu("realize（気づく）と left（置き忘れた）",
  dt(["英語", "意味"], [["realize(s)", "気づく"], ["left", "leave（置き忘れる）の過去形。「左」ではない"]]) +
  dt(["選択肢", "意味"], [["A", "すみません、それはあなたのスマホですか？"], ["B", "どうやってここに来ましたか？"], ["C", "交番はどこか知っていますか？"], ["D", "私のスマホはどんなもの？"]])) +
 first("選択肢の意味を読む。放送では <b>realizes</b>（気づく）のあとに集中。", "メグが何に気づいたかで、言うことが決まる。") +
 step(1, "realizes のあと",
  wg("She|*realizes|the man|!left his smartphone|on the bench.", "彼女は|気づく|男の人が|スマホを置き忘れた|ベンチに", "メグは、男の人がベンチにスマホを置き忘れたことに気づく。", "シー|リーアライズィズ|ザ マン|レフト ヒズ スマートフォウン|オン ザ ベンチ") +
  "<p>持ち主は目の前にいる → まず「<b>それ、あなたのスマホですか？</b>」→ A。</p>") +
 kotae("A") +
 machi(["left を「左」と聞く。→ leave（置き忘れる）の過去形。", "C（交番）にする。→ 持ち主が目の前にいるので、交番はいらない。"]))

no6 = (qhead("大問1 No.6", "ホワイト先生の話を聞いて、3つの質問に答える", "各3点（9点）") +
 mondai("ALT のホワイト先生の話を聞いて、質問 (1)〜(3) の答えを A〜D から選ぶ。<br>"
        "<span class='small'>(1) A 修学旅行があるから　B 京都へ行くから　C 英語の授業があるから　D 外国を訪れるから<br>"
        "(2) A 外国について特別なアドバイスをもらえる　B 昔のお金や車を買う　C 日本の歴史について学べる　D 歴史博物館は東京にないとわかる<br>"
        "(3) A 観光客に日本の歴史をたずねる　B 旅行中に英語を練習する　C 外国からの観光客に日本語を教える　D 自分たちがどこから来たかを伝える</span>", "選択肢は英語で書いてあります。上は日本語にしたものです。") +
 yaru("質問は<b>話のあと</b>に流れる。先に選択肢を読み、<b>3つの聞く所</b>を決めてから聞く。") +
 dougu("選択肢から「聞く所」を決める",
  dt(["質問", "選択肢を見ると…", "放送で待つ言葉"], [["(1)", "全部「Because（～から）」", "<b>special</b>（特別）のあと"], ["(2)", "博物館でできること", "<b>history museum</b> のあとの <b>can</b>"], ["(3)", "英語・日本語・観光客", "最後の <b>I think</b> ～"]])) +
 first("3つの「待つ言葉」（special・can・I think）をメモしておく。", "この3か所だけ聞けば答えが出る。") +
 step(1, "(1) special のあと",
  wg("next month|will be|*special|for you.|Are you ready|for|!the school trip|to Tokyo?", "来月は|～になる|特別な|あなたたちにとって|準備はいい？|～の|修学旅行|東京への", "来月はみなさんにとって特別ですね。東京への修学旅行の準備はできていますか？", "ネクスト マンス|ウィル ビー|スペシャル|フォー ユー|アー ユー レディ|フォー|ザ スクール トリップ|トゥ トウキョウ") +
  "<p>→ (1) は <span class='r'>A</span>（修学旅行）。行き先は東京なので B（京都）は×。</p>") +
 step(2, "(2) 博物館で can（できる）こと",
  wg("because|you|*can|!learn about Japanese history.", "なぜなら|あなたたちは|できる|日本の歴史について学ぶ", "日本の歴史について学べるので（楽しめるでしょう）。", "ビコーズ|ユー|キャン|ラーン アバウト ジャパニーズ ヒストリィ") +
  "<p>→ (2) は <span class='r'>C</span>。昔のお金や車は「見る（see）」もので、「買う（B）」ではない。</p>") +
 step(3, "(3) 最後の I think",
  wg("*I think|your school trip|will be|!a good chance|!to practice your English.", "私は思う|修学旅行は|～になる|よいチャンス|英語を練習する", "修学旅行は、英語を練習するよいチャンスになると思います。", "アイ スィンク|ユア スクール トリップ|ウィル ビー|ア グッド チャンス|トゥ プラクティス ユア イングリッシュ") +
  "<p>→ (3) は <span class='r'>B</span>。</p>") +
 kotae("(1) A　(2) C　(3) B") +
 machi(["(2) old money, cars が聞こえて B にする。→「見られる」であって「買う」ではない。", "(3) where are you from? が聞こえて D にする。→ それは<b>相手に</b>たずねる言葉の例。"]))

no7 = (qhead("大問1 No.7", "Tomoko と Jack の会話を聞いて、英語で答える", "各3点（9点）") +
 mondai("会話を聞いて、質問の答えの文の（　）に英語を書く。<br>"
        "<span class='en'>(1) She went there（　　）.<br>(2) Because of her（　　）.<br>(3) She will give her grandfather a（　　）.</span>",
        "(1) いつ長野へ行った？　(2) なぜおじいさんの家から引っ越した？　(3) おじいさんに何をする？") +
 yaru("答えの文の<b>（　）の前の語</b>を先に読み、放送で同じ語が出たら、<b>そのあとの語</b>を書く。") +
 dougu("（　）の前の語が「聞く合図」",
  dt(["問題", "（　）の前の語", "（　）に入るのは"], [["(1)", "went there", "<b>いつ</b>（時の言葉）"], ["(2)", "Because of her", "<b>理由</b>（名詞）"], ["(3)", "give her grandfather a", "<b>あげる物</b>（1つ）"]])) +
 first("放送の前に、3つの「合図の語」に線を引く。", "合図の語が聞こえた直後に答えが来る。") +
 step(1, "(1) went to Nagano の前",
  wg("!Last weekend,|my family|^went to Nagano", "先週末|私の家族は|長野へ行った", "先週末、家族で長野へ行ったの。", "ラスト ウィーケンド|マイ ファミリィ|ウェント トゥ ナガノ", "Tomoko") +
  boxes([("She went there", "", "fix"), ("last", "この前の", "a"), ("weekend", "週末", "a"), (".", "", "fix")])) +
 step(2, "(2) because of のあと",
  wg("But|^because of|!my father's job,|we moved out.", "でも|～のために|父の仕事|私たちは引っ越した", "でも父の仕事の都合で、引っ越したんだ。", "バット|ビコーズ オヴ|マイ ファーザァズ ヂャブ|ウィ ムーヴド アウト") +
  boxes([("Because of her", "", "fix"), ("father's", "父の", "a"), ("job", "仕事", "a"), (".", "", "fix")]) +
  "<p>放送の my（私の）は、答えの文では her（彼女の）になっている。father<b>'s</b> を忘れない。</p>") +
 step(3, "(3) give … a のあと",
  wg("You should|^give|a nice|!present|to your grandfather", "～するといい|あげる|すてきな|プレゼント|おじいさんに", "おじいさんにすてきなプレゼントをあげるといいよ。", "ユー シュッド|ギヴ|ア ナイス|プレズント|トゥ ユア グランドファーザァ", "Jack") +
  wg("That's a good idea.|*I'll do that.", "いい考え|そうする", "いい考えだね。そうする。", "ザッツ ア グッド アイディーア|アイル ドゥ ザット", "Tomoko") +
  boxes([("She will give her grandfather a", "", "fix"), ("present", "プレゼント", "a"), (".", "", "fix")])) +
 kotae("(1) last weekend　(2) father's job　(3) present",
  ["(1) She went there（ <span class='r'>last weekend</span> ）.", "(2) Because of her（ <span class='r'>father's job</span> ）.", "(3) She will give her grandfather a（ <span class='r'>present</span> ）."]) +
 machi(["(1) last week と書く。→ week（週）と weekend（週末）はちがう。", "(2) father job と書く。→「父の」は father's。", "(3) presents と書く。→ a のあとは1つ。s をつけない。"]))

CARDS = [HEAD, no1, no2, no3, no4, no5, no6, no7]
