# -*- coding: utf-8 -*-
# 2025年度 正智深谷 単願・第1回 英語
from seigen import sl, table, oxtable, cards, mk
from e2026_1 import ch, three

META = dict(year=2025, kai="第1回（単願）", subj="英語", chip="中3 英語",
    lead="この1冊だけで、本番の問題と答えの理由がわかるようにしています。英文はかたまりごとに区切り、すぐ下にその部分の日本語訳をつけました。答えの根拠は<span class='mk'>薄い黄色のマーカー</span>、答えの語は<span class='r'>赤</span>で示しています。",
    lead2="例題（本番の問題）の解説を読んだら、すぐ下の「練習」を解きましょう。練習の答えは点線の下にあります。解いてから見ること。")
MADE = "※練習用に作成した問題です。"
def P(q, hint, a, exp): return dict(q=q, hint=hint, a=a, exp=exp, made=MADE)
def bq(no, ttl, ask, en, choices, ans, fig, steps, terms, miss, prac):
    return dict(no=no, ttl=ttl, ask=ask, prob=f"{en}{ch(choices)}", fig=fig, ans=ans, steps=steps, terms=terms, miss=miss, prac=prac)

A = dict(id="大問A", title="発音（下線部の発音が同じもの）", qs=[
 dict(no="(1)", ttl="Christmas の t（読まない t）", ask="Chris<u>t</u>mas の t と同じ発音（ここでは発音しない）をふくむ語。", prob="Chris<u>t</u>mas　① ac<u>t</u>or　② ano<u>th</u>er　③ cus<u>t</u>om　④ lis<u>t</u>en",
  fig=table(["語", "読み", "t の音", ""], [["Chris<u>t</u>mas", "クリスマス", "読まない", ""], ["① ac<u>t</u>or", "アクタァ", "ト", "x:×"], ["② ano<u>th</u>er", "アナザァ", "ズ", "x:×"], ["③ cus<u>t</u>om", "カスタム", "ト", "x:×"], ["④ lis<u>t</u>en", "リスン", "読まない", "o:○"]]),
  ans="④", steps=["Christmas の t は読まない（クリスマス）。", "listen も t を読まない（リスン）→ ④。"], terms=["読まない文字…listen・often・castle の t"], miss=["× ② → th は「ズ」の音"],
  prac=P("下線部を読まないものは？　① cas<u>t</u>le　② <u>t</u>ea　③ wa<u>t</u>er", "castle＝キャスル。", "①", "castle の t は読まない。")),
 dict(no="(2)", ttl="sweat の ea と同じ音", ask="sw<u>ea</u>t（スウェット）の ea と同じ音。", prob="sw<u>ea</u>t　① ah<u>ea</u>d　② b<u>ea</u>ch　③ m<u>ea</u>l　④ p<u>ea</u>ce",
  fig=table(["語", "読み", "ea の音", ""], [["sw<u>ea</u>t", "スウェット", "エ", ""], ["① ah<u>ea</u>d", "アヘッド", "エ", "o:○"], ["② b<u>ea</u>ch", "ビーチ", "イー", "x:×"], ["③ m<u>ea</u>l", "ミール", "イー", "x:×"], ["④ p<u>ea</u>ce", "ピース", "イー", "x:×"]]),
  ans="①", steps=["sweat＝スウェット（エ）。", "ahead＝アヘッド（エ）→ ①。"], terms=["sweat…あせ", "ahead…前方に"], miss=["× ea はいつも「イー」と思う → head・bread・sweat は「エ」"],
  prac=P("下線部の発音が h<u>ea</u>vy と同じものは？　① r<u>ea</u>dy　② t<u>ea</u>ch　③ s<u>ea</u>", "heavy＝ヘヴィ。", "①", "ready＝レディ（エ）。")),
])

B = dict(id="大問B", title="適語（句）選択",
 intro='<div class="intro"><div class="cap">この大問の重要表現</div>' + table(["表現", "発音", "意味"], [["too 〜, so …", "トゥー", "〜すぎたので…"], ["opening ceremony", "セレモウニィ", "開会式"], ["borrow", "バロウ", "借りる"], ["until 〜", "アンティル", "〜まで（ずっと）"], ["both A and B", "ボウス", "AとBの両方"], ["be absent from 〜", "アブセント", "〜を休む"], ["stop 〜ing", "ストップ", "〜するのをやめる"], ["名詞 ＋ called 〜", "コールド", "〜と呼ばれる…"]]) + '</div>',
 qs=[
 bq("(1)", "明かりをつけた理由", "「（　）すぎたので明かりをつけた」。", "It was too (　), so I turned on the light.", "① dark　② long　③ straight　④ sunny", "① dark", three("なぜ明かりをつけた？", "[[turned on the light]]", "暗い → dark"), ["後ろ：明かりをつけた。", "理由は「暗すぎた」→ dark。"], ["turn on…（明かりを）つける"], ["× sunny → 晴れなら明かりはいらない"],
    P("It was too (　), so I opened the window.　① hot　② cold　③ dark", "窓を開けた理由。", "① hot", "暑すぎたので窓を開けた。")),
 bq("(2)", "opening ceremony（開会式）", "「パリオリンピックの開会（　）に感動した」。", "I was impressed by the opening (　) of the Olympic Games in Paris.", "① accident　② ceremony　③ college　④ volunteer", "② ceremony", cards(["opening", "{{ceremony}}"], "c1") + '<div class="small">開会式</div>', ["opening ceremony＝開会式。"], ["ceremony（セレモウニィ）…式"], ["× accident → 事故"],
    P("We had a graduation (　) in March.　① ceremony　② accident", "卒業「式」。", "① ceremony", "graduation ceremony＝卒業式。")),
 bq("(3)", "borrow（借りる）", "「図書館からこの本を（　）たい」。", "I would like to (　) this book from the library.", "① borrow　② invite　③ spend　④ win", "① borrow", cards(["{{borrow}} this book", "[[from]] the library"], "c1"), ["from the library（図書館から）→ 借りる。", "borrow → ①。"], ["borrow…借りる", "lend…貸す"], ["× lend と borrow の取りちがえ"],
    P("Can I (　) your pen?　① borrow　② lend　③ win", "あなたのペンを「借りても」いい？", "① borrow", "borrow＝借りる。")),
 bq("(4)", "until（〜までずっと）", "「真夜中（　）働いている」。", "I hear he works (　) midnight these days.", "① among　② by　③ during　④ until", "④ until",
    table(["語", "意味"], [["{{until}}", "{{〜までずっと（継続）}}"], ["by", "〜までに（期限）"]]), ["真夜中まで「ずっと」働く＝継続 → until。"], ["until…〜まで"], ["× by → 「〜までに（終える）」"],
    P("Please finish this (　) five o'clock.　① until　② by", "5時「までに」終える。", "② by", "期限 → by。")),
 bq("(5)", "both A and B", "「フランス語と中国語の（　）を話せる」。", "Sally can speak (　) French and Chinese.", "① both　② either　③ neither　④ so", "① both", cards(["{{both}}", "A", "[[and]]", "B"], "c1"), ["後ろに and → both A and B（両方）。"], ["either A or B…AかB", "neither A nor B…どちらも〜ない"], ["× either → or とセット"],
    P("He likes (　) dogs and cats.　① both　② either　③ neither", "and とセット。", "① both", "both A and B。")),
 bq("(6)", "be interested in", "「スケートボードに興味がある」。", "Jodie is interested (　) skateboarding now.", "① at　② in　③ on　④ to", "② in", cards(["interested", "{{in}}"], "c1"), ["be interested in 〜＝〜に興味がある。"], ["interested…興味がある"], ["× at → be good at と混同"],
    P("I'm interested (　) history.　① in　② at", "", "① in", "be interested in。")),
 bq("(7)", "be absent from", "「昨日学校を休んだ」。", "He was absent (　) school yesterday.", "① for　② from　③ of　④ with", "② from", cards(["absent", "{{from}}", "school"], "c1"), ["be absent from 〜＝〜を休む。"], ["absent…欠席の"], ["× of → absent from"],
    P("Three students were absent (　) class today.　① from　② at", "", "① from", "be absent from。")),
 bq("(8)", "stop 〜ing", "「勉強するためにゲームを（　）のをやめた」。", "I stopped (　) my video game to study.", "① play　② played　③ playing　④ to play", "③ playing",
    table(["形", "意味"], [["stop {{〜ing}}", "{{〜するのをやめる}}"], ["stop to 〜", "〜するために立ち止まる"]]), ["「ゲームをするのをやめた」→ stop playing。", "to study（勉強するために）は後ろにある。"], ["stop 〜ing"], ["× to play → 「ゲームをするために立ち止まった」になる"],
    P("Please stop (　) in class.　① talking　② to talk", "「話すのをやめて」。", "① talking", "stop 〜ing。")),
 bq("(9)", "名詞 ＋ 過去分詞（called 〜）", "「ジェイクと呼ばれる人」。", "Is there someone (　) Jake in this office?", "① call　② calls　③ called　④ to call", "③ called", cards(["someone"], "c1") + '<span class="arrow">←</span>' + cards(["{{called}} Jake"], "c2"), ["「ジェイクと呼ばれる人」→ someone called Jake。", "受け身の意味 → 過去分詞 called。"], ["called 〜…〜と呼ばれる"], ["× calls → 動詞が2つになる"],
    P("I have a dog (　) Pochi.　① named　② naming　③ name", "「ポチと名づけられた犬」。", "① named", "名詞＋過去分詞 named。")),
 bq("(10)", "関係代名詞 that（もの）", "a hotel（もの）を説明する語。", "We stayed at a hotel (　) was built more than 200 years ago.", "① when　② who　③ whose　④ that", "④ that", cards(["a hotel"], "c1") + '<span class="arrow">←</span>' + cards(["{{that}} was built …"], "c2"), ["先行詞 a hotel はもの。", "すぐ後ろに動詞 → that（which）。"], ["that…人にもものにも使える"], ["× who → 人だけ"],
    P("This is the bus (　) goes to the station.　① who　② that", "the bus はもの。", "② that", "もの＋動詞 → that/which。")),
])

CSEL = "① I am good at getting up early.　② Never forget with a pen and black shoes.　③ Glad to meet you.　④ Is there any problem?　⑤ Is that okay?　⑥ I learned a lot.　⑦ What can I do?　⑧ Why do you want to work here?"
C_PASS = ('<div class="passage"><div class="cap">本文（アルバイトの面接）とスラッシュ訳</div>'
 + sl("Thank you very much / for making time for me. / ( 13 )", "本当にありがとうございます / 時間をつくってくれて / {{お会いできてうれしいです}}", "A")
 + sl("I have already checked your resume, / but could you introduce your career?", "履歴書はもう見ました / でも経歴を紹介してくれますか", "B")
 + sl("I came to Australia / with a student visa / last month.", "オーストラリアに来ました / 学生ビザで / 先月", "A")
 + sl("( 14 )", "{{なぜここで働きたいのですか}}", "B")
 + sl("I was impressed / with the flat white here. / I would like to share / how great this coffee is.", "感動しました / ここのフラットホワイトに / 伝えたい / このコーヒーがどんなにすばらしいかを", "A")
 + sl("We need a staff / working from 5 to 8 a.m. / ( 15 )", "スタッフが必要です / 朝5時から8時まで働く / {{それでいいですか}}", "B")
 + sl("I'd love to. / ( 16 ) / Also, my school starts at 9 a.m.", "ぜひ / {{早起きは得意です}} / それに学校は9時から", "A")
 + sl("Okay, see you tomorrow. / ( 17 )", "では明日 / {{ペンと黒いくつを忘れずに}}", "B") + '</div>')

def cq(no, ttl, ask, around, ans, fig, steps, terms, miss, prac):
    return dict(no=no, ttl=ttl, ask=ask, prob=f"{around}<br><span class='small'>{CSEL}</span>", fig=fig, ans=ans, steps=steps, terms=terms, miss=miss, prac=prac)

C = dict(id="大問C", title="会話文（アルバイトの面接）", passage=C_PASS,
 intro='<div class="intro"><div class="cap">この大問の重要表現</div>' + table(["表現", "発音", "意味"], [["Glad to meet you.", "グラッド", "お会いできてうれしい"], ["resume", "レズュメイ", "履歴書"], ["be good at 〜ing", "グッド アット", "〜が得意"], ["Is that okay?", "オウケイ", "それでいいですか"]]) + '</div>',
 qs=[
 cq("13", "初対面のあいさつ", "面接の最初、お礼のあとに言うこと。", "A：Thank you very much for making time for me. ( 13 )<br>B：I have already checked your resume, …", "③ Glad to meet you.", three("最初のあいさつは？", "[[初対面]]の面接のはじめ", "お会いできてうれしい → ③"), ["面接のはじめ＝初対面。", "Glad to meet you. → ③。"], ["Glad to meet you.＝Nice to meet you."], ["× ⑥ I learned a lot. → 終わりに言うこと"],
    P("A: Hi, I'm Ken.<br>B: Hi, Ken. (　)　① Glad to meet you.　② See you.", "初対面。", "①", "初対面のあいさつ。")),
 cq("14", "働きたい理由をたずねる", "店長の質問。", "B：( 14 )<br>A：I was impressed with the flat white here. … I would like to share how great this coffee is …", "⑧ Why do you want to work here?", three("店長は何を聞いた？", "次にAが[[理由]]（コーヒーに感動・伝えたい）を話す", "なぜここで？ → ⑧"), ["次の答えは理由。", "理由をたずねる → Why 〜? → ⑧。"], ["impressed…感動した"], ["× ⑦ What can I do? → 「何をすればいい？」"],
    P("A: (　)<br>B: Because I like children.　① Why do you want to be a teacher?　② Where is the school?", "B は Because で答えた。", "①", "Because → Why の質問。")),
 cq("15", "条件を確かめる", "「朝5時〜8時に働くスタッフが必要です」のあと。", "B：We need a staff working from 5 to 8 a.m. ( 15 )<br>A：I'd love to.", "⑤ Is that okay?", three("何をたずねた？", "Aが[[I'd love to.]]（ぜひ）と答えた", "それでいいですか → ⑤"), ["I'd love to.（ぜひ）で答えられる質問。", "→ Is that okay? → ⑤。"], ["I'd love to.…ぜひしたい"], ["× ④ Is there any problem? → 答えは No が自然"],
    P("A: We meet at 7 a.m. (　)<br>B: Sure!　① Is that okay?　② What's wrong?", "Sure! で答える。", "①", "「それでいい？」→ Sure!")),
 cq("16", "朝早い仕事への答え", "「ぜひ。（16）それに学校は9時から」。", "A：I'd love to. ( 16 ) Also, my school starts at 9 a.m. It is the best for me.", "① I am good at getting up early.", three("朝5時でも大丈夫な理由は？", "[[from 5 to 8 a.m.]]／Also（それに）", "早起きが得意 → ①"), ["朝5時から → 早起きが必要。", "Also の前にもう1つ良い理由 → 早起きが得意 → ①。"], ["be good at 〜ing…〜が得意"], ["× ⑥ → 学んだことの話ではない"],
    P("A: The job starts at 6 a.m.<br>B: No problem. (　)　① I always get up early.　② I'm sleepy.", "朝6時でも大丈夫な理由。", "①", "いつも早起き → 大丈夫。")),
 cq("17", "最後の注意", "「では明日」のあとの店長の言葉。", "B：Okay, see you tomorrow. ( 17 )<br>A：I got it, thank you.", "② Never forget with a pen and black shoes.", three("最後に何と言った？", "Aが[[I got it]]（わかりました）", "持ち物の注意 → ②"), ["I got it.＝わかりました（指示への返事）。", "持ち物の指示 → ②。"], ["I got it.…了解"], ["× ④ → Is there any problem? に I got it は合わない"],
    P("A: See you tomorrow. (　)<br>B: OK, I will.　① Don't forget your lunch.　② How are you?", "OK, I will. で答える。", "①", "指示 → OK, I will.")),
])

def dq(no, jp, en, words, ans, fig, steps, terms, miss, prac):
    return dict(no=no, ttl=jp, ask=f"「{jp}」で、（　）の中の4番目の語（句）。", prob=f"{jp}<br>{en}<br>{words}", fig=fig, ans=ans, steps=steps, terms=terms, miss=miss, prac=prac)

D = dict(id="大問D", title="並べかえ（4番目の語）",
 intro='<div class="intro"><div class="cap">並べかえの手順</div>①文の種類 → ②主語 → ③動詞のかたまり → ④何を・だれに → ⑤時・場所 → ⑥残りの語。<br>' + table(["型", "意味"], [["比較級 than any other ＋ 単数", "ほかのどの〜よりも"], ["be made from 〜", "〜から作られる（材料が変わる）"], ["名詞 ＋ 主語 ＋ 動詞", "〜が…した名詞"], ["〜ing（動名詞）が主語", "〜することは"], ["Could you ＋ 動詞 ＋ 人 ＋ もの", "人にものを〜してくれますか"]]) + '</div>',
 qs=[
 dq("(1)", "富士山は日本のどの山よりも高いです。", "Mt. Fuji is (　) in Japan.", "① any　② higher　③ mountain　④ other　⑤ than", "④ other", cards(["② higher", "⑤ than", "① any", "{{④ other}}", "③ mountain"], "c1"), ["比較級 than any other ＋ 単数名詞。", "higher than any other mountain → 4番目は other。"], ["than any other＋単数"], ["× mountains（複数）にしない"],
    P("ケンはクラスのほかのどの生徒よりも速く走る。<br>Ken runs (① than ② faster ③ other ④ any) student. 3番目は？", "比較級 than any other。", "④ any", "faster than any other → 3番目 any。")),
 dq("(2)", "ワインは葡萄からできています。", "(　).", "① from　② grapes　③ made　④ is　⑤ wine", "① from", cards(["⑤ Wine", "④ is", "③ made", "{{① from}}", "② grapes"], "c1"), ["主語 Wine ＋ is made。", "材料が変わる → made from → 4番目 from。"], ["be made from…（原料）から作られる", "be made of…（材料）で作られる"], ["× made of → 形が変わる材料は from"],
    P("チーズは牛乳から作られる。<br>(① made ② milk ③ is ④ from ⑤ cheese). 3番目は？", "Cheese is made from milk.", "① made", "⑤③①④② → 3番目 made。")),
 dq("(3)", "私がヨーロッパ旅行で撮ったこれらの写真は美しいです。", "(　) were beautiful.", "① I　② these photos　③ took　④ during the trip　⑤ to Europe", "④ during the trip", cards(["② these photos"], "c1") + '<span class="arrow">←</span>' + cards(["① I", "③ took", "{{④ during the trip}}", "⑤ to Europe"], "c2"), ["主語：these photos。", "後ろから「私が旅行中に撮った」→ I took during the trip to Europe。", "4番目は during the trip。"], ["関係代名詞の省略"], ["× I took these photos を先に → were の主語がなくなる"],
    P("私が昨日買った本はおもしろい。<br>(① I ② the book ③ bought ④ yesterday) is interesting. 3番目は？", "the book ← I bought yesterday。", "③ bought", "②①③④ → 3番目 bought。")),
 dq("(4)", "食べる前に手を洗うことはとても重要です。", "Washing (　) very important.", "① your　② before　③ eating　④ hands　⑤ is", "③ eating", cards(["Washing", "① your", "④ hands", "② before", "{{③ eating}}"], "c1") + cards(["⑤ is"], "c2"), ["主語：Washing your hands before eating（〜すること）。", "そのあと is。", "4番目は eating。"], ["前置詞＋〜ing（before eating）"], ["× before eat → 前置詞のあとは 〜ing"],
    P("寝る前に歯をみがくことは大切だ。<br>Brushing (① teeth ② your ③ before ④ going) to bed is important. 3番目は？", "your teeth のあとに before going。", "③ before", "Brushing your teeth before going to bed → ②①③④ → 3番目 before。")),
 dq("(5)", "塩をとってもらえますか？", "(　)?", "① you　② could　③ pass　④ the salt　⑤ me", "⑤ me", cards(["② Could", "① you", "③ pass", "{{⑤ me}}", "④ the salt"], "c1"), ["Could you ＋ 動詞（pass）。", "pass ＋ 人 ＋ もの → pass me the salt。", "4番目は me。"], ["pass 人 もの…人にものをわたす"], ["× pass the salt me → 「人」が先"],
    P("その写真を見せてくれますか？<br>(① you ② show ③ me ④ can) the picture? 3番目は？", "Can you show me。", "② show", "④①②③ → 3番目 show。")),
])

E_PASS = ('<div class="passage"><div class="cap">本文の要点とスラッシュ訳（屋久島）</div>'
 + sl("It also receives more rain / than almost any other place on the planet.", "雨も多く受ける / 地球上のほとんどどの場所よりも")
 + sl("The temperature here / is generally higher / than in the rest of Japan.", "ここの気温は / ふつうより高い / 日本のほかの地域より")
 + sl("Thanks to its ( ア ), / Yakushima has been home / to about 1,900 kinds of plants.", "その（ア）のおかげで / 屋久島はふるさとになっている / 約1,900種類の植物の")
 + sl("And surprisingly, / [[40 of those plants]] / cannot be found anywhere else on Earth.", "そしておどろくことに / そのうち40種類は / 地球のほかのどこにもない")
 + sl("They have to walk / four or five hours / to see the Jomon Sugi.", "歩かなければならない / 4、5時間 / 縄文杉を見るために")
 + sl("There is a wooden platform / for viewing the tree. / It is designed to [[give them the best view]] / of the tree.", "木の展望台がある / 木を見るための / 最もよいながめを与えるように作られている / 木の")
 + sl("At the same time, / [[it protects the tree from damage]].", "同時に / 木を傷から守る")
 + sl("Despite this effort, / in 2005, / [[someone cut a 10-centimeter piece off the tree]].", "この努力にもかかわらず / 2005年に / だれかが木から10cmの切れはしを切り取った")
 + sl("Luckily, / such incidents are very rare.", "幸運にも / そのような出来事はとてもまれだ") + '</div>')

E = dict(id="大問E", title="長文読解（説明文：屋久島）", passage=E_PASS, qs=[
 dict(no="(1)", ttl="空欄(ア)", ask="「その（ア）のおかげで約1,900種の植物がある」。", prob="It also receives more rain … The temperature here is generally higher … Thanks to its (ア), Yakushima has been home to about 1,900 kinds of plants.<br>① discovery　② luck　③ space　④ weather",
  fig=three("何のおかげ？", "前の文：[[rain（雨）]]・[[temperature（気温）]]", "天気・気候 → weather ④"), ans="④ weather", steps=["前の文は雨と気温の話。", "まとめると「天気（気候）」→ weather。"], terms=["thanks to 〜…〜のおかげで"], miss=["× ② luck → 運の話ではない"],
  prac=P("The soil is rich and it rains a lot. Thanks to its (　), many vegetables grow there.　① nature　② money", "土・雨＝？", "① nature", "自然の条件のおかげ。")),
 dict(no="(2)", ttl="展望台の目的（2つ）", ask="下線部(イ) a wooden platform の設置目的を2つ。", prob="There is a wooden platform for viewing the tree. It is designed to give them the best view of the tree. At the same time, it protects the tree from damage.<br>① 日当たり ② 縄文杉を損傷から保護 ③ ごみ ④ 縄文杉の最もよい眺めを提供 ⑤ 入場料 ⑥ 動物",
  fig=oxtable([["②", "損傷から守る", "○", "[[it protects the tree from damage]]"], ["④", "最もよい眺め", "○", "[[give them the best view]]"], ["①③⑤⑥", "日当たり・ごみ・入場料・動物", "×", "書いていない"]]),
  ans="②・④", steps=["It is designed to 〜（〜のために作られた）と At the same time 〜 の2つ。", "→ ④ 眺め、② 保護。"], terms=["protect A from B…AをBから守る"], miss=["× 1つだけ答える → 「2つ選びなさい」"],
  prac=P("The fence keeps children safe. At the same time, it keeps dogs out.　フェンスの目的（2つ）は？　① 子どもを守る ② 犬を入れない ③ 花をかざる", "At the same time の前後。", "①・②", "2つの役わりが書いてある。")),
 dict(no="(3)", ttl="such incidents の内容", ask="下線部(ウ) such incidents（そのような出来事）がさすもの。", prob="Despite this effort, in 2005, someone cut a 10-centimeter piece off the tree. This shocking act made many people very angry. Luckily, such incidents are very rare.<br>① 見学者が急激に減少する ② 見学中に転倒する ③ 観光客が縄文杉を傷つける ④ 大雨で見られない",
  fig=three("such incidents＝？", "[[someone cut a 10-centimeter piece off the tree]]", "木を傷つける出来事 → ③"), ans="③", steps=["such（そのような）→ 前の文の出来事。", "だれかが木を切り取った → ③。"], terms=["incident…出来事・事件"], miss=["× 前の文を読まずに想像で選ぶ"],
  prac=P("Someone wrote on the wall. Such acts are not allowed.　Such acts とは？　① かべに落書きすること　② かべをそうじすること", "前の文。", "①", "such＝前に出たこと。")),
 dict(no="(4)", ttl="一致しないもの", ask="本文の内容と一致しないもの。", prob="① 約1,900種，屋久島でしか見られない植物がある。② 何時間もかけて高いところに登らなければ縄文杉を見ることができない。③ 世界遺産に登録された杉の森は屋久島にある。④ 屋久島は今後も芸術家たちに影響を与え続けるだろう。",
  fig=oxtable([["①", "1,900種が屋久島だけ", "×", "1,900種のうち[[40種]]がほかにない"], ["②", "何時間も登る", "○", "four or five hours"], ["③", "世界遺産の杉の森", "○", "UNESCO World Heritage site"], ["④", "芸術家に影響", "○", "inspire painters, poets and writers"]]),
  ans="①", steps=["数字に注目して本文と比べる。", "屋久島だけの植物は 40種 → ①は×。"], terms=["inspire…（芸術などの）ひらめきを与える"], miss=["× 1,900 と 40 をまちがえる"],
  prac=P("（本文）The zoo has 300 animals. 5 of them are very rare.<br>一致しないものは？　① 300種すべてめずらしい　② めずらしい動物は5種", "数字を比べる。", "①", "めずらしいのは5種だけ。")),
])

F_PASS = ('<div class="passage"><div class="cap">本文の要点とスラッシュ訳（杉原千畝）</div>'
 + sl("He did not obey / his father's ( ア ) / and chose the Humanities studies.", "彼は従わなかった / 父の（ア）に / 人文科学の勉強を選んだ")
 + sl("[[On November 23, 1939]], / Sugihara came to Lithuania / [[to open a Japanese Consulate in Kaunas]]", "1939年11月23日 / 杉原はリトアニアに来た / カウナスに日本領事館を開くために")
 + sl("To get a transit visa, / each person had to have / enough means to live in Japan.", "通過ビザを得るには / 一人ひとりが持たなければならなかった / 日本で暮らすのに十分なお金を")
 + sl("After the occupation of Lithuania, / [[the Soviet Union ordered the immediate closing]] / [[of all foreign offices in Kaunas]].", "リトアニアの占領のあと / ソ連はすぐに閉めるよう命じた / カウナスのすべての外国の事務所を")
 + sl("In such a situation, / Sugihara was in a hurry / to issue as many visas as possible.", "そのような状況で / 杉原は急いだ / できるだけ多くのビザを出そうと")
 + sl("he issued 2,193 [[hand written]] visas / while working 18 hours per day", "手書きのビザを2,193通出した / 1日18時間働きながら")
 + sl("Sugihara filled in visas / just before the Kaunas-Berlin train left / for Germany.", "杉原はビザを書いた / カウナス発ベルリン行きの列車が出る直前まで / ドイツへ") + '</div>')

F = dict(id="大問F", title="長文読解（伝記：杉原千畝）", passage=F_PASS,
 intro='<div class="intro"><div class="cap">この大問の重要表現</div>' + table(["表現", "発音", "意味"], [["obey", "オベイ", "従う"], ["refugee", "レフュジー", "難民"], ["consulate", "カンサレット", "領事館"], ["occupy", "アキュパイ", "占領する"], ["issue a visa", "イシュー", "ビザを発行する"]]) + '</div>',
 qs=[
 dict(no="(1)", ttl="空欄(ア)", ask="「父の（ア）に従わず、人文科学を選んだ」。", prob="He did not obey his father's (ア) and chose the Humanities studies.<br>① brain　② memory　③ story　④ will", fig=three("父の何に従わなかった？", "[[did not obey]]＋[[chose]]（自分で選んだ）", "父の意志 → will ④"), ans="④ will", steps=["obey（従う）の相手 → 父の考え・意志。", "will＝意志 → ④。"], terms=["will（名詞）…意志"], miss=["× ② memory → 記憶には従わない"],
  prac=P("She followed her mother's (　) and became a doctor.　① wish　② memory", "従う＝follow。", "① wish", "母の願いに従った。")),
 dict(no="(2)", ttl="1939年の出来事", ask="1939年の出来事として最も適切なもの。", prob="On November 23, 1939, Sugihara came to Lithuania to open a Japanese Consulate in Kaunas … In September 1939, the Second World War broke out as Germany and the Soviet Union attacked Poland …<br>① 日本がリトアニア国カウナス市に領事館をつくった。② リトアニアがソビエト連邦に侵攻し第二次世界大戦が勃発した。③ リトアニアは当時ソビエト連邦の一部であった。④ ドイツが武力でリトアニアを含むヨーロッパの大半を侵略した。",
  fig=oxtable([["①", "カウナスに領事館", "○", "[[to open a Japanese Consulate in Kaunas]]"], ["②", "リトアニアがソ連に侵攻", "×", "ドイツとソ連がポーランドを攻撃"], ["③", "ソ連の一部", "×", "[[still an independent country]]"], ["④", "ドイツが大半を侵略", "×", "1940年の話"]]),
  ans="①", steps=["1939年の文をさがす：11月23日に領事館を開きに来た。", "→ ①。"], terms=["break out…（戦争が）起こる"], miss=["× ② → 攻撃したのはドイツとソ連、相手はポーランド"],
  prac=P("（本文）In 1964, the Olympic Games were held in Tokyo.　1964年の出来事は？　① 東京でオリンピック　② 大阪で万博", "年号の文をさがす。", "①", "1964年＝東京オリンピック。")),
 dict(no="(3)", ttl="文を入れる位置", ask="「しかし、難民の大部分はこの条件を満たしていなかった」が入る位置。", prob="[A] To get a transit visa, each person [[had to have enough means to live in Japan]]. [B] Sugihara talked to the Japanese Ministry of Foreign Affairs several times. [C] … [D]<br>However, the majority of refugees did not meet this requirement.<br>① A ② B ③ C ④ D",
  fig=three("this requirement＝？", "[[had to have enough means to live in Japan]]（条件）", "条件の文のすぐ後 → B ②"), ans="② [B]", steps=["this requirement（この条件）→ 前に条件が書いてある。", "条件の文のすぐ後 → [B]。", "「しかし満たしていない」→ だから杉原は外務省と話した、とつながる。"], terms=["requirement…条件"], miss=["× [D] → 大臣の返事のあとでは流れがおかしい"],
  prac=P("[A] You need a ticket to enter. [B] Many people came. 「But some people didn't have one.」が入るのは？", "one＝ticket。", "[B]の位置（Aの文のすぐ後）", "チケットが必要 → しかし持っていない人も。")),
 dict(no="(4)", ttl="such a situation の内容", ask="下線部(イ) such a situation がさすもの。", prob="After the occupation of Lithuania, the Soviet Union ordered the immediate closing of all foreign offices in Kaunas. In such a situation, …<br>① ドイツがリトアニアを侵略している状況 ② 労働力が減っている状況 ③ ソビエト連邦より各国の外務省にカウナスから退去命令が出ている状況 ④ 日本政府よりドイツに移動するよう命令が出ている状況",
  fig=three("such a situation＝？", "[[the Soviet Union ordered the immediate closing of all foreign offices]]", "ソ連の退去命令 → ③"), ans="③", steps=["直前の文をさす。", "ソ連が外国の事務所をすぐ閉めるよう命じた → ③。"], terms=["order…命じる"], miss=["× ① → リトアニアを占領したのはソ連"],
  prac=P("The school closed because of the storm. In such a situation, we studied at home.　such a situation とは？　① あらしで学校が閉まった状況　② 晴れた日", "直前の文。", "①", "直前の内容。")),
 dict(no="(5)", ttl="杉原について一致しないもの", ask="杉原千畝について一致しないもの。", prob="① 日本政府からは発給が認められなかったが、ビザを発給し続けた。② 寝る間も惜しんでタイピングでビザを書き続けた。③ 電車でカウナスを離れる直前までビザを書き続けた。④ 第二次世界大戦後にイスラエルに行き、彼が救った人と実際に対面した。",
  fig=oxtable([["①", "認められないが発給", "○", "大臣は第三国のビザが必要と返事"], ["②", "タイピング", "×", "[[hand written visas]]（手書き）"], ["③", "列車が出る直前まで", "○", "just before the train left"], ["④", "イスラエルで対面", "○", "In 1969, … met many Jews"]]),
  ans="②", steps=["○×表で確かめる。", "本文は hand written（手書き）→ タイピングは× → ②。"], terms=["hand written…手書きの"], miss=["× ③ → 列車の話は本文にある"],
  prac=P("（本文）She wrote 100 letters by hand.　一致しないものは？　① 手紙を手書きした　② パソコンで手紙を書いた", "by hand＝？", "②", "手書きなので②は×。")),
 dict(no="(6)", ttl="タイトル", ask="本文のタイトル。", prob="① The Beginning and End of World War II　② The History of Jews in Europe　③ Escaping from Nazi Germany　④ 'Visas for Life' and the Bond for Humanity",
  fig=oxtable([["①", "戦争の始まりと終わり", "×", "一部だけ"], ["②", "ユダヤ人の歴史", "×", "一部だけ"], ["③", "ドイツからの脱出", "×", "中心は杉原"], ["④", "命のビザと人間のきずな", "○", "[[ビザで約6,000人を救った杉原の話]]"]]),
  ans="④", steps=["主人公は杉原、中心はビザで人々を救ったこと。", "→ ④ 'Visas for Life'。"], terms=["bond…きずな", "humanity…人間愛"], miss=["× ① → 背景であって中心ではない"],
  prac=P("（あらすじ）医者が戦争中に多くの子どもの命を救った話。タイトルは？　① A Doctor Who Saved Lives　② The History of War", "主人公と中心の出来事。", "①", "中心は「命を救った医者」。")),
])

G_PASS = ('<div class="passage"><div class="cap">本文の要点とスラッシュ訳（太陽の木）</div>'
 + sl("[[The tree]] stood by the door of her house. / All the year round, / this tree was covered / with white flowers and gold apples.", "その木は家の戸口に立っていた / 一年中 / この木はおおわれていた / 白い花と金のりんごで")
 + sl("[[They always gave out]] / [[wonderful warmth and sunlight]]. / So the tree was called the Sun Tree.", "いつも出していた / すばらしい暖かさと光を / それで太陽の木と呼ばれた")
 + sl("He shouted, / “How ( イ ) this tree is! / I want this tree.”", "王はさけんだ / 「この木はなんと（イ）なんだ / この木がほしい」")
 + sl("The best gardener planted the seed / and watered it every day. / But [[it didn't grow]].", "いちばんの庭師が種をまき / 毎日水をやった / でも育たなかった")
 + sl("[[“The Sun Tree needs this land to grow on.”]] / So he said to her, / “I am going to build a big house here / and live in it.”", "「太陽の木はこの土地が必要だ」 / それで王は言った / 「ここに大きな家を建てて / 住むつもりだ」")
 + sl("“Just a moment. / You must not build your house here. / ( オ )”", "「待って / ここに家を建ててはいけません / （オ）」")
 + sl("The tree is going out of the garden. / … At last, / the tree stopped / in front of the old woman's new little house.", "木が庭から出ていく / … ついに / 木は止まった / おばあさんの新しい小さな家の前で")
 + sl("He knew / that [[everything on his land wasn't his own]].", "王はわかった / 自分の土地のものすべてが自分のものではないと") + '</div>')

G = dict(id="大問G", title="長文読解（物語：太陽の木）", passage=G_PASS, qs=[
 dict(no="(1)", ttl="The tree の特徴", ask="下線部(ア) The tree の特徴。", prob="All the year round, this tree was covered with white flowers and gold apples. They always gave out wonderful warmth and sunlight.<br>① 一年中不思議な暖かさと光を放つ木 ② 一年中金色の花を咲かせ枯れることがない木 ③ 限られた時期にのみ金色の林檎 ④ 限られた時期にのみ白い花と赤い林檎",
  fig=oxtable([["①", "一年中・暖かさと光", "○", "[[All the year round]]・[[warmth and sunlight]]"], ["②", "金色の花", "×", "花は白、金はりんご"], ["③④", "限られた時期", "×", "一年中"]]),
  ans="①", steps=["All the year round＝一年中。", "warmth and sunlight＝暖かさと光 → ①。"], terms=["all the year round…一年中"], miss=["× ② → 金色なのはりんご"],
  prac=P("The lamp gives out soft light all night.　ランプの特徴は？　① 一晩中やわらかい光を出す　② 朝だけ光る", "all night＝？", "①", "一晩中・やわらかい光。")),
 dict(no="(2)", ttl="空欄(イ)", ask="「この木はなんと（イ）なんだ！この木がほしい」。", prob="He shouted, “How (イ) this tree is! I want this tree.”<br>① dangerous　② small　③ terrible　④ wonderful", fig=three("王はどう思った？", "[[I want this tree]]（ほしい）", "すばらしい → wonderful ④"), ans="④ wonderful", steps=["「ほしい」と思うのはすばらしいから。", "→ wonderful。"], terms=["How ＋ 形容詞 ＋ 主語 ＋ 動詞!…なんと〜だろう"], miss=["× ③ terrible → ほしいとは思わない"],
  prac=P("“How (　) this cake is! I want another one.”　① delicious　② bad", "もう1つほしい。", "① delicious", "おいしい → もう1つほしい。")),
 dict(no="(3)", ttl="文の並べかえ", ask="［ウ］に入る4文の順番。", prob="The old woman said to them, “Please give one seed to me.” They gave only one seed to her. ［ウ］ But the Sun Tree in the palace was soon dead.<br>ア After a few days, a little tree came up from the earth.　イ At last, it grew into another fine new Sun Tree.　ウ It grew and grew.　エ She planted it and watered it every day.",
  fig=cards(["エ 種をまいて水をやる"], "c1") + '<span class="arrow">→</span>' + cards(["ア 数日後、芽が出る"], "c2") + '<span class="arrow">→</span>' + cards(["ウ どんどん育つ"], "c3") + '<span class="arrow">→</span>' + cards(["イ ついに新しい太陽の木に"], "c4"),
  ans="⑤（エ→ア→ウ→イ）", steps=["種をもらう → まず「まいて水をやる」（エ）。", "After a few days（数日後）芽 → ア。", "It grew and grew → ウ、At last → イ。"], terms=["at last…ついに"], miss=["× At last（イ）を最初に置く → 最後の合図"],
  prac=P("ア Finally, I passed the test. イ I studied every day. ウ My grades got better.　正しい順は？", "Finally は最後。", "イ→ウ→ア", "毎日勉強 → 成績が上がる → ついに合格。")),
 dict(no="(4)", ttl="下線部(エ)の理由", ask="王が「ここに家を建てて住む」と言った理由。", prob="He thought, “[[The Sun Tree needs this land to grow on.]]” So he said to her, “I am going to build a big house here and live in it.”<br>① 木はおばあさんの家の土壌でしか育たないと思ったから ② 言うことをきかないから ③ 庭師の実力不足 ④ 身内にあげようと思った",
  fig=three("なぜ家を建てる？", "[[The Sun Tree needs this land to grow on]] → So", "この土地でしか育たない → ①"), ans="①", steps=["So（だから）の前が理由。", "「この土地が必要」→ ①。"], terms=["So…だから"], miss=["× ③ → 庭師が失敗したのは事実だが、王の考えた理由ではない"],
  prac=P("It was cold. So I wore a coat.　コートを着た理由は？　① 寒かったから　② 暑かったから", "So の前。", "①", "So の前が理由。")),
 dict(no="(5)", ttl="空欄(オ)", ask="鳥が王に言った言葉。", prob="“Just a moment. You must not build your house here. (オ)” But the king didn't take the bird's advice. … The tree … stopped in front of the old woman's new little house.<br>① The Sun Tree will always need help.　② The Sun Tree will be brighter than expected.　③ The Sun Tree won't be bright any more.　④ The Sun Tree won't live with you.",
  fig=three("鳥の注意は？", "このあと木が[[王の家から出ていき、おばあさんの家へ]]", "あなたとは住まない → ④"), ans="④", steps=["このあと木は飛んでいき、おばあさんの家で育つ。", "→ 「太陽の木はあなたと住まない」→ ④。"], terms=["advice…忠告"], miss=["× ③ → 明るさがなくなった話ではない"],
  prac=P("“Don't cut the tree. (　)” The man cut it, and the birds left.　① The birds won't stay here.　② The tree will grow.", "あとで鳥がいなくなった。", "①", "あとの出来事が予告されている。")),
 dict(no="(6)", ttl="一致しないもの", ask="本文と一致しないもの。", prob="① The old woman lived in a warm and bright house near the forests with the pet.　② When the king saw the Sun Tree, he thought it would be more expensive.　③ The king thought the Sun Tree was his because it was on his land.　④ The king took the Sun Tree and did not give the old woman the Sun Tree's seed.　⑤ The king finally gave up the Sun Tree to realize that not everything was his own.",
  fig=oxtable([["①", "暖かく明るい家", "○", "full of bright and warm light"], ["②", "もっと高価になる", "×", "[[値段の話はない]]"], ["③", "土地にあるから自分の物", "○", "it is on my land"], ["④", "種をあげなかった", "○", "Not one seed"], ["⑤", "最後にあきらめた", "○", "everything wasn't his own"]]),
  ans="②", steps=["○×表で確かめる。", "値段（expensive）の話はない → ②。"], terms=["expensive…高価な"], miss=["× ④ → 最初の1つはもらえたが、引っこしのとき王は「1つもやらない」と言った"],
  prac=P("（本文）The king wanted the bird because it sang beautifully.　一致しないものは？　① 王は鳥の歌が好き　② 王は鳥を売ろうとした", "本文にない内容は？", "②", "売る話はない。")),
])

DAIMON = [A, B, C, D, E, F, G]
