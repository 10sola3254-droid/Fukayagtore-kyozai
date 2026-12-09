# -*- coding: utf-8 -*-
from tk import *

HEAD = daimon(1, "放送を聞いて答える問題（リスニング）", "28点",
    "No.1〜3 は短い会話と質問（すること・持ち物・行く店）、No.4・5 は場面の説明、No.6 は ALT のジョーンズ先生の最後の授業の話、No.7 は Kenta と Emily の会話（愛知から来る友達・東京へ本を買いに）。"
    "<br><b>リスニングは、放送の前に「何を聞くか」を決めた人が勝ち。</b>",
    [("No.1〜3", "会話を聞いて、合う絵を選ぶ", "各2点", 3), ("No.4・5", "掲示・せりふを選ぶ", "各2点", 3),
     ("No.6", "先生の話を聞いて、3つの質問に答える", "各3点", 2), ("No.7", "会話を聞いて、答えの文の（　）に英語を書く", "各3点", 2)],
    extra=lis_tips([["how about ～?", "～はどう？", "決まったこと"], ["realize(s)", "気づく", "気づいたこと"]]))

KANA_NOTE = '<p class="small">英文の上の小さいカタカナは、放送での聞こえ方です。音声はGトレの「リスニング台本（音声つき）」で聞けます。</p>'

no1 = (qhead("大問1 No.1", "会話を聞いて、絵を選ぶ（すること）", "2点") +
 mondai("会話と質問を聞いて、答えに合う絵を A〜D から1つ選ぶ。" + pic("y24g-no1.png", "95mm")) +
 yaru("<b>トム</b>が今から何をするかを選ぶ。") +
 dougu("動作の言葉",
  dt(["絵", "英語", "聞こえ方"], [["A", "watch TV（テレビを見る）", "ワッチ ティーヴィー"], ["B", "run in the park（公園で走る）", "ラン"], ["C", "play on a swing（ぶらんこ）", "スウィング"], ["D", "do homework（宿題をする）", "ホウムワーク"]]) +
  "<p>動作が3つ聞こえる。<b>だれがする動作か</b>を聞き分ける。</p>") +
 first("質問の主語は <b>Tom</b>。トムが「I'm going to ～」と言う所を待つ。", "お父さんの動作（走る）につられないため。") +
 step(1, "公園で走っているのはお父さん",
  wg("I think|^he|is running|in the park.", "思う|彼（お父さん）は|走っている|公園で", "お父さんは公園で走っていると思う。", "アイ スィンク|ヒー|イズ ランニング|イン ザ パーク", "Tom")) +
 step(2, "トムがすること",
  wg("No.|*I'm going to|!do my homework|in my room.", "ううん|～するつもり|宿題をする|自分の部屋で", "ううん。部屋で宿題をするつもり。", "ノウ|アイム ゴナ|ドゥ マイ ホウムワーク|イン マイ ルーム", "Tom") + KANA_NOTE) +
 kotae("D", note="宿題をする", img=("y24g-no1a.png", "62mm")) +
 machi(["running が聞こえて B にする。→ 走っているのは<b>お父さん</b>。"]))

no2 = (qhead("大問1 No.2", "会話を聞いて、絵を選ぶ（持ち物）", "2点") +
 mondai("会話と質問を聞いて、答えに合う絵を A〜D から1つ選ぶ。" + pic("y24g-no2.png", "95mm")) +
 yaru("遠足に<b>持っていくべき物</b>を選ぶ。") +
 dougu("持ち物の言葉",
  dt(["絵", "英語", "聞こえ方"], [["A", "socks（くつした）", "サックス"], ["B", "raincoat（レインコート）", "レインコウト"], ["C", "umbrella（かさ）", "アンブレラ"], ["D", "cap（ぼうし）", "キャップ"]])) +
 first("<b>bring</b>（持ってくる）を待つ言葉にする。", "bring のすぐあとに持ち物が来る。") +
 step(1, "bring のあと",
  wg("*But|the weather report says|it will rain.|So we must remember|*to bring|!a raincoat.", "でも|天気予報によると|雨がふる|だから忘れずに～しないと|持ってくること|レインコート", "でも天気予報では雨。だからレインコートを忘れずに持ってこないとね。", "バット|ザ ウェザァ リポート セズ|イット ウィル レイン|ソウ ウィ マスト リメンバァ|トゥ ブリング|ア レインコウト", "Lisa")) +
 kotae("B", note="レインコート", img=("y24g-no2a.png", "62mm")) +
 machi(["rain（雨）を聞いて C（かさ）にする。→ umbrella とは言っていない。bring のあとは raincoat。"]))

no3 = (qhead("大問1 No.3", "会話を聞いて、地図の店を選ぶ", "2点") +
 mondai("会話と質問を聞いて、2人が行く場所を地図の A〜D から1つ選ぶ。" + pic("y24g-no3.png", "85mm")) +
 yaru("2人が<b>行くことに決めた店</b>を選ぶ。") +
 dougu("場所の言葉",
  dt(["英語", "意味"], [["temple", "お寺"], ["zoo", "動物園"], ["park", "公園"], ["across the street from ～", "～から通りをわたった向かい"], ["how about ～ing?", "～するのはどう？"]])) +
 first("<b>how about</b>（～はどう？）を待つ言葉にする。", "店が3つ説明されるが、決めるのは how about の文。") +
 step(1, "店は3つ出る（まだ決まっていない）",
  dt(["店", "場所"], [["和食のレストラン", "お寺の向かい"], ["イタリア料理店（2つ）", "公園のまわり"], ["カフェ", "動物園の近く"]])) +
 step(2, "how about のあと",
  wg("*how about|going to the restaurant|!across the street|!from the temple?", "～はどう？|そのレストランに行く|通りをわたった向かい|お寺から", "お寺の向かいのレストランに行くのはどう？", "ハワバウト|ゴウイング トゥ ザ レストラント|アクロス ザ ストリート|フラム ザ テンプル") +
  "<p>→「OK. Let's go.」で決まり。お寺の<b>向かい</b>は A。</p>") +
 kotae("A", img=("y24g-no3a.png", "62mm")) +
 machi(["最初に聞こえた店や、公園の近くの店で決める。→ 最後の how about ～? → OK. で決まる。"]))

no4 = (qhead("大問1 No.4", "場面を聞いて、掲示の内容を選ぶ", "2点") +
 mondai("場面の説明と質問を聞いて、掲示に書いてあることを A〜D から1つ選ぶ。<br>"
        "<span class='choices'><span>A Do not eat or drink.</span><span>B Please stand up.</span><br><span>C Take off your shoes.</span><span>D Do not enter.</span></span>") +
 yaru("美術館の入口の<b>掲示</b>に書いてあることを選ぶ。") +
 dougu("選択肢の意味",
  dt(["選択肢", "意味"], [["A Do not eat or drink.", "飲食禁止"], ["B Please stand up.", "立ってください"], ["C Take off your shoes.", "くつをぬいでください"], ["D Do not enter.", "立ち入り禁止"]]) +
  "<p>should not ～（～してはいけない）＝ Do not ～.（～するな）</p>") +
 first("選択肢の意味を読む。放送では <b>realizes</b>（気づく）のあとに集中。", "掲示を見て気づいたことが答え。") +
 step(1, "realizes のあと",
  wg("He|*realizes|he|!should not eat or drink|here.", "彼は|気づく|彼は|飲食してはいけない|ここでは", "ここでは飲食してはいけないと気づく。", "ヒー|リーアライズィズ|ヒー|シュッド ナット イート オア ドリンク|ヒア")) +
 kotae("A") +
 machi(["entrance（入口）が聞こえて D にする。→ 入ってはいけないとは言っていない。"]))

no5 = (qhead("大問1 No.5", "場面を聞いて、ジュリアのせりふを選ぶ", "2点") +
 mondai("場面の説明と質問を聞いて、その人が言うせりふを A〜D から1つ選ぶ。<br>"
        "<span class='choices'><span>A OK. It's red.</span><span>B Do you know what color it is?</span><br><span>C Do you have a bigger one?</span><span>D What a big T-shirt!</span></span>") +
 yaru("ジュリアが<b>店員に言うこと</b>を選ぶ。") +
 dougu("選択肢の意味",
  dt(["選択肢", "意味"], [["A", "わかりました。赤です。"], ["B", "何色か知っていますか？"], ["C", "もっと大きいのはありますか？"], ["D", "なんて大きいTシャツ！"]])) +
 first("放送では <b>but</b> のあとに集中。", "but のあとに「こまったこと」が来る。") +
 step(1, "but のあと",
  wg("She finds|a nice blue T-shirt,|*but|it looks|!too small.", "見つける|すてきな青いTシャツ|でも|～に見える|小さすぎる", "すてきな青いTシャツを見つけたが、小さすぎるようだ。", "シー ファインズ|ア ナイス ブルー ティーシャート|バット|イット ルックス|トゥー スモール") +
  "<p>小さすぎる → 「<b>もっと大きいの</b>はありますか？」→ C。</p>") +
 kotae("C") +
 machi(["D の big につられる。→ Tシャツは too <b>small</b>。"]))

no6 = (qhead("大問1 No.6", "ジョーンズ先生の話を聞いて、3つの質問に答える", "各3点（9点）") +
 mondai("ALT のジョーンズ先生の話を聞いて、質問 (1)〜(3) の答えを A〜D から選ぶ。<br>"
        "<span class='small'>(1) A 生徒が英語の授業で静かにしようとするから　B 今日が生徒との最後の英語の授業だから　C 生徒が先生に英語で話しかけようとしてきたから　D 最初の授業をまだ覚えているから<br>"
        "(2) A チカにバッグを運ぶよう頼んだ　B チカに英語を使うよう頼んだ　C チカに中国の歴史を話すよう頼んだ　D チカに写真をとるよう頼んだ<br>"
        "(3) A 先生は京都について話すために例を使っている。　B 英語は将来、生徒の役に立つ。　C 言語について人と話すことが大切だ。　D 先生は生徒に日本人の友達のことを考えてほしい。</span>", "選択肢は英語で書いてあります。上は日本語にしたものです。") +
 yaru("質問は<b>話のあと</b>に流れる。先に選択肢を読み、<b>3つの聞く所</b>を決めてから聞く。") +
 dougu("選択肢から「聞く所」を決める",
  dt(["質問", "選択肢を見ると…", "放送で待つ言葉"], [["(1)", "全部「～だから」（うれしい理由）", "<b>That makes me happy</b> の前"], ["(2)", "全部「チカに～するよう頼んだ」", "<b>asked her to</b> のあと"], ["(3)", "話の内容", "最後の <b>Please</b> ～ のあと"]])) +
 first("3つの「待つ言葉」（happy・asked her to・最後）をメモしておく。", "この3か所だけ聞けば答えが出る。") +
 step(1, "(1) happy の理由（その前の文）",
  wg("*Now,|you|!try to talk to me|!in English.|That makes me|^happy.", "今では|みなさんは|私に話しかけようとする|英語で|それが私を～にする|うれしい", "今では、英語で私に話しかけようとします。それがうれしいです。", "ナウ|ユー|トライ トゥ トーク トゥ ミー|イン イングリッシュ|ザット メイクス ミー|ハピィ") +
  "<p>→ (1) は <span class='r'>C</span>。最後の授業（B）や最初の授業（D）も話に出るが、<b>That（それ）</b>がさすのはすぐ前の文。</p>") +
 step(2, "(2) asked her to のあと",
  wg("a tourist|*asked her|!to take a picture|in Chinese.", "観光客が|彼女に頼んだ|写真をとるように|中国語で", "観光客がチカに、中国語で写真をとってと頼んだ。", "ア トゥアリスト|アスクト ハー|トゥ テイク ア ピクチャァ|イン チャイニーズ") +
  "<p>→ (2) は <span class='r'>D</span>。英語で話したのは、チカが<b>自分で</b>したこと（B は×）。</p>") +
 step(3, "(3) 最後",
  wg("*Please|keep learning English.|It will|!help you|!in the future.", "どうか|英語を学び続けて|それは～だろう|あなたたちの役に立つ|将来", "英語を学び続けてください。将来役に立ちます。", "プリーズ|キープ ラーニング イングリッシュ|イット ウィル|ヘルプ ユー|イン ザ フューチャァ") +
  "<p>→ (3) は <span class='r'>B</span>。京都・チカの話は「英語が役立つ」ことを伝えるための<b>例</b>。</p>") +
 kotae("(1) C　(2) D　(3) B") +
 machi(["(1) last day が聞こえて B にする。→ うれしい理由は That（すぐ前の文）がさすこと。", "(2) in English が聞こえて B にする。→ 頼まれたのは asked her <b>to</b> のあと（写真）。"]))

no7 = (qhead("大問1 No.7", "Kenta と Emily の会話を聞いて、英語で答える", "各3点（9点）") +
 mondai("会話を聞いて、質問の答えの文の（　）に英語を書く。質問は放送されない（問題用紙に書いてある）。<br>"
        "<span class='en'>(1) When did Kenta leave Aichi? → He left Aichi（　　）.<br>(2) What did Emily ask Kenta about his friendship with Shinji? → She asked him（　　）have been friends.<br>"
        "(3) Why is Emily going to Tokyo next Saturday? → Because the（　　）to buy are not sold in her city.</span>",
        "(1) いつ愛知を出た？　(2) エミリーはシンジとの友情について何をたずねた？　(3) エミリーはなぜ次の土曜に東京へ行く？") +
 yaru("放送の前に<b>答えの文の（　）の前後</b>を読み、何を書くかを決めてから聞く。") +
 dougu("（　）の前後の語が「聞く合図」",
  dt(["問題", "（　）の前後", "（　）に入るのは"], [["(1)", "left Aichi（　）.", "<b>いつ</b>（ago まで書く）"], ["(2)", "asked him（　）have been friends", "<b>どのくらい</b>（how long ＋ だれが）"], ["(3)", "the（　）to buy", "<b>買いたい物</b>（＋だれがほしい）"]]) +
  "<p>文の中に入る「どのくらい～か」は、<b>how long ＋ だれが ＋ 動詞</b>の順（疑問文の順にしない）。</p>") +
 first("放送の前に、3つの答えの文の（　）の前後に線を引く。", "（1）は ago がない、（2）は have been friends がうしろにある、などが先にわかる。") +
 step(1, "(1) いつ愛知を出た？",
  wg("my family|^left Aichi|!two years ago.", "私の家族は|愛知を出た|2年前に", "家族は2年前に愛知を出たんだ。", "マイ ファミリィ|レフト アイチ|トゥー イヤァズ アゴウ", "Kenta") +
  boxes([("He left Aichi", "", "fix"), ("two", "2", "a"), ("years", "年", "a"), ("ago", "前に", "a"), (".", "", "fix")]) +
  "<p>答えの文に ago がないので、<b>ago まで</b>書く。</p>") +
 step(2, "(2) エミリーの質問",
  wg("*How long|have you been friends|with him?", "どのくらい|ずっと友達なの|彼と", "彼とはどのくらい友達なの？", "ハウ ロング|ハヴ ユー ビーン フレンズ|ウィズ ヒム", "Emily") +
  dt(["放送", "答えの文"], [["How long <b>have you</b> been friends?", "She asked him how long <b>they have</b> been friends."]]) +
  boxes([("She asked him", "", "fix"), ("how", "どのくらい", "a"), ("long", "", "a"), ("they", "彼らが", "a"), ("have been friends.", "", "fix")])) +
 step(3, "(3) 東京へ行く理由",
  wg("I have been looking for|^some English books|about nature in Japan,|*but|I couldn't find them|!at the bookstores in this city.", "ずっとさがしている|英語の本|日本の自然について|でも|見つからなかった|この町の本屋では", "日本の自然についての英語の本をさがしているけど、この町の本屋では見つからなかった。", "アイ ハヴ ビーン ルッキング フォー|サム イングリッシュ ブックス|アバウト ネイチャァ イン ヂャパン|バット|アイ クドゥント ファインド ゼム|アット ザ ブックストアズ イン ズィス スィティ", "Emily") +
  boxes([("Because the", "", "fix"), ("books", "本", "a"), ("she", "彼女が", "a"), ("wants", "ほしい", "a"), ("to buy are not sold in her city.", "", "fix")])) +
 kotae("(1) two years ago　(2) how long they　(3) books she wants",
  ["(1) He left Aichi（ <span class='r'>two years ago</span> ）.", "(2) She asked him（ <span class='r'>how long they</span> ）have been friends.", "(3) Because the（ <span class='r'>books she wants</span> ）to buy are not sold in her city."]) +
 machi(["(1) two years だけ書く。→ 答えの文に ago がない。", "(2) how long have they と書く。→ 文の中では「だれが」が先（how long they）。", "(3) books she want と書く。→ she なので wants。"]))

CARDS = [HEAD, no1, no2, no3, no4, no5, no6, no7]
