# -*- coding: utf-8 -*-
from core import *

ASK2 = asklist([
    (1, "My father（　）many countries before. に3語（今までに行ったことがある）", "have been to ～（～に行ったことがある）"),
    (2, "外側に開くドアが日本の家に合う理由（日本語）", "If ～, the door will not hit the shoes."),
    (3, "so【 A 】in winter. に入る文（ア〜エ）", "ほかの暖房装置がある → 暖炉はいらない"),
    (4, "スピーチで覚えておいてほしいこと（英語で答える）", "I think this is an important thing … の this"),
    (5, "〔 than / more / Europe / from / has / Japan / North America / students 〕の並べかえ", "グラフ：北アメリカ＞ヨーロッパ"),
    (6, "(1) Phil wants Haruka (2) Haruka says that に続く文", "ドアが内側に開く／理由を考えてから国を選ぶ"),
    (7, "Can you tell me（　）more friends …? に3語", "返事が「方法はたくさんある」"),
])

W2 = words([
    ("make a video call", "ヴィディオウ コール", "ビデオ通話をする"), ("weather", "ウェザァ", "天気"), ("entrance", "エントランス", "入り口・玄関"),
    ("front door", "フラント ドア", "玄関のドア"), ("shoe box", "シュー バックス", "くつ箱"), ("inside", "インサイド", "内側"),
    ("outside", "アウトサイド", "外側"), ("reason", "リーズン", "理由"), ("hit", "ヒット", "ぶつかる"),
    ("clean their whole houses", "ホウル", "大掃除をする"), ("find out", "ファインド アウト", "調べる"), ("past", "パスト", "過去"),
    ("northern", "ノーザン", "北の"), ("fireplace", "ファイアプレイス", "暖炉"), ("burn", "バーン", "燃やす"),
    ("wood", "ウッド", "木・まき"), ("soot", "スット", "すす"), ("heating system", "ヒーティング", "暖房装置"),
    ("custom", "カスタム", "習慣"), ("culture", "カルチャァ", "文化"), ("study abroad", "アブロード", "留学する"),
    ("information", "インフォメイション", "情報"), ("graph", "グラフ", "グラフ"), ("area", "エアリア", "地域"),
])

P41 = passage("本文① Haruka と Phil のビデオ通話（玄関のドア）",
 sl("Hi, Haruka. / What are you doing today?", "やあ、ハルカ。 / 今日は何をしているの？", spk="Phil") +
 sl("Hi, Phil. / It's raining today, / so I'm reading a book. / How is the weather in your town?", "こんにちは、フィル。 / 今日は雨だから / 本を読んでいるよ。 / あなたの町の天気はどう？", spk="Haruka") +
 sl("It's sunny today. / Haruka, I learned something interesting about Japan. / It was about the entrance of houses.", "今日は晴れだよ。 / ハルカ、日本について面白いことを知ったんだ。 / 家の玄関についてだよ。", spk="Phil") +
 sl("What did you learn?", "何を知ったの？", spk="Haruka") +
 sl("I'll show you. Just a minute. / I'm going to the entrance of my house. / Please look at the front door. / [[6:I am opening it, / and then closing it.]] / Is anything different?", "見せるよ。ちょっと待って。 / 家の玄関に行くね。 / 玄関のドアを見て。 / 開けて、 / 閉めるよ。 / 何かちがう？", spk="Phil") +
 sl("There are no shoe boxes.", "くつ箱がないね。", spk="Haruka") +
 sl("Well, you're right, / but that is not the point.", "うん、その通りだけど、 / それがポイントじゃないんだ。", spk="Phil") +
 sl("Oh, I see! / [[6:Your door opens / to the inside of the house.]] / The front door of my house / opens to the outside.", "ああ、わかった！ / あなたのドアは開くんだね / 家の内側に。 / 私の家の玄関のドアは / 外側に開くよ。", spk="Haruka") +
 sl("That's right. / [[1:My father（　）many countries before.]] / So, I asked him about it. / He said that many front doors in other countries / usually open to the inside.", "その通り。 / 父は今までにたくさんの国に（行ったことがある）んだ。 / だから父に聞いてみた。 / 父は、外国の多くの玄関のドアは / ふつう内側に開くと言っていたよ。", spk="Phil") +
 sl("Really? / I think many front doors in Japan / open to the outside. / But why do they open to the outside?", "本当？ / 日本の多くの玄関のドアは / 外側に開くと思う。 / でもどうして外側に開くのかな？", spk="Haruka"),
 how="会話文は話す人ごとに。色のついたところが答えの根拠（問の色と同じ）。")

P42 = passage("本文② 学校で Mr. Belle と",
 sl("Mr. Belle, / why do front doors in Japan / open to the outside of the house?", "ベル先生、 / どうして日本の玄関のドアは / 家の外側に開くのですか。", spk="Haruka") +
 sl("There may be a few reasons. / One of them is shoes.", "理由はいくつかあるかもしれない。 / そのうちの1つはくつだよ。", spk="Mr. Belle") +
 sl("Shoes?", "くつ？", spk="Haruka") +
 sl("[[2:You don't wear shoes in the house, / so you put your shoes at the entrance.]]", "家の中ではくつをはかないから、 / くつを玄関に置くよね。", spk="Mr. Belle") +
 sl("Oh, I see! / [[2:If the front door opens to the outside of the house, / {{the door will not hit the shoes}}.]] / [[2:So, front doors opening to the outside / are good for houses in Japan.]]", "ああ、わかった！ / 玄関のドアが家の外側に開けば、 / ドアがくつにぶつからない。 / だから外側に開く玄関のドアは / 日本の家に合っているんだ。", spk="Haruka") +
 sl("That's right.", "その通り。", spk="Mr. Belle") +
 sl("That's interesting. / Do you have any other examples like that?", "おもしろい。 / ほかにもそういう例はありますか。", spk="Haruka") +
 sl("Well, many people in Japan / clean their whole houses / at the end of the year. / But people in some countries / do it in spring.", "そうだね、日本の多くの人は / 大掃除をする / 年末に。 / でもいくつかの国の人は / 春にするんだ。", spk="Mr. Belle") +
 sl("Why do they do it in spring?", "どうして春にするのですか。", spk="Haruka") +
 sl("Why don't you find out / and give a speech about it / in English class next week?", "調べて、 / それについてスピーチしたらどう？ / 来週の英語の授業で。", spk="Mr. Belle") +
 sl("That sounds interesting. / Thank you.", "おもしろそうです。 / ありがとうございます。", spk="Haruka"))

P43 = passage("本文③ Haruka のスピーチ（春の大掃除）",
 sl("When do you clean your whole house? / Most of you will do it in December. / But people in some countries do it in spring. / Why do they do it then?", "みなさんはいつ大掃除をしますか。 / ほとんどの人は12月にするでしょう。 / でもいくつかの国の人は春にします。 / どうしてそのときにするのでしょう。") +
 sl("In the past, / many houses in some northern countries / had fireplaces.", "昔、 / いくつかの北の国の多くの家には / 暖炉がありました。") +
 sl("Winter in these countries is very cold.", "これらの国の冬はとても寒いです。") +
 sl("So, people burned wood / to make their houses warm.", "だから、人々はまきを燃やしました / 家を暖かくするために。") +
 sl("After the cold winter, / there was a lot of soot from the fireplace / in their houses.", "寒い冬のあと、 / 暖炉から出たすすがたくさんありました / 家の中に。") +
 sl("So, they needed to clean their houses in spring. / This is called \"spring cleaning.\"", "だから、春に家をそうじする必要がありました。 / これは「春の大掃除」とよばれます。") +
 sl("[[3:Now, many people in those countries / have other heating systems in their houses, / so【 A 】in winter.]]", "今、それらの国の多くの人は / 家にほかの暖房装置があるので、 / 冬に【A】。") +
 sl("They don't need to clean their houses in spring, / but they still have this custom.", "春に家をそうじする必要はありませんが、 / 今でもこの習慣があります。") +
 sl("[[4:{{Different people have different ways of living.}}]] / [[4:I think this is an important thing for you to remember / to understand other cultures.]]", "人によって生活のしかたはちがいます。 / これはみなさんがおぼえておくべき大切なことだと思います / ほかの文化を理解するために。") +
 '<div class="note2">〔注〕past 過去／northern 北の／fireplace 暖炉／soot すす／heating system 暖房装置／custom 習慣</div>')

P44 = passage("本文④ 留学について（グラフ）",
 sl("It's very interesting / to learn about other cultures.", "とてもおもしろいです / ほかの文化について学ぶのは。", spk="Haruka") +
 sl("Why don't you study abroad in the future?", "将来、留学したらどう？", spk="Mr. Belle") +
 sl("Actually, I often think about it.", "実は、よく考えています。", spk="Haruka") +
 sl("What country do you want to go to?", "どの国に行きたいの？", spk="Mr. Belle") +
 sl("I'm interested in a few countries, / but I haven't decided yet. / A few days ago, / I was looking for some information about studying abroad. / I found a very interesting graph. / Among Europe, Asia, and North America, / which area has the most Japanese students studying abroad, Mr. Belle?", "いくつかの国に興味がありますが、 / まだ決めていません。 / 数日前、 / 留学についての情報をさがしていて、 / とてもおもしろいグラフを見つけました。 / ヨーロッパ、アジア、北アメリカのうち、 / 日本人留学生がいちばん多いのはどの地域だと思いますか、ベル先生。", spk="Haruka") +
 sl("It's North America, right?", "北アメリカでしょう？", spk="Mr. Belle") +
 sl("[[5:North America has a lot of Japanese students, / but it doesn't have the most.]]", "北アメリカにも日本人の学生はたくさんいますが、 / いちばん多くはありません。", spk="Haruka") +
 sl("Then what about Europe?", "じゃあヨーロッパは？", spk="Mr. Belle") +
 sl("[[5:Well,（ than ／ more ／ Europe ／ from ／ has ／ Japan ／ North America ／ students ）has.]] / [[5:Actually, foreign countries in Asia / have {{the most}} Japanese students.]]", "ええと、（北アメリカにはヨーロッパより日本からの学生が多くいます）。 / 実は、アジアの外国に / 日本人の学生がいちばん多いんです。", spk="Haruka") +
 sl("Oh, really? I didn't know.", "へえ、本当？知らなかった。", spk="Mr. Belle") +
 sl("[[6:I will study a lot / and think about my reasons for studying abroad, / and then {{I will choose a country}}.]]", "たくさん勉強して、 / 留学する理由を考えて、 / それから国を選びます。", spk="Haruka") +
 sl("Good idea. Try your best.", "いい考えだね。がんばって。", spk="Mr. Belle") +
 sl("These days, I often call my friend in the UK. / He told me a lot about his culture. / But the best way to learn about foreign cultures / is to visit foreign countries.", "最近、イギリスの友達によく電話します。 / 彼は自分の文化についてたくさん教えてくれました。 / でも外国の文化を学ぶいちばんの方法は / 外国を訪れることです。", spk="Haruka"))


q1 = qcard(2, "問1", "3点", "（　）に3語の英語を書く",
 prob("下線部が「今までに、父は多くの国に行ったことがあります。」という意味になるように、（　）に適切な3語の英語を書きなさい。<br><span class='en'>My father（　　　）many countries before.</span>") +
 askline("「<b>行ったことがある</b>」＝経験 → 現在完了 have ＋ 過去分詞。主語は My father（3人称単数）。") +
 steps([("「～に行ったことがある」は <b>have been to ～</b>（gone ではなく been）。", chunks([("has", "① 主語が3人称単数", 1), ("been", "② 行ったことがある", 2), ("to", "③ ～へ", 3)])),
        "主語 My father は3人称単数なので have → <b>has</b>。"]) +
 grp(ans("has been to"), touan("この形で書けば3点", "My father（ <span class='fill'>has been to</span> ）many countries before.　<span class='wc'>has(1) been(2) to(3)＝3語</span>")) +
 gen([("have been to", "has been to", "主語は My father（3人称単数）"), ("has gone to", "has been to", "has gone to は「行ってしまって今いない」"),
      ("has visited to", "has been to", "visit のあとに to はいらない（has visited なら2語）")]))

q2 = qcard(2, "問2", "4点", "理由を日本語で書く",
 prob("本文②で、Haruka は、外側に開く玄関のドアが日本の家に適しているのはなぜだと述べていますか。日本語で書きなさい。") +
 askline("So, front doors opening to the outside are good for houses in Japan.（だから～合っている）の<b>前の文</b>が理由。") +
 link(2, [("外側に開くドアが日本の家に適している", "", "So, front doors opening to the outside are good for houses in Japan.", "だから外側に開くドアは日本の家に合う", "＝", "問題", "本文"),
          ("なぜ？", "", "If the front door opens to the outside of the house, the door will not hit the shoes.", "外側に開けばドアがくつにぶつからない", "→", "問題", "本文")]) +
 steps([("So（だから）の前が理由。If ～（もし～なら）, the door will not hit the shoes.（ドアはくつにぶつからない）。", ""),
        ("なぜくつがあるの？ → 家の中でくつをはかないので、玄関にくつを置くから（Mr. Belle の文）。", ""),
        ("文の終わりを「～から。」にする。", "")]) +
 grp(ans("（玄関にくつを置くので、）ドアが外側に開けば、ドアがくつにぶつからないから。"),
     touan("この形で書けば4点", "<span class='fill'>日本では家の中でくつをはかず玄関にくつを置くので、玄関のドアが外側に開けば、ドアがくつに当たらないから。</span>")) +
 gen([("くつ箱がないから。", "ドアがくつにぶつからない", "くつ箱は①の話。ポイントではない"), ("くつが外にあるから。", "くつは玄関（中）", "ドアが内側に開くとくつに当たる"),
      ("「～から。」がない", "～から。", "理由を聞かれたら「～から。」で終える")]))

q3 = qcard(2, "問3", "3点", "空欄に入る文を選ぶ",
 prob("空欄 A にあてはまる最も適切なものを、次のア～エの中から一つ選びなさい。<br><span class='en'>Now, many people in those countries have other heating systems in their houses, so【 A 】in winter.</span><br>ア a lot of people visit those countries　イ you can enjoy skiing　ウ they don't need to use fireplaces　エ most of them burn more wood") +
 askline("「今は<b>ほかの暖房装置</b>があるので、冬に【A】」。so（だから）の前が理由、後ろが結果。") +
 link(3, [("so【 A 】in winter", "だから冬に【A】", "have other heating systems in their houses", "家にほかの暖房装置がある", "←理由", "空欄", "本文"),
          ("", "", "They don't need to clean their houses in spring", "春にそうじする必要はない（すすが出ない）", "→次", "空欄", "本文")]) +
 bub("ほかの暖房がある → <b>暖炉を使う必要がない</b> → すすが出ない → 春にそうじする必要がない。流れがつながるのはウ。") +
 ans("ウ") +
 ox([("ア", "たくさんの人がその国を訪れる", "×", "話", "暖房の話とつながらない"), ("イ", "スキーを楽しめる", "×", "話", "スキーの話ではない"),
     ("ウ", "暖炉を使う必要がない", "○", "○", "ほかの暖房がある → 暖炉はいらない"), ("エ", "ほとんどの人がもっとまきを燃やす", "×", "逆", "暖房があるのにまきを多く燃やすはおかしい")]) +
 miss("空欄の<b>前（理由）</b>と<b>後ろ（春にそうじしなくていい）</b>の両方とつながるものを選ぶ。"))

q4 = qcard(2, "問4", "4点", "英語の質問に英語で答える",
 prob("本文③の内容に関する次の質問に、英語で答えなさい。<br><span class='en'>What does Haruka want her classmates to remember to understand other cultures?</span>") +
 askline("「ほかの文化を理解するために、ハルカはクラスメートに<b>何をおぼえておいてほしい</b>か」。") +
 link(4, [("want her classmates to remember", "クラスメートにおぼえておいてほしい", "I think this is an important thing for you to remember to understand other cultures.", "これはおぼえておくべき大切なこと", "＝", "質問", "本文"),
          ("What（何を）", "", "Different people have different ways of living.", "人によって生活のしかたはちがう", "＝this", "質問", "本文")]) +
 bub("this（これ）が指すのは<b>前の文</b>「人によって生活のしかたはちがう」。質問が does Haruka want … なので She wants them to remember (that) ～ で答える。") +
 grp(ans("She wants them to remember (that) different people have different ways of living."),
     touan("この形で書けば4点", "<span class='fill'>She wants them to remember that different people have different ways of living.</span>")) +
 gen([("Different people have different ways of living.", "She wants them to remember …", "質問の形に合わせて主語・動詞から書くと確実"),
      ("She want …", "She wants", "3人称単数の s"), ("spring cleaning", "different ways of living", "春の大掃除は例。大切なことは最後の文")]))

q5 = qcard(2, "問5", "4点", "語句を並べかえる（グラフに合わせる）",
 prob("次は、本文④で述べられているグラフです。本文④の〔　〕内のすべての語句を、本文の流れとグラフに合うように、正しい順序に並べかえて書きなさい。<br><span class='en'>Well,（ than / more / Europe / from / has / Japan / North America / students ）has.</span>" + pic('y21s-graph.png', "75mm")) +
 askline("「じゃあヨーロッパは？」への答え。グラフでは<b>北アメリカ＞ヨーロッパ</b>。") +
 steps([("グラフ：北アメリカのほうがヨーロッパより多い → 主語は <b>North America</b>。", chunks([("North America has", "① 北アメリカは持っている", 1), ("more students", "② より多くの学生を", 2), ("from Japan", "③ 日本からの", 3), ("than Europe", "④ ヨーロッパより", 4)])),
        "more ＋ 名詞 ＋ than ～＝「～より多くの…」。from Japan は students を説明（日本からの学生）。",
        "最後の has は「ヨーロッパが持っている（より）」の has（than Europe has）。"]) +
 grp(ans("North America has more students from Japan than Europe"),
     touan("この形で書けば4点", "Well,（ <span class='fill'>North America has more students from Japan than Europe</span> ）has.")) +
 miss("× Europe has more students … than North America（グラフと逆）　× more from Japan students（from Japan は students のうしろ）"))

q6 = qcard(2, "問6", "各3点", "会話と発表に合う文を選ぶ（2つ）",
 prob("本文①～④の会話と発表の内容と合うように、次の(1)、(2)の英語に続く最も適切なものを、ア～エの中から一つずつ選びなさい。<br>"
      "<span class='en'>(1) Phil wants Haruka<br>ア to call him more often on her tablet computer on rainy days.<br>イ to learn that the front door of his house opens to the inside.<br>ウ to know that he doesn't have a shoe box.<br>エ to look at his shoes carefully because his father bought them abroad.<br>"
      "(2) Haruka says that<br>ア winter is the best of all the seasons for cleaning.<br>イ she is interested in studying abroad in the future to learn English.<br>ウ people stopped doing \"spring cleaning\" after their way of living changed.<br>エ she will choose a country to study in after she thinks about her reasons to study abroad.</span>") +
 askline("(1) フィルがドアを開け閉めして見せた理由。(2) ハルカが言ったこと。") +
 link(6, [("(1) the front door of his house opens to the inside", "ドアが内側に開くと知ってほしい", "Your door opens to the inside of the house. / That's right.", "あなたのドアは内側に開く／その通り", "＝", "(1) イ", "本文"),
          ("(2) choose a country … after she thinks about her reasons", "理由を考えてから国を選ぶ", "think about my reasons for studying abroad, and then I will choose a country", "留学の理由を考えて、それから国を選ぶ", "＝", "(2) エ", "本文")]) +
 ans("(1) イ　(2) エ") +
 ox([("(1)ア", "雨の日にもっと電話してほしい", "×", "話", "そんな話はない"), ("(1)イ", "ドアが内側に開くと知ってほしい", "○", "○", "That's right."),
     ("(1)ウ", "くつ箱がないと知ってほしい", "×", "逆", "that is not the point"), ("(1)エ", "父が外国で買ったくつを見て", "×", "話", "父は外国のドアの話をしただけ"),
     ("(2)ア", "冬がそうじにいちばんいい", "×", "話", "そんなことは言っていない"), ("(2)イ", "英語を学ぶために留学に興味", "×", "話", "理由はこれから考える"),
     ("(2)ウ", "生活が変わって春の大掃除をやめた", "×", "逆", "they still have this custom"), ("(2)エ", "理由を考えてから国を選ぶ", "○", "○", "and then I will choose a country")]) +
 miss("(2)ウは「やめた」が本文と<b>逆</b>（今でも習慣がある）。(2)イの to learn English は本文にない。"))

q7 = qcard(2, "問7", "4点", "会話の（　）に3語の英語を書く",
 prob("次は、後日の Haruka と Mr. Belle の会話です。自然な会話になるように、（　）に適切な3語の英語を書きなさい。<br>"
      "<span class='en'>Haruka: Mr. Belle, I have a question. Can I talk with you now?<br>Mr. Belle: Sure, what do you want to know?<br>Haruka: Can you tell me（　　　）more friends from foreign countries?<br>"
      "Mr. Belle: I think there are many ways. For example, you can take part in many international events, or you can ask your friend in the UK to introduce his friends to you.<br>Haruka: OK! Thank you.</span>") +
 askline("返事が「<b>方法（ways）</b>はたくさんある。たとえば…」→ 質問は「外国の友達を<b>もっと作る方法</b>を教えて」。") +
 kata(["Can you tell me ___how___ ___to___ ___make___ more friends …?"],
      [("how to make", "（友達を）作る方法"), ("how to get", "（友達を）得る方法")],
      note="<b>how to ＋ 動詞の原形</b>＝「～のしかた・～する方法」。友達を作る は make friends。") +
 grp(ans("how to make"), touan("この形で書けば4点", "Can you tell me（ <span class='fill'>how to make</span> ）more friends from foreign countries?　<span class='wc'>how(1) to(2) make(3)＝3語</span>")) +
 gen([("what to make", "how to make", "返事は「方法」。what to ～ は「何を～するか」"), ("how to making", "how to make", "to のあとは原形"), ("how can I make", "3語", "4語になる")]))

D2 = dict(n=2, title="玄関のドア・春の大掃除・留学（Haruka・Phil・Mr. Belle）", pt="28点", head=ASK2 + W2 + P41 + P42 + P43 + P44, qs=[q1, q2, q3, q4, q5, q6, q7])
