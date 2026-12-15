# -*- coding: utf-8 -*-
from core import *

ASK4 = asklist([
    (1, "How【 A 】in your town? に入る語句（ア〜エ）", "返事が It's sunny today."),
    (2, "Phil wants Haruka に続く文を選ぶ", "ドアを開け閉めして見せた → 何に気づいてほしい？"),
    (3, "外側に開くドアが日本の家に合う理由（日本語）", "If ～, the door will not hit the shoes."),
    (4, "〔 wood / their houses / burned / make / to 〕の並べかえ", "burned wood（まきを燃やした）＋ to make（～するために）"),
    (5, "本文③（スピーチ）と合う文を選ぶ", "今は暖炉を使わないが、習慣は残っている"),
    (6, "グラフの ①〜③ に入る地域", "いちばん多い＝アジア、北アメリカ＞ヨーロッパ"),
    (7, "下線部に賛成か反対かと理由（2文以上）", "I agree／I don't agree ＋ 理由"),
    (8, "（　）about? に3語以上（何についてのスピーチ？）", "答えが It was about \"spring cleaning.\""),
])

W4 = words([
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
 sl("Hi, Phil. / It's raining today, / so I'm reading a book. / [[1:How【 A 】in your town?]]", "こんにちは、フィル。 / 今日は雨だから / 本を読んでいるよ。 / あなたの町は【A】？", spk="Haruka") +
 sl("[[1:It's sunny today.]] / Haruka, I learned something interesting about Japan. / It was about the entrance of houses.", "今日は晴れだよ。 / ハルカ、日本について面白いことを知ったんだ。 / 家の玄関についてだよ。", spk="Phil") +
 sl("What did you learn?", "何を知ったの？", spk="Haruka") +
 sl("I'll show you. Just a minute. / I'm going to the entrance of my house. / Please look at the front door. / [[2:I am opening it, / and then closing it.]] / Is anything different?", "見せるよ。ちょっと待って。 / 家の玄関に行くね。 / 玄関のドアを見て。 / 開けて、 / 閉めるよ。 / 何かちがう？", spk="Phil") +
 sl("There are no shoe boxes.", "くつ箱がないね。", spk="Haruka") +
 sl("Well, you're right, / but that is not the point.", "うん、その通りだけど、 / それがポイントじゃないんだ。", spk="Phil") +
 sl("Oh, I see! / [[2:Your door opens / to the inside of the house.]] / The front door of my house / opens to the outside.", "ああ、わかった！ / あなたのドアは開くんだね / 家の内側に。 / 私の家の玄関のドアは / 外側に開くよ。", spk="Haruka") +
 sl("That's right. / My father has been to many countries before. / So, I asked him about it. / He said that many front doors in other countries / usually open to the inside.", "その通り。 / 父は前にたくさんの国に行ったことがあるんだ。 / だから父に聞いてみた。 / 父は、外国の多くの玄関のドアは / ふつう内側に開くと言っていたよ。", spk="Phil") +
 sl("Really? / I think many front doors in Japan / open to the outside. / But why do they open to the outside?", "本当？ / 日本の多くの玄関のドアは / 外側に開くと思う。 / でもどうして外側に開くのかな？", spk="Haruka"),
 how="会話文は話す人ごとに。色のついたところが答えの根拠（問の色と同じ）。")

P42 = passage("本文② 学校で Mr. Belle と",
 sl("Mr. Belle, / why do front doors in Japan / open to the outside of the house?", "ベル先生、 / どうして日本の玄関のドアは / 家の外側に開くのですか。", spk="Haruka") +
 sl("There may be a few reasons. / One of them is shoes.", "理由はいくつかあるかもしれない。 / そのうちの1つはくつだよ。", spk="Mr. Belle") +
 sl("Shoes?", "くつ？", spk="Haruka") +
 sl("[[3:You don't wear shoes in the house, / so you put your shoes at the entrance.]]", "家の中ではくつをはかないから、 / くつを玄関に置くよね。", spk="Mr. Belle") +
 sl("Oh, I see! / [[3:If the front door opens to the outside of the house, / {{the door will not hit the shoes}}.]] / [[3:So, front doors opening to the outside / are good for houses in Japan.]]", "ああ、わかった！ / 玄関のドアが家の外側に開けば、 / ドアがくつにぶつからない。 / だから外側に開く玄関のドアは / 日本の家に合っているんだ。", spk="Haruka") +
 sl("That's right.", "その通り。", spk="Mr. Belle") +
 sl("That's interesting. / Do you have any other examples like that?", "おもしろい。 / ほかにもそういう例はありますか。", spk="Haruka") +
 sl("Well, many people in Japan / clean their whole houses / at the end of the year. / But people in some countries / do it in spring.", "そうだね、日本の多くの人は / 大掃除をする / 年末に。 / でもいくつかの国の人は / 春にするんだ。", spk="Mr. Belle") +
 sl("Why do they do it in spring?", "どうして春にするのですか。", spk="Haruka") +
 sl("Why don't you find out / and give a speech about it / in English class next week?", "調べて、 / それについてスピーチしたらどう？ / 来週の英語の授業で。", spk="Mr. Belle") +
 sl("That sounds interesting. / Thank you.", "おもしろそうです。 / ありがとうございます。", spk="Haruka"))

P43 = passage("本文③ Haruka のスピーチ（春の大掃除）",
 sl("When do you clean your whole house? / Most of you will do it in December. / But people in some countries do it in spring. / Why do they do it then?", "みなさんはいつ大掃除をしますか。 / ほとんどの人は12月にするでしょう。 / でもいくつかの国の人は春にします。 / どうしてそのときにするのでしょう。") +
 sl("[[5:In the past, / many houses in some northern countries / had fireplaces.]]", "昔、 / いくつかの北の国の多くの家には / 暖炉がありました。") +
 sl("Winter in these countries is very cold.", "これらの国の冬はとても寒いです。") +
 sl("[[4:So, people〔 wood ／ their houses ／ burned ／ make ／ to 〕warm.]]", "だから、人々は（家を暖かくするためにまきを燃やしました）。") +
 sl("After the cold winter, / there was a lot of soot from the fireplace / in their houses.", "寒い冬のあと、 / 暖炉から出たすすがたくさんありました / 家の中に。") +
 sl("So, they needed to clean their houses in spring. / This is called \"spring cleaning.\"", "だから、春に家をそうじする必要がありました。 / これは「春の大掃除」とよばれます。") +
 sl("[[5:Now, many people in those countries / have other heating systems in their houses, / so they don't need to use fireplaces in winter.]]", "今、それらの国の多くの人は / 家にほかの暖房装置があるので、 / 冬に暖炉を使う必要はありません。") +
 sl("[[5:They don't need to clean their houses in spring, / but {{they still have this custom}}.]]", "春に家をそうじする必要はありませんが、 / 今でもこの習慣があります。") +
 sl("Different people have different ways of living. / I think this is an important thing for you to remember / to understand other cultures.", "人によって生活のしかたはちがいます。 / これはみなさんがおぼえておくべき大切なことだと思います / ほかの文化を理解するために。") +
 '<div class="note2">〔注〕past 過去／northern 北の／fireplace 暖炉／soot すす／heating system 暖房装置／custom 習慣</div>')

P44 = passage("本文④ 留学について（グラフ）",
 sl("It's very interesting / to learn about other cultures.", "とてもおもしろいです / ほかの文化について学ぶのは。", spk="Haruka") +
 sl("Why don't you study abroad in the future?", "将来、留学したらどう？", spk="Mr. Belle") +
 sl("Actually, I often think about it.", "実は、よく考えています。", spk="Haruka") +
 sl("What country do you want to go to?", "どの国に行きたいの？", spk="Mr. Belle") +
 sl("I'm interested in a few countries, / but I haven't decided yet. / A few days ago, / I was looking for some information about studying abroad. / I found a very interesting graph. / Among Europe, Asia, and North America, / which area has the most Japanese students studying abroad, Mr. Belle?", "いくつかの国に興味がありますが、 / まだ決めていません。 / 数日前、 / 留学についての情報をさがしていて、 / とてもおもしろいグラフを見つけました。 / ヨーロッパ、アジア、北アメリカのうち、 / 日本人留学生がいちばん多いのはどの地域だと思いますか、ベル先生。", spk="Haruka") +
 sl("It's North America, right?", "北アメリカでしょう？", spk="Mr. Belle") +
 sl("[[6:North America has a lot of Japanese students, / but it doesn't have the most.]]", "北アメリカにも日本人の学生はたくさんいますが、 / いちばん多くはありません。", spk="Haruka") +
 sl("Then what about Europe?", "じゃあヨーロッパは？", spk="Mr. Belle") +
 sl("[[6:Well, North America has more students from Japan / than Europe has.]] / [[6:Actually, foreign countries in Asia / have {{the most}} Japanese students.]]", "ええと、北アメリカには日本からの学生がより多くいます / ヨーロッパよりも。 / 実は、アジアの外国に / 日本人の学生がいちばん多いんです。", spk="Haruka") +
 sl("Oh, really? I didn't know.", "へえ、本当？知らなかった。", spk="Mr. Belle") +
 sl("I will study a lot / and think about my reasons for studying abroad, / and then I will choose a country.", "たくさん勉強して、 / 留学する理由を考えて、 / それから国を選びます。", spk="Haruka") +
 sl("Good idea. Try your best.", "いい考えだね。がんばって。", spk="Mr. Belle") +
 sl("These days, I often call my friend in the UK. / He told me a lot about his culture. / [[7:But the best way to learn about foreign cultures / is to visit foreign countries.]]", "最近、イギリスの友達によく電話します。 / 彼は自分の文化についてたくさん教えてくれました。 / でも外国の文化を学ぶいちばんの方法は / 外国を訪れることです。", spk="Haruka"))

q1 = qcard(4, "問1", "3点", "空欄に入る語句を選ぶ",
 prob("空欄 A にあてはまる最も適切なものを、次のア～エの中から一つ選びなさい。<br><span class='en'>How【 A 】in your town?</span><br>ア is the weather　イ do you like it　ウ long have you lived　エ much is this book") +
 askline("ハルカの「今日は<b>雨</b>だから本を読んでいる。あなたの町は【A】？」→ 返事は「今日は<b>晴れ</b>だよ」。") +
 link(1, [("How【 A 】in your town?", "あなたの町は【A】？", "It's sunny today.", "今日は晴れだよ", "→答え", "質問", "返事")]) +
 bub("返事が<b>天気</b>（sunny）→ 天気をたずねる <b>How is the weather?</b>（天気はどう？）。") +
 ans("ア") +
 ox([("ア", "天気はどう？", "○", "○", "It's sunny today. と合う"), ("イ", "それは気に入っている？", "×", "話", "返事が天気"),
     ("ウ", "どのくらい住んでいる？", "×", "話", "答えるなら for ～ years"), ("エ", "この本はいくら？", "×", "話", "値段の話ではない")]) +
 miss("空欄の文だけでなく、<b>次の人の返事</b>を読む。返事が質問の答えになっている。"))

q2 = qcard(4, "問2", "4点", "Phil wants Haruka に続く文を選ぶ",
 prob("本文①の内容と合うように、次の英語に続く最も適切なものを、ア～エの中から一つ選びなさい。<br><span class='en'>Phil wants Haruka<br>ア to call him more often on her tablet computer on rainy days.<br>イ to know that he doesn't have a shoe box.<br>"
      "ウ to learn that the front door of his house opens to the inside.<br>エ to look at his shoes because his father bought them abroad.</span>") +
 askline("フィルがドアを<b>開けて閉めて</b>見せた。ハルカに<b>何に気づいてほしかった</b>か。") +
 link(2, [("the front door of his house opens to the inside", "フィルの家のドアは内側に開く", "Your door opens to the inside of the house. / That's right.", "あなたのドアは内側に開く／その通り", "＝", "選択肢ウ", "本文")]) +
 bub("くつ箱がない、には「<b>それがポイントじゃない</b>」。ドアが<b>内側に開く</b>ことに「<b>その通り</b>」→ ウ。") +
 ans("ウ") +
 ox([("ア", "雨の日にもっと電話してほしい", "×", "話", "そんな話はない"),
     ("イ", "くつ箱がないことを知ってほしい", "×", "逆", "that is not the point（ポイントではない）"),
     ("ウ", "家のドアが内側に開くと知ってほしい", "○", "○", "That's right."),
     ("エ", "父が外国で買ったくつを見てほしい", "×", "話", "父は外国のドアの話をしただけ")]) +
 miss("イは本文に出てくる内容（くつ箱がない）だが、フィルは「<b>ポイントじゃない</b>」と言っている。"))

q3 = qcard(4, "問3", "4点", "理由を日本語で書く",
 prob("本文②で、Haruka は、外側に開く玄関のドアが日本の家に適しているのはなぜだと述べていますか。日本語で書きなさい。") +
 askline("So, front doors opening to the outside are good for houses in Japan.（だから～合っている）の<b>前の文</b>が理由。") +
 link(3, [("外側に開くドアが日本の家に適している", "", "So, front doors opening to the outside are good for houses in Japan.", "だから外側に開くドアは日本の家に合う", "＝", "問題", "本文"),
          ("なぜ？", "", "If the front door opens to the outside of the house, the door will not hit the shoes.", "外側に開けばドアがくつにぶつからない", "→", "問題", "本文")]) +
 steps([("So（だから）の前が理由。If ～（もし～なら）, the door will not hit the shoes.（ドアはくつにぶつからない）。", ""),
        ("なぜくつがあるの？ → 家の中でくつをはかないので、玄関にくつを置くから（Mr. Belle の文）。", ""),
        ("文の終わりを「～から。」にする。", "")]) +
 grp(ans("（玄関にくつを置くので、）ドアが外側に開けば、ドアがくつにぶつからないから。"),
     touan("この形で書けば4点", "<span class='fill'>日本では家の中でくつをはかず玄関にくつを置くので、玄関のドアが外側に開けば、ドアがくつに当たらないから。</span>")) +
 gen([("くつ箱がないから。", "ドアがくつにぶつからない", "くつ箱は①の話。ポイントではない"), ("くつが外にあるから。", "くつは玄関（中）", "ドアが内側に開くとくつに当たる"),
      ("「～から。」がない", "～から。", "理由を聞かれたら「～から。」で終える")]))

q4 = qcard(4, "問4", "4点", "語句を並べかえる",
 prob("〔 wood / their houses / burned / make / to 〕内のすべての語句を、本文の流れに合うように、正しい順序に並べかえて書きなさい。<br><span class='en'>So, people〔　　　　　　〕warm.</span>") +
 askline("「冬はとても寒い。だから人々は<b>家を暖かくするために まきを燃やした</b>」の文にする。") +
 steps([("主語 people のあとは動詞 → <b>burned wood</b>（まきを燃やした）。", chunks([("burned wood", "① まきを燃やした", 1), ("to make", "② ～するために", 2), ("their houses", "③ 家を", 3)])),
        "to ＋ 動詞の原形 で「～するために」→ <b>to make</b>。",
        "make ＋ 物 ＋ 形容詞 ＝「物を～にする」→ make <b>their houses warm</b>（家を暖かくする）。"]) +
 grp(ans("burned wood to make their houses"),
     touan("この形で書けば4点", "So, people〔 <span class='fill'>burned wood to make their houses</span> 〕warm.")) +
 miss("× make their houses to burned wood …（burned が to のあと×）　× burned their houses …（家を燃やしてしまう！）"))

q5 = qcard(4, "問5", "4点", "本文③と合う文を選ぶ",
 prob("本文③の内容と合うものを、次のア～エの中から一つ選びなさい。<br><span class='en'>ア December is the best month to clean the whole house for everyone in the world.<br>イ \"Spring cleaning\" meant that people didn't have to clean their houses before winter.<br>"
      "ウ Many people in some northern countries don't use fireplaces now, but the custom of \"spring cleaning\" still continues.<br>エ People live in many different places, but their ways of living are not so different.</span>") +
 askline("ア〜エに1つずつ ○× をつける。") +
 link(5, [("don't use fireplaces now", "今は暖炉を使わない", "they don't need to use fireplaces in winter", "冬に暖炉を使う必要がない", "＝", "選択肢ウ", "本文"),
          ("the custom … still continues", "習慣は今も続いている", "but they still have this custom", "今でもこの習慣がある", "＝", "選択肢ウ", "本文")]) +
 ans("ウ") +
 ox([("ア", "12月が世界中のだれにとっても大掃除にいちばんいい", "×", "逆", "春にする国もある"),
     ("イ", "春の大掃除は冬の前にそうじしなくてよいという意味", "×", "話", "冬のあとのすすをそうじするのが春の大掃除"),
     ("ウ", "今は暖炉を使わないが春の大掃除の習慣は続いている", "○", "○", "they still have this custom"),
     ("エ", "いろいろな所に住むが、生活のしかたはあまりちがわない", "×", "逆", "Different people have different ways of living.")]) +
 miss("エは本文の最後の文と<b>反対</b>（different ↔ not so different）。"))

q6 = qcard(4, "問6", "3点", "グラフの ①〜③ に入る地域を選ぶ",
 prob("次は、本文④で述べられているグラフです。本文の内容と合うように、空欄 ①～③ にあてはまるものを、下のア～ウの中から一つずつ選びなさい。なお、同じ記号を2度以上使うことはありません。" + pic('y21g-graph.png', "80mm") + "ア ヨーロッパ　イ 北アメリカ　ウ アジア") +
 askline("グラフは上から<b>多い順</b>。① がいちばん多い。") +
 link(6, [("① いちばん多い", "", "foreign countries in Asia have the most Japanese students", "アジアにいちばん多い", "→", "グラフ", "本文"),
          ("② と ③", "", "North America has more students from Japan than Europe has.", "北アメリカはヨーロッパより多い", "→", "グラフ", "本文")]) +
 bub("いちばん多い ① ＝<b>アジア</b>。北アメリカ＞ヨーロッパ なので ② ＝<b>北アメリカ</b>、③ ＝<b>ヨーロッパ</b>。" + pic('y21g-grapha.png', "80mm")) +
 ans("① ウ　② イ　③ ア") +
 miss("ベル先生の「北アメリカでしょう？」はまちがい。ハルカの「<b>but it doesn't have the most</b>（いちばんではない）」を読む。"))

q7 = qcard(4, "問7", "4点", "下線部に賛成か反対か、2文以上で書く",
 prob("下線部について、あなたの考えを2文以上の英語で書きなさい。1文目は、賛成か反対かを書きなさい。2文目以降は、その理由が伝わるように書きなさい。<br><span class='en'>the best way to learn about foreign cultures is to visit foreign countries.</span>") +
 askline("下線部「外国の文化を学ぶ<b>いちばんの方法は外国を訪れること</b>」。① 賛成か反対か　② 理由。") +
 kata(["① I ___agree___ ／ I ___don't agree___ with this idea.",
       "② ___I can___ ＋（理由）."],
      [("I agree. I can see many things and talk with people there.", "賛成。そこでいろいろな物を見て、人と話せるから。"),
       ("I agree. I can eat local food and learn about the culture.", "賛成。地元の食べ物を食べて文化を学べるから。"),
       ("I don't agree. We can learn about foreign cultures on the Internet.", "反対。インターネットで外国の文化を学べるから。")],
      note="1文目は <b>I agree.</b>（賛成）か <b>I don't agree.</b>（反対）だけでよい。2文目は I can ～／We can ～ で理由を書くと書きやすい。") +
 touan("答え（例）　この形で書けば4点", "<span class='fill'>I agree with this idea.</span><br>"
       "<span class='fill'>If we visit foreign countries, we can talk with people there and learn about their lives.</span>") +
 gen([("I am agree.", "I agree.", "agree は動詞。am はいらない"), ("1文だけ", "2文以上", "賛成・反対の文＋理由の文"),
      ("I agree. Because …", "I agree. ＋ 文", "Because だけの文（Because I can … だけ）は文として不完全になりやすい")]))

q8 = qcard(4, "問8", "4点", "会話の（　）に3語以上の英語を書く",
 prob("次は、後日の Haruka と Phil のビデオ通話での会話です。自然な会話になるように、（　）に適切な3語以上の英語を書きなさい。<br>"
      "<span class='en'>Haruka: I gave a speech in English class a few days ago.<br>Phil:（　　　）about?<br>Haruka: It was about \"spring cleaning.\"<br>Phil: Oh, that's good. I like cleaning in spring.</span>") +
 askline("返事が「<b>春の大掃除について</b>だったよ」→ 質問は「<b>何について</b>だったの？」。") +
 kata(["___What___ ___was___ ___it___ about?"],
      [("What was it", "それは何についてだった？"), ("What was your speech", "あなたのスピーチは何について？"), ("What did you talk", "何について話したの？")],
      note="「何」は <b>What</b> で始め、疑問文の語順。答えが It <b>was</b> about … なので過去形。") +
 grp(ans("What was it", "What was your speech なども可"), touan("この形で書けば4点", "（ <span class='fill'>What was your speech</span> ）about?　<span class='wc'>What(1) was(2) your(3) speech(4)＝4語</span>")) +
 gen([("What is it", "What was it", "スピーチは数日前（過去）"), ("What it was", "What was it", "疑問文の語順"), ("What about", "3語以上", "about はもう書いてある")]))

D4 = dict(n=4, title="玄関のドア・春の大掃除・留学（Haruka・Phil・Mr. Belle）", pt="30点", head=ASK4 + W4 + P41 + P42 + P43 + P44, qs=[q1, q2, q3, q4, q5, q6, q7, q8])
