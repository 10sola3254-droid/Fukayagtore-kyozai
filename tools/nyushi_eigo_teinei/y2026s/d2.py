# -*- coding: utf-8 -*-
from tk import *

PM = [("本文1", "道の駅とは？①（休けい施設と地域振興施設の両方がある場所）　Miku がシンボルマーク②を見せて、左側・右側を説明"),
      ("本文2", "Tom「なぜ道の駅は人気なの？」→ Miku「私も③同じ疑問を持った」→ 文化的な体験ができる"),
      ("本文3", "Tom はラベル（農家の名前・写真）があるから道の駅で買うのが好き → おじさんの話（並べかえ）"),
      ("本文4", "道の駅の問題（古い・農家が年をとる）→ 解決：協力して売る・ネット販売・大学と協力")]

HEAD = daimon(2, "道の駅についての会話（Miku・Keita・Tom）", "32点",
    "Miku が、家族で行った長野の<b>道の駅</b>について、Keita・Tom と話す。道の駅のシンボルマーク、人気の理由（文化体験）、Miku のおじさん（野菜を売る農家）、道の駅の問題とその解決のしかた。"
    "<br>（学力検査の大問4と同じ本文です。問題が少しちがいます。）",
    [("問1", "①に3語（～がある場所）", "4点", 2), ("問2", "②this symbol はどの絵か", "3点", 3), ("問3", "③the same question の中身を日本語で", "4点", 2),
     ("問4", "7語の並べかえ", "4点", 2), ("問5", "本文3と合う文を選ぶ", "3点", 2), ("問6", "英語の質問に英語で答える", "4点", 2),
     ("問7", "文の続きを選ぶ (1)(2)", "各3点", 2), ("問8", "後日の会話に3語以上", "4点", 1)],
    extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "") + "<p>会話文は「だれが言ったか」が大事。問題に出てくる人の名前（Miku・Keita・Tom）の発言をさがす。</p>"))

q1 = (qhead("大問2 問1", "日本語に合うように3語を書く", "4点") +
 mondai("下線部①が「それは休憩施設と地域振興施設の両方がある場所です。」という意味になるように、（　）に適切な3語の英語を書きなさい。<br><span class='en'>It is a place（　　　）rest facilities and regional development facilities.</span>") +
 yaru("「<b>両方がある</b>場所」を、a place のうしろに3語でつなげる。") +
 dougu("場所を「うしろから」説明する：a place ＋ which ＋ 動詞",
  tiles([("a place", "場所", 1), ("which has", "～がある", 4, "どんな場所？"), ("both", "両方", 4), ("A and B", "AとB", 2)]) +
  dt(["形", "意味"], [["a place <b>which has</b> ～", "～がある場所"], ["<b>both</b> A and B", "AとBの両方"]])) +
 first("（　）のうしろを見る → rest facilities <b>and</b> regional development facilities（AとB）。", "A and B があるので「両方」は both。あとは「がある」を2語にするだけ。") +
 step(1, "「がある」→ which has",
  "<p>a place（場所）は1つなので、have ではなく <b>has</b>。場所をうしろから説明するので、前に <b>which</b>（that でもよい）。</p>") +
 step(2, "マスに入れる",
  boxes([("It is a place", "", "fix"), ("which", "（どんな場所かというと）", "a"), ("has", "～がある", "a"), ("both", "両方", "a"), ("rest facilities and …", "", "fix")])) +
 kotae("which has both", ["It is a place（ <span class='r'>which has both</span> ）rest facilities and regional development facilities."], note="that has both も正解") +
 machi(["which have both と書く。→ a place は1つなので has。", "has both だけ書く（2語）。→ which（that）がいる。", "where has both と書く。→ where のあとは「主語＋動詞」。"]))

q2 = (qhead("大問2 問2", "②this symbol（このシンボルマーク）はどの絵か", "3点") +
 mondai("下線部②this symbol のさすものとして最も適切なものを、ア～エの中から一つ選びなさい。" + pic("sym.png", "95mm")) +
 yaru("Miku が説明するマークの中身（<b>左側に何、右側に何</b>）と、全部合う絵を選ぶ。") +
 dougu("on the left side（左側に）・on the right side（右側に）",
  dt(["英語", "意味"], [["on the left side", "左側に"], ["on the right side", "右側に"], ["there are ～", "～がある"]])) +
 first("Keita の「What does it stand for?（何を表しているの？）」の<b>すぐあとの Miku の文</b>を読む。", "マークの説明は、聞かれたすぐあとにある。") +
 step(1, "左側と右側を1語ずつ", pmap(PM, 0) +
  wg("*On the left side,|there are|!two trees|and|!a parking space.", "左側に|～がある|2本の木|と|駐車場", "左側には、2本の木と駐車場がある。", spk="Miku") +
  wg("*On the right side,|there are|!a building|and|!a human figure.", "右側に|～がある|建物|と|人の形", "右側には、建物と人の形がある。", spk="Miku")) +
 step(2, "4つ全部そろう絵",
  ox([("ア", "木・駐車場（左）＋ 建物・i の人（右）", "○", "○", "4つ全部そろう"), ("イ", "i の人だけ", "×", "一部", "木・駐車場・建物がない"),
      ("ウ", "いすにすわった人", "×", "ない", "説明にない"), ("エ", "駐車場（P）だけ", "×", "一部", "木・建物・人がない")])) +
 kotae("ア", img=("syma.png", "55mm")) +
 machi(["「i」の人だけを見てイにする。→ 説明の<b>4つ全部</b>がある絵を選ぶ。"]))

q3 = (qhead("大問2 問3", "③the same question の中身を日本語で書く", "4点") +
 mondai("下線部③the same question のさす質問の具体的な内容を、日本語で書きなさい。") +
 yaru("Miku が「私も<b>同じ疑問</b>を持った」と言った。その疑問を、<b>すぐ前の Tom の文</b>から見つけて日本語にする。") +
 dougu("the same question（同じ質問）＝ すぐ前の「？」の文",
  "<p>the same ＝「同じ」。前の人が言った <b>？（クエスチョンマーク）で終わる文</b>をさがせばよい。</p>") +
 first("③の文のすぐ前を見て、「？」で終わる文をさがす。", "「同じ疑問」は、直前に出た疑問のこと。") +
 step(1, "すぐ前の Tom の文", pmap(PM, 1) +
  wg("roadside stations|are|very popular|now.|But,|*why|are|^they|!popular?", "道の駅は|～である|とても人気|今|でも|なぜ|～である|それらは|人気がある", "道の駅は今とても人気だって。でも、なぜ人気なんだろう？", spk="Tom") +
  "<p>they（それら）は <b>roadside stations（道の駅）</b>のこと。</p>") +
 kotae("なぜ道の駅は（今とても）人気があるのか（という質問）", ["なぜ<span class='r'>道の駅</span>は今とても<span class='r'>人気がある</span>のか、という質問。"]) +
 machi(["「道の駅は人気がある。」と書く。→「なぜ～のか」まで書く。", "「なぜそれらは人気なのか」と書く。→「それら」は「道の駅」と書く。"]))

q4 = (qhead("大問2 問4", "7語を並べかえる", "4点") +
 mondai("〔 of / has / him / his / made / work / proud 〕内のすべての語を、正しい順序に並べかえて書きなさい。<br><span class='en'>He also says that the roadside station〔　　　　　　〕.</span>") +
 yaru("「道の駅が、おじさんに<b>自分の仕事をほこりに思わせた</b>」の文にする。") +
 dougu("2つの形を合体させる",
  dt(["形", "意味"], [["make ＋ 人 ＋ ようす", "人を～（の気持ち）にする"], ["be proud of ～", "～をほこりに思う"], ["has ＋ made", "～させた（今までに）"]]) +
  tiles([("has made", "させた", 4, "①"), ("him", "彼を", 2, "②人"), ("proud", "ほこらしく", 3, "③ようす"), ("of", "～を", 1, "④"), ("his work", "自分の仕事", 0, "⑤")])) +
 first("has と made をくっつける（has made）。his と work もくっつける（his work）。", "先に2つのかたまりを作ると、残りは3つ。") +
 step(1, "has made → 人 → ようす",
  tiles([("the roadside station", "道の駅は", 0), ("has made", "させた", 4, "①"), ("him", "彼を", 2, "②"), ("proud", "ほこらしく", 3, "③")]) +
  "<p>make ＋ <b>人</b> ＋ <b>ようす</b> → made <b>him proud</b>。</p>") +
 step(2, "proud of ＋ his work",
  wg("the roadside station|has made|him|proud|of|his work.", "道の駅は|させた|彼を|ほこらしく|～を|彼の仕事", "道の駅は、彼が自分の仕事をほこりに思うようにさせた。")) +
 kotae("has made him proud of his work", ["… the roadside station（ <span class='r'>has made him proud of his work</span> ）."]) +
 machi(["has made proud him と書く。→ 人（him）が先、ようす（proud）があと。", "proud his work of と書く。→ proud of ＋ his work の順。"]))

q5 = (qhead("大問2 問5", "本文3と合う文を選ぶ", "3点") +
 mondai("本文3の内容と合うものを選びなさい。<br><span class='en'>ア Customers can buy local products only at the roadside station.<br>イ Thanks to the labels, Tom likes buying the fruits and vegetables at roadside stations.<br>"
        "ウ People want to learn from the farmers how to make their hometowns more appealing.<br>エ Miku said her uncle goes to the roadside station every day to meet and talk with his fans.</span>") +
 yaru("ア〜エを日本語にして、本文3とくらべて<b>×を消していく</b>。") +
 dougu("言いかえ：because（～だから）＝ thanks to（～のおかげで）",
  dt(["本文", "選択肢"], [["I like buying them there <b>because</b> they have a label", "<b>Thanks to</b> the labels, Tom likes buying …"]]) +
  "<p>回数の言葉にも注意：<b>sometimes</b>（ときどき）と <b>every day</b>（毎日）はちがう。</p>") +
 first("選択肢を日本語にする。", "日本語にすると、本文3のどこを見るかがわかる。") +
 step(1, "Tom の文を1語ずつ", pmap(PM, 2) +
  wg("I like|buying them there|*because|they have|^a label|with the name and picture of the farmer.", "好き|そこでそれらを買うのが|なぜなら|～がある|ラベル|農家の名前と写真がのった", "農家の名前と写真がのったラベルがあるから、そこで買うのが好きなんだ。", spk="Tom")) +
 step(2, "選択肢を消す",
  ox([("ア", "地元の商品は道の駅<b>だけ</b>で買える", "×", "ない", "only（～だけ）は本文にない"), ("イ", "ラベルのおかげで、Tom は道の駅で買うのが好き", "○", "○", "上の Tom の文"),
      ("ウ", "人々は農家からふるさとを魅力的にする方法を学びたい", "×", "人", "がんばっているのはスタッフと地元の人"), ("エ", "おじは<b>毎日</b>ファンに会いに行く", "×", "ない", "sometimes（ときどき）")])) +
 kotae("イ") +
 machi(["エにする。→ 本文は sometimes（ときどき）。every day（毎日）ではない。"]))

q6 = (qhead("大問2 問6", "英語の質問に英語で答える", "4点") +
 mondai("本文4の内容に関する次の質問に、英語で答えなさい。<br><span class='en'>Why are some roadside stations working together?</span>") +
 yaru("質問と同じ言葉 <b>working together</b> を本文でさがし、そのすぐあとの「<b>～するために</b>」を答えにする。") +
 dougu("Why（なぜ）への答え方",
  dt(["型", "意味"], [["<b>Because</b> they want to ～ .", "～したいからです。"], ["<b>To</b> ～ .", "～するためです。"]]) +
  "<p>本文の <b>to ＋ 動詞</b>（～するために）が、そのまま理由になる。</p>") +
 first("本文4で working together をさがす。", "質問と同じ言葉のすぐそばに答えがある。") +
 step(1, "working together のあと", pmap(PM, 3) +
  wg("Some roadside stations|^are working together|*to|!sell more products.", "いくつかの道の駅は|協力している|～するために|もっと商品を売る", "もっと商品を売るために、協力している道の駅もある。", spk="Miku")) +
 step(2, "型に入れる",
  boxes([("Because", "なぜなら", "a"), ("they", "それらは", "a"), ("want", "～したい", "a"), ("to", "", "a"), ("sell", "売る", "a"), ("more", "もっと", "a"), ("products.", "商品", "a")])) +
 kotae("Because they want to sell more products.", ["<span class='r'>Because they want to sell more products.</span>"], note="To sell more products. も正解") +
 machi(["Because to sell … と書く。→ Because のあとは「主語＋動詞」（they want to）。", "質問をそのままくり返す。→ 理由（もっと売るため）を書く。"]))

q7 = (qhead("大問2 問7", "文の続きを選ぶ（本文1〜4）", "各3点（6点）") +
 mondai("本文1～4の内容と合うように、(1)、(2)の英語に続く最も適切なものを選びなさい。<br>"
        "<span class='small'>(1) Miku says that … ア 観光客が自治体に道路の情報を提供する　イ おじは野菜を買う人と話すのを楽しんでいる　ウ 人気すぎてスタッフは新しい行事を考える時間がない　エ 農家は仕事が多くて新しいことを始めにくい<br>"
        "(2) According to the three students, … ア 修理するお金はもう十分ある　イ 1人はすでに道の駅でそば打ちをした　ウ 大学生を農場で働かせるのは農家を助ける方法の1つ　エ ラベルを見れば育て方を学べる</span>",
        "選択肢は英語で書いてあります。上は日本語にしたものです。") +
 yaru("(1) は <b>Miku が言ったこと</b>、(2) は <b>3人の会話</b>から。選択肢の言葉を本文でさがして、×を消す。") +
 dougu("選択肢を消す3つのチェック",
  dt(["チェック", "あったら"], [["本文に<b>ない言葉</b>・ない話", "×"], ["本文と<b>逆</b>", "×"], ["<b>人</b>がちがう（だれが言った？だれがした？）", "×"]])) +
 first("(1) は uncle（おじ）、(2) は university students（大学生）を本文でさがす。", "どちらも、めずらしい言葉なので本文で見つけやすい。") +
 step(1, "(1) おじさんの話（本文3）",
  wg("My uncle says|he|sometimes|meets|^the people who buy his vegetables|and|!enjoys talking with them.", "おじは言う|彼は|ときどき|会う|野菜を買う人たちに|そして|彼らと話すのを楽しむ", "おじは、野菜を買う人とときどき会って、話すのを楽しんでいる。", spk="Miku") +
  ox([("ア", "観光客が道路情報を提供する", "×", "逆", "情報を出すのは道の駅"), ("イ", "おじは買う人と話すのを楽しむ", "○", "○", "enjoys talking with them"), ("ウ", "新しい行事を考える時間がない", "×", "逆", "イベントを開いている"), ("エ", "農家は新しいことを始めにくい", "×", "ない", "書いていない")])) +
 step(2, "(2) 大学生の話（本文4）",
  wg("some|^university students|!work at the farms|or|help to develop new products.", "いくらかの|大学生|農場で働く|または|新しい商品の開発を手伝う", "農場で働いたり、新しい商品作りを手伝ったりする大学生もいる。", spk="Miku") +
  ox([("ア", "お金はもう十分ある", "×", "逆", "a lot of money is needed（たくさん必要）"), ("イ", "1人はそば打ちをした", "×", "ない", "「体験できる」という話だけ"), ("ウ", "大学生を農場で働かせるのは農家を助ける方法", "○", "○", "上の文"), ("エ", "ラベルで育て方がわかる", "×", "ない", "わかるのは育てた人")])) +
 kotae("(1) イ　(2) ウ") +
 machi(["(2) イにする。→ そば打ちは「できる」と言っているだけで、3人のだれかがした話ではない。"]))

q8 = (qhead("大問2 問8", "後日の会話の（　）に3語以上を書く", "4点") +
 mondai("次は、後日の Tom と Keita の会話です。自然な会話になるように、（　）に適切な3語以上の英語を書きなさい。<br>"
        "<span class='en'>Tom: … I took part in an event to learn how to make soup with local vegetables. The soup（　　　）my favorite.<br>Keita: Great! Can you tell me how to make the soup?</span>") +
 yaru("「（イベントで）<b>ぼくが作ったスープは</b>お気に入り<b>だった</b>」の文にする。") +
 dougu("名前をうしろから説明する：The soup ＋ 主語 ＋ 動詞",
  tiles([("The soup", "スープ", 1), ("I made", "ぼくが作った", 3, "どんなスープ？"), ("was", "～だった", 4, "文の動詞"), ("my favorite.", "お気に入り", 2)]) +
  "<p>「ぼくが作ったスープ」＝ The soup <b>I made</b>。そのあとに文の動詞 <b>was</b> を忘れない。</p>") +
 first("（　）の前が The soup、うしろが my favorite。この間に「だれが作った」＋「だった」を入れる。", "スープの作り方を学ぶイベントに出た → 自分で作ったスープの話。") +
 step(1, "マスに1語ずつ",
  boxes([("The soup", "", "fix"), ("I", "ぼくが", "a"), ("made", "作った", "a"), ("was", "～だった", "a"), ("my favorite.", "", "fix")]) +
  "<p>先週のことなので made（過去形）と was。</p>") +
 kotae("I made was", ["The soup（ <span class='r'>I made was</span> ）my favorite."], note="we made became なども正解") +
 machi(["I made だけ書く。→ 文の動詞 was がない。", "I make was と書く。→ 先週のことなので made。"]))

CARDS = [HEAD, q1, q2, q3, q4, q5, q6, q7, q8]
