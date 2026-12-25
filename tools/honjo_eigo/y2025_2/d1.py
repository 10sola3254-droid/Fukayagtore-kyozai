# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "3か所の〔　〕に共通して入る1語", "時間を気にして<b>見る</b>もの"),
    (2, "（A）〜（D）に入る語の組み合わせ", "（　）の<b>前後</b>の語"),
    (3, "下線部(1) racing back の内容", "思い出が<b>一気に</b>もどってくる"),
    (4, "並べかえ（6番目）", "want ＋ 人 ＋ to ～ ／ something ＋ 形容詞"),
    (5, "下線部(3) 先生の笑顔が消えたわけ", "直前のタイキの言葉"),
    (6, "作ってから食べるまでの日数", "<b>11月15日</b>・<b>5日後</b>・<b>クリスマス当日</b>"),
    (7, "( 5 ) に入る語句", "記者は<b>もうすぐ</b>来る"),
    (8, "下線部(6) Perfect の意味", "直前に何が届いた？"),
    (9, "本文と合うものを2つ", "選択肢を1つずつ本文とくらべる"),
])

W = words([
    ("wake up to ～", "<b>ウェ</b>イク <b>ア</b>ップ", "～で目を覚ます"), ("realize", "<b>リ</b>ーアライズ", "気づく"),
    ("turn over ～", "<b>タ</b>ーン <b>オ</b>ウヴァ", "～をめくる"), ("out loud", "アウト <b>ラ</b>ウド", "声に出して"),
    ("interview", "<b>イ</b>ンタヴュー", "インタビュー（する）"), ("local", "<b>ロ</b>ウカル", "地元の"),
    ("memory", "<b>メ</b>モリィ", "思い出"), ("sister school", "<b>シ</b>スタァ ス<b>ク</b>ール", "姉妹校"),
    ("host", "<b>ホ</b>ウスト", "（客として）受け入れる"), ("admit", "アド<b>ミ</b>ット", "みとめる"),
    ("nervous", "<b>ナ</b>ーヴァス", "緊張して"), ("at the beginning", "ビ<b>ギ</b>ニング", "はじめは"),
    ("exchange", "イクス<b>チェ</b>インヂ", "交流・交換"), ("well-known", "<b>ウェ</b>ル<b>ノ</b>ウン", "よく知られた"),
    ("strict", "スト<b>リ</b>クト", "きびしい"), ("keep an eye on ～", "<b>キ</b>ープ アン <b>ア</b>イ", "～から目をはなさない"),
    ("break", "ブ<b>レ</b>イク", "休み時間"), ("put up one's hand", "<b>プ</b>ット <b>ア</b>ップ", "手を挙げる"),
    ("topic", "<b>タ</b>ピック", "話題"), ("disappear", "ディサ<b>ピ</b>ア", "消える"),
    ("traditional", "トラ<b>ディ</b>ショナル", "伝統的な"), ("experience", "イクス<b>ピ</b>アリエンス", "経験する"),
    ("research", "リ<b>サ</b>ーチ", "調べる"), ("confused", "コン<b>フュ</b>ーズド", "混乱した"),
    ("explain", "イクスプ<b>レ</b>イン", "説明する"), ("include", "インク<b>ル</b>ード", "ふくむ"),
    ("recipe", "<b>レ</b>サピ", "作り方（レシピ）"), ("decide to ～", "ディ<b>サ</b>イド", "～することに決める"),
    ("imagine", "イ<b>マ</b>ヂン", "想像する"), ("mix", "<b>ミ</b>ックス", "まぜる"),
    ("any minute", "<b>エ</b>ニィ <b>ミ</b>ニット", "今すぐにでも"), ("survey", "<b>サ</b>ーヴェイ", "調査"),
    ("a couple of ～", "ア <b>カ</b>プル オヴ", "2、3の～"), ("decorate", "<b>デ</b>コレイト", "かざる"),
])

P = passage("本文（イギリス旅行と新聞のインタビュー）",
 para("第1段落：雨の朝、インタビューの日") +
 sl("[[6:I woke up / to the sound of rain / hitting my bedroom window.]]", "私は目を覚ました / 雨の音で / 寝室の窓をたたく。") +
 sl("On such days / I always want to stay in bed, / [[1:but as I looked at my 〔　　〕 / I realized / it was time to get up.]]", "そんな日は / いつもベッドにいたい、 / でも自分の〔　　〕を見たとき / 気づいた / 起きる時間だと。") +
 sl("[[2:I turned ( A ) the calendar on the wall]] / to my favorite month of the year.", "私は壁のカレンダーを（ A ） / 1年でいちばん好きな月にした。") +
 sl("[[6:Christmas, the winter holidays, and my birthday / were coming soon.]]", "クリスマス、冬休み、私の誕生日が / もうすぐだった。") +
 sl('"What an exciting month," / I said out loud.', "「なんてわくわくする月だろう」と / 私は声に出して言った。") +
 sl("[[3:Then I remembered / I will be interviewed / by the local newspaper today, / and memories of my trip to England / came <u>(1)racing back</u>.]]", "そのとき思い出した / インタビューされることを / 今日地元の新聞に、 / そしてイギリス旅行の思い出が / <u>(1)</u>。") +
 para("第2段落：姉妹校との交流") +
 sl("[[9:In August, / 30 students from our sister school / visited Japan / for six days.]]", "8月に、 / 姉妹校の生徒30人が / 日本を訪れた / 6日間。") +
 sl("My family hosted David, / a 16-year-old boy.", "私の家族はデイビッドを受け入れた、 / 16歳の男の子の。") +
 sl("[[9:Then, in November, / 20 students from my school / visited David's school in England / for eleven days.]]", "それから11月に、 / 私の学校の生徒20人が / イギリスのデイビッドの学校を訪れた / 11日間。") +
 sl("We had a lot of fun together, / but I have to admit / [[2:I was nervous ( B ) the beginning.]]", "私たちはいっしょにとても楽しんだ、 / でもみとめなければならない / （ B ）は緊張していたと。") +
 sl("[[9:Also, / for more than half the days / we were in England / the weather was like today.]]", "また、 / 半分より多くの日は / 私たちがイギリスにいた / 天気は今日のよう（＝雨）だった。") +
 para("第3段落：時間にきびしい関口先生") +
 sl("Mr. Sekiguchi was the leader / of the exchange trip, / and he chose three students / for the interview.", "関口先生はリーダーだった / 交流旅行の、 / そして3人の生徒をえらんだ / インタビューのために。") +
 sl("He is a nice man, / but he is well-known / for being strict about time.", "先生はいい人だ、 / でもよく知られている / 時間にきびしいことで。") +
 sl("[[1:Therefore, / I kept an eye on my 〔　　〕 / and arrived at his classroom / five minutes early.]]", "だから、 / 私は自分の〔　　〕から目をはなさず / 先生の教室に着いた / 5分早く。") +
 para("第4段落：何について話すか") +
 sl('Mr. Sekiguchi said, / "Let\'s get started.', "関口先生は言った、 / 「始めよう。") +
 sl('[[4:I <u>(2)( talk ／ want ／ interesting ／ something ／ you ／ about ／ to )</u>."]]', "私は <u>(2)（　並べかえ　）</u>。」") +
 sl('Hearing that, / Atsuko said, / "I want to tell people / about morning tea at British schools.', "それを聞いて、 / アツコは言った、 / 「みんなに伝えたいです / イギリスの学校のモーニングティーについて。") +
 sl('[[9:It\'s a 20-minute break / when students can eat snacks and play."]]', "それは20分の休み時間です / 生徒がおやつを食べたり遊んだりできる。」") +
 sl("Before I could say anything, / [[2:Haruki put ( C ) his hand]] / and said, / \"I choose English football / as my topic.\"", "私が何か言う前に、 / ハルキが手を（ C ） / 言った、 / 「ぼくはイギリスのサッカーをえらびます / 話題として。」") +
 sl('Mr. Sekiguchi looked happy / and said, / "These are good ideas. / Now, what about you, Taiki?"', "関口先生はうれしそうに / 言った、 / 「いい考えだ。 / さて、きみはどうだい、タイキ？」") +
 sl("[[5:I had wanted to choose sports, / so I said, / \"I'm still thinking.\"]]", "私はスポーツをえらびたかった、 / だから言った、 / 「まだ考えています。」") +
 sl("[[5:<u>(3)Mr. Sekiguchi's smile disappeared.</u>]]", "<u>(3)関口先生の笑顔が消えた。</u>") +
 sl('[[5:"We have to finish the interviews today," / he said.]]', "「インタビューは今日終わらせないといけないんだ」と / 先生は言った。") +
 sl('"Okay, / I will talk about traditional English Christmas cake," / I said.', "「わかりました、 / イギリスの伝統的なクリスマスケーキについて話します」と / 私は言った。") +
 sl('"Taiki, / you should choose something you experienced / when you were in England, / not something you researched," / said Mr. Sekiguchi.', "「タイキ、 / きみが経験したことをえらぶべきだ / イギリスにいたときに、 / 調べたことではなく」と / 関口先生は言った。") +
 sl('"But I did experience it! / My host mother made a Christmas cake / when I was staying at her house," / I said.', "「でも本当に経験したんです！ / ホストマザーがクリスマスケーキを作りました / 私が家にとまっていたときに」と / 私は言った。") +
 sl('[[9:Mr. Sekiguchi was confused, / and said, / "Taiki, I don\'t understand. / Explain what you mean."]]', "関口先生は混乱して、 / 言った、 / 「タイキ、わからないよ。 / どういう意味か説明しなさい。」") +
 para("第5段落：ホストマザーとケーキ作り") +
 sl("I told Mr. Sekiguchi everything / my host mother taught me.", "私は関口先生にすべて話した / ホストマザーが教えてくれたことを。") +
 sl('I said, / "England\'s traditional Christmas cake / is a fruitcake.', "私は言った、 / 「イギリスの伝統的なクリスマスケーキは / フルーツケーキです。") +
 sl("It includes many kinds of dried fruit, / [[6:and it can be made six weeks / before being eaten on Christmas Day.]]", "たくさんの種類のドライフルーツが入っていて、 / 6週間前に作ることができます / クリスマス当日に食べられる。") +
 sl("There are different recipes, / and some include alcohol.", "いろいろな作り方があり、 / お酒が入っているものもあります。") +
 sl("[[6:Every year / my host mother makes her <u>(4)Christmas cake</u> / on November 15th.]]", "毎年 / ホストマザーは<u>(4)クリスマスケーキ</u>を作ります / 11月15日に。") +
 sl("However, / because I was going to stay with them, / she decided to wait / so we could make it together.", "でも、 / 私がとまりに来ることになっていたので、 / 待つことにしました / いっしょに作れるように。") +
 sl("[[6:We made it five days later,]] / and it was harder / than I imagined.", "私たちは5日後にそれを作り、 / それは大変でした / 想像したより。") +
 sl("[[1:I didn't just 〔　　〕 her, / I helped mix it.]]", "私は彼女をただ〔　　〕だけではなく、 / まぜるのを手伝いました。") +
 sl('In fact, / there was so much dried fruit / that mixing it made my arms tired."', "じっさい、 / ドライフルーツがとても多くて / まぜると腕がつかれました。」") +
 sl('"Excellent, excellent," / shouted Mr. Sekiguchi. / "This is perfect for the newspaper.', "「すばらしい、すばらしい」と / 関口先生はさけんだ。 / 「これは新聞にぴったりだ。") +
 sl('[[7:The interviewers will be here ( 5 ). / Do your best," / he said.]]', "記者の人たちは（ 5 ）ここに来るよ。 / がんばって」と / 先生は言った。") +
 para("第6段落：日本のクリスマスケーキを調べる") +
 sl("While I was waiting to be interviewed, / I used my smartphone / to research Christmas cakes in Japan.", "インタビューを待っている間、 / 私はスマートフォンを使った / 日本のクリスマスケーキを調べるために。") +
 sl("[[9:They were first sold in 1910, / but they became popular / twelve years later.]]", "それは1910年にはじめて売られた、 / でも人気になったのは / 12年後だった。") +
 sl("[[9:Now, / people like to eat strawberry sponge cake / at Christmas.]]", "今、 / 人びとはいちごのスポンジケーキを食べるのが好きだ / クリスマスに。") +
 sl("Most Japanese people eat Christmas cake / on Christmas Eve.", "ほとんどの日本人はクリスマスケーキを食べる / クリスマスイブに。") +
 sl("[[2:A survey ( D ) a news program shows]] / that eating Christmas cake / is becoming more popular every year, / [[9:for people of all ages.]]", "ニュース番組（ D ）調査は示している / クリスマスケーキを食べることが / 毎年人気になっていると、 / すべての年代の人に。") +
 para("第7段落：デイビッドから写真が届く") +
 sl("[[8:Two minutes later, / I got a message from David.]]", "2分後、 / デイビッドからメッセージが届いた。") +
 sl("[[8:He sent me a couple of photos / of their Christmas cake.]]", "彼は2、3枚の写真を送ってくれた / 彼らのクリスマスケーキの。") +
 sl("His mother decorated it / with a green ribbon and two model snowmen.", "お母さんがそれをかざっていた / 緑のリボンと2つの雪だるまの人形で。") +
 sl('[[8:<u>(6)"Perfect,"</u> / I said out loud. / "I\'ll use these photos / for the newspaper."]]', "<u>(6)「かんぺきだ」</u>と / 私は声に出して言った。 / 「この写真を使おう / 新聞に。」") +
 sl('Just then, / the interviewer entered the room / and said, / "Hello, / please tell me about your trip to England."', "ちょうどそのとき、 / 記者が部屋に入ってきて / 言った、 / 「こんにちは、 / イギリス旅行について教えてください。」") +
 sl("I started from the beginning.", "私ははじめから話し始めた。"))

q1 = qcard(1, "問1", "", "3か所に共通して入る1語",
 prob("文中3か所の〔　〕に共通して入る1語を書きなさい。ただし解答は小文字で書きなさい。") +
 askline("3つの文<b>すべて</b>に入れて意味が通る1語。1つ目と2つ目は「私の〔　〕」（名詞）、3つ目は「〔　〕her」（動詞）。") +
 tbl(["本文", "watch の意味", "訳"], [
     ["as I looked at my 〔<b>watch</b>〕 I realized it was time to get up", "<b>腕時計</b>（名詞）", "腕時計を見て、起きる時間だと気づいた"],
     ["I kept an eye on my 〔<b>watch</b>〕 and arrived … five minutes early", "<b>腕時計</b>（名詞）", "腕時計から目をはなさず、5分早く着いた"],
     ["I didn't just 〔<b>watch</b>〕 her, I helped mix it", "<b>見る</b>（動詞）", "ただ見ていただけではなく、まぜるのを手伝った"]]) +
 steps(["1つ目・2つ目は<b>時間</b>の話（起きる時間／5分早く着く）→ 時間を知るために見るもの。",
        "3つ目は didn't の後ろなので<b>動詞の原形</b>。「見ているだけではなく、手伝った」。",
        "名詞でも動詞でも使える語 → <b>watch</b>（腕時計／じっと見る）。"], cap="考え方") +
 ans("watch") +
 miss("clock（置き時計・かけ時計）は動詞として使えないので、3つ目に入らない。1つの語に<b>名詞と動詞の2つの使い方</b>があることに気づく。"))

q2 = qcard(2, "問2", "", "（A）〜（D）の語の組み合わせ",
 prob("文中（A）〜（D）に入る語の組み合わせとして最も適切なものを1つ選びなさい。" +
      chl("ア　A. under　B. in　C. up　D. from", "イ　A. to　B. for　C. down　D. to", "ウ　A. on　B. in　C. out　D. with", "エ　A. over　B. at　C. up　D. by")) +
 askline("4つの（　）を1つずつ決める。<b>セットで使う語</b>（at the beginning・put up）から決めると早い。") +
 tbl(["（　）", "前後の語", "入る語", "わけ"], [
     [">（B）", "nervous（B）the beginning", "<b>at</b>", "<b>at the beginning</b> ＝「はじめは」。エ だけ"],
     [">（C）", "put（C）his hand", "<b>up</b>", "<b>put up one's hand</b> ＝「手を挙げる」"],
     [">（A）", "turned（A）the calendar", "<b>over</b>", "<b>turn over</b> ＝「めくる」。カレンダーをめくって次の月にする"],
     [">（D）", "A survey（D）a news program", "<b>by</b>", "ニュース番組<b>による</b>調査。by ＝「～による」"]]) +
 ans("エ　A. over　B. at　C. up　D. by") +
 miss("「はじめは」は <b>in</b> the beginning とも言うが、ア・ウ は A と D が合わない。4つ<b>すべて</b>が合うものをえらぶ。"))

q3 = qcard(3, "問3", "", "下線部(1) racing back の内容",
 prob("文中下線部(1)の表す内容として最も適切なものを1つ選びなさい。" + chl(
     "ア　とても楽しい時間を過ごしたので、いろいろな経験を全て思い出した。", "イ　イギリスでの時間はとても早く過ぎて、まるでレースをしているようだった。",
     "ウ　クリスマスと誕生日を祝うために急いで日本に戻らなければならなかった。", "エ　できるだけ早くイギリスに戻るために、急いでこの面接を終えたかった。")) +
 askline("come racing back の<b>主語</b>は memories of my trip to England（イギリス旅行の<b>思い出</b>）。もどってきたのは「人」ではない。") +
 chunks([("memories of my trip", "旅行の思い出が", 1), ("came", "やって来た", 2), ("racing", "競走するように速く", 4), ("back", "もどって", 3)]) +
 bub("思い出が、<b>競走するような速さで</b>頭の中にもどってきた ＝ いろいろな思い出が<b>一気によみがえった</b>。") +
 ans("ア　とても楽しい時間を過ごしたので、いろいろな経験を全て思い出した。") +
 ox([("ア", "いろいろな経験を思い出した", "○", "○", "思い出がもどる ＝ 思い出した"), ("イ", "時間がレースのように早く過ぎた", "×", "ない", "race（レース）の字からのひっかけ。時間の話ではない"),
     ("ウ", "急いで日本にもどった", "×", "ない", "もどったのは<b>思い出</b>。筆者ではない"), ("エ", "早くイギリスにもどりたい", "×", "ない", "そうは書いていない")], head=("", "選択肢の内容", "", "理由")) +
 miss("下線部だけを見て「レース」「もどる」と訳さない。<b>何が</b>もどってきたのか（主語）を前から確かめる。"))

q4 = qcard(4, "問4", "", "並べかえ：want ＋ 人 ＋ to ～ ／ something ＋ 形容詞",
 prob("文中下線部(2)の（　）内の語を並べかえて文意の通る英文を作り、6番目にくる語の記号を書きなさい。<br>I ( ア. talk ／ イ. want ／ ウ. interesting ／ エ. something ／ オ. you ／ カ. about ／ キ. to ).") +
 askline("先生が生徒に言った言葉。「きみたちに～<b>してほしい</b>」＝ <b>want ＋ 人 ＋ to ＋ 動詞の原形</b>。") +
 steps(["<b>want you to talk</b>（きみたちに話してほしい）。",
        "何について？ → talk <b>about</b> ～（～について話す）。",
        "「何かおもしろいこと」＝ <b>something interesting</b>。something は形容詞を<b>後ろ</b>に置く。"], cap="並べ方") +
 chunks([("I", "主語", 0), ("want", "①", 1), ("you", "②", 2), ("to", "③", 3), ("talk", "④", 3), ("about", "⑤", 2), ("something", "⑥", 4), ("interesting.", "⑦", 1)]) +
 note("I want you to talk about something interesting.（きみたちに、何かおもしろいことについて話してほしい。）") +
 ans("エ　something（6番目）") +
 miss("interesting something とはならべない。something・anything・nothing は <b>something ＋ 形容詞</b>の順。I want to talk ～ とすると「<b>私が</b>話したい」になり、you があまる。"))

q5 = qcard(5, "問5", "", "下線部(3) 先生の笑顔が消えたわけ",
 prob("文中下線部(3)について、次の英文の質問に対する答えとして最も適切なものを1つ選びなさい。<br>Why did Mr. Sekiguchi's smile disappear?" + chl(
     "ア　He was sad because he could not travel to England with Taiki.", "イ　He was sad because he wanted to play football after school.",
     "ウ　He was angry because Taiki hadn't decided on an idea.", "エ　He was angry because he could not finish the exchange trip.")) +
 askline("質問：<b>なぜ関口先生の笑顔は消えたのか。</b>　下線部の<b>直前</b>と<b>直後</b>を読む。") +
 steps(["直前：タイキ「<b>I'm still thinking.</b>（まだ考えています）」→ 話題が<b>決まっていない</b>。",
        "直後：先生「<b>We have to finish the interviews today.</b>（今日終わらせないといけない）」→ 先生は時間にきびしい人。",
        "→ まだ決めていないタイキに、<b>おこった（こまった）</b>。"], cap="前後を読む") +
 link(5, [("hadn't decided on an idea", "考えを決めていなかった", "I'm still thinking.", "まだ考えています", "＝", "選択肢の言葉", "本文の言葉")], cap="選択肢の言葉 と 本文の言葉 をつなぐ") +
 ans("ウ　He was angry because Taiki hadn't decided on an idea.") +
 ox([("ア", "タイキとイギリスに行けなくて悲しかった", "×", "ない", "先生は旅行のリーダー"),
     ("イ", "放課後にサッカーをしたくて悲しかった", "×", "ない", "サッカーはハルキの話題"),
     ("ウ", "タイキが考えを決めていなくておこった", "○", "○", "I'm still thinking."),
     ("エ", "交流旅行を終えられなくておこった", "×", "一部", "終わらせたいのは<b>インタビュー</b>（the interviews）")]) +
 miss("エ は finish という本文の語を使ったひっかけ。<b>何を</b>終わらせるのかを確かめる。decide on ～ ＝「～に決める」。"))

q6 = qcard(6, "問6", "", "作ってから食べるまでの日数（計算）",
 prob("文中下線部(4)について、今年はデイビッドのお母さんがクリスマスケーキを作ってから食べるまでは何日ですか。1つ選びなさい。" + ch("ア　34日", "イ　35日", "ウ　36日", "エ　42日")) +
 askline("「<b>今年は</b>」に注意。作った日と食べる日を、本文からひろって数える。") +
 tbl(["本文", "わかること"], [
     ["Every year … on <b>November 15th</b>", "毎年は 11月15日に作る"],
     ["We made it <b>five days later</b>", "今年は5日おくれ → 15 ＋ 5 ＝ <b>11月20日</b>に作った"],
     ["eaten on <b>Christmas Day</b>", "食べるのは<b>12月25日</b>"]]) +
 steps(["11月は30日まで。11月20日 → 11月30日は 30 − 20 ＝ <b>10日</b>。",
        "12月1日 → 12月25日は <b>25日</b>。",
        "10 ＋ 25 ＝ <b>35日</b>。"], cap="計算") +
 ans("イ　35日") +
 miss("エ の42日は six weeks（6週間 ＝ 7 × 6）で、「6週間前に<b>作ることができる</b>」という説明の数字。毎年の11月15日から数えると40日になるが、<b>今年</b>は5日おそい。"))

q7 = qcard(7, "問7", "", "( 5 )：もうすぐ来る",
 prob("文中（ 5 ）を補うのに最も適切な語句を1つ選びなさい。" + ch("ア　any minute", "イ　any hour", "ウ　anyhow", "エ　anywhere")) +
 askline("The interviewers will be here（ 5 ）. Do your best.　→ 記者は<b>いつ</b>来る？") +
 bub("<b>any minute</b> ＝「<b>今すぐにでも・もうすぐ</b>」。どの1分に来てもおかしくない、という決まった言い方。じっさい、すぐあとに記者が部屋に入ってくる。") +
 ans("ア　any minute") +
 ox([("ア", "今すぐにでも", "○", "○", "直後に the interviewer entered the room"), ("イ", "―", "×", "ない", "any hour という言い方はふつうしない"),
     ("ウ", "とにかく・どうにかして", "×", "ない", "時を表さない"), ("エ", "どこでも", "×", "ない", "here（ここに）ともう言っている")], head=("", "意味", "", "理由")) +
 miss("any ～ で始まる語を4つならべた問題。意味を1つずつ日本語にして、文に入れてみる。"))

q8 = qcard(8, "問8", "", "下線部(6) Perfect の意味",
 prob("文中下線部(6)の表す意味として最も適切なものを1つ選びなさい。" + chl(
     "ア　クリスマスケーキはレシピ通りに作れていて、美味しかった。", "イ　それはタイキが今まで見た中で最もおいしそうなケーキだった。",
     "ウ　クリスマスケーキの写真を受け取るタイミングがとても良かった。", "エ　それはデイビッドのホストマザーが作った最高のケーキだった。")) +
 askline("Perfect（かんぺきだ）と言った<b>直前</b>に何が起きた？　<b>直後</b>に何と言っている？") +
 steps(["場面：インタビューを<b>待っている</b>ところ。話題はクリスマスケーキ。",
        "直前：デイビッドから<b>ケーキの写真</b>が届いた。",
        "直後：「<b>この写真を新聞に使おう</b>」→ ちょうどほしい時に、ちょうどいい写真が来た。"], cap="前後を読む") +
 ans("ウ　クリスマスケーキの写真を受け取るタイミングがとても良かった。") +
 ox([("ア", "レシピ通りで、おいしかった", "×", "ない", "写真を見ただけ。食べていない"), ("イ", "今まででいちばんおいしそう", "×", "ない", "「今まででいちばん」とは書いていない"),
     ("ウ", "写真が届くタイミングがよかった", "○", "○", "I'll use these photos for the newspaper."), ("エ", "デイビッドのホストマザーが作った", "×", "人", "作ったのはデイビッドの<b>お母さん</b>（＝タイキのホストマザー）")], head=("", "選択肢の内容", "", "理由")) +
 miss("Perfect を「ケーキがかんぺき」と考えない。すぐ後ろの文（写真を新聞に使う）が、Perfect と言った理由。"))

q9 = qcard(9, "問9", "", "本文の内容と合うものを2つ",
 prob("本文の内容と一致するものを2つ選びなさい。" + chl(
     "ア　30 students from Taiki's school visited David's school in England.", "イ　When Taiki's school visited England, it rained for more than 6 days.",
     "ウ　Morning tea is a twenty-minute break for students to finish their homework.", "エ　In England, fruitcakes are eaten as a dessert only on Christmas day.",
     "オ　Mr. Sekiguchi was confused because Taiki could not explain Christmas cake.", "カ　Christmas cakes with strawberries were not popular in Japan until 1922.",
     "キ　The survey showed that only young people like to eat Christmas cake.")) +
 askline("選択肢を1つずつ、本文の同じ場面とくらべる。<b>数字</b>と <b>only</b>（～だけ）に注意。") +
 ans("イ・カ") +
 ox([("ア", "タイキの学校の生徒30人がイギリスの学校を訪れた", "×", "数", "30人は<b>姉妹校から日本へ</b>。タイキの学校からは<b>20人</b>"),
     ("イ", "イギリスにいたとき、6日をこえて雨がふった", "○", "○", "11日間の<b>半分より多く</b>が today（雨）のような天気"),
     ("ウ", "モーニングティーは宿題を終わらせるための20分休み", "×", "一部", "eat snacks and play（おやつを食べて遊ぶ）"),
     ("エ", "イギリスでフルーツケーキはクリスマス当日だけ食べる", "×", "言いすぎ", "only（だけ）とは書いていない"),
     ("オ", "タイキが説明できなかったので先生は混乱した", "×", "理由", "「経験した」という意味がわからなかった。そのあとタイキは説明できた"),
     ("カ", "いちごのクリスマスケーキは1922年まで日本で人気ではなかった", "○", "○", "1910年に発売 → 12年後（1910 ＋ 12 ＝ 1922）に人気"),
     ("キ", "調査では若い人だけがクリスマスケーキを好む", "×", "逆", "for people of <b>all ages</b>（すべての年代）")]) +
 miss("イ：11日の半分は5.5日。それより多いので、雨の日は6日かそれより多い。カ：<b>not ～ until …</b> ＝「…まで～ない（…になってはじめて～）」。"))

D1 = {"n": 1, "title": "長文読解（イギリス旅行と新聞のインタビュー）", "pt": "", "head": INTROL + ASK + W + P, "qs": [q1, q2, q3, q4, q5, q6, q7, q8, q9]}
