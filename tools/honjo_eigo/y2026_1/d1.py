# -*- coding: utf-8 -*-
from common import *

ASK = asklist([
    (1, "（A）〜（D）に入る語の組み合わせ", "（　）の<b>前後</b>の語"),
    (2, "下線部(1)の意味", "this way ＝ <b>直前</b>の文"),
    (3, "3か所の〔　〕に共通して入る1語", "3つの文すべてに合う語"),
    (4, "下線部(2) this situation の中身", "<b>直前</b>の文（2つのこと）"),
    (5, "下線部(3)「別人のようだった」の意味", "前後の文（日本語のとき・英語のとき）"),
    (6, "家を出た時刻", "時間の数字を全部ひろう"),
    (7, "並べかえ（4番目）", "have never seen ／ such"),
    (8, "(6) に入るもの", "直前：<b>和菓子</b>のように見えた"),
    (9, "本文と合うものを2つ", "選択肢を1つずつ本文とくらべる"),
])

W = words([
    ("rainy season", "<b>レ</b>イニィ <b>スィ</b>ーズン", "梅雨"), ("include", "インク<b>ルー</b>ド", "含める・入れる"),
    ("last", "<b>ラ</b>スト", "続く（動詞）"), ("dislike", "ディス<b>ラ</b>イク", "きらう"),
    ("opinion", "オ<b>ピ</b>ニョン", "意見・考え"), ("mid-term examination", "<b>ミ</b>ッドターム イグザミ<b>ネ</b>イション", "中間テスト"),
    ("thanks to ～", "<b>サ</b>ンクス トゥ", "～のおかげで"), ("situation", "スィチュ<b>エ</b>イション", "状況"),
    ("in full bloom", "イン フル ブ<b>ルー</b>ム", "満開で"), ("positive", "<b>ポ</b>ズィティヴ", "前向きな"),
    ("look forward to ～ing", "<b>ル</b>ック <b>フォ</b>ーワード", "～するのを楽しみにする"), ("weather forecast", "<b>ウェ</b>ザァ <b>フォ</b>ーキャスト", "天気予報"),
    ("promise", "プ<b>ラ</b>ミス", "約束する"), ("unless", "アン<b>レ</b>ス", "～でない限り"),
    ("necessary", "<b>ネ</b>セサリィ", "必要な"), ("similar to ～", "<b>スィ</b>ミラァ", "～に似ている"),
    ("shake hands", "<b>シェ</b>イク <b>ハ</b>ンズ", "握手する"), ("stare at ～", "ス<b>テ</b>ア", "～をじっと見る"),
    ("rude", "<b>ルー</b>ド", "失礼な"), ("realize", "<b>リー</b>アライズ", "気づく"),
    ("depend on ～", "ディ<b>ペ</b>ンド", "～による・～しだいだ"), ("apologize", "ア<b>ポ</b>ロヂャイズ", "あやまる"),
    ("exist", "イグ<b>ズィ</b>スト", "存在する・ある"), ("reason", "<b>リー</b>ズン", "理由・わけ"),
])

P = passage("本文（梅雨と鎌倉 ― 母との1日）",
 para("第1段落：日本の季節は5つ") +
 sl("When we talk about Japan's seasons, / most people think / there are four.", "日本の季節について話すとき、 / たいていの人は思う / 4つあると。") +
 sl("In my opinion, / there are five.", "私の考えでは、 / 5つある。") +
 sl("I think / we should include the rainy season.", "私は思う / 梅雨を入れるべきだと。") +
 sl("[[1:It ( A ) lasts / for four to five weeks,]] / from early-June to mid-July.", "それは（A）続く / 4〜5週間 / 6月の初めから7月の中ごろまで。") +
 sl("[[2:However, / it is an important time of the year]] / especially for farmers and rice growers.", "しかし、 / それは1年の中で大切な時期だ / 特に農家や米を作る人にとって。") +
 sl("[[2:(1) I didn't always think this way.]]", "(1) 私はいつもこのように考えていたわけではない。") +
 sl("Like many other people, / [[2:I disliked the rainy season.]]", "ほかの多くの人と同じように、 / 私は梅雨がきらいだった。") +
 sl("Playing tennis in the rain / was not fun.", "雨の中でテニスをするのは / 楽しくなかった。") +
 sl("But my opinion changed / when I visited Kamakura / with my mother.", "でも私の考えは変わった / 鎌倉を訪れたとき / 母と。") +
 para("第2段落：鎌倉へ行くことにした") +
 sl("[[3:My June mid-term examinations were 〔　　〕.]]", "6月の中間テストが〔　　〕。") +
 sl("[[4:There was no tennis practice that Sunday, / and my mother was not working.]]", "その日曜日はテニスの練習がなく、 / 母も仕事がなかった。") +
 sl("[[4:(2) Thanks to this situation,]] / we decided to visit Kamakura / to see hydrangeas in full bloom.", "(2) この状況のおかげで、 / 私たちは鎌倉を訪れることに決めた / 満開のあじさいを見るために。") +
 sl("[[9:\"I hope it doesn't rain / during our day out,\"]] / I said to her / the night before.", "「雨が降らないといいな / お出かけの間」と / 私は母に言った / 前の晩に。") +
 para("第3段落：駅まで・電車の中") +
 sl("My mother is a positive person, / and she was looking forward to / spending some time with me.", "母は前向きな人で、 / 楽しみにしていた / 私と時間をすごすのを。") +
 sl("[[1:( B ) I became a high school student this year,]] / I'm busy / either studying or doing club activities.", "今年高校生になって（B）、 / 私はいそがしい / 勉強か部活動のどちらかで。") +
 sl("That Sunday was a typical June morning.", "その日曜日は、よくある6月の朝だった。") +
 sl("[[3:Dark clouds moved 〔　　〕 the city,]] / and the weather forecast said / it's going to rain later.", "黒い雲が町の〔　　〕を動いていき、 / 天気予報は言っていた / あとで雨が降ると。") +
 sl("[[6:Walking from our house to the local train station / usually took 13 minutes,]] / but we hurried / because of the clouds, / [[6:and it only took us nine.]]",
    "家から地元の駅まで歩くのは / ふつう13分かかった / でも私たちは急いだ / 雲のせいで / そして9分しかかからなかった。") +
 sl("It was perfect timing / [[6:as we caught our train / seven minutes later.]]", "ちょうどよいタイミングだった / 電車に乗れたので / 7分後に。") +
 sl("[[6:The train ride to Kamakura / took two hours and 18 minutes.]]", "鎌倉までの電車は / 2時間18分かかった。") +
 sl("It was almost as interesting / as our time there.", "それは同じくらいおもしろかった / 鎌倉ですごした時間と。") +
 sl("[[9:I promised my mother / I would not use my smartphone]] / unless it was necessary.", "私は母に約束した / スマートフォンを使わないと / 必要なとき以外は。") +
 sl("[[9:We spent most of the time talking, / like we did / when I was younger.]]", "私たちはほとんどの時間を話してすごした / 以前していたように / 私がもっと小さかったころ。") +
 sl("I spent the rest of the time / looking at the people on the train.", "残りの時間は / 電車の中の人たちを見てすごした。") +
 para("第4段落：電車の中の外国人の男性") +
 sl("A tall foreign man / was speaking in Japanese / to his friend.", "背の高い外国人の男性が / 日本語で話していた / 友だちに。") +
 sl("[[5:He was speaking quietly, / and he bowed a few times.]]", "彼は静かに話し、 / 何回かおじぎをした。") +
 sl("I thought / that he had probably lived in Japan / for a while.", "私は思った / 彼はたぶん日本に住んでいたのだろうと / しばらくの間。") +
 sl("His body language was very similar / to a Japanese person's.", "彼の身ぶりはとても似ていた / 日本人のものに。") +
 sl("At the next stop, / another foreigner got on the train.", "次の駅で、 / 別の外国人が電車に乗ってきた。") +
 sl("They seemed to be friends.", "2人は友だちのようだった。") +
 sl("[[5:They shook hands / and started speaking in English.]]", "2人は握手をして / 英語で話し始めた。") +
 sl("[[5:His body language changed.]]", "彼の身ぶりが変わった。") +
 sl("[[5:(3) He was like a different person.]]", "(3) 彼は別人のようだった。") +
 sl("[[5:His voice was louder, / and he used his hands more.]]", "声は大きくなり、 / 手をもっと使った。") +
 sl("[[1:( C ) ten minutes,]] / another Japanese friend joined them.", "10分（C）、 / 別の日本人の友だちが加わった。") +
 sl("All four of them bowed, / and they started speaking Japanese.", "4人とも全員おじぎをして、 / 日本語で話し始めた。") +
 para("第5段落：母に注意される") +
 sl("\"What are you staring at?\" / my mother asked.", "「何をじっと見ているの？」と / 母がたずねた。") +
 sl("\"What are you talking about?\" / I replied.", "「何のこと？」と / 私は答えた。") +
 sl("\"Stop looking at other people. / It's rude,\" / she said.", "「ほかの人を見るのはやめなさい。 / 失礼よ」と / 母は言った。") +
 sl("I realized / that I had been watching them talk / for ten minutes.", "私は気づいた / 彼らが話すのをずっと見ていたことに / 10分間。") +
 sl("In fact, / I was thinking about / how people act / when they speak different languages.", "実は、 / 私は考えていた / 人がどうふるまうかを / ちがう言語を話すときに。") +
 sl("I thought / people acted differently / because of their culture.", "私は思っていた / 人はちがうふるまいをすると / 文化のせいで。") +
 sl("[[9:The foreign man standing by the door / taught me / that it also depends on / what language you are using.]]",
    "ドアのそばに立っていたその外国人の男性は / 私に教えてくれた / それは～にもよるのだと / どの言語を使っているか。") +
 para("第6段落：鎌倉に着く") +
 sl("\"Come on, get ready. / This is our stop,\" / said my mother.", "「さあ、準備して。 / ここで降りるよ」と / 母が言った。") +
 sl("[[6:\"You must be hungry / as it's already 11:35,\"]] / she continued.", "「おなかがすいたでしょう / もう11時35分だから」と / 母は続けた。") +
 sl("[[6:(4) As the train stopped, / the driver apologized / for arriving two minutes late.]]", "(4) 電車が止まると、 / 運転士はあやまった / 2分おくれて着いたことを。") +
 sl("I said to my mother, / \"He should apologize for the weather, too.\"", "私は母に言った / 「天気のこともあやまるべきだよ」と。") +
 sl("She laughed / [[1:and we got ( D ) the train.]]", "母は笑い、 / 私たちは電車を（D）。") +
 sl("Then our adventure began.", "そして私たちの冒険が始まった。") +
 para("第7段落：あじさいと母の言葉") +
 sl("During lunch, / we decided to visit two temples.", "昼食の間に、 / 2つのお寺を訪れることに決めた。") +
 sl("[[3:We walked 〔　　〕 a red bridge]] / to the first one.", "私たちは赤い橋を〔　　〕歩いて / 1つ目のお寺へ行った。") +
 sl("In the garden / we saw hundreds of hydrangeas.", "庭で / 何百ものあじさいを見た。") +
 sl("[[7:\"(5) I ( beautiful ／ have ／ flowers ／ such ／ seen ／ never ),\"]] / I said.", "「(5) 私は（こんなに美しい花を見たことがない）」と / 私は言った。") +
 sl("They were all different colors: / soft pinks next to deep purples, / and many different blues.", "全部ちがう色だった。 / やわらかいピンクが深いむらさきのとなりにあり、 / いろいろな青もあった。") +
 sl("[[8:The rain drops on the hydrangeas / made them look like wagashi.]]", "あじさいの上の雨つぶが / それらを和菓子のように見せていた。") +
 sl("[[8:I felt like I could 〔 (6) 〕.]]", "私は〔 (6) 〕できそうな気がした。") +
 sl("My mother was taking a photo / of a bright pink flower.", "母は写真をとっていた / あざやかなピンクの花の。") +
 sl("\"Take one of me,\" / I said to her.", "「私の写真もとって」と / 私は母に言った。") +
 sl("[[9:She replied with a smile, / \"See? / Without the rainy season / this wouldn't be possible. / Everything exists for a reason.\"]]",
    "母はほほえんで答えた / 「ほらね？ / 梅雨がなければ / これはありえなかったのよ。 / すべてのものには、あるわけがあるの」と。") +
 sl("Her words made me think about things / more positively.", "母の言葉で私は物事を考えるようになった / もっと前向きに。") +
 sl("My Kamakura trip with my mother / became one of my best memories.", "母との鎌倉旅行は / いちばんの思い出の1つになった。") +
 note("（注）hydrangea あじさい　bow おじぎをする"))

q1 = qcard(1, "問1", "", "（A）〜（D）の語の組み合わせ",
 prob("文中（A）〜（D）に入る語の組み合わせとして最も適切なものを1つ選びなさい。" +
      chl("ア　A. always　B. Until　C. Later　D. out", "イ　A. only　B. Since　C. After　D. off", "ウ　A. never　B. Until　C. Before　D. from", "エ　A. just　B. Since　C. About　D. by")) +
 askline("4つの（　）を1つずつ決める。<b>決めやすい所から</b>消していくと早い。") +
 tbl(["（　）", "前後の語", "入る語", "わけ"], [
     [">（D）", "got（D）the train", "<b>off</b>", "get off ～ ＝（電車を）<b>降りる</b>。これだけで イ に決まる"],
     [">（B）", "（B）I became a high school student, I'm busy", "<b>Since</b>", "since ～ ＝ ～して以来・～なので。until（～まで）では意味が合わない"],
     [">（C）", "（C）ten minutes, another friend joined", "<b>After</b>", "after ten minutes ＝ 10分<b>後</b>に"],
     [">（A）", "It（A）lasts for four to five weeks. However, it is important", "<b>only</b>", "「たった4〜5週間<b>しか</b>続かない。しかし大切」と However につながる"]]) +
 ans("イ　A. only　B. Since　C. After　D. off") +
 ox([("ア", "always ／ Until ／ Later ／ out", "×", "形が合わない", "get out the train とは言わない"),
     ("イ", "only ／ Since ／ After ／ off", "○", "○", "4つとも合う"),
     ("ウ", "never ／ Until ／ Before ／ from", "×", "本文と逆", "never lasts ＝ 決して続かない（梅雨は続く）"),
     ("エ", "just ／ Since ／ About ／ by", "×", "形が合わない", "get by the train では「降りる」にならない")], head=("", "選択肢", "", "×の理由")) +
 miss("4つ全部を順番に考えなくてよい。get <b>off</b>（降りる）⇔ get <b>on</b>（乗る）を知っていれば（D）だけで答えが出る。"))

q2 = qcard(2, "問2", "", "下線部(1) I didn't always think this way.",
 prob("文中下線部(1)の表す意味として最も適切なものを1つ選びなさい。" +
      chl("ア　著者は、農家が米を育てることを重要だと考えていなかった。", "イ　著者は、梅雨が重要だと思うには短すぎると考えていた。", "ウ　著者は、なぜ日本に四季があるのかを理解できなかった。", "エ　著者は、梅雨はそれほど重要ではないと考えていた。")) +
 askline("this way（このように）が<b>何を指すか</b>。指す言葉は、すぐ前の文にある。") +
 steps(["this way ＝ 直前の文 it is an important time of the year（<b>梅雨は大切な時期だ</b>）という考え。",
        "not always ＝「<b>いつも～というわけではない</b>」。→ 前は「梅雨は大切」と思っていなかった。",
        "直後の文 I disliked the rainy season.（梅雨が<b>きらいだった</b>）とも合う。"], cap="読み方") +
 ans("エ　著者は、梅雨はそれほど重要ではないと考えていた。") +
 ox([("ア", "農家が米を育てることを重要だと考えていなかった", "×", "一部", "「大切」と言っているのは梅雨（the rainy season）"),
     ("イ", "梅雨は短すぎると考えていた", "×", "ない", "短いから大切でない、とは書いていない"),
     ("ウ", "なぜ四季があるのか理解できなかった", "×", "ない", ""),
     ("エ", "梅雨はそれほど重要ではないと考えていた", "○", "○", "I disliked the rainy season.")]) +
 miss("not always を「いつも～ない」と訳さない。「いつも～とは限らない（＝前はちがった）」。"))

q3 = qcard(3, "問3", "", "3か所に共通して入る1語",
 prob("文中3か所の〔　〕に共通して入る1語を書きなさい。ただし解答は小文字で書きなさい。") +
 askline("3つの文<b>すべて</b>に入れて意味が通る1語。") +
 tbl(["本文", "over の意味", "訳"], [
     ["My examinations were 〔<b>over</b>〕.", "be over ＝ <b>終わっている</b>", "中間テストが終わった。"],
     ["Dark clouds moved 〔<b>over</b>〕 the city.", "～の<b>上を</b>（こえて）", "黒い雲が町の上を動いていった。"],
     ["We walked 〔<b>over</b>〕 a red bridge.", "～を<b>わたって</b>（こえて）", "赤い橋をわたって歩いた。"]]) +
 bub("over のもとのイメージは「<b>上をこえていく</b>」。こえ終わる → 「終わって」の意味にもなる（Game over. の over）。") +
 ans("over") +
 miss("across（～を横切って）は橋には使えるが、were across では「終わった」にならない。3つとも合うのは over だけ。"))

q4 = qcard(4, "問4", "", "下線部(2) this situation の中身",
 prob("文中下線部(2)について、次の英文の質問に対する答えとして最も適切なものを1つ選びなさい。<br>What situation are the writer and her mother thankful for?" +
      chl("ア　The fact that the writer and her mother both had free time.", "イ　The fact that the writer's mother didn't need to study.",
          "ウ　The fact that it was cloudy, but they had no umbrella.", "エ　The fact that Kamakura was so close to their house.")) +
 askline("質問：筆者と母は<b>どんな状況</b>に感謝しているか。this situation（この状況）は直前の文を指す。") +
 link(4, [("had no tennis practice", "（筆者は）テニスの練習がなかった", "both had free time", "2人とも時間があった", "→", "本文の言葉", "選択肢の言葉"),
          ("my mother was not working", "母は仕事がなかった", "both had free time", "2人とも時間があった", "→", "本文の言葉", "選択肢の言葉")], cap="本文の言葉 と 選択肢の言葉 をつなぐ") +
 ans("ア　The fact that the writer and her mother both had free time.") +
 ox([("ア", "筆者と母の両方に自由な時間があったこと", "○", "○", "no tennis practice ／ not working"),
     ("イ", "筆者の母が勉強する必要がなかったこと", "×", "人", "テストがあったのは筆者"),
     ("ウ", "くもっていたが、かさがなかったこと", "×", "ない", ""),
     ("エ", "鎌倉が家からとても近かったこと", "×", "逆", "電車で2時間18分かかる")]) +
 miss("thanks to ～ は「～のおかげで」。Thank you の「感謝」と同じなかまの言葉。"))

q5 = qcard(5, "問5", "", "下線部(3) He was like a different person.",
 prob("下線部(3)の表す意味として最も適切なものを1つ選びなさい。" +
      chl("ア　その男性が英語を話すと、電車内の雰囲気が変わった。", "イ　その男性は親しい友達と話すときは声が大きかった。", "ウ　その男性は英語より日本語を上手に話していた。", "エ　その男性は話す言語によって行動が異なっていた。")) +
 askline("「別人のようだった」とは、<b>何が・いつ</b>変わったのか。前後の文をくらべる。") +
 tbl(["", "話した言葉", "ようす"], [
     ["前", "<b>日本語</b>（in Japanese）", "静かに話す（quietly）・何回もおじぎ（bowed）"],
     [">後", "<b>英語</b>（in English）", "握手（shook hands）・声が大きい（louder）・手をよく使う"]]) +
 bub("変わったのは<b>話す言葉</b>。言葉が変わると、身ぶり（body language）も変わった ＝ 別人のよう。") +
 ans("エ　その男性は話す言語によって行動が異なっていた。") +
 ox([("ア", "英語を話すと電車内の雰囲気が変わった", "×", "ない", "変わったのは男性の身ぶり"),
     ("イ", "親しい友達と話すときは声が大きかった", "×", "一部", "声が大きくなったのは英語のとき（相手はどちらも友だち）"),
     ("ウ", "英語より日本語を上手に話していた", "×", "ない", "上手さの話はない"),
     ("エ", "話す言語によって行動が異なっていた", "○", "○", "His body language changed.")]) +
 miss("筆者のまとめ（第5段落）it also depends on what language you are using も同じ内容。問9のオともつながる。"))

q6 = qcard(6, "問6", "", "家を出た時刻（時間の計算）",
 prob("文中下線部(4)について、筆者は何時に家を出ましたか。1つ選びなさい。" + ch("ア　8時38分", "イ　8時53分", "ウ　8時59分", "エ　9時01分")) +
 askline("着いた時刻から、かかった時間を<b>順番にもどして</b>いく。本文の数字を全部ひろう。") +
 tbl(["本文", "意味"], [
     ["it's already <b>11:35</b>", "鎌倉に着いた時刻"],
     ["arriving <b>two minutes late</b>", "予定より2分おくれて着いた"],
     ["took <b>two hours and 18 minutes</b>", "電車は2時間18分（予定の時間）"],
     ["caught our train <b>seven minutes later</b>", "駅に着いて7分後に電車に乗った"],
     ["it only took us <b>nine</b>", "家から駅まで9分（この日）"]]) +
 steps(["11時35分 − 2分（おくれ）＝ <b>11時33分</b>（着く予定だった時刻）",
        "11時33分 − 2時間18分 ＝ <b>9時15分</b>（電車が出た時刻）",
        "9時15分 − 7分 ＝ <b>9時08分</b>（駅に着いた時刻）",
        "9時08分 − 9分 ＝ <b>8時59分</b>（家を出た時刻）"], cap="着いた時刻からもどす") +
 ans("ウ　8時59分") +
 miss("① 13分は「ふだん」の時間。この日は急いだので <b>9分</b>。② 2分のおくれを忘れると 9時01分（エ）になる。"))

q7 = qcard(7, "問7", "", "並べかえ：have never seen such ～",
 prob("文中下線部(5)の（　）内の語を並べかえて文意の通る英文を作り、4番目にくる語の記号を書きなさい。<br>\"I ( ア. beautiful ／ イ. have ／ ウ. flowers ／ エ. such ／ オ. seen ／ カ. never ),\" I said.") +
 askline("have と seen がある → <b>現在完了</b>（have ＋ 過去分詞）。never は have と過去分詞の<b>間</b>。") +
 steps(["I の後ろは <b>have never seen</b>（一度も見たことがない）。",
        "seen の後ろに「何を」。<b>such ＋ 形容詞 ＋ 名詞</b>（こんなに～な…）→ such beautiful flowers。"], cap="並べ方") +
 chunks([("I", "私は", 0), ("have", "①", 1), ("never", "②", 1), ("seen", "③", 1), ("such", "④", 4), ("beautiful", "⑤", 2), ("flowers", "⑥", 2)]) +
 note("I have never seen such beautiful flowers.（こんなに美しい花は見たことがない。）") +
 ans("エ　such（4番目）") +
 miss(SEIRI))

q8 = qcard(8, "問8", "", "(6)：和菓子のように見えた → ？",
 prob("文中 (6) に入る最も適切なものを1つ選びなさい。<br>I felt like I could 〔 (6) 〕." + ch("ア　make them", "イ　drink them", "ウ　draw them", "エ　eat them")) +
 askline("直前の文：雨つぶのついたあじさいが <b>wagashi（和菓子）</b>のように見えた。和菓子ならどうしたくなるか。") +
 chunks([("look like wagashi", "和菓子のように見える", 1), ("→", "", 0), ("I could eat them", "食べられそう", 4)]) +
 ans("エ　eat them") +
 ox([("ア", "make them それらを作る", "×", "ない", ""), ("イ", "drink them それらを飲む", "×", "ない", "和菓子は飲み物ではない"),
     ("ウ", "draw them それらをかく", "×", "ない", ""), ("エ", "eat them それらを食べる", "○", "○", "look like wagashi")], head=("", "選択肢の意味", "", "理由")) +
 miss("them ＝ hydrangeas（あじさい）。feel like ～ は「～のような気がする」。"))

q9 = qcard(9, "問9", "", "本文の内容と合うものを2つ",
 prob("本文の内容と一致するものを2つ選びなさい。" + chl(
     "ア　In Japan, only farmers like the rainy season in August.", "イ　The writer wanted the weather to be fine in Kamakura.",
     "ウ　The writer promised her mother to use her smartphone.", "エ　When the writer was young, she didn't speak to her mother.",
     "オ　Body language changes when people speak different languages.", "カ　The hydrangeas were not as colorful as the writer imagined.",
     "キ　The writer told her mother that everything exists for a reason.")) +
 askline("選択肢を1つずつ、本文の同じ場面とくらべる。<b>数字・人・not</b> のちがいに注意。") +
 ans("イ・オ") +
 ox([("ア", "日本では、農家だけが8月の梅雨を好む", "×", "時", "梅雨は early-June to mid-July（6月〜7月）"),
     ("イ", "筆者は鎌倉で天気がよいことを望んだ", "○", "○", "I hope it doesn't rain during our day out."),
     ("ウ", "筆者はスマートフォンを使うと母に約束した", "×", "逆", "I would <b>not</b> use my smartphone"),
     ("エ", "筆者は小さいころ、母と話さなかった", "×", "逆", "talking, like we did when I was younger（小さいころは話していた）"),
     ("オ", "ちがう言語を話すと身ぶりが変わる", "○", "○", "it also depends on what language you are using"),
     ("カ", "あじさいは思ったほど色あざやかではなかった", "×", "逆", "all different colors（いろいろな色）"),
     ("キ", "筆者が母に「すべてにはわけがある」と言った", "×", "人", "言ったのは<b>母</b>（She replied）")]) +
 miss("キ は内容は本文にあるが、<b>言った人</b>が逆。「だれが」まで読む。"))

D1 = {"n": 1, "title": "長文読解（梅雨と鎌倉）", "pt": "", "head": INTROL + ASK + W + P, "qs": [q1, q2, q3, q4, q5, q6, q7, q8, q9]}
