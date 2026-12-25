# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "（A）〜（D）に入る語の組み合わせ", "（　）の<b>前後</b>の語"),
    (2, "3か所の〔　〕に共通して入る1語", "賞・日づけ・「はじめての日」"),
    (3, "下線部(1) 本当に言いたかったこと", "that ＝ 前の文の内容"),
    (4, "下線部(2) 家が気に入ったわけ", "すぐ後ろの文"),
    (5, "( 3 ) に入る語句", "名前を<b>1人ずつ</b>よぶ"),
    (6, "下線部(4) 何をするべきだったか", "Cold・Hot・Nothing の意味"),
    (7, "並べかえ（5番目）", "advise ＋ 人 ＋ to ～ ／ something ＋ 形容詞"),
    (8, "日本に帰った年", "<b>1992年</b>・<b>2年後</b>・<b>8年間</b>"),
    (9, "本文と合うものを2つ", "だれがしたことか"),
])

W = words([
    ("belong to ～", "ビ<b>ロ</b>ング", "～に入っている"), ("position", "ポ<b>ズィ</b>ション", "（野球の）守備位置"),
    ("be proud of ～", "プ<b>ラ</b>ウド", "～をほこりに思う"), ("support", "サ<b>ポ</b>ート", "支える"),
    ("continue", "コン<b>ティ</b>ニュー", "続ける"), ("clearly", "ク<b>リ</b>アリィ", "はっきりと"),
    ("prize", "プ<b>ラ</b>イズ", "賞"), ("competition", "カンペ<b>ティ</b>ション", "大会"),
    ("shocked", "<b>ショ</b>ックト", "ショックを受けた"), ("to tell the truth", "ト<b>ル</b>ース", "本当のことを言うと"),
    ("instead of ～", "インス<b>テ</b>ッド オヴ", "～の代わりに"), ("relieved", "リ<b>リ</b>ーヴド", "ほっとした"),
    ("pack", "<b>パ</b>ック", "荷づくりする"), ("including ～", "インク<b>ル</b>ーディング", "～をふくめて"),
    ("co-worker", "<b>コ</b>ウ<b>ワ</b>ーカァ", "同僚"), ("basement", "<b>ベ</b>イスメント", "地下室"),
    ("except ～", "イク<b>セ</b>プト", "～をのぞいて"), ("be covered with ～", "<b>カ</b>ヴァド", "～でおおわれている"),
    ("hardly", "<b>ハ</b>ードリィ", "ほとんど～ない"), ("introduce", "イントロ<b>デュ</b>ース", "しょうかいする"),
    ("in turn", "イン <b>タ</b>ーン", "順番に"), ("attendance", "ア<b>テ</b>ンダンス", "出席"),
    ("find out", "<b>ファ</b>インド <b>ア</b>ウト", "わかる・知る"), ("cafeteria", "キャフェ<b>ティ</b>アリア", "食堂"),
    ("tryout", "ト<b>ラ</b>イアウト", "入団試験"), ("unfortunately", "アン<b>フォ</b>ーチュネトリィ", "残念なことに"),
    ("either", "<b>イ</b>ーザァ", "（否定文で）～もまた"), ("advise", "アド<b>ヴァ</b>イズ", "助言する"),
    ("various", "<b>ヴェ</b>アリアス", "いろいろな"), ("water polo", "<b>ウォ</b>ータァ <b>ポ</b>ウロウ", "水球"),
    ("used to ～", "<b>ユ</b>ースト トゥ", "以前は～していた"), ("hesitate", "<b>ヘ</b>ズィテイト", "ためらう"),
])

P = passage("本文（アメリカでの学校生活）",
 para("第1段落：野球が大好きだった9歳のころ") +
 sl("When I was nine years old, / I belonged to a baseball team / in my town.", "私が9歳のとき、 / 野球チームに入っていた / 町の。") +
 sl('[[9:My coach would often say to me, / "Hayato, you are a good baseball player, / and you can play in any position.]] / It\'s fun to watch you play."', "監督はよく私に言った、 / 「ハヤト、きみはうまい野球選手で、 / どの守備位置でもできる。 / きみのプレーを見るのは楽しいよ。」") +
 sl("[[1:My parents were also proud ( A ) me.]]", "両親も私をほこりに思って（ A ）いた。") +
 sl("They always supported me, / and they took me to the baseball field / every weekend.", "両親はいつも私を支え、 / 野球場に連れていってくれた / 毎週末。") +
 sl("I thought / that I would continue playing baseball forever.", "私は思っていた / ずっと野球を続けるだろうと。") +
 sl("[[2:I clearly remember / when our team got the 〔　　〕 prize]] / [[8:in the final game of a competition / in 1992.]]", "はっきり覚えている / 私たちのチームが〔　　〕賞を取ったときを / 大会の決勝戦で / 1992年に。") +
 sl("That year, / my goal was to become a professional baseball player / like most other boys on my team.", "その年、 / 私の目標はプロ野球選手になることだった / チームのほかのほとんどの男の子と同じように。") +
 para("第2段落：アメリカへ行くことになる") +
 sl("[[8:Two years ( B ) that game,]] / my father told me / that we would go to America / because of his work.", "その試合の2年（ B ）、 / 父は私に言った / 私たちはアメリカに行くと / 父の仕事のために。") +
 sl("I was shocked, / and couldn't understand / what he was saying.", "私はショックを受け、 / 理解できなかった / 父が何を言っているのか。") +
 sl('I said to myself, / "Am I going to America? / Do I have to go to school there? / Can I speak English? / Of course not.', "私は心の中で言った、 / 「アメリカに行くの？ / そこで学校に行かなきゃいけないの？ / 英語を話せる？ / もちろん話せない。") +
 sl('How can I live there? / Can I make friends?"', "どうやってそこで生活できる？ / 友だちはできる？」") +
 sl("[[3:To tell the truth, / I didn't want to go.]]", "本当のことを言うと、 / 行きたくなかった。") +
 sl("[[3:Instead, / I wanted to stay in Japan / and go to school with my friends.]]", "そうではなく、 / 日本に残りたかった / そして友だちと学校に行きたかった。") +
 sl("However, / I knew / that my father would be sad / if I told him so.", "しかし、 / わかっていた / 父が悲しむだろうと / そう言ったら。") +
 sl('[[3:<u>(1)Instead of saying that,</u>]] / I said to him, / "I\'m a little surprised to hear that, / but I\'m excited about playing baseball there."', "<u>(1)そう言う代わりに</u>、 / 私は父に言った、 / 「それを聞いて少しおどろいたけど、 / そこで野球をするのが楽しみだよ。」") +
 sl("Hearing that, / my father looked relieved.", "それを聞いて、 / 父はほっとしたようだった。") +
 sl("During the next few weeks, / we were busy packing our stuff / [[8:so we could leave Japan / by the end of summer.]]", "それからの数週間、 / 私たちは荷づくりでいそがしかった / 日本を出発できるように / 夏の終わりまでに。") +
 sl("I put all my things, / including my glove, bat, and balls / into cardboard boxes / to send to America.", "私は自分の物をすべて入れた、 / グローブ、バット、ボールもふくめて / 段ボール箱に / アメリカに送るために。") +
 para("第3段落：シカゴの新しい家") +
 sl("[[2:We arrived at Chicago's airport / on the 〔　　〕 of September.]]", "私たちはシカゴの空港に着いた / 9月〔　　〕に。") +
 sl("[[9:My father's co-worker met my family,]] / and took us to the house / where we would start our new lives.", "父の同僚が私の家族をむかえ、 / 家に連れていってくれた / 私たちが新しい生活を始める。") +
 sl("[[4:<u>(2)My brother and I / liked the house very much.</u>]]", "<u>(2)兄（弟）と私は / その家がとても気に入った。</u>") +
 sl("[[4:There was a basement, / that is, / a room under the ground.]]", "地下室があった、 / つまり、 / 地面の下の部屋だ。") +
 sl("[[4:I had never seen a basement / except in movies.]]", "私は地下室を見たことがなかった / 映画の中以外で。") +
 sl("[[1:In addition, / there was a backyard / which was covered ( C ) grass.]]", "さらに、 / 裏庭があった / しばふ（ C ）おおわれた。") +
 sl("We were excited about this new experience, / but also a little nervous.", "私たちはこの新しい経験にわくわくしていた、 / でも少し不安でもあった。") +
 para("第4段落：はじめての学校、Cold・Hot・Nothing") +
 sl("[[2:On my 〔　　〕 day at an American school,]] / I hardly understood / what my teacher, Mr. White, said.", "アメリカの学校での〔　　〕日、 / 私はほとんどわからなかった / ホワイト先生の言うことが。") +
 sl("He introduced me to the class.", "先生は私をクラスにしょうかいした。") +
 sl("[[5:After that, / he called the students' names ( 3 ).]]", "そのあと、 / 先生は生徒の名前を（ 3 ）よんだ。") +
 sl("I thought / this was an attendance check.", "私は思った / これは出席の確認だと。") +
 sl('In Japan, / every day my teacher called our names, / and each student said, "Yes."', "日本では、 / 毎日先生が名前をよび、 / 1人ずつ「はい」と言った。") +
 sl('So, when Mr. White called my name, / I said, "Yes." / At that moment, / something felt strange.', "だからホワイト先生が私の名前をよんだとき、 / 私は「Yes」と言った。 / そのとき、 / 何かがおかしいと感じた。") +
 sl("[[6:<u>(4)I didn't know what was wrong,</u> / but I heard my classmates laughing.]]", "<u>(4)何がまちがっているのかわからなかった</u>、 / でもクラスメートが笑っているのが聞こえた。") +
 sl('I listened to them carefully. / [[6:Some students said, "Cold" / and others said, "Hot." / I heard someone say, "Nothing."]]', "私は注意して聞いた。 / 「Cold」と言う生徒もいれば / 「Hot」と言う生徒もいた。 / だれかが「Nothing」と言うのも聞こえた。") +
 sl("Why did they answer like that? / A few hours later, / I found out / what they meant.", "なぜそんなふうに答えたのだろう。 / 数時間後、 / 私はわかった / それがどういう意味なのか。") +
 sl("[[6:Actually, / they were talking about lunch.]]", "じつは、 / 彼らは昼食の話をしていたのだ。") +
 sl("'Cold' meant / that they had brought their lunch from their house / and needed milk.", "「Cold」は意味した / 家から昼食を持ってきて / 牛乳がいるということを。") +
 sl("If they said 'hot', / they would buy a hot lunch / in the cafeteria.", "「Hot」と言えば、 / 温かい昼食を買う / 食堂で。") +
 sl("[[9:If students said 'nothing', / it meant / that they brought their lunch / and didn't need any milk.]]", "「Nothing」と言えば、 / 意味した / 昼食を持ってきて / 牛乳はいらないということを。") +
 sl("I don't know / if other schools in Chicago do the same thing, / but it was an interesting experience.", "私は知らない / シカゴのほかの学校も同じことをするのかは、 / でもおもしろい経験だった。") +
 para("第5段落：クラブ活動") +
 sl("[[9:My parents worried about me, / but I soon made friends]] / and started to enjoy my American school life.", "両親は私を心配した、 / でも私はすぐに友だちができ / アメリカの学校生活を楽しみ始めた。") +
 sl("The best way to make friends / was to join a club at school.", "友だちを作るいちばんよい方法は / 学校のクラブに入ることだった。") +
 sl("In America, however, / students have to take a tryout test / when they want to join popular clubs.", "しかしアメリカでは、 / 生徒は入団試験を受けなければならない / 人気のクラブに入りたいとき。") +
 sl("Unfortunately, / I didn't pass the baseball tryout. / I was shocked / and didn't know what to do.", "残念なことに、 / 私は野球の入団試験に受からなかった。 / ショックで / どうしたらよいかわからなかった。") +
 sl("My friend John didn't pass it either.", "友だちのジョンも受からなかった。") +
 sl('John said, / "Don\'t worry, / we can enjoy other clubs.', "ジョンは言った、 / 「心配するな、 / ほかのクラブを楽しめるよ。") +
 sl('[[9:For example, / we can join the football club in fall, / the wrestling club in winter, / and the tennis club in spring."]]', "たとえば、 / 秋はフットボール部に入れるし、 / 冬はレスリング部、 / 春はテニス部に入れる。」") +
 sl("[[7:<u>(5)John ( me ／ something ／ advised ／ try ／ new ／ to )</u>.]]", "<u>(5)ジョンは（　並べかえ　）</u>。") +
 sl("I thought / that this was a chance / to do various things.", "私は思った / これはチャンスだと / いろいろなことをする。") +
 sl("I joined the guitar club, the soccer club / and the water polo club.", "私はギター部、サッカー部に入り / 水球部にも入った。") +
 sl("I was especially interested / in the water polo club.", "特に興味があった / 水球部に。") +
 sl("Players throw the ball / into the opposing team's goal / like handball, / while swimming in a pool.", "選手はボールを投げ入れる / 相手チームのゴールに / ハンドボールのように、 / プールで泳ぎながら。") +
 sl("I used to swim in Japan, / so I quickly became able to play water polo.", "私は日本で水泳をしていた、 / だからすぐに水球ができるようになった。") +
 para("第6段落：今の私と息子") +
 sl("[[8:<u>(6)I stayed in America / for eight years,</u>]] / and it was a great experience.", "<u>(6)私はアメリカにいた / 8年間</u>、 / そしてそれはすばらしい経験だった。") +
 sl("Now, / I don't hesitate to try new things / because I know / they will make me think in a different way.", "今、 / 私は新しいことに挑戦するのをためらわない / 知っているから / それが私にちがう考え方をさせてくれると。") +
 sl("[[9:My son, who is ten years old, / practices baseball every weekend / with me.]]", "10歳の息子は、 / 毎週末野球を練習する / 私といっしょに。") +
 sl("In addition, / he liked watching the skateboarding / at the Tokyo Olympics.", "さらに、 / 彼はスケートボードを見るのが好きだった / 東京オリンピックの。") +
 sl("[[9:Now, / he skateboards in the park / near our house.]] / He wants to do various things.", "今、 / 彼は公園でスケートボードをしている / 家の近くの。 / 彼はいろいろなことをしたがっている。") +
 sl("[[1:I'm not sure / what is good ( D ) him,]] / but I'm glad / he enjoys his life every day.", "私にはわからない / 何が彼（ D ）よいのかは、 / でもうれしい / 彼が毎日の生活を楽しんでいることが。"))

q1 = qcard(1, "問1", "", "（A）〜（D）の語の組み合わせ",
 prob("文中（A）〜（D）に入る語の組み合わせとして最も適切なものを1つ選びなさい。" +
      chl("ア　A. about　B. later　C. by　D. at", "イ　A. of　B. before　C. with　D. about", "ウ　A. about　B. since　C. by　D. in", "エ　A. of　B. after　C. with　D. for")) +
 askline("4つの（　）を1つずつ決める。<b>セットで使う語</b>（be proud of・be covered with・be good for）がならんでいる。") +
 tbl(["（　）", "前後の語", "入る語", "わけ"], [
     [">（A）", "were also proud（A）me", "<b>of</b>", "<b>be proud of ～</b> ＝「～をほこりに思う」"],
     [">（C）", "covered（C）grass", "<b>with</b>", "<b>be covered with ～</b> ＝「～でおおわれている」"],
     [">（B）", "Two years（B）that game", "<b>after</b>", "その試合の2年<b>後</b>に、父がアメリカ行きを伝えた"],
     [">（D）", "what is good（D）him", "<b>for</b>", "<b>be good for ～</b> ＝「～にとってよい」"]]) +
 ans("エ　A. of　B. after　C. with　D. for") +
 miss("イ も A・C は合う。でも B が before（前）だと、1992年より<b>前</b>にアメリカ行きが決まったことになり、話が合わない。good <b>at</b> ～ は「～が得意だ」。"))

q2 = qcard(2, "問2", "", "3か所に共通して入る1語",
 prob("文中3か所の〔　〕に共通して入る1語を書きなさい。ただし解答は小文字で書きなさい。") +
 askline("3つの文<b>すべて</b>に入れて意味が通る1語。「on the〔　〕of September」は<b>日づけ</b>の言い方。") +
 tbl(["本文", "first の意味", "訳"], [
     ["our team got the 〔<b>first</b>〕 prize", "<b>1位の</b>", "私たちのチームは1等賞（優勝）を取った"],
     ["on the 〔<b>first</b>〕 of September", "<b>1日</b>", "9月1日に"],
     ["On my 〔<b>first</b>〕 day at an American school", "<b>はじめての</b>", "アメリカの学校でのはじめての日"]]) +
 steps(["日づけは「the ＋ <b>順番を表す数</b> ＋ of ＋ 月」→ first・second・third …。",
        "決勝戦で取る賞 → <b>first</b> prize（1等賞）。",
        "先生にしょうかいされた日 → <b>first</b> day（最初の日）。"], cap="考え方") +
 ans("first") +
 miss("one と書かない。順番を表すときは <b>first</b>（1番目の）。best は prize には入るが、日づけに使えない。"))

q3 = qcard(3, "問3", "", "下線部(1) 本当に言いたかったこと",
 prob("文中下線部(1)について、ハヤトが父親に言いたかった本当のことは何ですか。最も適切なものを1つ選びなさい。" + chl(
     "ア　アメリカで野球ができることにわくわくしている。", "イ　アメリカでの父親の仕事の成功を心から祈っている。",
     "ウ　英語が得意だからアメリカに行くのは楽しみだ。", "エ　アメリカに行って、日本の友達と離れるのはいやだ。")) +
 askline("Instead of saying <b>that</b>（<b>それ</b>を言う代わりに）。that ＝ 本当の気持ち ＝ <b>前の文</b>。じっさいに言った言葉とくらべる。") +
 tbl(["", "内容"], [
     [">本当の気持ち（that）", "I didn't want to go. ／ I wanted to stay in Japan and go to school with my friends.（行きたくない。日本で友だちと学校に行きたい）"],
     ["じっさいに言ったこと", "I'm excited about playing baseball there.（そこで野球をするのが楽しみだ）"]]) +
 ans("エ　アメリカに行って、日本の友達と離れるのはいやだ。") +
 ox([("ア", "アメリカで野球ができてわくわく", "×", "逆", "これは<b>じっさいに言った</b>ほう（本心ではない）"), ("イ", "父の仕事の成功をいのる", "×", "ない", ""),
     ("ウ", "英語が得意だから楽しみ", "×", "逆", "Can I speak English? Of course not."), ("エ", "日本の友だちとはなれるのはいや", "○", "○", "I didn't want to go. ／ with my friends")], head=("", "選択肢の内容", "", "理由")) +
 miss("ア は本文にそのまま書いてあるのでえらびやすい。問われているのは「<b>言いたかった本当のこと</b>」。父を悲しませないために、本心と反対のことを言った。"))

q4 = qcard(4, "問4", "", "下線部(2) 家が気に入ったわけ",
 prob("文中下線部(2)について、次の英文の質問に対する答えとして最も適切なものを1つ選びなさい。<br>Why did Hayato and his brother like the house?" + chl(
     "ア　Because it was bigger than their house in Japan.", "イ　Because it was near the airport they usually used.",
     "ウ　Because there was a room below the ground.", "エ　Because the big garden had a lot of grass.")) +
 askline("質問：<b>なぜハヤトと兄（弟）はその家が気に入ったのか。</b>　理由は<b>すぐ後ろ</b>の文。") +
 link(4, [("a room below the ground", "地面の下の部屋", "a basement, that is, a room under the ground", "地下室、つまり地面の下の部屋", "＝", "選択肢の言葉", "本文の言葉")], cap="選択肢の言葉 と 本文の言葉 をつなぐ") +
 bub("すぐ後ろに「<b>地下室があった</b>。映画の中でしか見たことがなかった」→ めずらしくて気に入った。") +
 ans("ウ　Because there was a room below the ground.") +
 ox([("ア", "日本の家より大きかったから", "×", "ない", "大きさはくらべていない"),
     ("イ", "いつも使う空港に近かったから", "×", "ない", ""),
     ("ウ", "地面の下に部屋があったから", "○", "○", "There was a basement … I had never seen a basement"),
     ("エ", "大きな庭にしばふがたくさんあったから", "×", "一部", "裏庭は In addition（さらに）とつけ足した話。big とも書いていない")]) +
 miss("エ もまちがいとは言いきれない内容だが、<b>下線部のすぐ後ろ</b>にあり、「見たことがなかった」と特別に説明されているのは地下室。under ＝ below（～の下に）。"))

q5 = qcard(5, "問5", "", "( 3 )：順番に",
 prob("文中（ 3 ）を補うのに最も適切な語句を1つ選びなさい。" + ch("ア　from turn", "イ　in turn", "ウ　on turn", "エ　of turn")) +
 askline("he called the students' names（ 3 ）. → ハヤトは「出席の確認だ」と思った。名前を<b>どのように</b>よんだ？") +
 bub("1人ずつ<b>順番に</b>よんだ → <b>in turn</b> ＝「順番に」。turn は名詞で「順番」（It's your turn. ＝ きみの番だ）。") +
 ans("イ　in turn") +
 ox([("ア", "―", "×", "ない", "この形では使わない"), ("イ", "順番に", "○", "○", "出席の確認のように1人ずつ"),
     ("ウ", "―", "×", "ない", "この形では使わない"), ("エ", "―", "×", "ない", "この形では使わない")], head=("", "意味", "", "理由")) +
 miss("前置詞だけがちがう問題は、<b>まとまりで覚えているか</b>が問われる。in turn（順番に）・by turns（かわるがわる）。"))

q6 = qcard(6, "問6", "", "下線部(4) 何をするべきだったか",
 prob("文中下線部(4)について、次の英文の質問に対する答えとして最も適切なものを1つ選びなさい。<br>What did he have to do?" + chl(
     "ア　He had to answer about his lunch.", 'イ　He had to say, "No" instead of, "Yes."',
     "ウ　At first, he had to introduce himself.", "エ　He had to understand Mrs. White's words.")) +
 askline("質問：<b>彼は何をしなければならなかったのか。</b>　ハヤトは Yes と答えて笑われた。ほかの生徒は何と答えていた？") +
 tbl(["生徒の答え", "意味"], [
     ["Cold", "家から昼食を持ってきた。<b>牛乳がいる</b>"],
     ["Hot", "食堂で<b>温かい昼食を買う</b>"],
     ["Nothing", "家から昼食を持ってきた。<b>牛乳はいらない</b>"]]) +
 bub("先生は出席ではなく<b>昼食をどうするか</b>を聞いていた → 名前をよばれたら、<b>昼食について</b>答えるべきだった。") +
 ans("ア　He had to answer about his lunch.") +
 ox([("ア", "昼食について答えなければならなかった", "○", "○", "they were talking about lunch"),
     ("イ", "Yes の代わりに No と言わなければならなかった", "×", "ない", "答えは Cold・Hot・Nothing"),
     ("ウ", "まず自己しょうかいをしなければならなかった", "×", "ない", "しょうかいは先生がした"),
     ("エ", "ホワイト先生の言葉を理解しなければならなかった", "×", "一部", "「何を」答えるべきだったかの説明になっていない")]) +
 miss("答えは下線部より<b>ずっと後ろ</b>（A few hours later, I found out ～）にある。下線部の近くだけで決めない。"))

q7 = qcard(7, "問7", "", "並べかえ：advise ＋ 人 ＋ to ～",
 prob("文中下線部(5)の（　）内の語を並べかえて文意の通る英文を作り、5番目にくる語の記号を書きなさい。<br>John ( ア. me ／ イ. something ／ ウ. advised ／ エ. try ／ オ. new ／ カ. to ).") +
 askline("直前でジョンは「ほかのクラブを楽しめるよ」と言った。「（人）に～するように<b>助言する</b>」＝ <b>advise ＋ 人 ＋ to ＋ 動詞の原形</b>。") +
 steps(["<b>advised me to try</b>（私に、ためすように助言した）。", "何を？ → <b>something new</b>（何か新しいこと）。something は形容詞を<b>後ろ</b>に置く。"], cap="並べ方") +
 chunks([("John", "主語", 0), ("advised", "①", 1), ("me", "②", 2), ("to", "③", 3), ("try", "④", 3), ("something", "⑤", 4), ("new.", "⑥", 1)]) +
 note("John advised me to try something new.（ジョンは私に、何か新しいことをためすように助言した。）") +
 ans("イ　something（5番目）") +
 miss("new something とはならべない。tell・ask・want・advise は、どれも「動詞 ＋ 人 ＋ to ～」の形で使う。"))

q8 = qcard(8, "問8", "", "日本に帰った年（計算）",
 prob("文中下線部(6)について、ハヤトはいつ日本に帰国しましたか。1つ選びなさい。" + ch("ア　1998年", "イ　2000年", "ウ　2002年", "エ　2004年")) +
 askline("本文に書いてある年は<b>1992年</b>だけ。そこから「何年後」をたしていく。") +
 tbl(["本文", "わかること"], [
     ["the final game of a competition in <b>1992</b>", "大会で優勝したのは 1992年"],
     ["<b>Two years after</b> that game … leave Japan by the end of summer", "その2年後にアメリカへ → 1992 ＋ 2 ＝ <b>1994年</b>"],
     ["I stayed in America for <b>eight years</b>", "アメリカに8年間いた"]]) +
 steps(["アメリカに行った年：1992 ＋ 2 ＝ <b>1994</b>（年）。", "帰国した年：1994 ＋ 8 ＝ <b>2002</b>（年）。"], cap="計算") +
 ans("ウ　2002年") +
 miss("イ 2000年は 1992 ＋ 8 で、「2年後」をたし忘れたもの。問1の（B）を after にできていないと、この問題も解けない。"))

q9 = qcard(9, "問9", "", "本文の内容と合うものを2つ",
 prob("本文の内容と一致するものを2つ選びなさい。" + chl(
     "ア　Hayato's team won the championship in 1992, because he played well.", "イ　Hayato got excited when his father told him about going to America.",
     "ウ　Hayato's friend John picked up Hayato and his family at Chicago's airport.", "エ　If a student said 'nothing', he or she didn't need a hot lunch or milk.",
     "オ　It was hard for Hayato to make friends, but he enjoyed skateboarding.", "カ　In America, all students must join three different clubs every season.",
     "キ　Hayato's son really enjoys playing baseball and skateboarding at school.")) +
 askline("選択肢を1つずつ、本文の同じ場面とくらべる。<b>だれが</b>したことかに注意。") +
 ans("ア・エ") +
 ox([("ア", "ハヤトのチームは1992年に優勝した。彼がよいプレーをしたからだ", "○", "○", "got the first prize … in 1992 ／ you are a good baseball player"),
     ("イ", "アメリカ行きを聞いてハヤトはわくわくした", "×", "逆", "I was shocked ／ I didn't want to go"),
     ("ウ", "友だちのジョンが空港にむかえに来た", "×", "人", "むかえたのは<b>父の同僚</b>"),
     ("エ", "nothing と言った生徒は、温かい昼食も牛乳もいらなかった", "○", "○", "brought their lunch and didn't need any milk"),
     ("オ", "友だちを作るのは大変だったが、スケートボードを楽しんだ", "×", "逆", "I soon made friends。スケートボードは<b>息子</b>"),
     ("カ", "アメリカでは全員が季節ごとに3つのクラブに入らなければならない", "×", "言いすぎ", "we <b>can</b> join（入ることが<b>できる</b>）"),
     ("キ", "息子は学校で野球とスケートボードを楽しんでいる", "×", "一部", "野球は父と週末に、スケートボードは<b>公園</b>で")]) +
 miss("ア の「彼がよいプレーをしたから」は本文にはっきりとは書かれていない。ただ、監督にほめられる選手だったことと合い、ほかの5つは本文とはっきりちがうので、ア と エ をえらぶ。"))

D1 = {"n": 1, "title": "長文読解（アメリカでの学校生活）", "pt": "", "head": INTROL + ASK + W + P, "qs": [q1, q2, q3, q4, q5, q6, q7, q8, q9]}
