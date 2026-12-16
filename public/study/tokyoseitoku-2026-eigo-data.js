/* 東京成徳大学深谷高校 2026年度 英語 — タブレット学習アプリのデータ
   答え・根拠は「英語 くわしい解説」（tools/tokyoseitoku_eigo_r6/y2026）と同じ。 */
(function () {
var V = window.V;
var B = V.blk, AR = V.arw, F = V.fml, CMP = V.cmp, VT = V.vt, PIC = V.pics, TL = V.tl, ST = V.stp;

/* ===== 大問1 長文（地獄谷スノーモンキーパーク） ===== */
var d1 = {
  n: 1, title: "長文読解（スノーモンキーパーク）",
  lead: "本文を読んで、(1)〜(8)に答えよう。横向きなら左に本文が出るよ。",
  words: [["be located in ～", "", "～にある"], ["forest", "", "森"], ["since ～", "", "～から（ずっと）"], ["bathe", "", "入浴する"], ["hot spring", "", "温泉"],
    ["surround", "", "囲む"], ["observe", "", "観察する"], ["habitat", "", "生息地"], ["suggest", "", "提案する"], ["entrance", "", "入り口"],
    ["scare", "", "こわがらせる"], ["permit", "", "許可する"], ["admission", "", "入場"], ["celebrate", "", "祝う"], ["anniversary", "", "～周年記念"]],
  passage: { title: "Jigokudani Snow Monkey Park", lines: [
    { p: "第1段落" },
    { en: "There is a wonderful place called Jigokudani Snow Monkey Park in Japan.", ja: "日本には地獄谷スノーモンキーパークと呼ばれるすばらしい場所があります。" },
    { en: "This park is located in a deep beautiful forest.", ja: "このパークは深く美しい森の中にあります。" },
    { en: "Since it opened in 1964, the park has been famous ( ① ) its snow monkeys.", ja: "1964年に開園してから、パークはスノーモンキー（で）有名です。", id: [1, 8] },
    { en: "<u>These monkeys are special</u> because they are the only monkeys in the world that live in the snow and bathe in the hot springs.", ja: "これらの猿は特別です。なぜなら雪の中に住み、温泉に入る、世界で唯一の猿だからです。", id: [2] },
    { en: "The park is not surrounded by the fence like a zoo, so we can observe monkeys in their natural habitat.", ja: "パークは動物園のようにさくで囲まれていないので、自然のすみかで猿を観察できます。" },
    { en: "It is a very peaceful and beautiful sight.", ja: "それはとてもおだやかで美しい光景です。" },
    { p: "第2段落" },
    { en: "One day in the winter 2023, a family from England visited the park.", ja: "2023年の冬のある日、イギリスから来た家族がパークを訪れました。", id: [8] },
    { en: "Emma Smith had heard of the park and suggested to her husband Oliver that they visit the place with their five-year-old son Liam.", ja: "エマ・スミスはパークのことを聞いていて、夫のオリバーに、5歳の息子リアムといっしょにそこを訪れようと提案しました。", id: [3, 5] },
    { en: "At the entrance of the park, they saw many visitors from abroad and the information of the park was written in English.", ja: "パークの入り口で、外国からの多くの客を見かけ、案内は英語で書かれていました。" },
    { en: "It showed as follows.", ja: "それには次のように書かれていました。" },
    { p: "【Points to remember when observing Snow Monkeys】" },
    { en: "1. Keep as much distance as possible between yourself and the monkeys, and do not touch or scare them. You can't enter the spa area.", ja: "1. 猿とはできるだけ距離をとり、さわったりこわがらせたりしない。温泉エリアには入れない。", id: [4, 6] },
    { en: "2. Do not bring dogs, cats, or other pets inside the park with you.", ja: "2. 犬・猫などのペットをパークに連れてこない。", id: [4] },
    { en: "3. Do not show or give any food to the monkeys.", ja: "3. 猿に食べ物を見せたり、あげたりしない。", id: [4, 7] },
    { en: "4. Photography (camera and video) is permitted, but do not bring your camera or mobile phone too close to the monkeys.", ja: "4. 撮影（カメラ・ビデオ）は許可されているが、カメラやスマホを猿に近づけすぎない。", id: [4, 6] },
    { p: "Entrance fee（入場料）" },
    { en: "Adults (age 18 and older): General 800 yen ／ Group 680 yen", ja: "大人（18歳以上）：一般 800円 ／ 団体（20名以上）680円", id: [5] },
    { en: "Children (age 6 and older): General 400 yen ／ Group 340 yen", ja: "子ども（6歳以上）：一般 400円 ／ 団体 340円", id: [5] },
    { p: "第3段落" },
    { en: "They saw wild monkeys bathing in the hot springs just like human beings.", ja: "一家は、まるで人間のように温泉に入っている野生の猿を見ました。" },
    { en: "And they enjoyed ( ② ).", ja: "そして彼らは（②）を楽しみました。", id: [6] },
    { en: "There was a new-born baby monkey, and her name was Sakura.", ja: "生まれたばかりの赤ちゃん猿がいて、名前はサクラでした。" },
    { en: "Liam said, \"The baby monkey over there is so cute! Can I give her some food?\"", ja: "リアムは「あそこの赤ちゃん猿はとてもかわいい！食べ物をあげてもいい？」と言いました。", id: [7] },
    { en: "Then Oliver answered, \"( ③ ).\"", ja: "するとオリバーは「（③）」と答えました。", id: [7] },
    { en: "After spending some time watching the monkeys, the family decided to try out the hot springs themselves.", ja: "しばらく猿を見たあと、家族は自分たちも温泉に入ってみることにしました。" },
    { p: "第4段落" },
    { en: "They visited a nearby Japanese spa and enjoyed the warm water.", ja: "一家は近くの日本の温泉に行き、温かいお湯を楽しみました。" },
    { en: "Then Oliver found a poster on the wall and said, \"Next year Jigokudani Snow Monkey Park will hold a big festival to celebrate ( ④ ) anniversary.\"", ja: "オリバーはかべのポスターを見つけて「来年、地獄谷スノーモンキーパークは（④）周年を祝う大きなお祭りを開くよ」と言いました。", id: [8] },
    { en: "\"Oh, nice! Let's visit the park again!\", Emma and Liam said in a loud voice and smiled.", ja: "「わあ、いいね！またパークに来よう！」とエマとリアムは大きな声で言って、ほほえみました。" },
    { p: "第5段落" },
    { en: "They had a wonderful time in Japan and also learned about the importance of protecting the wild animals and their habitat.", ja: "一家は日本ですばらしい時間を過ごし、野生動物とそのすみかを守ることの大切さも学びました。" },
    { en: "They realized that the snow monkeys were a precious part of nature and should be protected for the future generations to enjoy.", ja: "スノーモンキーは自然の大切な一部で、未来の世代が楽しめるように守られるべきだと気づきました。" }
  ] },
  qs: [
    { s: "(1)", g: true, q: "( ① ) に入る語は？<br><span class='en'>… the park has been famous ( ① ) its snow monkeys.</span>",
      ch: ["at", "by", "for", "in"], a: 2,
      kai: { pt: "famous（有名な）とセットで「～<b>で</b>有名だ」＝ <span class='en'>be famous <b>for</b> ～</span>", ox: ["at（～で：場所・時刻）famous とセットにならない", "by（～によって）famous とセットにならない", "for → be famous for ～「～で有名だ」", "in（～の中で）famous とセットにならない"], miss: "日本語の「～で」につられて in や at を選ばない。famous のあとは for。" },
      more: ST([
        "前置詞（at・by・for・in）は、<b>前の語とのセット</b>で決まる。セットごと覚えるのがいちばん早い！" + F("be famous for ～", "～で有名だ"),
        "文をブロックに分けてみよう。" + B([["the park", "パークは", 1], ["has been famous", "ずっと有名だ", 2], ["for", "～で", 4], ["its snow monkeys", "スノーモンキー", 3]]),
        "「何で有名か」の<b>理由・中身</b>を for のあとに置く。" + CMP([["o", "⭕ famous for", "<span class='en'>Kyoto is famous <b>for</b> its temples.</span><br>京都はお寺<b>で</b>有名"], ["x", "❌ famous in", "in は「場所の中」。<br><span class='en'>famous in Japan</span>（日本<b>で</b>有名）なら OK だけど、ここは「猿で」"]])
      ]) },
    { s: "(2)", q: "下線部 <span class='en'>These monkeys are special</span> の理由は？",
      ch: ["周りをフェンスで囲まれていて、野生の猿を安全に見学できるから。", "ここの猿は性格がおだやかで、めったに争わないから。", "雪山に住み、温泉につかる猿はここにしかいないから。", "人間によく調教されていて、雪を使った芸ができるから。"], a: 2,
      kai: { pt: "理由は下線部のすぐ後ろの <b>because</b>（なぜなら）のあとにある。", ox: ["本文は not surrounded（囲まれて<b>いない</b>）。逆", "性格の話は出てこない", "the only monkeys … live in the snow and bathe in the hot springs", "芸の話は出てこない"], miss: "ア の「フェンス」は本文に fence があるのでつられやすい。not（～ない）を見落とさない。" },
      more: ST([
        "下線部の文を2つに分けよう。" + B([["These monkeys are special", "この猿たちは特別だ", 1], ["because", "なぜなら", 4], ["they are the only monkeys …", "唯一の猿だから", 2]]),
        "the only monkeys を後ろから説明しているのが <b>that live …</b>。" + B([["the only monkeys", "唯一の猿", 2], ["that", "どんな？", 0], ["live in the snow", "雪の中に住む", 3], ["and", "そして", 0], ["bathe in the hot springs", "温泉に入る", 3]]),
        "つまり「雪＋温泉」の猿は<b>世界でここだけ</b> → ウ。"
      ]) },
    { s: "(3)", q: "最初にこのパークのことを知って、訪問しようと<b>提案した</b>のはだれ？",
      ch: ["Emma", "Liam", "Oliver", "Sakura"], a: 0,
      kai: { pt: "「提案した」＝ suggested。その<b>主語</b>（だれが）をさがす。", ox: ["Emma Smith had heard of the park and suggested …", "5歳の息子（連れて行かれた子ども）", "to her husband Oliver ＝ 提案<b>された</b>人", "赤ちゃん猿の名前"], miss: "suggested のすぐ後ろにある Oliver を選ばない。suggest to 人 ＝「人<b>に</b>」提案する。" },
      more: ST([
        "英語は「<b>だれが → どうした → だれに</b>」の順。" + B([["Emma Smith", "だれが", 4], ["suggested", "提案した", 2], ["to her husband Oliver", "夫のオリバーに", 1]]),
        "to のあとの人は「受け取る人」。" + PIC([["👩", "Emma", "提案した人", true], ["➡️", "suggested", "提案", false], ["👨", "Oliver", "提案された人", false]])
      ]) },
    { s: "(4)", q: "パーク内で<b>許可されている</b>ことは？",
      ch: ["パークで売っている猿専用の食べ物を買って与えることができる。", "犬や猫などのペットは、一匹だけなら一緒に入れる。", "猿をこわがらせないように注意し、優しくなでることができる。", "猿から距離を十分にとり、カメラやビデオで撮影することができる。"], a: 3,
      kai: { pt: "許可されている ＝ <b>is permitted</b>。Do not ～ / You can't ～ は「だめ」。", ox: ["ルール3 Do not show or give any food（だめ）", "ルール2 Do not bring … pets（全部だめ）", "ルール1 do not touch（だめ）", "ルール1 Keep distance ＋ ルール4 Photography is permitted"], miss: "イの「一匹だけ」のように条件をつけた選択肢にまどわされない。" },
      more: ST([
        "ルールを「🙆 してよい」と「🙅 だめ」に分けよう。" + VT(["ルール", "英語", "", "意味"], [["1", "do not touch or scare", "×", "さわらない・こわがらせない"], ["2", "Do not bring pets", "×", "ペット禁止"], ["3", "Do not … give any food", "×", "食べ物禁止"], [">4", "Photography is permitted", "○", "撮影OK"]]),
        "<b>Do not</b> ～ ＝「～するな」、<b>is permitted</b> ＝「許されている」。してよいのは撮影だけ → エ。"
      ]) },
    { s: "(5)", q: "スミスさん一家の入場料は、全部でいくら？",
      ch: ["1,360円", "1,600円", "1,700円", "2,000円"], a: 1,
      kai: { pt: "家族3人それぞれの料金を、料金表の<b>年れいの条件</b>で決めてたす。", ox: ["680円は20名以上の団体料金", "800（エマ）＋800（オリバー）＋0（5歳のリアム）", "計算が合わない", "5歳のリアムを子ども400円にしている"], miss: "age 6 and older ＝「6歳<b>以上</b>」。5歳のリアムは子ども料金に入らない（学校の解説も入場無料）。" },
      more: ST([
        "<b>and older</b> ＝「～歳以上」。" + F("age 6 and older", "6歳以上"),
        "家族を料金表にあてはめる。" + PIC([["👩", "Emma（大人）", "800円", true], ["👨", "Oliver（大人）", "800円", true], ["👦", "Liam（5歳）", "6歳未満 → 0円", true]]),
        "3人だけなので団体（20名以上）ではなく<b>一般</b>料金。" + '<div class="calc">800 ＋ 800 ＋ 0 ＝ <span class="r">1,600円</span></div>'
      ]) },
    { s: "(6)", q: "( ② ) に入るのは？　<span class='en'>And they enjoyed ( ② ).</span>",
      ch: ["<span class='en'>the hot springs with Snow Monkeys</span>", "<span class='en'>taking apples from trees with Snow Monkeys</span>", "<span class='en'>holding Snow Monkeys in their arms</span>", "<span class='en'>taking pictures of Snow Monkeys</span>"], a: 3,
      kai: { pt: "パークでは<b>ルールで許されたこと</b>しかできない → 撮影（ルール4）。", ox: ["ルール1 You can't enter the spa area.", "りんごの話は出てこない", "ルール1 do not touch them", "ルール4 Photography is permitted"], miss: "一家が温泉に入ったのは第4段落の、パークの外の温泉（a nearby Japanese spa）。" },
      more: ST([
        "(4) で分けたルールをそのまま使う！" + PIC([["♨️", "spa area", "温泉エリア ❌", false], ["🤗", "hold / touch", "だく・さわる ❌", false], ["📸", "take pictures", "写真 ⭕", true]]),
        F("take pictures of ～", "～の写真をとる")
      ]) },
    { s: "(7)", q: "リアムの「食べ物をあげてもいい？」に、お父さんの答え ( ③ ) は？",
      ch: ["<span class='en'>Yes, that's a good idea</span>", "<span class='en'>No, you can't do that</span>", "<span class='en'>Yes, bananas and apples are better</span>", "<span class='en'>No, I've already given her a lot</span>"], a: 1,
      kai: { pt: "Can I ～? ＝「～してもいい？」。ルール3で食べ物は禁止 → No。", ox: ["ルール3で禁止なので Yes ではない", "だめ、それはできないよ（ルール3）", "ルール3で禁止", "「もうたくさんあげた」＝ルール違反をしている"], miss: "No で始まればよい、とエを選ばない。あとの文まで読む。" },
      more: ST([
        F("Can I ～?", "～してもいいですか") + "　答え方は2つ。" + CMP([["", "⭕ OK のとき", "<span class='en'>Sure. / Yes, you can.</span>"], ["o", "🙅 だめのとき", "<span class='en'>No, you can't.</span>"]]),
        "ルール3 <span class='en'>Do not show or give any food</span> → <b>だめ</b>のほう。",
        "No の選択肢は2つ。" + CMP([["o", "イ No, you can't do that", "だめ、できないよ ⭕"], ["x", "エ No, I've already given …", "もう<b>あげた</b>（ルール違反）❌"]])
      ]) },
    { s: "(8)", q: "( ④ ) に入るのは？　<span class='en'>… a big festival to celebrate ( ④ ) anniversary.</span>",
      ch: ["60th", "70th", "80th", "90th"], a: 0,
      kai: { pt: "開園1964年、話している年2023年、お祭りは Next year ＝ 2024年。", ox: ["2024 − 1964 ＝ 60", "計算が合わない", "計算が合わない", "計算が合わない"], miss: "2023 − 1964 ＝ 59 で止めない。Next year（来年）なので2024年で計算。" },
      more: ST([
        "本文から年を3つ集めよう。" + TL([["1964", "開園", false], ["2023", "一家が来た", false], ["2024", "Next year お祭り", true]]),
        '<div class="calc">2024 − 1964 ＝ <span class="r">60</span>　→　60th（60周年）</div>',
        F("anniversary", "～周年記念") + "　60th ＝ sixtieth（60番目の）"
      ]) }
  ]
};

/* ===== 大問2 案内文（クラブ紹介フェア） ===== */
var d2 = {
  n: 2, title: "案内文（クラブ紹介フェア）",
  lead: "案内文と表を読んで答えよう。",
  words: [["join", "", "入る"], ["various", "", "様々な"], ["focus on ～", "", "～に重点をおく"], ["skill", "", "技術"], ["application", "", "申し込み"], ["deadline", "", "しめ切り"],
    ["hand in ～", "", "～を提出する"], ["home-room teacher", "", "学級担任"], ["confirm", "", "確認する"], ["perform", "", "実演する"], ["experiment", "", "実験"], ["university", "", "大学"]],
  passage: { title: "School Club Fair", lines: [
    { en: "Next spring, new high school students can join school clubs.", ja: "来年の春、高校の新入生はクラブに入ることができます。" },
    { en: "At the School Club Fair, students can meet teachers and members ( ① ) various clubs.", ja: "クラブ紹介フェアで、生徒は様々なクラブ（①）先生や部員に会えます。", id: [1] },
    { en: "Some clubs are for sports, like football or basketball.", ja: "サッカーやバスケットボールのようなスポーツのクラブもあります。" },
    { en: "Others focus on culture, such as tea ceremony or calligraphy.", ja: "茶道や書道のような文化に重点をおくクラブもあります。" },
    { en: "There are also clubs for science, music, and English conversation.", ja: "科学、音楽、英会話のクラブもあります。" },
    { en: "Joining a club ( ② ) students make new friends, practice teamwork, and learn skills.", ja: "クラブに入ることは、生徒が新しい友達を作り、チームワークを練習し、技術を学ぶ（②）。", id: [2] },
    { en: "Clubs usually meet after school and sometimes on weekends.", ja: "クラブはふつう放課後に、ときどき週末にも集まります。" },
    { p: "Important Dates（大事な日付）" },
    { en: "April 10, 2026: Club Fair Day – students visit all clubs and ask questions.", ja: "4月10日：クラブ紹介フェアの日。全部のクラブを訪れて質問する。", id: [4] },
    { en: "April 17, 2026: Application Deadline – students must choose at least one club and hand in their form to their home-room teacher.", ja: "4月17日：申し込みのしめ切り。1つ以上選び、申込書を学級担任に出す。", id: [5] },
    { en: "April 17, 2026: First Club Meeting – students meet other members and start activities.", ja: "4月17日：最初のクラブの集まり。部員に会い、活動を始める。", id: [6] },
    { en: "June 15, 2026: Mid-Year Check – teachers confirm that students are happy with their clubs.", ja: "6月15日：中間チェック。先生が、生徒がクラブに満足しているか確かめる。" },
    { en: "September 20, 2026: Cultural Festival – many clubs perform or show their activities.", ja: "9月20日：文化祭。多くのクラブが実演や発表をする。" },
    { p: "Club（クラブ）／ Activity（主な活動）／ Special Point（特ちょう）" },
    { en: "Football Club: Training and practice matches ／ Big city tournament in the summer", ja: "サッカー部：トレーニングと練習試合 ／ 夏の大きな市の大会" },
    { en: "Science Club: Experiments, science fair projects ／ Chance to visit a university", ja: "科学部：実験、科学フェアの研究 ／ 大学を訪れる機会", id: [3] },
    { en: "Tea Ceremony: Learn traditional Japanese culture ／ Perform at the school cultural festival", ja: "茶道部：日本の伝統文化を学ぶ ／ 学校の文化祭で実演する", id: [7] },
    { en: "Music Club: Play instruments, sing in a band or choir ／ End-of-year concert", ja: "音楽部：楽器、バンドや合唱で歌う ／ 年末のコンサート" },
    { en: "English Club: Practice speaking and games in English ／ Chat with foreign guests", ja: "英会話部：英語で話す練習とゲーム ／ 外国からの客とおしゃべり" }
  ] },
  qs: [
    { s: "(1)", g: true, q: "( ① ) に入る語は？<br><span class='en'>… students can meet teachers and members ( ① ) various clubs.</span>",
      ch: ["from", "to", "by", "on"], a: 0,
      kai: { pt: "それぞれのクラブ<b>から来た</b>先生や部員 → <span class='en'>人 ＋ from ～</span>", ox: ["様々なクラブから来た部員", "様々なクラブへの部員（意味が通らない）", "様々なクラブによって部員（意味が通らない）", "様々なクラブの上の部員（意味が通らない）"] },
      more: ST([
        F("人 ＋ from ～", "～から来た人・～の人") + "<br><span class='en'>a student <b>from</b> Japan</span>（日本から来た生徒）",
        B([["members", "部員", 1], ["from", "～から来た", 4], ["various clubs", "様々なクラブ", 2]]),
        "絵で考えよう：🏫 各クラブ ➡️ 👥 フェアに来た先生・部員。出発点を表すのが <b>from</b>。"
      ]) },
    { s: "(2)", g: true, q: "( ② ) に入る語は？<br><span class='en'>Joining a club ( ② ) students make new friends, practice teamwork, and learn skills.</span>",
      ch: ["lets", "helps", "makes", "teaches"], a: 1,
      kai: { pt: "後ろが〈人 ＋ 動詞の原形〉。意味が合うのは <span class='en'><b>help</b> ＋ 人 ＋ 原形</span>「人が～するのを助ける」。", ox: ["let ＝ 許す（～させてあげる）意味が合わない", "クラブに入ることは、友達作りなどを助ける", "make ＝ むりに～させる（強制）意味が合わない", "teach ＋ 人 ＋ 原形 の形はない"], miss: "すぐ後ろの make new friends の make につられて makes を選ばない。" },
      more: ST([
        "文の骨組みを見よう。" + B([["Joining a club", "主語：クラブに入ること", 1], ["( ② )", "動詞", 4], ["students", "人", 2], ["make new friends …", "動詞の原形", 3]]),
        "〈動詞 ＋ 人 ＋ 原形〉の形を作れる3つの動詞を、気持ちでくらべよう。" + PIC([["🙆", "let", "～させてあげる（許可）", false], ["🤝", "help", "～するのを手伝う", true], ["😤", "make", "むりに～させる", false]]),
        "クラブは友達作りや技術を学ぶのを「<b>手伝ってくれる</b>」→ helps（主語が1つなので s がつく）。"
      ]) },
    { s: "(3)", q: "<b>大学を見学したい</b>生徒にあうクラブは？",
      ch: ["サッカー部", "吹奏楽部", "英会話部", "科学部"], a: 3,
      kai: { pt: "大学 ＝ <b>university</b>。表の Special Point の列から university をさがす。", ox: ["Big city tournament（夏の大会）", "End-of-year concert（年末のコンサート）", "Chat with foreign guests", "Chance to visit a university"] },
      more: ST(["表の問題は「<b>さがす英語</b>」を先に決めると速い。" + F("大学", "university"), VT(["クラブ", "Special Point", ""], [["Football", "Big city tournament", "×"], [">Science", "Chance to visit a <b>university</b>", "○"], ["Tea Ceremony", "Perform at the festival", "×"], ["Music", "End-of-year concert", "×"], ["English", "Chat with foreign guests", "×"]])]) },
    { s: "(4)", q: "2026年<b>4月10日</b>に予定されていることは？",
      ch: ["新入生が顧問の先生に会う。", "新入生がチームワークや技術を習得する。", "新入生がクラブを訪れて質問する。", "先生が新入生の様子を確認する。"], a: 2,
      kai: { pt: "日付の表の <b>April 10</b> の行：visit all clubs and ask questions", ox: ["April 10 の行に teacher はない", "クラブに入ると身につくこと（日付の行ではない）", "visit all clubs and ask questions", "6月15日の Mid-Year Check"], miss: "エは表にあるが日付がちがう（6月15日）。必ず日付の行を確かめる。" },
      more: ST(["月の名前を覚えよう。" + VT(["英語", "月"], [[">April", "4月"], ["June", "6月"], ["September", "9月"]]), B([["April 10", "4月10日", 4], ["students visit all clubs", "全部のクラブを訪れる", 2], ["and ask questions", "そして質問する", 3]])]) },
    { s: "(5)", q: "新入生は申込書を4月17日までに<b>だれに</b>提出する？",
      ch: ["自分の両親", "クラブの部長", "学級担任", "顧問の先生"], a: 2,
      kai: { pt: "hand in ～ ＝「～を提出する」。だれに出すかは <b>to のあと</b>。", ox: ["parents は出てこない", "本文にない", "to their home-room teacher", "クラブの先生ではなく学級担任"], miss: "「クラブの申込書だから顧問の先生」と考えない。本文に書いてある人を選ぶ。" },
      more: ST([F("hand in ～", "～を提出する"), B([["hand in", "提出する", 2], ["their form", "申込書を", 1], ["to", "～に", 4], ["their home-room teacher", "学級担任", 4]]), "home-room ＝ ホームルーム → クラスの担任の先生 👩‍🏫"]) },
    { s: "(6)", q: "新入生が部員に初めて会い、<b>活動を始める</b>のはいつ？",
      ch: ["4月17日", "6月15日", "新入生が決められる。", "部活により異なる。"], a: 0,
      kai: { pt: "meet other members and start activities の行 → April 17。", ox: ["April 17: First Club Meeting", "6月15日は Mid-Year Check", "日付は決まっている", "全員同じ日"], miss: "April 17 は2行ある（しめ切りの日と最初の集まりの日が同じ）。" },
      more: ST([TL([["4/10", "フェア", false], ["4/17", "しめ切り＋最初の集まり", true], ["6/15", "中間チェック", false], ["9/20", "文化祭", false]]), F("start activities", "活動を始める")]) },
    { s: "(7)", q: "<span class='en'>Which club performs at the school cultural festival?</span>",
      ch: ["<span class='en'>Football Club.</span>", "<span class='en'>Tea Ceremony Club.</span>", "<span class='en'>Music Club.</span>", "<span class='en'>English Club.</span>"], a: 1,
      kai: { pt: "perform ＝ 実演する。cultural festival ＝ 文化祭。茶道部の Special Point にある。", ox: ["夏の大会", "Perform at the school cultural festival", "音楽部の発表は年末のコンサート", "Chat with foreign guests"], miss: "「演奏」と考えて音楽部を選ばない。" },
      more: ST(["質問文の大事な単語を日本語にしよう。" + B([["Which club", "どのクラブが", 4], ["performs", "実演する", 2], ["at the school cultural festival?", "学校の文化祭で", 1]]), PIC([["🍵", "Tea Ceremony", "文化祭で実演 ⭕", true], ["🎵", "Music", "年末のコンサート", false]])]) }
  ]
};

/* ===== 大問3 会話文（フミとシュンタ） ===== */
var d3 = {
  n: 3, title: "会話文（新しいケーキ屋）",
  lead: "会話を読んで、英語の質問に答えよう。",
  words: [["huge", "", "巨大な"], ["colorful", "", "色あざやかな"], ["cousin", "", "いとこ"], ["amazing", "", "すばらしい"], ["favorite", "", "大好きなもの"], ["crowded", "", "混んでいる"],
    ["plus", "", "それに"], ["invite", "", "誘う"], ["definitely", "", "もちろん"], ["prefer", "", "～のほうを好む"], ["half past ～", "", "～時半"]],
  passage: { title: "Fumi と Shunta の会話", lines: [
    { spk: "①Fumi", en: "Hey, Shunta, have you heard about the new cake shop near Fukaya Station?", ja: "ねえ、シュンタ、深谷駅の近くの新しいケーキ屋のことを聞いた？", id: [1] },
    { spk: "②Shunta", en: "Yeah! Meg's Mega Cakes. It just opened last week, right? I saw some pictures online.", ja: "うん！メグズ・メガ・ケイクスだね。先週開店したばかりだよね？ネットで写真を見たよ。" },
    { spk: "③Fumi", en: "Same here! The cakes look huge and really colorful.", ja: "私も！ケーキがすごく大きくて、本当に色あざやか。" },
    { spk: "④Shunta", en: "I know! My cousin went there and said the strawberry shortcake was amazing.", ja: "そうなんだ！いとこが行って、いちごのショートケーキがすばらしかったって。" },
    { spk: "⑤Fumi", en: "That's my favorite. We should go and try it after school.", ja: "それ、私の大好物。放課後に行って食べてみようよ。", id: [1] },
    { spk: "⑥Shunta", en: "Good idea. It's also close to the station, so it's easy to get there.", ja: "いい考えだね。駅にも近いし、行きやすいね。", id: [2] },
    { spk: "⑦Fumi", en: "True. And it's not as crowded as the coffee shops near the mall.", ja: "そうだね。それにモールの近くのコーヒー店ほど混んでいない。", id: [2] },
    { spk: "⑧Shunta", en: "Right. Plus, we can relax and talk before studying for the entrance exam.", ja: "そうだね。それに、入試の勉強をする前にくつろいで話せる。" },
    { spk: "⑨Fumi", en: "Exactly. Should we invite Yuna, too? She loves sweets.", ja: "その通り。ユナも誘う？甘いものが大好きだから。", id: [3] },
    { spk: "⑩Shunta", en: "Definitely. Let's ask her to come with us.", ja: "もちろん。いっしょに来てってたのもう。", id: [3] },
    { spk: "⑪Fumi", en: "Okay, what time should we meet?", ja: "わかった。何時に会う？" },
    { spk: "⑫Shunta", en: "How about 4:30 p.m. at Fukaya Station?", ja: "午後4時30分に深谷駅はどう？", id: [4] },
    { spk: "⑬Fumi", en: "Sounds good. I'll bring my phone so we can take pictures.", ja: "いいね。写真がとれるようにスマホを持っていくね。" },
    { spk: "⑭Shunta", en: "Great! I'll save some money for a big slice of cake.", ja: "いいね！大きな1切れのケーキのためにお金をとっておくよ。" },
    { spk: "⑮Fumi", en: "Perfect. It's going to be fun to check out the new shop!", ja: "完ぺき。新しいお店を見てみるのが楽しみ！" }
  ] },
  qs: [
    { s: "(1)", q: "<span class='en'>What are Fumi and Shunta planning to do?</span>",
      ch: ["<span class='en'>They are planning to go shopping at the mall.</span>", "<span class='en'>They are planning to visit the new cake shop.</span>", "<span class='en'>They are planning to go to the coffee shop near the mall.</span>", "<span class='en'>They are planning to study at the library near the mall.</span>"], a: 1,
      kai: { pt: "⑤ We should go and try it（行って食べてみよう）。話題は① the new cake shop。", ox: ["モールは⑦でくらべているだけ", "① the new cake shop ＋ ⑤ We should go and try it", "⑦「コーヒー店ほど混んでいない」とくらべただけ", "library は出てこない"], miss: "mall や coffee shop が本文にあるのでウを選びやすい。" },
      more: ST([F("be planning to ～", "～する予定だ") + "　予定は「<b>～しよう</b>」の発言をさがす。", F("We should ～", "～しようよ"), B([["We should", "～しようよ", 4], ["go and try", "行って食べてみる", 2], ["it", "＝ショートケーキ", 1]]) + "どこで？ → ① <span class='en'>the new cake shop</span> 🍰"]) },
    { s: "(2)", q: "<span class='en'>Why do they prefer Meg's Mega Cakes?</span>",
      ch: ["<span class='en'>Because it is cheaper than the mall and popular among students.</span>", "<span class='en'>Because it has coffee and tea only, and they can relax and talk.</span>", "<span class='en'>Because it is bigger than the station and opened last week.</span>", "<span class='en'>Because it is close to Fukaya Station and not too crowded.</span>"], a: 3,
      kai: { pt: "店の<b>よい点</b>は⑥（駅に近い）と⑦（混んでいない）。両方入っているのがエ。", ox: ["cheaper は出てこない", "本文にない", "開店は合うが huge なのはケーキ", "⑥ close to the station ＋ ⑦ not as crowded"], miss: "選択肢の<b>全部</b>が本文と合うかを確かめる。" },
      more: ST([F("not as ～ as …", "…ほど～ではない"), B([["it's", "その店は", 1], ["not as crowded", "混んでいない", 4], ["as", "～ほど", 0], ["the coffee shops", "コーヒー店", 2]]), PIC([["🚉", "close to the station", "駅に近い ⭕", true], ["👥", "not crowded", "混んでいない ⭕", true]])]) },
    { s: "(3)", q: "<span class='en'>Who else do they want to invite?</span>",
      ch: ["<span class='en'>They want to invite Fumi.</span>", "<span class='en'>They want to invite Megu.</span>", "<span class='en'>They want to invite Shunta's cousin.</span>", "<span class='en'>They want to invite Yuna.</span>"], a: 3,
      kai: { pt: "invite（誘う）をさがす → ⑨ Should we invite Yuna, too?　⑩ Definitely.", ox: ["フミは話している本人", "Meg's は店の名前", "いとこはもう店に行った人", "⑨ invite Yuna ⑩ Definitely"], miss: "店の名前 Meg's の Meg につられてイを選ばない。" },
      more: ST([F("Who else ～?", "ほかにだれを～？"), PIC([["👧", "Fumi", "話している人", false], ["👦", "Shunta", "話している人", false], ["👧", "Yuna", "誘いたい人 ⭕", true]])]) },
    { s: "(4)", q: "<span class='en'>What time will they meet at Fukaya Station?</span>",
      ch: ["<span class='en'>They will meet at ten to four.</span>", "<span class='en'>They will meet at around five.</span>", "<span class='en'>They will meet at half past four.</span>", "<span class='en'>They will meet at four thirteen.</span>"], a: 2,
      kai: { pt: "⑫ 4:30 p.m. ＝ half past four。", ox: ["ten to four ＝ 4時10分前（3:50）", "around five ＝ 5時ごろ", "half past four ＝ 4時30分", "four thirteen ＝ 4:13（thirty ではない）"], miss: "thirteen（13）と thirty（30）を取りちがえない。" },
      more: ST(["時計で見るとすぐわかる！<br>" + V.clock(4, 30, "half past four<br>4:30", "#e8434f") + V.clock(3, 50, "ten to four<br>3:50") + V.clock(4, 13, "four thirteen<br>4:13"),
        F("half past ～", "～時半（30分）") + "<br>" + F("ten to ～", "～時10分前"), "past ＝ 過ぎて、half ＝ 半分（60分の半分＝30分）"]) }
  ]
};

/* ===== 大問4 単語の説明 ===== */
var d4 = {
  n: 4, title: "単語の説明（定義）",
  lead: "英語の説明にあう単語を選ぼう。最初の名詞で仲間を決めるのがコツ！",
  qs: [
    { s: "(1)", q: "<span class='en'>A small piece of rubber that you use to clean pencil or pen marks from paper.</span>",
      ch: ["ruler", "marker", "brush", "eraser"], a: 3,
      kai: { pt: "小さなゴム（rubber）で、鉛筆やペンのあとを消すもの → 消しゴム。", ox: ["ruler 定規", "marker マーカー（書く道具）", "brush ブラシ・筆", "eraser 消しゴム"] },
      more: ST([PIC([["📏", "ruler", "定規", false], ["🖍️", "marker", "マーカー", false], ["🖌️", "brush", "筆", false], ["🧽", "eraser", "消しゴム", true]]), VT(["", "小さなゴム", "あとを消す"], [["ruler", "×", "×"], ["marker", "×", "×"], ["brush", "×", "×"], [">eraser", "○", "○"]])]) },
    { s: "(2)", q: "<span class='en'>A bird that can't fly and lives in New Zealand. It is also a name of a fruit.</span>",
      ch: ["penguin", "kiwi", "duck", "swallow"], a: 1,
      kai: { pt: "飛べない鳥 ＋ ニュージーランド ＋ 果物の名前 → kiwi。", ox: ["飛べないが果物の名前ではない", "3つの条件すべて○", "アヒル・カモ（飛べる）", "ツバメ（飛べる）"], miss: "条件を<b>全部</b>みたすものを選ぶ。" },
      more: ST([PIC([["🐧", "penguin", "飛べない／果物×", false], ["🥝", "kiwi", "飛べない＋果物 ⭕", true], ["🦆", "duck", "飛べる", false], ["🐦", "swallow", "飛べる", false]]), VT(["", "飛べない鳥", "NZ", "果物の名前"], [["penguin", "○", "△", "×"], [">kiwi", "○", "○", "○"], ["duck", "×", "－", "×"], ["swallow", "×", "－", "×"]])]) },
    { s: "(3)", q: "<span class='en'>Two pieces of bread with cheese, ham, cooked egg etc. between them.</span>",
      ch: ["sandwich", "pancake", "pizza", "donut"], a: 0,
      kai: { pt: "パン2枚の<b>間に</b>（between）はさむ → sandwich。", ox: ["パン2枚＋間にはさむ", "パンケーキ", "1枚の生地の上にのせる", "ドーナツ"] },
      more: ST([F("between ～", "～の間に"), PIC([["🥪", "sandwich", "2枚の間にはさむ ⭕", true], ["🥞", "pancake", "", false], ["🍕", "pizza", "上にのせる", false], ["🍩", "donut", "", false]])]) },
    { s: "(4)", q: "<span class='en'>A piece of furniture for one person to sit on, which has a back, a seat, and four legs.</span>",
      ch: ["desk", "horse", "baby", "chair"], a: 3,
      kai: { pt: "<b>家具（furniture）</b>で、1人がすわる、背もたれ・座面・4本の脚 → chair。", ox: ["家具だがすわるものではない", "脚は4本だが家具ではない", "家具ではない", "すべての条件に合う"], miss: "four legs だけを見て horse を選ばない。最初の名詞 furniture で仲間を決める。" },
      more: ST(["最初の名詞で仲間を決める！" + F("furniture", "家具"), PIC([["🪑", "chair", "家具・すわる ⭕", true], ["🗄️", "desk", "家具・すわらない", false], ["🐴", "horse", "家具ではない", false], ["👶", "baby", "家具ではない", false]])]) }
  ]
};

/* ===== 大問5 書きかえ（本番は書く問題 → アプリでは選ぶ） ===== */
var d5 = {
  n: 5, title: "書きかえ（ほぼ同じ意味）",
  lead: "本番は（　）に語を<b>書く</b>問題。アプリでは選んで答えよう。答えのつづりも覚えよう！",
  qs: [
    { s: "(1)", g: true, q: "<span class='en'>They play baseball well.<br>They are <span class='blank'>（　）</span> baseball players.</span>",
      ch: ["well", "good", "better", "best"], a: 1,
      kai: { done: "They are good baseball players.", pt: "well（上手に）は動作の説明。人（players）の前に置く「上手な」は <b>good</b>。", ox: ["well は動作（play）を説明する語", "good ＋ 名詞（players）", "比べていないので better ではない", "the がないので best ではない"], miss: "well をそのまま入れない。（　）の後ろが名詞なので good。" },
      more: ST([
        "2つの文を<b>上下に並べて</b>、変わった所を見つけよう。" + B([["They", "彼らは", 0], ["play", "する", 1], ["baseball", "野球を", 0], ["well", "上手に", 4]]) + AR("言いかえ") + B([["They", "彼らは", 0], ["are", "～である", 1], ["good", "上手な", 4], ["baseball players", "野球選手", 2]]),
        "何を説明するかで語がかわる。" + CMP([["", "well（上手に）", "<b>動作</b>を説明<br><span class='en'>play <b>well</b></span>"], ["o", "good（上手な）", "<b>人・もの</b>を説明<br><span class='en'><b>good</b> players</span>"]])
      ]) },
    { s: "(2)", g: true, q: "<span class='en'>I like to fish in the sea.<br>I am <span class='blank'>（　）</span> of fishing in the sea.</span>",
      ch: ["fun", "found", "fond", "famous"], a: 2,
      kai: { done: "I am fond of fishing in the sea.", pt: "<span class='en'>be fond of ～</span> ＝「～が好きだ」＝ like ～", ox: ["fun（楽しみ）be fun of の形はない", "found は find の過去形", "be fond of ～ ＝ ～が好き", "be famous for ～ ＝ ～で有名（of ではない）"], miss: "つづりに注意！ fond ＝ フォンド。" },
      more: ST([F("like ～", "～が好き") + AR("同じ意味") + F("be fond of ～", "～が好き"),
        B([["I", "私は", 0], ["am fond of", "～が好き", 4], ["fishing", "釣りをすること", 2], ["in the sea", "海で", 0]]),
        "of のあとは名詞か <b>ing</b> の形。だから fish → fishing。" + CMP([["x", "❌", "<span class='en'>fond of fish</span>（動詞のまま）"], ["o", "⭕", "<span class='en'>fond of fish<b>ing</b></span>"]])
      ]) },
    { s: "(3)", g: true, q: "<span class='en'>I didn't have a dictionary, so I didn't understand this word.<br>I didn't understand this word <span class='blank'>（　）</span> I didn't have a dictionary.</span>",
      ch: ["so", "because", "but", "if"], a: 1,
      kai: { done: "I didn't understand this word because I didn't have a dictionary.", pt: "so のあとは<b>結果</b>、because のあとは<b>理由</b>。順番が入れかわったら because。", ox: ["so のあとは結果。ここは理由が来る", "because ＋ 理由", "but は「しかし」", "if は「もし～なら」"], miss: "本番では since・as・for でも正解（学校の解答）。" },
      more: ST([
        "<b>理由</b>と<b>結果</b>に色分けしよう。" + B([["辞書がなかった", "理由", 2], ["so", "だから", 4], ["わからなかった", "結果", 1]]) + AR("順番が入れかわる") + B([["わからなかった", "結果", 1], ["because", "なぜなら", 4], ["辞書がなかった", "理由", 2]]),
        F("理由, so 結果", "結果 because 理由")
      ]) }
  ]
};

/* ===== 大問6 文法の選択 ===== */
var d6 = {
  n: 6, title: "文法の選択",
  lead: "（　）の前後を見て、「いつの話か」と「主語」をヒントにしよう。",
  qs: [
    { s: "(1)", g: true, q: "<span class='en'>You <span class='blank'>（　）</span> help your father tomorrow.</span>",
      ch: ["will must", "will have to", "will has to", "will had to"], a: 1,
      kai: { pt: "tomorrow → 未来。will のあとは<b>原形</b>。will と must は並べられないので <b>will have to</b>。", ox: ["助動詞（will・must）は2つ並べられない", "will ＋ 原形 have to", "has は原形ではない", "had は過去形"], miss: "「must ＝ しなければならない」だけで ア を選ばない。" },
      more: ST([
        "助動詞は<b>1つの文に1つだけ</b>。" + CMP([["x", "❌ will must", "助動詞が2つ 💥"], ["o", "⭕ will have to", "must のかわりに have to"]]),
        "will のあとは必ず<b>原形</b>。" + VT(["形", "原形？", ""], [["has", "3人称単数の形", "×"], [">have", "原形", "○"], ["had", "過去形", "×"]]),
        B([["You", "あなたは", 1], ["will have to", "～しなければならないだろう", 4], ["help your father", "お父さんを手伝う", 2], ["tomorrow", "明日", 3]])
      ]) },
    { s: "(2)", g: true, q: "<span class='en'>Who <span class='blank'>（　）</span> to school with you every day?</span>",
      ch: ["go", "goes", "going", "to go"], a: 1,
      kai: { pt: "<b>Who（だれが）が主語</b>。Who は3人称単数あつかい → goes。", ox: ["s がない", "Who ＋ 動詞（s のつく形）", "be 動詞がないので動詞にならない", "to ＋ 原形は文の動詞にならない"], miss: "「疑問文だから do を使う」と考えない。Who が主語ならふつうの文と同じ語順。" },
      more: ST([
        "ふつうの文と並べるとわかる！" + B([["Ken", "主語", 1], ["goes", "行く", 4], ["to school", "学校へ", 0]]) + AR("Ken を Who にかえるだけ") + B([["Who", "主語：だれが", 1], ["goes", "行く", 4], ["to school?", "学校へ", 0]]),
        "Who は「1人」と考える → he と同じで <b>goes</b>。" + F("Who ＋ 動詞（s）～?", "だれが～しますか")
      ]) },
    { s: "(3)", g: true, q: "<span class='en'>We haven't done our work <span class='blank'>（　）</span>.</span>",
      ch: ["still", "already", "yet", "just"], a: 2,
      kai: { pt: "現在完了の<b>否定文</b>の最後の「まだ」は <b>yet</b>。", ox: ["still は動詞の前などに置く", "already（もう）はふつうの文", "have not ＋ 過去分詞 ～ yet", "just（ちょうど）はふつうの文"], miss: "日本語の「まだ」から still を選ばない。" },
      more: ST([
        "文の形で使う語が決まっている！" + VT(["文の形", "語", "意味", "置く所"], [["ふつうの文", "already", "もう", "have と過去分詞の間"], ["ふつうの文", "just", "ちょうど", "have と過去分詞の間"], [">否定文", "yet", "まだ（～ない）", "文の最後"], ["疑問文", "yet", "もう（～した？）", "文の最後"]]),
        B([["We", "私たちは", 0], ["haven't done", "終えていない", 1], ["our work", "宿題を", 0], ["yet", "まだ", 4]])
      ]) }
  ]
};

/* ===== 大問7 並べかえ ===== */
var d7 = {
  n: 7, title: "並べかえ",
  lead: "語句をタップして正しい順に並べよう。まちがえたら上の語句をタップすると外せるよ。",
  qs: [
    { s: "(1)", g: true, q: "これは昨日壊された窓です。<br><span class='en'>（　　　　）yesterday.</span>",
      order: ["this", "broken", "the window", "is"], a: [0, 3, 2, 1], tail: "yesterday.",
      kai: { done: "This is the window broken yesterday.", pt: "骨組み「これは窓です」→ 後ろから「昨日壊された」をつける（名詞 ＋ 過去分詞）。", miss: "broken を the window の前に置かない。語句（yesterday）がつくときは名詞の後ろ。" },
      more: ST([
        "まず骨組み。" + B([["This", "これは", 1], ["is", "です", 1], ["the window", "窓", 2]]),
        "残りの broken（壊された）は窓の<b>説明</b>。後ろから説明をくっつける！" + B([["the window", "窓", 2], ["⬅", "", 0], ["broken yesterday", "昨日壊された", 4]]),
        CMP([["o", "1語だけ → 前", "<span class='en'>a <b>broken</b> window</span>"], ["o", "語句がつく → 後ろ", "<span class='en'>the window <b>broken yesterday</b></span>"]])
      ]) },
    { s: "(2)", g: true, q: "これは日本で最も高い山の一つです。<br><span class='en'>This is（　　　　）mountains in Japan.</span>",
      order: ["highest", "the", "of", "one"], a: [3, 2, 1, 0],
      kai: { done: "This is one of the highest mountains in Japan.", pt: "<span class='en'>one of the ＋ 最上級 ＋ 複数名詞</span> ＝「最も～な…の1つ」", miss: "one of のあとの名詞は複数形（mountains）。" },
      more: ST([
        F("one of the ＋ 最上級 ＋ 名詞s", "最も～な…の1つ"),
        "絵で見よう：🏔🏔🏔🏔 高い山たち（mountains）の中の <b>1つ</b>（one）。",
        B([["one", "1つ", 4], ["of", "～の中の", 1], ["the highest", "最も高い", 2], ["mountains", "山たち", 3]])
      ]) },
    { s: "(3)", g: true, q: "あなたのお兄さんはどの国へ行ったことがありますか。<br><span class='en'>（　　　　）to?</span>",
      order: ["your brother", "has", "what country", "been"], a: [2, 1, 0, 3], tail: "to?",
      kai: { done: "What country has your brother been to?", pt: "ふつうの文 Your brother has been to France. → France を what country にかえて文の最初へ → has を主語の前に。", miss: "× What country your brother has been to?（has を主語の前に出す）" },
      more: ST([
        "ふつうの文から作る。" + B([["Your brother", "お兄さんは", 1], ["has been to", "行ったことがある", 2], ["France", "フランスに", 4]]),
        "France を <b>what country</b> にかえて先頭へ。" + AR("") + B([["What country", "どの国", 4], ["has", "", 2], ["your brother", "お兄さんは", 1], ["been to?", "行ったことがある", 2]]),
        F("have been to ～", "～へ行ったことがある") + "　to は最後に残る！"
      ]) },
    { s: "(4)", g: true, q: "彼女はミーという名の猫を飼っている。<br><span class='en'>She has（　　　　）Mie.</span>",
      order: ["called", "a cat", "is", "which"], a: [1, 3, 2, 0],
      kai: { done: "She has a cat which is called Mie.", pt: "骨組み She has a cat. → which で「その猫は～と呼ばれている」をつなぐ。", miss: "which のすぐあとに動詞（is called）が続く。" },
      more: ST([
        "2つの文を合体させる。" + B([["She has a cat.", "猫を飼っている", 1]]) + B([["The cat", "その猫は", 3], ["is called Mie.", "ミーと呼ばれている", 2]]),
        "The cat を <b>which</b> にかえてつなぐ！" + B([["She has a cat", "猫を飼っている", 1], ["which", "（その猫は）", 4], ["is called", "呼ばれている", 2], ["Mie", "ミーと", 0]]),
        F("be called ～", "～と呼ばれている")
      ]) }
  ]
};

/* ===== 暗記チェッカー（この年度に出た文法・熟語・連語・単語） ===== */
function w(en, kana, ja, ex) { return { c: "単語", en: en, kana: kana, ja: ja, ex: ex || "" }; }
function j(en, kana, ja, ex, tip) { return { c: "熟語", en: en, kana: kana, ja: ja, ex: ex || "", tip: tip || "" }; }
function g(q, ch, a, tip, ex) { return { c: "文法", q: q, ch: ch, a: a, tip: tip, ex: ex || "", short: q.replace(/<[^>]+>/g, "").slice(0, 16) + "…" }; }
var vocab = [
  // 単語
  w("forest", "フォレスト", "森", "The park is in a deep forest."), w("bathe", "ベイズ", "入浴する", "Monkeys bathe in the hot springs."),
  w("surround", "サラウンド", "囲む", "The park is not surrounded by a fence."), w("observe", "オブザーヴ", "観察する", "We can observe monkeys."),
  w("habitat", "ハビタット", "生息地・すみか", "their natural habitat"), w("suggest", "サジェスト", "提案する", "Emma suggested a plan."),
  w("entrance", "エントランス", "入り口", "at the entrance of the park"), w("scare", "スケア", "こわがらせる", "Do not scare the monkeys."),
  w("permit", "パーミット", "許可する", "Photography is permitted."), w("admission", "アドミッション", "入場", "general admission"),
  w("celebrate", "セレブレイト", "祝う", "celebrate the 60th anniversary"), w("anniversary", "アニヴァーサリィ", "～周年記念", "the 60th anniversary"),
  w("protect", "プロテクト", "守る", "protect wild animals"), w("precious", "プレシャス", "大切な", "a precious part of nature"),
  w("various", "ヴェアリアス", "様々な", "various clubs"), w("skill", "スキル", "技術", "learn skills"),
  w("deadline", "デッドライン", "しめ切り", "the application deadline"), w("confirm", "コンファーム", "確認する", "Teachers confirm it."),
  w("perform", "パフォーム", "実演する・演じる", "perform at the festival"), w("experiment", "イクスペリメント", "実験", "science experiments"),
  w("university", "ユーニヴァースィティ", "大学", "visit a university"), w("instrument", "インストゥルメント", "楽器", "play instruments"),
  w("huge", "ヒュージ", "巨大な", "The cakes look huge."), w("cousin", "カズン", "いとこ", "My cousin went there."),
  w("amazing", "アメイズィング", "すばらしい", "It was amazing!"), w("favorite", "フェイヴァリット", "いちばん好きなもの", "That's my favorite."),
  w("crowded", "クラウディッド", "混んでいる", "It's not crowded."), w("invite", "インヴァイト", "誘う・招待する", "Should we invite Yuna?"),
  w("definitely", "デフィニットリィ", "もちろん・絶対に", "Definitely!"), w("prefer", "プリファー", "～のほうを好む", "I prefer tea."),
  w("rubber", "ラバァ", "ゴム", "a piece of rubber"), w("furniture", "ファーニチャア", "家具", "a piece of furniture"),
  w("eraser", "イレイサァ", "消しゴム", ""), w("dictionary", "ディクショナリィ", "辞書", "I didn't have a dictionary."),
  // 熟語・連語
  j("be famous for ～", "フェイマス フォー", "～で有名だ", "The park is famous for its snow monkeys."),
  j("be located in ～", "ロケイティド イン", "～にある", "This park is located in a forest."),
  j("hear of ～", "ヒア オヴ", "～のことを聞く", "Emma had heard of the park."),
  j("as follows", "アズ ファロウズ", "次のように", "It showed as follows."),
  j("try out ～", "トライ アウト", "～をためしてみる", "try out the hot springs"),
  j("in a loud voice", "ラウド ヴォイス", "大きな声で", "They said in a loud voice."),
  j("focus on ～", "フォウカス オン", "～に重点をおく", "Others focus on culture."),
  j("hand in ～", "ハンド イン", "～を提出する", "hand in their form"),
  j("at least", "アット リースト", "少なくとも", "choose at least one club"),
  j("be happy with ～", "ハッピィ ウィズ", "～に満足している", "students are happy with their clubs"),
  j("Same here.", "セイム ヒア", "私も（同じ）。", "Same here!"),
  j("check out ～", "チェック アウト", "～を見てみる", "check out the new shop"),
  j("half past ～", "ハーフ パスト", "～時半", "half past four ＝ 4:30"),
  j("ten to ～", "テン トゥ", "～時10分前", "ten to four ＝ 3:50"),
  j("not as ～ as …", "ノット アズ アズ", "…ほど～ではない", "It's not as crowded as the coffee shops."),
  j("be fond of ～", "フォンド オヴ", "～が好きだ", "I am fond of fishing."),
  j("a piece of ～", "ア ピース オヴ", "1つの～・1枚の～", "a piece of rubber"),
  j("between A and B", "ビトウィーン", "AとBの間に", "between yourself and the monkeys"),
  j("one of the ～s", "ワン オヴ ザ", "～の中の1つ", "one of the highest mountains"),
  j("have been to ～", "ハヴ ビーン トゥ", "～へ行ったことがある", "Have you been to Kyoto?"),
  // 文法
  g("Kyoto is famous <span class='blank'>（　）</span> its old temples.", ["in", "for", "by", "at"], 1, "be famous for ～ ＝ ～で有名だ", "Kyoto is famous for its old temples."),
  g("This book helped me <span class='blank'>（　）</span> English.", ["learn", "learns", "learned", "learning"], 0, "help ＋ 人 ＋ 動詞の原形 ＝ 人が～するのを手伝う", "This book helped me learn English."),
  g("We <span class='blank'>（　）</span> get up early next Sunday.", ["will must", "will have to", "will has to", "musts"], 1, "will のあとは原形。will must は×", "We will have to get up early next Sunday."),
  g("Who <span class='blank'>（　）</span> this cake?", ["make", "made", "making", "to make"], 1, "Who が主語 → ふつうの文と同じ語順（過去形 made）", "Who made this cake?"),
  g("I haven't finished my homework <span class='blank'>（　）</span>.", ["yet", "already", "just", "still"], 0, "否定文の最後の「まだ」は yet", "I haven't finished my homework yet."),
  g("She is a <span class='blank'>（　）</span> singer.（上手な歌手）", ["well", "good", "goodly", "better"], 1, "人の前に置く「上手な」は good。well は動作に", "She sings well. ＝ She is a good singer."),
  g("I was late <span class='blank'>（　）</span> the bus didn't come.", ["so", "because", "but", "and"], 1, "because のあとは理由", "I was late because the bus didn't come."),
  g("Look at the car <span class='blank'>（　）</span> in Japan.（日本で作られた車）", ["make", "made", "making", "makes"], 1, "名詞 ＋ 過去分詞 ＋ 語句 ＝ ～された…", "Look at the car made in Japan."),
  g("Tokyo is one of the <span class='blank'>（　）</span> cities in the world.", ["big", "bigger", "biggest", "most big"], 2, "one of the ＋ 最上級 ＋ 複数名詞", "Tokyo is one of the biggest cities in the world."),
  g("I have a dog <span class='blank'>（　）</span> is called Pochi.", ["who", "which", "what", "where"], 1, "もの・動物の説明をつなぐのは which", "I have a dog which is called Pochi."),
  g("<span class='blank'>（　）</span> country have you been to?", ["What", "Who", "When", "How"], 0, "What country ＝ どの国", "What country have you been to?"),
  g("Can I use your pen? ― <span class='blank'>（　）</span>（いいよ）", ["Sure.", "No, I don't.", "Yes, I am.", "No, it isn't."], 0, "Can I ～? への OK の答えは Sure. / Yes, you can.", "Can I use your pen? ― Sure."),
  g("The park has been famous <span class='blank'>（　）</span> it opened in 1964.", ["for", "since", "from", "at"], 1, "since ＋ 始まった時 ＝ ～から（ずっと）。現在完了といっしょに", "It has been famous since it opened in 1964."),
  g("This room is not as <span class='blank'>（　）</span> as that one.", ["big", "bigger", "biggest", "more big"], 0, "not as ＋ 原級（そのままの形）＋ as", "This room is not as big as that one.")
];

/* ===== スラッシュ訳（先生の指示：2026-12-16 解説に英文の和訳をすべて。英語にスラッシュ、下に日本語） ===== */
var SLASH = {
"thereisawonderfulplacecalledjigokudanisnowmonkeyparkinjapan": [
"There is a wonderful place / called Jigokudani Snow Monkey Park / in Japan.",
"すばらしい場所があります / 地獄谷スノーモンキーパークと呼ばれる / 日本に。"
],
"thisparkislocatedinadeepbeautifulforest": [
"This park is located / in a deep beautiful forest.",
"このパークはあります / 深く美しい森の中に。"
],
"sinceitopenedin1964theparkhasbeenfamousitssnowmonkeys": [
"Since it opened in 1964, / the park has been famous / ( ① ) its snow monkeys.",
"1964年に開園してから、 / パークはずっと有名です / スノーモンキー（で）。"
],
"thesemonkeysarespecialbecausetheyaretheonlymonkeysintheworldthatliveinthesnowandbatheinthehotsprings": [
"<u>These monkeys are special</u> / because they are the only monkeys in the world / that live in the snow / and bathe in the hot springs.",
"これらの猿は特別です / なぜなら世界で唯一の猿だからです / 雪の中に住み / 温泉に入る。"
],
"theparkisnotsurroundedbythefencelikeazoosowecanobservemonkeysintheirnaturalhabitat": [
"The park is not surrounded / by the fence like a zoo, / so we can observe monkeys / in their natural habitat.",
"パークは囲まれていません / 動物園のようなさくで / だから猿を観察できます / 自然の生息地で。"
],
"itisaverypeacefulandbeautifulsight": [
"It is a very peaceful / and beautiful sight.",
"それはとてもおだやかで / 美しい光景です。"
],
"onedayinthewinter2023afamilyfromenglandvisitedthepark": [
"One day in the winter 2023, / a family from England / visited the park.",
"2023年の冬のある日、 / イギリスから来た家族が / パークを訪れました。"
],
"emmasmithhadheardoftheparkandsuggestedtoherhusbandoliverthattheyvisittheplacewiththeirfiveyearoldsonliam": [
"Emma Smith had heard of the park / and suggested / to her husband Oliver / that they visit the place / with their five-year-old son Liam.",
"エマ・スミスはパークのことを聞いていて / 提案しました / 夫のオリバーに / その場所を訪れようと / 5歳の息子リアムといっしょに。"
],
"attheentranceoftheparktheysawmanyvisitorsfromabroadandtheinformationoftheparkwaswritteninenglish": [
"At the entrance of the park, / they saw many visitors from abroad / and the information of the park / was written in English.",
"パークの入り口で / 外国からの多くの客を見かけ / パークの案内は / 英語で書かれていました。"
],
"itshowedasfollows": [
"It showed as follows.",
"それには次のように書かれていました。"
],
"theysawwildmonkeysbathinginthehotspringsjustlikehumanbeings": [
"They saw wild monkeys / bathing in the hot springs / just like human beings.",
"一家は野生の猿を見ました / 温泉に入っている / まるで人間のように。"
],
"andtheyenjoyed": [
"And they enjoyed ( ② ).",
"そして彼らは（②）を楽しみました。"
],
"therewasanewbornbabymonkeyandhernamewassakura": [
"There was a new-born baby monkey, / and her name was Sakura.",
"生まれたばかりの赤ちゃん猿がいて、 / 名前はサクラでした。"
],
"liamsaidthebabymonkeyoverthereissocutecanigivehersomefood": [
"Liam said, / \"The baby monkey over there / is so cute! / Can I give her some food?\"",
"リアムは言いました / 「あそこの赤ちゃん猿は / とてもかわいい！ / 食べ物をあげてもいい？」"
],
"thenoliveranswered": [
"Then Oliver answered, / \"( ③ ).\"",
"するとオリバーは答えました / 「（③）」"
],
"afterspendingsometimewatchingthemonkeysthefamilydecidedtotryoutthehotspringsthemselves": [
"After spending some time / watching the monkeys, / the family decided / to try out the hot springs themselves.",
"しばらく時間を過ごしたあと / 猿を見て / 家族は決めました / 自分たちも温泉に入ってみることに。"
],
"theyvisitedanearbyjapanesespaandenjoyedthewarmwater": [
"They visited a nearby Japanese spa / and enjoyed the warm water.",
"一家は近くの日本の温泉に行き / 温かいお湯を楽しみました。"
],
"thenoliverfoundaposteronthewallandsaidnextyearjigokudanisnowmonkeyparkwillholdabigfestivaltocelebrateanniversary": [
"Then Oliver found a poster on the wall / and said, / \"Next year Jigokudani Snow Monkey Park / will hold a big festival / to celebrate ( ④ ) anniversary.\"",
"そしてオリバーはかべにポスターを見つけて / 言いました / 「来年、地獄谷スノーモンキーパークは / 大きなお祭りを開く / （④）周年を祝うために。」"
],
"ohniceletsvisittheparkagainemmaandliamsaidinaloudvoiceandsmiled": [
"\"Oh, nice! / Let's visit the park again!\", / Emma and Liam said in a loud voice / and smiled.",
"「わあ、いいね！ / またパークに来よう！」と / エマとリアムは大きな声で言って / ほほえみました。"
],
"theyhadawonderfultimeinjapanandalsolearnedabouttheimportanceofprotectingthewildanimalsandtheirhabitat": [
"They had a wonderful time in Japan / and also learned about the importance / of protecting the wild animals / and their habitat.",
"一家は日本ですばらしい時間を過ごし / 大切さも学びました / 野生動物を守ることの / そしてそのすみかを（守ることの）。"
],
"theyrealizedthatthesnowmonkeyswereapreciouspartofnatureandshouldbeprotectedforthefuturegenerationstoenjoy": [
"They realized / that the snow monkeys were a precious part of nature / and should be protected / for the future generations to enjoy.",
"彼らは気づきました / スノーモンキーは自然の大切な一部で / 守られるべきだと / 未来の世代が楽しめるように。"
],
"nextspringnewhighschoolstudentscanjoinschoolclubs": [
"Next spring, / new high school students / can join school clubs.",
"来年の春、 / 高校の新入生は / クラブに入ることができます。"
],
"attheschoolclubfairstudentscanmeetteachersandmembersvariousclubs": [
"At the School Club Fair, / students can meet / teachers and members ( ① ) various clubs.",
"クラブ紹介フェアで、 / 生徒は会えます / 様々なクラブ（①）先生や部員に。"
],
"someclubsareforsportslikefootballorbasketball": [
"Some clubs are for sports, / like football or basketball.",
"スポーツのクラブもあります / サッカーやバスケットボールのような。"
],
"othersfocusonculturesuchasteaceremonyorcalligraphy": [
"Others focus on culture, / such as tea ceremony or calligraphy.",
"文化に重点をおくクラブもあります / 茶道や書道のような。"
],
"therearealsoclubsforsciencemusicandenglishconversation": [
"There are also clubs / for science, music, / and English conversation.",
"クラブもあります / 科学、音楽、 / 英会話の。"
],
"joiningaclubstudentsmakenewfriendspracticeteamworkandlearnskills": [
"Joining a club ( ② ) students / make new friends, / practice teamwork, / and learn skills.",
"クラブに入ることは生徒が（②） / 新しい友達を作る / チームワークを練習する / 技術を学ぶ。"
],
"clubsusuallymeetafterschoolandsometimesonweekends": [
"Clubs usually meet after school / and sometimes on weekends.",
"クラブはふつう放課後に集まり / ときどき週末にも集まります。"
],
"heyshuntahaveyouheardaboutthenewcakeshopnearfukayastation": [
"Hey, Shunta, / have you heard about the new cake shop / near Fukaya Station?",
"ねえ、シュンタ、 / 新しいケーキ屋のことを聞いた？ / 深谷駅の近くの"
],
"yeahmegsmegacakesitjustopenedlastweekrightisawsomepicturesonline": [
"Yeah! / Meg's Mega Cakes. / It just opened last week, right? / I saw some pictures online.",
"うん！ / メグズ・メガ・ケイクスだね。 / 先週開店したばかりだよね？ / ネットで写真を見たよ。"
],
"sameherethecakeslookhugeandreallycolorful": [
"Same here! / The cakes look huge / and really colorful.",
"私も！ / ケーキがすごく大きく見えて / 本当に色あざやか。"
],
"iknowmycousinwentthereandsaidthestrawberryshortcakewasamazing": [
"I know! / My cousin went there / and said the strawberry shortcake / was amazing.",
"そうなんだ！ / いとこがそこに行って / いちごのショートケーキが / すばらしかったって。"
],
"thatsmyfavoriteweshouldgoandtryitafterschool": [
"That's my favorite. / We should go and try it / after school.",
"それ、私の大好物。 / 行って食べてみようよ / 放課後に。"
],
"goodideaitsalsoclosetothestationsoitseasytogetthere": [
"Good idea. / It's also close to the station, / so it's easy to get there.",
"いい考えだね。 / 駅にも近いし、 / 行きやすいね。"
],
"trueanditsnotascrowdedasthecoffeeshopsnearthemall": [
"True. / And it's not as crowded / as the coffee shops near the mall.",
"そうだね。 / それに混んでいない / モールの近くのコーヒー店ほど。"
],
"rightpluswecanrelaxandtalkbeforestudyingfortheentranceexam": [
"Right. / Plus, we can relax and talk / before studying for the entrance exam.",
"そうだね。 / それに、くつろいで話せる / 入試の勉強をする前に。"
],
"exactlyshouldweinviteyunatooshelovessweets": [
"Exactly. / Should we invite Yuna, too? / She loves sweets.",
"その通り。 / ユナも誘う？ / 甘いものが大好きだから。"
],
"definitelyletsaskhertocomewithus": [
"Definitely. / Let's ask her / to come with us.",
"もちろん。 / たのもう / いっしょに来てって。"
],
"okaywhattimeshouldwemeet": [
"Okay, / what time should we meet?",
"わかった。 / 何時に会う？"
],
"howabout430pmatfukayastation": [
"How about 4:30 p.m. / at Fukaya Station?",
"午後4時30分はどう？ / 深谷駅で。"
],
"soundsgoodillbringmyphonesowecantakepictures": [
"Sounds good. / I'll bring my phone / so we can take pictures.",
"いいね。 / スマホを持っていく / 写真がとれるように。"
],
"greatillsavesomemoneyforabigsliceofcake": [
"Great! / I'll save some money / for a big slice of cake.",
"いいね！ / お金をとっておくよ / 大きな1切れのケーキのために。"
],
"perfectitsgoingtobefuntocheckoutthenewshop": [
"Perfect. / It's going to be fun / to check out the new shop!",
"完ぺき。 / 楽しくなりそう / 新しいお店を見てみるのが！"
],
"1keepasmuchdistanceaspossiblebetweenyourselfandthemonkeysanddonottouchorscarethemyoucantenterthespaarea": [
"1. Keep as much distance as possible / between yourself and the monkeys, / and do not touch or scare them. / You can't enter the spa area.",
"1. できるだけ距離をとりなさい / あなた自身と猿の間に / そして猿にさわったりこわがらせたりしてはいけない。 / 温泉エリアには入れません。"
],
"2donotbringdogscatsorotherpetsinsidetheparkwithyou": [
"2. Do not bring dogs, cats, or other pets / inside the park / with you.",
"2. 犬・猫・ほかのペットを連れてきてはいけない / パークの中に / あなたといっしょに。"
],
"3donotshoworgiveanyfoodtothemonkeys": [
"3. Do not show or give any food / to the monkeys.",
"3. 食べ物を見せたりあげたりしてはいけない / 猿に。"
],
"4photographycameraandvideoispermittedbutdonotbringyourcameraormobilephonetooclosetothemonkeys": [
"4. Photography (camera and video) / is permitted, / but do not bring your camera or mobile phone / too close to the monkeys.",
"4. 撮影（カメラとビデオ）は / 許可されている、 / しかしカメラやスマホを持っていってはいけない / 猿に近すぎる所まで。"
],
"adultsage18andoldergeneral800yengroup680yen": [
"Adults (age 18 and older): / General 800 yen, / Group 680 yen",
"大人（18歳以上）： / 一般 800円、 / 団体（20名以上）680円"
],
"childrenage6andoldergeneral400yengroup340yen": [
"Children (age 6 and older): / General 400 yen, / Group 340 yen",
"子ども（6歳以上）： / 一般 400円、 / 団体 340円"
],
"april102026clubfairdaystudentsvisitallclubsandaskquestions": [
"April 10, 2026: / Club Fair Day – / students visit all clubs / and ask questions.",
"2026年4月10日： / クラブ紹介フェアの日 ― / 生徒は全部のクラブを訪れ / 質問する。"
],
"april172026applicationdeadlinestudentsmustchooseatleastoneclubandhandintheirformtotheirhomeroomteacher": [
"April 17, 2026: / Application Deadline – / students must choose at least one club / and hand in their form / to their home-room teacher.",
"2026年4月17日： / 申し込みのしめ切り ― / 生徒は少なくとも1つのクラブを選ばなければならない / そして申込書を提出する / 学級担任に。"
],
"april172026firstclubmeetingstudentsmeetothermembersandstartactivities": [
"April 17, 2026: / First Club Meeting – / students meet other members / and start activities.",
"2026年4月17日： / 最初のクラブの集まり ― / 生徒はほかの部員に会い / 活動を始める。"
],
"june152026midyearcheckteachersconfirmthatstudentsarehappywiththeirclubs": [
"June 15, 2026: / Mid-Year Check – / teachers confirm / that students are happy with their clubs.",
"2026年6月15日： / 中間チェック ― / 先生は確かめる / 生徒が自分のクラブに満足していることを。"
],
"september202026culturalfestivalmanyclubsperformorshowtheiractivities": [
"September 20, 2026: / Cultural Festival – / many clubs perform / or show their activities.",
"2026年9月20日： / 文化祭 ― / 多くのクラブが実演する / または活動を発表する。"
],
"footballclubtrainingandpracticematchesbigcitytournamentinthesummer": [
"Football Club: / Training and practice matches, / Big city tournament in the summer",
"サッカー部： / トレーニングと練習試合、 / 夏の大きな市の大会"
],
"scienceclubexperimentssciencefairprojectschancetovisitauniversity": [
"Science Club: / Experiments, science fair projects, / Chance to visit a university",
"科学部： / 実験、科学フェアの研究、 / 大学を訪れる機会"
],
"teaceremonylearntraditionaljapanesecultureperformattheschoolculturalfestival": [
"Tea Ceremony: / Learn traditional Japanese culture, / Perform at the school cultural festival",
"茶道部： / 日本の伝統文化を学ぶ、 / 学校の文化祭で実演する"
],
"musicclubplayinstrumentssinginabandorchoirendofyearconcert": [
"Music Club: / Play instruments, / sing in a band or choir, / End-of-year concert",
"音楽部： / 楽器を演奏する、 / バンドや合唱で歌う、 / 年末のコンサート"
],
"englishclubpracticespeakingandgamesinenglishchatwithforeignguests": [
"English Club: / Practice speaking and games in English, / Chat with foreign guests",
"英会話部： / 英語で話す練習とゲーム、 / 外国からの客とおしゃべり"
]
};
var TR = {
"1-1": [
[
"… the park has been famous / ( ① ) its snow monkeys.",
"…パークはずっと有名です / スノーモンキー（で）。",
"問題"
],
[
"at / by / for / in",
"～で（場所・時刻） / ～によって / ～で（famous for） / ～の中で",
"選択肢"
]
],
"1-2": [
[
"These monkeys / are special",
"これらの猿は / 特別です",
"下線部"
]
],
"1-3": [
[
"Emma / Liam / Oliver / Sakura",
"エマ（母） / リアム（5歳の息子） / オリバー（父） / サクラ（赤ちゃん猿）",
"選択肢"
]
],
"1-6": [
[
"And they enjoyed / ( ② ).",
"そして彼らは楽しみました / （②）を。",
"問題"
],
[
"the hot springs / with Snow Monkeys",
"温泉 / スノーモンキーといっしょの",
"ア"
],
[
"taking apples / from trees / with Snow Monkeys",
"りんごをとること / 木から / スノーモンキーといっしょに",
"イ"
],
[
"holding Snow Monkeys / in their arms",
"スノーモンキーをだくこと / 自分たちの腕の中に",
"ウ"
],
[
"taking pictures / of Snow Monkeys",
"写真をとること / スノーモンキーの",
"エ"
]
],
"1-7": [
[
"Can I give her / some food?",
"彼女にあげてもいい？ / 食べ物を",
"問題"
],
[
"Yes, / that's a good idea",
"うん、 / それはいい考えだね",
"ア"
],
[
"No, / you can't do that",
"だめ、 / それはできないよ",
"イ"
],
[
"Yes, / bananas and apples are better",
"うん、 / バナナとりんごのほうがいいよ",
"ウ"
],
[
"No, / I've already given her a lot",
"いや、 / もう彼女にたくさんあげたよ",
"エ"
]
],
"1-8": [
[
"Next year … will hold a big festival / to celebrate ( ④ ) anniversary.",
"来年…大きなお祭りを開く / （④）周年を祝うために。",
"問題"
],
[
"60th / 70th / 80th / 90th",
"60周年 / 70周年 / 80周年 / 90周年",
"選択肢"
]
],
"2-1": [
[
"… students can meet / teachers and members / ( ① ) various clubs.",
"…生徒は会える / 先生や部員に / 様々なクラブ（①）。",
"問題"
],
[
"from / to / by / on",
"～から（来た） / ～へ / ～によって / ～の上に",
"選択肢"
]
],
"2-2": [
[
"Joining a club / ( ② ) students / make new friends, / practice teamwork, / and learn skills.",
"クラブに入ることは / 生徒が（②） / 新しい友達を作る / チームワークを練習する / そして技術を学ぶ。",
"問題"
],
[
"lets / helps / makes / teaches",
"～させてあげる / ～するのを手伝う / （むりに）～させる / 教える",
"選択肢"
]
],
"2-7": [
[
"Which club / performs / at the school cultural festival?",
"どのクラブが / 実演しますか / 学校の文化祭で？",
"問題"
],
[
"Football Club. / Tea Ceremony Club. / Music Club. / English Club.",
"サッカー部 / 茶道部 / 音楽部 / 英会話部",
"選択肢"
]
],
"3-1": [
[
"What are Fumi and Shunta / planning to do?",
"フミとシュンタは何を / する予定ですか？",
"問題"
],
[
"They are planning / to go shopping / at the mall.",
"彼らは予定している / 買い物に行くことを / モールで。",
"ア"
],
[
"They are planning / to visit the new cake shop.",
"彼らは予定している / 新しいケーキ屋を訪れることを。",
"イ"
],
[
"They are planning / to go to the coffee shop / near the mall.",
"彼らは予定している / コーヒー店に行くことを / モールの近くの。",
"ウ"
],
[
"They are planning / to study at the library / near the mall.",
"彼らは予定している / 図書館で勉強することを / モールの近くの。",
"エ"
]
],
"3-2": [
[
"Why do they prefer / Meg's Mega Cakes?",
"なぜ彼らは好むのですか / メグズ・メガ・ケイクスのほうを？",
"問題"
],
[
"Because it is cheaper / than the mall / and popular among students.",
"なぜならより安い / モールより / そして生徒の間で人気だから。",
"ア"
],
[
"Because it has coffee and tea only, / and they can relax and talk.",
"なぜならコーヒーと紅茶しかなく、 / くつろいで話せるから。",
"イ"
],
[
"Because it is bigger / than the station / and opened last week.",
"なぜならより大きい / 駅より / そして先週開店したから。",
"ウ"
],
[
"Because it is close / to Fukaya Station / and not too crowded.",
"なぜなら近い / 深谷駅に / そして混みすぎていないから。",
"エ"
]
],
"3-3": [
[
"Who else / do they want to invite?",
"ほかにだれを / 彼らは誘いたいですか？",
"問題"
],
[
"They want to invite / Fumi.",
"彼らは誘いたい / フミを。",
"ア"
],
[
"They want to invite / Megu.",
"彼らは誘いたい / メグを。",
"イ"
],
[
"They want to invite / Shunta's cousin.",
"彼らは誘いたい / シュンタのいとこを。",
"ウ"
],
[
"They want to invite / Yuna.",
"彼らは誘いたい / ユナを。",
"エ"
]
],
"3-4": [
[
"What time / will they meet / at Fukaya Station?",
"何時に / 彼らは会いますか / 深谷駅で？",
"問題"
],
[
"They will meet / at ten to four.",
"彼らは会う / 4時10分前（3時50分）に。",
"ア"
],
[
"They will meet / at around five.",
"彼らは会う / 5時ごろに。",
"イ"
],
[
"They will meet / at half past four.",
"彼らは会う / 4時30分に。",
"ウ"
],
[
"They will meet / at four thirteen.",
"彼らは会う / 4時13分に。",
"エ"
]
],
"4-1": [
[
"A small piece of rubber / that you use / to clean pencil or pen marks / from paper.",
"小さなゴム / あなたが使う / 鉛筆やペンのあとを消すために / 紙から。",
"問題"
],
[
"ruler / marker / brush / eraser",
"定規 / マーカー / ブラシ・筆 / 消しゴム",
"選択肢"
]
],
"4-2": [
[
"A bird / that can't fly / and lives in New Zealand. / It is also a name / of a fruit.",
"鳥 / 飛べない / そしてニュージーランドに住んでいる。 / それはまた名前でもある / 果物の。",
"問題"
],
[
"penguin / kiwi / duck / swallow",
"ペンギン / キウイ / アヒル・カモ / ツバメ",
"選択肢"
]
],
"4-3": [
[
"Two pieces of bread / with cheese, ham, cooked egg etc. / between them.",
"2枚のパン / チーズ・ハム・調理した卵などがある / それらの間に。",
"問題"
],
[
"sandwich / pancake / pizza / donut",
"サンドイッチ / パンケーキ / ピザ / ドーナツ",
"選択肢"
]
],
"4-4": [
[
"A piece of furniture / for one person to sit on, / which has a back, a seat, / and four legs.",
"1つの家具 / 1人がすわるための / それには背もたれ・座面がある / そして4本の脚が。",
"問題"
],
[
"desk / horse / baby / chair",
"机 / 馬 / 赤ちゃん / いす",
"選択肢"
]
],
"5-1": [
[
"They play baseball / well.",
"彼らは野球をする / 上手に。",
"上"
],
[
"They are / good baseball players.",
"彼らは～です / 上手な野球選手。",
"下"
],
[
"well / good / better / best",
"上手に / 上手な / より上手な / 最も上手な",
"選択肢"
]
],
"5-2": [
[
"I like to fish / in the sea.",
"私は釣りをするのが好きだ / 海で。",
"上"
],
[
"I am fond of / fishing / in the sea.",
"私は～が好きだ / 釣りをすること / 海で。",
"下"
],
[
"fun / found / fond / famous",
"楽しみ / 見つけた（find の過去形） / （be fond of で）好きだ / 有名な",
"選択肢"
]
],
"5-3": [
[
"I didn't have a dictionary, / so / I didn't understand this word.",
"私は辞書を持っていなかった、 / だから / この単語がわからなかった。",
"上"
],
[
"I didn't understand this word / because / I didn't have a dictionary.",
"私はこの単語がわからなかった / なぜなら / 辞書を持っていなかったから。",
"下"
],
[
"so / because / but / if",
"だから / なぜなら / しかし / もし～なら",
"選択肢"
]
],
"6-1": [
[
"You / will have to help / your father / tomorrow.",
"あなたは / 手伝わなければならないだろう / お父さんを / 明日。",
"答えの文"
]
],
"6-2": [
[
"Who / goes / to school / with you / every day?",
"だれが / 行きますか / 学校へ / あなたといっしょに / 毎日？",
"答えの文"
]
],
"6-3": [
[
"We / haven't done / our work / yet.",
"私たちは / 終えていない / 私たちの仕事（宿題）を / まだ。",
"答えの文"
],
[
"still / already / yet / just",
"まだ（今も） / もう・すでに / （否定文で）まだ / ちょうど",
"選択肢"
]
],
"7-1": [
[
"This is the window / broken / yesterday.",
"これは窓です / 壊された / 昨日。",
"答えの文"
]
],
"7-2": [
[
"This is one / of the highest mountains / in Japan.",
"これは1つです / 最も高い山の中の / 日本で。",
"答えの文"
]
],
"7-3": [
[
"What country / has your brother / been to?",
"どの国に / あなたのお兄さんは / 行ったことがありますか？",
"答えの文"
]
],
"7-4": [
[
"She has a cat / which / is called / Mie.",
"彼女は猫を飼っている / （その猫は） / 呼ばれている / ミーと。",
"答えの文"
]
]
};
function slKey(t) { return String(t).replace(/<[^>]+>/g, "").toLowerCase().replace(/[^a-z0-9]/g, ""); }
[d1, d2, d3, d4, d5, d6, d7].forEach(function (d) {
  if (d.passage) d.passage.lines.forEach(function (l) {
    if (!l.en) return;
    var m = SLASH[slKey(l.en)];
    if (m) { l.en = m[0].replace("These monkeys / are special", "These monkeys are special"); l.ja = m[1]; }
    else if (window.console) console.warn("スラッシュ訳なし", l.en);
  });
  d.qs.forEach(function (q, i) { q.tr = TR[d.n + "-" + (i + 1)] || []; });
});

window.APP = {
  id: "tokyoseitoku-2026-eigo",
  title: "東京成徳深谷 2026年度 英語",
  short: "東京成徳 2026 英語",
  daimon: [d1, d2, d3, d4, d5, d6, d7],
  vocab: vocab
};
})();
