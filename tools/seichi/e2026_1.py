# -*- coding: utf-8 -*-
# 2026年度 正智深谷 単願・第1回 英語
from seigen import sl, table, oxtable, cards, mk

META = dict(year=2026, kai="第1回（単願）", subj="英語", chip="中3 英語",
    lead="この1冊だけで、本番の問題と答えの理由がわかるようにしています。英文はかたまりごとに区切り、すぐ下にその部分の日本語訳をつけました。"
         "答えの根拠は<span class='mk'>薄い黄色のマーカー</span>、答えの語は<span class='r'>赤</span>で示しています。",
    lead2="例題（本番の問題）の解説を読んだら、すぐ下の「練習」を解きましょう。練習の答えは点線の下にあります。解いてから見ること。")

MADE = "※練習用に作成した問題です。"

def ch(s):  # 選択肢を1行で
    return f'<br>{s}'

A = dict(id="大問A", title="発音（下線部の発音が同じもの）",
 intro='<div class="intro"><div class="cap">この大問のポイント：つづりが同じでも音がちがう</div>'
  + table(["つづり", "音①", "例", "音②", "例"],
          [["a", "エイ（長い音）", "t<u>a</u>ble・n<u>a</u>tion・m<u>a</u>ke", "ア（エとアの間）", "tr<u>a</u>vel・<u>a</u>pple・c<u>a</u>rry"],
           ["o", "オウ", "ph<u>o</u>ne・contr<u>o</u>l・h<u>o</u>me", "ア（口を大きく）", "pr<u>o</u>blem・f<u>o</u>llow・c<u>o</u>py"]])
  + '<div class="small">見分け方のめやす：「a＋（a・i・u・e・o 以外の文字1つ）＋e」（table・make）や「-tion」（nation）の a は エイ になりやすい。o も同じ形（phone・home）だと オウ。</div></div>',
 qs=[
 dict(no="(1)", ttl="table の a と同じ音", ask="t<u>a</u>ble（テイブル）の a と同じ発音をふくむ語はどれか。",
  prob="t<u>a</u>ble　① tr<u>a</u>vel　② n<u>a</u>tion　③ c<u>a</u>rry　④ <u>a</u>pple",
  fig=table(["語", "読み", "a の音", ""], [["t<u>a</u>ble", "テイブル", "エイ", ""], ["① tr<u>a</u>vel", "トゥ<b>ラ</b>ヴル", "ア", "x:×"],
       ["② n<u>a</u>tion", "<b>ネイ</b>ション", "エイ", "o:○"], ["③ c<u>a</u>rry", "<b>キャ</b>リ", "ア", "x:×"], ["④ <u>a</u>pple", "<b>ア</b>プル", "ア", "x:×"]]),
  ans="②", steps=["table を声に出す → 「テイ」＝ エイ の音。", "4つを読み比べる。「エイ」と読むのは nation（ネイション）だけ。", "残りの3つは「ア」の音なので×。"],
  terms=["nation（ネイション）…国・国民", "travel（トゥラヴル）…旅行する"], miss=["× つづりの a だけを見て決める → 必ず声に出して読み比べる"],
  prac=dict(q="下線部の発音が m<u>a</u>ke と同じものを選びなさい。　① b<u>a</u>g　② n<u>a</u>me　③ h<u>a</u>t　④ c<u>a</u>t",
   hint="make は「メイク」。エイ と読むものをさがす。", a="②", exp="make＝メ<b>イ</b>ク（エイ）。name＝ネ<b>イ</b>ム（エイ）。bag・hat・cat はどれも「ア」。", made=MADE)),
 dict(no="(2)", ttl="phone の o と同じ音", ask="ph<u>o</u>ne（フォウン）の o と同じ発音をふくむ語はどれか。",
  prob="ph<u>o</u>ne　① pr<u>o</u>blem　② f<u>o</u>llow　③ contr<u>o</u>l　④ c<u>o</u>py",
  fig=table(["語", "読み", "o の音", ""], [["ph<u>o</u>ne", "フォウン", "オウ", ""], ["① pr<u>o</u>blem", "プ<b>ラ</b>ブレム", "ア", "x:×"],
       ["② f<u>o</u>llow", "<b>ファ</b>ロウ", "ア", "x:×"], ["③ contr<u>o</u>l", "コント<b>ロウ</b>ル", "オウ", "o:○"], ["④ c<u>o</u>py", "<b>カ</b>ピ", "ア", "x:×"]]),
  ans="③", steps=["phone は「フォウン」＝ オウ の音。", "control は後ろを強く「コントロウル」＝ オウ。", "problem・follow・copy の o は口を大きく開ける「ア」なので×。"],
  terms=["control（コントロウル）…管理する・操作する", "follow（ファロウ）…ついて行く"], miss=["× follow の「ロウ」につられる → 下線部は最初の o（ファ）"],
  prac=dict(q="下線部の発音が h<u>o</u>me と同じものを選びなさい。　① h<u>o</u>t　② b<u>o</u>x　③ n<u>o</u>te　④ st<u>o</u>p",
   hint="home は「ホウム」。オウ と読むものをさがす。", a="③", exp="home＝ホウム（オウ）。note＝ノウト（オウ）。hot・box・stop は「ア」に近い音。", made=MADE)),
])

def bq(no, ttl, ask, en, choices, ans, fig, steps, terms, miss, prac):
    return dict(no=no, ttl=ttl, ask=ask, prob=f"{en}{ch(choices)}", fig=fig, ans=ans, steps=steps, terms=terms, miss=miss, prac=prac)

B = dict(id="大問B", title="適語（句）選択",
 intro='<div class="intro"><div class="cap">この大問の重要表現</div>'
  + table(["表現", "発音", "意味"],
     [["one of ＋ 複数形", "ワン オヴ", "〜のうちの1人・1つ（単数あつかい）"], ["have lived since 〜", "ハヴ リヴド スィンス", "〜からずっと住んでいる（現在完了）"],
      ["命令文, and 〜", "アンド", "…しなさい、そうすれば〜"], ["like A better", "ベタァ", "Aのほうが好き"], ["want to ＋ 動詞の原形", "ワントゥ", "〜したい"],
      ["so 〜 that …", "ソウ ザット", "とても〜なので…"], ["be famous for 〜", "フェイマス フォー", "〜で有名だ"], ["人 ＋ who ＋ 動詞", "フー", "〜する人（関係代名詞）"]]) + '</div>',
 qs=[
 bq("(1)", "主語が単数・過去 → be動詞", "One of my classmates（クラスメートの1人）に合う be動詞はどれか。",
    "One of my classmates (　) absent from school yesterday.", "① is　② are　③ was　④ were", "③ was",
    table(["主語", "今", "過去"], [["[[One]] of my classmates（1人＝単数）", "is", "{{was}}"], ["my classmates（複数）", "are", "were"]])
    + '<div class="bub">yesterday（昨日）があるので過去。主語の中心は One（1人）。</div>',
    ["主語の中心をさがす → One（1人）＝単数。classmates にだまされない。", "yesterday → 過去の文。", "単数・過去の be動詞 → was。"],
    ["be absent from 〜（アブセント）…〜を休む"], ["× classmates を見て were → 中心は One"],
    dict(q="One of the boys (　) playing soccer now.　① is　② are　③ was　④ were", hint="中心は One。now は「今」。", a="① is",
         exp="主語の中心は One（単数）。now があるので今の文 → is。「男の子たちの1人は今サッカーをしている」", made=MADE)),
 bq("(2)", "「〜のもの」＝所有代名詞", "「いすの下のペンは（　）だ」に入る「〜のもの」はどれか。",
    "The pen under the chair is (　).", "① your　② their　③ her　④ his", "④ his",
    table(["〜の", "〜のもの"], [["my", "mine"], ["your", "yours"], ["her", "hers"], ["their", "theirs"], ["[[his]]", "{{his}}（同じ形）"]])
    + '<div class="bub">文の最後に名詞がない → 「〜のもの」が入る。</div>',
    ["is のあとに名詞がない → 「〜のもの」の形が必要。", "your・their・her は後ろに名詞が必要（your pen など）。", "his は「彼の」「彼のもの」の両方に使える → his。"],
    ["mine（マイン）…私のもの", "theirs（ゼアズ）…彼らのもの"], ["× her を選ぶ → 「彼女のもの」は hers"],
    dict(q="This bag is not mine. It's (　).　① my　② your　③ yours　④ her", hint="文の最後に名詞がない。「あなたのもの」は？", a="③ yours",
         exp="It's のあとに名詞がない → 「〜のもの」。your→yours。「このかばんは私のものではない。あなたのものだ」", made=MADE)),
 bq("(3)", "a very good のあと → 名詞", "a very good（とても良い）のあとに入る「料理人」はどれか。",
    "My mother is a very good (　).", "① cooks　② cooker　③ cooked　④ cook", "④ cook",
    cards(["a", "very good", "[ 名詞 ]"], "c1") + '<br>' + table(["語", "意味", ""], [["cook", "料理人・料理する", "o:○"], ["cooker", "調理器具（なべ・コンロ）", "x:×"], ["cooks", "料理する（三単現）", "x:×"], ["cooked", "料理した", "x:×"]]),
    ["a と good のあと → 名詞（人・もの）が入る。", "「とても良い料理人」＝ a very good cook。", "cooker は「調理器具」なので人ではない。"],
    ["cook（クック）…料理人・料理する"], ["× cooker を「料理する人」と思う → cooker は道具"],
    dict(q="He is a fast (　). He runs 100 m in 11 seconds.　① run　② runner　③ running　④ ran", hint="a fast のあと → 人を表す名詞。", a="② runner",
         exp="a fast のあとは名詞。「走る人」＝ runner。「彼は足の速い走者だ」", made=MADE)),
 bq("(4)", "since 〜 → 現在完了（継続）", "since last Monday（先週の月曜日から）に合う形はどれか。",
    "I (　) here since last Monday.", "① have lived　② lived　③ live　④ am living for", "① have lived",
    '<div>先週の月曜日 ──────▶ 今</div><div class="small">　　(ずっと住んでいる)</div>' + cards(["{{have lived}}", "[[since]] last Monday"], "c1"),
    ["since「〜から（ずっと）」がある → 現在完了「have＋過去分詞」。", "live の過去分詞は lived → have lived。"],
    ["since（スィンス）…〜から・〜以来", "for 〜 …〜の間"], ["× lived（過去）→ 今も続くので現在完了"],
    dict(q="She (　) English for three years.　① studies　② has studied　③ studied　④ is study", hint="for three years「3年間（ずっと）」", a="② has studied",
         exp="for three years（3年間ずっと）→ 現在完了 has＋過去分詞。主語 She なので has studied。", made=MADE)),
 bq("(5)", "命令文, and 〜", "「早起きしなさい、（　）もっと時間ができる」に入る語はどれか。",
    "Get up early, (　) you will have more time.", "① or　② and　③ when　④ if", "② and",
    table(["形", "意味"], [["命令文, {{and}} 〜", "…しなさい、そうすれば〜（良いこと）"], ["命令文, or 〜", "…しなさい、さもないと〜（悪いこと）"]])
    + '<div class="bub">後ろが「もっと時間ができる」＝良いこと → and</div>',
    ["Get up early ＝ 命令文。", "後ろが良い結果（時間が増える）→ and。"],
    ["get up early（ゲタップ アーリィ）…早起きする"], ["× or → 「さもないと」なので後ろは悪いこと"],
    dict(q="Hurry up, (　) you will miss the bus.　① and　② or　③ but　④ so", hint="「バスに乗りおくれる」は良いこと？悪いこと？", a="② or",
         exp="後ろが悪い結果（バスに乗りおくれる）→ 命令文, or 〜「急ぎなさい、さもないとバスに乗りおくれますよ」", made=MADE)),
 bq("(6)", "Which do you like better, A or B?", "「紅茶とコーヒーではどちらが（　）好きですか」に入る語はどれか。",
    "Which do you like (　), tea or coffee?", "① much　② more　③ well　④ better", "④ better",
    cards(["Which", "do you like", "{{better}}", ", A or B?"], "c2") + '<div class="small">like の比較は better（もっと好き）・the best（いちばん好き）</div>',
    ["2つのうち「どちらが好きか」→ 比べる文。", "like に使う比較の語は better。"],
    ["better（ベタァ）…よりよく・もっと"], ["× more → like のときは better"],
    dict(q="I like summer the (　) of all seasons.　① good　② well　③ better　④ best", hint="of all seasons「すべての季節の中で」→ いちばん", a="④ best",
         exp="「いちばん好き」＝ like 〜 the best。of all seasons があるので best。", made=MADE)),
 bq("(7)", "want to ＋ 動詞の原形", "wanted のあとに入る正しい形はどれか。",
    "Kelly wanted (　) with Nancy at the party yesterday.", "① talk　② talked　③ to talk　④ talking", "③ to talk",
    cards(["wanted", "{{to talk}}"], "c1") + '<div class="small">want to ＋ 原形 ＝ 〜したい（want 〜ing とは言わない）</div>',
    ["wanted のあと → to ＋ 動詞の原形。", "yesterday があっても to のあとは原形のまま。"],
    ["want to 〜（ワントゥ）…〜したい"], ["× talked（過去形）→ 過去は wanted で表している"],
    dict(q="I wanted (　) the movie last night.　① see　② saw　③ to see　④ seeing", hint="wanted のあと。to のあとは原形。", a="③ to see",
         exp="want to ＋ 原形「〜したい」。過去なので wanted、to のあとは原形 see。", made=MADE)),
 bq("(8)", "so 〜 that …", "後ろに that（〜なので）がある。（　）に入る語はどれか。",
    "The evening sun was (　) beautiful that everyone looked at it for a long time.", "① so　② as　③ too　④ very", "① so",
    cards(["{{so}} beautiful", "[[that]] everyone looked …"], "c3") + '<div class="small">とても美しかった → だから → みんな長い間見た</div>',
    ["後ろに that ＋ 文 がある。", "so 〜 that …「とても〜なので…」の形 → so。"],
    ["so 〜 that …（ソウ ザット）…とても〜なので…"], ["× very → very には that が続かない"],
    dict(q="I was (　) tired that I went to bed early.　① too　② very　③ so　④ much", hint="後ろに that がある。", a="③ so",
         exp="so 〜 that …「とても疲れていたので早く寝た」。", made=MADE)),
 bq("(9)", "be famous for 〜", "「この公園は春の美しい花で（　）だ」に入る語はどれか。",
    "This park is (　) for its beautiful flowers in spring.", "① famous　② same　③ kind　④ different", "① famous",
    cards(["is", "{{famous}}", "[[for]] its beautiful flowers"], "c2"),
    ["後ろの for がヒント。", "be famous for 〜「〜で有名だ」→ famous。"],
    ["famous（フェイマス）…有名な", "be different from 〜 …〜とちがう"], ["× different → for ではなく from が続く"],
    dict(q="Kyoto is famous (　) its old temples.　① at　② for　③ in　④ with", hint="be famous ○○ 〜「〜で有名だ」", a="② for",
         exp="be famous for 〜「〜で有名だ」。「京都は古いお寺で有名だ」", made=MADE)),
 bq("(10)", "人 ＋ who ＋ 動詞（関係代名詞）", "The girl（人）を後ろから説明する語はどれか。",
    "The girl (　) is talking with Tom is my sister.", "① which　② whose　③ who　④ whom", "③ who",
    '<div>' + cards(["The girl"], "c1") + '<span class="arrow">←</span>' + cards(["{{who}} is talking with Tom"], "c2") + '</div>'
    + cards(["is my sister"], "c3") + '<div class="small">「トムと話している少女」は私の姉（妹）だ</div>',
    ["先行詞 The girl は「人」。", "すぐ後ろに動詞（is talking）→ 主格の who。"],
    ["関係代名詞 who（フー）…人を説明", "which（ウィッチ）…もの・動物を説明"], ["× which → 人には使わない"],
    dict(q="I have a friend (　) lives in Canada.　① which　② who　③ whose　④ what", hint="a friend は人。すぐ後ろは動詞 lives。", a="② who",
         exp="人（a friend）＋ 動詞 lives → who。「私にはカナダに住む友達がいる」", made=MADE)),
])

CSEL = "① What happened to you?　② May I talk to Jane?　③ What are you talking about?　④ How do you go to her house?<br>⑤ Shall I send your message to Jane?　⑥ However, she should be back soon.　⑦ I will make sure she gets your message.　⑧ I'm a little worried that Jane has gone out."
C_PASS = ('<div class="passage"><div class="cap">本文（会話）とスラッシュ訳</div>'
 + sl("Hello, / this is Mrs. Arena speaking.", "もしもし / こちらはアリーナです", "Arena")
 + sl("Hello, Mrs. Arena. / This is Nao calling. / ( 13 )", "もしもし、アリーナさん / ナオです / {{ジェーンと話せますか}}", "Nao")
 + sl("Hello, Nao. / Unfortunately, / Jane isn't home / at the moment / because she went out / a little while ago. / ( 14 )", "こんにちは、ナオ / あいにく / ジェーンは家にいない / 今 / 出かけたので / 少し前に / {{でもすぐに戻るはずよ}}", "Arena")
 + sl("Oh, I see. / Well, Jane and I / were planning to visit / our teacher / at her house / this afternoon.", "ああ、そうですか / ええと、ジェーンと私は / 訪ねる予定でした / 先生を / 先生の家に / 今日の午後", "Nao")
 + sl("I really want to go / with her, / but I'm afraid / I can't go / this time.", "本当に行きたい / 彼女と / でも残念ながら / 行けません / 今回は", "Nao")
 + sl("I understand. / ( 15 )", "わかったわ / {{何があったの}}", "Arena")
 + sl("My mother isn't feeling well / right now, / so I have to stay home / to take care of her.", "母の体調が良くない / 今 / だから家にいなければならない / 母の看病をするために", "Nao")
 + sl("That's too bad. / I hope / your mother feels better soon. / ( 16 )", "お気の毒に / 〜だといいわね / お母さんがすぐ良くなる / {{ジェーンにメッセージを伝えましょうか}}", "Arena")
 + sl("Yes, please. / I'd appreciate it / if you could tell her / about my situation.", "はい、お願いします / ありがたいです / 彼女に伝えていただけたら / 私の事情を", "Nao")
 + sl("Of course. / ( 17 )", "もちろんよ / {{必ず彼女に伝えるわね}}", "Arena")
 + sl("Thank you very much / for your help. / Goodbye for now.", "本当にありがとうございます / 助けてくれて / それでは、さようなら", "Nao")
 + '</div>')

def cq(no, ttl, ask, around, ans, why_fig, steps, terms, miss, prac):
    return dict(no=no, ttl=ttl, ask=ask, prob=f"{around}<br><span class='small'>{CSEL}</span>", fig=why_fig, ans=ans, steps=steps, terms=terms, miss=miss, prac=prac)

def three(q, base, a):
    return f'<div class="box3"><div><b>聞かれていること</b>{q}</div><div><b>本文の根拠</b>{mk(base)}</div><div><b>答え</b><span class="r">{a}</span></div></div>'

C = dict(id="大問C", title="電話の会話文（適文選択）", passage=C_PASS,
 intro='<div class="intro"><div class="cap">この大問の重要表現（電話）</div>'
  + table(["表現", "発音", "意味"], [["This is 〜 calling.", "ディスィズ 〜 コーリング", "（電話で）こちらは〜です"], ["May I talk to 〜?", "メイ アイ トーク トゥ", "〜さんをお願いします"],
     ["What happened (to you)?", "ワット ハプンド", "何があったの？"], ["Shall I 〜?", "シャル アイ", "（私が）〜しましょうか"], ["make sure 〜", "メイク シュア", "必ず〜する"], ["take care of 〜", "テイク ケア オヴ", "〜の世話をする"]]) + '</div>',
 qs=[
 cq("13", "電話をかけた人が最初に言うこと", "ナオは何のために電話したのか。", "Nao：This is Nao calling. ( 13 )<br>Mrs. Arena：…Jane isn't home at the moment …", "② May I talk to Jane?",
    three("ナオは何と言った？", "次に「[[ジェーンは今、家にいない]]」と答えている", "ジェーンと話したい → ②"),
    ["次の人の返事を見る：「ジェーンは今いない」。", "→ ナオは「ジェーンと話せますか」と言ったはず → ②。"],
    ["May I talk to 〜?…〜さんをお願いします"], ["× ⑧（ジェーンが出かけて心配）→ まだ出かけたことを知らない"],
    dict(q="A: Hello. This is Ken. (　)<br>B: Sorry, he's out now.　① May I speak to Tom?　② What's wrong?　③ Here you are.", hint="B は「彼は今出かけている」と答えた。", a="① May I speak to Tom?",
         exp="B が「彼は今いない」と答えている → A は「トムをお願いします」と言った。", made=MADE)),
 cq("14", "「今いない」に続く言葉", "「ジェーンは少し前に出かけて今いない」に続く言葉はどれか。", "Mrs. Arena：Jane isn't home at the moment because she went out a little while ago. ( 14 )", "⑥ However, she should be back soon.",
    three("いないと言ったあと何と言う？", "[[Jane isn't home]]（今いない）", "でもすぐ戻る → ⑥"),
    ["前の文：「今いない」。", "However（しかし）でつなぐと「でもすぐ戻るはず」→ 自然。"],
    ["however（ハウエヴァ）…しかし", "should be back…戻るはず"], ["× ⑤ → ナオの事情を聞く前にメッセージの話はしない"],
    dict(q="A: Is Mike home?<br>B: No, he went to the store. (　)　① However, he'll be back in ten minutes.　② He likes stores.　③ What time is it?", hint="「今いない」に続けて、自然な言葉は？", a="①",
         exp="「店に行った」→「でも10分で戻るよ」と続けるのが自然。", made=MADE)),
 cq("15", "相手の事情をたずねる", "ナオの「今回は行けない」を聞いたアリーナ夫人の質問はどれか。", "Nao：…I'm afraid I can't go this time.<br>Mrs. Arena：I understand. ( 15 )<br>Nao：My mother isn't feeling well right now, …", "① What happened to you?",
    three("アリーナ夫人の質問は？", "次にナオが[[理由（母の体調が悪い）]]を説明", "何があったの → ①"),
    ["次のナオの言葉＝事情の説明。", "事情をたずねる質問 → What happened to you?"],
    ["What happened?…何があったの？", "I'm afraid 〜…残念ながら〜"], ["× ③ What are you talking about? → 「何の話？」で意味がずれる"],
    dict(q="A: I can't come to the party.<br>B: (　)<br>A: I have a bad cold.　① What happened?　② Where is it?　③ How much is it?", hint="A は次に理由（ひどいかぜ）を言っている。", a="① What happened?",
         exp="次に理由を説明しているので「何があったの？」とたずねた。", made=MADE)),
 cq("16", "「〜しましょうか」と申し出る", "ナオが Yes, please. と答える質問はどれか。", "Mrs. Arena：I hope your mother feels better soon. ( 16 )<br>Nao：Yes, please. I'd appreciate it if you could tell her about my situation.", "⑤ Shall I send your message to Jane?",
    three("Yes, please. で答える質問は？", "[[tell her about my situation]]（彼女に事情を伝えて）", "伝えましょうか → ⑤"),
    ["Yes, please. は「〜しましょうか？」への答え。", "続けて「彼女に事情を伝えて」→ メッセージを伝えましょうか → ⑤。"],
    ["Shall I 〜?…〜しましょうか", "appreciate（アプリーシエイト）…感謝する"], ["× ⑦ → 申し出ではなく約束の文なので Yes, please. と合わない"],
    dict(q="A: It's hot in this room. (　)<br>B: Yes, please.　① Shall I open the window?　② Is it hot?　③ Where is the window?", hint="Yes, please.「お願いします」で答える質問は？", a="① Shall I open the window?",
         exp="Yes, please. は Shall I 〜?「〜しましょうか」への答え。", made=MADE)),
 cq("17", "「必ず伝えるね」と約束する", "Of course. に続く言葉はどれか。", "Nao：I'd appreciate it if you could tell her about my situation.<br>Mrs. Arena：Of course. ( 17 )<br>Nao：Thank you very much for your help.", "⑦ I will make sure she gets your message.",
    three("Of course. のあと何と言う？", "ナオが[[Thank you very much for your help]]", "必ず伝える → ⑦"),
    ["「伝えてください」「もちろん」のあと。", "ナオがお礼 → 「必ずメッセージを伝えるわね」→ ⑦。"],
    ["make sure 〜（メイク シュア）…必ず〜する"], ["× ⑤ → もう頼まれたあとなので「伝えましょうか」はおかしい"],
    dict(q="A: Please tell Ms. Sato I'll be late.<br>B: OK. (　)<br>A: Thanks.　① I'll make sure she knows.　② Who is she?　③ Are you late?", hint="頼まれて OK と言ったあと、約束の言葉は？", a="①",
         exp="「必ず彼女に伝えます」と約束 → お礼が続く。", made=MADE)),
])

def dq(no, jp, en, words, order_en, ans, fig, steps, terms, miss, prac):
    return dict(no=no, ttl=jp, ask=f"「{jp}」の英文で、（　）の中の4番目に来る語の番号。", prob=f"{jp}<br>{en}<br>{words}", fig=fig, ans=ans,
                steps=steps, terms=terms, miss=miss, prac=prac)

D = dict(id="大問D", title="並べかえ（4番目の語）",
 intro='<div class="intro"><div class="cap">並べかえの手順（毎回この順で）</div>①文の種類（ふつう・疑問・命令）→ ②主語 → ③動詞のかたまり → ④何を・だれに → ⑤時・場所 → ⑥残りの語。<br>'
  + table(["型", "意味"], [["too 〜 for 人 to …", "人にとって〜すぎて…できない"], ["make ＋ 人 ＋ 形容詞", "人を〜（の状態）にする"], ["名詞 ＋ 〜ing ＋ 語句", "〜している名詞（後ろから説明）"],
     ["Do you know ＋ 疑問詞 ＋ 主語 ＋ 動詞", "〜か知っていますか（間接疑問）"], ["anything ＋ 主語 ＋ 動詞", "〜が…できること（関係代名詞の省略）"]]) + '</div>',
 qs=[
 dq("(1)", "そのコーヒーは熱すぎて飲めませんでした。", "The coffee was (　) drink.", "① for　② too　③ me　④ to　⑤ hot", "", "③ me",
    cards(["② too", "⑤ hot"], "c1") + cards(["① for", "{{③ me}}"], "c2") + cards(["④ to"], "c3") + " drink."
    + '<div class="small">1 too 2 hot 3 for <span class="r">4 me</span> 5 to</div>',
    ["「熱すぎて〜できない」→ too 〜 to … の型。", "「私には」→ for me を too hot と to の間に入れる。", "too hot for me to drink → 4番目は me。"],
    ["too 〜 to …（トゥー）…〜すぎて…できない"], ["× too hot to for me → for me は to の前"],
    dict(q="この本は難しすぎて私には読めない。<br>This book is (① for ② difficult ③ to ④ too ⑤ me) read. 4番目は？", hint="too ＋ 形容詞 ＋ for 人 ＋ to。", a="⑤ me",
         exp="too difficult for me to read → 1 too 2 difficult 3 for {{4 me}} 5 to。4番目は me（⑤）。", made=MADE)),
 dq("(2)", "トムのスピーチを聞いて彼の友達はうれしくなった。", "Tom's (　).", "① speech　② his　③ made　④ friends　⑤ happy", "", "④ friends",
    cards(["① speech"], "c1") + cards(["③ made"], "c2") + cards(["② his", "{{④ friends}}"], "c3") + cards(["⑤ happy"], "c4")
    + '<div class="small">トムのスピーチが　〜にした　彼の友達を　うれしい状態に</div>',
    ["日本語を「トムのスピーチが彼の友達をうれしくした」と言いかえる。", "make ＋ 人 ＋ 形容詞 → made his friends happy。", "speech made his friends happy → 4番目は friends。"],
    ["make 人 happy…人をうれしくする"], ["× 「友達が」を主語にする → 主語は Tom's speech"],
    dict(q="その知らせを聞いて私たちは悲しくなった。<br>The news (① sad ② us ③ made). 2番目は？", hint="make ＋ 人 ＋ 形容詞。", a="② us",
         exp="The news made us sad. → 1 made 2 us 3 sad。2番目は us。", made=MADE)),
 dq("(3)", "ギターを弾いているあの背の高い女の子は誰ですか。", "Who is that (　)?", "① tall　② guitar　③ the　④ girl　⑤ playing", "", "③ the",
    cards(["① tall", "④ girl"], "c1") + '<span class="arrow">←</span>' + cards(["⑤ playing", "{{③ the}}", "② guitar"], "c2")
    + '<div class="small">あの背の高い女の子 ← ギターを弾いている</div>',
    ["骨組み：Who is that tall girl?", "「ギターを弾いている」は girl のあと → playing the guitar。", "tall girl playing the guitar → 4番目は the。"],
    ["play the guitar…ギターを弾く（楽器に the）"], ["× playing を girl の前に置く → 語句がつくと後ろから"],
    dict(q="公園で走っているあの男の子を知っていますか。<br>Do you know that (① running ② in ③ boy ④ the ⑤ park)? 3番目は？", hint="that boy のあとに「公園で走っている」。", a="② in",
         exp="that boy running in the park → 1 boy 2 running 3 in 4 the 5 park。3番目は in。", made=MADE)),
 dq("(4)", "彼がどこに住んでいるのか知っていますか。", "Do (　)?", "① know　② lives　③ where　④ he　⑤ you", "", "④ he",
    cards(["⑤ you", "① know"], "c1") + cards(["③ where", "{{④ he}}", "② lives"], "c2")
    + '<div class="small">疑問詞のあとはふつうの文の順（主語 → 動詞）</div>',
    ["骨組み：Do you know 〜?", "「彼がどこに住んでいるか」→ where he lives（主語 → 動詞の順）。", "you know where he lives → 4番目は he。"],
    ["間接疑問…疑問詞 ＋ 主語 ＋ 動詞"], ["× where does he live → 文の中では does を使わない"],
    dict(q="彼女が何を買ったか教えて。<br>Tell me (① bought ② she ③ what). 2番目は？", hint="what ＋ 主語 ＋ 動詞。", a="② she",
         exp="Tell me what she bought. → 1 what 2 she 3 bought。", made=MADE)),
 dq("(5)", "私があなたに何かできることはありますか。", "Is there (　) you?", "① I　② can　③ anything　④ for　⑤ do", "", "⑤ do",
    cards(["③ anything"], "c1") + '<span class="arrow">←</span>' + cards(["① I", "② can", "{{⑤ do}}", "④ for"], "c2") + " you?"
    + '<div class="small">何か ← 私があなたのためにできる</div>',
    ["骨組み：Is there anything?「何かありますか」", "anything のあとに「私が〜できる」→ I can do for you。", "anything I can do for → 4番目は do。"],
    ["Is there anything 〜?…何か〜はありますか"], ["× can I do → 疑問文の語順にしない"],
    dict(q="これは私が昨日読んだ本です。<br>This is the book (① I ② yesterday ③ read). 3番目は？", hint="the book のあとに「私が昨日読んだ」。", a="② yesterday",
         exp="the book I read yesterday → 1 I 2 read 3 yesterday。", made=MADE)),
])

E_PASS = ('<div class="passage"><div class="cap">本文とスラッシュ訳（グランドキャニオン）</div>'
 + sl("The [[Grand Canyon]] / is the largest canyon / in the world.", "グランドキャニオンは / いちばん大きな峡谷だ / 世界で")
 + sl("It is a huge hole / in the ground / that is over 300 kilometers long.", "それは巨大な穴だ / 地面にある / 長さ300キロ以上の")
 + sl("It is over one and a half kilometers deep / as well.", "深さは1.5キロ以上ある / さらに")
 + sl("It is in the United States, / in the state of Arizona.", "それはアメリカにある / アリゾナ州に")
 + sl("Today / the Grand Canyon is a national park. / Many people like to visit it. / In fact, / around 5 million people / visit it every year!", "現在 / グランドキャニオンは国立公園だ / 多くの人が訪れるのが好きだ / 実際 / 約500万人が / 毎年訪れる")
 + sl("There are [[many things to do]] / at the Grand Canyon.", "たくさんのすることがある / グランドキャニオンでは")
 + sl("Many people like to look into the canyon / from the south side / because the view is beautiful.", "多くの人が峡谷をのぞくのが好きだ / 南側から / 景色が美しいので")
 + sl("Hiking near or into the canyon / is also popular. / People also enjoy riding horses.", "峡谷の近くや中のハイキングも / 人気だ / 乗馬も楽しむ")
 + sl("You can get on a small horse / and ride down / into the canyon.", "小さな馬に乗って / 下っていける / 峡谷の中へ")
 + sl("There is a river / at the bottom of it. / It [[takes]] two days / to ride all the way down to the river / and then back to the top of the canyon.", "川がある / その底に / 2日かかる / 川まで下りて / 峡谷の頂上まで戻るのに")
 + sl("Camping is also popular. / Some people even ride a small boat / down the river.", "キャンプも人気だ / 小さなボートに乗る人さえいる / 川を下って")
 + sl("In fact, / the river made the canyon. / The Colorado River / cut through the rocks / and shaped the canyon. / This took millions of years.", "実は / 川が峡谷をつくった / コロラド川が / 岩を削り / 峡谷の形をつくった / これには何百万年もかかった")
 + sl("[[Scientists]] say / that one part of the canyon / is 2 billion years old.", "科学者たちは言う / 峡谷の一部は / 20億年前のものだと")
 + sl("That is one-third / of the age of the Earth!", "それは3分の1だ / 地球の年齢の")
 + sl("Before the Europeans came to America, / the canyon was home / to Native Americans.", "ヨーロッパ人が来る前 / 峡谷はふるさとだった / アメリカ先住民の")
 + sl("Native American people / called the place “[[Kaibab]].” / It means / “Mountain Lying Down.”", "先住民は / その場所を「カイバブ」と呼んだ / それは〜という意味 / 「横たわっている山」")
 + sl("The Spanish first visited the canyon / in the 1500s.", "スペイン人が初めて訪れた / 1500年代に")
 + '<div class="small">（注）canyon 峡谷／bottom 底／billion 10億／Native Americans アメリカ先住民</div></div>')

E = dict(id="大問E", title="長文読解（説明文：グランドキャニオン）", passage=E_PASS,
 intro='<div class="intro"><div class="cap">この大問の重要表現</div>'
  + table(["表現", "発音", "意味"], [["the largest 〜 in the world", "ラージェスト", "世界でいちばん大きな〜"], ["It takes ＋ 時間 ＋ to 〜", "テイクス", "〜するのに（時間）がかかる"],
     ["one-third", "ワン サード", "3分の1"], ["mean", "ミーン", "意味する"], ["popular", "パピュラー", "人気がある"]]) + '</div>',
 qs=[
 dict(no="(1)", ttl="当てはまらないもの（グランドキャニオン）", ask="下線部(ア)の説明として「当てはまらない」ものはどれか。",
  prob="The Grand Canyon is the largest canyon in the world. It is … over 300 kilometers long. … Today the Grand Canyon is a national park. … around 5 million people visit it every year!<br>① 世界で最も大きな峡谷である　② 300kmを超える長さである　③ 国立公園に指定されている　④ 近年，観光客が減少している",
  fig=oxtable([["①", "世界で最も大きな峡谷", "○", "the largest canyon in the world"], ["②", "300km以上の長さ", "○", "over 300 kilometers long"],
               ["③", "国立公園", "○", "a national park"], ["④", "観光客が減少", "×", "[[5 million people visit it every year]]（毎年500万人）"]]),
  ans="④", steps=["「当てはまらないもの」をさがす問題 → ○×表を作る。", "①②③は第1段落に書いてある。", "④ → 本文は「毎年約500万人が訪れる」。減っているとは書いていない → ×。"],
  terms=["national park…国立公園", "million（ミリオン）…100万"], miss=["× 「当てはまるもの」を選んでしまう → 問題文の「当てはまらない」に線を引く"],
  prac=dict(q="Mt. Fuji is the highest mountain in Japan. It is 3,776 meters high. Many people climb it every summer.<br>当てはまらないものは？　① 日本で一番高い　② 高さ3,776m　③ 冬に多くの人が登る", hint="季節に注意して本文と比べる。", a="③",
   exp="本文は every summer（毎年夏）。冬ではない → ③が当てはまらない。", made=MADE)),
 dict(no="(2)", ttl="当てはまらないもの（できること）", ask="下線部(イ)「グランドキャニオンでできること」として当てはまらないものはどれか。",
  prob="There are many things to do at the Grand Canyon. Many people like to look into the canyon from the south side … Hiking near or into the canyon is also popular. People also enjoy riding horses. … Camping is also popular. Some people even ride a small boat down the river …<br>① 峡谷の南側からの景色を楽しむこと　② 峡谷の周りや中をハイキングすること　③ 峡谷を流れる川で魚釣りをすること　④ 峡谷で馬に乗って楽しむこと",
  fig=oxtable([["①", "南側からの景色", "○", "look into the canyon from the south side"], ["②", "ハイキング", "○", "Hiking near or into the canyon"],
               ["③", "川で魚釣り", "×", "[[魚釣り（fishing）は本文にない]]（ボートはある）"], ["④", "乗馬", "○", "riding horses"]]),
  ans="③", steps=["第2段落の「できること」を全部ぬき出す：景色・ハイキング・乗馬・キャンプ・ボート。", "選択肢と照らし合わせる。", "魚釣りはどこにもない → ③。"],
  terms=["hiking（ハイキング）", "ride a boat…ボートに乗る"], miss=["× 「川」が出てくるので③を○にする → 川でするのはボート"],
  prac=dict(q="At the beach, you can swim, play volleyball, and eat ice cream.<br>本文にない楽しみ方は？　① 泳ぐ　② バレーボール　③ 魚釣り　④ アイスを食べる", hint="本文の動詞を全部ぬき出す。", a="③",
   exp="本文は swim・play volleyball・eat ice cream。魚釣りはない → ③。", made=MADE)),
 dict(no="(3)", ttl="takes の意味", ask="下線部(ウ) It takes two days to 〜 の takes の意味はどれか。",
  prob="It takes two days to ride all the way down to the river and then back to the top of the canyon.<br>① 手に取る　② 必要とする　③ 連れて行く　④ 調べる",
  fig=cards(["It", "{{takes}}", "two days", "to ride …"], "c1") + '<div class="small">〜するのに 2日 が かかる（必要とする）</div>'
      + table(["take の使い方", "意味"], [["take a pen", "手に取る"], ["take him to the park", "連れて行く"], ["It takes ＋ 時間 ＋ to 〜", "{{（時間が）かかる・必要とする}}"]]),
  ans="②", steps=["It takes のあとに「2日（時間）」＋ to 〜 がある。", "It takes ＋ 時間 ＋ to 〜 ＝「〜するのに時間がかかる（必要とする）」→ ②。"],
  terms=["It takes 〜 to …（イッテイクス）…するのに〜かかる"], miss=["× 「連れて行く」→ 後ろが時間なので「かかる」"],
  prac=dict(q="It takes ten minutes to walk to the station.　この takes の意味は？　① 取る　② かかる　③ 連れて行く", hint="後ろに時間（ten minutes）がある。", a="②",
   exp="It takes ＋ 時間 ＋ to 〜「〜するのに（時間）がかかる」。「駅まで歩いて10分かかる」", made=MADE)),
 dict(no="(4)", ttl="科学者の言っていること", ask="下線部(エ)の科学者が言っていることはどれか。",
  prob="Scientists say that one part of the canyon is 2 billion years old. That is one-third of the age of the Earth!<br>① 峡谷は，比較的新しくできた場所もある　② 峡谷は，数百年後に消えてしまう　③ 峡谷は，3分の1が崩れてなくなった　④ 峡谷は，一部20億年前にできた",
  fig=three("科学者は何と言った？", "Scientists say that [[one part of the canyon is 2 billion years old]]", "一部は20億年前 → ④")
      + '<div class="small">billion＝10億 → 2 billion＝20億。one-third（3分の1）は「地球の年齢の」3分の1。</div>',
  ans="④", steps=["say that 〜 の that のあとが言っている内容。", "one part（一部）は 2 billion years old（20億年前のもの）→ ④。"],
  terms=["billion（ビリオン）…10億", "one-third（ワンサード）…3分の1"], miss=["× ③ one-third を「3分の1が崩れた」と読む → 地球の年齢の3分の1"],
  prac=dict(q="My grandfather says that this tree is 300 years old.　祖父が言っていることは？　① 木は300本ある　② 木は300年前からある　③ 木は30mある", hint="says that のあとを読む。", a="②",
   exp="this tree is 300 years old「この木は樹齢300年だ」→ ②。", made=MADE)),
 dict(no="(5)", ttl="Kaibab の説明", ask="下線部(オ)「カイバブ」の説明として正しいものはどれか。",
  prob="Native American people called the place “Kaibab.” It means “Mountain Lying Down.”<br>① ヨーロッパ人が名づけた峡谷の名前である　② スペイン人が呼んだ峡谷の呼び名である　③ 山の神が宿る場所という意味の言葉である　④ 横たわっている山という意味を持っている",
  fig=oxtable([["①", "ヨーロッパ人が名づけた", "×", "Native American people called"], ["②", "スペイン人が呼んだ", "×", "先住民が呼んだ"],
               ["③", "山の神が宿る場所", "×", "書いていない"], ["④", "横たわっている山", "○", "[[It means “Mountain Lying Down.”]]"]]),
  ans="④", steps=["下線部のすぐ後ろ：It means 〜「それは〜という意味だ」。", "“Mountain Lying Down”＝「横たわっている山」→ ④。", "呼んだのは先住民なので①②は×。"],
  terms=["mean（ミーン）…意味する", "lie down（ライ ダウン）…横たわる"], miss=["× ② → スペイン人は「初めて訪れた」だけ"],
  prac=dict(q="People call this flower “sakura.” It means “cherry blossom.”<br>“sakura” の説明は？　① 桜の花という意味　② 人の名前　③ 春という意味", hint="It means のあとを見る。", a="①",
   exp="It means “cherry blossom.”「それは桜の花という意味だ」→ ①。", made=MADE)),
])

F_PASS = ('<div class="passage"><div class="cap">本文とスラッシュ訳（自動運転スーツケース）</div>'
 + sl("Traveling with ( ア ) suitcases / can be hard.", "（ア）スーツケースを持って旅行するのは / 大変なことがある")
 + sl("Many people have to carry them / through airports, train stations, and city streets.", "多くの人がそれを運ばなければならない / 空港・駅・街の通りで")
 + sl("Now, / a new invention / is making travel easier / — the self-driving suitcase.", "今 / 新しい発明が / 旅行をより楽にしている / ― 自動運転スーツケースだ")
 + sl("It has small electric motors and wheels, / and [[it can move by itself]], / so you don't have to pull it.", "それには小さな電動モーターと車輪があり / 自分で動ける / だから引っぱる必要がない")
 + sl("Most of these suitcases / can follow their owner / [[by using cameras and sensors]].", "これらのスーツケースのほとんどは / 持ち主について行ける / カメラとセンサーを使って")
 + sl("They can “see” you / and follow you / at a safe distance.", "それらはあなたを「見て」 / ついて行ける / 安全な距離で")
 + sl("To use a self-driving suitcase, / you usually connect it / to your smartphone.", "使うには / ふつうはつなぐ / スマートフォンに")
 + sl("Many suitcases can travel / at a speed of about 6 kilometers per hour, / which is similar to walking speed.", "多くは移動できる / 時速約6キロで / それは歩く速さと同じくらい")
 + sl("However, / self-driving suitcases are still new, / and there are some problems.", "しかし / まだ新しく / いくつかの問題がある")
 + sl("[[They are often expensive]], / and the battery must be charged / before use.", "値段が高いことが多い / バッテリーを充電しなければならない / 使う前に")
 + sl("In some airports, / they are not allowed / on certain flights / [[because of battery rules]].", "一部の空港では / 許可されない / 特定の便では / バッテリーの規則のために")
 + sl("Even with these problems, / many travelers are excited / about the idea.", "こうした問題があっても / 多くの旅行者がわくわくしている / このアイデアに")
 + sl("Carrying heavy bags is tiring, / and a suitcase that moves by itself / sounds like a great helper.", "重いかばんを運ぶのは疲れる / 自分で動くスーツケースは / すばらしい助っ人に思える")
 + '</div>')

F = dict(id="大問F", title="長文読解（説明文：自動運転スーツケース）", passage=F_PASS,
 intro='<div class="intro"><div class="cap">この大問の重要表現</div>'
  + table(["表現", "発音", "意味"], [["by itself", "バイ イットセルフ", "ひとりでに・自分で"], ["by using 〜", "バイ ユーズィング", "〜を使って"], ["expensive", "イクスペンスィヴ", "値段が高い"],
     ["because of 〜", "ビコーズ オヴ", "〜のために（理由）"], ["be allowed", "アラウド", "許可される"], ["invention", "インヴェンション", "発明（品）"]]) + '</div>',
 qs=[
 dict(no="(1)", ttl="空欄(ア)", ask="「（ア）スーツケースを持って旅行するのは大変」に入る語はどれか。",
  prob="Traveling with (ア) suitcases can be hard. … Carrying [[heavy]] bags is tiring, …<br>① light　② heavy　③ bright　④ dark",
  fig=three("どんなスーツケースだと大変？", "最後の段落 Carrying [[heavy]] bags is tiring（重いかばんを運ぶのは疲れる）", "heavy → ②"),
  ans="② heavy", steps=["「旅行が大変（hard）」になる理由を考える。", "最後の段落に heavy bags（重いかばん）が出てくる → heavy。"],
  terms=["heavy（ヘヴィ）…重い", "light（ライト）…軽い"], miss=["× light → 軽いなら大変ではない"],
  prac=dict(q="Walking in (　) weather is not easy. It's raining hard.　① sunny　② bad　③ nice", hint="後ろの文「雨が強く降っている」がヒント。", a="② bad",
   exp="雨が強い → 悪い天気 → bad。「悪い天気の中を歩くのは楽ではない」", made=MADE)),
 dict(no="(2)", ttl="自動運転スーツケースの主な利点", ask="下線部(イ)の主な利点はどれか。",
  prob="… the self-driving suitcase. It has small electric motors and wheels, and it can move by itself, [[so you don't have to pull it]].<br>① 自動で荷物を詰めることができる　② 引っ張らなくても動く　③ 飛行機のチケットを予約できる　④ 自動で軽くなる",
  fig=three("いちばんの良いところは？", "it can move by itself, [[so you don't have to pull it]]", "引っぱらなくてよい → ②"),
  ans="②", steps=["下線部のすぐ後ろの文を読む。", "「自分で動ける → だから引っぱる必要がない」→ ②。"],
  terms=["don't have to 〜…〜しなくてよい", "pull（プル）…引っぱる"], miss=["× ④ 自動で軽くなる → そんなことは書いていない"],
  prac=dict(q="This new pen has a light. So you can write in the dark.　このペンの利点は？　① 暗い所で書ける　② 安い　③ 軽い", hint="So（だから）のあとを読む。", a="①",
   exp="So you can write in the dark「だから暗い所で書ける」→ ①。", made=MADE)),
 dict(no="(3)", ttl="自分で動ける理由", ask="下線部(ウ)「自分で動ける（ついて行ける）」理由はどれか。",
  prob="… it can move by itself … Most of these suitcases can follow their owner [[by using cameras and sensors]].<br>① GPSのみを使っているため　② カメラとセンサーを使っているため　③ 音声のみを使っているため　④ スマートフォンのライトを使っているため",
  fig=three("どうやって動く・ついて行く？", "[[by using cameras and sensors]]（カメラとセンサーを使って）", "→ ②"),
  ans="②", steps=["次の文に by using 〜（〜を使って）がある。", "cameras and sensors → ②。", "GPS は「なくしたとき見つける」ための機能なので×。"],
  terms=["sensor（センサー）…感知する装置", "owner（オウナー）…持ち主"], miss=["× ① GPS → 迷子になったときの機能"],
  prac=dict(q="The robot can clean the room by using a small camera.　ロボットがそうじできる理由は？　① 小さなカメラを使う　② 人が動かす　③ 音を出す", hint="by using 〜 を見る。", a="①",
   exp="by using a small camera「小さなカメラを使って」→ ①。", made=MADE)),
 dict(no="(4)", ttl="「いくつかの問題」の具体例", ask="下線部(エ) some problems の具体例として書かれているものはどれか。",
  prob="… there are some problems. [[They are often expensive]], and the battery must be charged before use.<br>① 価格が高い　② 重量がある　③ 機内手荷物になる　④ 防水でない",
  fig=oxtable([["①", "価格が高い", "○", "[[They are often expensive]]"], ["②", "重量がある", "×", "書いていない"], ["③", "機内手荷物", "×", "書いていない"], ["④", "防水でない", "×", "書いていない"]]),
  ans="①", steps=["some problems のすぐ後ろに具体例が並ぶ。", "expensive＝値段が高い → ①。"],
  terms=["expensive（イクスペンスィヴ）…高価な", "charge（チャージ）…充電する"], miss=["× ② heavy の話とまぜる → 問題点に「重い」はない"],
  prac=dict(q="This phone has some problems. It is very expensive, and the battery is weak.　問題点にふくまれないものは？　① 高い　② 電池が弱い　③ 画面が小さい", hint="problems のあとを全部読む。", a="③",
   exp="書いてあるのは expensive（高い）と battery is weak（電池が弱い）。画面の話はない → ③。", made=MADE)),
 dict(no="(5)", ttl="許可されない理由", ask="下線部(オ)「特定の便では許可されない」理由はどれか。",
  prob="In some airports, they are not allowed on certain flights [[because of battery rules]].<br>① 規定サイズを超えているから　② バッテリーの規定があるから　③ 形が定まっていないから　④ 大きな音がでるから",
  fig=three("なぜ許可されない？", "[[because of battery rules]]（バッテリーの規則のため）", "→ ②"),
  ans="②", steps=["because of 〜 は「〜のために（理由）」。", "battery rules＝バッテリーの規則 → ②。"],
  terms=["because of 〜（ビコーズオヴ）…〜のために", "allow（アラウ）…許可する"], miss=["× because of のあとを読まずに想像で選ぶ"],
  prac=dict(q="The game was stopped because of the heavy rain.　試合が中止された理由は？　① 大雨　② けが　③ 暗くなった", hint="because of のあと。", a="①",
   exp="because of the heavy rain「大雨のために」→ ①。", made=MADE)),
 dict(no="(6)", ttl="本文のタイトル", ask="文章全体にいちばん合うタイトルはどれか。",
  prob="① A Useful Invention for New Travel　② Airplane Safety Rules　③ How to Use a Smartphone　④ A Campaign to Make Luggage Lighter",
  fig=table(["段落", "内容"], [["1", "新しい発明＝自動運転スーツケース"], ["2", "使い方・便利な機能"], ["3", "問題点"], ["4", "[[旅行者の期待・未来]]"]])
      + oxtable([["①", "新しい旅に役立つ発明", "○", "全体の内容"], ["②", "飛行機の安全の規則", "×", "一部だけ"], ["③", "スマホの使い方", "×", "一部だけ"], ["④", "荷物を軽くする運動", "×", "書いていない"]]),
  ans="①", steps=["段落ごとに一言でまとめる。", "全体は「旅行を楽にする新しい発明」の話 → ①。", "②③は一部分だけの話なので×。"],
  terms=["useful（ユースフル）…役に立つ", "luggage（ラゲッジ）…手荷物"], miss=["× 一部に出た言葉（飛行機・スマホ）でタイトルを選ぶ"],
  prac=dict(q="（あらすじ）ロボットそうじ機の仕組み → 便利な点 → 値段が高い点 → これから広まりそう。<br>タイトルは？　① A Helpful Machine at Home　② How to Cook　③ The Price of Food", hint="全体のテーマは？", a="①",
   exp="全体は家で役立つ機械（ロボットそうじ機）の話 → ①。", made=MADE)),
])

G_PASS = ('<div class="passage"><div class="cap">本文とスラッシュ訳（トムと松葉づえ）※要点の文</div>'
 + sl("Tom is playing / in a football game. / Suddenly, somebody pushes Tom. / He falls / and breaks his leg!", "トムは出ている / フットボールの試合に / 突然、だれかがトムを押す / 彼は転び / 足を骨折する")
 + sl("A week later, / Tom is reading / a Los Angeles newspaper.", "1週間後 / トムは読んでいる / ロサンゼルスの新聞を")
 + sl("“Laurel Rowe's new movie / opens this evening.” / Maybe I can get her autograph.", "「ローレル・ローウェの新しい映画が / 今夜公開される」 / サインがもらえるかもしれない")
 + sl("Why not? / I can get ( ア ) / to the movie theater.", "いいじゃないか / （ア）で行ける / 映画館まで")
 + sl("[[Tom's taxi stops]] / at the movie theater. / “Is this man famous?” / the crowd asks.", "トムのタクシーが止まる / 映画館の前に / 「この男性は有名人？」 / と群衆がたずねる")
 + sl("The crowd moves, / and people push Tom. / Tom falls. / Laurel Rowe's foot hits / Tom's crutch", "群衆が動き / 人々がトムを押す / トムは転ぶ / ローレルの足が当たる / トムの松葉づえに")
 + sl("— and suddenly / she is falling, too!", "― そして突然 / 彼女も倒れる")
 + sl("[[She takes Tom's crutch]] / — and [[she hits him]] / with it.", "彼女はトムの松葉づえを取り / 彼をたたく / それで")
 + sl("The next morning, / Tom opens the newspaper. / “It's a picture of me!” / And here's the story / of Laurel Rowe and me / at the movie theater.", "翌朝 / トムは新聞を開く / 「僕の写真だ」 / そして話がのっている / ローレルと僕の / 映画館での")
 + sl("After the game, / there is an auction. / The money is for / a children's hospital.", "試合のあと / オークションがある / そのお金は〜のため / 子ども病院")
 + sl("Suddenly, / Tom has an idea. / “[[Who wants this famous crutch?]]” / he shouts.", "突然 / トムはアイデアを思いつく / 「この有名な松葉づえがほしい人は？」 / と叫ぶ")
 + sl("“Three hundred dollars!” / “Four hundred!” / “Five hundred!”", "「300ドル！」 / 「400！」 / 「500！」")
 + sl("“[[It was a lucky break!]]”", "「幸運な骨折（思いがけない幸運）だった」")
 + '<div class="small">（注）autograph サイン／crutch 松葉づえ（杖）</div></div>')

G = dict(id="大問G", title="長文読解（物語：トムと有名な松葉づえ）", passage=G_PASS,
 intro='<div class="intro"><div class="cap">この大問の重要表現</div>'
  + table(["表現", "発音", "意味"], [["get to 〜", "ゲットゥ", "〜に着く・行く"], ["crowd", "クラウド", "群衆・人だかり"], ["autograph", "オートグラフ", "（有名人の）サイン"],
     ["auction", "オークション", "オークション（せり売り）"], ["a lucky break", "ラッキー ブレイク", "思いがけない幸運（break＝骨折とかけている）"]]) + '</div>',
 qs=[
 dict(no="(1)", ttl="空欄(ア)", ask="「（ア）で映画館まで行ける」に入るものはどれか。",
  prob="“Why not? I can get (ア) to the movie theater.” That evening, Tom goes to Mann's movie theater. … [[Tom's taxi stops]] at the movie theater.<br>① a train　② a taxi　③ a present　④ a crutch",
  fig=three("何で行った？", "少しあとに [[Tom's taxi stops]] at the movie theater", "タクシー → ②"),
  ans="② a taxi", steps=["空欄のあとを読み進める。", "「トムのタクシーが映画館に止まる」→ タクシーで行った → ②。"],
  terms=["get a taxi…タクシーをつかまえる"], miss=["× ④ crutch → 松葉づえは足のために使うもの。乗り物ではない"],
  prac=dict(q="I can't walk to the station. I'll get (　). … My bus arrived at the station.　① a bus　② a bike　③ a car", hint="あとに出てくる乗り物は？", a="① a bus",
   exp="あとで My bus arrived「私のバスが着いた」→ バスで行った。", made=MADE)),
 dict(no="(2)", ttl="「この男性は有名人？」と言われた理由", ask="下線部(イ)で群衆が「この男性は有名か？」とたずねた理由はどれか。",
  prob="There is a crowd of fans in the street. [[They are waiting for the famous movie stars]]. Tom's taxi stops at the movie theater. “Is this man famous?” the crowd asks.<br>① Tomが地元で有名なサッカーチームの選手であると群衆が気づいたから　② Tomが豪華な衣装を身につけて堂々と話し始めたから　③ Tomがタクシーで到着したために，映画俳優かもしれないと思われたから　④ Tomが映画館の前でタクシーを止めたために，群衆が驚いたから",
  fig='<div>ファンが<span class="mk">有名な映画スターを待っている</span></div><div class="arrow">↓</div><div>そこにトムの<b>タクシー</b>が止まる</div><div class="arrow">↓</div><div class="r">スターが乗っているかも？ → ③</div>',
  ans="③", steps=["場面を確認：ファンは映画スターを待っている。", "そこへタクシーが止まった → 「スターかも」と思った → ③。", "④「驚いた」は理由として弱い（famous？とたずねたことと合わない）。"],
  terms=["wait for 〜…〜を待つ", "crowd（クラウド）…群衆"], miss=["× ① → 群衆はトムを知らない（You're not famous! と言っている）"],
  prac=dict(q="Many fans were waiting for a singer at the airport. A big black car stopped. “Is it her?” they asked.<br>ファンがそう言った理由は？　① 歌手が乗っていると思ったから　② 車がこわれたから　③ 空港が閉まったから", hint="ファンは何を待っていた？", a="①",
   exp="歌手を待っているところに車が止まった → 歌手が乗っていると思った → ①。", made=MADE)),
 dict(no="(3)", ttl="him が指すもの", ask="下線部(ウ) him はだれか。",
  prob="She takes Tom's crutch — and she hits [[him]] with it. “No, Laurel, stop it!” Hugo White shouts.<br>① Tom　② Hugo White　③ a policeman　④ a reporter",
  fig=cards(["She（ローレル）"], "c1") + cards(["takes", "[[Tom's]] crutch"], "c2") + '<br>' + cards(["she", "hits", "{{him}} ＝ Tom"], "c3")
      + '<div class="small">トムの松葉づえを取って → 彼（トム）をたたいた</div>',
  ans="① Tom", steps=["him は前に出た男性をさす。", "直前：「トムの松葉づえを取って」→ その松葉づえでトムをたたいた → ①。"],
  terms=["hit（ヒット）…たたく・打つ", "指示語は前の文をさがす"], miss=["× ② Hugo White → 止めようとした人。あとに出てくる人を選ばない"],
  prac=dict(q="Ken found Mary's pen. He gave it to her.　her はだれ？　① Ken　② Mary　③ pen", hint="her は女性。前の文をさがす。", a="② Mary",
   exp="her＝前に出た女性 Mary。「ケンはメアリーのペンを見つけて、それを彼女にわたした」", made=MADE)),
 dict(no="(4)", ttl="新聞にのった話", ask="下線部(エ)「映画館でのローレルと僕の話」の内容はどれか。",
  prob="here's the story of Laurel Rowe and me at the movie theater.<br>① Tomの杖につまずいて転倒したLaurelが怒って，Tomを杖でたたいた話　② Laurelの杖を折ってしまったTomが，再び誤ってLaurelを靴で踏みつけた話　③ Tomの杖を届けたLaurelが，Tomを足で蹴ってしまった話　④ Laurelの杖を見つけたことで，Tomが表彰された話",
  fig='<div><span class="mk">ローレルの足がトムの松葉づえに当たる</span></div><div class="arrow">↓</div><div><span class="mk">ローレルが倒れる → 怒る</span></div><div class="arrow">↓</div><div><span class="mk">松葉づえでトムをたたく</span></div><div class="r">→ ①</div>',
  ans="①", steps=["映画館で起きたことを順に並べる（第3段落）。", "つまずいて転倒 → 怒る → 松葉づえでたたく → ①。", "杖を持っていたのはトム。②③④は「ローレルの杖」などがおかしい。"],
  terms=["here's 〜…ここに〜がある", "story…話・記事"], miss=["× ② → 杖はトムのもので、折れてもいない"],
  prac=dict(q="（本文）Amy dropped her cup. The cup broke, and she cried. The next day, her friend gave her a new cup.<br>「エイミーとカップの話」に合うのは？　① カップを割って泣いたが、友達が新しいのをくれた　② 友達のカップを割った", hint="順番に起きたことを並べる。", a="①",
   exp="落として割れた → 泣いた → 友達が新しいカップをくれた → ①。", made=MADE)),
 dict(no="(5)", ttl="トムのアイデア", ask="下線部(オ)「トムはアイデアを思いついた」の内容はどれか。",
  prob="After the game that day, there is an auction. … Suddenly, Tom has an idea. “[[Who wants this famous crutch?]]” he shouts. “The Laurel Rowe Crutch!”<br>① オークションで，かわいらしいLaurelの洋服を売ること　② オークションで，友人が持っていたボールを売ること　③ オークションで，レポーターが撮った貴重な写真を売ること　④ オークションで，有名になった自分の杖を売ること",
  fig=three("どんなアイデア？", "“[[Who wants this famous crutch?]]”（この有名な松葉づえがほしい人は？）", "自分の杖を売る → ④"),
  ans="④", steps=["アイデアのすぐ後ろのせりふを読む。", "「この有名な松葉づえがほしい人は？」→ オークションで自分の松葉づえを売る → ④。"],
  terms=["auction（オークション）…いちばん高い値をつけた人に売る"], miss=["× ③ 写真 → 新聞の写真の話はあるが、売ったのは松葉づえ"],
  prac=dict(q="At the school festival, Lisa had an idea. “Who wants my cookies?” she said.<br>リサのアイデアは？　① クッキーを売る（配る）　② クッキーを食べる　③ 歌を歌う", hint="had an idea のあとのせりふ。", a="①",
   exp="「私のクッキーがほしい人は？」→ クッキーを売る（配る）→ ①。", made=MADE)),
 dict(no="(6)", ttl="本文の内容に合うもの", ask="本文の内容に合うものはどれか。",
  prob="① TomはLaurelのサインをもらうために映画館へ行き，サインをもらうことができた　② Tomはロサンゼルスに本拠地のあるフットボールチームで，プレーすることを夢見ていた　③ TomはLaurelとの一件で有名になり，それがきっかけで幸せなことにつながった　④ Tomは病院に寄付するためのお金を稼ぐため，プロ選手になる決心をした",
  fig=oxtable([["①", "サインをもらえた", "×", "ローレルは怒った。サインはもらえていない"], ["②", "チームでのプレーを夢見た", "×", "書いていない"],
               ["③", "有名になり幸せにつながった", "○", "[[It was a lucky break!]]・寄付金が集まった"], ["④", "プロ選手になる決心", "×", "松葉づえを売っただけ"]]),
  ans="③", steps=["選択肢を1つずつ本文と照らす（○×表）。", "新聞で有名に → 松葉づえが高く売れ、病院への寄付に → 「幸運な骨折」→ ③。"],
  terms=["a lucky break…思いがけない幸運（break＝骨折とかけた言葉）"], miss=["× ① → 「もらいたい」と思っただけで、もらえていない"],
  prac=dict(q="（あらすじ）マキは雨で遠足に行けなかった。でも家で作ったケーキが母にほめられ、パティシエになる夢ができた。<br>合うものは？　① マキは遠足に行った　② 行けなかったことが良い夢につながった　③ 母はケーキをきらった", hint="○×表を作って1つずつ確かめる。", a="②",
   exp="遠足に行けなかった（①×）→ ケーキをほめられた（③×）→ 夢ができた → ②。", made=MADE)),
])

DAIMON = [A, B, C, D, E, F, G]
