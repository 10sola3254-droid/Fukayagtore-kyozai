/* 2026入試 公立 英語（学力検査）タブレット演習・覚えるチェッカー用データ
   学習空間 深谷上柴教室（入試問題の著作権は出題者および各原著作者に帰属します）
   書き方：
   - blocks（b）："役:語|役:語"  役＝S 主語 / V 動詞 / O もの / P 人 / C ようす / M 時・場所など / T つなぎ / Q 疑問 / X まちがい / N 文
   - frame（f）："語|役:説明|…"（型の箱。役がない所は固定の語）
*/
window.DRILL = window.DRILL || {};
window.DRILL["2026g"] = {
  title: "2026入試 英語（学力検査）",
  short: "2026 学力",
  audioBase: "../listen/audio/nyushi-2026-eigo-",
  img: "img/2026g/",
  daimon: [
    { n: 1, name: "リスニング", icon: "🎧" },
    { n: 2, name: "メモ→ポスター", icon: "📝" },
    { n: 3, name: "発表文", icon: "🎤" },
    { n: 4, name: "会話文（道の駅）", icon: "🚗" },
    { n: 5, name: "スピーチ", icon: "🏫" }
  ],
  passages: {
    p2: { t: "〔日本語のメモ〕と〔英語のポスター〕", h: `<p class="ja">日時：10月2日 金曜日 午前9時～午後3時 ／ 場所：彩の国中学校<br>・生徒による美術と書写の作品が壁にたくさん掲示されます。<br>・吹奏楽部によるコンサートが今年も開催されます。<br>・地域の方々と2年生たちが地域の伝統的な踊りをお見せします。<br>きっとすてきな1日になると思います！</p>
<p><b>Culture Festival at Sainokuni Junior High School</b><br>Time &amp; Date: From 9 a.m. to 3 p.m. on Friday, 【A】 2nd<br>・Many works of 【B】 and calligraphy by our students will be put up on the wall.<br>・There will be a concert by our brass band club again this year.<br>・Local people and second-year students will show a local traditional 【C】.<br>We are sure that 【D】 a nice day!</p>` },
    p3: { t: "大問3 Riki の発表（フェーズフリー商品）", h: `<p>How can we get ready for disasters? This is an important question for everyone. Disasters, such as earthquakes, can happen at any time. Preparing for them may help to save lives. 【A】</p>
<p>Today, I would like to tell you about Phase Free products. Have you ever heard of them? "Phase Free" is the idea of designing products and services so that we can use them not only in daily life, but also in emergencies.</p>
<p>Last weekend, I went to a store with my family and found a unique bag. It was a water-repellent bag that keeps things in the bag dry when it rains. The〔 us / that / told / staff 〕the bag can store and carry water like a bucket when we need water during disasters. 【B】</p>
<p>I think using Phase Free products is a（　　）choice. They help us prepare for disasters without buying more emergency items. There are many other interesting Phase Free products in addition to the bag I introduced today. Why don't you try using these items in your daily life to prepare for disasters? 【C】</p>
<p class="ja">〔注〕disaster 災害／prepare for ～ ～に備える／so that ～ ～するために／not only ～ but also … ～だけでなく…も／emergency 緊急事態／water-repellent 水をはじく／store ～ ～を貯める／bucket バケツ</p>` },
    p41: { t: "大問4 ①（教室での会話）", h: `<p>Miku: I went to a roadside station in Nagano with my family last week.<br>Keita: A roadside station? What is that?<br>Miku: It is a place which has both rest facilities and regional development facilities. It also offers information about roads and the local area. It is built by local governments and road administrators in Japan. Have you ever seen <u>this symbol</u>?<br>Keita: No, I've never seen it before. What does it stand for?<br>Miku: On the left side, there are two trees and a parking space. On the right side, there are a building and a human figure. The human figure looks like the "i" for information. Also, the trees, parking space, and road are drawn to look like "shinnyo." It is part of the kanji for "road."<br>Tom: That's interesting. So, what did you do at the roadside station?<br>Miku: I went to the hot spring, had lunch, and bought some local fruits and vegetables.</p>` },
    p42: { t: "大問4 ②（話のつづき）", h: `<p>Tom: I watched the news about roadside stations on TV. It said roadside stations are very popular now. But, why are they popular?<br>Miku: Actually, I had <u>the same question</u>. According to a website I found, some roadside stations offer cultural experiences to people who visit. For example, people can try making soba or Japanese paper at some roadside stations.<br>Tom: That's really nice. So, roadside stations are not just places for rest. They are like small tourist spots.<br>Miku: Some people like the special products that they can only buy there.<br>Keita: You mean local fruits and vegetables?<br>Miku: That's right. In fact, my uncle grows vegetables on his farm and sells them at the roadside station.<br>Keita: Really? Please tell me more.</p>` },
    p43: { t: "大問4 ③（Miku のおじさん）", h: `<p>Tom: I have bought fruits and vegetables at roadside stations a few times. I like buying them there because they have a label with the name and picture of the farmer.<br>Keita: I've seen those labels. They tell us about the people who grew the fruits and vegetables sold there. Thanks to those labels, we can feel that the products are safe.<br>Miku: 【A】 My uncle says he sometimes meets the people who buy his vegetables and enjoys talking with them, and some customers have become his fans. He also says that the roadside station〔 of / has / him / made / proud 〕his work.<br>Tom: I think roadside stations are not just places to buy local products.<br>Keita: There are roadside stations all over Japan, aren't there? That's wonderful.<br>Miku: The roadside station staff and the local people are working very hard to make their hometowns more appealing.</p>` },
    p44: { t: "大問4 ④（道の駅の問題）", h: `<p>Keita: Now I understand why roadside stations are good places.<br>Tom: Me, too. But, I heard there are problems with roadside stations.<br>Miku: Well, it has been about thirty years since the roadside station system started. Some of the facilities have become old, and a lot of money is needed to repair them. Also, the farmers are getting older, and the amount of fruits and vegetables they can grow is decreasing. When there are not many fruits and vegetables, some people don't go to roadside stations. So, younger farmers are necessary.<br>Keita: Is there any way to solve these problems?<br>Miku: Some roadside stations are working together to sell more products. They also try to sell products on the internet and have events so that more people will come. The proceeds will help them repair the facilities. In addition, they are also working with universities. For example, some university students work at the farms or help to develop new products. Through these experiences, the farmers hope they will work at the farms after graduation.<br>Keita: Oh, I see.<br>Tom: We should visit roadside stations more often and buy local products. That would be good for the roadside stations.</p>` },
    p5: { t: "大問5 Ms. King のスピーチ", h: `<p>Japanese schools have changed a lot over the years. I found a website that shows many new teaching tools. Today, there are small projectors and big screens in classrooms. They help to make lessons easier to understand. More than twenty years ago, when I was a junior high school student, we only had a blackboard with the teacher's writing and a few pictures. Without all the useful tools we have now, you would have trouble in understanding the lesson in the past. However, some reports say that because of so many pictures and videos, students are not using their imagination.</p>
<p>I read an article about a new system of elementary schools in Japan. In the past, one teacher usually taught all subjects. Today, however, more and more schools are adopting a subject teacher system in some subjects, such as science or English. In the article, a student said, "I was nervous at first about having a different teacher in some subjects. But I am happy now because I can learn from many teachers."</p>
<p>What do you think about the use of computers, such as tablets? You can watch videos to study on your computer at home. Now, I'm going to ask you one question. <u>Which do you like better, studying in a classroom with teachers and friends or studying by watching videos at home?</u></p>` }
  },

  qs: [
    /* ---------------- 大問1 リスニング ---------------- */
    { id: "1-1", d: 1, no: "No.1", tag: "リスニング", audio: "no1", img: "no1.jpg",
      q: "会話と質問を聞いて、合う絵を A〜D から選ぼう。", ch: ["A", "B", "C", "D"], a: 0, letters: true,
      kai: `質問は <b>Which sport does John usually watch?</b>（ジョンがふだん見るスポーツは？）。John は「<mark>Basketball.</mark> It's so exciting.」と答えている → <b class="r">A（バスケットボール）</b>。`,
      more: [
        { h: "① 先に絵を英語にしておく", p: "A basketball ／ B soccer ／ C volleyball ／ D baseball。放送の前に4つの英語を頭に入れておくと、聞こえた瞬間に選べる。" },
        { h: "② sports が聞こえても、まだ決めない", l: [["I usually watch sports.", "スポーツ全体 → まだどれか決まらない"], ["What sport do you watch?", "「何のスポーツ？」→ 次の答えを待つ"]] },
        { h: "③ 次の1語が答え", l: [["Which sport … watch?（質問）", "Basketball.（放送）"]], tip: "質問の Which sport ＝「どのスポーツ」。スポーツの名前が聞こえた所が答え。" }
      ] },
    { id: "1-2", d: 1, no: "No.2", tag: "リスニング", audio: "no2", img: "no2.jpg",
      q: "会話と質問を聞いて、合う絵を A〜D から選ぼう。", ch: ["A", "B", "C", "D"], a: 3, letters: true,
      kai: `「I want to go <mark>to the bookstore</mark> near the station.」行き先は <b>go to のあと</b>＝本屋 → <b class="r">D</b>。near the station（駅の近くの）は本屋の場所の目印。`,
      more: [
        { h: "① 質問は Where（どこへ）", p: "Question: Where are they going to go after school? → 行き先をさがす。" },
        { h: "② go to のあとが行き先", b: "S:I|V:want to go|M:to the bookstore|X:near the station", p: "赤い V のあと、<b>to ＋ 場所</b> が行き先。灰色の near the station は「どこにある本屋か」の説明（目印）。" },
        { h: "③ ひっかけに注意", tip: "station（駅）が聞こえたから A、にしない。near（～の近く）のあとは目印。" }
      ] },
    { id: "1-3", d: 1, no: "No.3", tag: "リスニング", audio: "no3", img: "no3.jpg",
      q: "会話と質問を聞いて、店員がすすめる物を絵の A〜D から選ぼう。", ch: ["A", "B", "C", "D"], a: 1, letters: true,
      kai: `「Does he like trains or robots?」→「<mark>No</mark>, he doesn't. He likes animals, <mark>especially lions</mark>.」電車・ロボットは×。ライオンの絵のTシャツ → <b class="r">B</b>。`,
      more: [
        { h: "① No のあとで決める", l: [["trains or robots?", "No → C（電車）・D（ロボット）は消える"], ["He likes animals,", "動物が好き"], ["especially lions.", "特にライオン → B"]] },
        { h: "② especially ＝「特に」", tip: "especially（イスペシャリィ）のあとが「いちばん好きな物」。聞こえた単語につられず、No・but・especially のあとを聞く。" }
      ] },
    { id: "1-4", d: 1, no: "No.4", tag: "リスニング", audio: "no4",
      q: "場面を聞いて、レナがジェームズに言うせりふを選ぼう。",
      ch: ["Can I go for lunch?", "How about going by ship?", "I'm sorry, but I can't go.", "I know a good zoo to visit."], a: 2,
      kai: `「He asked Rena to go with him. <mark>But she can't go</mark> because she has other plans.」→ 断るせりふ <b class="r">I'm sorry, but I can't go.</b>`,
      more: [
        { h: "① But のあとがいちばん大事", l: [["He asked Rena to go with him.", "いっしょに行こうとさそった"], ["But she can't go", "でも行けない → 断る"]] },
        { h: "② 選択肢を ○× にする", ox: [["お昼に行ってもいい？", false, "昼食の話は出ない"], ["船で行くのはどう？", false, "行けない人は言わない"], ["ごめん、行けないの。", true, "she can't go と同じ"], ["いい動物園を知ってる", false, "動物園は出ない"]] }
      ] },
    { id: "1-5", d: 1, no: "No.5", tag: "リスニング", audio: "no5",
      q: "場面を聞いて、トムが店員に言うせりふを選ぼう。",
      ch: ["Excuse me, what's the most popular gift here?", "Excuse me, where is the restroom?", "Here you are.", "Can I get a ticket to Japan?"], a: 0,
      kai: `「He decides to buy his friend <mark>a popular present</mark> at a shop.」→ 店員に聞くのは「いちばん人気の贈り物は？」 <b class="r">A</b>。popular present → popular gift の言いかえ。`,
      more: [
        { h: "① decides to のあと＝決めたこと", b: "S:He|V:decides to buy|P:his friend|O:a popular present|M:at a shop", p: "店で、友達に、人気のプレゼントを買う。" },
        { h: "② 言いかえを見つける", l: [["a popular present（放送）", "the most popular gift（選択肢A）"]], tip: "present＝gift（どちらも贈り物）。airport・Japan につられて D にしない。話す相手は店員。" }
      ] },
    { id: "1-6a", d: 1, no: "No.6 (1)", tag: "リスニング", audio: "no6",
      q: "Question 1: Where did Jenny go last Saturday morning?",
      ch: ["A shop that sells tea.", "A place to wear kimono.", "A Japanese temple in Kamakura.", "A school for tea ceremony teachers."], a: 2,
      kai: `「<mark>On Saturday morning</mark>, we went to <mark>a Japanese temple in Kamakura</mark>.」→ <b class="r">C</b>。茶道は「午後（In the afternoon）」の話。`,
      more: [
        { h: "① 朝と午後を分ける", time: [["土曜の朝", "鎌倉のお寺 → 庭を歩いた", true], ["午後", "別の場所で茶道を体験"]] },
        { h: "② 質問の時をよく見る", tip: "質問は Saturday <b>morning</b>。茶道が印象に残っても、それは午後の話なので D は×。" }
      ] },
    { id: "1-6b", d: 1, no: "No.6 (2)", tag: "リスニング", audio: "no6",
      q: "Question 2: Why did Jenny get tired at the tea ceremony?",
      ch: ["Because she walked a lot.", "Because she became thirsty.", "Because Kamakura is far away from her house.", "Because she was sitting seiza on the tatami for a long time."], a: 3,
      kai: `「I got tired <mark>after sitting seiza on the tatami for a long time</mark>.」→ <b class="r">D</b>。歩いたのは朝の庭。`,
      more: [
        { h: "① tired のあとの after ～ が理由", b: "S:I|V:got tired|M:after sitting seiza|M:for a long time", p: "got tired（つかれた）＋ after ～（～したあとで）→ 正座のあとでつかれた。" },
        { h: "② 音のつながり", tip: "got tired は「ガッタイアド」とつながって聞こえる。" }
      ] },
    { id: "1-6c", d: 1, no: "No.6 (3)", tag: "リスニング", audio: "no6",
      q: "Question 3: What does Jenny say to the students?",
      ch: ["She thinks matcha is too bitter.", "She says they should try tea ceremony.", "She wants to have sweets with matcha someday.", "She says they should walk through the garden in the evening."], a: 1,
      kai: `最後に「When you go to Kamakura, <mark>you should try tea ceremony</mark>.」→ <b class="r">B</b>。`,
      more: [
        { h: "① 最後の you should ～ が呼びかけ", f: "you|should|V:動詞の原形", p: "should ＝「～するべき」。スピーチの最後で聞き手にすすめている。" },
        { h: "② ひっかけ", ox: [["抹茶は苦すぎる", false, "a little bitter, but good（少し苦いけどおいしい）"], ["茶道をやるべき", true, "you should try tea ceremony"], ["いつかお菓子を食べたい", false, "もう食べた"], ["夕方に庭を歩くべき", false, "歩いたのは朝"]] }
      ] },
    { id: "1-7a", mix: true, d: 1, no: "No.7 (1)", tag: "リスニング", audio: "no7",
      q: "Question 1: When will Taro's family open a new restaurant?<br>They will open the restaurant（　　）.",
      ch: ["next month", "in our town", "last month", "next week"], a: 0,
      kai: `「We will open a new restaurant in our town <mark>next month</mark>.」When（いつ）には「時」を答える → <b class="r">next month</b>。`,
      more: [
        { h: "① When ＝ 時をさがす", b: "S:We|V:will open|O:a new restaurant|M:in our town|M:next month", p: "灰色が2つ。in our town は「場所」、next month が「時」。" },
        { h: "② will は未来", tip: "will open（開く予定）なので last month（先月）は×。" }
      ] },
    { id: "1-7b", mix: true, d: 1, no: "No.7 (2)", tag: "文法", gram: true, audio: "no7",
      q: "Question 2: What kind of food will Taro's family use?<br>They will use the vegetables that his grandparents（　　）.",
      ch: ["grow", "grows", "grew", "growing"], a: 0,
      kai: `放送「the fresh vegetables my grandparents <mark>grow</mark>」。主語 grandparents は<b>複数</b>なので s はつけない → <b class="r">grow</b>。`,
      more: [
        { h: "① 主語は何人？", b: "S:his grandparents|V:grow", p: "grandparents＝祖父母（おじいさん＋おばあさん）＝<b>2人以上</b>。" },
        { h: "② 3単現の s のルール", rule: [["he / she / 1人の名前", "grows", "s がつく"], ["they / grandparents（2人以上）", "grow", "s はつかない"]] },
        { h: "③ 文の形を目で見る", b: "O:the vegetables|T:that|S:his grandparents|V:grow", p: "「祖父母が<b>育てる</b>野菜」。that のあとは 主語＋動詞。いつも育てているので現在形 grow。" }
      ] },
    { id: "1-7c", mix: true, d: 1, no: "No.7 (3)", tag: "リスニング", audio: "no7",
      q: "Question 3: Why will Taro put the pictures on the website?<br>Because he hopes the curry and dessert will be（　　）.",
      ch: ["famous", "sweet", "expensive", "spicy"], a: 0,
      kai: `「I hope our curry and dessert <mark>will be famous</mark>.」→ <b class="r">famous</b>（有名な）。sweet（甘い）はデザートの説明。`,
      more: [
        { h: "① will be のあとの1語", b: "S:I|V:hope|S:our curry and dessert|V:will be|C:famous", p: "「カレーとデザートが有名になるといいな」→ だからウェブサイトに写真をのせる。" },
        { h: "② ひっかけ", tip: "It's so sweet（とても甘い）はデザートの味の説明。will be のあとではないので×。" }
      ] },

    /* ---------------- 大問2 ---------------- */
    { id: "2-1a", mix: true, d: 2, no: "問1 A", tag: "単語", pass: "p2",
      q: "ポスターの【A】2nd（日付）に入る1語は？（省略・数字は使わない）",
      ch: ["October", "Oct.", "ten", "November"], a: 0,
      kai: `メモの同じ行「<mark>10月</mark>2日」→ <b class="r">October</b>。条件で省略（Oct.）と数字は×。月の名前は大文字で始める。`,
      more: [
        { h: "① メモとポスターは同じ順番", l: [["10月2日（メモ）", "【A】2nd（ポスター）"]] },
        { h: "② 月の名前", rule: [["9月", "September", ""], ["10月", "October", "← これ"], ["11月", "November", ""]], tip: "月の名前は必ず大文字で始める。" }
      ] },
    { id: "2-1b", mix: true, d: 2, no: "問1 B", tag: "単語", pass: "p2",
      q: "Many works of【B】and calligraphy … に入る1語は？",
      ch: ["art", "arts", "music", "science"], a: 0,
      kai: `メモ「生徒による<mark>美術</mark>と書写の作品」。calligraphy＝書写 なので残りの「美術」→ <b class="r">art</b>。`,
      more: [{ h: "① 分かっている語を消す", l: [["calligraphy", "書写"], ["【B】", "残り＝美術＝art"]], tip: "「美術」は art。s はつけない。" }] },
    { id: "2-1c", mix: true, d: 2, no: "問1 C", tag: "単語", pass: "p2",
      q: "… will show a local traditional【C】. に入る1語は？",
      ch: ["dance", "dances", "song", "dancing"], a: 0,
      kai: `メモ「地域の伝統的な<mark>踊り</mark>」→ <b class="r">dance</b>。a があるので1つ → s はつけない。`,
      more: [{ h: "① a のあとは1つ", b: "a|C:local|C:traditional|O:dance", p: "a（1つの）＋ local（地域の）＋ traditional（伝統的な）＋ dance（踊り）。a があるので dances は×。" }] },
    { id: "2-2", mix: true, d: 2, no: "問2 D", tag: "文法", gram: true, pass: "p2",
      q: "We are sure that【D】a nice day!（きっとすてきな1日になると思います）",
      ch: ["you will have", "you having", "will you have", "you to have"], a: 0,
      kai: `be sure that のあとは <b>主語＋動詞</b>（ふつうの文の順）。「あなたたちはすてきな1日を過ごすだろう」→ <b class="r">you will have</b>。`,
      more: [
        { h: "① that のあとは「文」が入る", f: "We are sure|T:that|S:主語|V:動詞|O:…", p: "be sure that ～ ＝「きっと～だと思う」。that のうしろには、ふつうの文（主語→動詞）が丸ごと入る。" },
        { h: "② 主語と動詞を決める", b: "S:you|V:will have|O:a nice day", p: "「（来た人が）すてきな1日を<b>過ごす</b>」＝ have a nice day。未来なので will have。" },
        { h: "③ ×の選択肢はどこがだめ？", ox: [["you will have", true, "主語→動詞 の順"], ["you having", false, "動詞の形がない"], ["will you have", false, "疑問文の順になっている"], ["you to have", false, "to ～ は文にならない"]] }
      ] },
    { id: "2-3a", mix: true, d: 2, no: "問3 E ①", tag: "文法", gram: true,
      q: "お礼の1文目：「私たちの文化祭に来てくれてありがとう。」<br>Thank you for（　　）to our culture festival.",
      ch: ["coming", "come", "came", "to come"], a: 0,
      kai: `Thank you for のあとは <b>～ing</b>。→ <b class="r">Thank you for coming to our culture festival.</b>`,
      more: [
        { h: "① for のあとの動詞は ing にする", f: "Thank you|for|V:動詞ing|M:…", p: "for・at・of・about などの<b>前置詞</b>のあとに動詞を置くときは、ing の形（動名詞）にする。" },
        { h: "② 形をくらべる", ox: [["for coming", true, "前置詞のあと → ing"], ["for come", false, "原形は置けない"], ["for came", false, "過去形も置けない"], ["for to come", false, "for と to は並ばない"]] },
        { h: "③ そのまま使える型", tip: "Thank you for ～ing.（～してくれてありがとう）／ Thank you for helping me.（手伝ってくれてありがとう）" }
      ] },
    { id: "2-3b", mix: true, d: 2, no: "問3 E ②", tag: "文法", gram: true,
      q: "2文目：【語群】best・make・new から <b>1語だけ</b> 使って、来年も来てもらえる内容。正しい文はどれ？",
      ch: ["We will make our festival better next year, so please come again.", "We will do our best and make new things next year.", "We will makes our festival better next year.", "Please come our festival again next year."], a: 0,
      kai: `条件は「語群の語を<b>1語のみ</b>」。① は make だけを使い、文法も正しい → <b class="r">①</b>。② は best・make・new の3語を使っていて条件ちがい。`,
      more: [
        { h: "① 条件チェック（語群は1語だけ）", ox: [["make だけ", true, "条件OK"], ["best・make・new 3語", false, "1語のみ に反する"], ["make だけ", false, "will makes が文法×"], ["語群なし", false, "語群の語を使っていない"]] },
        { h: "② will のあとは動詞の原形", b: "S:We|V:will make|O:our festival|C:better|M:next year", p: "will ＋ 原形（make）。makes にしない。make ＋ もの ＋ better ＝「ものをもっとよくする」。" },
        { h: "③ come のあとに場所を言うとき", tip: "come <b>to</b> our festival（～に来る）。to を落とすと減点。" }
      ] },

    /* ---------------- 大問3 ---------------- */
    { id: "3-1", d: 3, no: "問1", tag: "読解", pass: "p3",
      q: "I was very surprised to learn about that.（それを知ってとてもおどろいた）を入れるのは【A】〜【C】のどこ？",
      ch: ["【A】", "【B】", "【C】"], a: 1,
      kai: `that（それ）＝直前の「おどろくような情報」。【B】の前は「バッグが<mark>災害のときバケツのように水を貯めて運べる</mark>と店員が教えてくれた」→ <b class="r">【B】</b>。`,
      more: [
        { h: "① that が指すものをさがす", l: [["learn about that（それを知る）", "知った情報が直前にあるはず"]] },
        { h: "② 3か所の前を見る", ox: [["【A】の前：準備は命を救う", false, "一般的な話。おどろく内容ではない"], ["【B】の前：店員が教えてくれた", true, "learn（知った）とつながる"], ["【C】の前：使ってみませんか", false, "呼びかけ。知った話ではない"]] }
      ] },
    { id: "3-2", d: 3, no: "問2", tag: "文法", gram: true, pass: "p3", type: "order",
      q: "The〔 us / that / told / staff 〕the bag can store and carry water … を正しい順に並べよう。",
      pre: "The", post: "the bag can store and carry water …", words: ["us", "that", "told", "staff"], ans: ["staff", "told", "us", "that"],
      kai: `<b>tell ＋ 人 ＋ that ＋ 文</b>（人に～だと伝える）の型。→ The <b class="r">staff told us that</b> the bag can …`,
      more: [
        { h: "① まず主語：The のあとは名詞", b: "S:The staff", p: "The（その）のあとは名詞。4つの中で名詞は staff（店員）。" },
        { h: "② tell の型にあてはめる", f: "V:told|P:人|T:that|N:文", p: "tell（told）は「<b>だれに</b> → <b>何を</b>」の順。だれに＝us、何を＝that 以下の文。" },
        { h: "③ 完成した文を色で見る", b: "S:The staff|V:told|P:us|T:that|N:the bag can store and carry water", p: "店員は／教えてくれた／私たちに／～ということを（バッグは水を貯めて運べる）。" },
        { h: "④ 同じ型の文", tip: "My teacher told me that the test was easy.（先生は私にテストはかんたんだと言った）" }
      ] },
    { id: "3-3", d: 3, no: "問3", tag: "単語", pass: "p3",
      q: "I think using Phase Free products is a（　　）choice. に入るのは？",
      ch: ["poor（まずい）", "smart（かしこい）", "fast（速い）", "wrong（まちがった）"], a: 1,
      kai: `直後「They help us prepare for disasters <mark>without buying more emergency items</mark>.」（防災用品を買い足さずに備えられる）→ よい選択 → <b class="r">smart</b>。`,
      more: [
        { h: "① ＋か－かを決める", l: [["（　）choice の直後", "助けてくれる・買い足さなくていい → ＋の内容"]] },
        { h: "② ＋の語を選ぶ", ox: [["poor", false, "－（まずい）"], ["smart", true, "＋（かしこい）"], ["fast", false, "選択の説明に合わない"], ["wrong", false, "－（まちがった）"]] }
      ] },
    { id: "3-4", mix: true, d: 3, no: "問4", tag: "文法", gram: true, pass: "p3",
      q: "What are Phase Free products?<br>They are daily items that we（　　）in emergencies.",
      ch: ["can use", "can't use", "buy more", "used to"], a: 0,
      kai: `本文「products … so that we <mark>can use them</mark> not only in daily life, but also <mark>in emergencies</mark>」→ <b class="r">can use</b>。`,
      more: [
        { h: "① that が前の名詞を説明する", b: "O:daily items|T:that|S:we|V:can use|M:in emergencies", p: "items ← that we can use（私たちが使える）。that 以下が「どんな items か」を後ろから説明している。" },
        { h: "② 本文の言いかえ", l: [["daily items that we（　）in emergencies", "we can use them … in emergencies"]], tip: "them（＝products）は、答えの文では items の位置に出ているので、（　）には入れない。" }
      ] },
    { id: "3-5", d: 3, no: "問5", tag: "読解", pass: "p3",
      q: "本文の内容と合うものは？",
      ch: ["People don't need to prepare for disasters.", "Riki gave a Phase Free product to his friend.", "The bag Riki introduced is one of many Phase Free products.", "Many people know Phase Free products well because they are expensive."], a: 2,
      kai: `「There are many other interesting Phase Free products <mark>in addition to the bag</mark> I introduced today.」→ <b class="r">ウ</b>。`,
      more: [{ h: "① 選択肢を ○× にする", ox: [["災害に備える必要はない", false, "本文と逆"], ["友達にあげた", false, "話に出ない"], ["紹介したバッグは多くの商品の1つ", true, "in addition to the bag"], ["高いのでよく知られている", false, "話に出ない"]] }] },

    /* ---------------- 大問4 ---------------- */
    { id: "4-1", d: 4, no: "問1", tag: "読解", pass: "p41", img: "sym.jpg",
      q: "下線部 this symbol（道の駅のマーク）はどれ？", ch: ["ア", "イ", "ウ", "エ"], a: 0, letters: true,
      kai: `「左に<mark>2本の木と駐車場</mark>、右に<mark>建物と人の形（i）</mark>」→ <b class="r">ア</b>。`,
      more: [{ h: "① 説明を絵に当てはめる", l: [["On the left side: two trees and a parking space", "左に木2本と駐車場"], ["On the right side: a building and a human figure", "右に建物と人（i の形）"]], tip: "イは「i」だけ、エは駐車場だけ。全部そろっているのはア。" }] },
    { id: "4-2", mix: true, d: 4, no: "問2", tag: "読解", pass: "p42",
      q: "下線部 the same question（同じ質問）の内容は？",
      ch: ["なぜ道の駅は（今）人気があるのか", "道の駅とは何か", "道の駅で何をしたのか", "道の駅はどこにあるのか"], a: 0,
      kai: `直前の Tom の質問「But, <mark>why are they popular?</mark>」→ <b class="r">なぜ道の駅は人気があるのか</b>。`,
      more: [{ h: "① same question ＝ 直前の質問", l: [["Tom: why are they popular?", "なぜそれら（道の駅）は人気なのか"], ["Miku: I had the same question.", "私も同じ疑問をもった"]], tip: "they ＝ roadside stations。日本語で書くときは「道の駅」と言いかえる。" }] },
    { id: "4-3", d: 4, no: "問3", tag: "読解", pass: "p42",
      q: "Some roadside stations are popular because …",
      ch: ["people can buy expensive vegetables there.", "people who visit can have a cultural experience.", "Miku's uncle teaches tourists how to grow vegetables there.", "tourists can buy local fruits and vegetables there only during special events."], a: 1,
      kai: `「some roadside stations <mark>offer cultural experiences to people who visit</mark>」→ <b class="r">イ</b>。`,
      more: [{ h: "① 言いかえ", l: [["offer cultural experiences to people who visit", "people who visit can have a cultural experience"]], tip: "offer（提供する）→ have（体験できる）の言いかえ。" }] },
    { id: "4-4", d: 4, no: "問4", tag: "会話", pass: "p43",
      q: "空欄【A】に入るのは？（Keita：ラベルのおかげで安全だと感じられる → Miku：【A】）",
      ch: ["We should be careful.", "They look too old.", "I don't like labels.", "You're right."], a: 3,
      kai: `Miku はこのあと、ラベルのよさ（おじさんがお客さんと話せる）を続けている → 賛成 <b class="r">You're right.</b>（その通り）`,
      more: [{ h: "① 前とあとの流れ", l: [["Keita：ラベルで安全と感じられる（＋）", "Miku：【A】"], ["【A】のあと：おじさんにファンができた（＋）", "→ 賛成の言葉"]] }] },
    { id: "4-5", d: 4, no: "問5", tag: "文法", gram: true, pass: "p43", type: "order",
      q: "the roadside station〔 of / has / him / made / proud 〕his work. を正しい順に並べよう。",
      pre: "He also says that the roadside station", post: "his work.", words: ["of", "has", "him", "made", "proud"], ans: ["has", "made", "him", "proud", "of"],
      kai: `<b>make ＋ 人 ＋ ようす</b>（人を～にする）＋ 現在完了 has made。→ … <b class="r">has made him proud of</b> his work.`,
      more: [
        { h: "① has ＋ 過去分詞 ＝ 現在完了", f: "has|V:made", p: "has のあとは過去分詞。made（make の過去分詞）を続ける。「（ずっと）～してきた」。" },
        { h: "② make の型：人を～の気持ちにする", f: "V:make|P:人|C:ようす", p: "make him happy（彼を幸せにする）と同じ形。ここでは him ＋ proud（ほこらしい）。" },
        { h: "③ proud of ～ はセット", f: "C:proud|of|O:～", p: "be proud of ～ ＝「～をほこりに思う」。of のあとに his work。" },
        { h: "④ 完成した文を色で見る", b: "S:the roadside station|V:has made|P:him|C:proud|T:of|O:his work", p: "道の駅は／してきた／彼を／ほこらしい気持ちに／～について／自分の仕事。" }
      ] },
    { id: "4-6", d: 4, no: "問6", tag: "読解", pass: "p44",
      q: "本文④の内容と合うものは？",
      ch: ["People come to the roadside stations to meet the university students working there.", "Some roadside stations will be closed because they are too old.", "Miku explains how roadside stations try to sell more products.", "Local areas cannot develop without roadside stations."], a: 2,
      kai: `Miku は「協力してもっと売る・<mark>インターネットで売る・イベントをする</mark>」と説明している → <b class="r">ウ</b>。`,
      more: [{ h: "① 選択肢を ○× にする", ox: [["大学生に会いに来る", false, "話に出ない"], ["古いので閉鎖される", false, "修理する話。閉鎖は出ない"], ["もっと売る方法を説明", true, "sell more products・on the internet"], ["道の駅がないと発展できない", false, "言いすぎ"]] }] },
    { id: "4-7", mix: true, d: 4, no: "問7", tag: "文法", gram: true,
      q: "Tom：スープの作り方を学んだよ。<br>Keita：Great!（　　）me how to make the soup?<br>Tom：Sure. How about this Sunday?",
      ch: ["Can you tell", "Can you say", "Do you tell", "Can you to tell"], a: 0,
      kai: `Tom が Sure.（いいよ）と答えている → お願い「～してくれる？」 <b class="r">Can you tell</b> me how to make the soup?`,
      more: [
        { h: "① お願いの型", f: "Can you|V:動詞の原形|…?", p: "Can you ～? ＝「～してくれる？」。答えが Sure.（いいよ）ならお願い。" },
        { h: "② tell ＋ 人 ＋ how to ～", b: "Q:Can you|V:tell|P:me|O:how to make the soup", p: "tell は「人に」を直接続けられる。say は say to me と to が必要なので×。" },
        { h: "③ ×の選択肢", ox: [["Can you tell", true, "お願い＋tell 人"], ["Can you say", false, "say me とは言えない"], ["Do you tell", false, "お願いにならない"], ["Can you to tell", false, "can のあとに to は不要"]] }
      ] },

    /* ---------------- 大問5 ---------------- */
    { id: "5-1", mix: true, d: 5, no: "問1", tag: "読解", pass: "p5",
      q: "New teaching tools, such as projectors and screens, are（　　）when students study at school.（本文から1語）",
      ch: ["useful", "nervous", "old", "quiet"], a: 0,
      kai: `プロジェクターやスクリーンは授業をわかりやすくする → 本文「all the <mark>useful</mark> tools we have now」→ <b class="r">useful</b>（役に立つ）。`,
      more: [{ h: "① 言いかえ", l: [["They help to make lessons easier to understand.", "授業をわかりやすくする → 役に立つ"], ["the useful tools", "本文の1語 useful"]] }] },
    { id: "5-2", d: 5, no: "問2", tag: "読解", pass: "p5",
      q: "本文の内容と合うものは？",
      ch: ["プロジェクターやスクリーンによって、生徒は授業を理解することに苦労している。", "教科によって先生が変わるので、ある小学生は今でも緊張している。", "Ms. King が中学生の頃、授業は黒板を使って行われていた。", "教科担任制を採用する学校は、減ってきている。"], a: 2,
      kai: `「when I was a junior high school student, we only had <mark>a blackboard</mark> …」→ <b class="r">ウ</b>。`,
      more: [{ h: "① 選択肢を ○× にする", ox: [["道具で苦労している", false, "道具がないと苦労した（逆）"], ["今でも緊張", false, "at first（最初は）。今は happy"], ["中学生のころ黒板", true, "we only had a blackboard"], ["学校が減っている", false, "more and more（増えている）"]] }] },
    { id: "5-3a", mix: true, d: 5, no: "問3 ①", tag: "文法", gram: true,
      q: "スピーチの1文目（教室で学ぶ方が好き）。正しい英文は？",
      ch: ["I like studying in a classroom with teachers and friends better.", "I like study in a classroom with teachers and friends better.", "I like studying in a classroom with teachers and friends more better.", "I like studying in classroom with teacher and friend better."], a: 0,
      kai: `like のあとは studying（ing）、better は1語で「より好き」。a classroom・teachers and friends の形もそのまま → <b class="r">①</b>。`,
      more: [
        { h: "① 質問の文をそのまま使う", l: [["Which do you like better, studying in a classroom … or studying by watching videos …?", "I like studying in a classroom … better."]], tip: "質問の言葉を写せば、まちがえにくい。" },
        { h: "② 型", f: "I like|V:studying|M:どこで・だれと|better", p: "like ～ing（～するのが好き）＋ better（より）。" },
        { h: "③ ×の理由", ox: [["studying … better", true, "型どおり"], ["like study", false, "like のあとは ing（または to study）"], ["more better", false, "better だけで「より」"], ["in classroom with teacher", false, "a と複数の s が落ちている"]] }
      ] },
    { id: "5-3b", mix: true, d: 5, no: "問3 ②", tag: "文法", gram: true,
      q: "2文目以降（理由）。1文目「教室で学ぶ方が好き」に続く、正しい英文は？",
      ch: ["When I don't understand something, I can ask my teachers right away.", "Because I can talk with my friends.", "When I don't understand something, I can asking my teachers.", "I like videos because I can watch them many times."], a: 0,
      kai: `理由が1文目と合っていて、文法も正しい → <b class="r">①</b>。Because だけの文は文として不完全。④は動画派の理由で1文目と合わない。`,
      more: [
        { h: "① can のあとは動詞の原形", b: "S:I|V:can ask|P:my teachers|M:right away", p: "can ＋ ask（原形）。asking にしない。" },
        { h: "② When ～, … の形", f: "T:When|N:～のとき（文）|,|N:…できる（文）", p: "When のまとまりのあとにコンマ、そのあと本文。" },
        { h: "③ Because だけの文はダメ", tip: "Because I can talk with my friends. だけでは文が終わっていない。→ I like it because I can talk with my friends. のように、前に文をつなげる。" }
      ] }
  ],

  /* ---------------- 覚えるチェッカー ---------------- */
  // t: 単語・熟語・連語・文法　e: 英語　k: 読み　m: 意味　ex: 入試の文（覚える画面に出る）
  // 文法は q（問題文）・ch（選択肢）・a（答え）・m（ポイント）
  words: [
    { t: "単語", e: "especially", k: "イスペシャリィ", m: "特に", ex: "He likes animals, <b>especially</b> lions." },
    { t: "単語", e: "recommend", k: "レコメンド", m: "すすめる", ex: "What will the shop staff <b>recommend</b>?" },
    { t: "単語", e: "popular", k: "パピュラァ", m: "人気のある", ex: "a <b>popular</b> present" },
    { t: "単語", e: "temple", k: "テンプル", m: "寺", ex: "a Japanese <b>temple</b> in Kamakura" },
    { t: "単語", e: "bitter", k: "ビタァ", m: "苦い", ex: "The matcha was a little <b>bitter</b>." },
    { t: "単語", e: "grandparents", k: "グランドペアレンツ", m: "祖父母", ex: "My <b>grandparents</b> are farmers." },
    { t: "単語", e: "grow", k: "グロウ", m: "育てる", ex: "the vegetables my grandparents <b>grow</b>" },
    { t: "単語", e: "famous", k: "フェイマス", m: "有名な", ex: "I hope our curry will be <b>famous</b>." },
    { t: "単語", e: "traditional", k: "トラディショナル", m: "伝統的な", ex: "a local <b>traditional</b> dance" },
    { t: "単語", e: "local", k: "ロウカル", m: "地域の", ex: "<b>Local</b> people" },
    { t: "単語", e: "disaster", k: "ディザスタァ", m: "災害", ex: "How can we get ready for <b>disasters</b>?" },
    { t: "単語", e: "earthquake", k: "アースクウェイク", m: "地震", ex: "Disasters, such as <b>earthquakes</b>" },
    { t: "単語", e: "emergency", k: "イマージェンスィ", m: "緊急事態", ex: "in <b>emergencies</b>" },
    { t: "単語", e: "product", k: "プラダクト", m: "商品", ex: "Phase Free <b>products</b>" },
    { t: "単語", e: "unique", k: "ユーニーク", m: "めずらしい・独特な", ex: "I found a <b>unique</b> bag." },
    { t: "単語", e: "choice", k: "チョイス", m: "選択", ex: "a smart <b>choice</b>" },
    { t: "単語", e: "facility", k: "ファスィリティ", m: "施設", ex: "rest <b>facilities</b>" },
    { t: "単語", e: "repair", k: "リペア", m: "修理する", ex: "money is needed to <b>repair</b> them" },
    { t: "単語", e: "decrease", k: "ディクリース", m: "減る", ex: "the amount … is <b>decreasing</b>" },
    { t: "単語", e: "necessary", k: "ネセセリィ", m: "必要な", ex: "younger farmers are <b>necessary</b>" },
    { t: "単語", e: "useful", k: "ユースフル", m: "役に立つ", ex: "all the <b>useful</b> tools" },
    { t: "単語", e: "imagination", k: "イマジネイション", m: "想像力", ex: "students are not using their <b>imagination</b>" },
    { t: "単語", e: "nervous", k: "ナーヴァス", m: "緊張して", ex: "I was <b>nervous</b> at first." },
    { t: "単語", e: "subject", k: "サブジェクト", m: "教科", ex: "one teacher taught all <b>subjects</b>" },
    { t: "単語", e: "article", k: "アーティクル", m: "記事", ex: "I read an <b>article</b>." },
    { t: "熟語", e: "look for ～", k: "ルック フォー", m: "～をさがす", ex: "I'm <b>looking for</b> a present." },
    { t: "熟語", e: "get tired", k: "ゲット タイアド", m: "つかれる", ex: "I <b>got tired</b> after sitting seiza." },
    { t: "熟語", e: "decide to ～", k: "ディサイド トゥ", m: "～しようと決める", ex: "He <b>decides to</b> buy a present." },
    { t: "熟語", e: "ask 人 to ～", k: "アスク", m: "人に～するよう頼む", ex: "He <b>asked</b> Rena <b>to</b> go with him." },
    { t: "熟語", e: "prepare for ～", k: "プリペア フォー", m: "～に備える", ex: "<b>Preparing for</b> them may help to save lives." },
    { t: "熟語", e: "stand for ～", k: "スタンド フォー", m: "～を表す", ex: "What does it <b>stand for</b>?" },
    { t: "熟語", e: "according to ～", k: "アコーディング トゥ", m: "～によると", ex: "<b>According to</b> a website" },
    { t: "熟語", e: "thanks to ～", k: "サンクス トゥ", m: "～のおかげで", ex: "<b>Thanks to</b> those labels" },
    { t: "熟語", e: "be proud of ～", k: "プラウド オヴ", m: "～をほこりに思う", ex: "made him <b>proud of</b> his work" },
    { t: "熟語", e: "in addition to ～", k: "イン アディション トゥ", m: "～に加えて", ex: "<b>in addition to</b> the bag" },
    { t: "熟語", e: "at first", k: "アット ファースト", m: "最初は", ex: "I was nervous <b>at first</b>." },
    { t: "熟語", e: "more and more ～", k: "モア アンド モア", m: "ますます多くの～", ex: "<b>more and more</b> schools" },
    { t: "連語", e: "put up", k: "プット アップ", m: "掲示する・はる", ex: "will be <b>put up</b> on the wall" },
    { t: "連語", e: "tea ceremony", k: "ティー セレモウニィ", m: "茶道", ex: "tried <b>tea ceremony</b>" },
    { t: "連語", e: "brass band", k: "ブラス バンド", m: "吹奏楽部", ex: "our <b>brass band</b> club" },
    { t: "連語", e: "save lives", k: "セイヴ ライヴズ", m: "命を救う", ex: "help to <b>save lives</b>" },
    { t: "連語", e: "work together", k: "ワーク トゥゲザァ", m: "協力する", ex: "<b>working together</b> to sell more products" },
    { t: "連語", e: "free time", k: "フリー タイム", m: "ひまな時間", ex: "in your <b>free time</b>" },
    { t: "連語", e: "next month", k: "ネクスト マンス", m: "来月", ex: "open a new restaurant <b>next month</b>" },
    { t: "文法", q: "Thank you for (　) to our festival.", ch: ["coming", "come", "came", "to come"], a: 0, m: "for などの前置詞のあとの動詞は ～ing", ex: "Thank you for <b>coming</b> to our culture festival." },
    { t: "文法", q: "We are sure that (　) a nice day!", ch: ["you will have", "will you have", "you having", "you to have"], a: 0, m: "that のあとは 主語＋動詞（ふつうの文の順）", ex: "We are sure that <b>you will have</b> a nice day!" },
    { t: "文法", q: "The staff (　) us that the bag can store water.", ch: ["told", "said", "talked", "spoke"], a: 0, m: "tell ＋ 人 ＋ that ～（人に～と伝える）。say は人を直接続けない", ex: "The staff <b>told us that</b> the bag can store water." },
    { t: "文法", q: "The roadside station has made him (　) of his work.", ch: ["proud", "pride", "proudly", "to proud"], a: 0, m: "make ＋ 人 ＋ ようす（人を～にする）／be proud of ～", ex: "has made <b>him proud of</b> his work" },
    { t: "文法", q: "(　) you tell me how to make the soup?", ch: ["Can", "Do", "Are", "Did"], a: 0, m: "Can you ～? ＝ ～してくれる？（お願い）", ex: "<b>Can you tell</b> me how to make the soup?" },
    { t: "文法", q: "They will use the vegetables that his grandparents (　).", ch: ["grow", "grows", "growing", "to grow"], a: 0, m: "主語が複数（grandparents）→ 動詞に s はつけない", ex: "the vegetables that his grandparents <b>grow</b>" },
    { t: "文法", q: "They are daily items (　) we can use in emergencies.", ch: ["that", "who", "what", "where"], a: 0, m: "もの ＋ that ＋ 主語 ＋ 動詞（～が…するもの）", ex: "daily items <b>that we can use</b>" },
    { t: "文法", q: "It has (　) about thirty years since the system started.", ch: ["been", "be", "was", "being"], a: 0, m: "It has been ～ since …（…してから～たつ）＝ 現在完了", ex: "it <b>has been</b> about thirty years since …" },
    { t: "文法", q: "Which do you like (　), studying in a classroom or at home?", ch: ["better", "good", "more good", "best"], a: 0, m: "2つをくらべて「どちらが好き？」は like ～ better", ex: "Which do you like <b>better</b>, A or B?" },
    { t: "文法", q: "I'm going to tell you what I (　) last weekend.", ch: ["did", "do", "doing", "done"], a: 0, m: "last weekend（先週末）→ 過去形 did", ex: "what I <b>did</b> last weekend" }
  ]
};
/* 発音カタカナ（kana.py） */
window.DRILL["2026g"].kana = {"are": "アー", "can": "キャン", "did": "ディッド", "do": "ドゥー", "i": "アイ", "i'm": "アイム", "it": "イット", "thank": "サングク", "the": "ザ", "they": "ゼイ", "we": "ウィー", "which": "ウィッチ", "a": "ア", "about": "ア*バウ*ト", "according": "ア*コー*ディング", "addition": "ア*ディ*ション", "and": "アンド", "article": "*アー*ティクル", "ask": "アスク", "at": "アット", "bag": "バッグ", "band": "バンド", "be": "ビー", "been": "ビン", "being": "*ビー*イング", "best": "ベスト", "better": "*ベ*タァ", "bitter": "*ビ*タァ", "brass": "ブラス", "came": "ケイム", "ceremony": "*セ*レモウニィ", "choice": "チョイス", "classroom": "ク*ラ*スルーム", "come": "カム", "coming": "*カ*ミング", "daily": "*デイ*リィ", "day": "デイ", "decide": "ディ*サイ*ド", "decrease": "ディク*リー*ス", "disaster": "ディ*ザ*スタァ", "doing": "*ドゥー*イング", "done": "ダン", "earthquake": "*アー*スクウェイク", "emergencies": "イ*マー*ヂョンスィズ", "emergency": "イ*マー*ジェンスィ", "especially": "イス*ペ*シャリィ", "facility": "ファ*スィ*リティ", "famous": "*フェイ*マス", "festival": "*フェ*スティヴァル", "first": "ファースト", "for": "フォー", "free": "フリー", "get": "ゲット", "going": "*ゴウ*イング", "good": "グド", "grandparents": "グ*ラ*ンドペアレンツ", "grow": "グロウ", "growing": "グ*ロウ*イング", "grows": "グロウズ", "has": "ハズ", "have": "ハヴ", "having": "*ハ*ヴィング", "him": "ヒム", "his": "ヒズ", "home": "ホウム", "how": "ハウ", "imagination": "イマジ*ネイ*ション", "in": "イン", "items": "*アイ*テムズ", "last": "ラスト", "like": "ライク", "lives": "ライヴズ", "local": "*ロウ*カル", "look": "ルック", "made": "メイド", "make": "メイク", "me": "ミー", "month": "マンス", "more": "モア", "necessary": "*ネ*セセリィ", "nervous": "*ナー*ヴァス", "next": "ネクスト", "nice": "ナイス", "of": "オヴ", "or": "オー", "our": "*アウ*ア", "popular": "*パ*ピュラァ", "prepare": "プリ*ペア*", "pride": "プライド", "product": "プ*ラ*ダクト", "proud": "プラウド", "proudly": "プ*ラウ*ドリィ", "put": "プット", "recommend": "レコ*メ*ンド", "repair": "リ*ペア*", "roadside": "*ロウ*ドサイド", "said": "セド", "save": "セイヴ", "since": "スィンス", "soup": "スープ", "spoke": "スポウク", "staff": "スタッフ", "stand": "スタンド", "started": "ス*ター*ティド", "station": "ス*テイ*ション", "store": "ストア", "studying": "ス*タ*ディイング", "subject": "サブジェクト", "sure": "シュア", "system": "*スィ*ステム", "talked": "トークト", "tea": "ティー", "tell": "テル", "temple": "*テ*ンプル", "thanks": "サンクス", "that": "ザット", "thirty": "*サー*ディー", "time": "タイム", "tired": "*タイ*アド", "to": "トゥ", "together": "トゥ*ゲ*ザァ", "told": "トウルド", "traditional": "トラ*ディ*ショナル", "unique": "ユー*ニー*ク", "up": "アップ", "us": "アス", "use": "ユース", "useful": "*ユー*スフル", "vegetables": "*ヴェ*ヂテバルズ", "was": "ワズ", "water": "*ウォー*タァ", "weekend": "*ウィー*ケンド", "what": "ワット", "where": "ウェア", "who": "フー", "will": "ウィル", "work": "ワーク", "years": "イアズ", "you": "ユー"};
