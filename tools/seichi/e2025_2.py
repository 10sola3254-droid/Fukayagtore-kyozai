# -*- coding: utf-8 -*-
# 2025年度 正智深谷 第2回 英語
from seigen import sl, table, oxtable, cards, mk
from e2026_1 import ch, three

META = dict(year=2025, kai="第2回", subj="英語", chip="中3 英語",
    lead="この1冊だけで、本番の問題と答えの理由がわかるようにしています。英文はかたまりごとに区切り、すぐ下にその部分の日本語訳をつけました。答えの根拠は<span class='mk'>薄い黄色のマーカー</span>、答えの語は<span class='r'>赤</span>で示しています。",
    lead2="例題（本番の問題）の解説を読んだら、すぐ下の「練習」を解きましょう。練習の答えは点線の下にあります。解いてから見ること。")
MADE = "※練習用に作成した問題です。"
def P(q, hint, a, exp): return dict(q=q, hint=hint, a=a, exp=exp, made=MADE)
def bq(no, ttl, ask, en, choices, ans, fig, steps, terms, miss, prac):
    return dict(no=no, ttl=ttl, ask=ask, prob=f"{en}{ch(choices)}", fig=fig, ans=ans, steps=steps, terms=terms, miss=miss, prac=prac)
def Q(no, ttl, ask, prob, fig, ans, steps, terms, miss, prac):
    return dict(no=no, ttl=ttl, ask=ask, prob=prob, fig=fig, ans=ans, steps=steps, terms=terms, miss=miss, prac=prac)

A = dict(id="大問A", title="発音（下線部の発音が同じもの）", qs=[
 Q("(1)", "break の ea と同じ音", "br<u>ea</u>k（ブレイク）の ea と同じ音。", "br<u>ea</u>k　① br<u>ea</u>d　② sp<u>ea</u>k　③ h<u>ea</u>d　④ gr<u>ea</u>t",
   table(["語", "読み", "ea", ""], [["br<u>ea</u>k", "ブレイク", "エイ", ""], ["① bread", "ブレッド", "エ", "x:×"], ["② speak", "スピーク", "イー", "x:×"], ["③ head", "ヘッド", "エ", "x:×"], ["④ great", "グレイト", "エイ", "o:○"]]),
   "④", ["break の ea は めずらしい「エイ」。", "同じ「エイ」は great → ④。"], ["ea を エイ と読む語…break・great・steak"], ["× speak → イー"],
   P("下線部の発音が st<u>ea</u>k と同じものは？　① gr<u>ea</u>t　② t<u>ea</u>　③ r<u>ea</u>dy", "steak＝ステイク。", "①", "great＝グレイト（エイ）。")),
 Q("(2)", "light の i と同じ音", "l<u>i</u>ght（ライト）の i と同じ音。", "l<u>i</u>ght　① h<u>i</u>t　② l<u>i</u>ft　③ n<u>i</u>ght　④ Chr<u>i</u>stmas",
   table(["語", "読み", "i", ""], [["l<u>i</u>ght", "ライト", "アイ", ""], ["① hit", "ヒット", "イ", "x:×"], ["② lift", "リフト", "イ", "x:×"], ["③ night", "ナイト", "アイ", "o:○"], ["④ Christmas", "クリスマス", "イ", "x:×"]]),
   "③", ["igh の i は「アイ」。", "night → ③。"], ["igh…アイ（high・right）"], ["× lift → イ"],
   P("下線部の発音が h<u>i</u>gh と同じものは？　① r<u>i</u>ght　② s<u>i</u>t　③ b<u>i</u>g", "igh＝アイ。", "①", "right＝ライト。")),
])

B = dict(id="大問B", title="適語（句）選択",
 intro='<div class="intro"><div class="cap">この大問の重要表現</div>' + table(["表現", "発音", "意味"], [["decide to 〜", "ディサイド", "〜することに決める"], ["tell 人 もの", "テル", "人にものを話す"], ["for ＋ 期間", "フォー", "〜の間"], ["How far 〜?", "ハウ ファー", "どのくらい遠い？"], ["have been to 〜", "ビーン", "〜へ行ったことがある"], ["whose ＋ 名詞", "フーズ", "その人の〜"], ["be surprised at 〜", "サプライズド", "〜におどろく"]]) + '</div>',
 qs=[
 bq("(1)", "順番の and", "「市場に行って果物を買った」。", "She went to the market (　) she bought some fruits.", "① if　② and　③ but　④ while", "② and", cards(["went to the market"], "c1") + '<span class="arrow">→そして</span>' + cards(["bought some fruits"], "c2"), ["行った → 買った（順番）→ and。"], ["and…そして"], ["× but → 反対の内容のとき"], P("I got up (　) washed my face.　① and　② but", "順番。", "① and", "起きて、顔を洗った。")),
 bq("(2)", "decide to 〜", "「会議を早く始めることに決めた」。", "They decided (　) the meeting earlier.", "① to start　② starting　③ start　④ started", "① to start", cards(["decided", "{{to start}}"], "c1"), ["decide のあと → to ＋ 原形。"], ["decide to 〜"], ["× starting → decide 〜ing とは言わない"], P("He decided (　) abroad.　① to study　② studying", "decide のあと。", "① to study", "decide to 〜。")),
 bq("(3)", "tell 人 もの", "「友達におもしろい話をした」。", "He (　) his friend an interesting story about his trip to Europe.", "① told　② talked　③ spoke　④ said", "① told",
    table(["動詞", "形"], [["{{tell}}", "{{tell 人 もの（話）}}"], ["talk", "talk to 人"], ["say", "say もの（to 人）"], ["speak", "speak 言語"]]), ["後ろに 人（his friend）＋ もの（a story）。", "この形をとれるのは tell → told。"], ["told…tell の過去形"], ["× said → said his friend とは言わない"], P("Please (　) me your name.　① tell　② say", "人＋もの。", "① tell", "tell me your name。")),
 bq("(4)", "for ＋ 期間", "「3年間ずっと働いている」。", "She has been working here (　) three years.", "① since　② for　③ during　④ in", "② for", table(["語", "後ろ"], [["{{for}}", "{{期間（three years）}}"], ["since", "始まった時（2020）"]]), ["three years は期間 → for。"], ["has been working…ずっと働いている"], ["× since → 後ろは「始まった時」"], P("I have lived here (　) 2015.　① for　② since", "2015 は始まった時。", "② since", "since＋始まった時。")),
 bq("(5)", "人＋who", "the man を説明する語。", "Do you know the man (　) lives near our school?", "① who　② what　③ which　④ and", "① who", cards(["the man"], "c1") + '<span class="arrow">←</span>' + cards(["{{who}} lives …"], "c2"), ["人＋動詞 → who。"], ["who…人を説明"], ["× which → もの"], P("I know a girl (　) plays the piano.　① who　② which", "人。", "① who", "人＋who。")),
 bq("(6)", "How far", "「駅までどのくらい（遠い）？」。", "How (　) is it to the station?", "① long　② far　③ many　④ large", "② far", table(["How 〜", "たずねること"], [["{{How far}}", "{{きょり}}"], ["How long", "長さ・時間"], ["How many", "数"]]), ["to the station（駅まで）→ きょり → far。"], ["far…遠い"], ["× long → 時間・長さ"], P("How (　) is it from here to Tokyo?　① far　② many", "きょり。", "① far", "How far。")),
 bq("(7)", "have been to 〜", "「香港に一度も行ったことがない」。", "Ms. Brady has never (　) to Hong Kong.", "① visited　② stayed　③ been　④ had", "③ been", cards(["has never", "{{been}}", "[[to]] Hong Kong"], "c1"), ["have been to 〜＝〜へ行ったことがある。", "visited なら to がいらない。"], ["have been to…行ったことがある"], ["× visited → visit to とは言わない"], P("I have (　) to Kyoto twice.　① been　② gone　③ visited", "経験・to がある。", "① been", "have been to。")),
 bq("(8)", "名詞＋過去分詞", "「母によって作られたケーキ」。", "The cake (　) by his mother was delicious.", "① make　② to make　③ making　④ made", "④ made", cards(["The cake"], "c1") + '<span class="arrow">←</span>' + cards(["{{made}} by his mother"], "c2"), ["ケーキは「作られた」→ 過去分詞 made。"], ["made by 〜…〜によって作られた"], ["× making → ケーキが作るのではない"], P("This is a car (　) in Japan.　① made　② making", "車は「作られた」。", "① made", "過去分詞。")),
 bq("(9)", "whose ＋ 名詞", "「みんなが名前を知っているテニス選手」。", "She is a tennis player (　) name everyone knows.", "① who　② which　③ that　④ whose", "④ whose", cards(["a tennis player"], "c1") + '<span class="arrow">←</span>' + cards(["{{whose}} name everyone knows"], "c2") + '<div class="small">その人の名前をみんなが知っている</div>', ["後ろに name（名詞）が続く → 「その人の〜」→ whose。"], ["whose…その人の"], ["× who → 後ろに名詞は続かない"], P("I have a friend (　) father is a doctor.　① whose　② who", "後ろが名詞 father。", "① whose", "その人の父 → whose。")),
 bq("(10)", "be surprised at", "「その知らせにおどろいた」。", "I was surprised (　) the news.", "① on　② at　③ for　④ in", "② at", cards(["surprised", "{{at}}"], "c1"), ["be surprised at 〜。"], ["surprised…おどろいた"], ["× for"], P("We were surprised (　) the big fish.　① at　② on", "", "① at", "be surprised at。")),
])

CSEL = "① I'll show them to you later.　② what happened to you?　③ thank you for everything.　④ let's meet there at 10 AM.　⑤ did you take any photos?　⑥ I haven't been there yet.　⑦ sorry, I'm busy on Saturday.　⑧ we can go there together sometime."
C_PASS = ('<div class="passage"><div class="cap">本文（週末の話）とスラッシュ訳</div>'
 + sl("We went hiking / and had a picnic by the lake. / The view was amazing.", "ハイキングに行き / 湖のそばでピクニックをした / 景色がすばらしかった", "B")
 + sl("Wow, that sounds wonderful. / ( 13 )", "わあ、すてきだね / {{写真はとった？}}", "A")
 + sl("Yes, I took lots of pictures. / ( 14 )", "うん、たくさんとった / {{あとで見せるね}}", "B")
 + sl("did you hear about the new cafe / that opened downtown?", "新しいカフェのこと聞いた？ / 町に開いた", "A")
 + sl("Yes, I heard about it. / But ( 15 ) / Have you?", "うん、聞いた / でも{{まだ行っていない}} / あなたは？", "B")
 + sl("That sounds great. / Maybe ( 16 )", "いいね / {{いつかいっしょに行けるね}}", "B")
 + sl("Sure, I'd love that. / How about next Saturday?", "もちろん / 次の土曜日はどう？", "A")
 + sl("That works for me. / ( 17 )", "大丈夫 / {{10時にそこで会おう}}", "B") + '</div>')
def cq(no, ttl, ask, around, ans, fig, steps, terms, miss, prac):
    return Q(no, ttl, ask, f"{around}<br><span class='small'>{CSEL}</span>", fig, ans, steps, terms, miss, prac)

C = dict(id="大問C", title="会話文（週末の話）", passage=C_PASS, qs=[
 cq("13", "写真をとった？", "A の質問。", "A：Wow, that sounds wonderful. ( 13 )<br>B：Yes, I took lots of pictures.", "⑤ did you take any photos?", three("何を聞いた？", "答えが[[Yes, I took lots of pictures.]]", "写真をとった？ → ⑤"), ["答えから質問を考える。", "→ ⑤。"], ["photo…写真"], ["× ② → Yes, I took … と合わない"], P("A: (　)<br>B: Yes, I bought a T-shirt.　① Did you buy anything?　② Where are you?", "答えから。", "①", "何か買った？")),
 cq("14", "あとで見せる", "写真をとったあとの言葉。", "B：Yes, I took lots of pictures. ( 14 )<br>A：I'd love to see them.", "① I'll show them to you later.", three("何と言った？", "Aが[[I'd love to see them]]（見たい）", "見せるね → ①"), ["次の返事「ぜひ見たい」。", "→ 見せるね → ①。"], ["show…見せる"], ["× ⑧ → カフェの話はまだ出ていない"], P("A: I made a cake. (　)<br>B: Thanks! I'd love to try it.　① I'll give you some.　② I'm busy.", "次の返事。", "①", "あげるね → 食べたい。")),
 cq("15", "まだ行っていない", "カフェについて「聞いた。でも（15）。あなたは？」", "B：Yes, I heard about it. But ( 15 ) Have you?<br>A：Yes, I went there last weekend.", "⑥ I haven't been there yet.", three("But のあとは？", "Have you?（あなたは行った？）", "まだ行っていない → ⑥"), ["Have you (been there)? と聞き返している。", "自分は「まだ行っていない」→ ⑥。"], ["not 〜 yet…まだ〜ない"], ["× ② → 流れに合わない"], P("A: Have you read this book?<br>B: No, (　) Have you?　① I haven't read it yet.　② I'm fine.", "聞き返す前に自分のこと。", "①", "まだ読んでいない。")),
 cq("16", "いっしょに行こう", "「いいね。たぶん（16）」。", "B：That sounds great. Maybe ( 16 )<br>A：Sure, I'd love that. How about next Saturday?", "⑧ we can go there together sometime.", three("何と言った？", "Aが[[How about next Saturday?]]と日にちを決める", "いつかいっしょに → ⑧"), ["Aが日にちを提案 → Bは「いっしょに行こう」と言った。", "→ ⑧。"], ["sometime…いつか"], ["× ⑦ → 土曜日はまだ出ていない"], P("A: The new park is nice.<br>B: Maybe (　)<br>A: Sure! How about Sunday?　① we can go there together.　② I'm sad.", "", "①", "いっしょに行こう → 日にち。")),
 cq("17", "待ち合わせ", "「それでいいよ。（17）」。", "A：How about next Saturday?<br>B：That works for me. ( 17 )", "④ let's meet there at 10 AM.", three("最後に何を決めた？", "土曜日に[[決まった]] → 時間・場所", "10時に会おう → ④"), ["土曜日で決まった。", "時間を決める → ④。"], ["That works for me.…それで大丈夫"], ["× ⑦ → 「土曜は忙しい」は That works for me と反対"], P("A: How about Friday?<br>B: OK. (　)　① Let's meet at the station at 5.　② I'm busy on Friday.", "OK のあと。", "①", "時間と場所を決める。")),
])

def dq(no, jp, en, words, ans, fig, steps, terms, miss, prac):
    return Q(no, jp, f"「{jp}」で、（　）の中の4番目の語（句）。", f"{jp}<br>{en}<br>{words}", fig, ans, steps, terms, miss, prac)

D = dict(id="大問D", title="並べかえ（4番目の語）",
 intro='<div class="intro"><div class="cap">並べかえの手順</div>①文の種類 → ②主語 → ③動詞のかたまり → ④何を・だれに → ⑤時・場所 → ⑥残りの語。</div>',
 qs=[
 dq("(1)", "海で泳ぐのはプールで泳ぐのよりも楽しい。", "(　) swimming in the pool.", "① in the sea　② than　③ more　④ is　⑤ swimming　⑥ fun", "③ more", cards(["⑤ Swimming", "① in the sea"], "c1") + cards(["④ is", "{{③ more}}", "⑥ fun", "② than"], "c2"), ["主語：Swimming in the sea。", "fun の比較級 → more fun than。", "4番目は more。"], ["more fun…もっと楽しい"], ["× funner → fun は more fun"], P("サッカーは野球よりおもしろい。<br>Soccer (① more ② is ③ interesting ④ than) baseball. 2番目は？", "is more interesting than。", "① more", "②①③④。")),
 dq("(2)", "彼が昨日であった女性はとても親切だった。", "(　) very kind.", "① he　② the woman　③ met　④ yesterday　⑤ was　⑥ who", "③ met", cards(["② The woman"], "c1") + '<span class="arrow">←</span>' + cards(["⑥ who", "① he", "{{③ met}}", "④ yesterday"], "c2") + cards(["⑤ was"], "c3"), ["主語：The woman ← who he met yesterday。", "そのあと was。4番目は met。"], ["関係代名詞（目的格）"], ["× who met he → 主語 he が先"], P("私が会った男の子はトムだ。<br>(① I ② the boy ③ met ④ who) is Tom. 3番目は？", "the boy who I met。", "① I", "②④①③。")),
 dq("(3)", "私たちは金曜日までにプロジェクトを終えなければなりません。", "(　).", "① by　② the project　③ Friday　④ finish　⑤ we　⑥ have to", "② the project", cards(["⑤ We", "⑥ have to", "④ finish", "{{② the project}}", "① by", "③ Friday"], "c1"), ["We have to finish ＋ もの ＋ by 〜（〜までに）。"], ["by…〜までに"], ["× by Friday を前に"], P("私は6時までに宿題を終えなければならない。<br>I (① finish ② have to ③ my homework ④ by) six. 3番目は？", "", "③ my homework", "②①③④。")),
 dq("(4)", "普段どこで英語の勉強をしていますか？", "(　)?", "① you　② do　③ study　④ English　⑤ usually　⑥ where", "⑤ usually", cards(["⑥ Where", "② do", "① you", "{{⑤ usually}}", "③ study", "④ English"], "c1"), ["疑問詞 Where ＋ do you。", "頻度の副詞 usually は一般動詞の前。"], ["usually…ふだん"], ["× study usually → 副詞は動詞の前"], P("あなたはふだん何時に起きますか。<br>What time (① you ② usually ③ do ④ get) up? 3番目は？", "do you usually get。", "② usually", "③①②④。")),
 dq("(5)", "違った文化について学ぶことは面白いです。", "(　) different cultures.", "① it　② to　③ about　④ learn　⑤ is　⑥ interesting", "② to", cards(["① It", "⑤ is", "⑥ interesting", "{{② to}}", "④ learn", "③ about"], "c1"), ["It is 〜 to …「…することは〜だ」。", "4番目は to。"], ["It is … to 〜"], ["× To learn を文頭に → 語群に it がある"], P("本を読むことは大切だ。<br>(① is ② it ③ important ④ to) read books. 3番目は？", "It is important to。", "③ important", "②①③④。")),
])

E_PASS = ('<div class="passage"><div class="cap">本文の要点とスラッシュ訳（熱帯雨林）</div>'
 + sl("Today, all over the world, / [[people use medicines / that are made from rainforest plants]].", "今日、世界中で / 人々は薬を使っている / 熱帯雨林の植物から作られた")
 + sl("The medicine for malaria / comes from the tree of Peru.", "マラリアの薬は / ペルーの木から来ている")
 + sl("Corn is one of the most eaten rainforest plants. / In 1987, in the Mexican rainforest, / they found a new kind / [[which is stronger than others]].", "トウモロコシは最もよく食べられる熱帯雨林の植物の1つ / 1987年、メキシコの熱帯雨林で / 新しい品種を見つけた / ほかより強い")
 + sl("But now / [[a new disease is travelling across the world]].", "しかし今 / 新しい病気が世界中に広がっている")
 + sl("[[The trees of the rainforest are important / for the earth's weather]] too", "熱帯雨林の木は大切だ / 地球の天気にとっても")
 + sl("We need to learn more / about the earth's weather / while ( 4 ).", "もっと学ぶ必要がある / 地球の天気について / （4）のうちに") + '</div>')

E = dict(id="大問E", title="長文読解（説明文：熱帯雨林）", passage=E_PASS, qs=[
 Q("(1)", "to make medicines について", "下線部(1)の説明として合うもの。", "① 世界中で熱帯雨林の植物から作られた薬が使われている。② マラリアの薬はマダガスカルの植物から ③ 危険な熱病がまん延 ④ 科学者が待っている",
   oxtable([["①", "世界中で使われている", "○", "[[people use medicines that are made from rainforest plants]]"], ["②", "マラリア＝マダガスカル", "×", "ペルーの木"], ["③", "熱病がまん延", "×", "書いていない"], ["④", "科学者が待っている", "×", "待っているのは薬（waiting in the rainforests）"]]),
   "①", ["○×表で確かめる。", "→ ①。"], ["medicine…薬"], ["× ④ → Many new medicines are waiting（薬が待っている）"], P("Many people use tea made from leaves.　合うのは？　① 葉から作ったお茶が使われる　② 茶は使われない", "", "①", "本文と一致。")),
 Q("(2)", "Corn について", "下線部(2)の説明として合うもの。", "① アメリカで半分の品種が開発 ② メキシコで発見された品種は他のものよりも病気に強かった ③ 原産地はメキシコ ④ 収穫が見込める品種",
   three("トウモロコシの説明は？", "1987年メキシコで[[stronger than others]]の新品種", "→ ②"), "②", ["病気で半分が死んだ → 新しい品種をさがした。", "メキシコで「ほかより強い」品種 → ②。"], ["disease…病気"], ["× ① → half は「病気で半分が死んだ」"], P("They found a new apple which is sweeter than others.　合うのは？　① ほかよりあまいリンゴを見つけた　② リンゴを食べた", "", "①", "sweeter than others。")),
 Q("(3)", "下線部(3)の意味", "a new disease is travelling across the world の意味。", "① 人々が旅行することで広まる ② 新しい病気が世界中に広まっている ③ 新たな問題は旅行 ④ 旅に出かけると病気になる",
   cards(["a new disease", "is travelling", "across the world"], "c1") + '<div class="small">新しい病気が ／ 移動している（広まっている）／ 世界中に</div>', "②", ["主語は a new disease（病気）。", "病気が travel ＝ 広まる → ②。"], ["across the world…世界中に"], ["× ① → 旅行するのは人ではない"], P("The news traveled fast.　意味は？　① その知らせはすぐに広まった　② 知らせは旅行した", "", "①", "travel＝伝わる・広まる。")),
 Q("(4)", "空欄(4)", "「（4）のうちに、地球の天気をもっと学ぶ必要がある」。", "① scientists are trying to find new ways to get oil. ② fruits are cheaper than meat. ③ we still have the rainforests. ④ rainforests are destroying the earth's environment.",
   three("何のうちに？", "熱帯雨林は天気に大切／[[こわすと見つけられない]]", "まだ熱帯雨林があるうちに → ③"), "③", ["while ＝ 〜しているうちに。", "熱帯雨林がなくなる前に → ③。"], ["while…〜する間に"], ["× ④ → 熱帯雨林がこわしているのではない"], P("Let's swim in the sea while (　).　① it's still summer　② it's snowing", "", "①", "夏のうちに。")),
 Q("(5)", "本文の内容と合うもの", "本文の内容と合致するもの。", "① 十分な知識をもっている ② 建築にも広く利用 ③ ほとんどが世界中で食べられている ④ 熱帯雨林は地球の気候に関して重要な役割を担っている",
   oxtable([["①", "十分な知識", "×", "we only know about a small number"], ["②", "建築", "×", "書いていない"], ["③", "ほとんどが世界中で", "×", "約2,000種は熱帯雨林の人だけ"], ["④", "気候に重要", "○", "[[important for the earth's weather]]"]]),
   "④", ["○×表。", "→ ④。"], ["weather…天気"], ["× ① → ほんの少ししか知らない"], P("（本文）Forests clean the air.　合うのは？　① 森は空気をきれいにする　② 森は空気をよごす", "", "①", "本文と一致。")),
])

F_PASS = ('<div class="passage"><div class="cap">本文の要点とスラッシュ訳（オリンピックの話）</div>'
 + sl("most of the 90,000 people / were only watching two men", "9万人のほとんどは / 2人だけを見ていた")
 + sl("people around the world / watched and waited. / ( 1 )", "世界中の人々が / 見て待っていた / （1）")
 + sl("Fred Lorz … competed in the 1904 marathon / — [[he travelled 17 kilometers in a car]]!", "フレッド・ローツは1904年のマラソンに出た / ― 17キロを車で移動した")
 + sl("But [[cheating is not the only problem]] / in the long history of the Olympics.", "しかし不正行為だけが問題ではない / オリンピックの長い歴史で")
 + sl("[[all fighting and wars stopped for the Olympics]], / but this has not happened in modern times.", "オリンピックのためにすべての戦いが止まった / しかしこれは近代では起きていない")
 + sl("[[Jesse Owens won four gold medals]] in Berlin", "ジェシー・オーエンスはベルリンで4つの金メダル") + '</div>')

F = dict(id="大問F", title="長文読解（説明文：オリンピックの歴史）", passage=F_PASS, qs=[
 Q("(1)", "空欄(1)", "「世界中の人が見て待っていた。（1）」", "① Who was the best?　② Who were they?　③ How did they practice?　④ What were they waiting for?",
   three("何が入る？", "決勝の前、[[watched and waited]]", "だれがいちばんか？ → ①"), "①", ["みんなが待っているのは結果。", "「だれがいちばん速いか？」→ ①。"], ["the best…いちばん"], ["× ② → だれかはもう書いてある"], P("Everyone watched the race. (　)　① Who would win?　② Where is it?", "", "①", "結果を待つ。")),
 Q("(2)", "Fred Lorz について", "下線部(2)の説明。", "① ステロイド ② ソウル ③ マラソンのレース中に車に乗って移動した ④ お金",
   three("何をした？", "[[he travelled 17 kilometers in a car]]", "→ ③"), "③", ["車で17キロ移動した → ③。", "ステロイドはベン・ジョンソン。"], ["cheat…ずるをする"], ["× ① → ベン・ジョンソンの話"], P("He took a bus during the race.　何をした？　① レース中にバスに乗った　② 走りきった", "", "①", "")),
 Q("(3)", "下線部(3)の意味", "cheating is not the only problem の意味。", "① 不正行為だけが問題なのではない。② 全く問題ではない ③ 唯一問題ない ④ 難しい",
   cards(["cheating", "is not", "the only problem"], "c1") + '<div class="small">不正行為は ／ ではない ／ 唯一の問題</div>', "①", ["not the only 〜＝唯一の〜ではない → ほかにもある。", "→ ①。"], ["the only…唯一の"], ["× ② → 問題であることは否定していない"], P("Money is not the only thing.　意味は？　① お金だけが大切なのではない　② お金は大切でない", "", "①", "")),
 Q("(4)", "this がさす内容", "下線部(4) this。", "① 不正行為 ② テロ ③ 選手が参加 ④ オリンピックの期間中、戦いが停止されること",
   three("this＝？", "[[all fighting and wars stopped for the Olympics]]", "戦いが止まること → ④"), "④", ["直前の文をさす。", "→ ④。"], ["指示語…前の文"], ["× ② → 前の段落の話"], P("We cleaned the park. This made us happy.　This＝？　① 公園をそうじしたこと　② 公園", "", "①", "")),
 Q("(5)", "1936年ベルリン大会", "下線部(5)の説明。", "① ヒトラーが選手 ② ドイツ人が大活躍 ③ 参加を拒否 ④ アメリカの陸上選手が4つの競技で金メダルを獲得した",
   three("ベルリン大会は？", "[[Jesse Owens won four gold medals]]（アメリカの選手）", "→ ④"), "④", ["スターはジェシー・オーエンス → ④。"], ["gold medal…金メダル"], ["× ② → ヒトラーの願いだが、そうならなかった"], P("Mika won three gold medals.　合うのは？　① 金メダル3つ　② 銀メダル3つ", "", "①", "")),
 Q("(6)", "本文の内容と合うもの", "本文と合致するもの。", "① 2人の短距離走選手のみが決勝を走った ② カナダの人々が血液検査を要求 ③ Richard Jewell は警察官 ④ ベルリン・オリンピックの結果は、ヒトラーの人種差別的な考えを否定するものだった",
   oxtable([["①", "2人だけ走った", "×", "8人が走った"], ["②", "カナダ人が要求", "×", "IOC が発表"], ["③", "警察官", "×", "書いていない"], ["④", "差別的な考えを否定", "○", "[[Hitler's racist ideas were wrong]]"]]),
   "④", ["○×表。", "→ ④。"], ["racist…人種差別的な"], ["× ① → 8人が走り、みんなが見ていたのが2人"], P("（本文）Many people knew his idea was wrong.　合うのは？　① その考えはまちがいだと示された　② 正しいと示された", "", "①", "")),
])

G_PASS = ('<div class="passage"><div class="cap">本文の要点とスラッシュ訳（ソニーとナン）</div>'
 + sl("“I am going to give our new house / to Tanya and the children.”", "「新しい家をあげるつもりだ / ターニャと子どもたちに」")
 + sl("“[[It is good for the children]]”", "「子どもたちのためになる」")
 + sl("[[Tanya ruined his life]] / — she went with other men, / and she kicked him out on the street.", "ターニャは彼の人生をめちゃくちゃにした / ほかの男と出ていき / 彼を通りに追い出した")
 + sl("There was [[hunger]] in his face.", "顔にはうえが表れていた")
 + sl("[[Nobody ever called her Ma'am.]]", "だれも彼女を「奥さま」と呼んだことがなかった")
 + sl("“Thank you. ( A ) … ( B )” / “What! ( C )”", "「ありがとう（A）…（B）」 / 「えっ（C）」")
 + sl("He understood ( 4 )", "彼はわかった（4）") + '</div>')

G = dict(id="大問G", title="長文読解（物語：ソニーとナン）", passage=G_PASS, qs=[
 Q("(1)", "家をあげる理由", "下線部(1)の理由。", "① 子どもたちのためになるから ② 犬を飼いたい ③ 不幸な犬 ④ もう一つ建てる",
   three("なぜ？", "[[It is good for the children]]", "→ ①"), "①", ["すぐ後の理由。→ ①。"], ["like dogs…犬のように（たとえ）"], ["× ② → 「犬のように」はたとえ"], P("“I'll give my bike to my brother. It's good for him.”　理由は？　① 弟のためになる　② 自転車がこわれた", "", "①", "")),
 Q("(2)", "ナンが理解できなかった理由", "下線部(2)の理由。", "① 良い人で信用できる ② ソニーは前妻からひどい仕打ちを受けていたから ③ ナンが売った ④ 違う人と結婚",
   three("なぜ理解できない？", "[[Tanya ruined his life]]（ひどいことをした）", "→ ②"), "②", ["前妻はソニーにひどいことをした。", "なのにまだ気にかける → 理解できない → ②。"], ["ruin…めちゃくちゃにする"], ["× ③ → 売ったのはターニャ"], P("She was mean to him, but he still helps her. I can't understand why.　なぜ理解できない？　① 意地悪されたのに助けるから", "", "①", "")),
 Q("(3)", "「どんな路上生活者？」と思った理由", "下線部(3)の理由。", "① 汚い身なり ② ほかに話しかける人がいない ③ ソニーが丁寧な言葉で話しかけてきたから ④ フルーツを売っていた",
   three("なぜそう思った？", "“Yes, [[Ma'am]].” → [[Nobody ever called her Ma'am]]", "ていねいな言葉 → ③"), "③", ["Ma'am（奥さま）はていねいな呼び方。", "だれもそう呼ばなかった → ③。"], ["Ma'am…ていねいな呼びかけ"], ["× ④ → 売っていたのはナン"], P("The boy said “Thank you, sir.” to me. Nobody called me sir before.　おどろいた理由は？　① ていねいに呼ばれた", "", "①", "")),
 Q("(4)", "出会った日", "ソニーとナンが出会った日の説明。", "① ソニーはお腹を空かせているようだった ② 毎日あげると約束 ③ 教会に保護 ④ スーツ",
   three("出会った日は？", "There was [[hunger]] in his face. / You hungry? — Yes", "→ ①"), "①", ["顔にうえ・お腹すいた？ → ①。", "教会・スーツはあとの日。"], ["hunger…うえ"], ["× ③ → 別の日"], P("（本文）On the first day, he looked tired.　最初の日は？　① つかれて見えた", "", "①", "")),
 Q("(5)", "文を入れる位置", "I am happy to see that you are alright now. が入る位置。", "“Thank you. (A)” … “but why are you giving me so much money? (B)” … “What! (C)” … “Yes, thanks to you. …”<br>① (A) ② (B) ③ (C) ④ (D)",
   three("どこ？", "(C)：[[あの路上の人だったと知った直後]]", "元気になってうれしい → ③"), "③", ["正体を知って「今は元気でうれしい」。", "→ (C) ③。"], ["alright…元気で"], ["× (A) → まだだれか気づいていない"], P("“Is that you, Ken? (　)” “Yes, I'm fine now.”　入る文は？　① I'm glad you're OK.", "", "①", "")),
 Q("(6)", "空欄(4)", "ソニーがわかったこと。", "① best man … couldn't live ② put off his plan ③ she wouldn't work ④ that she trusted him and she was strong enough to wait.",
   three("何がわかった？", "[[she trusted him]]／また家をいっしょに建てよう", "→ ④"), "④", ["ナンは信じて家をゆずった。", "→ ④。"], ["trust…信じる"], ["× ③ → いっしょに建てると言った"], P("（本文）She said “OK, I'll wait.” He understood (　).　① that she trusted him　② that she was angry", "", "①", "")),
])

DAIMON = [A, B, C, D, E, F, G]
