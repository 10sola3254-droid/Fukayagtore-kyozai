# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "（A）〜（D）に入る語の組み合わせ", "（　）の<b>前後</b>の語"),
    (2, "並べかえ（5番目）", "all the things ＋ 主語 ＋ 動詞"),
    (3, "3か所の〔　〕に共通して入る1語", "時間・気持ち・入場料"),
    (4, "( 2 ) に入る語句", "雨 → 午後2時ごろ、太陽が…"),
    (5, "下線部(3) の表す意味", "直前のヒロコの言葉"),
    (6, "( 4 ) に入るもの", "絵についての決まった言い方"),
    (7, "下線部(5) ほこらしく思ったわけ", "自分の感想と係員の説明"),
    (8, "ふだん起きる時間から約束の時間まで", "<b>8:26</b>・<b>1時間半</b>・<b>11:25</b>・<b>5分</b>"),
    (9, "本文と合うものを2つ", "ねだんをくらべる"),
])

W = words([
    ("the second to last day", "<b>セ</b>カンド トゥ <b>ラ</b>スト", "最後から2番目の日"), ("an hour and a half", "<b>ア</b>ウァ アンド ア <b>ハ</b>ーフ", "1時間半"),
    ("comfortable", "<b>カ</b>ンフォタブル", "ここちよい"), ("lie", "<b>ラ</b>イ", "横になる（lying）"),
    ("keep to ～", "<b>キ</b>ープ トゥ", "～を守る"), ("schedule", "ス<b>ケ</b>ヂュール", "予定・計画"),
    ("highlight", "<b>ハ</b>イライト", "いちばんの思い出"), ("rent", "<b>レ</b>ント", "（お金をはらって）借りる"),
    ("unfortunately", "アン<b>フォ</b>ーチュネトリィ", "残念なことに"), ("design", "ディ<b>ザ</b>イン", "デザイン"),
    ("come out", "<b>カ</b>ム <b>ア</b>ウト", "（太陽が）出る"), ("price", "プ<b>ラ</b>イス", "ねだん"),
    ("half a day", "<b>ハ</b>ーフ ア <b>デ</b>イ", "半日"), ("whole", "<b>ホ</b>ウル", "まるごとの"),
    ("abide by ～", "ア<b>バ</b>イド", "～に従う"), ("crowded", "ク<b>ラ</b>ウディド", "こんでいる"),
    ("corner", "<b>コ</b>ーナァ", "角"), ("speed up", "ス<b>ピ</b>ード <b>ア</b>ップ", "速度を上げる（sped）"),
    ("refreshing", "リフ<b>レ</b>ッシング", "さわやかな"), ("keep up", "<b>キ</b>ープ <b>ア</b>ップ", "おくれずについていく"),
    ("a couple of ～", "ア <b>カ</b>プル オヴ", "2、3の～"), ("identification card", "アイデンティフィ<b>ケ</b>イション", "身分証明書"),
    ("for free", "フォ フ<b>リ</b>ー", "無料で"), ("per person", "パー <b>パ</b>ースン", "1人につき"),
    ("on display", "ディスプ<b>レ</b>イ", "展示されて"), ("local scene", "<b>ロ</b>ウカル <b>スィ</b>ーン", "地元の風景"),
    ("impress", "インプ<b>レ</b>ス", "感動させる"), ("be worth ～", "<b>ワ</b>ース", "～の価値がある"),
    ("natural", "<b>ナ</b>チュラル", "自然な・天然の"), ("material", "マ<b>ティ</b>アリアル", "材料"),
    ("shade", "<b>シェ</b>イド", "色合い"), ("proud", "プ<b>ラ</b>ウド", "ほこらしい"),
    ("return", "リ<b>タ</b>ーン", "返す"), ("downhill", "<b>ダ</b>ウン<b>ヒ</b>ル", "下り坂"),
])

P = passage("本文（夏休みの思い出と夢）",
 para("第1段落：夏休みの終わりの朝") +
 sl("[[1:It was 8:26 / ( A ) the morning / of the second to last day / of the summer vacation,]] / and I was still in bed.", "8時26分だった / 朝（ A ） / 最後から2番目の日の / 夏休みの、 / そして私はまだベッドの中にいた。") +
 sl("[[8:I usually woke up / an hour and a half earlier / than this.]]", "私はふだん起きていた / 1時間半早く / これより。") +
 sl("Today, however, / I had no plans / until meeting my best friend, Hiroko.", "でも今日は、 / 何の予定もなかった / 親友のヒロコに会うまで。") +
 sl("I decided to stay in bed / and listen to the rain / falling on the roof.", "私はベッドにいることにした / そして雨の音を聞くことに / 屋根に落ちる。") +
 sl("I don't know why, / but listening to it / made me feel comfortable and relaxed.", "なぜかわからない、 / でもそれを聞いていると / ここちよく、落ち着いた気持ちになった。") +
 para("第2段落：夏休みにしたこと") +
 sl("[[2:Lying in bed, / I thought about <u>(1)( summer vacation ／ things ／ did ／ the ／ during ／ the ／ I ／ all )</u>.]]", "ベッドに横になって、 / 私は <u>(1)（　並べかえ　）</u>について考えた。") +
 sl("I finished my homework, of course, / [[3:and because I kept to my study schedule / I also had some 〔　　〕 time.]]", "宿題はもちろん終わらせた、 / そして勉強の計画を守ったので / 〔　　〕時間も少しあった。") +
 sl("I played games with my friends, / went to the movies / and I even tried cooking hamburgers / for dinner.", "友だちとゲームをし、 / 映画に行き / ハンバーグを作ることにも挑戦した / 夕食に。") +
 sl("[[9:However, / traveling to a mountain resort town / with my parents and Hiroko / was the highlight of my vacation.]]", "しかし、 / 山のリゾートの町への旅行が / 両親とヒロコとの / 夏休みのいちばんの思い出だった。") +
 sl("[[1:We stayed ( B ) / for two nights.]]", "私たちは（ B ）とまった / 2晩。") +
 para("第3段落：1日目は雨") +
 sl("The first day, / we planned to rent bicycles / and go for a long ride.", "1日目、 / 私たちは自転車を借りる予定だった / そして遠くまで乗りに行く。") +
 sl("[[9:Unfortunately, / when we arrived at the resort town / the weather was bad.]]", "残念なことに、 / リゾートの町に着いたとき / 天気が悪かった。") +
 sl("[[4:It was raining, / so we changed our plans.]]", "雨がふっていた、 / だから予定を変えた。") +
 sl("We shopped all morning / and part of the afternoon / at an outlet shopping center. / It was fun.", "私たちは午前中ずっと買い物をした / 午後も少し / アウトレットで。 / 楽しかった。") +
 sl("Hiroko and I bought jeans and T-shirts.", "ヒロコと私はジーンズとTシャツを買った。") +
 sl("[[9:Hiroko's jeans were white / and her T-shirt was green.]]", "ヒロコのジーンズは白で / Tシャツは緑だった。") +
 sl("[[9:My jeans were the same design, / but I got black ones / and a green and white T-shirt.]]", "私のジーンズは同じデザインだった、 / でも黒いのを買い / 緑と白のTシャツも買った。") +
 para("第4段落：自転車を借りる") +
 sl("[[4:At around 2 p.m. / the sun ( 2 ), / so we decided to go for a bicycle ride.]]", "午後2時ごろ / 太陽が（ 2 ）、 / だから自転車に乗りに行くことにした。") +
 sl("At the bicycle rental shop, / there were different prices / for different rental times.", "貸し自転車の店では、 / ねだんがちがっていた / 借りる時間によって。") +
 sl("For half a day, four hours, / it was 1,000 yen.", "半日、4時間で、 / 1,000円だった。") +
 sl("[[9:For a whole day, eight hours, / it was 1,150 yen.]]", "1日、8時間で、 / 1,150円だった。") +
 sl("And for one night and two days / the price was 2,100 yen.", "そして1泊2日では / ねだんは2,100円だった。") +
 sl('[[5:"Nao, it is already 2 o\'clock. / Let\'s rent two bicycles / for half a day," / said Hiroko.]]', "「ナオ、もう2時だよ。 / 自転車を2台借りよう / 半日」と / ヒロコは言った。") +
 sl('[[5:"You\'re right," I said. / And <u>(3)without thinking any more,</u> / we rented two bicycles.]]', "「そうだね」と私は言った。 / そして<u>(3)それ以上考えずに</u>、 / 私たちは自転車を2台借りた。") +
 sl("Before we left the shop, / we agreed to abide by the rules: / no riding while using umbrellas or smartphones.", "店を出る前に、 / きまりに従うと約束した。 / かさやスマートフォンを使いながら乗らないこと。") +
 para("第5段落：山の風の中を走る") +
 sl("The town's main street was crowded, / so we rode slowly.", "町の大通りはこんでいた、 / だからゆっくり走った。") +
 sl("[[1:( C ) turning a few corners,]] / there were fewer people.", "いくつか角を曲がった（ C ）、 / 人は少なくなった。") +
 sl("We sped up, / and the fresh mountain wind / hit my face.", "私たちは速度を上げ、 / さわやかな山の風が / 顔に当たった。") +
 sl("[[3:It was refreshing / and I felt so 〔　　〕.]]", "それはさわやかで / 私はとても〔　　〕と感じた。") +
 sl('"Come on, Nao, keep up!" / shouted Hiroko. / "I\'m coming, I\'m coming," / I shouted back, / but she couldn\'t hear me.', "「ほら、ナオ、ついてきて！」と / ヒロコはさけんだ。 / 「今行く、今行く」と / 私はさけび返した、 / でも彼女には聞こえなかった。") +
 para("第6段落：美術館に入る") +
 sl("A couple of kilometers later, / we saw a big new art museum.", "2、3キロ進むと、 / 大きな新しい美術館が見えた。") +
 sl("Feeling a little tired, / we decided to have a rest / and went inside.", "少しつかれたので、 / 休むことにして / 中に入った。") +
 sl("Both of us like art. / In fact, / it is my favorite subject at school.", "2人とも美術が好きだ。 / じっさい、 / それは学校でいちばん好きな教科だ。") +
 sl("[[3:We were lucky, / because when we showed our student identification card / we could enter the museum for 〔　　〕.]]", "私たちは運がよかった、 / 学生証を見せると / 美術館に〔　　〕で入れたから。") +
 sl("[[9:Adults, however, / had to pay 1,200 yen / per person.]]", "しかし大人は、 / 1,200円はらわなければならなかった / 1人につき。") +
 para("第7段落：自然の色でかいた絵") +
 sl("The paintings on display / were mostly local scenes, / painted in very bright colors.", "展示されている絵は / ほとんどが地元の風景で、 / とても明るい色でかかれていた。") +
 sl('[[6:One large picture impressed me. / "【 (4) 】" / said a museum worker.]]', "1枚の大きな絵に私は感動した。 / 「【 (4) 】」と / 美術館の係員が言った。") +
 sl('[[7:I agreed and said, / "It\'s beautiful. / It seems to be telling a story, / and the colors look so natural."]]', "私は賛成して言った、 / 「きれいですね。 / 物語を語っているようで、 / 色がとても自然に見えます。」") +
 sl('[[7:The museum worker answered, / "The colors in this painting / are one-hundred percent natural.]]', "係員は答えた、 / 「この絵の色は / 100％天然のものです。") +
 sl('The painter used rocks, plants and other materials / to create original color shades."', "画家は岩や植物などの材料を使いました / 独自の色合いを作るために。」") +
 sl("[[7:<u>(5)This made me feel proud.</u>]]", "<u>(5)このことで私はほこらしい気持ちになった。</u>") +
 sl('"The light green pine trees show / it is summer," / I said.', "「うすい緑の松の木が示していますね / 夏だということを」と / 私は言った。") +
 sl('Before the museum worker could reply, / Hiroko said, / "We must leave now, / or we will be late to the rental shop."', "係員が返事をする前に、 / ヒロコが言った、 / 「もう出なくちゃ、 / そうしないと貸し自転車の店におくれるよ。」") +
 sl('I looked at my watch. / It was 5:45 p.m. / "There is still 45 minutes / before 6:30 p.m." / I said.', "私は腕時計を見た。 / 午後5時45分だった。 / 「まだ45分あるよ / 午後6時30分まで」と / 私は言った。") +
 sl('[[9:"Nao, / that time was if we rented the bicycles for two days. / We have to return them by 6 o\'clock!" / said Hiroko.]]', "「ナオ、 / その時間は2日間借りた場合だよ。 / 6時までに返さないといけないの！」と / ヒロコは言った。") +
 sl('[[9:As we left the museum, / the worker shouted, / "Come back tomorrow. / We are having a painting seminar.]]', "美術館を出るとき、 / 係員がさけんだ、 / 「明日また来てください。 / 絵の教室を開きます。") +
 sl('You can try painting a picture / like this one."', "絵をかいてみることができますよ / このような。」") +
 para("第8段落：じつは夢だった") +
 sl("[[1:The bicycle ride back to town was faster / ( D ) the road was downhill.]]", "町への帰りはもっと速かった / 道が下り坂だった（ D ）。") +
 sl("I rang my bicycle's bell / and called out to Hiroko, / \"Don't go so fast!\" / But she could not hear me.", "私は自転車のベルを鳴らし / ヒロコに大声で言った、 / 「そんなに速く行かないで！」 / でも彼女には聞こえなかった。") +
 sl("I rang my bell again and again. / Then I woke up. / I had been dreaming.", "私は何度もベルを鳴らした。 / そのとき目が覚めた。 / 私は夢を見ていたのだ。") +
 sl("It wasn't my bicycle bell / that was ringing, / but my smartphone.", "自転車のベルではなかった / 鳴っていたのは、 / スマートフォンだった。") +
 sl('"Hello," I answered. / Hiroko cried, / "Nao, where are you?', "「もしもし」と私は出た。 / ヒロコはさけんだ、 / 「ナオ、どこにいるの？") +
 sl('[[8:<u>(6)It\'s 11:25,</u> / five minutes past our meeting time. / Please hurry!"]]', "<u>(6)11時25分だよ</u>、 / 待ち合わせの時間を5分すぎてる。 / 急いで！」"))

q1 = qcard(1, "問1", "", "（A）〜（D）の語の組み合わせ",
 prob("文中（A）〜（D）に入る語の組み合わせとして最も適切なものを1つ選びなさい。" +
      chl("ア　A. in　B. their　C. Before　D. if", "イ　A. on　B. there　C. After　D. as", "ウ　A. at　B. here　C. Before　D. for", "エ　A. in　B. where　C. After　D. because")) +
 askline("4つの（　）を1つずつ決める。（ B ）と（ C ）から決めると早い。") +
 tbl(["（　）", "前後の語", "入る語", "わけ"], [
     [">（B）", "We stayed（B）for two nights", "<b>there</b>", "<b>そこに</b>（リゾートの町に）とまった。their（彼らの）・where は合わない"],
     [">（C）", "（C）turning a few corners, there were fewer people", "<b>After</b>", "角を曲がった<b>あと</b>、人が少なくなった"],
     [">（A）", "8:26（A）the morning of the … day", "<b>on</b>", "「朝に」はふつう in the morning。でも<b>ある特定の日の朝</b>は <b>on</b>"],
     [">（D）", "faster（D）the road was downhill", "<b>as</b>", "下り坂だった<b>ので</b>。as ＝「～なので」（because と同じ）"]]) +
 ans("イ　A. on　B. there　C. After　D. as") +
 miss("エ は C・D は合うが、B の where が合わない。A は in the morning と覚えていると in をえらびやすい。<b>on</b> the morning <b>of</b> ～（～の日の朝に）に注意。"))

q2 = qcard(2, "問2", "", "並べかえ：all the things I did ～",
 prob("文中下線部(1)の（　）内の語句を並べかえて文意の通る英文を作り、5番目にくる語句の記号を書きなさい。<br>I thought about ( ア. summer vacation ／ イ. things ／ ウ. did ／ エ. the ／ オ. during ／ カ. the ／ キ. I ／ ク. all ).") +
 askline("thought about（～について考えた）の後ろは<b>名詞のまとまり</b>。「夏休みの間に<b>私がしたすべてのこと</b>」。") +
 steps(["<b>all the things</b>（すべてのこと）。all は the の前。",
        "どんなこと？ → <b>I did</b>（私がした）を things のすぐ後ろに置く。",
        "いつ？ → <b>during the summer vacation</b>（夏休みの間に）。"], cap="並べ方") +
 chunks([("all", "①", 1), ("the", "②", 1), ("things", "③", 1), ("I", "④", 2), ("did", "⑤", 4), ("during", "⑥", 3), ("the", "⑦", 3), ("summer vacation", "⑧", 3)]) +
 note("I thought about all the things I did during the summer vacation.（私は夏休みの間にしたすべてのことについて考えた。）") +
 ans("ウ　did（5番目）") +
 miss("the が<b>2つ</b>ある（エ・カ）。things と I の間には that（関係代名詞）が省かれている。the all things とはならべない。"))

q3 = qcard(3, "問3", "", "3か所に共通して入る1語",
 prob("文中3か所の〔　〕に共通して入る1語を書きなさい。ただし解答は小文字で書きなさい。") +
 askline("3つの文<b>すべて</b>に入れて意味が通る1語。「学生証を見せると for〔　〕で入れた、<b>でも大人は1,200円</b>」がいちばんのヒント。") +
 tbl(["本文", "free の意味", "訳"], [
     ["I also had some 〔<b>free</b>〕 time", "<b>自由な・ひまな</b>", "自由な時間も少しあった"],
     ["It was refreshing and I felt so 〔<b>free</b>〕", "<b>自由な</b>（のびのびした）", "さわやかで、とても自由だと感じた"],
     ["we could enter the museum for 〔<b>free</b>〕", "<b>無料</b>", "美術館に無料で入れた"]]) +
 steps(["大人は1,200円 ⇔ 学生は<b>お金がいらない</b> → for <b>free</b>（無料で）。",
        "宿題を計画どおり終えた → <b>free</b> time（自由な時間）ができた。",
        "風を受けて自転車で走る → <b>free</b>（自由だ）と感じた。"], cap="考え方") +
 ans("free") +
 miss("free には「自由な」「ひまな」「無料の」の3つの意味がある。1つ目だけなら spare、2つ目だけなら good も入るが、3つ<b>すべて</b>に合うのは free。"))

q4 = qcard(4, "問4", "", "( 2 )：太陽が出た",
 prob("文中（ 2 ）を補うのに最も適切な語句を1つ選びなさい。" + ch("ア　came out", "イ　came in", "ウ　came over", "エ　came on")) +
 askline("朝は<b>雨</b>で予定を変えた。午後2時ごろ the sun（ 2 ）, <b>so</b> 自転車に乗りに行くことにした。→ 天気はどうなった？") +
 bub("雨がやんで<b>太陽が出た</b> → <b>come out</b> ＝「（太陽・月・星が）<b>出る・あらわれる</b>」。") +
 ans("ア　came out") +
 ox([("ア", "（太陽が）出た", "○", "○", "だから自転車に乗れる"), ("イ", "入ってきた", "×", "ない", "come in ＝ 中に入る"),
     ("ウ", "やって来た", "×", "ない", "come over ＝（人が家などに）来る"), ("エ", "―", "×", "ない", "Come on! ＝ さあ・がんばれ")], head=("", "意味", "", "理由")) +
 miss("come ＋ 短い語（out・in・over・on）は、後ろの語で意味が変わる。out は「<b>外へ</b>」→ 雲の外へ出てくる、と考える。"))

q5 = qcard(5, "問5", "", "下線部(3) without thinking any more",
 prob("文中下線部(3)の表す意味として最も適切なものを1つ選びなさい。" + chl(
     "ア　彼女たちはアウトレットショッピングセンターでの買い物を考えていること。", "イ　ナオはいつもヒロコにすべての決定を任せるので、考える必要がないこと。",
     "ウ　自転車の価格が分かりにくかったので、彼女たちはもう考えたくないこと。", "エ　すでに午後になっていたので、できるだけ早く自転車を借りたかったこと。")) +
 askline("without thinking any more ＝「<b>それ以上考えずに</b>」借りた。なぜ急いだ？ → <b>直前</b>のヒロコの言葉。") +
 steps(["ヒロコ「ナオ、<b>もう2時</b>だよ（it is already 2 o'clock）。半日借りよう。」",
        "ナオ「そうだね（You're right）。」",
        "→ 時間がもったいないので、ねだんをくらべたりせず、<b>すぐに</b>借りた。"], cap="前を読む") +
 ans("エ　すでに午後になっていたので、できるだけ早く自転車を借りたかったこと。") +
 ox([("ア", "買い物のことを考えている", "×", "ない", "買い物はもう終わった"), ("イ", "いつもヒロコにすべて任せる", "×", "言いすぎ", "「いつも」「すべて」とは書いていない"),
     ("ウ", "ねだんが分かりにくい", "×", "ない", "ねだんは3つ、はっきり書いてある"), ("エ", "もう午後なので早く借りたい", "○", "○", "it is already 2 o'clock")], head=("", "選択肢の内容", "", "理由")) +
 miss("<b>already</b>（もう・すでに）が「急ぎたい」気持ちを表している。without ～ing ＝「～しないで」。"))

q6 = qcard(6, "問6", "", "( 4 )：絵についての決まった言い方",
 prob("文中【 (4) 】に入る最も適切なものを1つ選びなさい。" + chl("ア　Don't lose sight of the bigger picture.", "イ　It is a picture of health and happiness.", "ウ　A picture is worth a thousand words.", "エ　Take a picture, it will last longer.")) +
 askline("絵に感動しているナオに係員がかけた言葉。ナオは「賛成」して「この絵は<b>物語を語っている</b>ようだ」と答えている。") +
 chunks([("A picture", "1枚の絵は", 1), ("is worth", "～の価値がある", 2), ("a thousand words.", "千の言葉の", 3)]) +
 bub("<b>A picture is worth a thousand words.</b> ＝「1枚の絵は千の言葉と同じ価値がある」。絵は、たくさんの言葉よりも多くを伝える（日本語の「百聞は一見にしかず」に近い）。") +
 ans("ウ　A picture is worth a thousand words.") +
 ox([("ア", "全体のようす（大きな絵）を見失うな", "×", "ない", "「全体を見よう」という注意の言葉"),
     ("イ", "それは健康と幸せを絵にかいたようなものだ", "×", "ない", "絵は地元の風景"),
     ("ウ", "1枚の絵は千の言葉の価値がある", "○", "○", "It seems to be telling a story"),
     ("エ", "写真をとりなさい、そのほうが長く残る", "×", "ない", "take a picture ＝ 写真をとる")]) +
 miss("4つとも picture が入っている。ナオの返事「<b>物語を語っているようだ</b>」と合うのは、「絵は言葉より多くを伝える」という ウ。"))

q7 = qcard(7, "問7", "", "下線部(5) ほこらしく思ったわけ",
 prob("文中下線部(5)について、次の英文の質問に対する答えとして最も適切なものを1つ選びなさい。<br>Why did Nao feel proud?" + chl(
     "ア　She understood the colors in the picture.", "イ　She knew more about art than the museum worker.",
     "ウ　She remembered this picture from her art class.", "エ　It was only her idea to rest in the art museum.")) +
 askline("質問：<b>なぜナオはほこらしく思ったのか。</b>　This（このこと）＝ 直前の係員の言葉。ナオが先に言ったこととくらべる。") +
 tbl(["だれが", "言ったこと"], [
     ["ナオ（先に）", "the colors look so <b>natural</b>（色がとても<b>自然</b>に見える）"],
     [">係員（あとで）", "The colors … are one-hundred percent <b>natural</b>（色は100％<b>天然</b>です）"]]) +
 bub("自分が感じたことが、<b>本当にそのとおり</b>だった → 絵の色を正しく感じ取れた自分が、ほこらしい。") +
 ans("ア　She understood the colors in the picture.") +
 ox([("ア", "絵の色を理解できた", "○", "○", "natural が2人の言葉に共通"), ("イ", "係員より美術にくわしかった", "×", "言いすぎ", "くらべてはいない"),
     ("ウ", "美術の授業でこの絵を覚えていた", "×", "ない", ""), ("エ", "美術館で休むのは彼女だけの考えだった", "×", "ない", "<b>we</b> decided（2人で決めた）")]) +
 miss("This・That は<b>直前の内容</b>を指す。同じ語（natural）がくり返されている所が答えの手がかり。"))

q8 = qcard(8, "問8", "", "ふだん起きる時間から約束の時間まで（計算）",
 prob("文中下線部(6)について、ナオが普段起きる時間からヒロコと会う約束の時間までは何時間ですか。1つ選びなさい。" + ch("ア　2時間38分", "イ　3時間59分", "ウ　4時間24分", "エ　4時間29分")) +
 askline("「<b>ふだん起きる時間</b>」と「<b>約束の時間</b>」は、どちらも本文にそのままは書かれていない。計算して出す。") +
 tbl(["本文", "わかること"], [
     ["It was <b>8:26</b> … I usually woke up <b>an hour and a half earlier</b>", "ふだん起きるのは 8時26分の1時間30分前 → <b>6時56分</b>"],
     ["It's <b>11:25</b>, <b>five minutes past</b> our meeting time", "今は約束の5分すぎ → 約束は <b>11時20分</b>"]]) +
 steps(["8時26分 − 1時間 ＝ 7時26分。7時26分 − 30分 ＝ <b>6時56分</b>。",
        "11時25分 − 5分 ＝ <b>11時20分</b>。",
        "6時56分 → 7時 で 4分。7時 → 11時 で 4時間。11時 → 11時20分 で 20分。",
        "4時間 ＋ 4分 ＋ 20分 ＝ <b>4時間24分</b>。"], cap="計算") +
 ans("ウ　4時間24分") +
 miss("エ 4時間29分は、約束の時間を 11時25分のままにしたもの。11:25 は約束を<b>5分すぎた</b>時こく。past ＝「～をすぎて」。"))

q9 = qcard(9, "問9", "", "本文の内容と合うものを2つ",
 prob("本文の内容と一致するものを2つ選びなさい。" + chl(
     "ア　Hiroko could relax and sleep late because of the sound of the rain on the roof.", "イ　During the holidays, visiting the resort town was the most exciting thing for Nao.",
     "ウ　Nao and Hiroko had to change their plans because there were no rental bicycles.", "エ　Hiroko's jeans were white and Nao's were black, but a different design.",
     "オ　It costs an adult more to enter the museum than to rent a bicycle for a day.", "カ　The girls had to return their bicycles within 45 minutes after 6 p.m.",
     "キ　The museum will hold an art seminar tomorrow morning from 11:25.")) +
 askline("選択肢を1つずつ、本文の同じ場面とくらべる。<b>だれが</b>・<b>なぜ</b>・<b>いくら</b>に注意。") +
 ans("イ・オ") +
 ox([("ア", "ヒロコは雨の音のおかげでゆっくりねむれた", "×", "人", "ベッドにいたのは<b>ナオ</b>"),
     ("イ", "休みの間、リゾートの町に行ったことがナオのいちばんの楽しみだった", "○", "○", "the highlight of my vacation"),
     ("ウ", "貸し自転車がなかったので予定を変えた", "×", "ない", "理由は<b>雨</b>（It was raining）"),
     ("エ", "ヒロコは白、ナオは黒で、デザインはちがう", "×", "逆", "the <b>same</b> design（同じデザイン）"),
     ("オ", "大人が美術館に入るのは、自転車を1日借りるより高い", "○", "○", "入館 <b>1,200円</b> ＞ 1日 <b>1,150円</b>"),
     ("カ", "自転車は午後6時から45分以内に返す", "×", "時", "by 6 o'clock（<b>6時までに</b>）"),
     ("キ", "美術館は明日の朝11時25分から教室を開く", "×", "ない", "時間は書いていない。11:25 は電話の時こく")]) +
 miss("オ は、本文の別々の場所にある2つのねだん（1,200円と1,150円）を<b>自分でくらべる</b>問題。highlight ＝ いちばんよかったこと。"))

D1 = {"n": 1, "title": "長文読解（夏休みの思い出と夢）", "pt": "", "head": INTROL + ASK + W + P, "qs": [q1, q2, q3, q4, q5, q6, q7, q8, q9]}
