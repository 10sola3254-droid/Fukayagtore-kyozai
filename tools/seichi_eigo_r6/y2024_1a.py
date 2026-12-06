# -*- coding: utf-8 -*-
# 2024年度 正智深谷 単願・第1回 英語　大問A〜E
from sg import *

A = Dai("A", "発音（下線部の発音が同じもの）",
 asklist([(1, "f<u>oo</u>d の oo と同じ音", "「ウー」（長い）か「ウ」（短い）か"),
          (2, "l<u>i</u>brary の i と同じ音", "「アイ」か「イ」か")]) +
 '<div class="lead"><b>発音問題のコツ</b>　1語ずつ小さく声に出す。oo と i は2通りの音があるので表で覚える。' +
 tbl(["つづり", "音", "例"],
     [["oo", "{{ウー}}（長い）", "f<u>oo</u>d・n<u>oo</u>n・s<u>oo</u>n・m<u>oo</u>n"], ["oo", "ウ（短い）", "c<u>oo</u>k・l<u>oo</u>k・b<u>oo</u>k・g<u>oo</u>d"],
      ["i", "{{アイ}}", "l<u>i</u>brary・wr<u>i</u>te・t<u>i</u>me"], ["i", "イ", "v<u>i</u>sit・s<u>i</u>t・l<u>i</u>ttle"]]) + '</div>',
 [
 G(1, "food の oo（ウー）",
   "次の単語の下線部と発音が同じものを選びなさい。<br>f<u>oo</u>d　" + CH("① c<u>oo</u>k", "② l<u>oo</u>k", "③ n<u>oo</u>n", "④ b<u>oo</u>k"),
   "f<u>oo</u>d（フード）の oo ＝ のばす「ウー」と同じ音の語。", chunks([("f<u>oo</u>d", "フード → ウー", 1)]),
   "③　n<u>oo</u>n",
   [("①", "c<u>oo</u>k　<b>ク</b>ック", "×", "音がちがう", "短いウ"),
    ("②", "l<u>oo</u>k　<b>ル</b>ック", "×", "音がちがう", "短いウ"),
    ("③", "n<u>oo</u>n　<b>ヌー</b>ン", "○", "同じ音", "長いウー"),
    ("④", "b<u>oo</u>k　<b>ブ</b>ック", "×", "音がちがう", "短いウ")],
   "oo の後ろが <b>k</b>（cook・look・book）は短い「ウ」になりやすい。", head=("", "読み方", "", "音")),
 G(2, "library の i（アイ）",
   "次の単語の下線部と発音が同じものを選びなさい。<br>l<u>i</u>brary　" + CH("① v<u>i</u>sit", "② s<u>i</u>t", "③ wr<u>i</u>te", "④ l<u>i</u>ttle"),
   "l<u>i</u>brary（ライブラリ＝図書館）の i ＝「アイ」と同じ音の語。", chunks([("l<u>i</u>brary", "ライブラリ → アイ", 1)]),
   "③　wr<u>i</u>te",
   [("①", "v<u>i</u>sit　<b>ヴィ</b>ズィット", "×", "音がちがう", "イ"),
    ("②", "s<u>i</u>t　<b>スィ</b>ット", "×", "音がちがう", "イ"),
    ("③", "wr<u>i</u>te　<b>ライ</b>ト", "○", "同じ音", "アイ"),
    ("④", "l<u>i</u>ttle　<b>リ</b>トル", "×", "音がちがう", "イ")],
   "i ＋ 子音 ＋ e（write・time・like）は「アイ」。library も「ライ」。", head=("", "読み方", "", "音")),
 ])

B = Dai("B", "適語（句）選択",
 asklist([(1, "I visited China (　) the summer vacation", "後ろが期間の名前"),
          (2, "He enjoyed (　) tennis", "enjoy のあとの形"),
          (3, "studied hardest (　) us all", "最上級 ＋ of / in"),
          (4, "that (　) boy", "「おどっている」男の子"),
          (5, "“(　) I clean the room now?” — “No, you need not.”", "答えが need not")]) +
 words([("vacation", "ヴェイケイション", "休み"), ("enjoy ～ing", "エンジョイ", "～して楽しむ"), ("hardest", "ハーデスト", "いちばん熱心に"),
        ("need not ～", "ニード ナット", "～する必要はない")]),
 [
 G(1, "during ＋ 期間の名前",
   "Last year, I visited China (　) the summer vacation." + CH("① while", "② during", "③ if", "④ that"),
   "「夏休み（　）中国を訪れた」の（　）。後ろは the summer vacation（名詞）。",
   tbl(["語", "後ろ", "例"], [["{{during}}", "<b>名詞</b>（期間の名前）", "during the summer vacation"], ["while", "<b>主語 ＋ 動詞</b>", "while I was in China"]]), "②　during",
   [("①", "while　〜する間に", "×", "形が合わない", "後ろに主語＋動詞が必要"),
    ("②", "during　〜の間に", "○", "○", "during ＋ 名詞"),
    ("③", "if　もし", "×", "意味が合わない", ""),
    ("④", "that", "×", "形が合わない", "")],
   "while と during は同じ「〜の間」。決め手は<b>後ろが名詞か、文か</b>。"),
 G(2, "enjoy 〜ing",
   "He enjoyed (　) tennis with his friend." + CH("① to play", "② played", "③ has played", "④ playing"),
   "enjoy のあとの動詞の形。",
   chunks([("He enjoyed", "彼は楽しんだ", 1), ("playing tennis", "テニスをすることを", 4), ("with his friend", "友だちと", 2)]) +
   tbl(["後ろが 〜ing だけの動詞", "後ろが to 〜 の動詞"], [["{{enjoy}}・finish・stop", "want・hope・decide"]]), "④　playing",
   [("①", "to play", "×", "形が合わない", "enjoy to 〜 とは言わない"),
    ("②", "played", "×", "形が合わない", ""),
    ("③", "has played", "×", "形が合わない", ""),
    ("④", "playing", "○", "○", "enjoy 〜ing")],
   "enjoy・finish・stop は <b>〜ing</b>。「エフス（e・f・s）は ing」と覚える。"),
 G(3, "最上級 ＋ of ＋ 仲間",
   "He studied hardest (　) us all." + CH("① in", "② of", "③ that", "④ as"),
   "「私たち全員の（　）でいちばん熱心に勉強した」の（　）。後ろは us all（人の集まり＝仲間）。",
   tbl(["形", "後ろ", "例"], [["最上級 ＋ {{of}}", "<b>複数</b>・all・数", "of us all・of the five"], ["最上級 ＋ in", "<b>場所・グループ</b>", "in my class・in Japan"]]), "②　of",
   [("①", "in", "×", "形が合わない", "in の後ろは場所・グループ"),
    ("②", "of", "○", "○", "of ＋ us all（みんなの中で）"),
    ("③", "that", "×", "形が合わない", ""),
    ("④", "as", "×", "形が合わない", "as 〜 as の形")],
   "all が見えたら <b>of</b>。"),
 G(4, "〜ing ＋ 名詞「〜している」",
   "Do you know that (　) boy?" + CH("① dancing", "② to dance", "③ danced", "④ is danced"),
   "「あの（　）男の子を知っていますか」の（　）。",
   chunks([("that", "あの", 1), ("dancing", "おどっている", 4), ("boy", "男の子", 2)]), "①　dancing",
   [("①", "dancing　おどっている", "○", "○", "男の子がおどっている"),
    ("②", "to dance", "×", "形が合わない", "名詞の前に置けない"),
    ("③", "danced　おどられた", "×", "意味が合わない", "男の子がおどられることになる"),
    ("④", "is danced", "×", "形が合わない", "")],
   "男の子は自分で<b>おどる</b>側 → 〜ing。1語なら名詞の<b>前</b>に置く。"),
 G(5, "Must I 〜? — No, you need not.",
   "“(　) I clean the room now?” — “No, you need not.”" + CH("① May", "② Will", "③ Must", "④ Can"),
   "答えが「いいえ、<b>その必要はない</b>」になる質問。",
   flow("Must I 〜?（〜しなければならない？）", "No, you <b>need not</b>.（する必要はない）") +
   tbl(["質問", "No の答え"], [["{{Must}} I 〜?", "No, you need not. / No, you don't have to."], ["May I 〜?", "No, you may not."], ["Can I 〜?", "No, you can't."]]), "③　Must",
   [("①", "May", "×", "話に合わない", "No, you may not. になる"),
    ("②", "Will", "×", "話に合わない", "Will I 〜? はふつう使わない"),
    ("③", "Must", "○", "○", "Must 〜? → No, need not"),
    ("④", "Can", "×", "話に合わない", "No, you can't. になる")],
   "Must の No は must not（〜してはいけない）では<b>ない</b>。「する必要はない」＝ need not / don't have to。"),
 ])

C = Dai("C", "書きかえ（同じ意味になる語句）",
 asklist([(8, "could ＝ (　)", "過去の「できた」"),
          (9, "the way to 〜 ＝ (　) get to 〜", "「行き方」"),
          (10, "whose roof is blue ＝ (　) a blue roof", "「〜を持った」"),
          (11, "not as 〜 as ＝ (　)", "比べる向きを逆に"),
          (12, "said to me, “Close 〜.” ＝ told me (　)", "tell ＋ 人 ＋ to 〜")]) +
 '<div class="lead"><b>書きかえ問題のコツ</b>　上の文と下の文で<b>ちがう所</b>だけを見る。そこが「同じ意味の別の形」。</div>',
 [
 G(8, "could ＝ was able to",
   "He could play the piano well when he was young.<br>He (　) play the piano well when he was young." + CH("① was able to", "② had to", "③ did", "④ might"),
   "could（〜できた）と同じ意味。",
   tbl(["上の文", "下の文"], [["{{could}}（〜できた）", "{{was able to}}（〜できた）"]]), "①　was able to",
   [("①", "was able to　〜できた", "○", "○", "can ＝ be able to"),
    ("②", "had to　〜しなければならなかった", "×", "意味が合わない", ""),
    ("③", "did", "×", "意味が合わない", ""),
    ("④", "might　〜かもしれない", "×", "意味が合わない", "")],
   "be able to の be は時と主語で変える（過去・he → <b>was</b>）。"),
 G(9, "the way to 〜 ＝ how to get to 〜",
   "Will you tell me the way to the station?<br>Will you tell me (　) get to the station?" + CH("① what to", "② where to", "③ how to", "④ when to"),
   "the way to the station（駅への道）と同じ意味。",
   tbl(["上の文", "下の文"], [["{{the way}} to the station（駅への道）", "{{how to}} get to the station（駅への行き方）"]]), "③　how to",
   [("①", "what to　何を〜するか", "×", "意味が合わない", ""),
    ("②", "where to　どこに〜するか", "×", "意味が合わない", "「どこへ着くか」になる"),
    ("③", "how to　どう〜するか", "○", "○", "行き方 ＝ 道"),
    ("④", "when to　いつ〜するか", "×", "意味が合わない", "")],
   "way（道・方法）＝ <b>how</b>（どうやって）。"),
 G(10, "with ＋ 名詞「〜のある」",
   "He lived in a house whose roof is blue.<br>He lived in a house (　) a blue roof." + CH("① in", "② on", "③ for", "④ with"),
   "「屋根が青い家」＝「青い屋根<b>のある</b>家」。",
   tbl(["上の文", "下の文"], [["a house {{whose roof is blue}}（その屋根が青い家）", "a house {{with a blue roof}}（青い屋根のある家）"]]), "④　with",
   [("①", "in　〜の中に", "×", "意味が合わない", ""),
    ("②", "on　〜の上に", "×", "意味が合わない", "屋根の上にあるのではない"),
    ("③", "for　〜のために", "×", "意味が合わない", ""),
    ("④", "with　〜を持った", "○", "○", "a girl with long hair と同じ形")],
   "with は「〜と一緒に」だけでなく「<b>〜を持った・〜のある</b>」。"),
 G(11, "not as 〜 as ＝ 比較級 than（向きを逆に）",
   "My watch is not as expensive as his watch.<br>His watch is (　) my watch." + CH("① as expensive as", "② more expensive than", "③ the most expensive in", "④ not as expensive as"),
   "主語が「私の時計」→「彼の時計」に<b>入れかわった</b>。",
   flow("私の時計は 彼の時計ほど高くない", "つまり", "<b>彼の時計のほうが高い</b>") +
   tbl(["上の文", "下の文"], [["My watch is {{not as expensive as}} his.", "His watch is {{more expensive than}} mine."]]), "②　more expensive than",
   [("①", "as expensive as　同じくらい高い", "×", "意味が合わない", ""),
    ("②", "more expensive than　より高い", "○", "○", "彼の時計のほうが高い"),
    ("③", "the most expensive in", "×", "形が合わない", "2つの比べに最上級は使わない"),
    ("④", "not as expensive as", "×", "逆", "彼の時計のほうが安いことになる")],
   "主語が入れかわったら、<b>意味も逆の形</b>にする。④をそのまま写さない。"),
 G(12, "tell ＋ 人 ＋ to 〜「〜するように言う」",
   "Bob said to me, “Close the door.”<br>Bob told me (　) the door." + CH("① close", "② closing", "③ closed", "④ to close"),
   "「ドアを閉めて」と言った ＝ ドアを閉める<b>ように</b>言った。",
   chunks([("Bob told me", "ボブは私に言った", 1), ("to close", "閉めるように", 4), ("the door", "ドアを", 2)]) +
   tbl(["上の文", "下の文"], [["said to me, “{{Close}} the door.”（命令文）", "told me {{to close}} the door"]]), "④　to close",
   [("①", "close", "×", "形が合わない", ""),
    ("②", "closing", "×", "形が合わない", ""),
    ("③", "closed", "×", "形が合わない", ""),
    ("④", "to close", "○", "○", "tell ＋ 人 ＋ to 〜")],
   "命令文（〜しなさい）→ tell ＋ 人 ＋ <b>to</b> 〜。お願い（Please 〜）なら ask ＋ 人 ＋ to 〜。"),
 ])

CSEL = ("<div style='margin-top:1mm' class='small'>① That's good to hear.　② No, thank you.　③ What can I do?　④ Can I help you?<br>"
        "⑤ You got it.　⑥ What happened to you?　⑦ What about food?　⑧ What time is the airplane leaving?</div>")
D_PASS = passage("本文（台風で飛行機が飛ばない）",
 sl("Hello! / I have to tell you something important. / The airplane can't fly today / because of the typhoon.", "こんにちは！ / 大切なことをお伝えしなければなりません。 / 今日は飛行機が飛べません / 台風のために。", spk="A") +
 sl("Oh, that's not good! / ( 13 )", "ああ、それは困った！ / （13）", spk="B") +
 sl("[[13:We have two choices for you.]] / You can go on an airplane tomorrow, / or we can give you your money back.", "2つの選択肢があります。 / 明日の飛行機に乗るか、 / お金をお返しするかです。", spk="A") +
 sl("I really need to go tomorrow. / ( 14 )", "明日どうしても行かないと。 / （14）", spk="B") +
 sl("[[14:The next airplane goes up in the sky]] / [[14:at 10 in the morning.]]", "次の飛行機は飛び立ちます / 午前10時に。", spk="A") +
 sl("That sounds good. / [[15:Please put me on the airplane]] / [[15:for 10 a.m. tomorrow.]]", "いいですね。 / 飛行機に乗せてください / 明日午前10時の。", spk="B") +
 sl("( 15 ) / [[15:I put you on the 10 a.m. airplane]] / for tomorrow.", "（15） / 午前10時の飛行機にお入れしました / 明日の。", spk="A") +
 sl("What about tonight? / Where will I sleep?", "今夜はどうなりますか？ / どこで寝るんですか？", spk="B") +
 sl("No worries! / We will give you a room in a hotel / to sleep in. / A big bus will take you there.", "ご心配なく！ / ホテルの部屋をご用意します / 寝るための。 / 大きなバスがお連れします。", spk="A") +
 sl("( 16 ) / [[16:I'm hungry.]]", "（16） / おなかがすいています。", spk="B") +
 sl("Oh, I understand! / [[16:We will give you a meal ticket.]] / You can use it / to get free food at the hotel.", "ああ、わかりました！ / 食事券をお渡しします。 / それを使えます / ホテルで無料で食事をするのに。", spk="A") +
 sl("( 17 ) / [[17:Thank you for helping me.]]", "（17） / 助けてくれてありがとう。", spk="B") +
 sl("You're welcome. / We're sorry the airplane can't go today. / Take the bus, / eat some food, / and have a nice sleep.", "どういたしまして。 / 今日は飛行機が飛べず申し訳ありません。 / バスに乗って、 / 食事をして、 / よくお休みください。", spk="A"),
 how="（　）の<b>前</b>と<b>次の人の返事</b>を読む。色は答えの根拠。")

def CQ(n, ttl, around, ask, rows_link, a, oxrows, bub_, miss_=None):
    oxrows = [(r[0], r[1], r[2], ("会話" if r[3] == "○" else r[3]), r[4]) for r in oxrows]
    b = prob(around + CSEL) + askline(ask) + link(n, rows_link, cap="（　）の前後 と 選択肢 をつなぐ") + bub(bub_) + ans(a) + ox(oxrows)
    if miss_:
        b += miss(miss_)
    return card(n, ttl, b)

D = Dai("D", "会話文（適文選択：空港のカウンター）",
 asklist([(13, "飛べないと聞いて、客が言ったこと", "次の係員「選択肢が2つあります」"),
          (14, "明日行きたい、と言ったあと", "次の係員「午前10時です」"),
          (15, "「10時の便に乗せて」への返事", "あとの「お入れしました」"),
          (16, "ホテルの話のあと", "あとの「おなかがすいた」"),
          (17, "食事券をもらったあと", "あとの「ありがとう」")]) +
 words([("typhoon", "タイフーン", "台風"), ("choice", "チョイス", "選択肢"), ("give ～ back", "ギヴ バック", "～を返す"),
        ("put A on B", "プット", "A を B（便）に入れる"), ("No worries.", "ノウ ワリーズ", "ご心配なく"), ("meal ticket", "ミール ティケット", "食事券"),
        ("free", "フリー", "無料の"), ("You got it.", "ユー ガット イット", "かしこまりました")]) + D_PASS,
 [
 CQ(13, "どうすればいいか聞く",
    "A：… The airplane can't fly today because of the typhoon.<br>B：Oh, that's not good! ( 13 )<br>A：We have two choices for you.",
    "飛行機が飛ばないと聞いた客が言ったこと。",
    [("( 13 )", "客の質問", "We have two choices for you.", "2つの選択肢があります（次の返事）", "→", "（　）", "次の返事")],
    "③　What can I do?",
    [("③", "私は何ができますか（どうすれば）", "○", "○", "→ 選択肢を2つ教える"),
     ("④", "お手伝いしましょうか", "×", "人がちがう", "係員が言う言葉"),
     ("⑥", "何があったの？", "×", "話に合わない", "理由（台風）はもう聞いた")],
    "「どうすればいい？」→「2つの<b>選択肢</b>があります」がつながる。"),
 CQ(14, "次の便の時間を聞く",
    "B：I really need to go tomorrow. ( 14 )<br>A：The next airplane goes up in the sky at 10 in the morning.",
    "客の質問。次の返事は「時刻」。",
    [("( 14 )", "客の質問", "at 10 in the morning", "午前10時（次の返事）", "→", "（　）", "次の返事")],
    "⑧　What time is the airplane leaving?",
    [("⑦", "食べ物はどうなりますか", "×", "話に合わない", ""),
     ("⑧", "飛行機は何時に出ますか", "○", "○", "→ 午前10時"),
     ("⑥", "何があったの？", "×", "話に合わない", "")],
    "答えに<b>時刻</b>があれば、質問は What time 〜?"),
 CQ(15, "「かしこまりました」",
    "B：Please put me on the airplane for 10 a.m. tomorrow.<br>A：( 15 ) I put you on the 10 a.m. airplane for tomorrow.",
    "お願いされた係員の返事。",
    [("Please put me on …", "乗せてください（お願い）", "You got it.", "かしこまりました", "→", "前の会話", "選択肢")],
    "⑤　You got it.",
    [("②", "いいえ、けっこうです", "×", "話に合わない", "このあと便に入れている"),
     ("④", "お手伝いしましょうか", "×", "話に合わない", ""),
     ("⑤", "かしこまりました", "○", "○", "→ 10時の便に入れた")],
    "You got it. ＝「<b>承知しました</b>」。お願いにこたえる言葉。"),
 CQ(16, "食べ物について聞く",
    "A：… A big bus will take you there.<br>B：( 16 ) I'm hungry.<br>A：… We will give you a meal ticket.",
    "寝る場所が決まったあと、客が聞いたこと。",
    [("( 16 ) I'm hungry.", "（　）おなかがすいた", "We will give you a meal ticket.", "食事券を渡します（次の返事）", "→", "（　）", "次の返事")],
    "⑦　What about food?",
    [("②", "いいえ、けっこうです", "×", "話に合わない", ""),
     ("⑦", "食べ物はどうなりますか", "○", "○", "おなかがすいた・食事券"),
     ("⑧", "飛行機は何時に出ますか", "×", "話に合わない", "もう聞いた")],
    "前の What about tonight?（今夜は？）と同じ形。What about 〜? ＝「〜はどうなる？」"),
 CQ(17, "安心したときの言葉",
    "A：… We will give you a meal ticket. You can use it to get free food at the hotel.<br>B：( 17 ) Thank you for helping me.",
    "無料で食事ができると聞いた客の言葉。",
    [("free food", "無料で食事ができる（前）", "That's good to hear.", "それはよかった", "→", "前の会話", "選択肢")],
    "①　That's good to hear.",
    [("①", "それを聞いて安心しました", "○", "○", "→ ありがとう"),
     ("②", "いいえ、けっこうです", "×", "話に合わない", "あとの Thank you と合わない"),
     ("⑥", "何があったの？", "×", "話に合わない", "")],
    "That's good to hear. ＝「それは<b>よかった</b>」。よい知らせを聞いたときの返事。"),
 ])

def DQ(n, jp, en, opts, cells, a, how_list, miss_):
    b = (prob(f"{jp}<br>{en}<br>{opts}") + askline("日本文に合う英文を作り、（　）の中で<b>4番目</b>に来る語（句）の番号。") +
         steps(how_list, cap="並べ方") + order_fig(cells) + ans(a))
    if miss_:
        b += miss(miss_)
    return card(n, jp, b)

E = Dai("E", "並べかえ（4番目の語）",
 asklist([(1, "彼女が手に何を持っているのか分からなかった", "間接疑問（what ＋ 主語 ＋ 動詞）"),
          (2, "どんな本が一番好きですか", "What kind of 〜"),
          (3, "ミルクはバターを作るのに使われる", "受け身 ＋ for 〜ing"),
          (4, "ドアを開けたままにしてくれませんか", "keep ＋ もの ＋ 状態"),
          (5, "私が買いたかった本", "名詞 ← 主語 ＋ 動詞")]) +
 '<div class="lead"><b>並べかえの手順</b>（毎回この順）　①骨組み（主語＋動詞）を先に作る → ②「何を」→ ③説明のかたまり → ④<b>全部ならべてから</b>番号を数える。文頭に来る語も小文字になっている。</div>',
 [
 DQ(1, "私は彼女が手に何を持っているのか分かりませんでした。", "I (　) in her hands.", "① know　② had　③ didn't　④ she　⑤ what",
    [("③ didn't", "〜しなかった", 1), ("① know", "分かる", 1), ("⑤ what", "何を", 2), ("{{④ she}}", "彼女が", 4), ("② had", "持っていた", 2)],
    "④　she", ["骨組み：I <b>didn't know</b>（分からなかった）。", "「何を持っているか」→ <b>what she had</b>（疑問詞 ＋ 主語 ＋ 動詞）。"],
    "what did she have にしない。文の中に入った疑問文は<b>ふつうの語順</b>。"),
 DQ(2, "どんな本が一番好きですか。", "What (　) like best?", "① you　② do　③ books　④ of　⑤ kind",
    [("⑤ kind", "種類", 1), ("④ of", "〜の", 1), ("③ books", "本", 1), ("{{② do}}", "", 4), ("① you", "あなたは", 2)],
    "②　do", ["「どんな本」→ <b>What kind of books</b> をひとかたまりで先頭に。", "そのあと疑問文の形 <b>do you</b> like best?"],
    "What kind of 〜 は切りはなさない。"),
 DQ(3, "ミルクはバターやチーズを作るのに使われる。", "Milk (　) and cheese.", "① butter　② for　③ is　④ making　⑤ used",
    [("③ is", "", 1), ("⑤ used", "使われる", 1), ("② for", "〜のために", 2), ("{{④ making}}", "作ること", 4), ("① butter", "バター", 3)],
    "④　making", ["「使われる」→ 受け身 <b>is used</b>。", "「作るのに」→ <b>for making</b>（前置詞のあとは 〜ing）→ butter and cheese。"],
    "for make にしない。前置詞 for のあとは <b>〜ing</b>。"),
 DQ(4, "出て行くときにドアは開けたままにしておいてくれませんか。", "Will you (　) go out?", "① you　② the door　③ when　④ open　⑤ keep",
    [("⑤ keep", "〜のままにする", 1), ("② the door", "ドアを", 2), ("④ open", "開いた状態", 2), ("{{③ when}}", "〜するとき", 4), ("① you", "あなたが", 3)],
    "③　when", ["「〜のままにしておく」→ <b>keep ＋ もの ＋ 状態</b>：keep the door open。", "「出て行くときに」→ when you go out。"],
    "keep open the door にしない。<b>もの → 状態</b>の順。"),
 DQ(5, "私が買いたかった本はお店にありませんでした。", "(　) was not in the bookstore.", "① to　② wanted　③ buy　④ the book　⑤ I",
    [("④ the book", "本", 1), ("⑤ I", "私が", 2), ("② wanted", "〜したかった", 2), ("{{① to}}", "", 4), ("③ buy", "買う", 2)],
    "①　to", ["主語：「本」＋「私が買いたかった」→ the book ← <b>I wanted to buy</b>。", "文の動詞は後ろの was not。"],
    "I から始めない。主語は「本」。"),
 ])
