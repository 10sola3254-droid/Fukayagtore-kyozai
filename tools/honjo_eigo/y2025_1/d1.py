# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "（A）〜（D）に入る語の組み合わせ", "（　）の<b>前後</b>の語"),
    (2, "(1) に入るもの", "1週間とまりに行く前の気持ち"),
    (3, "3か所の〔　〕に共通して入る1語", "3つの文すべてに合う語"),
    (4, "下線部(2) How strange! と言ったわけ", "パンダは十二支にいない"),
    (5, "並べかえ（4番目）", "feel ＋ 形容詞 ／ while ～ing"),
    (6, "神戸の人口", "<b>10倍</b>・<b>約14万人</b>の2つの数字"),
    (7, "( 5 ) に入る語句", "電車に乗るために起きた時間"),
    (8, "下線部(6) 先生が思っていること", "the same mind ＝ 同じ考え"),
    (9, "本文と合うものを2つ", "選択肢を1つずつ本文とくらべる"),
])

W = words([
    ("take a trip", "<b>テ</b>イク ア ト<b>リ</b>ップ", "旅行をする"), ("let ＋ 人 ＋ 動詞", "<b>レ</b>ット", "人に～させてあげる"),
    ("alone", "ア<b>ロ</b>ウン", "ひとりで"), ("because of ～", "ビ<b>コ</b>ーズ オヴ", "～のために（理由）"),
    ("stay in contact", "<b>カ</b>ンタクト", "連絡を取り続ける"), ("invite", "イン<b>ヴァ</b>イト", "招待する"),
    ("promise", "プ<b>ラ</b>ミス", "約束する"), ("population", "パピュ<b>レ</b>イション", "人口"),
    ("ten times as large as ～", "<b>タ</b>イムズ", "～の10倍の大きさ"), ("expressway", "イクスプ<b>レ</b>スウェイ", "高速道路"),
    ("statue", "ス<b>タ</b>チュー", "像"), ("zodiac", "<b>ゾ</b>ウディアック", "十二支"),
    ("closely", "ク<b>ロ</b>ウスリィ", "注意深く・よく"), ("realize", "<b>リ</b>ーアライズ", "気づく"),
    ("boar", "<b>ボ</b>ー", "いのしし"), ("instead", "インス<b>テ</b>ッド", "その代わりに"),
    ("be disappointed", "ディサ<b>ポ</b>インティド", "がっかりする"), ("refreshing", "リフ<b>レ</b>ッシング", "さわやかな"),
    ("be afraid of ～", "アフ<b>レ</b>イド", "～がこわい"), ("nervous", "<b>ナ</b>ーヴァス", "緊張して・不安な"),
    ("whole", "<b>ホ</b>ウル", "全体の"), ("messy", "<b>メ</b>スィ", "ぐちゃぐちゃの"),
    ("although ～", "オール<b>ゾ</b>ウ", "～だけれども"), ("miss", "<b>ミ</b>ス", "～がなくてさびしく思う"),
    ("foreign language", "<b>フォ</b>ーリン <b>ラ</b>ングウィッヂ", "外国語"), ("luckily", "<b>ラ</b>キリィ", "運よく"),
])

P = passage("本文（17歳の夏、神戸への旅）",
 para("第1段落：神戸の友だちサキに会いに行く") +
 sl("When I was 17 years old, / I took a trip to Kobe.", "私が17歳のとき、 / 神戸へ旅行をした。") +
 sl("It was the summer holiday / of my second year in high school.", "それは夏休みだった / 高校2年生の。") +
 sl("[[1:My parents let me travel alone / to visit Saki, / an old friend ( A ) junior high school.]]", "両親は私をひとりで旅行させてくれた / サキをたずねるために、 / 中学校（A）古い友だちの。") +
 sl("[[9:When we were 15, / she left our hometown / because of her dad's job.]]", "私たちが15歳のとき、 / 彼女は私たちの町を出た / お父さんの仕事のために。") +
 sl("However, / we stayed in contact.", "しかし、 / 私たちは連絡を取り続けた。") +
 sl("[[2:Saki's family invited me / to stay for one week / during the summer, / and I was 【 (1) 】.]]", "サキの家族は私を招待してくれた / 1週間とまるように / 夏の間に、 / そして私は【 (1) 】していた。") +
 sl("My mother was worried / about me taking the shinkansen, / but Saki promised / to meet me at the station.", "母は心配していた / 私が新幹線に乗ることを、 / でもサキは約束してくれた / 駅で私をむかえると。") +
 sl("[[3:On the train, / I read a guide book / about the 〔　　〕 ten things to do in Kobe.]]", "電車の中で、 / 私はガイドブックを読んだ / 神戸でするべきこと〔　　〕10について。") +
 para("第2段落：神戸に着く") +
 sl("[[6:Kobe is a big city / with a population / about ten times as large as my hometown.]]", "神戸は大きな都市だ / 人口をもつ / 私の町の約10倍の。") +
 sl("When I got off the train, / on one side / I could see the blue water of Osaka Bay, / and on the other side / were green mountains.", "電車をおりると、 / 片側には / 大阪湾の青い海が見え、 / もう片側には / 緑の山があった。") +
 sl("[[1:Some tall grey buildings and a busy expressway / were ( B ) the two views.]]", "灰色の高いビルと車の多い高速道路が / その2つの景色（B）あった。") +
 sl("Saki was excited / to show me the city.", "サキはわくわくしていた / 私に町を案内することに。") +
 para("第3段落：中華街の十二支の像") +
 sl("On the second day of my trip, / Saki took me to Chinatown.", "旅行の2日目に、 / サキは私を中華街へ連れて行ってくれた。") +
 sl("[[9:We ate Chinese pork buns / and drank tapioca tea there.]]", "私たちはぶたまんを食べ、 / そこでタピオカティーを飲んだ。") +
 sl("It was a small area, / and I saw some interesting statues / in the center of Chinatown.", "そこは小さな場所で、 / 私はおもしろい像を見た / 中華街のまん中で。") +
 sl("There was a rabbit, a tiger, a dragon, / and many other animals.", "うさぎ、とら、たつ（竜）、 / そしてほかにもたくさんの動物がいた。") +
 sl("\"I know what they are,\" / I said happily, / \"They are the zodiac animals!\"", "「何だかわかるよ」と / 私はうれしそうに言った、 / 「十二支の動物だ！」") +
 sl("Saki smiled and said, / \"You're right, / but one is different. / Can you find it?\"", "サキはほほえんで言った、 / 「そのとおり、 / でも1つだけちがうの。 / 見つけられる？」") +
 sl("I looked at the animals. / I counted twelve statues, / and there are twelve zodiac animals. / They looked normal to me.", "私は動物たちを見た。 / 像を数えると12あり、 / 十二支の動物も12だ。 / 私にはふつうに見えた。") +
 sl("\"Look closely,\" / said Saki.", "「よく見て」と / サキは言った。") +
 sl("It took me a few minutes, / but then I realized / that one of them was a panda.", "数分かかった、 / でもそのとき私は気づいた / その中の1つがパンダだと。") +
 sl("[[4:There is no panda in the zodiac, / so I was surprised.]]", "十二支にパンダはいない、 / だから私はおどろいた。") +
 sl("[[4:I said, / \"There's a panda, / but no boar. / <u>(2)How strange!</u>\"]]", "私は言った、 / 「パンダがいて、 / いのししがいない。 / <u>(2)なんて変なの！</u>」") +
 sl("Saki agreed. / She told me the story / of the 'zodiac panda'.", "サキもうなずいた。 / 彼女は私に話をしてくれた / 「十二支のパンダ」の。") +
 para("第4段落：パンダの像ができたわけ") +
 sl("Many years ago, / some local shop owners decided / to build statues of the zodiac animals.", "何年も前、 / 地元の店の主人たちは決めた / 十二支の動物の像を建てることを。") +
 sl("[[9:They asked a company in China / to make them.]]", "彼らは中国の会社にたのんだ / それらを作ってくれるように。") +
 sl("However, / the Chinese zodiac is different to Japan's. / There is no boar, / but instead they have a pig.", "しかし、 / 中国の十二支は日本のものとちがう。 / いのししはいなくて、 / 代わりにぶたがいる。") +
 sl("In fact, / there are no wild boars in China. / Therefore, / the Chinese workers didn't know / what a boar looked like.", "じつは、 / 中国には野生のいのししがいない。 / そのため、 / 中国の職人は知らなかった / いのししがどんな姿かを。") +
 sl("This was before the internet, / so they couldn't find a boar picture. / They made a panda instead.", "インターネットができる前のことで、 / いのししの写真を見つけられなかった。 / 彼らは代わりにパンダを作った。") +
 sl("[[1:The shop owners were disappointed / at ( C ),]] / [[9:but now / it is popular with many people.]]", "店の主人たちはがっかりした / （C）は、 / でも今では / 多くの人に人気がある。") +
 para("第5段落：ポートタワーにのぼる") +
 sl("After eating lunch, / we walked down to the sea.", "昼ごはんを食べたあと、 / 私たちは海まで歩いた。") +
 sl("It was a windy day, / but it was refreshing, / and there were many birds / flying in the sky.", "風の強い日だった、 / でもさわやかで、 / たくさんの鳥がいた / 空を飛んでいる。") +
 sl("\"Do you want to go up the Port Tower?\" / asked Saki.", "「ポートタワーにのぼりたい？」と / サキがたずねた。") +
 sl("[[9:I'm afraid of high places,]] / but it looked very interesting / so I agreed to try it.", "私は高い所がこわい、 / でもとてもおもしろそうだった / だからやってみることにした。") +
 sl("[[5:I <u>(3)( nervous ／ while ／ felt ／ the ／ elevator ／ riding )</u>, / but it didn't take long.]]", "私は <u>(3)（　並べかえ　）</u>、 / でも長くはかからなかった。") +
 sl("\"What a beautiful view!\" / I said. / \"Do you want to see a better view?\" / asked Saki.", "「なんてきれいなながめ！」と / 私は言った。 / 「もっといいながめを見たい？」と / サキがたずねた。") +
 sl("[[3:We were on the 〔　　〕 floor,]] / but Saki showed me / that we could go outside.", "私たちは〔　　〕階にいた、 / でもサキは教えてくれた / 外に出られることを。") +
 sl("It was so high, / but there were glass walls / so it was safe. / We could see the whole city.", "とても高かった、 / でもガラスのかべがあった / だから安全だった。 / 町全体が見えた。") +
 sl("[[6:It was interesting / to think about <u>(4)so many people</u> / living there.]]", "おもしろかった / <u>(4)とてもたくさんの人</u>について考えるのは / そこに住んでいる。") +
 sl("We took a lot of selfies. / The wind made my hair messy, / but it was so fun. / I was smiling in all the photos.", "私たちは自分たちの写真をたくさんとった。 / 風で髪がぐちゃぐちゃになった、 / でもとても楽しかった。 / どの写真でも私は笑っていた。") +
 para("第6段落：深谷に帰る・進路を決める") +
 sl("[[7:On the last day of my trip, / I woke up ( 5 ) / to catch the train back to Fukaya.]]", "旅行の最後の日、 / 私は（ 5 ）起きた / 深谷へ帰る電車に乗るために。") +
 sl("[[6:Although it is a small city / with a population of about 140,000 people, / I love it.]]", "そこは小さな市だけれど / 人口約14万人の、 / 私は大好きだ。") +
 sl("[[1:Saki also said / she ( D ) living in Fukaya.]]", "サキも言った / 深谷に住んでいたことを（D）と。") +
 sl("[[8:However, / I couldn't stop thinking / about what a wonderful place Kobe was.]]", "しかし、 / 私は考えずにはいられなかった / 神戸はなんてすばらしい場所だったかを。") +
 sl("[[8:When I talked to my teacher / about my trip, / <u>(6)she was of the same mind</u>.]]", "先生に話したとき / 旅行のことを、 / <u>(6)先生も同じ考えだった</u>。") +
 sl("Then, / she told me / about Kobe University of Foreign Studies. / It seemed perfect.", "それから、 / 先生は私に教えてくれた / 神戸の外国語大学について。 / そこはぴったりに思えた。") +
 sl("I wanted to study foreign languages / at university.", "私は外国語を勉強したかった / 大学で。") +
 sl("[[3:Luckily, / my parents also thought / it was a good idea, / and it became my 〔　　〕 university choice.]]", "運よく、 / 両親も思ってくれた / それはいい考えだと、 / そしてそこが私の〔　　〕志望の大学になった。"))

q1 = qcard(1, "問1", "", "（A）〜（D）の語の組み合わせ",
 prob("文中（A）〜（D）に入る語の組み合わせとして最も適切なものを1つ選びなさい。" +
      chl("ア　A. since　B. together　C. beginning　D. wanted", "イ　A. in　B. beside　C. once　D. finished", "ウ　A. from　B. side　C. once　D. couldn't", "エ　A. from　B. between　C. first　D. missed")) +
 askline("4つの（　）を1つずつ決める。<b>セットで使う語</b>（at first・between）から決めると早い。") +
 tbl(["（　）", "前後の語", "入る語", "わけ"], [
     [">（C）", "disappointed at（C）, but now ～", "<b>first</b>", "<b>at first</b> ＝「はじめは」。後ろの but now（でも今は）と組になる。エ だけ"],
     [">（B）", "were（B）the two views", "<b>between</b>", "海と山の2つの景色の<b>間に</b>ビルと道路がある。between ＝（2つ）の間に"],
     [">（A）", "an old friend（A）junior high school", "<b>from</b>", "a friend <b>from</b> ～ ＝「～<b>のときの</b>友だち」"],
     [">（D）", "she（D）living in Fukaya", "<b>missed</b>", "miss ～ing ＝「～していたころを<b>なつかしく思う</b>」"]]) +
 ans("エ　A. from　B. between　C. first　D. missed") +
 miss("since（～から）は「ずっと～している」の文で使う。beside は「～のとなりに」。2つの物の<b>間</b>は between。"))

q2 = qcard(2, "問2", "", "(1)：楽しみで待ちきれない気持ち",
 prob("文中【 (1) 】に入る最も適切なものを1つ選びなさい。" + ch("ア　counting down the days", "イ　waiting for the days", "ウ　looking down the days", "エ　jumping for the days")) +
 askline("サキの家に1週間とまりに行く<b>前</b>。「私」はどんな気持ちで何をしていた？") +
 chunks([("count", "数える", 1), ("down", "へらしていく", 2), ("the days", "日を", 3)]) +
 bub("<b>count down the days</b> ＝「あと何日」と<b>指おり数えて待つ</b>。とても楽しみにしている気持ちを表す決まった言い方。「カウントダウン」と同じ count down。") +
 ans("ア　counting down the days") +
 ox([("ア", "（その日まで）日を数えて待っていた", "○", "○", "楽しみな気持ちに合う"), ("イ", "その日々を待っていた", "×", "ない", "wait for the <b>day</b>（その日）なら言える。the days では合わない"),
     ("ウ", "日々を見下ろしていた", "×", "ない", "look down ＝ 見下ろす"), ("エ", "日々のためにとんでいた", "×", "ない", "")], head=("", "選択肢の意味", "", "理由")) +
 miss("イ は意味が近そうに見える。でも「あと5日、あと4日…」と<b>数える</b>楽しみな気持ちは count down。"))

q3 = qcard(3, "問3", "", "3か所に共通して入る1語",
 prob("文中3か所の〔　〕に共通して入る1語を書きなさい。ただし解答は小文字で書きなさい。") +
 askline("3つの文<b>すべて</b>に入れて意味が通る1語。<b>〔　〕floor</b>（建物の階）がいちばんのヒント。") +
 tbl(["本文", "top の意味", "訳"], [
     ["the 〔<b>top</b>〕 ten things to do in Kobe", "<b>上位の</b>（ベスト10）", "神戸でするべきことベスト10"],
     ["We were on the 〔<b>top</b>〕 floor", "<b>いちばん上の</b>", "私たちは最上階にいた。"],
     ["my 〔<b>top</b>〕 university choice", "<b>第1位の</b>", "私の第1志望の大学"]]) +
 steps(["タワーにのぼって「もっといいながめ」の話をしている → いちばん上の階 ＝ <b>top</b> floor。",
        "「〔　〕ten」→ 日本語でも「<b>トップ</b>10」と言う。",
        "「私の〔　〕の大学のえらび方」→ いちばん行きたい大学 ＝ <b>top</b> choice。"], cap="考え方") +
 ans("top") +
 miss("first だと the first floor（1階）になり、タワーの話に合わない。best は ten things の前に置けるが、floor には合わない。"))

q4 = qcard(4, "問4", "", "下線部(2) How strange! と言ったわけ",
 prob("文中下線部(2)について、次の英文の質問に対する答えとして最も適切なものを1つ選びなさい。<br>Why did the writer say, \"How strange!\"?" +
      chl("ア　Because there were only twelve zodiac animals in China.", "イ　Because she knew there was a panda in the Chinese zodiac.", "ウ　Because she knew the panda was not one of the zodiac animals.", "エ　Because she had never seen a panda at the zoo before.")) +
 askline("質問：筆者は<b>なぜ</b>「なんて変なの！」と言ったのか。") +
 link(4, [("the panda was not one of the zodiac animals", "パンダは十二支の動物ではない", "There is no panda in the zodiac", "十二支にパンダはいない", "＝", "選択肢の言葉", "本文の言葉")], cap="選択肢の言葉 と 本文の言葉 をつなぐ") +
 ans("ウ　Because she knew the panda was not one of the zodiac animals.") +
 ox([("ア", "中国には十二支の動物が12しかいなかったから", "×", "ない", "12という数はふつう"),
     ("イ", "中国の十二支にパンダがいると知っていたから", "×", "逆", "パンダは<b>いない</b>"),
     ("ウ", "パンダが十二支の動物ではないと知っていたから", "○", "○", "There is no panda in the zodiac, so I was surprised."),
     ("エ", "動物園でパンダを見たことがなかったから", "×", "ない", "動物園の話はない")]) +
 miss("How ＋ 形容詞! は「なんて～なんだ！」とおどろく言い方（感嘆文）。strange ＝ 変な・ふしぎな。"))

q5 = qcard(5, "問5", "", "並べかえ：feel ＋ 形容詞 ／ while ～ing",
 prob("文中下線部(3)の（　）内の語を並べかえて文意の通る英文を作り、4番目にくる語の記号を書きなさい。<br>I ( ア. nervous ／ イ. while ／ ウ. felt ／ エ. the ／ オ. elevator ／ カ. riding ), but it didn't take long.") +
 askline("主語 I の次は動詞。前の文「高い所がこわい」→ エレベーターでどんな気持ち？") +
 steps(["動詞は <b>felt</b>（feel の過去形）。<b>feel ＋ 形容詞</b> ＝「～と感じる」→ felt <b>nervous</b>（不安に感じた）。",
        "<b>while ～ing</b> ＝「～している間」→ while <b>riding</b>。",
        "何に乗っている？ → <b>the elevator</b>（エレベーター）。"], cap="並べ方") +
 chunks([("I", "主語", 0), ("felt", "①", 1), ("nervous", "②", 1), ("while", "③", 2), ("riding", "④", 4), ("the", "⑤", 3), ("elevator", "⑥", 3)]) +
 note("I felt nervous while riding the elevator, but it didn't take long.（エレベーターに乗っている間は不安だったが、長くはかからなかった。）") +
 ans("カ　riding（4番目）") +
 miss("while の後ろは、主語と be動詞（I was）を省いて <b>～ing</b> だけにできる。while the elevator riding とはならべない。"))

q6 = qcard(6, "問6", "", "神戸の人口（計算）",
 prob("文中下線部(4)について、神戸の人口はどれくらいか。1つ選びなさい。" + ch("ア　約1,400万人", "イ　約140万人", "ウ　約14万人", "エ　約1.4万人")) +
 askline("人口の数字は本文の<b>2か所</b>に分かれている。両方ひろって計算する。") +
 tbl(["場所", "本文", "わかること"], [
     ["第2段落", "a population about <b>ten times as large as</b> my hometown", "神戸の人口は、私の町の<b>約10倍</b>"],
     ["第6段落", "Fukaya … a population of about <b>140,000</b> people", "私の町（深谷）は<b>約14万人</b>"]]) +
 steps(["140,000 は「14万」（1,000 が 140 個）。", "14万人 × 10 ＝ <b>140万人</b>（1,400,000人）。"], cap="計算") +
 ans("イ　約140万人") +
 miss("ウ の約14万人は<b>深谷</b>の人口。英語の数字はコンマごとに thousand（千）・million（百万）と読む。140,000 ＝ 140 thousand。"))

q7 = qcard(7, "問7", "", "( 5 )：朝早く起きた",
 prob("文中（ 5 ）を補うのに最も適切な語句を1つ選びなさい。" + ch("ア　light and shine", "イ　bright and early", "ウ　late and early", "エ　rise and shine")) +
 askline("後ろ：<b>to catch the train</b>（電車に乗るために）→ どんなふうに起きた？") +
 bub("電車に間に合うように<b>朝早く</b>起きた → <b>bright and early</b>（朝早く）。朝の明るさ（bright）＋ 早い（early）の決まった言い方。") +
 ans("イ　bright and early") +
 ox([("ア", "（このような言い方はない）", "×", "ない", ""), ("イ", "朝早く", "○", "○", "woke up bright and early"),
     ("ウ", "おそくて早く", "×", "ない", "late と early は反対の意味"), ("エ", "「さあ、起きなさい」", "×", "ない", "人を起こすときの<b>かけ声</b>。woke up の後ろには置けない")], head=("", "選択肢の意味", "", "理由")) +
 miss("エ Rise and shine! も「起きる」に関係があるので選びやすい。でもこれは命令の言葉。「早く」の意味になるのは early が入った イ。"))

q8 = qcard(8, "問8", "", "下線部(6) 先生が思っていること",
 prob("文中下線部(6)について、先生が思っていることを1つ選びなさい。" +
      chl("ア　先生も神戸国際大学を卒業して懐かしく思っている。", "イ　先生も神戸の中華街にある十二支の像を見たいと思っている。", "ウ　先生もポートタワーに登ってみたいと思っている。", "エ　先生も筆者と同様に神戸が素敵な場所だと思っている。")) +
 askline("be of the same mind ＝ <b>同じ考えである</b>。「だれと」「何について」同じなのかを前の文から読む。") +
 chunks([("she", "先生は", 1), ("was of", "～をもっていた", 0), ("the same mind", "同じ考え", 4)]) +
 bub("すぐ前の文：私は「<b>神戸はなんてすばらしい場所だったか</b>」と考えずにいられなかった → 先生も<b>同じ</b>ように思っている。") +
 ans("エ　先生も筆者と同様に神戸が素敵な場所だと思っている。") +
 ox([("ア", "先生も神戸の大学を卒業した", "×", "ない", "卒業したとは書かれていない"), ("イ", "十二支の像を見たい", "×", "ない", ""),
     ("ウ", "ポートタワーに登りたい", "×", "ない", ""), ("エ", "神戸がすてきな場所だと思っている", "○", "○", "what a wonderful place Kobe was")]) +
 miss("下線部の<b>すぐ前</b>に答えがある。「同じ」「それ」などの言葉は、前の文にもどって内容を確かめる。"))

q9 = qcard(9, "問9", "", "本文の内容と合うものを2つ",
 prob("本文の内容と一致するものを2つ選びなさい。" + chl(
     "ア　The writer and Saki lived in the same town until they started junior high school.", "イ　The two girls made Chinese pork buns and tapioca with Saki's mother.",
     "ウ　Many visitors to Kobe enjoy hearing the story of the 'zodiac panda' statue.", "エ　All the zodiac statues in Kobe's Chinatown were made in China.",
     "オ　Saki is scared of high places, so she didn't want to visit the Port Tower.", "カ　The writer's parents agreed to move to Kobe after finishing their jobs.",
     "キ　Kobe University of Foreign Studies is famous in Fukaya city.")) +
 askline("選択肢を1つずつ、本文の同じ場面とくらべる。<b>だれが・いつ・何をした</b>のちがいに注意。") +
 ans("ウ・エ") +
 ox([("ア", "2人は中学校に入るまで同じ町に住んでいた", "×", "時", "サキが町を出たのは<b>15歳</b>。中学校の友だち（an old friend from junior high school）"),
     ("イ", "2人はサキの母とぶたまんとタピオカを作った", "×", "一部", "作ったのではなく<b>食べた・飲んだ</b>（ate / drank）"),
     ("ウ", "神戸に来る多くの人が「十二支のパンダ」の話を楽しんでいる", "○", "○", "now it is popular with many people"),
     ("エ", "中華街の十二支の像はすべて中国で作られた", "○", "○", "They asked a company in China to make them."),
     ("オ", "サキは高い所がこわいので、タワーに行きたくなかった", "×", "人", "こわいのは<b>筆者</b>（I'm afraid of high places）。さそったのがサキ"),
     ("カ", "筆者の両親は仕事をやめたあと神戸に引っこすことに賛成した", "×", "ない", "賛成したのは<b>大学えらび</b>"),
     ("キ", "神戸の外国語大学は深谷市で有名だ", "×", "ない", "先生が教えてくれただけ")]) +
 miss("オ は「高い所がこわい」という本文の言葉を使ったひっかけ。<b>主語（だれが）</b>を必ず確かめる。"))

D1 = {"n": 1, "title": "長文読解（17歳の夏、神戸への旅）", "pt": "", "head": INTROL + ASK + W + P, "qs": [q1, q2, q3, q4, q5, q6, q7, q8, q9]}
