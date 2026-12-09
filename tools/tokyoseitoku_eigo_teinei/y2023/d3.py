# -*- coding: utf-8 -*-
from ts import *

PM = [("❶〜❺", "どこにホームステイする？ ハルカ：アメリカに行きたい、両親はニュージーランド。マリ：オーストリア！コアラをだっこしたい → オーストラリアのこと"),
      ("❻〜❽", "ブリスベン。学校の新しい英語の先生がそこの出身。先生「彼らは外のスポーツとビーチが大好き」"),
      ("❾〜❿", "ニュージーランドまで2000キロ以上。ニュージーランドはアメリカより安い → だから両親はそっちが好き"),
      ("⓫", "マリ「たぶんそのほうがいい考えだね。ラム肉とラグビー！」")]

QW = dt(["疑問詞", "意味", "答えるもの"], [["Why ～?", "なぜ？", "理由"], ["What did ～ say?", "何と言った？", "言ったこと（He said ～）"], ["What do ～ think?", "どう思っている？", "考え"]])

HEAD = head(3, "チャット（マリとハルカのホームステイ先）",
    "マリとハルカが、<b>ホームステイ</b>でどの国に行くか話している。マリは<b>オーストラリア</b>（コアラ）、ハルカは<b>アメリカ</b>に行きたいが、両親は安い<b>ニュージーランド</b>がいいと言う。",
    [("(1)", "マリがホームステイしたい理由", 2), ("(2)", "新しい先生がブリスベンについて言ったこと", 2), ("(3)", "ハルカの両親の考え", 2), ("(4)", "マリがハルカの計画をどう思うか", 2)],
    extra=dougu("質問の最初の言葉で、答えるものが決まる", QW) + dougu("チャットの地図（日本語で）", pmap(PM, set(), "")))

q1 = card(3, 1, "マリがホームステイしたい理由",
 en("Why does Mari want to go on a homestay?<br>ア She wants to study about koalas in Australia.　イ She wants to go to America or New Zealand.<br>ウ She wants to have a koala in Austria.　エ She wants to hold a koala in Australia."),
 "マリの <b>I want to ～</b>（～したい）の発言と、<b>国の名前</b>を確かめる。",
 ("似ている国の名前", dt(["英語", "国"], [["Austria（オーストリア）", "ヨーロッパの国。コアラはいない"], ["<span class='r'>Australia</span>（オーストラリア）", "<span class='r'>コアラがいる国</span>"]])),
 ("マリの❸の I want to をさがす。", "したいことは I want to のあと。"),
 [("❸〜❺ を1語ずつ", pmap(PM, 0) +
   wg("I want to|!hold a koala.", "私は～したい|コアラをだっこする", "コアラをだっこしたい。", spk="❸マリ") +
   wg("You mean|^Australia?", "～のことでしょ？|オーストラリア", "オーストラリアのこと？", spk="❹ハルカ") +
   wg("Yeah,|^Australia!", "うん|オーストラリア", "そう、オーストラリア！", spk="❺マリ")),
  ("選択肢を消す", ox([("ア", "コアラについて勉強したい", "×", "ちがう", "study は「それと勉強」だけ"), ("イ", "アメリカかNZに行きたい", "×", "人", "ハルカの話"),
                     ("ウ", "オーストリアでコアラを飼う", "×", "ちがう", "Austria はまちがい"), ("エ", "オーストラリアでコアラをだっこ", "○", "○", "❸〜❺")]))],
 "エ", ["Austria と Australia を見まちがえてウにする。→ マリは❺で Australia に言い直している。"])

q2 = card(3, 2, "新しい先生がブリスベンについて言ったこと",
 en("What did the new teacher say about Brisbane?<br>ア Brisbane is two thousand kilometers from Japan.<br>イ Brisbane people love outdoor sports and going to the beach.<br>ウ It's a great place for outdoor sports and going to the beach.<br>エ It's cheaper than homestay in America."),
 "<b>He said</b>（先生は言った）の文を読み、<b>they</b> がだれかを確かめる。",
 ("they ＝ 彼ら（人）", "<p>He said they love ～ の they は「ブリスベンの<b>人々</b>」。先生の出身地の人たち。</p>"),
 ("ハルカの❽の He said をさがす。", "先生が言ったことは He said のあと。"),
 [("❽ を1語ずつ", pmap(PM, 1) +
   wg("*He said|!they|love|^outdoor sports|and going to the beach.", "先生は言った|彼らは|大好き|外のスポーツ|そしてビーチに行くこと", "先生は、彼ら（ブリスベンの人）は外のスポーツとビーチが大好きだと言った。", spk="❽ハルカ")),
  ("イとウのちがい", dt(["選択肢", "主語", "○×"], [["イ Brisbane people love …", "人々が大好き", "<span class='r'>○</span>"], ["ウ It's a great place for …", "場所がよい", "×（先生は「人々が好き」と言った）"]]) +
   "<p>ア・エは❿のハルカの言葉で、先生の言葉ではない。</p>")],
 "イ", ["ウにする。→ 先生が言ったのは「場所」ではなく「<b>人々</b>が大好き」。"])

q3 = card(3, 3, "ハルカの両親の考え",
 en("What do Haruka's parents think about her homestay plans?<br>ア It is better to go to Australia or New Zealand.　イ She can eat lots of lamb and play rugby.<br>ウ They don't want her to go on a homestay.　エ They don't want to pay too much money."),
 "<b>my parents</b> が出てくる文を読み、<b>so（だから）の前</b>の理由を見る。",
 ("目じるしの言葉", dt(["英語", "意味"], [["A, so B", "A だから B（A が理由）"], ["cheaper", "より安い（cheap の比較）"]])),
 ("ハルカの❿で my parents をさがす。", "so の前に、両親がそう思う理由がある。"),
 [("❿ を1語ずつ", pmap(PM, 2) +
   wg("I think|New Zealand|!is cheaper|than America,|*so|^my parents|like it more.", "～と思う|ニュージーランドは|より安い|アメリカより|だから|両親は|そっちのほうが好き", "NZのほうが安いから、両親はそっちが好き。")),
  ("言いかえ", "<p>安いほうがいい ＝ お金を<b>たくさん払いたくない</b> → <span class='r'>エ</span>。</p>" +
   ox([("ア", "オーストラリアかNZがいい", "×", "一部", "オーストラリアとは言っていない"), ("イ", "ラム肉とラグビー", "×", "人", "マリの言葉"), ("ウ", "ホームステイに反対", "×", "逆", "NZならよい"), ("エ", "お金を払いすぎたくない", "○", "○", "cheaper")]))],
 "エ", ["イにする。→ ラム肉とラグビーは<b>マリ</b>の言葉（⓫）。"])

q4 = card(3, 4, "マリがハルカの計画をどう思うか",
 en("What does Mari think about Haruka's plan?<br>ア Going to New Zealand sounds better for her.　イ Her parents shouldn't think about money.<br>ウ It's a better idea to go to America or Australia.　エ She should ask the new teacher about the food and weather."),
 "マリの最後の発言の <b>that（それ）</b>が何をさすかを、前の発言で見る。",
 ("that ＝ すぐ前の話", "<p>that は「それ」。すぐ前でハルカが話したこと（ニュージーランドに行くこと）をさす。</p>"),
 ("マリの最後の発言⓫を読む。", "ハルカの計画への考えは、最後の発言にある。"),
 [("⓫ を1語ずつ", pmap(PM, [2, 3]) +
   wg("Maybe|!that|'s a better idea.", "たぶん|それ（NZに行くこと）|のほうがいい考えだ", "たぶんそのほうがいい考えだね。", spk="⓫マリ") +
   "<p>ラム肉・ラグビーもニュージーランドの名物 → NZに行くのがいい、と言っている。</p>"),
  ("選択肢を消す", ox([("ア", "NZに行くほうがよさそう", "○", "○", "that ＝ NZ"), ("イ", "両親はお金を考えるべきでない", "×", "ない", ""), ("ウ", "アメリカかオーストラリア", "×", "逆", ""), ("エ", "先生に聞くべき", "×", "人", "❼ マリ自身のこと")]))],
 "ア", ["エにする。→ 先生に聞くのはマリ自身（❼）。ハルカへの考えではない。"])

CARDS = [HEAD, q1, q2, q3, q4]
