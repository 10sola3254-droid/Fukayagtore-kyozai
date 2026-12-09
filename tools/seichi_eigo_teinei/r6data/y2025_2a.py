# -*- coding: utf-8 -*-
# 2025年度 正智深谷 第2回 英語　大問A〜D
from sg import *

A = Dai("A", "発音（下線部の発音が同じもの）",
 asklist([(1, "br<u>ea</u>k の ea と同じ音", "「エイ」か「エ」か「イー」か"),
          (2, "l<u>i</u>ght の i と同じ音", "「アイ」か「イ」か")]) +
 '<div class="lead"><b>発音問題のコツ</b>　1語ずつ小さく声に出す。同じつづりでも音がいくつかあるものは表で覚える。' +
 tbl(["つづり", "音", "例"],
     [["ea", "{{エイ}}", "br<u>ea</u>k・gr<u>ea</u>t（この2語だけと覚える）"], ["ea", "エ", "br<u>ea</u>d・h<u>ea</u>d"], ["ea", "イー", "sp<u>ea</u>k・t<u>ea</u>"],
      ["i（igh）", "{{アイ}}", "l<u>i</u>ght・n<u>i</u>ght・h<u>i</u>gh"], ["i", "イ", "h<u>i</u>t・l<u>i</u>ft・Chr<u>i</u>stmas"]]) + '</div>',
 [
 G(1, "break の ea（エイ）",
   "次の単語の下線部と発音が同じものを選びなさい。<br>br<u>ea</u>k　" + CH("① br<u>ea</u>d", "② sp<u>ea</u>k", "③ h<u>ea</u>d", "④ gr<u>ea</u>t"),
   "br<u>ea</u>k（ブレイク＝こわす・休けい）の ea ＝「エイ」と同じ音の語。", chunks([("br<u>ea</u>k", "ブレイク → エイ", 1)]),
   "④　gr<u>ea</u>t",
   [("①", "br<u>ea</u>d　ブ<b>レ</b>ッド", "×", "音がちがう", "エ"),
    ("②", "sp<u>ea</u>k　ス<b>ピー</b>ク", "×", "音がちがう", "イー"),
    ("③", "h<u>ea</u>d　<b>ヘ</b>ッド", "×", "音がちがう", "エ"),
    ("④", "gr<u>ea</u>t　グ<b>レイ</b>ト", "○", "同じ音", "エイ")],
   "ea を「エイ」と読むのは break と great くらい。セットで覚える。", head=("", "読み方", "", "音")),
 G(2, "light の i（アイ）",
   "次の単語の下線部と発音が同じものを選びなさい。<br>l<u>i</u>ght　" + CH("① h<u>i</u>t", "② l<u>i</u>ft", "③ n<u>i</u>ght", "④ Chr<u>i</u>stmas"),
   "l<u>i</u>ght（ライト＝光）の i ＝「アイ」と同じ音の語。", chunks([("l<u>i</u>ght", "ライト → アイ", 1)]),
   "③　n<u>i</u>ght",
   [("①", "h<u>i</u>t　<b>ヒ</b>ット", "×", "音がちがう", "イ"),
    ("②", "l<u>i</u>ft　<b>リ</b>フト", "×", "音がちがう", "イ"),
    ("③", "n<u>i</u>ght　<b>ナイ</b>ト", "○", "同じ音", "アイ"),
    ("④", "Chr<u>i</u>stmas　ク<b>リ</b>スマス", "×", "音がちがう", "イ")],
   "後ろに gh がつく igh は「アイ」（light・night・high・right）。", head=("", "読み方", "", "音")),
 ])

B = Dai("B", "適語（句）選択",
 asklist([(1, "went to the market (　) she bought some fruits", "2つの文をつなぐ"),
          (2, "decided (　) the meeting earlier", "decide のあとの形"),
          (3, "He (　) his friend an interesting story", "動詞 ＋ 人 ＋ 話"),
          (4, "has been working here (　) three years", "「3年間」"),
          (5, "the man (　) lives near our school", "前が人・後ろが動詞"),
          (6, "How (　) is it to the station?", "駅までの「距離」"),
          (7, "has never (　) to Hong Kong", "have been to 〜"),
          (8, "The cake (　) by his mother", "ケーキは「作られた」"),
          (9, "a tennis player (　) name everyone knows", "後ろに名詞 name"),
          (10, "surprised (　) the news", "be surprised ＿")]) +
 words([("market", "マーケット", "市場"), ("decide", "ディサイド", "決める"), ("earlier", "アーリア", "もっと早く"),
        ("interesting", "インタレスティング", "おもしろい"), ("trip", "トリップ", "旅行"), ("station", "ステイション", "駅"),
        ("delicious", "ディリシャス", "とてもおいしい"), ("be surprised at ～", "サプライズド", "～におどろく")]),
 [
 G(1, "and「そして」で2つの文をつなぐ",
   "She went to the market (　) she bought some fruits." + CH("① if", "② and", "③ but", "④ while"),
   "「市場に行った（　）果物を買った」の（　）。",
   flow("市場に行った", "<b>そして</b>（and）", "果物を買った"), "②　and",
   [("①", "if　もし〜なら", "×", "意味が合わない", ""),
    ("②", "and　そして", "○", "○", "行った → 買った（順番どおり）"),
    ("③", "but　しかし", "×", "意味が合わない", "反対の話ではない"),
    ("④", "while　〜する間に", "×", "意味が合わない", "")],
   bub_="前と後ろが<b>同じ向き</b>の話（行った → 買った）なら and、<b>反対</b>なら but。"),
 G(2, "decide to 〜「〜することに決める」",
   "They decided (　) the meeting earlier." + CH("① to start", "② starting", "③ start", "④ started"),
   "「会議をもっと早く（　）ことに決めた」の（　）。",
   chunks([("decided", "決めた", 1), ("to start", "始めることを", 4), ("the meeting", "会議を", 0), ("earlier", "もっと早く", 2)]) +
   tbl(["後ろが to 〜 の動詞", "後ろが 〜ing の動詞"], [["{{decide}}・want・hope・plan", "enjoy・finish・stop"]]), "①　to start",
   [("①", "to start", "○", "○", "decide to 〜"),
    ("②", "starting", "×", "形が合わない", "decide 〜ing とは言わない"),
    ("③", "start", "×", "形が合わない", "動詞が2つ並ぶ"),
    ("④", "started", "×", "形が合わない", "")],
   "decide は「これから〜する」と決める → 未来向きの to 〜。"),
 G(3, "tell ＋ 人 ＋ 話",
   "He (　) his friend an interesting story about his trip to Europe." + CH("① told", "② talked", "③ spoke", "④ said"),
   "後ろが「友だちに（人）」＋「おもしろい話を（もの）」。",
   chunks([("He", "彼は", 1), ("told", "話した", 4), ("his friend", "友だちに", 2), ("an interesting story", "おもしろい話を", 3)]) +
   tbl(["動詞", "後ろの形"], [["{{tell}}", "tell ＋ <b>人</b> ＋ 話（人をすぐ後ろに置ける）"], ["say", "say ＋ 言葉（say to 人）"], ["talk / speak", "talk to 人 / speak to 人"]]), "①　told",
   [("①", "told（tell の過去）", "○", "○", "tell ＋ 人 ＋ もの"),
    ("②", "talked", "×", "形が合わない", "talk to 人"),
    ("③", "spoke", "×", "形が合わない", "speak to 人"),
    ("④", "said", "×", "形が合わない", "say のすぐ後ろに人は来ない")],
   "4つとも「話す・言う」。決め手は<b>すぐ後ろに人が来るか</b>。"),
 G(4, "for ＋ 期間「〜の間」",
   "She has been working here (　) three years." + CH("① since", "② for", "③ during", "④ in"),
   "「3年（　）ここで働いている」の（　）。後ろは three years（期間の長さ）。",
   tbl(["語", "後ろ", "例"], [["{{for}}", "期間の<b>長さ</b>（数）", "for three years"], ["since", "<b>始まった時</b>", "since 2022"], ["during", "期間の<b>名前</b>", "during the summer"]]), "②　for",
   [("①", "since　〜から", "×", "形が合わない", "since のあとは始まった時"),
    ("②", "for　〜の間", "○", "○", "for three years"),
    ("③", "during　〜の間に", "×", "形が合わない", "数ではなく名前（夏休みなど）"),
    ("④", "in　〜のうちに", "×", "形が合わない", "")],
   "have been 〜ing（ずっと〜している）＋ <b>for</b> 長さ / <b>since</b> 始まり。"),
 G(5, "人 ＋ who（主格）",
   "Do you know the man (　) lives near our school?" + CH("① who", "② what", "③ which", "④ and"),
   "the man（人）を後ろから説明する語。すぐ後ろは動詞 lives。",
   chunks([("the man", "男の人（人）", 1), ("who", "", 4), ("lives near our school", "学校の近くに住んでいる", 2)]), "①　who",
   [("①", "who", "○", "○", "人 ＋ who ＋ 動詞"),
    ("②", "what", "×", "形が合わない", "前に名詞があるときは使わない"),
    ("③", "which", "×", "形が合わない", "もの・動物に使う"),
    ("④", "and", "×", "形が合わない", "lives の主語がなくなる")]),
 G(6, "How far 〜?「どのくらい遠い」",
   "How (　) is it to the station?" + CH("① long", "② far", "③ many", "④ large"),
   "「駅まで<b>どのくらい（の距離）</b>ですか」の（　）。",
   tbl(["形", "聞いていること"], [["How {{far}} 〜?", "<b>距離</b>（どのくらい遠い）"], ["How long 〜?", "時間・長さ"], ["How many 〜?", "数"]]), "②　far",
   [("①", "long", "×", "意味が合わない", "時間・長さ（How long does it take? なら時間）"),
    ("②", "far", "○", "○", "to the station ＝ 駅まで → 距離"),
    ("③", "many", "×", "形が合わない", "後ろに複数の名詞が必要"),
    ("④", "large", "×", "意味が合わない", "大きさ")],
   "「〜まで」→ 距離 → How far。答えは It's about 2 km. のようになる。"),
 G(7, "have never been to 〜「行ったことがない」",
   "Ms. Brady has never (　) to Hong Kong." + CH("① visited", "② stayed", "③ been", "④ had"),
   "has never ＿ <b>to</b> 〜（〜に行ったことがない）の ＿。",
   chunks([("has never", "一度も〜ない", 1), ("been", "", 4), ("to Hong Kong", "香港に", 2)]) +
   tbl(["形", "意味"], [["have {{been to}} 〜", "〜に行ったことがある"], ["have visited 〜", "〜を訪れたことがある（to はいらない）"]]), "③　been",
   [("①", "visited", "×", "形が合わない", "visit Hong Kong（to はつかない）"),
    ("②", "stayed", "×", "形が合わない", "stay in 〜"),
    ("③", "been", "○", "○", "have been to 〜"),
    ("④", "had", "×", "形が合わない", "")],
   "visited も意味は合いそうだが、後ろの <b>to</b> と合わない。"),
 G(8, "名詞 ＋ 過去分詞「〜された」",
   "The cake (　) by his mother was delicious." + CH("① make", "② to make", "③ making", "④ made"),
   "「お母さんに（　）ケーキはとてもおいしかった」の（　）。",
   chunks([("The cake", "ケーキ", 1), ("made", "作られた", 4), ("by his mother", "お母さんによって", 2), ("was delicious", "おいしかった", 3)]) +
   '<div class="small">The cake ← <b>made by his mother</b>（お母さんによって作られた）</div>', "④　made",
   [("①", "make", "×", "形が合わない", ""),
    ("②", "to make", "×", "意味が合わない", "「作るための」になる"),
    ("③", "making　作っている", "×", "意味が合わない", "ケーキが作っていることになる"),
    ("④", "made　作られた", "○", "○", "ケーキは「作られる」側")],
   "by 〜（〜によって）が見えたら<b>受け身</b>（過去分詞）。"),
 G(9, "whose ＋ 名詞「その〜が」",
   "She is a tennis player (　) name everyone knows." + CH("① who", "② which", "③ that", "④ whose"),
   "（　）のすぐ後ろに名詞 <b>name</b> がある。",
   chunks([("a tennis player", "テニス選手", 1), ("whose name", "その名前を", 4), ("everyone knows", "みんなが知っている", 2)]), "④　whose",
   [("①", "who", "×", "形が合わない", "後ろに名詞は来ない"),
    ("②", "which", "×", "形が合わない", "もの・動物"),
    ("③", "that", "×", "形が合わない", ""),
    ("④", "whose", "○", "○", "whose ＋ 名詞（その人の名前）")],
   "「彼女の名前 → みんなが知っている」。her name の her が whose に変わったと考える。"),
 G(10, "be surprised at 〜「〜におどろく」",
   "I was surprised (　) the news." + CH("① on", "② at", "③ for", "④ in"),
   "be surprised ＿ 〜（〜におどろく）の ＿。",
   chunks([("was surprised", "おどろいた", 1), ("at", "", 4), ("the news", "その知らせに", 2)]), "②　at",
   [("①", "on", "×", "形が合わない", ""),
    ("②", "at", "○", "○", "be surprised at 〜"),
    ("③", "for", "×", "形が合わない", ""),
    ("④", "in", "×", "形が合わない", "be interested in 〜 とまぜない")]),
 ])

CSEL = ("<div style='margin-top:1mm' class='small'>① I'll show them to you later.　② what happened to you?　③ thank you for everything.　④ let's meet there at 10 AM.<br>"
        "⑤ did you take any photos?　⑥ I haven't been there yet.　⑦ sorry, I'm busy on Saturday.　⑧ we can go there together sometime.</div>")
C_PASS = passage("本文（週末の話と新しいカフェ）",
 sl("Hi, Sarah! / How was your weekend?", "こんにちは、サラ！ / 週末はどうだった？", spk="A") +
 sl("It was great, thanks. / I went to the mountains / with some friends. / How about you?", "とてもよかったよ、ありがとう。 / 山に行ったの / 友だちと。 / あなたは？", spk="B") +
 sl("That sounds fun! / I just stayed at home / and watched movies. / What did you do / in the mountains?", "楽しそう！ / 私は家にいただけ / そして映画を見た。 / 何をしたの / 山で？", spk="A") +
 sl("We went hiking / and had a picnic / by the lake. / [[13:The view was amazing.]]", "ハイキングをして / ピクニックをしたよ / 湖のそばで。 / ながめがすばらしかった。", spk="B") +
 sl("Wow, / that sounds wonderful. / ( 13 )", "わあ、 / すてきだね。 / （13）", spk="A") +
 sl("[[13:Yes, I took lots of pictures.]] / ( 14 )", "うん、写真をたくさん撮ったよ。 / （14）", spk="B") +
 sl("[[14:I'd love to see them.]] / By the way, / did you hear about the new cafe / that opened downtown?", "ぜひ見たいな。 / ところで、 / 新しいカフェのこと聞いた？ / 町の中心にできた", spk="A") +
 sl("Yes, / I heard about it. / But ( 15 ) / [[15:Have you?]]", "うん、 / 聞いたよ。 / でも（15） / あなたは（行ったことある）？", spk="B") +
 sl("Yes, / I went there last weekend. / The coffee is really good, / and the music is nice.", "うん、 / 先週末に行ったよ。 / コーヒーがすごくおいしくて、 / 音楽もいいの。", spk="A") +
 sl("That sounds great. / Maybe ( 16 )", "よさそうだね。 / もしかしたら（16）", spk="B") +
 sl("[[16:Sure, I'd love that.]] / [[16:How about next Saturday?]]", "もちろん、ぜひ。 / 次の土曜日はどう？", spk="A") +
 sl("[[17:That works for me.]] / ( 17 )", "それで大丈夫。 / （17）", spk="B"),
 how="（　）の<b>前</b>と<b>次の人の返事</b>を読む。色は答えの根拠。")

def CQ(n, ttl, around, ask, rows_link, a, oxrows, bub_, miss_=None):
    oxrows = [(r[0], r[1], r[2], ("会話" if r[3] == "○" else r[3]), r[4]) for r in oxrows]
    b = prob(around + CSEL) + askline(ask) + link(n, rows_link, cap="（　）の前後 と 選択肢 をつなぐ") + bub(bub_) + ans(a) + ox(oxrows)
    if miss_:
        b += miss(miss_)
    return card(n, ttl, b)

C = Dai("C", "会話文（適文選択：週末の話と新しいカフェ）",
 asklist([(13, "「すてきだね」のあとの質問", "次のサラ「写真をたくさん撮ったよ」"),
          (14, "写真を撮ったあと、サラの言葉", "次の A「ぜひ見たい」"),
          (15, "カフェのことは聞いた。でも…", "あとの Have you?（あなたは？）"),
          (16, "「よさそう」のあと Maybe …", "次の A「ぜひ・土曜日は？」"),
          (17, "「それで大丈夫」のあと", "会うことが決まった")]) +
 words([("weekend", "ウィーケンド", "週末"), ("mountain", "マウンテン", "山"), ("go hiking", "ハイキング", "ハイキングに行く"),
        ("picnic", "ピクニック", "ピクニック"), ("lake", "レイク", "湖"), ("view", "ヴュー", "ながめ"),
        ("amazing", "アメイズィング", "すばらしい"), ("by the way", "バイ ザ ウェイ", "ところで"), ("downtown", "ダウンタウン", "町の中心に"),
        ("sometime", "サムタイム", "いつか"), ("That works for me.", "ワークス", "それで大丈夫"), ("later", "レイタ", "あとで")]) + C_PASS,
 [
 CQ(13, "写真について聞く",
    "B：… The view was amazing.<br>A：Wow, that sounds wonderful. ( 13 )<br>B：Yes, I took lots of pictures.",
    "A がサラにたずねたこと。",
    [("( 13 )", "A の質問", "Yes, I took lots of pictures.", "うん、写真をたくさん撮った（次の返事）", "→", "（　）", "次の返事")],
    "⑤　did you take any photos?",
    [("②", "何があったの？", "×", "話に合わない", "Yes で答えられない"),
     ("⑤", "写真は撮った？", "○", "○", "→「うん、たくさん撮った」"),
     ("⑥", "まだそこに行っていない", "×", "話に合わない", "")],
    "次の返事が <b>Yes</b> で始まる → （　）は Yes / No で答える質問（Did you 〜?）。photos ＝ pictures。"),
 CQ(14, "写真を見せる約束",
    "B：Yes, I took lots of pictures. ( 14 )<br>A：I'd love to see them.",
    "写真の話のあと、サラが言ったこと。",
    [("( 14 )", "サラの言葉", "I'd love to see them.", "ぜひ見たい（次の返事）", "→", "（　）", "次の返事")],
    "①　I'll show them to you later.",
    [("①", "あとで見せるね", "○", "○", "→「ぜひ見たい」"),
     ("③", "いろいろありがとう", "×", "話に合わない", ""),
     ("⑧", "いつか一緒に行けるかも", "×", "話に合わない", "カフェの話はまだ出ていない")],
    "them ＝ the pictures。「見せるね」→「ぜひ見たい」がつながる。"),
 CQ(15, "まだ行っていない",
    "A：… did you hear about the new cafe that opened downtown?<br>B：Yes, I heard about it. But ( 15 ) Have you?<br>A：Yes, I went there last weekend.",
    "But（でも）のあと、サラが言ったこと。",
    [("But ( 15 ) Have you?", "でも（　）。あなたは？", "I haven't been there yet.", "まだ行ったことがない", "→", "（　）", "選択肢"),
     ("Yes, I went there last weekend.", "うん、先週行った（次の返事）", "Have you (been there)?", "あなたは行ったことある？", "＝", "次の返事", "省略された言葉")],
    "⑥　I haven't been there yet.",
    [("④", "10時にそこで会おう", "×", "話に合わない", "まだ約束の話ではない"),
     ("⑥", "まだそこに行っていない", "○", "○", "聞いたことはある、でも行っていない"),
     ("⑦", "ごめん、土曜は忙しい", "×", "話に合わない", "")],
    "Have you? は <b>Have you been there?</b> の省略。前の文も have の形（I haven't been there）だとわかる。"),
 CQ(16, "一緒に行こうとさそう",
    "A：… The coffee is really good, and the music is nice.<br>B：That sounds great. Maybe ( 16 )<br>A：Sure, I'd love that. How about next Saturday?",
    "Maybe（たぶん・〜かも）のあと、サラが言ったこと。",
    [("( 16 )", "サラの言葉", "Sure, I'd love that. How about next Saturday?", "もちろん、ぜひ。次の土曜日は？（次の返事）", "→", "（　）", "次の返事")],
    "⑧　we can go there together sometime.",
    [("④", "10時にそこで会おう", "×", "話に合わない", "日にちがまだ決まっていない"),
     ("⑦", "ごめん、土曜は忙しい", "×", "話に合わない", "土曜日の話はこのあと"),
     ("⑧", "いつか一緒に行けるかも", "○", "○", "→「ぜひ。土曜は？」")],
    "「いつか一緒に」→「次の土曜日は？」と日にちを決める流れ。"),
 CQ(17, "会う時間を決める",
    "A：Sure, I'd love that. How about next Saturday?<br>B：That works for me. ( 17 )",
    "土曜日に決まったあと、サラが言ったこと。",
    [("That works for me.", "それで大丈夫（土曜日に決まった）", "let's meet there at 10 AM.", "10時にそこで会おう", "→", "前の会話", "選択肢")],
    "④　let's meet there at 10 AM.",
    [("③", "いろいろありがとう", "×", "話に合わない", ""),
     ("④", "10時にそこで会おう", "○", "○", "日にちのあとに時間を決める"),
     ("⑦", "ごめん、土曜は忙しい", "×", "話に合わない", "「大丈夫」と言ったばかり")],
    "That works for me.（それで大丈夫）＝ OK の意味。⑦の「忙しい」は反対になる。"),
 ])

def DQ(n, jp, en, opts, cells, a, how_list, miss_):
    b = (prob(f"{jp}<br>{en}<br>{opts}") + askline("日本文に合う英文を作り、（　）の中で<b>4番目</b>に来る語（句）の番号。") +
         steps(how_list, cap="並べ方") + order_fig(cells) + ans(a))
    if miss_:
        b += miss(miss_)
    return card(n, jp, b)

D = Dai("D", "並べかえ（4番目の語）",
 asklist([(1, "海で泳ぐのはプールで泳ぐより楽しい", "〜ing が主語 ＋ more 〜 than"),
          (2, "彼が昨日出会った女性はとても親切だった", "人 ＋ who ＋ 主語 ＋ 動詞"),
          (3, "金曜日までにプロジェクトを終えなければならない", "have to ＋ by"),
          (4, "普段どこで英語の勉強をしていますか", "疑問詞 ＋ do ＋ 主語 ＋ usually"),
          (5, "違った文化について学ぶことは面白い", "It is 〜 to …")]) +
 '<div class="lead"><b>並べかえの手順</b>（毎回この順）　①骨組み（主語＋動詞）を先に作る → ②「何を」→ ③説明のかたまり → ④<b>全部ならべてから</b>番号を数える。文頭に来る語も小文字になっている。</div>',
 [
 DQ(1, "海で泳ぐのはプールで泳ぐのよりも楽しい。", "(　) swimming in the pool.", "① in the sea　② than　③ more　④ is　⑤ swimming　⑥ fun",
    [("⑤ swimming", "泳ぐこと", 1), ("① in the sea", "海で", 1), ("④ is", "〜です", 2), ("{{③ more}}", "より", 4), ("⑥ fun", "楽しい", 3), ("② than", "〜よりも", 3)],
    "③　more", ["主語は「海で泳ぐこと」→ <b>Swimming in the sea</b>。", "fun（楽しい）の比較級は <b>more fun</b>。そのあと than swimming in the pool。"],
    "fun は funner としない。<b>more fun</b> で「より楽しい」。"),
 DQ(2, "彼が昨日であった女性はとても親切だった。", "(　) very kind.", "① he　② the woman　③ met　④ yesterday　⑤ was　⑥ who",
    [("② the woman", "女性", 1), ("⑥ who", "", 2), ("① he", "彼が", 2), ("{{③ met}}", "出会った", 4), ("④ yesterday", "昨日", 2), ("⑤ was", "〜だった", 3)],
    "③　met", ["主語：「女性」＋「彼が昨日出会った」→ the woman ← <b>who he met yesterday</b>。", "文の動詞は最後の <b>was</b> very kind。"],
    "he から始めない。主語は「女性」。who のあとは「主語 ＋ 動詞」の順。"),
 DQ(3, "私たちは金曜日までにプロジェクトを終えなければなりません。", "(　).", "① by　② the project　③ Friday　④ finish　⑤ we　⑥ have to",
    [("⑤ we", "私たちは", 1), ("⑥ have to", "〜しなければならない", 2), ("④ finish", "終える", 2), ("{{② the project}}", "プロジェクトを", 4), ("① by", "〜までに", 3), ("③ Friday", "金曜日", 3)],
    "②　the project", ["骨組み：We <b>have to finish</b>（終えなければならない）。", "何を → the project、いつまでに → <b>by</b> Friday（しめ切り）。"],
    "「〜までに（しめ切り）」は by。until（〜までずっと）とまちがえない。"),
 DQ(4, "普段どこで英語の勉強をしていますか？", "(　)?", "① you　② do　③ study　④ English　⑤ usually　⑥ where",
    [("⑥ where", "どこで", 1), ("② do", "", 2), ("① you", "あなたは", 2), ("{{⑤ usually}}", "普段", 4), ("③ study", "勉強する", 2), ("④ English", "英語を", 3)],
    "⑤　usually", ["疑問詞 <b>Where</b> が先頭 → do you（疑問文の形）。", "usually（普段）は<b>動詞 study の前</b>に置く。"],
    "usually・always・often は一般動詞の<b>前</b>。文の最後に置かない。"),
 DQ(5, "違った文化について学ぶことは面白いです。", "(　) different cultures.", "① it　② to　③ about　④ learn　⑤ is　⑥ interesting",
    [("① it", "それは", 1), ("⑤ is", "〜です", 2), ("⑥ interesting", "面白い", 2), ("{{② to}}", "〜すること", 4), ("④ learn", "学ぶ", 3), ("③ about", "〜について", 3)],
    "②　to", ["「〜することは…だ」→ <b>It is … to 〜</b>。", "It is interesting / to learn about different cultures。"],
    "it は「それ」と訳さない。後ろの to 〜 をさす仮の主語。"),
 ])
