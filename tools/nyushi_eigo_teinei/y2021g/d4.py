# -*- coding: utf-8 -*-
from tk import *

PM = [("本文①", "Haruka と Phil のビデオ通話。天気【A】→ フィルが玄関のドアを開け閉めして見せる。<b>フィルの家のドアは内側に開く</b>。日本は外側に開く。なぜ？"),
      ("本文②", "学校でベル先生に聞く。<b>家の中でくつをはかない → 玄関にくつ → 外に開けばドアがくつにぶつからない</b>。ほかの例：大掃除は日本は年末、春にする国も"),
      ("本文③", "Haruka のスピーチ。北の国は昔、暖炉で<b>まきを燃やして家を暖めた</b>（並べかえ）→ すす → 春にそうじ＝春の大掃除。今は暖炉を使わないが<b>習慣は残る</b>"),
      ("本文④", "留学の話。グラフ：<b>アジアがいちばん多い</b>、北アメリカ＞ヨーロッパ。外国の文化を学ぶいちばんの方法は外国を訪れること（意見）")]

HEAD = daimon(4, "玄関のドア・春の大掃除・留学（Haruka・Phil・Mr. Belle）", "30点",
    "Haruka がイギリスの友達 Phil とビデオ通話で「玄関のドアの開く向き」の話をし、ALT のベル先生に理由を聞く。そのあと「春の大掃除」のスピーチをして、最後に留学の話をする。"
    "<br>本文は①〜④に分かれている。<b>問題に「本文③」などと書いてあれば、そこだけ読む</b>。",
    [("問1", "空欄 A に入る語句を選ぶ", "3点", 3), ("問2", "Phil wants Haruka に続く文", "4点", 2), ("問3", "理由を日本語で書く", "4点", 3), ("問4", "語句の並べかえ（to make ～ warm）", "4点", 1),
     ("問5", "本文③と合う文", "4点", 2), ("問6", "グラフの ①〜③", "3点", 3), ("問7", "賛成か反対かを2文以上", "4点", 2), ("問8", "（　）に3語以上", "4点", 2)],
    extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "")))

q1 = (qhead("大問4 問1", "空欄 A に入る語句を選ぶ", "3点") +
 mondai("<span class='en'>How【 A 】in your town?</span><br><span class='en'>ア is the weather　イ do you like it　ウ long have you lived　エ much is this book</span>") +
 yaru("ハルカの質問「あなたの町は【A】？」への<b>返事</b>を見て選ぶ。") +
 dougu("How ～? の意味", dt(["", "英語", "意味"], [["ア", "How is the weather?", "<b>天気はどう？</b>"], ["イ", "How do you like it?", "気に入っている？"], ["ウ", "How long have you lived?", "どのくらい住んでいる？"], ["エ", "How much is this book?", "この本はいくら？"]])) +
 first("【A】の<b>すぐあとの返事</b>を読む。", "返事が、質問の答えになっている。") +
 step(1, "前とうしろ", pmap(PM, 0) +
  wg("It's raining today,|*so|I'm reading a book.", "今日は雨|だから|本を読んでいる", "今日は雨だから本を読んでいるよ。", spk="Haruka") +
  wg("!It's sunny|today.", "晴れだよ|今日は", "今日は晴れだよ。", spk="Phil") +
  "<p>雨 ↔ 晴れ。返事が<b>天気</b> → <b>ア</b> How is the weather?</p>") +
 kotae("ア") +
 machi(["ウにする。→ 返事が for ～ years ではない。", "エにする。→ 値段の話は出てこない。"]))

q2 = (qhead("大問4 問2", "Phil wants Haruka に続く文を選ぶ", "4点") +
 mondai("<span class='en'>Phil wants Haruka<br>ア to call him more often on her tablet computer on rainy days.<br>イ to know that he doesn't have a shoe box.<br>"
        "ウ to learn that the front door of his house opens to the inside.<br>エ to look at his shoes because his father bought them abroad.</span>", "フィルはハルカに（　）してほしい。") +
 yaru("フィルがドアを開け閉めして見せた。ハルカに<b>何に気づいてほしかったか</b>を選ぶ。") +
 dougu("会話のヒント", dt(["英語", "意味"], [["that is not the point", "それがポイントではない（ちがう）"], ["That's right.", "その通り（正しい）"]])) +
 first("フィルの返事「<b>not the point</b>」と「<b>That's right.</b>」をさがす。", "どちらに「その通り」と言ったかで決まる。") +
 step(1, "くつ箱は「ポイントではない」", pmap(PM, 0) +
  wg("There are|no shoe boxes.", "～がある|くつ箱がない", "くつ箱がないね。", spk="Haruka") +
  wg("you're right,|*but|!that is not the point.", "その通りだけど|でも|それがポイントじゃない", "その通りだけど、それがポイントじゃないんだ。", spk="Phil")) +
 step(2, "ドアの向きに「その通り」",
  wg("Your door opens|!to the inside|of the house.", "あなたのドアは開く|内側に|家の", "あなたのドアは家の内側に開くんだね。", spk="Haruka") +
  wg("^That's right.", "その通り", "その通り。", spk="Phil") + "<p>→ <b>ウ</b>。</p>") +
 kotae("ウ") +
 machi(["イにする。→ くつ箱がないのは本当だが、フィルは「ポイントじゃない」と言っている。"]))

q3 = (qhead("大問4 問3", "理由を日本語で書く", "4点") +
 mondai("本文②で、Haruka は、外側に開く玄関のドアが日本の家に適しているのはなぜだと述べていますか。日本語で書きなさい。") +
 yaru("「だから外側に開くドアは日本の家に合っている」の <b>So（だから）の前</b>を日本語にする。") +
 dougu("理由の目じるし", dt(["形", "理由はどこ？"], [["A. <b>So,</b> B.（A。だから B）", "So の<b>前</b>"], ["<b>If</b> A, B.", "もし A なら B"]])) +
 first("本文②で <b>good for houses in Japan</b> に線を引く。", "その文の前に理由がある。") +
 step(1, "So の前", pmap(PM, 1) +
  wg("You don't wear shoes|in the house,|*so|you put your shoes|!at the entrance.", "くつをはかない|家の中で|だから|くつを置く|玄関に", "家の中でくつをはかないので、玄関にくつを置く。", spk="Mr. Belle") +
  wg("*If|the front door opens|to the outside,|!the door will not hit|!the shoes.", "もし|玄関のドアが開けば|外側に|ドアはぶつからない|くつに", "外側に開けば、ドアがくつにぶつからない。", spk="Haruka") +
  wg("*So,|front doors opening to the outside|are good|for houses in Japan.", "だから|外側に開く玄関のドアは|合っている|日本の家に", "だから、外側に開くドアは日本の家に合う。", spk="Haruka")) +
 kotae("ドアが外側に開けば、玄関に置いたくつにドアがぶつからないから。", ["日本では家の中でくつをはかず玄関にくつを置くので、玄関のドアが外側に開けば、ドアがくつに当たらないから。"]) +
 machi(["くつ箱がないから、と書く。→ それは本文①でポイントではないと言われた話。", "最後を「～から。」で終えない。→ 理由を聞かれたら「～から。」。"]))

q4 = (qhead("大問4 問4", "語句を並べかえる（～するために）", "4点") +
 mondai("〔 wood ／ their houses ／ burned ／ make ／ to 〕を並べかえなさい。<br><span class='en'>So, people〔　　　　　〕warm.</span>") +
 yaru("「冬は寒い。だから人々は<b>家を暖かくするために、まきを燃やした</b>」の文にする。") +
 dougu("3つのかたまり", tiles([("people", "人々は", 0), ("burned wood", "まきを燃やした", 1, "①"), ("to make", "～するために", 2, "②"), ("their houses warm", "家を暖かく", 4, "③")]) +
  "<p><b>to ＋ 元の形</b> ＝「～するために」。<b>make ＋ 物 ＋ ようす</b> ＝「物を～にする」。</p>") +
 first("people のすぐあとに動詞 burned を置く。", "主語のあとは動詞。to make の make は動詞の場所に置けない。") +
 step(1, "マスに入れる", boxes([("So, people", "", "fix"), ("burned", "燃やした", "a"), ("wood", "まき", "a"), ("to", "", "a"), ("make", "～にする", "a"), ("their", "", "a"), ("houses", "家を", "a"), ("warm.", "暖かく", "fix")])) +
 kotae("burned wood to make their houses", ["So, people〔 <span class='r'>burned wood to make their houses</span> 〕warm."]) +
 machi(["burned their houses と書く。→ 家を燃やしてしまう。燃やすのは wood（まき）。", "to burned と書く。→ to のあとは元の形。burned は people のあと。"]))

q5 = (qhead("大問4 問5", "本文③と合う文を選ぶ", "4点") +
 mondai("<span class='en'>ア December is the best month to clean the whole house for everyone in the world.<br>イ \"Spring cleaning\" meant that people didn't have to clean their houses before winter.<br>"
        "ウ Many people in some northern countries don't use fireplaces now, but the custom of \"spring cleaning\" still continues.<br>エ People live in many different places, but their ways of living are not so different.</span>") +
 yaru("ア〜エの意味を読んで、本文③と<b>ちがうところ</b>をさがして消す。") +
 dougu("消し方", "<p><b>everyone</b>（みんな）・<b>not so different</b>（あまりちがわない）のような言葉は、本文と<b>反対</b>のことが多い。</p>") +
 first("ア〜エを日本語にする。", "日本語にすると、本文とのちがいが見つけやすい。") +
 step(1, "ウの根拠", pmap(PM, 2) +
  wg("they don't need to clean their houses|in spring,|*but|!they still have|!this custom.", "家をそうじする必要はない|春に|でも|今でもある|この習慣が", "春にそうじする必要はないが、今でもこの習慣がある。")) +
 step(2, "1つずつ ○×", ox([("ア", "12月が世界中のだれにとっても大掃除にいちばんいい", "×", "逆", "春にする国もある"),
                       ("イ", "春の大掃除は、冬の前にそうじしなくてよいという意味", "×", "ない", "冬のあとのすすをそうじする"),
                       ("ウ", "今は暖炉を使わないが、春の大掃除の習慣は続いている", "○", "○", "本文と同じ"),
                       ("エ", "いろいろな所に住むが、生活のしかたはあまりちがわない", "×", "逆", "different ways of living（ちがう）")])) +
 kotae("ウ") +
 machi(["エにする。→ 本文の最後は Different people have different ways of living.（ちがう）。"]))

q6 = (qhead("大問4 問6", "グラフの ①〜③ に入る地域を選ぶ", "3点") +
 mondai("本文④で述べられているグラフの空欄 ①～③ にあてはまるものを、ア～ウから一つずつ選びなさい。" + pic("y21g-graph.png", "75mm") + "ア ヨーロッパ　イ 北アメリカ　ウ アジア") +
 yaru("グラフは<b>多い順</b>。① がいちばん多い。本文の<b>比べる言葉</b>で順番を決める。") +
 dougu("比べる言葉", dt(["英語", "意味"], [["the most", "いちばん多い"], ["A has more ～ than B", "A は B より多い"], ["doesn't have the most", "いちばん多くはない"]])) +
 first("<b>the most</b> をさがす。", "いちばんが決まれば、残りは2つを比べるだけ。") +
 step(1, "いちばん多い（①）", pmap(PM, 3) +
  wg("foreign countries in Asia|have|!the most|Japanese students.", "アジアの外国に|いる|いちばん多く|日本人の学生が", "アジアの外国に日本人の学生がいちばん多い。", spk="Haruka") + "<p>① ＝ <b>アジア（ウ）</b></p>") +
 step(2, "② と ③",
  wg("North America|has|!more students from Japan|*than Europe has.", "北アメリカには|いる|日本からの学生がより多く|ヨーロッパよりも", "北アメリカはヨーロッパより多い。", spk="Haruka") +
  "<p>② ＝ <b>北アメリカ（イ）</b>、③ ＝ <b>ヨーロッパ（ア）</b>。</p>" + pic("y21g-grapha.png", "75mm")) +
 kotae("① ウ　② イ　③ ア") +
 machi(["① を北アメリカにする。→ それはベル先生のまちがい。ハルカは「いちばんではない」と言っている。"]))

q7 = (qhead("大問4 問7", "賛成か反対かを2文以上で書く", "4点") +
 mondai("下線部 <span class='en'>the best way to learn about foreign cultures is to visit foreign countries</span> について、あなたの考えを2文以上の英語で書きなさい。1文目は賛成か反対か、2文目以降はその理由。", "外国の文化を学ぶいちばんの方法は、外国を訪れることだ。") +
 yaru("① 1文目：<b>I agree.</b>（賛成）か <b>I don't agree.</b>（反対）　② 2文目：理由。") +
 dougu("そのまま使える文", dt(["", "1文目", "2文目（理由）"], [
     ["賛成", "<b>I agree.</b>", "We can talk with people there and eat their food."],
     ["賛成", "<b>I agree.</b>", "We can see many things with our own eyes."],
     ["反対", "<b>I don't agree.</b>", "We can learn about foreign cultures on the Internet."]]) +
  "<p>理由は <b>We can ～</b>（～できる）で書くとかんたん。</p>") +
 first("1文目を I agree. にする。", "賛成の方が理由（そこでできること）を書きやすい。") +
 step(1, "マスに入れる（賛成の例）", boxes([("I", "私は", "a"), ("agree.", "賛成", "a")]) +
  boxes([("We", "私たちは", "a"), ("can", "できる", "a"), ("talk", "話す", "a"), ("with", "～と", "a"), ("people", "人々", "a"), ("there.", "そこで", "a")])) +
 kotae("下の答案の形", ["I agree.", "We can talk with people there and learn about their lives."]) +
 machi(["I am agree. と書く。→ agree は動詞。am はいらない。", "1文だけ書く。→ 理由の文を入れて2文以上。", "Because we can … だけの文にする。→ We can … と1つの文にする。"]))

q8 = (qhead("大問4 問8", "会話の（　）に3語以上の英語を書く", "4点") +
 mondai("後日の Haruka と Phil の会話です。（　）に適切な3語以上の英語を書きなさい。<br>"
        "<span class='en'>Haruka: I gave a speech in English class a few days ago.<br>Phil:（　　　）about?<br>Haruka: It was about \"spring cleaning.\"<br>Phil: Oh, that's good. I like cleaning in spring.</span>") +
 yaru("返事が「<b>春の大掃除について</b>だったよ」→ 質問は「<b>何について</b>だったの？」。") +
 dougu("返事から質問を決める", dt(["返事", "質問"], [["It <b>was</b> about ～.（何について・過去）", "<b>What was</b> it about?"]]) + "<p>スピーチは数日前 → <b>was</b>（過去）。</p>") +
 first("（　）の<b>あとの返事</b>を読む。", "返事の It was が、質問の was it になる。") +
 step(1, "マスに入れる", boxes([("What", "何", "a"), ("was", "だった", "a"), ("it", "それは", "a"), ("about?", "", "fix")])) +
 kotae("What was it", ["（ <span class='r'>What was it</span> ）about?"], note="What was your speech なども正解") +
 machi(["What is it → スピーチは数日前（過去）なので was。", "What it was → 疑問文は was it の順。"]))

CARDS = [HEAD, q1, q2, q3, q4, q5, q6, q7, q8]
