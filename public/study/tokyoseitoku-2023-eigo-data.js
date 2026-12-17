/* 東京成徳大学深谷高校 2023年度 英語 — 1問ずつ学習のデータ（tools/tokyoseitoku_eigo_study/conv.py で作成。手で直さない） */
window.APP = {
"id": "tokyoseitoku-2023-eigo",
"title": "東京成徳深谷 2023年度 英語",
"short": "東京成徳 2023 英語",
"daimon": [
{
"n": 1,
"title": "メッセージ（ケイコとイギリスにいるユイ）",
"qs": [
{
"s": "(1)",
"q": "文中の（ ① ）に入る単語は？<br>Can you help me ( ① ) some school homework?",
"ch": [
"by",
"for",
"to",
"with"
],
"a": 3,
"g": true,
"kai": {
"pt": "聞かれていること：help me（私を手伝う）と some school homework（学校の宿題）をつなぐ語。",
"ox": [
"by　<small>（形が合わない）</small>",
"for　～のために　<small>（形が合わない：「宿題のために」と考えやすいが、help のあとは with）</small>",
"to　<small>（形が合わない）</small>",
"with　<small>（正解：help ＋ 人 ＋ with ～）</small>"
],
"miss": "help のあとは with とセットで覚える。Can you ～? ＝「～してくれない？」（お願い）。"
},
"more": "<div class=\"stp\"><div class=\"n\">1</div><div class=\"b\">空所の前後を見る。<div class=\"blk\"><div class=\"c k0\"><b>Can you help</b><span>手伝ってくれない？</span></div><div class=\"c k3\"><b>me</b><span>私を</span></div><div class=\"c k4\"><b>( ① )</b><span>？</span></div><div class=\"c k2\"><b>some school homework</b><span>学校の宿題</span></div></div></div></div><div class=\"stp\"><div class=\"n\">2</div><div class=\"b\">「人」と「手伝う内容」をつなぐ決まった形 ＝ <b>help ＋ 人 ＋ with ＋ こと</b>（人の～を手伝う）。</div></div>",
"tr": [
[
"Can you help me / with some school homework?",
"手伝ってくれる？ / 学校の宿題を",
"答えを入れた文"
]
]
},
{
"s": "(2)",
"q": "ケイコがユイに助けを求めていることは何ですか。",
"ch": [
"a report",
"English vocabulary",
"some homework",
"her cell phone"
],
"a": 2,
"kai": {
"pt": "聞かれていること：ケイコが<b>助けてほしい</b>こと。お願いの言い方 <b>Can you help me ～?</b> の文。",
"ox": [
"レポート　<small>（本文にない：report は出てこない）</small>",
"英単語　<small>（本文にない：本文にない）</small>",
"宿題　<small>（正解：❷ some school homework）</small>",
"彼女の携帯電話　<small>（ちがう：携帯は宿題のテーマに出てくるだけ）</small>"
],
"miss": "homework（宿題）は数えない名詞。homeworks にしない。"
},
"more": "<div class=\"cmp\"><div><div class=\"h\">問題の言葉</div><span class=\"en\">some homework</span><br><small>宿題</small></div><div class=\"o\"><div class=\"h\">＝ 本文の言葉</div><span class=\"en\">❷ Can you help me ( ① ) some school homework?</span><br><small>学校の宿題を手伝ってくれない？</small></div></div>",
"tr": [
[
"a report",
"レポート",
"ア"
],
[
"English vocabulary",
"英単語",
"イ"
],
[
"some homework",
"宿題",
"ウ"
],
[
"her cell phone",
"彼女の携帯電話",
"エ"
]
]
},
{
"s": "(3)",
"q": "ケイコは毎日どのくらいの時間、携帯電話を使っていますか。",
"ch": [
"1日に250分",
"1日に2時間",
"1日に4時間以上",
"日によって異なる"
],
"a": 1,
"kai": {
"pt": "聞かれていること：<b>ケイコの</b>使う時間。本文には時間の数字が3つあるので、<b>だれの</b>時間かを区別する。<br>I can <b>only</b> use it for two hours ＝ 私は2時間<b>しか</b>使えない。it ＝ cell phone。",
"ox": [
"1日に250分　<small>（人がちがう：日本の高校生の70％の数字）</small>",
"1日に2時間　<small>（正解：❷ I can only use it for two hours every day）</small>",
"1日に4時間以上　<small>（人がちがう：一部の生徒（some students）の数字）</small>",
"日によって異なる　<small>（ちがう：every day（毎日）2時間）</small>"
],
"miss": "最初に出てくる250分を選ばない。それはケイコではなく「日本の高校生の70％」。"
},
"more": "<table class=\"vt\"><tr><th>本文</th><th>だれのこと</th><th>時間</th></tr><tr><td>70 % of high school students … for 250 minutes a day</td><td>日本の高校生の70％</td><td>250分</td></tr><tr class=o><td>I can only use it for two hours every day</td><td>ケイコ（I）</td><td>2時間</td></tr><tr><td>some students use cell phones for more than four hours a day</td><td>一部の生徒</td><td>4時間以上</td></tr></table>",
"tr": []
},
{
"s": "(4)",
"q": "イギリスの学校と日本の学校の違いについて正しいものは？",
"ch": [
"イギリスの生徒は日本の生徒より携帯電話を長時間使います。",
"イギリスの学校では、授業中に携帯電話を使用することは許可されていません。",
"イギリスの生徒は放課後、塾に通うので、携帯電話は使いません。",
"学校に滞在する時間の長さは、イギリスと日本でほぼ同じです。"
],
"a": 1,
"kai": {
"pt": "聞かれていること：イギリスの学校について<b>正しい</b>もの。ユイの返信❷の In England のあとを読む。<br>allow ＝ 許可する。A <b>but not</b> B ＝「Aはよいが、Bはだめ」。",
"ox": [
"イギリスの生徒は日本の生徒より携帯を長く使う　<small>（本文と逆：日本は250分、イギリスは約3時間（180分））</small>",
"イギリスでは授業中に携帯を使えない　<small>（正解：but not in class time）</small>",
"放課後、塾に通うので携帯を使わない　<small>（本文と逆：there is no cram school（塾はない））</small>",
"学校にいる時間は同じくらい　<small>（本文と逆：School days are shorter here（こちらのほうが短い））</small>"
]
},
"more": "<div class=\"cmp\"><div><div class=\"h\">問題の言葉</div><span class=\"en\">授業中に携帯電話を使用することは許可されていない</span><br><small></small></div><div class=\"o\"><div class=\"h\">＝ 本文の言葉</div><span class=\"en\">many schools allow cell phones but not in class time</span><br><small>多くの学校は携帯を許可している、でも授業時間はだめ</small></div></div>",
"tr": []
},
{
"s": "(5)",
"q": "文中の（ ② ）に入る単語は？<br>Are you still getting into ( ② ) using your cell phone?",
"ch": [
"fun",
"peace",
"success",
"trouble"
],
"a": 3,
"g": true,
"kai": {
"pt": "聞かれていること：（ ② ）が<b>よいこと</b>か<b>悪いこと</b>か。すぐあとの文で決める。",
"ox": [
"fun　楽しみ　<small>（本文と逆：よいこと）</small>",
"peace　平和　<small>（本文と逆：よいこと）</small>",
"success　成功　<small>（本文と逆：よいこと）</small>",
"trouble　面倒なこと　<small>（正解：get into trouble）</small>"
]
},
"more": "<div class=\"stp\"><div class=\"n\">1</div><div class=\"b\">すぐあとの文を読む。<div class=\"blk\"><div class=\"c k0\"><b>I told you</b><span>言ったでしょ</span></div><div class=\"c k1\"><b>to study more</b><span>もっと勉強して</span></div><div class=\"c k4\"><b>and message less!</b><span>メッセージは減らして</span></div></div></div></div><div class=\"stp\"><div class=\"n\">2</div><div class=\"b\">ユイはケイコに<b>注意</b>している → 携帯で<b>悪いこと</b>になっている。</div></div><div class=\"stp\"><div class=\"n\">3</div><div class=\"b\">決まった形 <b>get into trouble</b> ＝ 面倒なことになる・困ったことになる。</div></div>",
"tr": [
[
"Are you still getting / into trouble / using your cell phone?",
"あなたはまだなっていますか / 困ったことに / 携帯電話を使って",
"答えを入れた文"
]
]
},
{
"s": "(6)",
"q": "イギリスの生徒が授業でよく使うものは何ですか。その組み合わせは？",
"ch": [
"tablets and cell phones",
"cell phones and computers",
"computers and tablets",
"tablets and TVs"
],
"a": 2,
"kai": {
"pt": "聞かれていること：<b>授業で</b>よく使うもの。「授業で」＝ <b>in class</b>。<br>順番は逆だが、同じ組み合わせ。携帯は「いらない」（we don't need cell phones）。",
"ox": [
"タブレットと携帯電話　<small>（一部だけ合う：携帯は授業ではいらない）</small>",
"携帯電話とコンピューター　<small>（一部だけ合う：携帯は授業ではいらない）</small>",
"コンピューターとタブレット　<small>（正解：tablets and computers in class）</small>",
"タブレットとテレビ　<small>（一部だけ合う：TV は放課後の話）</small>"
]
},
"more": "<div class=\"cmp\"><div><div class=\"h\">問題の言葉</div><span class=\"en\">computers and tablets</span><br><small>コンピューターとタブレット</small></div><div class=\"o\"><div class=\"h\">＝ 本文の言葉</div><span class=\"en\">We often use tablets and computers in class</span><br><small>授業ではよくタブレットとコンピューターを使う</small></div></div>",
"tr": [
[
"tablets and cell phones",
"タブレットと携帯電話",
"ア"
],
[
"cell phones and computers",
"携帯電話とコンピューター",
"イ"
],
[
"computers and tablets",
"コンピューターとタブレット",
"ウ"
],
[
"tablets and TVs",
"タブレットとテレビ",
"エ"
]
]
},
{
"s": "(7)",
"q": "文中の（ ③ ）に入る単語は？<br>My homestay parents ( ③ ) strict about cell phones, but I try to be careful.",
"ch": [
"weren't",
"aren't",
"are",
"were"
],
"a": 1,
"g": true,
"kai": {
"pt": "聞かれていること：ホームステイ先の両親は携帯に厳しい<b>のか、厳しくないのか</b>。いつの話か。",
"ox": [
"weren't　厳しくなかった　<small>（時がちがう：今の話（I try））</small>",
"aren't　厳しくない　<small>（正解：but の反対 ＋ 現在）</small>",
"are　厳しい　<small>（本文と逆：but でつながらない）</small>",
"were　厳しかった　<small>（本文と逆）</small>"
],
"miss": "ケイコの親が strict（厳しい）なので are を選ばない。ここはユイのホームステイ先の親の話。"
},
"more": "<div class=\"stp\"><div class=\"n\">1</div><div class=\"b\">but の前後をくらべる。<div class=\"blk\"><div class=\"c k4\"><b>My homestay parents ( ③ ) strict</b><span>両親は厳しく？</span></div><div class=\"c k0\"><b>but</b><span>でも</span></div><div class=\"c k1\"><b>I try to be careful</b><span>私は気をつけている</span></div></div></div></div><div class=\"stp\"><div class=\"n\">2</div><div class=\"b\">but の前後は<b>反対</b>の内容。「でも<b>私は</b>気をつけている」→ 両親は厳しく<b>ない</b>。</div></div><div class=\"stp\"><div class=\"n\">3</div><div class=\"b\">I try（現在形）なので今の話 → 現在の否定 <b>aren't</b>。</div></div>",
"tr": [
[
"My homestay parents / aren't strict / about cell phones, / but I try / to be careful.",
"ホームステイ先の両親は / きびしくない / 携帯電話について / でも私は～しようとしている / 気をつけること",
"答えを入れた文"
]
]
},
{
"s": "(8)",
"q": "イギリス滞在中に、ユイが携帯電話をあまり使わない理由は何ですか。",
"ch": [
"Her homestay brother loves his cell phone.",
"Her parents are strict about cell phones.",
"She wants to stay in the U.K. for longer than six months.",
"She thinks it is important to talk to her homestay parents."
],
"a": 3,
"kai": {
"pt": "聞かれていること：携帯を<b>あまり使わない</b>理由。「携帯を使うのが少ない」＝ <b>use my phone less</b>。",
"ox": [
"ホームステイ先の兄弟が携帯が大好き　<small>（人がちがう：兄弟の話で、理由ではない）</small>",
"両親が携帯に厳しい　<small>（本文と逆：③ aren't（厳しくない））</small>",
"6か月より長くいたい　<small>（ちがう：理由ではない）</small>",
"ホストの両親と話すのが大切だと思っている　<small>（正解：That ＝ 毎日2人と話すこと）</small>"
]
},
"more": "<div class=\"stp\"><div class=\"n\">1</div><div class=\"b\">use my phone less の文を見つける。<div class=\"blk\"><div class=\"c k4\"><b>That</b><span>そのことが</span></div><div class=\"c k0\"><b>has helped me</b><span>私の役に立った</span></div><div class=\"c k2\"><b>to use my phone less</b><span>携帯を使うのを減らすのに</span></div></div></div></div><div class=\"stp\"><div class=\"n\">2</div><div class=\"b\">That が何をさすか、直前の文を見る。<div class=\"blk\"><div class=\"c k4\"><b>I talk to them every day</b><span>毎日ホストの両親と話す</span></div><div class=\"c k0\"><b>because I want to improve my English</b><span>英語を上達させたいから</span></div></div></div></div><div class=\"cmp\"><div><div class=\"h\">問題の言葉</div><span class=\"en\">it is important to talk to her homestay parents</span><br><small>ホストの両親と話すことが大切</small></div><div class=\"o\"><div class=\"h\">＝ 本文の言葉</div><span class=\"en\">I talk to them every day … That has helped me to use my phone less.</span><br><small>毎日2人と話す…そのことが携帯を減らすのに役立った</small></div></div>",
"tr": [
[
"Her homestay brother / loves his cell phone.",
"ホームステイ先の兄弟は / 携帯電話が大好き",
"ア"
],
[
"Her parents are strict / about cell phones.",
"彼女の両親はきびしい / 携帯電話について",
"イ"
],
[
"She wants to stay / in the U.K. / for longer than six months.",
"彼女は滞在したい / イギリスに / 6か月より長く",
"ウ"
],
[
"She thinks / it is important / to talk to her homestay parents.",
"彼女は思っている / 大切だと / ホームステイ先の両親と話すことが",
"エ"
]
]
}
],
"words": [
[
"debate",
"ディベイト",
"討論"
],
[
"homestay",
"ホウムステイ",
"ホームステイ"
],
[
"research",
"リサーチ",
"調べる"
],
[
"teenager",
"ティーンエイジャア",
"10代の若者"
],
[
"social media",
"ソウシャル ミーディア",
"SNS"
],
[
"strict",
"ストリクト",
"厳しい"
],
[
"cell phone",
"セル フォウン",
"携帯電話"
],
[
"app(lication)",
"アップ",
"アプリ"
],
[
"turn off",
"ターン オーフ",
"（電源を）切る"
],
[
"get into trouble",
"トラブル",
"面倒なことになる"
],
[
"allow",
"アラウ",
"許可する"
],
[
"in class",
"イン クラス",
"授業で"
],
[
"on the other hand",
"アン ジ アザ ハンド",
"その一方で"
],
[
"cram school",
"クラム スクール",
"塾"
],
[
"be careful",
"ケアフル",
"気をつける"
],
[
"improve",
"インプルーヴ",
"上達させる"
],
[
"less",
"レス",
"より少なく"
],
[
"can't wait to ～",
"キャント ウェイト",
"～が待ちきれない"
]
],
"passage": {
"title": "ケイコとイギリスにいるユイのメッセージ",
"lines": [
{
"en": "Your teacher asked you / to think about information / for a debate class next week.",
"ja": "先生があなたに頼みました / 情報について考えるように / 来週の討論の授業のための。",
"spk": "",
"id": []
},
{
"en": "You sent a message / to a Japanese friend / who is on a homestay in the U.K.",
"ja": "あなたはメッセージを送りました / 日本人の友達に / イギリスでホームステイ中の。",
"spk": "",
"id": []
},
{
"p": "ケイコのメッセージ（14:56）"
},
{
"en": "Hey, Yui. / How is school and homestay in England?",
"ja": "ねえ、ユイ。 / イギリスの学校とホームステイはどう？",
"spk": "ケイコ❶",
"id": []
},
{
"en": "I love hearing your stories / about your life there.",
"ja": "あなたの話を聞くのが大好き / そっちの生活についての。",
"spk": "",
"id": []
},
{
"en": "Can you help me ( ① ) some school homework?",
"ja": "学校の宿題を手伝ってくれない？",
"spk": "ケイコ❷",
"id": [
2
]
},
{
"en": "I have to research / about teenagers and social media.",
"ja": "調べなければいけないの / 10代とSNSについて。",
"spk": "",
"id": []
},
{
"en": "I read online / that 70 % of high school students in Japan / use cell phones for 250 minutes a day.",
"ja": "ネットで読んだ / 日本の高校生の70％が / 1日250分携帯を使っているって。",
"spk": "",
"id": []
},
{
"en": "My parents are strict, / and I can only use it for two hours every day.",
"ja": "私の親は厳しくて、 / 毎日2時間しか使えないの。",
"spk": "",
"id": [
3
]
},
{
"en": "I was surprised / that some students use cell phones / for more than four hours a day.",
"ja": "おどろいた / 携帯を使う生徒もいることに / 1日4時間以上も。",
"spk": "",
"id": []
},
{
"en": "I also checked / how Japanese children use their cell phones.",
"ja": "それに調べた / 日本の子どもが携帯をどう使っているか。",
"spk": "",
"id": []
},
{
"en": "Most students use / messaging apps, games and video apps.",
"ja": "ほとんどの生徒が使っている / メッセージアプリ、ゲーム、動画アプリを。",
"spk": "",
"id": []
},
{
"en": "At school now, / we use study support applications.",
"ja": "今、学校では / 勉強サポートのアプリを使っている。",
"spk": "",
"id": []
},
{
"en": "But my parents make me turn off the other apps / when I study!",
"ja": "でも親は、ほかのアプリを切らせるの / 私が勉強するときは！",
"spk": "",
"id": []
},
{
"en": "What about in England? / Are your English classmates the same / as Japanese high school students?",
"ja": "イギリスではどう？ / イギリスのクラスメートは同じ？ / 日本の高校生と。",
"spk": "ケイコ❸",
"id": []
},
{
"en": "I have to go now / because I have a lot to do! / I'll call you soon! / Keiko",
"ja": "もう行かなきゃ / やることがたくさんあるから！ / すぐ電話するね！ / ケイコ",
"spk": "",
"id": []
},
{
"p": "ユイの返信（18:56）"
},
{
"en": "Keiko! / Are you still getting into ( ② ) using your cell phone?",
"ja": "ケイコ！ / まだ携帯を使って（②）になっているの？",
"spk": "ユイ❶",
"id": [
5
]
},
{
"en": "I told you to study more and message less!",
"ja": "もっと勉強して、メッセージは減らしてって言ったでしょ！",
"spk": "",
"id": [
5
]
},
{
"en": "High school life is great here. / I want to stay for longer than six months.",
"ja": "こっちの高校生活はすばらしいよ。 / 6か月より長くいたいな。",
"spk": "",
"id": []
},
{
"en": "I like your homework. / It's interesting to think about that.",
"ja": "その宿題いいね。 / それについて考えるのはおもしろい。",
"spk": "ユイ❷",
"id": []
},
{
"en": "In England, / many schools allow cell phones / but not in class time.",
"ja": "イギリスでは、 / 多くの学校が携帯を許可している / でも授業時間はだめ。",
"spk": "",
"id": [
4
]
},
{
"en": "We often use tablets and computers in class, / and our teachers say / we don't need cell phones.",
"ja": "授業ではよくタブレットとコンピューターを使う、 / それに先生たちは言う / 携帯はいらないって。",
"spk": "",
"id": [
6
]
},
{
"en": "On the other hand, / my homestay brother loves his cell phone.",
"ja": "その一方で、 / ホームステイ先の兄弟は携帯が大好き。",
"spk": "",
"id": []
},
{
"en": "English students are like Japanese students!",
"ja": "イギリスの生徒も日本の生徒と同じだね！",
"spk": "",
"id": []
},
{
"en": "Most students use cell phones / for about three hours a day, / but they also play games and watch TV.",
"ja": "ほとんどの生徒は携帯を使う / 1日約3時間、 / でもゲームをしたりテレビを見たりもする。",
"spk": "",
"id": []
},
{
"en": "School days are shorter here, / and there is no cram school.",
"ja": "こっちは学校の時間が短くて、 / 塾もない。",
"spk": "",
"id": [
4
]
},
{
"en": "My homestay parents ( ③ ) strict about cell phones, / but I try to be careful.",
"ja": "ホームステイ先の両親は携帯に厳しく（③）、 / でも私は気をつけるようにしている。",
"spk": "",
"id": [
7
]
},
{
"en": "I talk to them every day / because I want to improve my English.",
"ja": "毎日2人と話す / 英語を上達させたいから。",
"spk": "",
"id": [
8
]
},
{
"en": "That has helped me to use my phone less.",
"ja": "そのことが、携帯を使うのを減らすのに役立っているの。",
"spk": "",
"id": [
8
]
},
{
"en": "Can't wait to speak to you!! / Yui",
"ja": "話すのが待ちきれない！！ / ユイ",
"spk": "",
"id": []
}
]
}
},
{
"n": 2,
"title": "案内文（成徳 奈良への修学旅行）",
"qs": [
{
"s": "(1)",
"q": "文中の（ ① ）に入る語（句）は？<br>This year, the special excursion for students ( ① ) Japanese history will go to Nara.",
"ch": [
"interested",
"interesting",
"are interesting",
"interested in"
],
"a": 3,
"g": true,
"kai": {
"pt": "聞かれていること：students（生徒）と Japanese history（日本史）をつなぐ形。",
"ox": [
"interested　<small>（形が合わない：in がないと history につながらない）</small>",
"interesting　おもしろい　<small>（意味が合わない：生徒が「おもしろい」になる）</small>",
"are interesting　<small>（形が合わない：動詞が2つになる（will go がある））</small>",
"interested in　<small>（正解：名詞 ＋ interested in ～）</small>"
],
"miss": "「人が興味をもつ」は interested、「ものがおもしろい」は interesting。"
},
"more": "<div class=\"stp\"><div class=\"n\">1</div><div class=\"b\">文の骨組みを見る。動詞は will go。<div class=\"blk\"><div class=\"c k0\"><b>the special excursion</b><span>特別な旅行は</span></div><div class=\"c k1\"><b>for students</b><span>生徒のための</span></div><div class=\"c k4\"><b>( ① ) Japanese history</b><span>日本史に？</span></div><div class=\"c k0\"><b>will go to Nara</b><span>奈良に行く</span></div></div></div></div><div class=\"stp\"><div class=\"n\">2</div><div class=\"b\">空所から history までは students を<b>後ろから説明</b>するまとまり。「日本史に興味がある生徒」にする。</div></div><div class=\"stp\"><div class=\"n\">3</div><div class=\"b\">be interested in ～ の be がなくなった形。<div class=\"blk\"><div class=\"c k1\"><b>students</b><span>生徒</span></div><div class=\"c k4\"><b>interested in</b><span>～に興味がある</span></div><div class=\"c k2\"><b>Japanese history</b><span>日本史</span></div></div></div></div>",
"tr": [
[
"This year, / the special excursion / for students / interested in Japanese history / will go to Nara.",
"今年 / 特別な遠足は / 生徒のための / 日本史に興味がある / 奈良へ行く",
"答えを入れた文"
]
]
},
{
"s": "(2)",
"q": "奈良の旅行に参加できるのは誰ですか。",
"ch": [
"1年生から3年生までのすべての生徒",
"1年生から3年生までの奈良へ行ったことのない生徒",
"日本史の授業を選択している生徒",
"4〜5人のグループで応募する生徒"
],
"a": 0,
"kai": {
"pt": "聞かれていること：旅行に<b>申しこめる</b>人。「申しこむ」＝ <b>apply for</b>。<br>any ＝「どの～でも」。grade ＝ 学年。条件は何もついていない。",
"ox": [
"1〜3年のすべての生徒　<small>（正解：Any student from Grades 1-3）</small>",
"奈良へ行ったことのない生徒　<small>（本文にない：そんな条件はない）</small>",
"日本史の授業を選んでいる生徒　<small>（本文にない：授業の話は出てこない）</small>",
"4〜5人のグループで応募する生徒　<small>（ちがう：4〜5人は寝室を使う人数）</small>"
]
},
"more": "<div class=\"cmp\"><div><div class=\"h\">問題の言葉</div><span class=\"en\">1年生から3年生までのすべての生徒</span><br><small></small></div><div class=\"o\"><div class=\"h\">＝ 本文の言葉</div><span class=\"en\">Any student from Grades 1-3 can apply for the trip.</span><br><small>1〜3年のどの生徒でも申しこめる</small></div></div>",
"tr": []
},
{
"s": "(3)",
"q": "30人以上の応募があった場合、参加する生徒はどのように選びますか。",
"ch": [
"担任の先生が生徒を選ぶ",
"抽選で30名の生徒を選ぶ",
"日本史に詳しい知識を持つ生徒を選ぶ",
"特別な宿題を提出した生徒を選ぶ"
],
"a": 1,
"kai": {
"pt": "聞かれていること：30人より<b>多く</b>申しこみがあったときの<b>選び方</b>。<br>lottery ＝ 抽選（くじ引き）。注を見る。more than 30 ＝ 30より多い。",
"ox": [
"担任の先生が選ぶ　<small>（ちがう：担任にはまず用紙をわたすだけ）</small>",
"抽選で30名を選ぶ　<small>（正解：a lottery will be used）</small>",
"日本史に詳しい生徒を選ぶ　<small>（本文にない：本文にない）</small>",
"特別な宿題を出した生徒を選ぶ　<small>（時がちがう：宿題は旅行のためのもの）</small>"
]
},
"more": "<div class=\"cmp\"><div><div class=\"h\">問題の言葉</div><span class=\"en\">抽選で選ぶ</span><br><small></small></div><div class=\"o\"><div class=\"h\">＝ 本文の言葉</div><span class=\"en\">If there are more than 30 student applications, a lottery will be used to choose names.</span><br><small>申しこみが30より多ければ、名前を選ぶのに抽選を使う</small></div></div>",
"tr": []
},
{
"s": "(4)",
"q": "文中の（ ② ）に入る最も適切な日にちは？",
"ch": [
"May 6",
"May 31",
"Sep 1",
"Sep 30"
],
"a": 1,
"g": true,
"kai": {
"pt": "聞かれていること：the end of this month（<b>今月の終わり</b>）の日にち。",
"ox": [
"5月6日　<small>（ちがう：案内を出した日（月の終わりではない））</small>",
"5月31日　<small>（正解：this month ＝ 5月の終わり）</small>",
"9月1日　<small>（時がちがう：9月は旅行の月）</small>",
"9月30日　<small>（時がちがう：9月は旅行の月）</small>"
],
"miss": "旅行がある9月の日付を選ばない。this month（今月）は案内を出した月。"
},
"more": "<div class=\"stp\"><div class=\"n\">1</div><div class=\"b\">「今月」が何月かを決める。<div class=\"blk\"><div class=\"c k4\"><b>May 6 (Fri)</b><span>案内を出した日 ＝ 5月6日</span></div></div></div></div><div class=\"stp\"><div class=\"n\">2</div><div class=\"b\">今月 ＝ <b>5月</b>。5月は31日まで → 今月の終わり ＝ <b>May 31</b>。</div></div>",
"tr": []
},
{
"s": "(5)",
"q": "文中の（ ③ ）に入る語（句）は？<br>4 p.m. Leave Nara Station　8 p.m. ( ③ ) Kumagaya Station",
"ch": [
"Reach",
"Finish",
"Change",
"Get on"
],
"a": 0,
"g": true,
"kai": {
"pt": "聞かれていること：奈良駅を出発した4時間後に、熊谷駅で<b>何をするか</b>。",
"ox": [
"Reach　～に着く　<small>（正解：reach ＝ arrive at ＝ get to）</small>",
"Finish　～を終える　<small>（意味が合わない）</small>",
"Change　～を変える　<small>（意味が合わない）</small>",
"Get on　（乗り物に）乗る　<small>（意味が合わない：帰ってきてから乗るのはおかしい）</small>"
]
},
"more": "<div class=\"stp\"><div class=\"n\">1</div><div class=\"b\">前の予定から考える。<div class=\"blk\"><div class=\"c k0\"><b>4 p.m. Leave Nara Station</b><span>奈良駅を出発</span></div><div class=\"c k0\"><b>→</b><span></span></div><div class=\"c k4\"><b>8 p.m. ( ③ ) Kumagaya Station</b><span>熊谷駅に？</span></div></div></div></div><div class=\"stp\"><div class=\"n\">2</div><div class=\"b\">初日は 8 a.m. Leave Kumagaya Station（熊谷駅を出発）。最後は熊谷駅に<b>もどって着く</b>。</div></div><div class=\"stp\"><div class=\"n\">3</div><div class=\"b\">「着く」＝ <b>reach</b>。後ろにすぐ場所を置く（reach to にしない）。</div></div>",
"tr": [
[
"4 p.m. / Leave Nara Station / 8 p.m. / Reach Kumagaya Station",
"午後4時 / 奈良駅を出発 / 午後8時 / 熊谷駅に到着",
"答えを入れた文"
]
]
},
{
"s": "(6)",
"q": "生徒は、いつお土産を買うことができますか。",
"ch": [
"火曜日と水曜日",
"水曜日と木曜日",
"月曜日と火曜日",
"4日間いつでも買える"
],
"a": 1,
"kai": {
"pt": "聞かれていること：おみやげを<b>買える</b>時間がある日。表から Free time（自由時間）と Shopping time（買い物の時間）を探す。",
"ox": [
"火曜日と水曜日　<small>（一部だけ合う：火曜日は買い物の時間がない）</small>",
"水曜日と木曜日　<small>（正解：Free time ＋ Shopping time）</small>",
"月曜日と火曜日　<small>（ちがう：どちらも自由時間がない）</small>",
"4日間いつでも　<small>（ちがう：月・火はない）</small>"
]
},
"more": "<table class=\"vt\"><tr><th>日</th><th>時間</th><th>予定</th></tr><tr><td>月</td><td>－</td><td>自由時間・買い物なし</td></tr><tr><td>火</td><td>－</td><td>自由時間・買い物なし</td></tr><tr class=o><td>水</td><td>11 a.m.</td><td>Free time（自由時間）</td></tr><tr class=o><td>木</td><td>3 p.m.</td><td>Shopping time（買い物の時間）</td></tr></table>",
"tr": []
},
{
"s": "(7)",
"q": "How is Thursday different from the other days?",
"ch": [
"They will catch a train.",
"They will go to a temple.",
"Lunch is an hour later.",
"It starts earlier than the other days."
],
"a": 2,
"kai": {
"pt": "聞かれていること：木曜日が<b>ほかの日とちがう</b>ところ。be different from ～ ＝ ～とちがう。<br>木曜日<b>だけ</b>ちがうのは昼食。ほかの日は 1 p.m.、木曜日は 2 p.m. → <b>1時間おそい</b>。",
"ox": [
"電車に乗る　<small>（一部だけ合う：月曜日も電車（新幹線））</small>",
"お寺に行く　<small>（一部だけ合う：火曜日も東大寺）</small>",
"昼食が1時間おそい　<small>（正解：2 p.m. Lunch（ほかは 1 p.m.））</small>",
"ほかの日より早く始まる　<small>（ちがう：月曜日の 8 a.m. のほうが早い）</small>"
],
"miss": "木曜日にもあるだけでは「ちがい」にならない。ほかの日にないことを選ぶ。"
},
"more": "<table class=\"vt\"><tr><th>日</th><th>最初の予定</th><th>Lunch</th><th>電車</th><th>お寺（Temple）</th></tr><tr><td>月</td><td>8 a.m.</td><td>1 p.m.</td><td class=\"o\">○ 新幹線</td><td>－</td></tr><tr><td>火</td><td>10 a.m.</td><td>1 p.m.</td><td>－</td><td class=\"o\">○ 東大寺</td></tr><tr><td>水</td><td>10 a.m.</td><td>1 p.m.</td><td>－</td><td>－（春日大社は神社）</td></tr><tr class=o><td>木</td><td>9 a.m.</td><td>2 p.m.</td><td class=\"o\">○</td><td class=\"o\">○ 法隆寺</td></tr></table>",
"tr": [
[
"How is Thursday different / from the other days?",
"木曜日はどうちがうか / ほかの日と",
"問題"
],
[
"They will catch / a train.",
"彼らは乗る / 電車に",
"ア"
],
[
"They will go / to a temple.",
"彼らは行く / お寺へ",
"イ"
],
[
"Lunch is / an hour later.",
"昼食は / 1時間おそい",
"ウ"
],
[
"It starts earlier / than the other days.",
"早く始まる / ほかの日より",
"エ"
]
]
}
],
"words": [
[
"excursion",
"イクスカージョン",
"修学旅行"
],
[
"be interested in ～",
"インタレスティド",
"～に興味がある"
],
[
"grade",
"グレイド",
"学年"
],
[
"apply for ～",
"アプライ",
"～に申しこむ"
],
[
"homeroom teacher",
"ホウムルーム",
"担任の先生"
],
[
"maximum",
"マクシマム",
"最大の"
],
[
"available",
"アヴェイラブル",
"利用できる"
],
[
"by ～",
"バイ",
"～までに"
],
[
"application",
"アプリケイション",
"申しこみ"
],
[
"lottery",
"ラタリィ",
"抽選"
],
[
"leave",
"リーヴ",
"出発する"
],
[
"arrive at ～",
"アライヴ",
"～に着く"
],
[
"feed",
"フィード",
"えさをやる"
],
[
"free time",
"フリー タイム",
"自由時間"
],
[
"treasure hunt",
"トレジャ ハント",
"宝さがし"
],
[
"reach",
"リーチ",
"～に着く"
],
[
"cost",
"コースト",
"費用"
],
[
"share",
"シェア",
"いっしょに使う"
]
],
"passage": {
"title": "Seitoku Excursion to Nara ＝ 成徳 奈良への修学旅行のお知らせ",
"lines": [
{
"en": "May 6 (Fri) / Seitoku Excursion to Nara",
"ja": "5月6日（金） / 成徳 奈良への修学旅行",
"spk": "",
"id": [
4
]
},
{
"en": "This year, / the special excursion for students ( ① ) Japanese history / will go to Nara.",
"ja": "今年、 / 日本史に（①）生徒のための特別な旅行は / 奈良に行きます。",
"spk": "",
"id": [
1
]
},
{
"en": "Any student from Grades 1-3 / can apply for the trip.",
"ja": "1〜3年のどの生徒でも / この旅行に申しこめます。",
"spk": "",
"id": [
2
]
},
{
"en": "Please write your name and class number below / if you are interested.",
"ja": "下に名前とクラス番号を書いてください / 興味があれば。",
"spk": "",
"id": []
},
{
"en": "Give it to your homeroom teacher first.",
"ja": "まず担任の先生にわたしてください。",
"spk": "",
"id": []
},
{
"p": "Date and Time: September 26 (Mon) to September 29 (Thu)（日時：9月26日（月）〜9月29日（木））"
},
{
"en": "❖ There is a maximum number of spaces available. / Only 30 students can go.",
"ja": "❖ 参加できる人数には上限があります。 / 30人しか行けません。",
"spk": "",
"id": []
},
{
"en": "❖ You will need to apply / by the end of this month ( ② ).",
"ja": "❖ 申しこむ必要があります / 今月の終わり（②）までに。",
"spk": "",
"id": [
4
]
},
{
"en": "❖ If there are more than 30 student applications, / a lottery will be used to choose names.",
"ja": "❖ 生徒の申しこみが30より多ければ、 / 名前を選ぶのに抽選を使います。",
"spk": "",
"id": [
3
]
},
{
"p": "Schedule（スケジュール表）"
},
{
"html": "<div class=\"ptbl\"><table class=\"vt\" ><tr><th>Monday, Sep 26（月）</th><th>Tuesday, Sep 27（火）</th><th>Wednesday, Sep 28（水）</th><th>Thursday, Sep 29（木）</th></tr><tr><td>8 a.m. Leave Kumagaya Station (Shinkansen)<br>12 p.m. Arrive at Nara Station<br>1 p.m. Lunch<br>2 p.m. Nara Park and feed deer<br>4 p.m. Go to the hotel</td><td>10 a.m. Nara National Museum<br>12 p.m. Class photos<br>1 p.m. Lunch<br>2 p.m. Visit Tōdai-ji Temple<br>4 p.m. Crawl through Buddha's Nostril</td><td>10 a.m. Kasuga Taisha Shrine<br><span class=\"mq\" data-q=\"6\">11 a.m. Free time</span><br>1 p.m. Lunch<br>2 p.m. Treasure Hunt around Nara Park<br>4 p.m. Green Tea party</td><td><span class=\"mq\" data-q=\"7\">9 a.m.</span> Hōryū-ji Temple<br><span class=\"mq\" data-q=\"7\">2 p.m. Lunch</span><br><span class=\"mq\" data-q=\"6\">3 p.m. Shopping time</span><br><span class=\"mq\" data-q=\"5\">4 p.m. Leave Nara Station</span><br><span class=\"mq\" data-q=\"5\">8 p.m. ( ③ ) Kumagaya Station</span></td></tr></table><div class=\"small\" style=\"color:#555\">表の訳：Leave 出発／Arrive at 到着／feed deer 鹿にえさをやる／Class photos クラス写真／Crawl through Buddha's Nostril 大仏殿の柱のくぐり抜け／Free time 自由時間／Treasure Hunt 宝さがし／Green Tea party お茶会／Shopping time 買い物の時間</div></div>",
"id": [
5,
6,
7
]
},
{
"en": "❖ The final cost of the excursion / will be announced on May 30.",
"ja": "❖ 旅行の最終的な費用は / 5月30日に発表されます。",
"spk": "",
"id": []
},
{
"en": "❖ 4-5 students will share a bedroom.",
"ja": "❖ 4〜5人で1つの寝室を使います。",
"spk": "",
"id": []
},
{
"en": "❖ There will be special homework for the trip.",
"ja": "❖ 旅行のための特別な宿題があります。",
"spk": "",
"id": []
}
]
}
},
{
"n": 3,
"title": "チャット（マリとハルカのホームステイ先）",
"qs": [
{
"s": "(1)",
"q": "Why does Mari want to go on a homestay?",
"ch": [
"She wants to study about koalas in Australia.",
"She wants to go to America or New Zealand.",
"She wants to have a koala in Austria.",
"She wants to hold a koala in Australia."
],
"a": 3,
"kai": {
"pt": "聞かれていること：マリがホームステイに行きたい<b>理由</b>（したいこと）。<br>❸の Austria（オーストリア）は<b>言いまちがい</b>。❹❺で Australia（オーストラリア）に直している。",
"ox": [
"オーストラリアでコアラについて勉強したい　<small>（ちがう：study about koalas ではなく hold（だっこする））</small>",
"アメリカかニュージーランドに行きたい　<small>（人がちがう：ハルカの話）</small>",
"オーストリアでコアラを飼いたい　<small>（ちがう：Austria は言いまちがい／have ではなく hold）</small>",
"オーストラリアでコアラをだっこしたい　<small>（正解：❸ hold a koala ＋ ❺ Australia）</small>"
],
"miss": "❸の Austria のままウを選ばない。会話はあとで直されることがある。"
},
"more": "<div class=\"cmp\"><div><div class=\"h\">問題の言葉</div><span class=\"en\">hold a koala</span><br><small>コアラをだっこする</small></div><div class=\"o\"><div class=\"h\">＝ 本文の言葉</div><span class=\"en\">❸ I want to hold a koala.</span><br><small>コアラをだっこしたい</small></div><div><div class=\"h\">問題の言葉</div><span class=\"en\">in Australia</span><br><small>オーストラリアで</small></div><div class=\"o\"><div class=\"h\">＝ 本文の言葉</div><span class=\"en\">❹ You mean Australia? → ❺ Yeah, Australia!</span><br><small>オーストラリアのこと？ → そう、オーストラリア！</small></div></div>",
"tr": [
[
"Why does Mari want / to go on a homestay?",
"なぜマリは～したいのか / ホームステイに行くこと",
"問題"
],
[
"She wants to study / about koalas / in Australia.",
"彼女は勉強したい / コアラについて / オーストラリアで",
"ア"
],
[
"She wants to go / to America or New Zealand.",
"彼女は行きたい / アメリカかニュージーランドへ",
"イ"
],
[
"She wants to have a koala / in Austria.",
"彼女はコアラを飼いたい / オーストリアで",
"ウ"
],
[
"She wants to hold a koala / in Australia.",
"彼女はコアラをだっこしたい / オーストラリアで",
"エ"
]
]
},
{
"s": "(2)",
"q": "What did the new teacher say about Brisbane?",
"ch": [
"Brisbane is two thousand kilometers from Japan.",
"Brisbane people love outdoor sports and going to the beach.",
"It's a great place for outdoor sports and going to the beach.",
"It's cheaper than homestay in America."
],
"a": 1,
"kai": {
"pt": "聞かれていること：新しい先生が言ったこと。「先生が言った」＝ <b>He said</b>。<br>❻ the new English teacher … is from there（先生はブリスベン出身）。<b>they</b> ＝ ブリスベンの<b>人々</b>。",
"ox": [
"ブリスベンは日本から2000キロ　<small>（人がちがう：❿ハルカの言葉で、NZまでの話）</small>",
"ブリスベンの人は外のスポーツとビーチが大好き　<small>（正解：❽ He said they love …）</small>",
"外のスポーツやビーチによい場所だ　<small>（ちがう：先生が言ったのは「人々が大好き」）</small>",
"アメリカのホームステイより安い　<small>（人がちがう：❿ハルカの言葉（NZの話））</small>"
],
"miss": "ウは内容が似ているが、主語が「場所（It）」になっている。先生の言葉は they（人々）が love。"
},
"more": "<div class=\"cmp\"><div><div class=\"h\">問題の言葉</div><span class=\"en\">Brisbane people love outdoor sports</span><br><small>ブリスベンの人は外のスポーツが大好き</small></div><div class=\"o\"><div class=\"h\">＝ 本文の言葉</div><span class=\"en\">❽ He said they love outdoor sports and going to the beach.</span><br><small>先生は、彼らは外のスポーツとビーチに行くことが大好きだと言った</small></div></div>",
"tr": [
[
"What did the new teacher say / about Brisbane?",
"新しい先生は何と言ったか / ブリスベンについて",
"問題"
],
[
"Brisbane is / two thousand kilometers / from Japan.",
"ブリスベンは / 2000キロメートル / 日本から",
"ア"
],
[
"Brisbane people love / outdoor sports / and going to the beach.",
"ブリスベンの人々は大好き / 屋外のスポーツが / そして浜辺へ行くことが",
"イ"
],
[
"It's a great place / for outdoor sports / and going to the beach.",
"すばらしい場所だ / 屋外のスポーツに / そして浜辺へ行くのに",
"ウ"
],
[
"It's cheaper / than homestay in America.",
"より安い / アメリカのホームステイより",
"エ"
]
]
},
{
"s": "(3)",
"q": "What do Haruka's parents think about her homestay plans?",
"ch": [
"It is better to go to Australia or New Zealand.",
"She can eat lots of lamb and play rugby.",
"They don't want her to go on a homestay.",
"They don't want to pay too much money."
],
"a": 3,
"kai": {
"pt": "聞かれていること：ハルカの<b>両親</b>の考え。my parents の文を探す。",
"ox": [
"オーストラリアかNZがよい　<small>（本文にない：オーストラリアは両親の話に出てこない）</small>",
"ラム肉を食べてラグビーができる　<small>（人がちがう：⓫マリの言葉）</small>",
"ホームステイに行ってほしくない　<small>（本文と逆：NZなら行ってよい）</small>",
"お金をたくさん払いたくない　<small>（正解：❿ cheaper … so my parents like it）</small>"
]
},
"more": "<div class=\"stp\"><div class=\"n\">1</div><div class=\"b\">my parents が出てくる文を読む。<div class=\"blk\"><div class=\"c k4\"><b>New Zealand is cheaper than America,</b><span>NZはアメリカより安い</span></div><div class=\"c k0\"><b>so</b><span>だから</span></div><div class=\"c k1\"><b>my parents like it more</b><span>両親はそっちが好き</span></div></div></div></div><div class=\"stp\"><div class=\"n\">2</div><div class=\"b\">cheaper ＝ cheap（安い）の比較級。<b>安い</b>ほうがいい ＝ お金をたくさん<b>払いたくない</b>。</div></div><div class=\"cmp\"><div><div class=\"h\">問題の言葉</div><span class=\"en\">don't want to pay too much money</span><br><small>お金を払いすぎたくない</small></div><div class=\"o\"><div class=\"h\">＝ 本文の言葉</div><span class=\"en\">❿ New Zealand is cheaper than America, so my parents like it more.</span><br><small>NZのほうが安いから、両親はそっちが好き</small></div></div>",
"tr": [
[
"What do Haruka's parents think / about her homestay plans?",
"ハルカの両親はどう思っているか / 彼女のホームステイの計画について",
"問題"
],
[
"It is better / to go to Australia or New Zealand.",
"～のほうがよい / オーストラリアかニュージーランドへ行くこと",
"ア"
],
[
"She can eat lots of lamb / and play rugby.",
"彼女は子羊の肉をたくさん食べられる / そしてラグビーができる",
"イ"
],
[
"They don't want her / to go on a homestay.",
"彼らは彼女に～してほしくない / ホームステイに行くこと",
"ウ"
],
[
"They don't want to pay / too much money.",
"彼らははらいたくない / たくさんのお金を",
"エ"
]
]
},
{
"s": "(4)",
"q": "What does Mari think about Haruka's plan?",
"ch": [
"Going to New Zealand sounds better for her.",
"Her parents shouldn't think about money.",
"It's a better idea to go to America or Australia.",
"She should ask the new teacher about the food and weather."
],
"a": 0,
"kai": {
"pt": "聞かれていること：ハルカの計画について、<b>マリ</b>がどう思っているか。マリの最後の発言。",
"ox": [
"NZに行くほうがよさそう　<small>（正解：⓫ that's a better idea）</small>",
"両親はお金のことを考えるべきでない　<small>（本文と逆：マリは両親の考えに賛成）</small>",
"アメリカかオーストラリアがよい　<small>（ちがう：that ＝ NZ）</small>",
"新しい先生に食べ物と天気を聞くべき　<small>（人がちがう：❼マリ自身のブリスベンの話）</small>"
],
"miss": "エを選ばない。先生に聞くのは、マリが自分のブリスベンのために言ったこと。"
},
"more": "<div class=\"stp\"><div class=\"n\">1</div><div class=\"b\">マリの最後の発言を読む。<div class=\"blk\"><div class=\"c k0\"><b>Maybe</b><span>たぶん</span></div><div class=\"c k4\"><b>that</b><span>それ</span></div><div class=\"c k1\"><b>'s a better idea</b><span>のほうがいい考え</span></div></div></div></div><div class=\"stp\"><div class=\"n\">2</div><div class=\"b\">that ＝ 直前の❿「ニュージーランドに行くこと」。ラム肉やラグビーもニュージーランドの名物。</div></div><div class=\"cmp\"><div><div class=\"h\">問題の言葉</div><span class=\"en\">Going to New Zealand sounds better</span><br><small>NZに行くのがよさそう</small></div><div class=\"o\"><div class=\"h\">＝ 本文の言葉</div><span class=\"en\">⓫ Maybe that's a better idea.</span><br><small>たぶんそのほうがいい考えだね</small></div></div>",
"tr": [
[
"What does Mari think / about Haruka's plan?",
"マリはどう思っているか / ハルカの計画について",
"問題"
],
[
"Going to New Zealand / sounds better / for her.",
"ニュージーランドへ行くことは / よさそうだ / 彼女にとって",
"ア"
],
[
"Her parents shouldn't think / about money.",
"彼女の両親は考えるべきではない / お金について",
"イ"
],
[
"It's a better idea / to go to America or Australia.",
"よりよい考えだ / アメリカかオーストラリアへ行くことは",
"ウ"
],
[
"She should ask the new teacher / about the food and weather.",
"彼女は新しい先生にたずねるべきだ / 食べ物と天気について",
"エ"
]
]
}
],
"words": [
[
"decide",
"ディサイド",
"決める"
],
[
"homestay trip",
"ホウムステイ トリップ",
"ホームステイの旅"
],
[
"hold",
"ホウルド",
"だく・持つ"
],
[
"koala",
"コウアーラ",
"コアラ"
],
[
"You mean ～?",
"ミーン",
"～のこと？"
],
[
"Austria",
"オーストリア",
"オーストリア"
],
[
"Australia",
"オーストレイリア",
"オーストラリア"
],
[
"weather",
"ウェザ",
"天気"
],
[
"outdoor",
"アウトドー",
"屋外の"
],
[
"far from ～",
"ファー",
"～から遠い"
],
[
"each other",
"イーチ アザ",
"おたがい"
],
[
"thousand",
"サウザンド",
"千"
],
[
"cheap",
"チープ",
"安い"
],
[
"lamb",
"ラム",
"子羊の肉"
],
[
"rugby",
"ラグビィ",
"ラグビー"
]
],
"passage": {
"title": "マリとハルカのチャット",
"lines": [
{
"en": "Have you decided / which homestay trip you are going on?",
"ja": "もう決めた？ / どのホームステイの旅に行くか。",
"spk": "❶ Mari",
"id": []
},
{
"en": "I want to go to America, / but my parents think New Zealand is better. / What about you?",
"ja": "私はアメリカに行きたい、 / でも両親はニュージーランドのほうがいいと思っている。 / あなたは？",
"spk": "❷ Haruka",
"id": []
},
{
"en": "Maybe Austria! / I want to hold a koala. / Oh, and study!",
"ja": "たぶんオーストリア！ / コアラをだっこしたいの。 / あ、それと勉強！",
"spk": "❸ Mari",
"id": [
1
]
},
{
"en": "You mean Australia? / It's too cold in Austria for koalas!",
"ja": "オーストラリアのこと？ / オーストリアはコアラには寒すぎるよ！",
"spk": "❹ Haruka",
"id": [
1
]
},
{
"en": "Oh no! / Yeah, Australia! / I read about Brisbane / and it looks like a great place.",
"ja": "しまった！ / そう、オーストラリア！ / ブリスベンについて読んだの / すばらしい場所みたい。",
"spk": "❺ Mari",
"id": [
1
]
},
{
"en": "I saw that too. / It looks hot there, / but the new English teacher at school is from there.",
"ja": "私もそれ見た。 / 暑そうだね、 / でも学校の新しい英語の先生はそこの出身だよ。",
"spk": "❻ Haruka",
"id": [
2
]
},
{
"en": "New teacher? / I didn't know. / I should ask him / about the food and weather.",
"ja": "新しい先生？ / 知らなかった。 / 先生に聞いてみるべきだね / 食べ物と天気について。",
"spk": "❼ Mari",
"id": []
},
{
"en": "He said they love outdoor sports / and going to the beach.",
"ja": "先生は、彼らは外のスポーツが大好きだと言っていたよ / それにビーチに行くことも。",
"spk": "❽ Haruka",
"id": [
2
]
},
{
"en": "Wow! I want to go. / If you go to New Zealand, / we won't be far from each other.",
"ja": "わあ！行きたい。 / あなたがニュージーランドに行くなら、 / おたがい遠くないね。",
"spk": "❾ Mari",
"id": []
},
{
"en": "It's over two thousand kilometers! / But closer than America.",
"ja": "2000キロ以上あるよ！ / でもアメリカよりは近い。",
"spk": "❿ Haruka",
"id": []
},
{
"en": "I think New Zealand is cheaper than America, / so my parents like it more.",
"ja": "ニュージーランドはアメリカより安いと思う、 / だから両親はそっちのほうが好きなの。",
"spk": "",
"id": [
3
]
},
{
"en": "Maybe that's a better idea. / And you can eat lots of lamb / and play rugby!",
"ja": "たぶんそのほうがいい考えだね。 / それにラム肉をたくさん食べられるし / ラグビーもできるよ！",
"spk": "⓫ Mari",
"id": [
4
]
}
]
}
},
{
"n": 4,
"title": "単語の説明（定義）",
"qs": [
{
"s": "(1)",
"q": "a book of plain paper or paper with lines, for writing on",
"ch": [
"dictionary",
"note",
"notebook",
"textbook"
],
"a": 2,
"kai": {
"pt": "聞かれていること：<b>本</b>の形で、<b>無地か線のある紙</b>で、<b>書くため</b>のもの。",
"miss": "日本語の「ノート」は英語で notebook。note は「メモ・短い手紙」。"
},
"more": "<table class=\"vt\"><tr><th>選択肢</th><th>本の形（a book）</th><th>書くための白い紙・線の紙</th></tr><tr><td>ア dictionary（辞書）</td><td class=\"o\">○</td><td class=\"x\">× 読むもの</td></tr><tr><td>イ note（メモ）</td><td class=\"x\">× 1枚</td><td class=\"o\">○</td></tr><tr class=o><td>ウ notebook（ノート）</td><td class=\"o\">○</td><td class=\"o\">○</td></tr><tr><td>エ textbook（教科書）</td><td class=\"o\">○</td><td class=\"x\">× 読むもの</td></tr></table>",
"tr": [
[
"a book / of plain paper / or paper with lines, / for writing on",
"本 / 無地の紙の / または線のある紙の / 書きこむための",
"問題"
]
]
},
{
"s": "(2)",
"q": "the 11th month of the year, between October and December",
"ch": [
"August",
"July",
"November",
"September"
],
"a": 2,
"kai": {
"pt": "聞かれていること：1年の<b>11番目</b>の月で、<b>10月と12月の間</b>。",
"miss": "11th ＝ eleventh（11番目の）。October ＝ 10月、December ＝ 12月。"
},
"more": "<table class=\"vt\"><tr><th>選択肢</th><th>何月</th><th>10月と12月の間</th></tr><tr><td>ア August</td><td>8月</td><td class=\"x\">×</td></tr><tr><td>イ July</td><td>7月</td><td class=\"x\">×</td></tr><tr class=o><td>ウ November</td><td>11月</td><td class=\"o\">○</td></tr><tr><td>エ September</td><td>9月</td><td class=\"x\">×</td></tr></table>",
"tr": [
[
"the 11th month / of the year, / between October and December",
"11番目の月 / 1年の / 10月と12月の間の",
"問題"
]
]
},
{
"s": "(3)",
"q": "the main meal of the day, eaten in the middle of the day or the evening",
"ch": [
"breakfast",
"dinner",
"lunch",
"supper"
],
"a": 1,
"kai": {
"pt": "聞かれていること：1日の<b>主な（いちばんしっかりした）食事</b>で、<b>昼か夜</b>に食べるもの。",
"miss": "dinner は1日でいちばんしっかり食べる食事。ふつうは夕食だが、昼に食べることもある。"
},
"more": "<table class=\"vt\"><tr><th>選択肢</th><th>1日の主な食事（main meal）</th><th>昼または夜に食べる</th></tr><tr><td>ア breakfast（朝食）</td><td class=\"x\">×</td><td class=\"x\">× 朝</td></tr><tr class=o><td>イ dinner（1日の主な食事）</td><td class=\"o\">○</td><td class=\"o\">○ 昼でも夜でも</td></tr><tr><td>ウ lunch（昼食）</td><td class=\"x\">× 軽い食事</td><td>昼だけ</td></tr><tr><td>エ supper（軽い夕食）</td><td class=\"x\">×</td><td>夜だけ</td></tr></table>",
"tr": [
[
"the main meal / of the day, / eaten / in the middle of the day / or the evening",
"主な食事 / 1日の / 食べられる / 昼に / または夕方に",
"問題"
]
]
},
{
"s": "(4)",
"q": "a game played on a table by two or four players who hit a plastic ball to each other across a net",
"ch": [
"soccer",
"table tennis",
"tennis",
"volleyball"
],
"a": 1,
"kai": {
"pt": "聞かれていること：<b>テーブルの上</b>で、<b>2人か4人</b>が、<b>ネットごし</b>にプラスチックのボールを打ち合うゲーム。",
"miss": "テニスも2人か4人でネットごしに打つが、テーブルの上ではない。"
},
"more": "<table class=\"vt\"><tr><th>選択肢</th><th>テーブルの上</th><th>2人か4人</th><th>ネットごしに打ち合う</th></tr><tr><td>ア soccer</td><td class=\"x\">×</td><td class=\"x\">×</td><td class=\"x\">×</td></tr><tr class=o><td>イ table tennis（卓球）</td><td class=\"o\">○</td><td class=\"o\">○</td><td class=\"o\">○</td></tr><tr><td>ウ tennis</td><td class=\"x\">×</td><td class=\"o\">○</td><td class=\"o\">○</td></tr><tr><td>エ volleyball</td><td class=\"x\">×</td><td class=\"x\">×</td><td class=\"o\">○</td></tr></table>",
"tr": [
[
"a game / played on a table / by two or four players / who hit a plastic ball / to each other / across a net",
"競技 / 台の上で行われる / 2人か4人の選手によって / プラスチックの球を打つ / おたがいに / ネットごしに",
"問題"
]
]
}
],
"words": [
[
"plain",
"プレイン",
"無地の"
],
[
"line",
"ライン",
"線"
],
[
"write on ～",
"ライト アン",
"～に書く"
],
[
"month",
"マンス",
"月"
],
[
"between A and B",
"ビトウィーン",
"AとBの間"
],
[
"main",
"メイン",
"主な"
],
[
"meal",
"ミール",
"食事"
],
[
"player",
"プレイア",
"選手"
],
[
"across a net",
"アクロース",
"ネットごしに"
]
]
},
{
"n": 5,
"title": "書きかえ（ほぼ同じ意味の文）",
"qs": [
{
"s": "(1)",
"q": "<span class='en'>I'm so hungry that I can't concentrate. Let's eat out right now.<br>I'm（　　）hungry to concentrate. Let's eat out right now.</span><div style=\"font-size:14px;color:#8a5a00;margin-top:6px\">本番は（　）に<b>書く</b>問題。ここでは選んで答えよう。答えのつづりも覚えよう！</div>",
"ch": [
"too",
"enough",
"very",
"so"
],
"a": 0,
"g": true,
"kai": {
"pt": "聞かれていること：<b>so … that I can't</b> がなくなり、<b>to</b> が出てきたときの語。",
"done": "I'm（ too ）hungry to concentrate. Let's eat out right now.",
"miss": "too だけで「できない」の意味をふくむ。not はいらない。"
},
"more": "<div class=\"stp\"><div class=\"n\">1</div><div class=\"b\">2つの文を並べ、変わった所を見つける。<div class=\"blk\"><div class=\"c k0\"><b>I'm</b><span>私は</span></div><div class=\"c k3\"><b>so hungry</b><span>とてもおなかがすいている</span></div><div class=\"c k4\"><b>that I can't</b><span>ので～できない</span></div><div class=\"c k1\"><b>concentrate</b><span>集中する</span></div></div><br><div class=\"blk\"><div class=\"c k0\"><b>I'm</b><span>私は</span></div><div class=\"c k3\"><b>(　　) hungry</b><span>？おなかがすいている</span></div><div class=\"c k4\"><b>to</b><span>～するには</span></div><div class=\"c k1\"><b>concentrate</b><span>集中する</span></div></div></div></div><div class=\"stp\"><div class=\"n\">2</div><div class=\"b\">「おなかがすき<b>すぎて</b>集中<b>できない</b>」＝ <b>too ＋ 形容詞 ＋ to ＋ 動詞の原形</b>。</div></div><table class=\"vt\"><tr><th>形</th><th>意味</th></tr><tr><td>so ～ that 人 can't …</td><td>とても～なので…できない</td></tr><tr class=o><td>too ～ to …</td><td>～すぎて…できない</td></tr></table>",
"tr": [
[
"I'm so hungry / that I can't concentrate. / Let's eat out / right now.",
"私はとてもおなかがすいている / 集中できないほど / 外で食べよう / 今すぐ",
"上の文"
],
[
"I'm too hungry / to concentrate.",
"私はおなかがすきすぎて / 集中できない",
"答えを入れた文"
]
]
},
{
"s": "(2)",
"q": "<span class='en'>I have to go to school on foot today, because I've lost my bike key.<br>I've lost my bike key, so I have to（　　）to school today.</span><div style=\"font-size:14px;color:#8a5a00;margin-top:6px\">本番は（　）に<b>書く</b>問題。ここでは選んで答えよう。答えのつづりも覚えよう！</div>",
"ch": [
"drive",
"ride",
"walk",
"run"
],
"a": 2,
"g": true,
"kai": {
"pt": "聞かれていること：<b>go … on foot</b>（歩いて行く）を<b>1語</b>で言う。",
"done": "I've lost my bike key, so I have to（ walk ）to school today.",
"miss": "because（理由）と so（だから）で、文の前後が入れかわっているだけ。意味は同じ。"
},
"more": "<div class=\"stp\"><div class=\"n\">1</div><div class=\"b\">2つの文を並べ、変わった所を見つける。<div class=\"blk\"><div class=\"c k0\"><b>I have to</b><span>～しなければならない</span></div><div class=\"c k3\"><b>go</b><span>行く</span></div><div class=\"c k1\"><b>to school</b><span>学校へ</span></div><div class=\"c k4\"><b>on foot</b><span>歩いて</span></div></div><br><div class=\"blk\"><div class=\"c k0\"><b>I have to</b><span>～しなければならない</span></div><div class=\"c k3\"><b>(　　)</b><span>？</span></div><div class=\"c k1\"><b>to school</b><span>学校へ</span></div></div></div></div><div class=\"stp\"><div class=\"n\">2</div><div class=\"b\">on foot（歩いて）がなくなった → 「歩いて行く」を1語で ＝ <b>walk</b>。have to のあとなので原形のまま。</div></div>",
"tr": [
[
"I have to go to school / on foot today, / because I've lost / my bike key.",
"学校へ行かなければならない / 今日は歩いて / なぜならなくしてしまったから / 自転車のかぎを",
"上の文"
],
[
"I've lost my bike key, / so I have to walk / to school today.",
"自転車のかぎをなくした / だから歩かなければならない / 今日は学校まで",
"答えを入れた文"
]
]
},
{
"s": "(3)",
"q": "<span class='en'>My father is a good cook. He bakes delicious cakes!<br>My father is good（　　）cooking. He bakes delicious cakes!</span><div style=\"font-size:14px;color:#8a5a00;margin-top:6px\">本番は（　）に<b>書く</b>問題。ここでは選んで答えよう。答えのつづりも覚えよう！</div>",
"ch": [
"for",
"with",
"in",
"at"
],
"a": 3,
"g": true,
"kai": {
"pt": "聞かれていること：「上手な料理人だ」を「<b>料理するのが上手だ</b>」に言いかえる語。",
"done": "My father is good（ at ）cooking. He bakes delicious cakes!",
"miss": "cook は「料理する」のほかに「料理人」の意味もある。a good cook ＝ 料理が上手な人（cooker ではない）。"
},
"more": "<div class=\"stp\"><div class=\"n\">1</div><div class=\"b\">2つの文を並べ、変わった所を見つける。<div class=\"blk\"><div class=\"c k0\"><b>My father is</b><span>父は</span></div><div class=\"c k3\"><b>a good cook</b><span>上手な料理人だ</span></div></div><br><div class=\"blk\"><div class=\"c k0\"><b>My father is</b><span>父は</span></div><div class=\"c k4\"><b>good (　　) cooking</b><span>料理が上手だ</span></div></div></div></div><div class=\"stp\"><div class=\"n\">2</div><div class=\"b\">「～が上手だ」＝ <b>be good at ～</b>。at のあとなので cook が <b>cooking</b>（ing の形）になっている。</div></div>",
"tr": [
[
"My father is a good cook. / He bakes delicious cakes!",
"父は料理が上手です / おいしいケーキを焼きます",
"上の文"
],
[
"My father is good / at cooking.",
"父は得意です / 料理が",
"答えを入れた文"
]
]
}
]
},
{
"n": 6,
"title": "文法の選択",
"qs": [
{
"s": "(1)",
"q": "What is your favorite book（　　）in English? ― Harry Potter!",
"ch": [
"is writing",
"is written",
"writing",
"written"
],
"a": 3,
"g": true,
"kai": {
"pt": "聞かれていること：本が「書く」のか、「<b>書かれた</b>」のか。",
"ox": [
"is writing　<small>（形が合わない：is が2つになる）</small>",
"is written　<small>（形が合わない：is が2つになる）</small>",
"writing　書いている　<small>（意味が合わない：本が書くことになる）</small>",
"written　書かれた　<small>（正解：名詞 ＋ 過去分詞）</small>"
],
"miss": "「もの ＋ ～された」は過去分詞、「人 ＋ ～している」は ing。"
},
"more": "<div class=\"stp\"><div class=\"n\">1</div><div class=\"b\">文の骨組みを見る。動詞は is（もう1つ入れられない）。<div class=\"blk\"><div class=\"c k0\"><b>What</b><span>何</span></div><div class=\"c k0\"><b>is</b><span>ですか</span></div><div class=\"c k1\"><b>your favorite book</b><span>あなたの好きな本</span></div><div class=\"c k4\"><b>(　　) in English?</b><span>英語で？</span></div></div></div></div><div class=\"stp\"><div class=\"n\">2</div><div class=\"b\">本は「書く」のではなく<b>書かれる</b> → 過去分詞 <b>written</b> が後ろから説明する。<div class=\"blk\"><div class=\"c k1\"><b>your favorite book</b><span>あなたの好きな本</span></div><div class=\"c k4\"><b>written in English</b><span>英語で書かれた</span></div></div></div></div>",
"tr": [
[
"What is your favorite book / written in English?",
"あなたのいちばん好きな本は何ですか / 英語で書かれた",
"答えを入れた文"
],
[
"Harry Potter!",
"ハリー・ポッター！",
"返事"
]
]
},
{
"s": "(2)",
"q": "（　　）I take off my shoes here? ― No, you don't have to.",
"ch": [
"Have",
"Must",
"Shall",
"Will"
],
"a": 1,
"g": true,
"kai": {
"pt": "聞かれていること：答え <b>No, you don't have to.</b>（その必要はありません）に合う質問。<br>「ここでくつをぬがなければなりませんか」→「いいえ、その必要はありません」。",
"ox": [
"Have　<small>（形が合わない：Have I take は文にならない）</small>",
"Must　<small>（正解：Must I ～? ― No, you don't have to.）</small>",
"Shall　<small>（意味が合わない：答えは No, thank you. になる）</small>",
"Will　<small>（意味が合わない）</small>"
],
"miss": "Must I ～? に No で答えるときは must not（してはいけない）ではなく don't have to（しなくてよい）。"
},
"more": "<table class=\"vt\"><tr><th>質問</th><th>答え方</th></tr><tr class=o><td>Must I ～?（～しなければなりませんか）</td><td>Yes, you must. ／ No, you don't have to.</td></tr><tr><td>Shall I ～?（～しましょうか）</td><td>Yes, please. ／ No, thank you.</td></tr><tr><td>Will you ～?（～してくれますか）</td><td>Sure. ／ Sorry, I can't.</td></tr></table>",
"tr": [
[
"Must I take off my shoes / here?",
"くつをぬがなければなりませんか / ここで",
"答えを入れた文"
],
[
"No, / you don't have to.",
"いいえ / その必要はありません",
"返事"
]
]
},
{
"s": "(3)",
"q": "If you（　　）free tomorrow, can you go to Hanazono Outlet Mall with me? ― Sure!",
"ch": [
"are",
"be",
"will",
"will be"
],
"a": 0,
"g": true,
"kai": {
"pt": "聞かれていること：<b>If</b>（もし～なら）のまとまりの中の動詞の形。<br>tomorrow（明日）の話でも、<b>if のまとまりの中では現在形</b>。主語は you → <b>are</b>。",
"ox": [
"are　<small>（正解：if ＋ 主語 ＋ 現在形）</small>",
"be　<small>（形が合わない：原形は主語のあとに置けない）</small>",
"will　<small>（形が合わない：free の前に be がない）</small>",
"will be　<small>（時がちがう：if の中は未来でも現在形）</small>"
],
"miss": "tomorrow につられて will be を選ばない。"
},
"more": "<div class=\"blk\"><div class=\"c k1\"><b>If</b><span>もし</span></div><div class=\"c k2\"><b>you</b><span>あなたが</span></div><div class=\"c k4\"><b>are free</b><span>ひまなら</span></div><div class=\"c k0\"><b>tomorrow,</b><span>明日</span></div><div class=\"op\">→</div><div class=\"c k3\"><b>can you go …?</b><span>行けますか</span></div></div><div class=\"cmp\"><div class=\"x\"><div class=\"h\">❌ If you will be free tomorrow</div><small>if の中に will は入れない</small></div><div class=\"o\"><div class=\"h\">⭕ If you are free tomorrow</div><small>明日のことでも<b>現在形</b>（you なので are）</small></div></div><div class=\"pt\">「もし～なら」の if の中は、未来のことでも<span class=\"red\">今の形（現在形）</span>。be は原形なのでそのままは使えない。</div>",
"tr": [
[
"If you are free tomorrow, / can you go / to Hanazono Outlet Mall / with me?",
"もし明日ひまなら / 行けますか / 花園アウトレットモールへ / 私と",
"答えを入れた文"
],
[
"Sure!",
"もちろん！",
"返事"
]
]
}
]
},
{
"n": 7,
"title": "並べかえ",
"qs": [
{
"s": "(1)",
"order": [
"better",
"cats",
"dogs",
"than"
],
"a": [
1,
0,
3,
2
],
"q": "私は猫の方が犬よりも好きです。あなたはどうですか？<br><span class='en'>I like（　　　　） <span class='en'>. How about you?</span>",
"tail": ". How about you?",
"g": true,
"kai": {
"pt": "聞かれていること：「猫の方が犬<b>よりも</b>好き」の語順。",
"done": "I like cats better than dogs. How about you?",
"miss": "× I like better cats（好きなもの cats は like のすぐあと）"
},
"more": "<div class=\"stp\"><div class=\"n\">1</div><div class=\"b\">骨組み「私は猫が好き」→ I like cats.</div></div><div class=\"stp\"><div class=\"n\">2</div><div class=\"b\">「～よりも」は better than ～ を後ろにつける。<div class=\"blk\"><div class=\"c k0\"><b>I like</b><span>私は好き</span></div><div class=\"c k1\"><b>cats</b><span>イ 猫が</span></div><div class=\"c k4\"><b>better</b><span>ア よりよく</span></div><div class=\"c k2\"><b>than</b><span>エ ～よりも</span></div><div class=\"c k2\"><b>dogs</b><span>ウ 犬</span></div></div></div></div>",
"tr": [
[
"I like cats / better than dogs. / How about you?",
"私は猫が好き / 犬よりも / あなたはどう？",
"答えを入れた文"
]
]
},
{
"s": "(2)",
"order": [
"me",
"the scissors",
"pass",
"you"
],
"a": [
3,
2,
0,
1
],
"q": "ごめん。ハサミをとってくれる？<br><span class='en'>Sorry, can（　　　　） <span class='en'>?</span>",
"tail": "?",
"g": true,
"kai": {
"pt": "聞かれていること：「～してくれる？」のお願いの文。「<b>私に</b>」「<b>ハサミを</b>」の順番。",
"done": "Sorry, can you pass me the scissors?",
"miss": "pass ＋ 人 ＋ もの（give と同じ形）。scissors（ハサミ）はいつも s がつく。"
},
"more": "<div class=\"stp\"><div class=\"n\">1</div><div class=\"b\">「～してくれる？」＝ Can you ～? → can のあとに エ you。</div></div><div class=\"stp\"><div class=\"n\">2</div><div class=\"b\">pass ＋ 人 ＋ もの ＝「人にものを手わたす」。<div class=\"blk\"><div class=\"c k0\"><b>can</b><span>～してくれる？</span></div><div class=\"c k1\"><b>you</b><span>エ あなたが</span></div><div class=\"c k4\"><b>pass</b><span>ウ 手わたす</span></div><div class=\"c k3\"><b>me</b><span>ア 私に</span></div><div class=\"c k2\"><b>the scissors</b><span>イ ハサミを</span></div></div></div></div>",
"tr": [
[
"Sorry, / can you pass me / the scissors?",
"ごめん / 私にとってくれる？ / ハサミを",
"答えを入れた文"
]
]
},
{
"s": "(3)",
"order": [
"drink",
"hot",
"something",
"to"
],
"a": [
2,
1,
3,
0
],
"q": "外はとても寒いですね。何か温かい飲み物はいかがですか？<br><span class='en'>It's very cold outside. Would you like（　　　　） <span class='en'>?</span>",
"tail": "?",
"g": true,
"kai": {
"pt": "聞かれていること：「<b>何か温かい飲み物</b>」の語順。",
"done": "Would you like something hot to drink?",
"miss": "× hot something（something の前に形容詞を置かない）"
},
"more": "<div class=\"stp\"><div class=\"n\">1</div><div class=\"b\">「～はいかがですか」＝ Would you like ～? のあとに「何か」＝ ウ something。</div></div><div class=\"stp\"><div class=\"n\">2</div><div class=\"b\">something のときは、形容詞（hot）を<b>後ろ</b>に置き、そのあとに to drink（飲むための）。<div class=\"blk\"><div class=\"c k4\"><b>something</b><span>ウ 何か</span></div><div class=\"c k1\"><b>hot</b><span>イ 温かい</span></div><div class=\"c k2\"><b>to drink</b><span>エ ア 飲むための</span></div></div></div></div><div class=\"pt\">※学校の解答では、Would you like to drink something hot?（エ ア ウ イ）も正解です。</div>",
"tr": [
[
"It's very cold outside. / Would you like / something hot / to drink?",
"外はとても寒い / ～はいかがですか / 何か温かいもの / 飲むための",
"答えを入れた文"
]
]
},
{
"s": "(4)",
"order": [
"have",
"how",
"times",
"many"
],
"a": [
1,
3,
2,
0
],
"q": "イングランドには何回行ったことがありますか？ ― 2回ありますよ。<br><span class='en'>（　　　　） <span class='en'>you been to England? ― I've been there twice.</span>",
"tail": "you been to England? ― I've been there twice.",
"g": true,
"kai": {
"pt": "聞かれていること：答えの twice（2回）から、<b>回数</b>をたずねる文。",
"done": "How many times have you been to England?",
"miss": "have been to ～ ＝ ～に行ったことがある。twice ＝ 2回、once ＝ 1回。"
},
"more": "<div class=\"stp\"><div class=\"n\">1</div><div class=\"b\">回数をたずねる ＝ <b>How many times</b>（イ エ ウ）。</div></div><div class=\"stp\"><div class=\"n\">2</div><div class=\"b\">そのあとは疑問文の語順（have ＋ 主語 ＋ 過去分詞）。<div class=\"blk\"><div class=\"c k4\"><b>How many times</b><span>イ エ ウ 何回</span></div><div class=\"c k1\"><b>have</b><span>ア</span></div><div class=\"c k0\"><b>you</b><span>あなたは</span></div><div class=\"c k2\"><b>been to England?</b><span>イングランドに行ったことがある</span></div></div></div></div>",
"tr": [
[
"How many times / have you been / to England?",
"何回 / 行ったことがありますか / イングランドへ",
"答えを入れた文"
],
[
"I've been there / twice.",
"そこへ行ったことがあります / 2回",
"返事"
]
]
}
]
}
],
"vocab": [
{
"c": "単語",
"en": "debate",
"kana": "ディベイト",
"ja": "討論",
"ex": "Your teacher asked you to think about information for a debate class next week."
},
{
"c": "単語",
"en": "homestay",
"kana": "ホウムステイ",
"ja": "ホームステイ",
"ex": "You sent a message to a Japanese friend who is on a homestay in the U.K."
},
{
"c": "単語",
"en": "research",
"kana": "リサーチ",
"ja": "調べる",
"ex": "I have to research about teenagers and social media."
},
{
"c": "単語",
"en": "teenager",
"kana": "ティーンエイジャア",
"ja": "10代の若者",
"ex": "I have to research about teenagers and social media."
},
{
"c": "熟語",
"en": "social media",
"kana": "ソウシャル ミーディア",
"ja": "SNS",
"ex": "I have to research about teenagers and social media."
},
{
"c": "単語",
"en": "strict",
"kana": "ストリクト",
"ja": "厳しい",
"ex": "My parents are strict, and I can only use it for two hours every day."
},
{
"c": "熟語",
"en": "cell phone",
"kana": "セル フォウン",
"ja": "携帯電話",
"ex": "I read online that 70 % of high school students in Japan use cell phones for 250 minutes a day."
},
{
"c": "単語",
"en": "app(lication)",
"kana": "アップ",
"ja": "アプリ",
"ex": "Most students use messaging apps, games and video apps."
},
{
"c": "熟語",
"en": "turn off",
"kana": "ターン オーフ",
"ja": "（電源を）切る",
"ex": "But my parents make me turn off the other apps when I study!"
},
{
"c": "熟語",
"en": "get into trouble",
"kana": "トラブル",
"ja": "面倒なことになる",
"ex": "Keiko! Are you still getting into ( ② ) using your cell phone?"
},
{
"c": "単語",
"en": "allow",
"kana": "アラウ",
"ja": "許可する",
"ex": "In England, many schools allow cell phones but not in class time."
},
{
"c": "熟語",
"en": "in class",
"kana": "イン クラス",
"ja": "授業で",
"ex": "Your teacher asked you to think about information for a debate class next week."
},
{
"c": "熟語",
"en": "on the other hand",
"kana": "アン ジ アザ ハンド",
"ja": "その一方で",
"ex": "You sent a message to a Japanese friend who is on a homestay in the U.K."
},
{
"c": "熟語",
"en": "cram school",
"kana": "クラム スクール",
"ja": "塾",
"ex": "School days are shorter here, and there is no cram school."
},
{
"c": "熟語",
"en": "be careful",
"kana": "ケアフル",
"ja": "気をつける",
"ex": "I have to go now because I have a lot to do! I'll call you soon! Keiko"
},
{
"c": "単語",
"en": "improve",
"kana": "インプルーヴ",
"ja": "上達させる",
"ex": "I talk to them every day because I want to improve my English."
},
{
"c": "単語",
"en": "less",
"kana": "レス",
"ja": "より少なく",
"ex": "I told you to study more and message less!"
},
{
"c": "熟語",
"en": "can't wait to ～",
"kana": "キャント ウェイト",
"ja": "～が待ちきれない",
"ex": "Can't wait to speak to you!! Yui"
},
{
"c": "単語",
"en": "excursion",
"kana": "イクスカージョン",
"ja": "修学旅行",
"ex": "May 6 (Fri) Seitoku Excursion to Nara"
},
{
"c": "熟語",
"en": "be interested in ～",
"kana": "インタレスティド",
"ja": "～に興味がある",
"ex": "I have to go now because I have a lot to do! I'll call you soon! Keiko"
},
{
"c": "単語",
"en": "grade",
"kana": "グレイド",
"ja": "学年",
"ex": "Any student from Grades 1-3 can apply for the trip."
},
{
"c": "熟語",
"en": "apply for ～",
"kana": "アプライ",
"ja": "～に申しこむ",
"ex": "Any student from Grades 1-3 can apply for the trip."
},
{
"c": "熟語",
"en": "homeroom teacher",
"kana": "ホウムルーム",
"ja": "担任の先生",
"ex": "Give it to your homeroom teacher first."
},
{
"c": "単語",
"en": "maximum",
"kana": "マクシマム",
"ja": "最大の",
"ex": "❖ There is a maximum number of spaces available. Only 30 students can go."
},
{
"c": "単語",
"en": "available",
"kana": "アヴェイラブル",
"ja": "利用できる",
"ex": "❖ There is a maximum number of spaces available. Only 30 students can go."
},
{
"c": "熟語",
"en": "by ～",
"kana": "バイ",
"ja": "～までに",
"ex": "❖ You will need to apply by the end of this month ( ② )."
},
{
"c": "単語",
"en": "application",
"kana": "アプリケイション",
"ja": "申しこみ",
"ex": "At school now, we use study support applications."
},
{
"c": "単語",
"en": "lottery",
"kana": "ラタリィ",
"ja": "抽選",
"ex": "❖ If there are more than 30 student applications, a lottery will be used to choose names."
},
{
"c": "単語",
"en": "leave",
"kana": "リーヴ",
"ja": "出発する",
"ex": ""
},
{
"c": "熟語",
"en": "arrive at ～",
"kana": "アライヴ",
"ja": "～に着く",
"ex": ""
},
{
"c": "単語",
"en": "feed",
"kana": "フィード",
"ja": "えさをやる",
"ex": ""
},
{
"c": "熟語",
"en": "free time",
"kana": "フリー タイム",
"ja": "自由時間",
"ex": ""
},
{
"c": "熟語",
"en": "treasure hunt",
"kana": "トレジャ ハント",
"ja": "宝さがし",
"ex": ""
},
{
"c": "単語",
"en": "reach",
"kana": "リーチ",
"ja": "～に着く",
"ex": ""
},
{
"c": "単語",
"en": "cost",
"kana": "コースト",
"ja": "費用",
"ex": "❖ The final cost of the excursion will be announced on May 30."
},
{
"c": "単語",
"en": "share",
"kana": "シェア",
"ja": "いっしょに使う",
"ex": "❖ 4-5 students will share a bedroom."
},
{
"c": "単語",
"en": "decide",
"kana": "ディサイド",
"ja": "決める",
"ex": "Have you decided which homestay trip you are going on?"
},
{
"c": "熟語",
"en": "homestay trip",
"kana": "ホウムステイ トリップ",
"ja": "ホームステイの旅",
"ex": "You sent a message to a Japanese friend who is on a homestay in the U.K."
},
{
"c": "単語",
"en": "hold",
"kana": "ホウルド",
"ja": "だく・持つ",
"ex": "Maybe Austria! I want to hold a koala. Oh, and study!"
},
{
"c": "単語",
"en": "koala",
"kana": "コウアーラ",
"ja": "コアラ",
"ex": "Maybe Austria! I want to hold a koala. Oh, and study!"
},
{
"c": "熟語",
"en": "You mean ～?",
"kana": "ミーン",
"ja": "～のこと？",
"ex": "Your teacher asked you to think about information for a debate class next week."
},
{
"c": "単語",
"en": "Austria",
"kana": "オーストリア",
"ja": "オーストリア",
"ex": "Maybe Austria! I want to hold a koala. Oh, and study!"
},
{
"c": "単語",
"en": "Australia",
"kana": "オーストレイリア",
"ja": "オーストラリア",
"ex": "You mean Australia? It's too cold in Austria for koalas!"
},
{
"c": "単語",
"en": "weather",
"kana": "ウェザ",
"ja": "天気",
"ex": "New teacher? I didn't know. I should ask him about the food and weather."
},
{
"c": "単語",
"en": "outdoor",
"kana": "アウトドー",
"ja": "屋外の",
"ex": "He said they love outdoor sports and going to the beach."
},
{
"c": "熟語",
"en": "far from ～",
"kana": "ファー",
"ja": "～から遠い",
"ex": "Wow! I want to go. If you go to New Zealand, we won't be far from each other."
},
{
"c": "熟語",
"en": "each other",
"kana": "イーチ アザ",
"ja": "おたがい",
"ex": "Wow! I want to go. If you go to New Zealand, we won't be far from each other."
},
{
"c": "単語",
"en": "thousand",
"kana": "サウザンド",
"ja": "千",
"ex": "It's over two thousand kilometers! But closer than America."
},
{
"c": "単語",
"en": "cheap",
"kana": "チープ",
"ja": "安い",
"ex": "I think New Zealand is cheaper than America, so my parents like it more."
},
{
"c": "単語",
"en": "lamb",
"kana": "ラム",
"ja": "子羊の肉",
"ex": "Maybe that's a better idea. And you can eat lots of lamb and play rugby!"
},
{
"c": "単語",
"en": "rugby",
"kana": "ラグビィ",
"ja": "ラグビー",
"ex": "Maybe that's a better idea. And you can eat lots of lamb and play rugby!"
},
{
"c": "単語",
"en": "plain",
"kana": "プレイン",
"ja": "無地の",
"ex": ""
},
{
"c": "単語",
"en": "line",
"kana": "ライン",
"ja": "線",
"ex": ""
},
{
"c": "熟語",
"en": "write on ～",
"kana": "ライト アン",
"ja": "～に書く",
"ex": "Please write your name and class number below if you are interested."
},
{
"c": "単語",
"en": "month",
"kana": "マンス",
"ja": "月",
"ex": "High school life is great here. I want to stay for longer than six months."
},
{
"c": "熟語",
"en": "between A and B",
"kana": "ビトウィーン",
"ja": "AとBの間",
"ex": ""
},
{
"c": "単語",
"en": "main",
"kana": "メイン",
"ja": "主な",
"ex": ""
},
{
"c": "単語",
"en": "meal",
"kana": "ミール",
"ja": "食事",
"ex": ""
},
{
"c": "単語",
"en": "player",
"kana": "プレイア",
"ja": "選手",
"ex": ""
},
{
"c": "熟語",
"en": "across a net",
"kana": "アクロース",
"ja": "ネットごしに",
"ex": ""
},
{
"c": "文法",
"q": "This bag is（　　）heavy to carry.（重すぎて運べない）",
"ch": [
"too",
"so",
"very",
"enough"
],
"a": 0,
"tip": "too ～ to … ＝「～すぎて…できない」。so ～ that 主語 can't … と同じ意味。",
"ex": "I'm too hungry to concentrate.",
"short": "This bag is（　　）h…"
},
{
"c": "文法",
"q": "Ken is good（　　）playing tennis.",
"ch": [
"at",
"in",
"for",
"on"
],
"a": 0,
"tip": "be good at ～ ＝「～が得意だ」。at のあとの動詞は ing 形。",
"ex": "My father is good at cooking.",
"short": "Ken is good（　　）p…"
},
{
"c": "文法",
"q": "This is a picture（　　）by my sister.（姉がかいた絵）",
"ch": [
"painted",
"painting",
"paints",
"is painted"
],
"a": 0,
"tip": "名詞＋過去分詞 ＝「～された（名詞）」。後ろから名詞を説明する。",
"ex": "What is your favorite book written in English?",
"short": "This is a pictur…"
},
{
"c": "文法",
"q": "Must I clean the room? ― No, you（　　）have to.",
"ch": [
"don't",
"mustn't",
"aren't",
"can't"
],
"a": 0,
"tip": "Must I ～? に「その必要はない」と答えるときは No, you don't have to.",
"ex": "Must I take off my shoes here? ― No, you don't have to.",
"short": "Must I clean the…"
},
{
"c": "文法",
"q": "If it（　　）tomorrow, I will stay home.",
"ch": [
"rains",
"will rain",
"rain",
"rained"
],
"a": 0,
"tip": "if（もし～なら）の中は、未来のことでも現在形で書く。",
"ex": "If you are free tomorrow, can you go with me?",
"short": "If it（　　）tomorro…"
},
{
"c": "文法",
"q": "I like summer（　　）than winter.",
"ch": [
"better",
"more",
"best",
"good"
],
"a": 0,
"tip": "like A better than B ＝「B より A が好き」。",
"ex": "I like cats better than dogs.",
"short": "I like summer（　　…"
},
{
"c": "文法",
"q": "Can you（　　）me the salt?（塩をとってくれる？）",
"ch": [
"pass",
"take",
"give to",
"pass to"
],
"a": 0,
"tip": "pass ＋ 人 ＋ もの ＝「人にものを手わたす」。",
"ex": "Can you pass me the scissors?",
"short": "Can you（　　）me th…"
},
{
"c": "文法",
"q": "Would you like something（　　）?（何か冷たい飲み物）",
"ch": [
"cold to drink",
"to drink cold",
"drink cold",
"cold drink to"
],
"a": 0,
"tip": "something のあとに形容詞、そのあとに to ＋ 動詞の原形。",
"ex": "Would you like something hot to drink?",
"short": "Would you like s…"
},
{
"c": "文法",
"q": "How（　　）times have you seen the movie?",
"ch": [
"many",
"much",
"long",
"often"
],
"a": 0,
"tip": "How many times ～? ＝「何回～？」。経験（have＋過去分詞）とよく使う。",
"ex": "How many times have you been to England?",
"short": "How（　　）times hav…"
}
]
};
