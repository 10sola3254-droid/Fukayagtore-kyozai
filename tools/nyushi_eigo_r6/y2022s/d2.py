# -*- coding: utf-8 -*-
from core import *

ASK2 = asklist([
    (1, "Should we（　）him? に4語（ほかに何か作る？）", "答えの Naoto「色紙ともう1つあげよう」"),
    (2, "〔 him / us / everyone / present for / help / will / choose / a good 〕の並べかえ", "help ＋人＋動詞の原形"),
    (3, "Mr. Smith のアドバイス A を2文以上で書く（I think you should ～）", "Ayako「先生の助言が役に立った」・英語を学ぶアドバイス"),
    (4, "本文③と合う文を選ぶ", "Kimmy が音楽の先生にたのむ"),
    (5, "Kimmy が岸先生に会いに行く理由（英語で答える）", "カメラを借りる"),
    (6, "(1) Naoto が「色紙＋1つ」と考える理由 (2) 話し合いで起きたこと", "時間が足りない／花の案と反対"),
    (7, "don't you have（　　）at the school festival ～? に英語を書く", "Mr. Kishi gave me some of them"),
])

W2 = words([
    ("ALT", "エイエルティー", "外国語指導助手"), ("calligraphy", "カリグラフィ", "書道"), ("advice", "アドヴァイス", "助言"),
    ("work", "ワーク", "作品"), ("something else", "サムスィング エルス", "何かほかのもの"), ("wonder ～", "ワンダァ", "～だろうかと思う"),
    ("discussion", "ディスカッション", "話し合い"), ("self-introduction", "セルフイントロダクション", "自己紹介"), ("based on ～", "ベイスト オン", "～に基づけば"),
    ("hobby", "ハビィ", "趣味"), ("take care of ～", "テイク ケア", "～の世話をする"), ("have trouble", "トラブル", "こまる"),
    ("borrow", "バロウ", "借りる"), ("homeroom teacher", "ホウムルーム", "担任の先生"), ("conclusion", "コンクルージョン", "結論"),
    ("come up with ～", "カム アップ", "～を思いつく"), ("prepare", "プリペア", "準備する"), ("let ＋人＋動詞", "レット", "人に～させる"),
])

P1 = passage("本文1 放課後の3人（Naoto・Kimmy・Ayako）",
 sl("Our ALT, Mr. Smith / is going back to Australia.", "ぼくたちの ALT のスミス先生が / オーストラリアに帰ってしまう。", spk="Naoto") +
 sl("He often comes to this calligraphy club. / All the members in our club / like him very much.", "先生はよくこの書道部に来てくれる。 / 部員はみんな / 先生が大好きだ。") +
 sl("He is very nice to us. / He gives us good advice.", "先生はとてもやさしい。 / いい助言をくれるよね。", spk="Kimmy") +
 sl("He helps us a lot. / He loves the calligraphy works we make, too.", "たくさん助けてくれる。 / 私たちが作る書道の作品も大好きだし。", spk="Ayako") +
 sl("Hey, I have an idea. / How about giving him a present?", "ねえ、考えがあるの。 / 先生にプレゼントをあげるのはどう？") +
 sl("That's a good idea! / What should we get for him?", "いい考えだね！ / 何を用意しようか。", spk="Naoto") +
 sl("Let's write messages for him on shikishi. / I think he'll be glad / to read our messages.", "色紙に先生へのメッセージを書こうよ。 / 先生は喜ぶと思うよ / 私たちのメッセージを読んで。", spk="Kimmy") +
 sl("That sounds good. / It's a popular present / and easy to make. / [[1:Should we（　　）him?]]", "いいね。 / 人気のプレゼントだし / 作るのも簡単。 / 先生に（　）すべきかな？", spk="Ayako") +
 sl("[[1:We should give him shikishi {{and one more thing}},]] / but I cannot think of any good ideas / right now.", "色紙と、もう1つ何かをあげるといいね、 / でもいい考えが思いつかない / 今すぐには。", spk="Naoto") +
 sl("I wonder / what he would like.", "どうだろう / 先生は何が好きかな。", spk="Kimmy") +
 sl("Let's tell the other members of our club / about our ideas. / [[2:I think〔 him ／ us ／ everyone ／ present for ／ help ／ will ／ choose ／ a good 〕.]]", "部のほかの部員に話そう / 私たちの考えを。 / （みんなが手伝ってくれる）と思う。", spk="Ayako"))

P2 = passage("本文2 次の日の話し合い（自己紹介シート）",
 sl("So, everyone in our club / wants to give Mr. Smith a present, right?", "じゃあ、部員みんなが / スミス先生にプレゼントをあげたいんだよね。", spk="Naoto") +
 sl("Yes, we talked about plans for a present / during the club meeting yesterday, / but we couldn't decide / what to give him / as a present with the shikishi.", "うん、プレゼントの計画について話したよ / きのうの部のミーティングで、 / でも決められなかった / 何をあげるか / 色紙といっしょのプレゼントとして。", spk="Ayako") +
 sl("Then, we need to think of a good plan.", "それなら、いい計画を考えないとね。", spk="Kimmy") +
 sl("After we talked in the club meeting, / one of the club members gave me / Mr. Smith's self-introduction sheet.", "ミーティングで話したあと、 / 部員の1人がくれたんだ / スミス先生の自己紹介シートを。", spk="Naoto") +
 sl("Mr. Smith gave it to all the students / in his first English class.", "先生が全員にくばったものだよ / 最初の英語の授業で。") +
 sl("I think it'll help. / Let's look for ideas on the sheet. / It's better to give him something / he is interested in.", "役に立つと思う。 / シートでアイデアをさがそう。 / 先生に何かをあげるほうがいい / 先生が興味のあるものを。") +
 sl("That's a good idea. / Oh, look at this. / [[3:His advice really helped me.]]", "いい考えね。 / あ、これを見て。 / 先生の助言は本当に役に立ったわ。", spk="Ayako") +
 sl("[[3:Yes, your English is much better now!]]", "うん、あなたの英語は今ずっと上手になったよね！", spk="Kimmy") +
 sl("[[6:Based on this sheet, / how about giving him {{flowers}}, too?]] / I'm sure he'll like them.", "このシートに基づけば、 / 花もあげるのはどう？ / きっと気に入ってくれるよ。", spk="Naoto") +
 sl("[[6:I don't think that's a good idea.]] / I think there are rules / for taking flowers or plants / out of the country.", "それはいい考えではないと思う。 / 規則があると思う / 花や植物を持ち出すことには / 国の外へ。", spk="Kimmy") +
 sl("Oh, you mean / that he cannot take flowers / from Japan to Australia?", "えっ、つまり / 花を持っていけないってこと？ / 日本からオーストラリアへ。", spk="Naoto") +
 sl("I'm not sure, / but if the flowers we give him / cannot be taken from Japan to Australia, / he may have trouble.", "よくわからないけど、 / もし私たちがあげる花が / 日本からオーストラリアへ持っていけなかったら、 / 先生がこまるかも。", spk="Kimmy") +
 sl("If we give him things / that are too large or heavy, / it'll be hard for him / to carry them to Australia, / so we shouldn't choose things like that.", "もし先生にものをあげて / それが大きすぎたり重すぎたりしたら、 / 先生は大変 / オーストラリアへ運ぶのが、 / だからそういうものは選ばないほうがいい。", spk="Ayako") +
 sl("You're right. / What should we give him instead?", "そうだね。 / かわりに何をあげようか。", spk="Naoto") +
 '<div class="prob" style="background:#fff"><span class="l" style="background:#C07000">Self-Introduction Sheet</span>'
 'Hello, everyone! My name is Timothy Smith. I am from Australia. <span class="mk" style="background:#FFE3EC">My hobby is taking care of flowers.</span> '
 'I like Japanese pop songs. My favorite Japanese foods are sushi and takoyaki. But I do not like the hot weather in Japan very much. '
 'Someday, I want to try calligraphy and kendo.<br><span class="mk" style="background:#E3F0FF">Today, I will give you some advice about learning English. I think you should <b>【 A 】</b> Keep trying! Thank you.</span>'
 '<br><span class="small">（こんにちは。ティモシー・スミスです。オーストラリア出身。趣味は花の世話。日本のポップソングが好き。好きな日本食はすしとたこ焼き。日本の暑さはあまり好きではありません。いつか書道と剣道をやってみたい。今日は英語の学び方について助言します。【A】したほうがいいと思います。がんばり続けて！）</span></div>')

P3 = passage("本文3 話し合いの続き",
 sl("How about singing some songs for him? / Do you know any good Japanese pop songs, Kimmy?", "先生に歌を歌うのはどう？ / いい日本のポップソングを知ってる、キミー？", spk="Ayako") +
 sl("Yes, I do. / I'll think of some Japanese pop songs / we can sing for him.", "うん、知ってる。 / 日本のポップソングを考えておくね / 先生のために歌えるものを。", spk="Kimmy") +
 sl("Thanks. / I'm sure he'll like listening to Japanese pop songs / because he wrote so / on his self-introduction sheet.", "ありがとう。 / きっと日本のポップソングを聞くのが好きだよ / そう書いていたから / 自己紹介シートに。", spk="Naoto") +
 sl("Well, I can play the piano, / so I will play the piano for the songs.", "ええと、私はピアノがひけるから、 / 歌のためにピアノをひくね。", spk="Kimmy") +
 sl("[[4:I think we can use the music classroom at school / if we ask our music teacher, Ms. Fukuda.]]", "学校の音楽室が使えると思う / 音楽の福田先生にたのめば。") +
 sl("[[4:If we choose to sing songs for him, / {{I'll ask her}}.]]", "先生に歌を歌うことに決めたら、 / 私が福田先生にたのむね。") +
 sl("Great. / Well, how about collecting pictures of us / and making a photo album for him?", "いいね。 / それと、ぼくたちの写真を集めて / 先生にアルバムを作るのはどう？", spk="Naoto") +
 sl("That's also a good idea. / We'll have to find a lot of pictures.", "それもいい考えだね。 / 写真をたくさん見つけないとね。", spk="Kimmy") +
 sl("[[5:If we make a photo album, / I can {{borrow a camera}} from my homeroom teacher, Mr. Kishi, / to take new pictures.]]", "もしアルバムを作るなら、 / 担任の岸先生からカメラを借りられる / 新しい写真をとるために。") +
 sl("Oh, I have another idea, too.", "あ、もう1つ考えがあるの。"))

P4 = passage("本文4 結論",
 sl("We can also make some calligraphy works / as a present. / What do you think?", "書道の作品を作ることもできるよ / プレゼントとして。 / どう思う？", spk="Kimmy") +
 sl("Good idea. / I wonder / what words we should write for the works.", "いい考え。 / どうしようかな / 作品にどんな言葉を書けばいいか。", spk="Naoto") +
 sl("So, we have come up with three ideas for presents. / Singing songs for him, / a photo album, / and calligraphy works.", "これでプレゼントの案を3つ思いついたね。 / 先生に歌を歌う、 / 写真のアルバム、 / 書道の作品。", spk="Kimmy") +
 sl("How about giving him the shikishi / and all three of these presents?", "色紙と / この3つのプレゼント全部をあげるのはどう？") +
 sl("[[6:We don't have {{enough time}} / to prepare all of them.]] / We should give him the shikishi and one more present. / Let's choose one of the three.", "時間が足りないよ / 全部準備するには。 / 色紙ともう1つのプレゼントをあげよう。 / 3つの中から1つ選ぼう。", spk="Naoto") +
 sl("OK. / [[5:I think a photo album is the best idea]] / because he can look at it / and remember his time in Japan.", "わかった。 / アルバムがいちばんいい考えだと思う / 先生はそれを見て / 日本での時間を思い出せるから。", spk="Ayako") +
 sl("I agree with you. / [[5:OK, I'll go to see Mr. Kishi later.]] / I hope Mr. Smith will like our presents.", "賛成。 / じゃあ、あとで岸先生に会いに行くね。 / スミス先生がプレゼントを気に入ってくれるといいな。", spk="Kimmy") +
 sl("I hope so, too. / Let's tell the other club members about our plan. / I'm sure they'll like it.", "ぼくもそう願う。 / ほかの部員に計画を話そう。 / きっと気に入ってくれるよ。", spk="Naoto") +
 '<div class="note2">〔注〕work 作品／wonder ～ ～だろうかと思う／discussion 話し合い／self-introduction 自己紹介／based on ～ ～に基づけば／conclusion 結論／come up with ～ ～を思いつく</div>')

q1 = qcard(1, "問1", "3点", "（　）に4語の英語を書く",
 prob("本文1の会話が成り立つように、Should we（　　）him? の（　）に適切な4語の英語を書きなさい。") +
 askline("Ayako「（色紙はいいね）先生に（　）すべき？」→ Naoto「色紙と<b>もう1つ</b>あげよう、でも思いつかない」。") +
 link(1, [("Should we（　）him?", "先生に（　）すべき？", "We should give him shikishi and one more thing", "色紙ともう1つ何かをあげるといい", "←答え", "問題", "本文")]) +
 bub("返事が「<b>もう1つ</b>何か」→ 質問は「先生のために<b>何かほかのもの</b>を作るべき？」＝ make <b>something else</b> for him。") +
 steps([("「作る」＝ make。「何かほかのもの」＝ something else。", chunks([("make", "① 作る", 1), ("something else", "② 何かほかのもの", 2), ("for", "③ ～のために", 3)])),
        "for のあとに him（先生）がつづく → make something else for him。4語になっているか数える。"]) +
 grp(ans("make something else for"), touan("この形で書けば3点", "Should we（ <span class='fill'>make something else for</span> ）him?　<span class='wc'>make(1) something(2) else(3) for(4)＝4語</span>")) +
 gen([("give something else to", "（意味は通るが）", "give him ～ の形なら to は不要。make … for him が自然"), ("make else something for", "something else", "else は something のうしろ")]))

q2 = qcard(2, "問2", "4点", "語句を並べかえる",
 prob("〔　〕内のすべての語句を、本文の流れに合うように、正しい順序に並べかえて書きなさい。<br><span class='en'>I think〔 him / us / everyone / present for / help / will / choose / a good 〕.</span>") +
 askline("「（ほかの部員に話そう）<b>みんながいいプレゼントを選ぶのを手伝ってくれる</b>と思う」の文にする。") +
 steps([("主語は everyone（みんな）。助動詞 will のあとは動詞の原形 help。", chunks([("everyone", "① みんなが", 1), ("will help", "② 手伝ってくれる", 2)])),
        ("help ＋ 人 ＋ 動詞の原形 ＝「人が～するのを手伝う」→ help <b>us choose</b>。", chunks([("us", "③ 私たちが", 3), ("choose", "④ 選ぶのを", 3)])),
        ("何を選ぶ？ → a good present <b>for him</b>（先生へのいいプレゼント）。", chunks([("a good present for him", "⑤ 先生へのいいプレゼント", 4)]))]) +
 grp(ans("everyone will help us choose a good present for him"),
     touan("この形で書けば4点", "I think〔 <span class='fill'>everyone will help us choose a good present for him</span> 〕.")) +
 gen([("everyone will help him choose …", "help us", "選ぶのは私たち。him は最後の for him"), ("help us to choose …", "help us choose", "to はない（語群にない）"), ("will helps", "will help", "will のあとは原形")]))

q3 = qcard(3, "問3", "4点", "アドバイスを2文以上で書く",
 prob("下線部 His advice really helped me. について、Self-Introduction Sheet の空欄 A には、Mr. Smith から生徒へのアドバイスが入ります。あなたならどのようなアドバイスを書きますか。本文2の内容と合うように、I think you should に続けて、2文以上の英文を書きなさい。1文目はアドバイスを1つあげて、2文目以降はその理由が伝わるように書きなさい。") +
 askline("① 英語を学ぶための<b>アドバイス</b>（should のあとは動詞の原形）　② その<b>理由</b>。") +
 link(3, [("アドバイス【A】", "英語の学び方", "His advice really helped me. / your English is much better now!", "助言が役に立った／英語がずっと上手に", "←", "シート", "本文")]) +
 kata(["① I think you should ___talk to people in English___ .",
       "② ___By doing this,___ your English ___will get better___ ."],
      [("talk to people in English. By doing this, your English will get better.", "英語で人と話す。そうすれば英語が上達します。"),
       ("read English books every day. You can learn many new words.", "毎日英語の本を読む。新しい単語をたくさん学べます。"),
       ("listen to English songs. It is fun, so you can keep studying.", "英語の歌を聞く。楽しいので勉強を続けられます。")],
      note="シートは「<b>英語の学び方</b>」のアドバイス。理由は「そうすると何ができるようになるか」を書く。") +
 touan("答え（例）　この形で書けば4点", "I think you should <span class='fill'>talk to people in English.</span><br><span class='fill'>By doing this, your English will get better.</span>") +
 gen([("I think you should talking …", "talk", "should のあとは原形"), ("1文だけ", "2文以上", "アドバイス＋理由の文"), ("英語と関係ないアドバイス", "英語の学び方", "シートの「learning English」に合わせる")]))

q4 = qcard(4, "問4", "3点", "本文3と合う文を選ぶ",
 prob("本文3の内容と合うものを、次のア～エの中から一つ選びなさい。<br><span class='en'>ア Kimmy thinks it is difficult to take a good photo Mr. Smith will like.<br>イ Naoto will ask Mr. Kishi to take pictures because he doesn't have enough pictures for the album.<br>"
      "ウ Ayako wants to practice singing songs, so she told Kimmy to play the piano for practice.<br>エ Kimmy will ask their music teacher to let them use the music classroom if they need.</span>") +
 askline("ア〜エに1つずつ ○× をつける。") +
 link(4, [("Kimmy will ask their music teacher", "キミーが音楽の先生にたのむ", "If we choose to sing songs for him, I'll ask her.", "歌うことに決めたら私がたのむ", "＝", "選択肢エ", "本文"),
          ("to let them use the music classroom", "音楽室を使わせてくれるよう", "we can use the music classroom … if we ask", "たのめば音楽室が使える", "＝", "選択肢エ", "本文")]) +
 ans("エ") +
 ox([("ア", "先生が気に入るいい写真をとるのは難しいとキミーは思う", "×", "話", "そんなことは言っていない"),
     ("イ", "写真が足りないのでナオトが岸先生に撮影をたのむ", "×", "人", "カメラを借りるのはキミー。撮影はたのまない"),
     ("ウ", "アヤコが練習したいのでキミーにピアノをたのんだ", "×", "人", "ピアノはキミーが自分から言った"),
     ("エ", "必要なら音楽の先生に音楽室を使わせてくれるようたのむ", "○", "○", "I'll ask her")]) +
 miss("let ＋人＋動詞の原形＝「人に～させる（許す）」。ask ＋人＋to ～＝「人に～するようたのむ」。"))

q5 = qcard(5, "問5", "4点", "英語の質問に英語で答える",
 prob("本文1～4の内容に関する次の質問に、英語で答えなさい。<br><span class='en'>Why will Kimmy go to see her homeroom teacher, Mr. Kishi, after choosing the present for Mr. Smith?</span>") +
 askline("「プレゼントを選んだあと、キミーが<b>なぜ</b>担任の岸先生に会いに行くのか」。") +
 link(5, [("after choosing the present", "プレゼントを選んだあと", "I think a photo album is the best idea … I'll go to see Mr. Kishi later.", "アルバムに決まった → あとで岸先生に会いに行く", "＝", "問題", "本文4"),
          ("Why … Mr. Kishi?", "なぜ岸先生に？", "I can borrow a camera from my homeroom teacher, Mr. Kishi, to take new pictures.", "新しい写真をとるために岸先生からカメラを借りられる", "←", "問題", "本文3")]) +
 steps(["プレゼントは<b>アルバム</b>に決まった（本文4）。",
        "アルバムを作るなら、岸先生から<b>カメラを借りる</b>と言っていた（本文3）。",
        "Why の質問 → <b>Because</b> she wants to ～. で答える（主語は she）。"]) +
 grp(ans("Because she wants to borrow a camera (from him to take new pictures)."),
     touan("この形で書けば4点", "<span class='fill'>Because she wants to borrow a camera from him to take new pictures.</span>")) +
 gen([("Because I can borrow a camera.", "she", "本文の I は Kimmy → 答えでは she"), ("Because she borrows a camera.", "wants to borrow", "これからすること"), ("To take pictures.", "（カメラを借りる）", "「カメラを借りる」が書かれていないと不十分")]))

q6 = qcard(6, "問6", "各3点", "英文に続くものを選ぶ (1)(2)",
 prob("本文1～4の内容と合うように、次の(1)、(2)の英語に続く最も適切なものを、ア～エの中から一つずつ選びなさい。<br><span class='en'>(1) Naoto thinks the presents should be shikishi and one of the other three ideas because<br>"
      "ア he cannot think of any good ideas right now.　イ it would take too much time to prepare all three presents for Mr. Smith.<br>ウ he has to tell all the club members about his idea.　エ choosing only one of the four presents is enough for Mr. Smith.<br>"
      "(2) During the discussion,<br>ア Naoto came up with the idea of flowers as a present, but Kimmy didn't agree with his idea.<br>"
      "イ Kimmy thought Mr. Smith could make good calligraphy works based on the information written on his self-introduction sheet.<br>ウ Naoto brought Mr. Smith's self-introduction sheet, so Mr. Smith could remember Japan.<br>エ Ayako said calligraphy works from all the club members would be a good present.</span>") +
 askline("(1) 色紙＋1つにする<b>理由</b>　(2) 話し合いの中で<b>本当にあったこと</b>。") +
 link(6, [("(1) it would take too much time to prepare all three", "3つ全部の準備は時間がかかりすぎる", "We don't have enough time to prepare all of them.", "全部準備する時間が足りない", "＝", "選択肢イ", "本文4"),
          ("(2) Naoto came up with flowers, but Kimmy didn't agree", "ナオトが花を提案、キミーは反対", "how about giving him flowers, too? ／ I don't think that's a good idea.", "花もどう？／いい考えではない", "＝", "選択肢ア", "本文2")]) +
 ans("(1) イ　(2) ア") +
 ox([("(1)ア", "今すぐいい考えが思いつかないから", "×", "時", "本文1の言葉。「色紙＋1つ」の理由ではない"),
     ("(1)イ", "3つ全部は準備に時間がかかりすぎるから", "○", "○", "We don't have enough time"),
     ("(1)ウ", "部員全員に考えを話さないといけないから", "×", "話", "理由ではない"),
     ("(1)エ", "4つから1つで十分だから", "×", "ない", "色紙＋1つ（2つあげる）"),
     ("(2)ア", "ナオトが花を提案したが、キミーは反対した", "○", "○", "本文2"),
     ("(2)イ", "キミーは先生がいい書道作品を作れると思った", "×", "話", "シートには「書道をやってみたい」"),
     ("(2)ウ", "ナオトがシートを持ってきたので先生が日本を思い出せた", "×", "話", "思い出せるのはアルバム"),
     ("(2)エ", "アヤコは部員全員の書道作品がいいと言った", "×", "人", "書道はキミーの案。アヤコはアルバム")]) +
 miss("(1)アは本文1にある言葉だが、<b>別の場面</b>のせりふ。選択肢の理由と本文の理由が同じ場面か確かめる。"))

q7 = qcard(7, "問7", "4点", "会話の（　）に英語を書く",
 prob("次は、後日の Kimmy と Naoto の会話です。自然な会話になるように、（　）に適切な英語を書きなさい。<br><span class='en'>Kimmy: I started taking pictures to make the photo album for Mr. Smith. Here are some of them. What do you think?<br>"
      "Naoto: Oh, these are good pictures, but we need more.<br>Kimmy: Hey, don't you have（　　　）at the school festival two years ago? I'm sure Mr. Smith was with us at that time. Didn't Mr. Kishi let you use a camera then?<br>"
      "Naoto: Oh, I remember! After the school festival, Mr. Kishi gave me some of them. I'll look for them at home.</span>") +
 askline("「2年前の文化祭で（　）を持っていない？」→ Naoto「岸先生が<b>そのいくつか</b>（some of them）をくれた」。") +
 kata(["don't you have ( ___the pictures___ ___you took___ ) at the school festival …?"],
      [("the pictures you took", "あなたがとった写真"), ("the pictures you took with a camera", "カメラでとった写真")],
      note="直前に「岸先生がカメラを使わせてくれた」→ Naoto が<b>とった写真</b>。the pictures のあとに〈主語＋動詞〉で説明する（which/that の省略）。") +
 grp(ans("the pictures you took", "pictures you took なども可"),
     touan("この形で書けば4点", "don't you have（ <span class='fill'>the pictures you took</span> ）at the school festival two years ago?")) +
 gen([("pictures you take", "took", "2年前のこと → 過去形"), ("a camera", "the pictures", "あとの some of them は写真（カメラを何台もくれない）")]))

D2 = dict(n=2, title="ALT へのプレゼントを決める話し合い", pt="28点", head=ASK2 + W2 + P1 + P2 + P3 + P4, qs=[q1, q2, q3, q4, q5, q6, q7])
