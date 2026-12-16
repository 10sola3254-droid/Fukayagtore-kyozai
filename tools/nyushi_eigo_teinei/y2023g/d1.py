# -*- coding: utf-8 -*-
from tk import *

HEAD = daimon(1, "放送を聞いて答える問題（リスニング）", "28点",
    "No.1〜3 は短い会話と質問（どの写真・どのお弁当・何曜日）、No.4・5 は場面の説明、No.6 は ALT のブラウン先生の週末の話、No.7 は Tomoki と Alice の会話（アメリカで会った友達）。"
    "<br><b>リスニングは、放送の前に「何を聞くか」を決めた人が勝ち。</b>",
    [("No.1〜3", "会話を聞いて、合う絵・時間割を選ぶ", "各2点", 3), ("No.4・5", "場面を聞いて、せりふを選ぶ", "各2点", 3),
     ("No.6", "先生の話を聞いて、3つの質問に答える", "各3点", 2), ("No.7", "会話を聞いて、答えの文の（　）に英語を書く", "各3点", 2)],
    first_=True,
    extra=lis_tips([["First", "まず", "最初にしたこと"], ["just before ～ / right after ～", "～の直前に／～の直後に", "順番"]]))

KANA_NOTE = '<p class="small">英文の上の小さいカタカナは、放送での聞こえ方です。音声は講師デスクの「リスニング台本（音声つき）」で聞けます。</p>'

no1 = (qhead("大問1 No.1", "会話を聞いて、写真を選ぶ", "2点") +
 mondai("会話と質問を聞いて、2人が話している写真を A〜D から1つ選ぶ。" + pic("y23g-no1.png", "95mm")) +
 yaru("ユウジが<b>何をしているときの写真か</b>を選ぶ。") +
 dougu("絵の言葉",
  dt(["絵", "英語", "聞こえ方"], [["A", "watch soccer on TV（テレビで見る）", "ワッチ オン ティーヴィー"], ["B", "watch a game in the stadium（競技場で見る）", "イン ザ ステイディアム"],
                                 ["C", "play soccer（サッカーをする）", "プレイ サカァ"], ["D", "in front of the stadium（競技場の前）", "イン フラント オヴ"]]) +
  "<p>どの絵もサッカー。<b>見ている？ する？　テレビ？ 競技場？</b>を聞き分ける。</p>") +
 first("<b>when</b>（～のとき）のあとを待つ。", "写真をとったときに何をしていたかが when のあとに来る。") +
 step(1, "when のあと",
  wg("My friend took it|*when|we were|!watching a soccer game|!in the stadium.", "友達がとった|～とき|ぼくたちは～していた|サッカーの試合を見て|競技場で",
     "競技場でサッカーの試合を見ていたときに、友達がとってくれた。", "マイ フレンド トゥック イット|ウェン|ウィ ワァ|ワッチング ア サカァ ゲイム|イン ザ ステイディアム", "Yuji") + KANA_NOTE +
  "<p><b>見ている</b>＋<b>競技場で</b>の2つがそろうのは B だけ。</p>") +
 kotae("B", note="競技場で応援している", img=("y23g-no1a.png", "62mm")) +
 machi(["soccer だけ聞いて C（サッカーをしている）にする。→ watching（見ている）。"]))

no2 = (qhead("大問1 No.2", "会話を聞いて、お弁当を選ぶ", "2点") +
 mondai("会話と質問を聞いて、エリカのお弁当を A〜D から1つ選ぶ。" + pic("y23g-no2.png", "95mm")) +
 yaru("<b>エリカの</b>お弁当を選ぶ（トニーのお弁当とまちがえない）。") +
 dougu("見るのは2つだけ", dt(["英語", "意味", "聞こえ方"], [["sausage(s)", "ソーセージ", "ソースィヂズ"], ["strawberries", "いちご", "ストローベリィズ"], ["I don't have any.", "1つもない", "アイ ドウント ハヴ エニィ"]]) +
  "<p>絵のちがいは<b>ソーセージがあるか</b>と<b>いちごがあるか</b>の2つ。</p>") +
 first("「ソーセージ」と「いちご」を待つ。", "その2つで4つの絵がしぼれる。") +
 step(1, "ソーセージはある",
  wg("Your lunch looks good, Erika.|!The sausages|look delicious.", "きみのお弁当はおいしそう、エリカ|ソーセージが|おいしそう", "エリカのお弁当のソーセージがおいしそう。", "ユア ランチ ルックス グッド エリカ|ザ ソースィヂズ|ルック ディリシャス", "Tony") +
  "<p>→ A か D。</p>") +
 step(2, "いちごはない",
  wg("It has strawberries,|*but|!I don't have any.", "（トニーのは）いちごが入っている|でも|私のには1つもない", "あなたのにはいちごが入っているけど、私のにはない。", "イット ハズ ストローベリィズ|バット|アイ ドウント ハヴ エニィ", "Erika") +
  "<p>→ A か C。両方に合うのは <b>A</b>。</p>") +
 kotae("A", note="ソーセージあり・いちごなし", img=("y23g-no2a.png", "62mm")) +
 machi(["strawberries が聞こえて、いちごのある絵にする。→ いちごがあるのは<b>トニー</b>のお弁当。"]))

no3 = (qhead("大問1 No.3", "会話を聞いて、時間割の曜日を選ぶ", "2点") +
 mondai("会話と質問を聞いて、2人が話している曜日を時間割の A〜D から1つ選ぶ。" + pic("y23g-no3.png", "90mm")) +
 yaru("条件を3つ聞いて、合わない曜日を<b>1つずつ消す</b>。") +
 dougu("順番の言葉", dt(["英語", "意味"], [["just before lunch", "昼食の<b>直前</b>（4時間目）"], ["right after math class", "数学の<b>すぐあと</b>"], ["in the afternoon", "午後（5・6時間目）"]])) +
 first("時間割に、英語・数学・理科・音楽の場所を指で追いながら聞く。", "条件が1つ聞こえるたびに、合わない曜日を消せる。") +
 step(1, "英語は4時間目",
  wg("we had English class|*just before lunch", "英語の授業があった|昼食の直前に", "昼食の直前に英語があった。", "ウィ ハッド イングリッシュ クラス|ヂャスト ビフォー ランチ") + "<p>→ B は×</p>") +
 step(2, "数学のすぐあとに理科",
  wg("science class|*right after|math class", "理科の授業|すぐあと|数学の授業", "数学のすぐあとの理科", "サイエンス クラス|ライト アフタァ|マス クラス") + "<p>→ D は理科→数学の順なので×</p>") +
 step(3, "午後に音楽",
  wg("You enjoyed|!music class|in the afternoon.", "楽しんだ|音楽の授業|午後の", "午後の音楽を楽しんだね。", "ユー エンヂョイド|ミューズィック クラス|イン ズィ アフタヌーン") + "<p>→ A は午後が美術なので×。残るのは <b>C</b>。</p>") +
 kotae("C", img=("y23g-no3a.png", "62mm")) +
 machi(["right after を「前」と聞く。→ after は「あと」。数学 → 理科の順。"]))

no4 = (qhead("大問1 No.4", "場面を聞いて、ケンタのせりふを選ぶ", "2点") +
 mondai("場面の説明と質問を聞いて、ケンタが言うせりふを A〜D から1つ選ぶ。<br>"
        "<span class='choices'><span>A What time did you go to bed last night?</span><span>B Where did you play video games?</span><br>"
        "<span>C You have to watch TV every day.</span><span>D You should get up early every day.</span></span>") +
 yaru("ねむそうなジェーンに、ケンタが<b>自然に言うこと</b>を選ぶ。") +
 dougu("選択肢の意味", dt(["選択肢", "意味"], [["A", "きのうの夜は何時に寝たの？"], ["B", "どこでテレビゲームをしたの？"], ["C", "毎日テレビを見なければいけないよ。"], ["D", "毎日早起きしたほうがいいよ。"]])) +
 first("選択肢の意味を先に読む。放送では <b>until late</b>（おそくまで）と <b>sleepy</b>（ねむい）を待つ。", "ジェーンのこまったことがわかれば、返事が決まる。") +
 step(1, "ジェーンのこまったこと",
  wg("she studied for the test|!until late last night.|She's|!really sleepy|*because of that.", "テスト勉強をした|きのうの夜おそくまで|彼女は|とてもねむい|そのせいで",
     "きのうの夜おそくまでテスト勉強をして、そのせいでとてもねむい。", "シー スタディド フォー ザ テスト|アンティル レイト ラスト ナイト|シーズ|リーアリィ スリーピィ|ビコーズ オヴ ザット") +
  "<p>おそくまで起きていた → 「<b>何時に寝たの？</b>」→ A。</p>") +
 kotae("A") +
 machi(["sleepy から D（早起き）にする。→ こまっているのは<b>寝るのがおそかった</b>こと。"]))

no5 = (qhead("大問1 No.5", "場面を聞いて、トムのせりふを選ぶ", "2点") +
 mondai("場面の説明と質問を聞いて、トムが言うせりふを A〜D から1つ選ぶ。<br>"
        "<span class='choices'><span>A Great. Thank you for the map.</span><span>B No. I don't need anything.</span><br>"
        "<span>C Hello. Can I speak to Cathy?</span><span>D Wait there. I'll come to you.</span></span>") +
 yaru("道に迷ったキャシーに、トムが<b>電話で言うこと</b>を選ぶ。") +
 dougu("選択肢の意味", dt(["選択肢", "意味"], [["A", "いいね。地図をありがとう。"], ["B", "いや、何もいらないよ。"], ["C", "もしもし、キャシーさんをお願いします。"], ["D", "そこで待っていて。そっちへ行くよ。"]])) +
 first("放送では <b>but</b> と <b>asks</b>（たのむ）のあとに集中。", "こまったことと、たのんだことがわかれば返事が決まる。") +
 step(1, "こまったこととたのんだこと",
  wg("*but|she|!cannot find his house.", "でも|彼女は|トムの家が見つからない", "でも、トムの家が見つからない。", "バット|シー|キャナット ファインド ヒズ ハウス") +
  wg("she|*asks him|to tell her|!how to get to his house.", "彼女は|トムにたのむ|教えてと|家への行き方を", "家への行き方を教えてとたのむ。", "シー|アスクス ヒム|トゥ テル ハー|ハウ トゥ ゲット トゥ ヒズ ハウス") +
  "<p>キャシーは見えるものを伝えた → トムは場所がわかる → 「<b>そこで待っていて。行くよ</b>」→ D。</p>") +
 kotae("D") +
 machi(["calls（電話する）から C にする。→ 電話をかけたのはキャシー。答えるのはトム。"]))

no6 = (qhead("大問1 No.6", "先生の話を聞いて、3つの質問に答える", "各3点（9点）") +
 mondai("ALT のブラウン先生の話を聞いて、質問(1)〜(3)の答えを A〜D から1つずつ選ぶ。<br><span class='small'>"
        "(1) A 1か月に1回　B 1か月に2回　C 1か月に3回　D 1か月に4回<br>"
        "(2) A サイクリングを楽しんだ　B 昼食を作った　C ほかの家族と話した　D バドミントンをした<br>"
        "(3) A 生徒に公園の話をしてほしかった　B 天気について考えるのが好き　C 桜の花の下で昼食を食べた　D 毎日家にいる必要がある</span>",
        "選択肢は英語で書いてあります。上は日本語にしたものです。") +
 yaru("(1) <b>回数</b>、(2) <b>最初にしたこと</b>、(3) <b>話に合う文</b>。質問は最後に流れるので、選択肢を先に読んで予想しておく。") +
 dougu("待つ言葉", dt(["質問", "待つ言葉", "意味"], [["(1)", "twice a month", "1か月に<b>2回</b>（once＝1回、twice＝2回）"], ["(2)", "First", "<b>まず</b>（最初）"], ["(3)", "選択肢と同じ言葉", "cherry blossoms など"]])) +
 first("選択肢から「回数・最初・内容」が聞かれると予想して、話の順番どおりにメモする。", "話は「回数 → 最初 → そのあと」の順に進む。") +
 step(1, "(1) 回数",
  wg("We go there|!twice a month.", "私たちはそこへ行く|1か月に2回", "1か月に2回行きます。", "ウィ ゴウ ゼア|トワイス ア マンス", "Brown") + "<p>→ B</p>") +
 step(2, "(2) First のあと",
  wg("*First,|!I played badminton|with my children.", "まず|バドミントンをした|子どもたちと", "まず子どもたちとバドミントンをしました。", "ファースト|アイ プレイド バドミントン|ウィズ マイ チルドレン") +
  dt(["順番", "したこと"], [["1", "<b>バドミントン</b>"], ["2", "桜の下で昼食（サンドイッチは子どもが作った）"], ["3", "サイクリング"]]) + "<p>→ D</p>") +
 step(3, "(3) 選択肢と同じ言葉",
  wg("After that,|we had lunch|!under the cherry blossoms.", "そのあと|昼食を食べた|桜の花の下で", "そのあと、桜の花の下で昼食を食べました。", "アフタァ ザット|ウィ ハッド ランチ|アンダァ ザ チェリィ ブラッサムズ") +
  ox([("A", "公園の話をしてほしかった", "×", "話", "話してほしいのは<b>先週末</b>のこと"), ("B", "天気について考えるのが好き", "×", "ない", "言っていない"),
      ("C", "桜の花の下で昼食", "○", "○", "上の文"), ("D", "毎日家にいる必要", "×", "逆", "公園でくつろぐ")])) +
 kotae("(1) B　(2) D　(3) C") +
 machi(["(2) B（昼食を作った）にする。→ サンドイッチを作ったのは<b>子どもたち</b>。", "(2) A にする。→ サイクリングは<b>最後</b>。"]))

no7 = (qhead("大問1 No.7", "会話を聞いて、答えの文の（　）に英語を書く", "各3点（9点）") +
 mondai("Tomoki と Alice の会話を聞いて、(1)〜(3)の答えの文の（　）に英語を書きなさい。<br><span class='en'>"
        "(1) When did Tomoki take the pictures in the U.S.? → He took them last（　　）.<br>"
        "(2) Where was Tomoki's friend, David, on the bus? → He was standing（　　）Tomoki.<br>"
        "(3) Why was Tomoki surprised at the airport? → Because he（　　）David there again.</span>") +
 yaru("（　）の<b>前とうしろ</b>を先に読み、入る言葉の種類（いつ・どこ・動詞）を決めてから聞く。") +
 dougu("（　）に入る言葉の種類", dt(["", "前後", "入る言葉"], [["(1)", "last（　）", "<b>いつ</b>：summer / week など"], ["(2)", "standing（　）Tomoki", "<b>場所</b>：next to（となりに）"], ["(3)", "he（　）David", "<b>動詞の過去形</b>：saw / met"]])) +
 first("放送の前に、3つの答えの文を読んでおく。", "聞く場所がわかると、聞きのがさない。") +
 step(1, "(1) いつ？",
  wg("I took them|when I traveled to the U.S.|!last summer.", "それらをとった|アメリカを旅行したとき|去年の夏", "去年の夏、アメリカを旅行したときにとった。", "アイ トゥック ゼム|ウェン アイ トラヴェルド トゥ ザ ユーエス|ラスト サマァ", "Tomoki") +
  boxes([("He took them last", "", "fix"), ("summer", "夏", "a"), (".", "", "fix")])) +
 step(2, "(2) どこ？",
  wg("he was standing|!next to|me", "彼は立っていた|～のとなりに|ぼく", "彼はぼくのとなりに立っていた。", "ヒー ワズ スタンディング|ネクスト トゥ|ミー", "Tomoki") +
  "<p>放送の me は、答えの文では Tomoki。</p>" + boxes([("He was standing", "", "fix"), ("next", "となり", "a"), ("to", "に", "a"), ("Tomoki.", "", "fix")])) +
 step(3, "(3) なぜおどろいた？",
  wg("I went to the airport …|and|!I saw him|there!|*I was really surprised|to see him again.", "空港に行った|そして|彼に会った|そこで|本当におどろいた|また会えて",
     "空港で彼に会った！また会えて本当におどろいた。", "アイ ウェント トゥ ズィ エアポート|アンド|アイ ソー ヒム|ゼア|アイ ワズ リーアリィ サプライズド|トゥ スィー ヒム アゲン", "Tomoki") +
  boxes([("Because he", "", "fix"), ("saw", "会った（see の過去）", "a"), ("David there again.", "", "fix")])) +
 kotae("(1) summer　(2) next to　(3) saw", ["(1) He took them last（ <span class='r'>summer</span> ）.", "(2) He was standing（ <span class='r'>next to</span> ）Tomoki.", "(3) Because he（ <span class='r'>saw</span> ）David there again."], note="(3) は met も正解") +
 machi(["(2) next だけ書く。→ next to の2語。", "(3) see と書く。→ 過去のことなので saw。", "(3) saw him と書く。→ うしろに David があるので him はいらない。"]))

CARDS = [HEAD, no1, no2, no3, no4, no5, no6, no7]
