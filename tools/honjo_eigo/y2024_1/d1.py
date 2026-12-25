# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "（A）〜（D）に入る語の組み合わせ", "（　）の<b>前後</b>の語"),
    (2, "並べかえ（5番目）", "On these days ／ have ～ for breakfast"),
    (3, "3か所の〔　〕に共通して入る1語", "天気・線・「元気だよ」"),
    (4, "( 2 ) に入る語句", "調査の結果を<b>もう1つ</b>つけ足す"),
    (5, "下線部(3) 父が笑ったわけ", "ソウは父のパンが大好き"),
    (6, "朝食を食べ終えてから昼食までの時間", "<b>6:15</b>・<b>10分</b>・<b>12:45</b>・<b>20分</b>"),
    (7, "下線部(5) の意味", "half of the story ＝ 話の半分"),
    (8, "( 6 ) に入るもの", "コウジの話し方・態度"),
    (9, "本文と合うものを2つ", "数字を計算して確かめる"),
])

W = words([
    ("look forward to ～", "<b>ル</b>ック <b>フォ</b>ーワド", "～を楽しみにする"), ("reason", "<b>リ</b>ーズン", "理由"),
    ("every other day", "<b>エ</b>ヴリィ <b>ア</b>ザァ <b>デ</b>イ", "1日おきに"), ("rotate", "<b>ロ</b>ウテイト", "回す・交代でする"),
    ("since then", "スィンス <b>ゼ</b>ン", "それ以来"), ("in a good mood", "<b>ム</b>ード", "きげんがよい"),
    ("homemade", "<b>ホ</b>ウム<b>メ</b>イド", "手作りの"), ("especially", "イス<b>ペ</b>シャリィ", "特に"),
    ("a quarter after six", "ク<b>ウォ</b>ータァ", "6時15分"), ("as if ～", "アズ <b>イ</b>フ", "まるで～かのように"),
    ("result", "リ<b>ザ</b>ルト", "結果"), ("survey", "<b>サ</b>ーヴェイ", "調査"),
    ("compared to ～", "コン<b>ペ</b>アド", "～とくらべて"), ("habit", "<b>ハ</b>ビット", "習慣"),
    ("what's more", "<b>ワ</b>ッツ <b>モ</b>ア", "さらに・その上"), ("opinion", "オ<b>ピ</b>ニオン", "意見"),
    ("reply", "リプ<b>ラ</b>イ", "返事をする"), ("trend", "ト<b>レ</b>ンド", "流行・傾向"),
    ("make a dash for ～", "<b>ダ</b>ッシュ", "～へ急ぐ"), ("starving", "ス<b>タ</b>ーヴィング", "とても空腹である"),
    ("cafeteria", "キャフェ<b>ティ</b>アリア", "食堂"), ("crowded", "ク<b>ラ</b>ウディド", "こんでいる"),
    ("last", "<b>ラ</b>スト", "長もちする・続く"), ("overall", "<b>オ</b>ウヴァロール", "全体の"),
    ("article", "<b>ア</b>ーティクル", "記事"), ("separate", "<b>セ</b>パレイト", "分ける"),
    ("prefer", "プリ<b>ファ</b>ー", "～のほうを好む"), ("rely on ～", "リ<b>ラ</b>イ <b>オ</b>ン", "～にたよる"),
    ("source", "<b>ソ</b>ース", "（情報の）もと"), ("whole", "<b>ホ</b>ウル", "全体の"),
    ("dissatisfied", "ディス<b>サ</b>ティスファイド", "不満な"), ("attitude", "<b>ア</b>ティテュード", "態度"),
    ("satisfied", "<b>サ</b>ティスファイド", "満足した"), ("research", "リ<b>サ</b>ーチ", "調査・研究"),
])

P = passage("本文（朝食はパンかご飯か）",
 para("第1段落：楽しみな2つの朝") +
 sl("[[1:There are two mornings ( A ) the week]] / that I look forward to / more than most: / Fridays and Sundays.", "週（ A ）2つの朝がある / 私が楽しみにしている / ほかのどれよりも。 / 金曜日と日曜日だ。") +
 sl("The reason is quite simple.", "理由はとても単純だ。") +
 sl("[[2:On <u>(1)( family ／ days ／ bread ／ has ／ these ／ for ／ my )</u> breakfast.]]", "<u>(1)（　並べかえ　）</u>朝食に。") +
 sl("My mom cooks rice, <i>miso</i> soup and fish / every other day.", "母はご飯とみそ汁と魚を作る / 1日おきに。") +
 para("第2段落：父が作る朝食") +
 sl("[[9:Three years ago, / when I was in the second year / of junior high school,]] / my father's company started / rotating staff holidays.", "3年前、 / 私が2年生だったとき / 中学校の、 / 父の会社は始めた / 社員の休みを交代制にすることを。") +
 sl("[[1:( B ) then]] / [[9:he makes breakfast / every Friday and Sunday.]]", "それ（ B ） / 父は朝食を作っている / 毎週金曜日と日曜日に。") +
 sl("[[9:If he is in a good mood, / he cooks fried eggs / with sausages or bacon / and fresh bread.]]", "きげんがよければ、 / 目玉焼きを作る / ソーセージかベーコンと / 焼きたてのパンといっしょに。") +
 sl("[[5:I like eating his homemade bread, / especially when it is straight out of the oven / and it's still warm and soft.]]", "私は父の手作りパンを食べるのが好きだ、 / 特にオーブンから出したばかりで / まだ温かくてやわらかいときが。") +
 para("第3段落：ラジオのニュース") +
 sl('As I walked into the kitchen / my dad said, / "Breakfast is ready Sou, / turn on the radio / before you sit down."', "私が台所に入ると / 父は言った、 / 「朝食ができたぞ、ソウ、 / ラジオをつけてくれ / すわる前に。」") +
 sl('In a happy voice / the radio announcer said, / [[6:"It\'s exactly a quarter after six,]] / [[3:and it\'s going to be another cold but 〔　　〕 day."]]', "明るい声で / ラジオのアナウンサーは言った、 / 「ちょうど6時15分です、 / 今日も寒いですが〔　　〕日になるでしょう。」") +
 sl('And, / as if he was talking to me, / he continued, / "What are you eating for breakfast / this morning?', "そして、 / まるで私に話しかけているかのように、 / 続けた、 / 「朝食に何を食べていますか / 今朝は。") +
 sl("The results of a new survey show / that Japanese people are eating / less rice and more bread / for breakfast.", "新しい調査の結果は示しています / 日本人が食べていることを / ご飯をより少なく、パンをより多く / 朝食に。") +
 sl("[[9:In fact, / 49.8% of Japanese eat bread / compared to 38.7% for rice.]]", "じっさい、 / 日本人の49.8％がパンを食べています / ご飯の38.7％に対して。") +
 sl("This is a big change / in people's eating habits / compared to forty years ago.", "これは大きな変化です / 人びとの食習慣の / 40年前とくらべて。") +
 sl('[[4:( 2 ), / just over 10% of people / don\'t eat breakfast."]]', "（ 2 ）、 / 10％を少しこえる人が / 朝食を食べません。」") +
 sl("Feeling surprised, / I thought / it was a good chance / to say my opinion.", "おどろいて、 / 私は思った / いい機会だと / 自分の意見を言う。") +
 sl('"Dad, did you hear that?" / I asked.', "「父さん、聞いた？」と / 私はたずねた。") +
 sl("[[5:<u>(3)He didn't reply, / but just laughed.</u>]]", "<u>(3)父は返事をせず、 / ただ笑った。</u>") +
 sl('[[5:I continued, / "Maybe we should eat your bread / more often. / That\'s the new trend."]]', "私は続けた、 / 「父さんのパンを食べるべきかもね / もっとたびたび。 / それが新しい流行だよ。」") +
 sl("[[6:As always, / I finished my breakfast / in ten minutes]] / and made a dash for school.", "いつものように、 / 私は朝食を食べ終え / 10分で / 学校へ急いだ。") +
 para("第4段落：学校の昼食") +
 sl("At school / <u>(4)I was hungry by 11 o'clock,</u> / [[6:so when lunchtime finally came at 12:45]] / I was starving.", "学校で / <u>(4)私は11時にはおなかがすいていた</u>、 / だから12時45分にやっと昼食の時間が来たとき / おなかがぺこぺこだった。") +
 sl("I always eat lunch / with my two friends: / Koji and Hiro / in the classroom.", "私はいつも昼食を食べる / 2人の友だちと。 / コウジとヒロだ / 教室で。") +
 sl("However, / that day Koji forgot his lunchbox / so the three of us ate lunch / in the school cafeteria.", "しかし、 / その日コウジが弁当を忘れた / だから3人で昼食を食べた / 学校の食堂で。") +
 sl("[[9:Dad had made me sandwiches, / Hiro had pizza, / and Koji bought curry and rice.]]", "父は私にサンドイッチを作ってくれていた、 / ヒロはピザを食べ、 / コウジはカレーライスを買った。") +
 sl("It was crowded / and we had to wait for a seat.", "こんでいて / 席を待たなければならなかった。") +
 sl("[[6:It was already 20 minutes / into our lunch break / when we started eating.]]", "もう20分たっていた / 昼休みに入って / 私たちが食べ始めたとき。") +
 para("第5段落：帰り道での言い合い") +
 sl('Four hours later, / on our way back home, / Hiro said, / "I\'m hungry, / I can\'t wait for dinner tonight.', "4時間後、 / 帰り道で、 / ヒロが言った、 / 「おなかがすいた、 / 今夜の夕食が待ちきれない。") +
 sl('We always have noodles / on Fridays." / "I\'m hungry too," / I said.', "うちはいつもめん類なんだ / 金曜日は。」 / 「ぼくもおなかがすいた」と / 私は言った。") +
 sl('"You two are always hungry!" / said Koji. / "Don\'t you think of anything else?', "「2人はいつもおなかをすかせているな！」と / コウジは言った。 / 「ほかのことは考えないのか？") +
 sl('You should eat more rice than bread / because it lasts longer," / he continued.', "パンよりご飯をもっと食べるべきだよ / 長もちするから」と / 彼は続けた。") +
 sl('[[9:"I read online / that more than half of young Japanese people / are eating rice for breakfast / for that reason,"]] / Koji explained.', "「ネットで読んだんだ / 日本の若者の半分より多くが / 朝食にご飯を食べていると / その理由で」と / コウジは説明した。") +
 sl('"Wait a minute! / On the radio this morning, / the announcer said / more Japanese people are eating bread.', "「ちょっと待って！ / 今朝のラジオで、 / アナウンサーは言っていた / より多くの日本人がパンを食べていると。") +
 sl('I remember it / because I told my dad / about the new trend," / I said.', "覚えているよ / 父さんに話したから / 新しい流行について」と / 私は言った。") +
 sl('[[7:<u>(5)"Sou, / that\'s only half of the story.</u>]]', "<u>(5)「ソウ、 / それは話の半分だけだよ。</u>") +
 sl("[[7:It's true, / that's the overall trend.]]", "たしかに、 / それは全体の傾向だ。") +
 sl("[[7:But the article said / when the results were separated by age groups,]] / [[3:there is a 〔　　〕 line / between young and old people.]]", "でも記事には書いてあった / 結果を年齢層ごとに分けると、 / 〔　　〕線（わずかな差）がある / 若い人と年配の人の間に。") +
 sl("[[7:However, / it's very different among young people. / They prefer rice.]]", "しかし、 / 若い人の中ではとてもちがう。 / 彼らはご飯のほうを好む。") +
 sl('It makes them feel full / for a longer time," / said Koji.', "ご飯は満腹だと感じさせる / より長い時間」と / コウジは言った。") +
 sl('"Perhaps Mrs. Kato is right," / said Hiro, / [[1:"In home room / she always tells us / not to rely ( C ) one source of information,]] / especially the Internet.', "「加藤先生が正しいのかもね」と / ヒロは言った、 / 「ホームルームで / 先生はいつも言う / 1つの情報源（ C ）たよるなと、 / 特にインターネットに。") +
 sl('[[9:She says / there is a lot of fake news now."]]', "先生は言う / 今はうそのニュースがたくさんあると。」") +
 sl('[[8:"I don\'t think this was fake news. / Sou should have listened / to the whole story," / said Koji / in a strong voice.]]', "「これはうそのニュースだったとは思わない。 / ソウは聞くべきだったんだ / 話を全部」と / コウジは言った / 強い声で。") +
 para("第6段落：家での夕食") +
 sl("[[8:Feeling dissatisfied / with Koji's '【 (6) 】' attitude,]] / I returned home.", "不満に感じながら / コウジの「【 (6) 】」という態度に、 / 私は家に帰った。") +
 sl('"How was school?" / asked my dad. / [[3:"〔　　〕, / but I\'m hungry.]] / What\'s for dinner?" / I asked.', "「学校はどうだった？」と / 父がたずねた。 / 「〔　　〕、 / でもおなかがすいた。 / 夕食は何？」と / 私はたずねた。") +
 sl('[[9:"Fried rice and chicken, / it\'ll be ready to eat at 7:20," / Dad replied.]]', "「チャーハンととり肉だ、 / 7時20分に食べられるよ」と / 父は答えた。") +
 sl('"Finally, some rice," / I said to myself.', "「やっと、ご飯だ」と / 私はひとりごとを言った。") +
 sl("[[9:By 7:30 / I had finished eating,]] / and I felt more satisfied / than I had all day.", "7時30分までに / 私は食べ終え、 / より満足した / その日1日のどの時よりも。") +
 sl("I realized / that I like eating both bread and rice, / and perhaps I should only eat bread for breakfast / twice a week.", "私は気づいた / パンもご飯も食べるのが好きだと、 / そして朝食にパンを食べるのは～だけがいいのだろう / 週に2回。") +
 sl("I could never be part of the 10% / that don't eat breakfast, / because I enjoy eating too much.", "私は決して10％の1人にはなれない / 朝食を食べない、 / 食べることが大好きだから。") +
 para("第7段落：自分で調べてみる") +
 sl("That night / I decided to do my own research.", "その夜 / 私は自分で調べてみることに決めた。") +
 sl("[[1:( D ) the next two weeks]] / I will eat breakfast at the same time every day, / and check the time / when I get hungry for lunch.", "次の2週間（ D ） / 毎日同じ時間に朝食を食べ、 / 時間を調べる / 昼食の前におなかがすく。") +
 sl("There may be a difference / between eating bread or rice / for breakfast.", "ちがいがあるかもしれない / パンを食べるのとご飯を食べるのとで / 朝食に。") +
 sl("As the survey said, / people change over time, / and I think / I have changed today.", "調査が言ったように、 / 人は時とともに変わる、 / そして私は思う / 自分も今日変わったと。"))

q1 = qcard(1, "問1", "", "（A）〜（D）の語の組み合わせ",
 prob("文中（A）〜（D）に入る語の組み合わせとして最も適切なものを1つ選びなさい。" +
      chl("ア　A. on　B. After　C. at　D. For", "イ　A. of　B. Since　C. for　D. During", "ウ　A. in　B. Since　C. on　D. Over", "エ　A. of　B. Before　C. with　D. While")) +
 askline("4つの（　）を1つずつ決める。<b>セットで使う語</b>（rely on・since then）から決めると早い。") +
 tbl(["（　）", "前後の語", "入る語", "わけ"], [
     [">（C）", "not to rely（C）one source", "<b>on</b>", "<b>rely on ～</b> ＝「～にたよる」。ウ だけ"],
     [">（B）", "（B）then he makes breakfast", "<b>Since</b>", "<b>since then</b> ＝「それ以来」。3年前から今まで続いている"],
     [">（A）", "two mornings（A）the week", "<b>in</b>", "1週間<b>の中に</b>2つの朝"],
     [">（D）", "（D）the next two weeks", "<b>Over</b>", "over ＋ 期間 ＝「～の間ずっと」"]]) +
 ans("ウ　A. in　B. Since　C. on　D. Over") +
 miss("イ も B は Since。でも C の rely <b>for</b> とは言わない。エ の While は後ろに「主語 ＋ 動詞」が続く語で、the next two weeks（名詞）の前には置けない。"))

q2 = qcard(2, "問2", "", "並べかえ：these days ／ have ～ for breakfast",
 prob("文中下線部(1)の（　）内の語を並べかえて文意の通る英文を作り、5番目にくる語の記号を書きなさい。<br>On ( ア. family ／ イ. days ／ ウ. bread ／ エ. has ／ オ. these ／ カ. for ／ キ. my ) breakfast.") +
 askline("金曜日と日曜日が楽しみな<b>理由</b>を言う文。On の後ろは「日」、最後は「朝食<b>に</b>」。") +
 steps(["On <b>these days</b>（この2つの日には）。前の文の Fridays and Sundays を指す。",
        "主語と動詞：<b>my family has</b>（私の家族は食べる）。family は1つのまとまりなので has。",
        "何を・いつ：<b>bread for</b> breakfast（朝食<b>に</b>パンを）。"], cap="並べ方") +
 chunks([("On", "", 0), ("these", "①", 1), ("days", "②", 1), ("my", "③", 2), ("family", "④", 2), ("has", "⑤", 4), ("bread", "⑥", 3), ("for", "⑦", 3), ("breakfast.", "", 0)]) +
 note("On these days my family has bread for breakfast.（この2つの日は、私の家族は朝食にパンを食べる。）") +
 ans("エ　has（5番目）") +
 miss("these days は「このごろ」の意味もあるが、ここは On があるので「<b>これらの日に</b>」。have ＋ 食べ物 ＝「食べる」。"))

q3 = qcard(3, "問3", "", "3か所に共通して入る1語",
 prob("文中3か所の〔　〕に共通して入る1語を書きなさい。ただし解答は小文字で書きなさい。") +
 askline("3つの文<b>すべて</b>に入れて意味が通る1語。「How was school?」への<b>返事</b>がいちばんのヒント。") +
 tbl(["本文", "fine の意味", "訳"], [
     ["another cold but 〔<b>fine</b>〕 day", "<b>晴れた</b>・天気のよい", "寒いけれど天気のよい日"],
     ["there is a 〔<b>fine</b>〕 line between young and old people", "<b>細い</b>（わずかな）", "若い人と年配の人の間には細い線（わずかな差）がある"],
     ['"How was school?" "〔<b>Fine</b>〕, but I\'m hungry."', "<b>よい</b>・元気な", "「学校はどうだった？」「よかったよ、でもおなかがすいた。」"]]) +
 steps(["「学校はどうだった？」→「<b>Fine</b>.（よかったよ）」は決まった返事。",
        "天気予報：cold <b>but</b> ～ → 寒い「けれど」よい天気 ＝ <b>fine</b> day（晴れの日）。",
        "a <b>fine</b> line ＝「細い線」→ ほんの少しのちがい。"], cap="考え方") +
 ans("fine") +
 miss("good も1つ目・3つ目には入るが、a good line（細い線）とは言わない。sunny は3つ目に入らない。文のはじめでも、解答は<b>小文字</b>で書く。"))

q4 = qcard(4, "問4", "", "( 2 )：さらにつけ足す",
 prob("文中（ 2 ）を補うのに最も適切な語句を1つ選びなさい。" + ch("ア　What's more", "イ　What's less", "ウ　What's over", "エ　What's under")) +
 askline("（ 2 ）の前：パンを食べる人がふえた。（ 2 ）の後ろ：朝食を食べない人が10％をこえる。→ 2つの関係は？") +
 bub("調査でわかったことを<b>もう1つ</b>つけ足している → <b>What's more</b> ＝「<b>さらに・その上</b>」。") +
 ans("ア　What's more") +
 ox([("ア", "さらに・その上", "○", "○", "おどろく結果をもう1つ足す"), ("イ", "―", "×", "ない", "この形では使わない"),
     ("ウ", "―", "×", "ない", "この形では使わない"), ("エ", "―", "×", "ない", "この形では使わない")], head=("", "意味", "", "理由")) +
 miss("more・less・over・under はどれも数や量の語なので、10％ という数字につられない。決まった言い方は What's more だけ。"))

q5 = qcard(5, "問5", "", "下線部(3) 父が笑ったわけ",
 prob("文中下線部(3)について、次の英文の質問に対する答えとして最も適切なものを1つ選びなさい。<br>Why did Sou's father laugh?" + chl(
     "ア　Because he knew Sou was joking about how he liked rice.", "イ　Because he was happy, he wanted to eat sausages and bacon.",
     "ウ　Because he knew Sou wanted to eat bread on other mornings too.", "エ　Because his homemade bread was really hot and soft, just perfect.")) +
 askline("質問：<b>なぜソウの父は笑ったのか。</b>　ソウが「聞いた？」と言った<b>ねらい</b>を、直後の言葉から読む。") +
 steps(["ソウは父の手作りパンが大好き（第2段落）。でもパンは週に2回だけ。",
        "ラジオ「パンを食べる人がふえている」→ ソウ「父さん、聞いた？」",
        "直後：「父さんのパンを<b>もっとたびたび</b>食べるべきかも」→ 父はソウの<b>言いたいこと</b>がわかって笑った。"], cap="前後を読む") +
 link(5, [("eat bread on other mornings too", "ほかの朝にもパンを食べる", "eat your bread more often", "父さんのパンをもっとたびたび食べる", "＝", "選択肢の言葉", "本文の言葉")], cap="選択肢の言葉 と 本文の言葉 をつなぐ") +
 ans("ウ　Because he knew Sou wanted to eat bread on other mornings too.") +
 ox([("ア", "ソウがご飯好きだと冗談を言っているとわかった", "×", "ない", "ご飯が好きという話はしていない"),
     ("イ", "うれしくて、ソーセージとベーコンを食べたかった", "×", "ない", ""),
     ("ウ", "ソウがほかの朝もパンを食べたがっているとわかった", "○", "○", "we should eat your bread more often"),
     ("エ", "手作りパンが熱くてやわらかく、かんぺきだった", "×", "一部", "パンの説明で、笑った理由ではない")]) +
 miss("笑った理由は本文にはっきり書かれていない。<b>前の段落（パンが好き）</b>と<b>直後の言葉</b>の2つをつないで考える。"))

q6 = qcard(6, "問6", "", "朝食の後から昼食までの時間（計算）",
 prob("文中下線部(4)について、ソウが朝食を食べ終わった時間から昼食を食べる時間まではどのくらいありますか。1つ選びなさい。" + ch("ア　6時間45分", "イ　6時間40分", "ウ　6時間30分", "エ　6時間20分")) +
 askline("時こくを表す言葉を本文から<b>4つ</b>ひろう。「食べ<b>終わった</b>時間」と「食べ<b>始めた</b>時間」を出す。") +
 tbl(["本文", "わかること"], [
     ["It's exactly <b>a quarter after six</b>", "朝食を始めたのは <b>6時15分</b>（a quarter ＝ 15分）"],
     ["finished my breakfast <b>in ten minutes</b>", "10分で食べ終えた → <b>6時25分</b>"],
     ["lunchtime finally came at <b>12:45</b>", "昼休みは 12時45分から"],
     ["already <b>20 minutes</b> into our lunch break when we started eating", "食べ始めたのは20分後 → <b>13時5分</b>"]]) +
 steps(["6時25分 → 13時25分 で、ちょうど <b>7時間</b>。",
        "13時5分は、13時25分より <b>20分</b>早い。",
        "7時間 − 20分 ＝ <b>6時間40分</b>。"], cap="計算") +
 ans("イ　6時間40分") +
 miss("エ 6時間20分は、6時25分 → 12時45分（昼休みの<b>始まり</b>）で計算したもの。その日は食堂で席を待ったので、食べ始めは20分おそい。a quarter は1時間の4分の1 ＝ 15分。"))

q7 = qcard(7, "問7", "", "下線部(5) that's only half of the story",
 prob("文中下線部(5)の表す意味として最も適切なものを1つ選びなさい。" + chl(
     "ア　コウジは調査結果が年齢層ごとに異なることを理解している。", "イ　コウジはソウがほとんどの本を最後まで読んでいないことを理解している。",
     "ウ　ソウは新しいトレンドについてコウジとヒロに言うべきことを理解している。", "エ　コウジは調査に参加した人々の考えを半分しか理解していない。")) +
 askline("that's only half of the story ＝「それは話の<b>半分だけ</b>だ」。だれが、だれに言った？　残りの半分は何？") +
 tbl(["", "知っていること"], [
     ["ソウ（ラジオ）", "全体では、パンを食べる人がふえている　← <b>話の半分</b>"],
     [">コウジ（記事）", "全体ではそう。<b>でも年齢層で分けると</b>、若い人はご飯のほうを好む　← <b>話の全部</b>"]]) +
 bub("コウジは、ソウの知らない<b>残り半分</b>（年齢層ごとのちがい）まで知っている。") +
 ans("ア　コウジは調査結果が年齢層ごとに異なることを理解している。") +
 ox([("ア", "コウジは年齢層ごとのちがいを知っている", "○", "○", "when the results were separated by age groups"),
     ("イ", "ソウが本を最後まで読まない", "×", "ない", "story は「本」ではなく「話」"),
     ("ウ", "ソウは言うべきことをわかっている", "×", "人", "わかっているのは<b>コウジ</b>"),
     ("エ", "コウジは半分しか理解していない", "×", "逆", "半分しか知らないのは<b>ソウ</b>")], head=("", "選択肢の内容", "", "理由")) +
 miss("エ は half（半分）の語を使ったひっかけ。<b>だれが</b>半分しか知らないのかを入れかえている。"))

q8 = qcard(8, "問8", "", "( 6 )：コウジの態度",
 prob("文中【 (6) 】に入る最も適切なものを1つ選びなさい。" + ch("ア　I know best", "イ　I don't know", "ウ　I'm happiest", "エ　I'm the oldest")) +
 askline("Koji's '【 (6) 】' attitude ＝ コウジの「～」という<b>態度</b>。ソウはそれに<b>不満</b>（dissatisfied）。直前のコウジの話し方は？") +
 steps(["コウジ「それは話の半分だけだ」「ソウは話を全部聞くべきだった」。",
        "しかも <b>in a strong voice</b>（強い声で）。",
        "→「<b>自分がいちばんよく知っている</b>」という、えらそうな態度。"], cap="前を読む") +
 ans("ア　I know best") +
 ox([("ア", "ぼくがいちばんよく知っている", "○", "○", "Sou should have listened to the whole story"), ("イ", "ぼくは知らない", "×", "逆", "コウジはくわしく説明している"),
     ("ウ", "ぼくがいちばん幸せだ", "×", "ない", ""), ("エ", "ぼくがいちばん年上だ", "×", "ない", "年の話はしていない")]) +
 miss("should have ＋ 過去分詞 ＝「～する<b>べきだったのに</b>（しなかった）」。相手をせめる言い方なので、ソウは不満に感じた。"))

q9 = qcard(9, "問9", "", "本文の内容と合うものを2つ",
 prob("本文の内容と一致するものを2つ選びなさい。" + chl(
     "ア　Sou is now a student in the second grade at high school.", "イ　Sou's father cooks breakfast only when he is feeling very happy.",
     "ウ　The survey said 11.1% more people eat bread for breakfast than rice.", "エ　Sou ate sandwiches for lunch, and Hiro ate a bowl of noodles.",
     "オ　Less than half of young Japanese people eat rice for breakfast.", "カ　Mrs. Kato says all information on the Internet is fake news.",
     "キ　It only took Sou 15 minutes to eat his dinner that night.")) +
 askline("選択肢を1つずつ、本文の同じ場面とくらべる。<b>数字は計算して</b>確かめる。") +
 ans("ア・ウ") +
 ox([("ア", "ソウは今、高校2年生だ", "○", "○", "<b>3年前</b>が中学2年 → 中3・高1・<b>高2</b>"),
     ("イ", "父はとてもきげんがよいときだけ朝食を作る", "×", "一部", "作るのは<b>毎週</b>金・日。きげんがよいと特別なメニューになる"),
     ("ウ", "朝食にパンを食べる人はご飯より11.1％多い", "○", "○", "49.8 − 38.7 ＝ <b>11.1</b>"),
     ("エ", "ソウはサンドイッチ、ヒロはめん類を食べた", "×", "一部", "ヒロは昼に<b>ピザ</b>。めん類は金曜の夕食"),
     ("オ", "朝食にご飯を食べる若者は半分より少ない", "×", "逆", "<b>more than</b> half（半分より多い）"),
     ("カ", "加藤先生はネットの情報はすべてうそだと言う", "×", "言いすぎ", "a lot of（たくさん）であって all ではない"),
     ("キ", "その夜、夕食を食べるのに15分しかかからなかった", "×", "数", "7:20 にでき、7:30 までに食べ終えた → <b>10分以内</b>")]) +
 miss("ア・ウ・キ は、本文にそのままの数字がない。<b>本文の数字を使って自分で計算</b>する問題。"))

D1 = {"n": 1, "title": "長文読解（朝食はパンかご飯か）", "pt": "", "head": INTROL + ASK + W + P, "qs": [q1, q2, q3, q4, q5, q6, q7, q8, q9]}
