# -*- coding: utf-8 -*-
# 2026年度 正智深谷 第2回 英語
from seigen import sl, table, oxtable, cards, mk
from e2026_1 import ch, three

META = dict(year=2026, kai="第2回", subj="英語", chip="中3 英語",
    lead="この1冊だけで、本番の問題と答えの理由がわかるようにしています。英文はかたまりごとに区切り、すぐ下にその部分の日本語訳をつけました。"
         "答えの根拠は<span class='mk'>薄い黄色のマーカー</span>、答えの語は<span class='r'>赤</span>で示しています。",
    lead2="例題（本番の問題）の解説を読んだら、すぐ下の「練習」を解きましょう。練習の答えは点線の下にあります。解いてから見ること。")
MADE = "※練習用に作成した問題です。"

def bq(no, ttl, ask, en, choices, ans, fig, steps, terms, miss, prac):
    return dict(no=no, ttl=ttl, ask=ask, prob=f"{en}{ch(choices)}", fig=fig, ans=ans, steps=steps, terms=terms, miss=miss, prac=prac)
def P(q, hint, a, exp):
    return dict(q=q, hint=hint, a=a, exp=exp, made=MADE)

A = dict(id="大問A", title="発音（下線部の発音が同じもの）", qs=[
 dict(no="(1)", ttl="space の a と同じ音", ask="sp<u>a</u>ce（スペイス）の a と同じ発音をふくむ語。", prob="sp<u>a</u>ce　① w<u>a</u>llet　② <u>a</u>nyone　③ pr<u>a</u>ctice　④ s<u>a</u>me",
  fig=table(["語", "読み", "音", ""], [["sp<u>a</u>ce", "スペイス", "エイ", ""], ["① w<u>a</u>llet", "ワレット", "ア（オ）", "x:×"], ["② <u>a</u>nyone", "エニワン", "エ", "x:×"], ["③ pr<u>a</u>ctice", "プラクティス", "ア", "x:×"], ["④ s<u>a</u>me", "セイム", "エイ", "o:○"]]),
  ans="④", steps=["space＝スペイス（エイ）。", "a＋（a・i・u・e・o 以外の文字1つ）＋e の same も エイ → ④。"],
  terms=["wallet（ワレット）…さいふ", "practice（プラクティス）…練習"], miss=["× anyone を「エイ」と読む → エニワン"],
  prac=P("下線部の発音が c<u>a</u>ke と同じものは？　① c<u>a</u>t　② g<u>a</u>me　③ m<u>a</u>p", "cake＝ケイク。", "②", "game＝ゲイム（エイ）。cat・map は「ア」。")),
 dict(no="(2)", ttl="health の ea と同じ音", ask="h<u>ea</u>lth（ヘルス）の ea と同じ発音をふくむ語。", prob="h<u>ea</u>lth　① h<u>ea</u>rt　② m<u>ea</u>nt　③ th<u>ea</u>ter　④ <u>ea</u>rth",
  fig=table(["語", "読み", "ea の音", ""], [["h<u>ea</u>lth", "ヘルス", "エ", ""], ["① h<u>ea</u>rt", "ハート", "アー", "x:×"], ["② m<u>ea</u>nt", "メント", "エ", "o:○"], ["③ th<u>ea</u>ter", "スィアタァ", "イア", "x:×"], ["④ <u>ea</u>rth", "アース", "アー（口をあまり開けない）", "x:×"]]),
  ans="②", steps=["health＝ヘルス（エ）。", "meant（mean の過去形）＝メント（エ）→ ②。"],
  terms=["meant…mean（意味する）の過去形", "earth…地球"], miss=["× mean（ミーン）と同じと思う → meant はメント"],
  prac=P("下線部の発音が br<u>ea</u>d と同じものは？　① t<u>ea</u>　② h<u>ea</u>d　③ <u>ea</u>t", "bread＝ブレッド。", "②", "head＝ヘッド（エ）。tea・eat は「イー」。")),
])

B = dict(id="大問B", title="適語（句）選択",
 intro='<div class="intro"><div class="cap">この大問の重要表現</div>' + table(["表現", "発音", "意味"], [["Don\'t be 〜", "ドウント ビー", "〜してはいけない（be動詞の命令文）"], ["have worked for 〜", "ハズ ワークト", "〜の間ずっと働いている"], ["don\'t have to 〜", "ドウント ハフトゥ", "〜しなくてよい"], ["hope to 〜", "ホウプ トゥ", "〜したいと思う"], ["not 〜, either", "イーザァ", "〜もまた…ない"], ["as soon as 〜", "アズ スーン アズ", "〜するとすぐに"]]) + '</div>',
 qs=[
 bq("(1)", "Don't のあとの be動詞", "「学校に遅れてはいけない」。Don't のあとの形。", "Don't (　) late for school.", "① is　② are　③ been　④ be", "④ be",
    cards(["Don't", "{{be}}", "late"], "c1") + '<div class="small">命令文は動詞の原形から。be動詞の原形＝be</div>',
    ["命令文（Don't 〜）のあとは原形。", "is・are の原形は be → ④。"], ["be late for 〜…〜に遅れる"], ["× are → 主語がないので原形 be"],
    P("(　) quiet in the library.　① Be　② Is　③ Are", "命令文は原形から。", "① Be", "「図書館では静かにしなさい」。be動詞の原形 Be。")),
 bq("(2)", "for eight months → 現在完了", "「8か月間ずっと働いている」。", "Minori (　) at this restaurant for eight months.", "① is working　② work　③ has worked　④ works", "③ has worked",
    '<div>8か月前 ─────▶ 今</div>' + cards(["{{has worked}}", "[[for]] eight months"], "c1"),
    ["for ＋ 期間（8か月間ずっと）→ 現在完了。", "主語 Minori（3人称単数）→ has worked。"], ["for 〜…〜の間"], ["× is working → 期間が続いていることは現在完了"],
    P("Ken (　) in Tokyo since 2020.　① lives　② has lived　③ lived", "since 2020「2020年から」", "② has lived", "since があるので現在完了。主語 Ken → has lived。")),
 bq("(3)", "every morning → 習慣（現在形）", "「毎朝ニュースを見る」。", "She (　) the news on TV every morning.", "① is watching　② watch　③ watches　④ is watch", "③ watches",
    cards(["She", "{{watches}}", "[[every morning]]"], "c1") + '<div class="small">毎朝＝くり返すこと → 現在形。She → es をつける</div>',
    ["every morning＝習慣 → 現在形。", "主語 She（3人称単数）、watch は ch で終わる → watches。"], ["watch（ウォッチ）…見る"], ["× watchs → ch で終わる語は es"],
    P("My brother (　) TV every night.　① watch　② watches　③ watching", "主語は My brother（1人）。", "② watches", "3人称単数・現在 → watches。")),
 bq("(4)", "人 ＋ 関係代名詞（目的格）", "the lady（女性）を後ろから説明する語。", "Do you remember the lady (　) we met at the party last month?", "① who　② which　③ whose　④ how", "① who",
    cards(["the lady"], "c1") + '<span class="arrow">←</span>' + cards(["{{who}} we met …"], "c2") + '<div class="small">私たちがパーティーで会った女性（人なので who／whom）</div>',
    ["先行詞 the lady は人。", "人を説明する関係代名詞 → who（目的格の whom の代わりにも使える）。"], ["remember（リメンバァ）…覚えている"], ["× which → 人には使わない"],
    P("This is the boy (　) I saw at the station.　① which　② who　③ what", "the boy は人。", "② who", "人を説明 → who（whom・that も可）。")),
 bq("(5)", "理由の because", "「試験に合格したので、とてもうれしい」。", "Kaito is very happy (　) he passed the exam.", "① however　② so　③ because　④ why", "③ because",
    cards(["very happy"], "c1") + '<span class="arrow">←理由</span>' + cards(["{{because}} he passed the exam"], "c2"),
    ["後ろ（合格した）が前（うれしい）の理由。", "理由を表す接続詞 → because。"], ["pass the exam…試験に合格する"], ["× so → so のあとは結果"],
    P("I stayed home (　) it was raining.　① because　② but　③ so", "雨は家にいた理由。", "① because", "理由 → because。")),
 bq("(6)", "don't have to 〜", "「食器洗い機を買った。あなたは皿を洗う（　）」。", "I bought a new dishwasher last week. You (　) wash the dishes.", "① don't have to　② are going to　③ are able to　④ may not", "① don't have to",
    '<div>食器洗い機を買った → 自分で洗う必要がない</div>' + cards(["You", "{{don't have to}}", "wash"], "c1"),
    ["前の文：食器洗い機を買った。", "→ もう洗う必要がない → don't have to（〜しなくてよい）。"], ["dishwasher（ディッシュウォッシャァ）…食器洗い機"], ["× may not →「〜してはいけない」で意味が強すぎる"],
    P("Tomorrow is Sunday. You (　) get up early.　① must　② don't have to　③ have to", "日曜日だから早起きは？", "② don't have to", "日曜日 → 早起きしなくてよい。")),
 bq("(7)", "How（手段）", "答えが By bike.（自転車で）になる疑問詞。", "“(　) did you get there?” “By bike.”", "① When　② How　③ Where　④ What", "② How",
    table(["疑問詞", "答え方"], [["When", "時（yesterday など）"], ["Where", "場所"], ["{{How}}", "{{方法（By bike など）}}"]]),
    ["答え By bike＝方法・手段。", "方法をたずねる → How。"], ["get there…そこへ着く"], ["× Where → 答えが場所ではない"],
    P("“(　) do you go to school?” “By train.”　① What　② How　③ Who", "答えは「電車で」。", "② How", "手段 → How。")),
 bq("(8)", "hope to 〜", "「4月にまた会えるといいな」。", "I hope (　) you again in April.", "① to see　② seeing　③ for see　④ saw", "① to see",
    cards(["hope", "{{to see}}"], "c1") + '<div class="small">hope は to 〜 をとる（hope 〜ing とは言わない）</div>',
    ["hope のあと → to ＋ 原形。", "to see → ①。"], ["hope（ホウプ）…望む"], ["× seeing → hope は 〜ing をとらない"],
    P("I hope (　) a doctor.　① become　② to become　③ becoming", "hope のあと。", "② to become", "hope to ＋ 原形。")),
 bq("(9)", "否定文の「〜も」＝either", "「あなたが行かないなら、私も行かない」。", "If you don't go, I will not go, (　).", "① neither　② either　③ too　④ also", "② either",
    table(["文", "「〜も」"], [["肯定文", "too"], ["否定文", "{{either}}"]]),
    ["文は I will not go（否定文）。", "否定文の「〜も」→ either。"], ["either（イーザァ）"], ["× too → 肯定文で使う"],
    P("I don't like carrots. My sister doesn't like them, (　).　① too　② either　③ also", "否定文の「〜も」。", "② either", "否定文 → either。")),
 bq("(10)", "as soon as 〜", "「家に帰るとすぐに手を洗った」。", "(　) I got home, I washed my hands carefully.", "① As long as　② As much as　③ As soon as　④ As far as", "③ As soon as",
    cards(["{{As soon as}} I got home"], "c1") + '<span class="arrow">→すぐ</span>' + cards(["I washed my hands"], "c2"),
    ["帰宅 → すぐに手を洗う。", "「〜するとすぐに」＝ as soon as。"], ["as long as…〜する限り", "as far as…〜まで"], ["× As long as → 「〜する限り」で意味がずれる"],
    P("(　) the bell rang, the students ran out.　① As soon as　② As far as　③ As much as", "ベルが鳴る → すぐ走り出す。", "① As soon as", "「ベルが鳴るとすぐに」。")),
])

CSEL = "① What do you recommend?　② Here you go.　③ You look sad.　④ I'm glad to hear that.　⑤ That's too bad.　⑥ It is so dangerous to go there.　⑦ It's very different from Tokyo.　⑧ I love learning about Japanese traditions."
C_PASS = ('<div class="passage"><div class="cap">本文（会話）とスラッシュ訳（鎌倉のおみやげ店）</div>'
 + sl("I saw the real one / this morning. / It was amazing!", "本物を見ました / 今朝 / すばらしかった", "Tourist")
 + sl("( 13 ) / The Great Buddha / is over 750 years old.", "{{それを聞いてうれしいです}} / 大仏は / 750年以上前のものです", "Clerk")
 + sl("I want to buy something / to remember my trip. / ( 14 )", "何か買いたい / 旅行を思い出すために / {{何がおすすめですか}}", "Tourist")
 + sl("How about this hand-made fan?", "この手作りのせんすはどうですか", "Clerk")
 + sl("That's interesting. / ( 15 )", "おもしろいですね / {{日本の伝統を学ぶのが大好きです}}", "Tourist")
 + sl("Thank you. / You can feel the old Japan here.", "ありがとう / ここでは昔の日本を感じられます", "Clerk")
 + sl("I agree. / ( 16 ) / It's more quiet and peaceful.", "そう思います / {{東京とはとてもちがいます}} / もっと静かでおだやかです", "Tourist")
 + sl("That will be 1,200 yen.", "1,200円になります", "Clerk")
 + sl("( 17 ) / Thank you for the information.", "{{はい、どうぞ（お金をわたす）}} / 教えてくれてありがとう", "Tourist") + '</div>')

def cq(no, ttl, ask, around, ans, fig, steps, terms, miss, prac):
    return dict(no=no, ttl=ttl, ask=ask, prob=f"{around}<br><span class='small'>{CSEL}</span>", fig=fig, ans=ans, steps=steps, terms=terms, miss=miss, prac=prac)

C = dict(id="大問C", title="会話文（適文選択）", passage=C_PASS,
 intro='<div class="intro"><div class="cap">この大問の重要表現</div>' + table(["表現", "発音", "意味"], [["I'm glad to hear that.", "グラッド", "それを聞いてうれしい"], ["What do you recommend?", "レコメンド", "何がおすすめですか"], ["be different from 〜", "ディファレント", "〜とちがう"], ["Here you go.", "ヒア ユー ゴウ", "はい、どうぞ（物をわたす）"]]) + '</div>',
 qs=[
 cq("13", "ほめられたときの返事", "旅行者「本物を見た。すばらしかった！」への店員の返事。", "Tourist：I saw the real one this morning. It was amazing!<br>Clerk：( 13 ) The Great Buddha is over 750 years old.", "④ I'm glad to hear that.",
    three("「すばらしかった」への返事は？", "[[It was amazing!]]（良い感想）", "聞いてうれしい → ④"), ["前の文は良い感想。", "良い話への返事 → I'm glad to hear that. → ④。"], ["amazing（アメイズィング）…すばらしい"], ["× ⑤ That's too bad. → 悪い話への返事"],
    P("A: I passed the test!<br>B: (　)　① I'm glad to hear that.　② That's too bad.", "良い知らせへの返事。", "①", "合格した → 「それを聞いてうれしい」。")),
 cq("14", "おすすめをたずねる", "「旅行の思い出に何か買いたい」のあとの言葉。", "Tourist：I want to buy something to remember my trip. ( 14 )<br>Clerk：How about this hand-made fan?", "① What do you recommend?",
    three("何と言った？", "次に店員が[[How about this 〜?]]（〜はどう？）とすすめている", "おすすめは？ → ①"), ["次の店員の文はすすめる言葉。", "→ その前は「何がおすすめですか」→ ①。"], ["recommend（レコメンド）…すすめる"], ["× ⑥ → 危険の話は出てこない"],
    P("A: I'm hungry. (　)<br>B: How about this ramen shop?　① What do you recommend?　② Here you go.", "B はすすめている。", "①", "すすめられる前は「何がおすすめ？」。")),
 cq("15", "伝統の話への感想", "「せんすは伝統的な踊りにも使う」→「おもしろいですね。（15）」", "Clerk：They are also used in traditional dance.<br>Tourist：That's interesting. ( 15 )<br>Clerk：Thank you. Kamakura has many temples …", "⑧ I love learning about Japanese traditions.",
    three("おもしろいね、のあとは？", "[[traditional dance]]（伝統の踊り）→ 店員が Thank you.", "伝統を学ぶのが好き → ⑧"), ["前の話題：伝統的な踊り。", "日本の伝統を学ぶのが好き → ⑧。"], ["tradition（トラディション）…伝統"], ["× ③ You look sad. → 流れに合わない"],
    P("A: This is a kimono.<br>B: It's beautiful. (　)　① I love Japanese culture.　② It's dangerous.", "ほめたあとの気持ち。", "①", "ほめたあと → 日本の文化が好き。")),
 cq("16", "東京とくらべる", "「もっと静かでおだやか」の前の文。", "Tourist：I agree. ( 16 ) It's more quiet and peaceful.", "⑦ It's very different from Tokyo.",
    three("何と比べている？", "[[more quiet and peaceful]]（もっと静か）＝比べる文", "東京とちがう → ⑦"), ["後ろが比較級（more quiet）。", "比べる相手が必要 → 東京とはちがう → ⑦。"], ["peaceful（ピースフル）…おだやかな"], ["× ⑥ → 危険とは言っていない"],
    P("A: How is your new town?<br>B: (　) It's much smaller.　① It's different from my old town.　② Here you go.", "smaller は比べる言葉。", "①", "前の町と比べている。")),
 cq("17", "お金をわたすとき", "「1,200円です」への返事。", "Clerk：That will be 1,200 yen.<br>Tourist：( 17 ) Thank you for the information.", "② Here you go.",
    three("代金を言われたら？", "[[That will be 1,200 yen.]]", "はい、どうぞ → ②"), ["代金を言われた → お金をわたす。", "物をわたすときの言葉 → Here you go. → ②。"], ["Here you go.…はい、どうぞ"], ["× ① → もう買う物は決まっている"],
    P("A: Your ticket, please.<br>B: (　)　① Here you go.　② What do you recommend?", "チケットを見せる場面。", "①", "わたすとき → Here you go.")),
])

def dq(no, jp, en, words, ans, fig, steps, terms, miss, prac):
    return dict(no=no, ttl=jp, ask=f"「{jp}」で、（　）の中の4番目の語（句）。", prob=f"{jp}<br>{en}<br>{words}", fig=fig, ans=ans, steps=steps, terms=terms, miss=miss, prac=prac)

D = dict(id="大問D", title="並べかえ（4番目の語）",
 intro='<div class="intro"><div class="cap">並べかえの手順</div>①文の種類 → ②主語 → ③動詞のかたまり → ④何を・だれに → ⑤時・場所 → ⑥残りの語。<br>' + table(["型", "意味"], [["want ＋ 人 ＋ to 〜", "人に〜してほしい"], ["名詞 ＋ 過去分詞 ＋ by 〜", "〜によって…された名詞"], ["something ＋ 形容詞 ＋ to 〜", "何か〜な…するもの"], ["not as 〜 as …", "…ほど〜ない"], ["Could you tell me the way to 〜?", "〜への行き方を教えてくれませんか"]]) + '</div>',
 qs=[
 dq("(1)", "（私たちに）今日手伝ってほしいですか？", "Do you (　)?", "① help　② want　③ today　④ us　⑤ to　⑥ you", "① help",
    cards(["② want", "④ us", "⑤ to", "{{① help}}", "⑥ you", "③ today"], "c1"), ["want ＋ 人 ＋ to 〜「人に〜してほしい」。", "want us to help you today → 4番目は help。"], ["want 人 to 〜"], ["× want to help us → 「私たちを手伝いたい」になる"],
    P("お母さんは私に部屋をそうじしてほしい。<br>My mother (① me ② to ③ wants ④ clean) my room. 3番目は？", "wants ＋ 人 ＋ to。", "② to", "wants me to clean → 1 wants 2 me 3 to 4 clean。")),
 dq("(2)", "これが私の弟が使っている自転車です。", "This (　).", "① brother　② used　③ the bike　④ is　⑤ by　⑥ my", "⑤ by",
    cards(["④ is", "③ the bike"], "c1") + '<span class="arrow">←</span>' + cards(["② used", "{{⑤ by}}", "⑥ my", "① brother"], "c2"), ["This is the bike が骨組み。", "「弟によって使われている」→ used by my brother を後ろに。", "4番目は by。"], ["過去分詞の後置修飾"], ["× my brother used → 語群に used があり by があるので受け身の形"],
    P("これは父が作ったいすです。<br>This is the chair (① by ② made ③ my father). 1番目は？", "名詞のあとに「〜によって作られた」。", "② made", "the chair made by my father。")),
 dq("(3)", "何か温かい飲み物を私にいただけませんか。", "Please (　).", "① hot　② me　③ drink　④ something　⑤ to　⑥ give", "① hot",
    cards(["⑥ give", "② me"], "c1") + cards(["④ something", "{{① hot}}", "⑤ to", "③ drink"], "c2"), ["give ＋ 人 ＋ もの。", "something のあとに形容詞 → something hot to drink。", "4番目は hot。"], ["something hot to drink…何か温かい飲み物"], ["× hot something → 形容詞は something の後ろ"],
    P("何か冷たい飲み物はありますか。<br>Do you have (① cold ② something ③ drink ④ to)? 2番目は？", "something ＋ 形容詞 ＋ to。", "① cold", "something cold to drink。")),
 dq("(4)", "ジョンはマイクほど速く走れません。", "(　).", "① can't　② Mike　③ as　④ John　⑤ run　⑥ as fast", "⑥ as fast",
    cards(["④ John", "① can't", "⑤ run"], "c1") + cards(["{{⑥ as fast}}", "③ as", "② Mike"], "c2"), ["主語 John → can't run。", "not as 〜 as …「…ほど〜ない」→ as fast as Mike。", "4番目は as fast。"], ["not as 〜 as …"], ["× as Mike as fast → as fast（形容詞・副詞）が先"],
    P("私は兄ほど背が高くない。<br>I'm (① tall ② not ③ as ④ as) my brother. 3番目は？", "not as 〜 as。", "① tall", "not as tall as → 1 not 2 as 3 tall 4 as。")),
 dq("(5)", "学校への行き方を教えてくれませんか？", "(　) school?", "① tell　② could　③ the way　④ you　⑤ me　⑥ to", "⑤ me",
    cards(["② Could", "④ you", "① tell", "{{⑤ me}}"], "c1") + cards(["③ the way", "⑥ to"], "c2"), ["Could you 〜?「〜してくれませんか」。", "tell ＋ 人 ＋ the way to 〜。", "4番目は me。"], ["the way to 〜…〜への道"], ["× tell the way me → 人が先"],
    P("駅への行き方を教えてくれますか。<br>(① you ② show ③ can ④ me) the way to the station? 3番目は？", "Can you ＋ 動詞 ＋ 人。", "② show", "Can you show me → 1 can 2 you 3 show 4 me。")),
])

E_PASS = ('<div class="passage"><div class="cap">手紙（Eメール）の要点とスラッシュ訳</div>'
 + sl("I am writing / to thank you / for the wonderful weekend / I spent at your house.", "書いています / お礼を言うために / すばらしい週末の / お宅で過ごした")
 + sl("On Saturday, / I really enjoyed [[the hiking trip]]. / When we reached the top, / the view was amazing. / [[I took many pictures]]", "土曜日 / ハイキングを本当に楽しんだ / 頂上に着くと / 景色がすばらしかった / たくさん写真をとった")
 + sl("Thank you / for preparing lunch. / The sandwiches were delicious, / and I was surprised / by the homemade bread.", "ありがとう / 昼食を用意してくれて / サンドイッチはおいしかった / おどろいた / 手作りのパンに")
 + sl("On Sunday, / I had fun at the science museum. / I was amazed to see / [[how robots can help people]] / in daily life", "日曜日 / 科学博物館で楽しんだ / 見ておどろいた / ロボットがどう人を助けられるか / 日常生活で")
 + sl("Talking with [[your son, Alex,]] / was also a great experience. / He … helped me learn / many new English words.", "息子さんのアレックスと話すことも / すばらしい経験だった / 彼は…学ぶのを手伝ってくれた / たくさんの新しい英単語を")
 + sl("Thank you again / ( ) your kindness / and warm welcome.", "もう一度ありがとう / 親切（に対して） / あたたかい歓迎")
 + '</div>')

E = dict(id="大問E", title="長文読解（お礼のメール）", passage=E_PASS,
 intro='<div class="intro"><div class="cap">この大問の重要表現</div>' + table(["表現", "発音", "意味"], [["thank you for 〜", "サンキュー フォー", "〜をありがとう"], ["homemade", "ホウムメイド", "手作りの"], ["exhibition", "エクスィビション", "展示（会）"], ["host family", "ホウスト", "ホームステイ先の家族"]]) + '</div>',
 qs=[
 dict(no="(1)", ttl="先週末にしたこと", ask="アユミが先週末にしたこと（英問英答）。", prob="What did Ayumi do last weekend?<br>① She made bread.　② She drew many pictures.　③ She cooked sandwiches.　④ She went to the mountain.",
  fig=oxtable([["①", "パンを作った", "×", "パンは手作り＝ジョンソン家が作った"], ["②", "絵をかいた", "×", "[[took pictures]]＝写真をとった"], ["③", "サンドイッチを作った", "×", "用意してくれたのはジョンソン家"], ["④", "山に行った", "○", "[[hiking trip … reached the top]]"]]),
  ans="④", steps=["土曜日にハイキング → 頂上に着いた。", "→ 山に行った → ④。"], terms=["take pictures…写真をとる", "draw pictures…絵をかく"], miss=["× ② → took pictures は写真"],
  prac=P("（本文）On Sunday, I swam in the sea with my cousins.<br>What did I do on Sunday?　① I went to the sea.　② I went to the zoo.", "swam in the sea。", "①", "海で泳いだ → 海に行った。")),
 dict(no="(2)", ttl="ロボット展示を楽しんだ理由", ask="なぜロボットの展示を楽しんだか。", prob="Why did Ayumi enjoy the robot exhibition?<br>① She loves robot animation.　② She is interested in technology.　③ She talks about Alex.　④ She taught many English words.",
  fig=three("なぜ楽しんだ？", "[[how robots can help people]] … [[new inventions and how science is changing our world]]", "技術に興味がある → ②"),
  ans="②", steps=["ロボットが人を助けるようす・新しい発明に感動している。", "→ 技術（technology）に興味がある → ②。"], terms=["technology（テクノロジー）…科学技術"], miss=["× ① → アニメの話はない"],
  prac=P("（本文）I loved the space museum because I want to learn about stars.<br>Why did I love it?　① I'm interested in space.　② I like food.", "because のあと。", "①", "星について学びたい → 宇宙に興味がある。")),
 dict(no="(3)", ttl="アレックスはだれ？", ask="アレックスはどんな人だと考えられるか。", prob="Who is Alex likely to be?<br>① He is Ayumi's host brother.　② He doesn't speak English.　③ He doesn't have friends.　④ He knows many Japanese words and phrases.",
  fig=three("Alex はだれ？", "Talking with [[your son, Alex]]（ジョンソン夫妻の息子）", "ホームステイ先の兄弟 → ①"),
  ans="①", steps=["your son, Alex ＝ ジョンソン夫妻の息子。", "アユミが泊まった家の息子 → host brother → ①。"], terms=["host brother…ホームステイ先の兄弟"], miss=["× ④ → 教えてくれたのは英単語"],
  prac=P("（本文）I stayed with the Browns. Their daughter, Lucy, showed me the city.<br>Who is Lucy?　① my host sister　② my teacher", "Their daughter。", "①", "泊まった家の娘 → host sister。")),
 dict(no="(4)", ttl="Thank you (　) your kindness", ask="（　）に入る語。", prob="Thank you again (　) your kindness and warm welcome.<br>① for　② what　③ of　④ in",
  fig=cards(["Thank you", "{{for}}", "your kindness"], "c1"), ans="① for", steps=["thank you for 〜「〜をありがとう」→ for。"], terms=["thank you for 〜"], miss=["× of → thank you of とは言わない"],
  prac=P("Thank you (　) the nice present.　① for　② to　③ at", "thank you ○○ 〜。", "① for", "thank you for 〜。")),
 dict(no="(5)", ttl="本文と一致するもの", ask="本文の内容と一致するもの。", prob="① Ayumi visited the Johnsons on a weekday.　② Ayumi enjoyed the hiking trip and took many pictures.　③ Ayumi didn't like the sandwiches because they were made with homemade bread.　④ Ayumi had trouble speaking English during her visit.",
  fig=oxtable([["①", "平日に訪問", "×", "weekend（週末）"], ["②", "ハイキングを楽しみ写真をとった", "○", "[[enjoyed the hiking trip … took many pictures]]"], ["③", "サンドイッチがきらい", "×", "delicious（おいしかった）"], ["④", "英語で苦労した", "×", "前より話せてうれしかった"]]),
  ans="②", steps=["○×表で1つずつ確かめる。", "②は土曜日の段落と一致。"], terms=["weekday…平日"], miss=["× ③ → homemade bread は気に入った"],
  prac=P("（本文）I visited Kyoto on Saturday and ate delicious tofu.<br>一致するのは？　① I visited Kyoto on a weekday.　② I liked the tofu.", "delicious。", "②", "delicious → 気に入った。Saturday は週末。")),
])

F_PASS = ('<div class="passage"><div class="cap">本文の要点とスラッシュ訳（ラグビーワールドカップ）</div>'
 + sl("It takes place / every four years.", "それは開かれる / 4年ごとに")
 + sl("The latest World Cup / was held [[in France]], / and it was a great success.", "最近のワールドカップは / フランスで開かれ / 大成功だった")
 + sl("One of the most exciting things / … is [[the unexpected results]].", "いちばんわくわくすることの1つは / 予想外の結果だ")
 + sl("[[The matches were filled with exciting moments]]. / Players ran fast, passed the ball, / and tackled each other.", "試合はわくわくする場面でいっぱいだった / 選手は速く走り、パスし / タックルし合った")
 + sl("The crowds cheered loudly. / The final match was the most important game. / The winning team celebrated / with their fans.", "観客は大声で応援した / 決勝がいちばん大事な試合だった / 勝ったチームは祝った / ファンといっしょに")
 + sl("The Rugby World Cup is not just about winning. / It's also about [[respect and friendship]].", "勝つことだけではない / 尊敬と友情でもある")
 + sl("It shows how exciting rugby is, / and ( )", "ラグビーがどんなにわくわくするかを示し / そして（　）") + '</div>')

F = dict(id="大問F", title="長文読解（説明文：ラグビーワールドカップ）", passage=F_PASS,
 intro='<div class="intro"><div class="cap">この大問の重要表現</div>' + table(["表現", "発音", "意味"], [["take place", "テイク プレイス", "行われる"], ["unexpected", "アンエクスペクティド", "予想外の"], ["be filled with 〜", "フィルド ウィズ", "〜でいっぱい"], ["respect", "リスペクト", "尊敬"], ["look forward to 〜", "ルック フォーワード", "〜を楽しみに待つ"]]) + '</div>',
 qs=[
 dict(no="(1)", ttl="最近の大会の開催地", ask="最近のワールドカップが行われた場所。", prob="The latest World Cup was held in France …<br>① イングランド　② フランス　③ ニュージーランド　④ 南アフリカ",
  fig=three("どこで？", "The latest World Cup was held [[in France]]", "フランス → ②"), ans="②", steps=["latest（最新の）World Cup の文をさがす。", "was held in France → ②。"], terms=["be held…開かれる"], miss=["× ① → イングランドは出場チーム"],
  prac=P("The next Olympics will be held in Los Angeles.　次のオリンピックはどこ？　① ロサンゼルス　② パリ", "be held in のあと。", "①", "will be held in Los Angeles。")),
 dict(no="(2)", ttl="最もおもしろいことの1つ", ask="いちばんおもしろいことの1つとしてあげられていること。", prob="One of the most exciting things about the Rugby World Cup is the unexpected results.<br>① 強豪国が必ず勝ちあがること　② 4年に一度開催されること　③ 日本が世界に強さを示したこと　④ 予想外の結果があること",
  fig=three("いちばんおもしろいことは？", "is [[the unexpected results]]（予想外の結果）", "→ ④"), ans="④", steps=["One of the most exciting things … is のあとを読む。", "the unexpected results → ④。"], terms=["unexpected…予想外の"], miss=["× ③ → 日本は「例」として出ただけ"],
  prac=P("The best thing about the festival is the fireworks.　いちばん良いことは？　① 花火　② 食べ物", "is のあと。", "①", "is the fireworks → 花火。")),
 dict(no="(3)", ttl="下線部の内容に当てはまらないもの", ask="「試合はわくわくする場面でいっぱい」の内容に当てはまらないもの。", prob="The matches were filled with exciting moments. Players ran fast, passed the ball, and tackled each other. The crowds cheered loudly … The final match … The winning team celebrated with their fans.<br>① 選手が走り，ボールをパスし，タックルすること　② 観客が大声で応援すること　③ 決勝はせまい場所でおこなわれること　④ 優勝したチームがファンに祝福されること",
  fig=oxtable([["①", "走る・パス・タックル", "○", "ran fast, passed, tackled"], ["②", "大声で応援", "○", "cheered loudly"], ["③", "決勝はせまい場所", "×", "[[場所の広さは書いていない]]"], ["④", "ファンと祝う", "○", "celebrated with their fans"]]),
  ans="③", steps=["下線部のあとの具体例をぬき出す。", "せまい場所の話はない → ③。"], terms=["celebrate…祝う"], miss=["× 「当てはまらない」を見落とす"],
  prac=P("（本文）The party was fun. We sang, danced, and ate cake.<br>当てはまらないものは？　① 歌った　② おどった　③ 泳いだ", "本文の動詞をぬき出す。", "③", "泳いだは書いていない。")),
 dict(no="(4)", ttl="勝つこと以外に大切なこと", ask="勝つことのほかに大切なこと。", prob="The Rugby World Cup is not just about winning. It's also about respect and friendship.<br>① Making money　② Traveling to new places　③ Respect and friendship　④ Learning new languages",
  fig=cards(["not just about winning"], "c1") + '<span class="arrow">→</span>' + cards(["also about {{respect and friendship}}"], "c2"),
  ans="③", steps=["not just A, also B「A だけでなく B も」。", "B ＝ respect and friendship → ③。"], terms=["friendship…友情"], miss=["× ② → 旅行の話ではない"],
  prac=P("Studying is not just about tests. It's also about having fun.　テスト以外に大切なのは？　① having fun　② sleeping", "also about のあと。", "①", "also about having fun。")),
 dict(no="(5)", ttl="最後の（　）", ask="文章の最後の（　）に入るもの。", prob="It's the great event that brings people together … It shows how exciting rugby is, and (　)<br>① everyone respects their old friends!　② everyone is looking forward to the next World Cup!　③ everyone can become rugby player!　④ everyone supports their favorite teams only for winning!",
  fig=three("最後にふさわしいのは？", "4年ごと／人々を結びつける[[わくわくする大会]]", "次の大会を楽しみに → ②"), ans="②", steps=["4年ごとの大会・わくわく → まとめの文。", "「みんなが次の大会を楽しみにしている」→ ②。", "④ only for winning は「勝つだけではない」と反対。"],
  terms=["look forward to 〜…〜を楽しみに待つ"], miss=["× ④ → 本文は「勝つことだけではない」"],
  prac=P("（まとめ）The festival is held every year and is very popular, and (　)　① everyone looks forward to the next one!　② no one likes it.", "人気がある → ？", "①", "毎年・人気 → 次を楽しみにしている。")),
 dict(no="(6)", ttl="タイトル", ask="本文のタイトルとしてふさわしいもの。", prob="① The Spirit of the Rugby World Cup　② The History of the Rugby World Cup　③ The Strongest Team in the Rugby World Cup　④ The Rules of the Rugby World Cup",
  fig=oxtable([["①", "ワールドカップの精神", "○", "わくわく・[[尊敬と友情]]・人を結びつける"], ["②", "歴史", "×", "歴史の説明はない"], ["③", "最強チーム", "×", "どこが勝ったかは書いていない"], ["④", "ルール", "×", "ルールの説明はない"]]),
  ans="①", steps=["全体のテーマ：大会のおもしろさと、尊敬・友情。", "→ spirit（精神）→ ①。"], terms=["spirit…精神・心"], miss=["× ③ → 優勝チームの名前は出ていない"],
  prac=P("（あらすじ）運動会で、勝ち負けより協力することの大切さを学んだ話。<br>タイトルは？　① The Spirit of Teamwork　② The Rules of Sports", "全体のテーマは？", "①", "協力（teamwork）の大切さ。")),
])

G_PASS = ('<div class="passage"><div class="cap">本文の要点とスラッシュ訳（ジュディと科学コンテスト）</div>'
 + sl("Judy … loved science. / However, / [[she didn't like speaking]] / [[in front of others]].", "ジュディは科学が大好き / しかし / 話すのがきらいだった / 人前で")
 + sl("“Next month, / we'll hold a school science contest.” / Judy's heart started to beat faster.", "「来月 / 科学コンテストを開きます」 / ジュディの心臓はどきどきし始めた")
 + sl("[[They planted seeds]] / [[in three conditions]]. / Every day, / [[they measured the height]] / and took notes.", "種をまいた / 3つの条件で / 毎日 / 高さを測った / メモをとった")
 + sl("She worked hard / to organize the results / and helped to design / a colorful poster.", "一生けんめい / 結果をまとめた / デザインを手伝った / カラフルなポスターの")
 + sl("Her hands were cold, / and her voice was shaky.", "手は冷たく / 声はふるえていた")
 + sl("Meg began the presentation / [[with confidence]].", "メグは発表を始めた / 自信をもって")
 + sl("You were ( B ). / You should be proud of yourself.", "あなたは（B）だった / 自分をほこりに思うべきだ")
 + sl("confidence doesn't mean / never being afraid / — it means trying, / even when you are [afraid].", "自信とは〜ではない / こわがらないこと / ― やってみることだ / こわいときでも")
 + sl("Judy … [[helped younger students]] / [[with their science projects]]", "ジュディは…年下の生徒を手伝った / 科学の研究を") + '</div>')

G = dict(id="大問G", title="長文読解（物語：ジュディと科学コンテスト）", passage=G_PASS,
 intro='<div class="intro"><div class="cap">この大問の重要表現</div>' + table(["表現", "発音", "意味"], [["in front of 〜", "イン フラント オヴ", "〜の前で"], ["nervous", "ナーヴァス", "緊張した"], ["freeze（froze）", "フリーズ（フロウズ）", "固まる"], ["confidence", "カンフィデンス", "自信"], ["be proud of 〜", "プラウド", "〜をほこりに思う"]]) + '</div>',
 qs=[
 dict(no="(1)", ttl="心臓がどきどきした理由", ask="下線部(A)「心臓がどきどきし始めた」理由。", prob="Judy's heart started to beat faster. She really wanted to join the contest, but [[the idea of standing in front of an audience made her feel nervous]].<br>① The teacher told her not to work so hard.　② She was afraid of speaking in front of others.　③ She didn't want to have a partner.　④ The teacher didn't understand her feeling.",
  fig=three("なぜどきどき？", "[[standing in front of an audience made her feel nervous]]", "人前で話すのがこわい → ②"), ans="②", steps=["直後の文に理由がある。", "人前に立つことを考えると緊張 → ②。"], terms=["audience（オーディエンス）…聴衆"], miss=["× ③ → パートナーの話はこのあと"],
  prac=P("（本文）Tom's hands shook. He had to sing alone on the stage.<br>なぜ手がふるえた？　① 一人でステージで歌うから　② 寒いから", "次の文が理由。", "①", "一人で歌う → 緊張。")),
 dict(no="(2)", ttl="当てはまらない行動", ask="ジュディとメグの行動として当てはまらないもの。", prob="① JudyとMegは，種をまいて3つの異なる条件で育てた　② 毎日植物の高さを測ってメモをとった　③ Judyは，実験結果をまとめてポスターをつくった　④ Megは，緊張して人前で話すことができなかった",
  fig=oxtable([["①", "3つの条件で育てた", "○", "planted seeds in three conditions"], ["②", "毎日高さを測った", "○", "measured the height"], ["③", "結果をまとめポスター", "○", "organize the results … poster"], ["④", "メグが緊張して話せない", "×", "[[Meg began the presentation with confidence]]（緊張したのはジュディ）"]]),
  ans="④", steps=["○×表で確かめる。", "緊張したのはジュディ。メグは自信をもって発表 → ④が当てはまらない。"], terms=["confidence…自信"], miss=["× 人物を入れかえた選択肢に注意"],
  prac=P("（本文）Ken was nervous, but Aya spoke clearly.<br>当てはまらないものは？　① ケンは緊張した　② アヤははっきり話した　③ アヤは緊張して話せなかった", "人物を確かめる。", "③", "緊張したのはケン。")),
 dict(no="(3)", ttl="文を入れる位置", ask="「でも発表の練習の時間になると、彼女は固まってしまった」が入る位置。", prob="(ア) Judy enjoyed the research part. (イ) She worked hard to organize the results … (ウ) [[Her hands were cold, and her voice was shaky.]] … (エ) Meg gently smiled … (オ)<br>But when it was time to practice the presentation, she froze.<br>① (ア) ② (イ) ③ (ウ) ④ (エ) ⑤ (オ)",
  fig=table(["位置", "前後", ""], [["(イ)・(ウ)の間まで", "研究・ポスター（楽しい・がんばる）", ""], ["{{(ウ)}}", "But …she froze → [[手が冷たく声がふるえた]]", "o:○"], ["(エ)", "メグがはげます", ""]]),
  ans="③ (ウ)", steps=["入れる文は But で始まる＝前と反対の内容。", "前：研究・ポスターはがんばった。後：手が冷たく声がふるえた（固まったようす）。", "→ (ウ)。"], terms=["froze…freeze（固まる）の過去形"], miss=["× (エ) → 「固まった」の説明（手・声）の前に入れる"],
  prac=P("(ア) I like cooking. (イ) I can make curry. (ウ) My cake was terrible!<br>「But I'm not good at baking.」が入る位置は？", "But のあとは前と反対。後ろにケーキの失敗。", "(ウ)", "料理は好き → But 焼き菓子は苦手 → ケーキが失敗。")),
 dict(no="(4)", ttl="空欄(B)", ask="「あなたは（B）だった。自分をほこりに思いなさい」に入る語。", prob="Judy and Meg won second prize. … Her teacher came over and said, “You were (B). You should be proud of yourself.”<br>① good enough　② fantastic　③ not too bad　④ tired",
  fig=three("先生のほめ言葉は？", "won second prize ／ [[You should be proud of yourself]]", "とてもすばらしい → ②"), ans="② fantastic", steps=["2位に入賞し、先生は「自分をほこりに思って」と言う。", "強くほめる語 → fantastic（すばらしい）。"], terms=["fantastic（ファンタスティック）…すばらしい"], miss=["× ① good enough →「まあまあ十分」で弱い"],
  prac=P("You won the game! You were (　)!　① great　② tired　③ bad", "勝ったときのほめ言葉。", "① great", "勝った → すばらしい。")),
 dict(no="(5)", ttl="省略された語", ask="下線部(C) it means trying, even when you are のあとに省略された語。", prob="confidence doesn't mean never being afraid ― it means trying, even when you are (　).<br>① afraid　② mean　③ never　④ proud",
  fig=cards(["never being {{afraid}}"], "c1") + '<span class="arrow">→くり返しを省略</span>' + cards(["even when you are [{{afraid}}]"], "c2"),
  ans="① afraid", steps=["前半に never being afraid がある。", "同じ語のくり返しを省略 → afraid。"], terms=["afraid（アフレイド）…こわい"], miss=["× ④ proud → 前半に出ていない"],
  prac=P("I wasn't tired, but my brother was [　].　省略された語は？　① tired　② happy", "前の文の語をくり返す。", "① tired", "my brother was tired の tired が省略。")),
 dict(no="(6)", ttl="コンテストのあとにしたこと", ask="ジュディがコンテストのあとにしたこと。", prob="From that day on, Judy joined more school events, [[helped younger students with their science projects]], …<br>① She became a teacher.　② She helped younger students with science.　③ She moved to another school.　④ She stopped studying science.",
  fig=three("あとで何をした？", "[[helped younger students with their science projects]]", "→ ②"), ans="②", steps=["From that day on（その日から）のあとを読む。", "年下の生徒の科学の研究を手伝った → ②。"], terms=["from that day on…その日から"], miss=["× ① → 先生になったとは書いていない"],
  prac=P("After the trip, Mika started to study English every day.　旅行のあとミカは？　① 毎日英語を勉強した　② 旅行をやめた", "After のあと。", "①", "started to study English every day。")),
])

DAIMON = [A, B, C, D, E, F, G]
