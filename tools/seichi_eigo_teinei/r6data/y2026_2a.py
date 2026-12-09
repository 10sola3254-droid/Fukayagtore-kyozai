# -*- coding: utf-8 -*-
# 2026年度 正智深谷 第2回 英語　大問A〜D
from sg import *

A = Dai("A", "発音（下線部の発音が同じもの）",
 asklist([(1, "sp<u>a</u>ce の a と同じ音", "声に出して「エイ」か"),
          (2, "h<u>ea</u>lth の ea と同じ音", "声に出して「エ」か「イー」か「アー」か")]) +
 '<div class="lead"><b>発音問題のコツ</b>　同じつづりでも音はいくつもある。<b>1語ずつ小さく声に出して</b>、問題の語と同じ音かを比べる。' +
 tbl(["つづり", "音", "例"],
     [["a", "{{エイ}}", "sp<u>a</u>ce・s<u>a</u>me・m<u>a</u>ke"], ["a", "ア／エ", "pr<u>a</u>ctice（ア）・<u>a</u>nyone（エ）・w<u>a</u>llet（ア／オ）"],
      ["ea", "{{エ}}", "h<u>ea</u>lth・m<u>ea</u>nt・br<u>ea</u>d"], ["ea", "イー／アー／イア", "m<u>ea</u>n（イー）・h<u>ea</u>rt（アー）・<u>ea</u>rth（アー）・th<u>ea</u>ter（イア）"]]) + '</div>',
 [
 G(1, "space の a と同じ音",
   "次の単語の下線部と発音が同じものを選びなさい。<br>sp<u>a</u>ce　" + CH("① w<u>a</u>llet", "② <u>a</u>nyone", "③ pr<u>a</u>ctice", "④ s<u>a</u>me"),
   "sp<u>a</u>ce（スペイス）の a ＝「エイ」と同じ音の語。", chunks([("sp<u>a</u>ce", "スペイス → エイ", 1)]),
   "④　s<u>a</u>me",
   [("①", "w<u>a</u>llet　<b>ワ</b>レット", "×", "音がちがう", "ア（オに近い）"),
    ("②", "<u>a</u>nyone　<b>エ</b>ニワン", "×", "音がちがう", "エ"),
    ("③", "pr<u>a</u>ctice　プ<b>ラ</b>クティス", "×", "音がちがう", "ア"),
    ("④", "s<u>a</u>me　<b>セイ</b>ム", "○", "同じ音", "エイ")],
   "anyone の a は「エ」。any・many の a は「エ」と覚える。", head=("", "読み方", "", "音")),
 G(2, "health の ea と同じ音",
   "次の単語の下線部と発音が同じものを選びなさい。<br>h<u>ea</u>lth　" + CH("① h<u>ea</u>rt", "② m<u>ea</u>nt", "③ th<u>ea</u>ter", "④ <u>ea</u>rth"),
   "h<u>ea</u>lth（ヘルス）の ea ＝「エ」と同じ音の語。", chunks([("h<u>ea</u>lth", "ヘルス → エ", 1)]),
   "②　m<u>ea</u>nt",
   [("①", "h<u>ea</u>rt　<b>ハー</b>ト", "×", "音がちがう", "アー"),
    ("②", "m<u>ea</u>nt　<b>メ</b>ント", "○", "同じ音", "エ（mean の過去形）"),
    ("③", "th<u>ea</u>ter　ス<b>ィア</b>タ", "×", "音がちがう", "イア"),
    ("④", "<u>ea</u>rth　<b>アー</b>ス", "×", "音がちがう", "アー（口をあまり開けない）")],
   "mean（ミーン）は「イー」でも、過去形 meant（メント）は「エ」になる。", head=("", "読み方", "", "音")),
 ])

B = Dai("B", "適語（句）選択",
 asklist([(1, "Don't (　) late for school.", "Don't のあと → 原形"),
          (2, "Minori (　) … for eight months.", "for ＋ 期間 →「ずっと」"),
          (3, "She (　) the news … every morning.", "every morning → 習慣"),
          (4, "the lady (　) we met …", "前が人"),
          (5, "Kaito is very happy (　) he passed …", "前と後ろの関係（理由）"),
          (6, "I bought a new dishwasher. You (　) wash …", "食洗機を買った → 洗う必要は？"),
          (7, "“(　) did you get there?” “By bike.”", "答えが「自転車で」"),
          (8, "I hope (　) you again", "hope のあとの形"),
          (9, "I will not go, (　).", "否定文の「〜も」"),
          (10, "(　) I got home, I washed …", "「〜するとすぐに」")]) +
 words([("be late for ～", "ビー レイト フォー", "～に遅れる"), ("month", "マンス", "（暦の）月"), ("remember", "リメンバ", "覚えている"),
        ("pass the exam", "パス ズィ イグザム", "試験に合格する"), ("dishwasher", "ディッシュワシャ", "食器洗い機"), ("wash the dishes", "ウォッシュ", "皿を洗う"),
        ("either", "イーザ", "（否定文で）～もまた"), ("carefully", "ケアフリ", "ていねいに")]),
 [
 G(1, "Don't ＋ be ＋ 形容詞",
   "Don't (　) late for school." + CH("① is", "② are", "③ been", "④ be"),
   "Don't（〜するな）のあとに入る be動詞の形。",
   chunks([("Don't", "〜するな", 1), ("be", "原形", 4), ("late for school", "学校に遅れる", 2)]) + "<div class='small'>Don't のあとは<b>いつも原形</b>。be動詞の原形は be。</div>",
   "④　be",
   [("①", "is", "×", "形が合わない", "原形ではない"),
    ("②", "are", "×", "形が合わない", "原形ではない"),
    ("③", "been", "×", "形が合わない", "過去分詞"),
    ("④", "be　（遅れる）な", "○", "○", "Don't be late. ＝ 遅れないで")],
   "late は形容詞なので be が必要。Don't late とは言わない。"),
 G(2, "for ＋ 期間 → 現在完了",
   "Minori (　) at this restaurant for eight months." + CH("① is working", "② work", "③ has worked", "④ works"),
   "for eight months（8か月間<b>ずっと</b>）に合う形。",
   '<div class="flow"><span class="bx">8か月前</span><span class="ar">━━ ずっと働いている ━━▶</span><span class="bx">今</span></div>'
   + chunks([("has worked", "has ＋ 過去分詞", 4), ("for eight months", "8か月間", 1)]),
   "③　has worked",
   [("①", "is working　今働いている", "×", "形が合わない", "for ＋ 期間と使わない"),
    ("②", "work", "×", "形が合わない", "主語 Minori は3人称単数"),
    ("③", "has worked　ずっと働いている", "○", "○", "for ＋ 期間"),
    ("④", "works　（いつも）働く", "×", "形が合わない", "for eight months と合わない")],
   "「〜の間ずっと」は現在完了。主語が Minori（1人）なので have ではなく <b>has</b>。"),
 G(3, "毎朝の習慣 → 現在形（3単現）",
   "She (　) the news on TV every morning." + CH("① is watching", "② watch", "③ watches", "④ is watch"),
   "every morning（毎朝）＝いつもの習慣。主語は She。",
   chunks([("She", "3人称単数", 1), ("watches", "動詞＋es", 4), ("the news", "", 0), ("every morning", "習慣", 3)]),
   "③　watches",
   [("①", "is watching　（今）見ている", "×", "時がちがう", "every morning は習慣"),
    ("②", "watch", "×", "形が合わない", "She には -es が必要"),
    ("③", "watches　（毎朝）見る", "○", "○", "She ＋ 動詞es"),
    ("④", "is watch", "×", "形が合わない", "be動詞と原形は並べない")],
   "watch の3単現は -s ではなく <b>-es</b>（watches）。"),
 G(4, "人 ＋ who（目的格）",
   "Do you remember the lady (　) we met at the party last month?" + CH("① who", "② which", "③ whose", "④ how"),
   "the lady（人）を、後ろの「私たちが会った」で説明する語。",
   chunks([("the lady", "女の人", 1), ("who", "", 4), ("we met at the party", "私たちがパーティーで会った", 2)]) +
   '<div class="small">the lady ← <b>who we met</b>（私たちが会った）。目的格だが、人なら who も使える（whom も可）。</div>',
   "①　who",
   [("①", "who", "○", "○", "前が人"),
    ("②", "which", "×", "形が合わない", "もの・動物に使う"),
    ("③", "whose", "×", "形が合わない", "後ろに名詞が必要"),
    ("④", "how", "×", "形が合わない", "人を説明できない")],
   "後ろに主語 we がある → 目的格。選択肢に whom がないので who。"),
 G(5, "理由をつなぐ because",
   "Kaito is very happy (　) he passed the exam." + CH("① however", "② so", "③ because", "④ why"),
   "「とてもうれしい」と「試験に合格した」の関係。",
   flow("カイトはとてもうれしい", "<b>なぜなら</b>", "試験に合格した") + '<div class="small">後ろが<b>理由</b> → because</div>',
   "③　because",
   [("①", "however　しかし", "×", "意味が合わない", "反対の内容ではない"),
    ("②", "so　だから", "×", "意味が合わない", "順番が逆（合格した、だからうれしい）"),
    ("③", "because　なぜなら", "○", "○", "後ろが理由"),
    ("④", "why　なぜ", "×", "形が合わない", "疑問詞")],
   "so は「理由, so 結果」の順。ここは「結果 because 理由」。"),
 G(6, "don't have to「〜しなくてよい」",
   "I bought a new dishwasher last week. You (　) wash the dishes." + CH("① don't have to", "② are going to", "③ are able to", "④ may not"),
   "食器洗い機を買った → 皿を洗うことは？",
   flow("食器洗い機を買った", "機械が洗ってくれる", "あなたは洗わ<b>なくてよい</b>"),
   "①　don't have to",
   [("①", "don't have to　洗わなくてよい", "○", "○", "食器洗い機があるから"),
    ("②", "are going to　洗うつもりだ", "×", "意味が合わない", ""),
    ("③", "are able to　洗うことができる", "×", "意味が合わない", "機械を買った話と合わない"),
    ("④", "may not　洗ってはいけない", "×", "意味が合わない", "禁止する理由がない")],
   "don't have to は「〜してはいけない」ではなく「<b>〜しなくてよい</b>」。"),
 G(7, "答えが By bike. → How",
   "“(　) did you get there?” “By bike.”" + CH("① When", "② How", "③ Where", "④ What"),
   "答えが By bike.（自転車で）になる疑問詞。",
   link(7, [("By bike.", "自転車で（方法）", "How", "どうやって", "→", "答え", "疑問詞")]),
   "②　How",
   [("①", "When　いつ", "×", "意味が合わない", "答えは時ではない"),
    ("②", "How　どうやって", "○", "○", "手段・方法をたずねる"),
    ("③", "Where　どこで", "×", "意味が合わない", "答えは場所ではない"),
    ("④", "What　何", "×", "意味が合わない", "")],
   "疑問詞の問題は<b>答えの文</b>から考える。"),
 G(8, "hope to ＋ 動詞の原形",
   "I hope (　) you again in April." + CH("① to see", "② seeing", "③ for see", "④ saw"),
   "hope（望む）のあとの形。",
   chunks([("I hope", "〜したいと思う", 1), ("to see", "to ＋ 原形", 4), ("you again", "またあなたに", 0)]),
   "①　to see",
   [("①", "to see", "○", "○", "hope to ＋ 原形"),
    ("②", "seeing", "×", "形が合わない", "hope 〜ing とは言わない"),
    ("③", "for see", "×", "形が合わない", "for のあとに動詞の原形は来ない"),
    ("④", "saw", "×", "形が合わない", "過去形")],
   "want・hope・decide のあとは <b>to ＋ 原形</b>。"),
 G(9, "否定文の「〜も」は either",
   "If you don't go, I will not go, (　)." + CH("① neither", "② either", "③ too", "④ also"),
   "「あなたが行かないなら、私も行かない」の「〜も」。",
   tbl(["文", "「〜も」"], [["ふつうの文（行く）", "too"], ["<b>否定文（行かない）</b>", "{{either}}"]]),
   "②　either",
   [("①", "neither", "×", "形が合わない", "not と一緒に使わない"),
    ("②", "either", "○", "○", "否定文の「〜も」"),
    ("③", "too", "×", "形が合わない", "ふつうの文で使う"),
    ("④", "also", "×", "形が合わない", "文の最後に置かない")],
   "will not go と<b>否定</b>なので too ではなく either。"),
 G(10, "As soon as 〜「〜するとすぐに」",
   "(　) I got home, I washed my hands carefully." + CH("① As long as", "② As much as", "③ As soon as", "④ As far as"),
   "「家に帰ると<b>すぐに</b>、手をていねいに洗った」。",
   flow("家に帰った", "<b>すぐに</b>", "手を洗った"),
   "③　As soon as",
   [("①", "As long as　〜するかぎり", "×", "意味が合わない", ""),
    ("②", "As much as　〜と同じくらい多く", "×", "意味が合わない", ""),
    ("③", "As soon as　〜するとすぐに", "○", "○", ""),
    ("④", "As far as　〜する範囲では", "×", "意味が合わない", "")],
   "as 〜 as の熟語は意味をセットで覚える。soon ＝「すぐに」。"),
 ])

CSEL = ("<div style='margin-top:1mm' class='small'>① What do you recommend?　② Here you go.　③ You look sad.　④ I'm glad to hear that.<br>"
        "⑤ That's too bad.　⑥ It is so dangerous to go there.　⑦ It's very different from Tokyo.　⑧ I love learning about Japanese traditions.</div>")
C_PASS = passage("本文（おみやげ店での会話）",
 sl("Hello! / Welcome to our shop.", "こんにちは！ / 私たちの店へようこそ。", spk="Clerk") +
 sl("Hi! Thank you. / This place is beautiful. / Is that a Buddha statue?", "こんにちは！ありがとう。 / ここはきれいですね。 / あれは仏像ですか？", spk="Tourist") +
 sl("Yes, it is. / It's a small version / of the Great Buddha of Kamakura.", "はい、そうです。 / 小さく作ったものです / 鎌倉の大仏を。", spk="Clerk") +
 sl("I saw the real one / this morning. / [[13:It was amazing!]]", "本物を見ました / 今朝。 / すばらしかった！", spk="Tourist") +
 sl("( 13 ) / The Great Buddha / is over 750 years old.", "（13） / 大仏は / 750年以上前のものです。", spk="Clerk") +
 sl("Wow! That's very old. / Is it the symbol of Kamakura?", "わあ！とても古いですね。 / 鎌倉のシンボルですか？", spk="Tourist") +
 sl("Yes, / many people come to Kamakura / to see it. / It's a part of Japanese culture and history.", "はい、 / 多くの人が鎌倉に来ます / それを見に。 / 日本の文化と歴史の一部です。", spk="Clerk") +
 sl("I see. / [[14:I want to buy something]] / [[14:to remember my trip.]] / ( 14 )", "なるほど。 / 何か買いたいです / 旅の思い出に。 / （14）", spk="Tourist") +
 sl("[[14:How about this hand-made fan?]] / It has a picture of the Great Buddha.", "この手作りのうちわはどうですか？ / 大仏の絵がついています。", spk="Clerk") +
 sl("That's lovely! / Do people in Japan still use fans like this?", "すてき！ / 日本の人は今もこういううちわを使いますか？", spk="Tourist") +
 sl("Yes, especially in summer. / They are also used / [[15:in traditional dance.]]", "はい、特に夏に。 / 使われもします / 伝統的なおどりで。", spk="Clerk") +
 sl("That's interesting. / ( 15 )", "おもしろいですね。 / （15）", spk="Tourist") +
 sl("[[15:Thank you.]] / [[16:Kamakura has many temples and old streets.]] / You can feel the old Japan here.", "ありがとうございます。 / 鎌倉にはお寺や古い通りがたくさんあります。 / ここでは昔の日本が感じられます。", spk="Clerk") +
 sl("I agree. / ( 16 ) / [[16:It's more quiet and peaceful.]]", "そうですね。 / （16） / もっと静かでおだやかです。", spk="Tourist") +
 sl("Yes, / many people come here / to relax.", "はい、 / 多くの人がここへ来ます / のんびりするために。", spk="Clerk") +
 sl("I'll take this fan, please.", "このうちわをください。", spk="Tourist") +
 sl("Great choice! / [[17:That will be 1,200 yen.]]", "いい選択です！ / 1,200円になります。", spk="Clerk") +
 sl("( 17 ) / Thank you for the information.", "（17） / いろいろ教えてくれてありがとう。", spk="Tourist") +
 sl("You're welcome. / Enjoy the rest of your trip!", "どういたしまして。 / 残りの旅を楽しんでください！", spk="Clerk"),
 how="（　）の<b>前</b>と<b>次の人の返事</b>を読む。色は答えの根拠。各選択肢は1回しか使えない。")

def CQ(n, ttl, around, ask, rows_link, a, oxrows, bub_, miss_=None):
    oxrows = [(r[0], r[1], r[2], ("会話" if r[3] == "○" else r[3]), r[4]) for r in oxrows]
    b = prob(around + CSEL) + askline(ask) + link(n, rows_link, cap="（　）の前後 と 選択肢 をつなぐ") + bub(bub_) + ans(a) + ox(oxrows)
    if miss_:
        b += miss(miss_)
    return card(n, ttl, b)

C = Dai("C", "会話文（適文選択：おみやげ店）",
 asklist([(13, "「すばらしかった！」に店員が答える", "前の旅行者の言葉"),
          (14, "「旅の思い出に何か買いたい」のあと", "次の店員「このうちわはどう？」"),
          (15, "「おもしろいですね」のあと", "次の店員「ありがとう」"),
          (16, "「そうですね」のあと", "後ろの more quiet（もっと静か）"),
          (17, "「1,200円です」のあと", "お金をわたすときの言葉")]) +
 words([("Buddha statue", "ブッダ スタチュー", "仏像"), ("version", "ヴァージョン", "～版・型"), ("the Great Buddha", "グレイト ブッダ", "大仏"),
        ("amazing", "アメイズィング", "すばらしい"), ("symbol", "スィンボル", "シンボル・象徴"), ("culture", "カルチャ", "文化"),
        ("hand-made", "ハンドメイド", "手作りの"), ("fan", "ファン", "うちわ・せんす"), ("traditional", "トラディショナル", "伝統的な"),
        ("peaceful", "ピースフル", "おだやかな"), ("recommend", "レコメンド", "すすめる"), ("information", "インフォメイション", "情報")]) + C_PASS,
 [
 CQ(13, "「すばらしかった！」への返事",
    "Tourist：I saw the real one this morning. It was amazing!<br>Clerk：( 13 ) The Great Buddha is over 750 years old.",
    "旅行者の「（本物の大仏は）すばらしかった！」に、店員が答える言葉。",
    [("It was amazing!", "すばらしかった！（前の言葉）", "I'm glad to hear that.", "それを聞いてうれしいです", "→", "前の言葉", "選択肢")],
    "④　I'm glad to hear that.",
    [("③", "悲しそうですね", "×", "話に合わない", "相手は楽しそう"),
     ("④", "それを聞いてうれしいです", "○", "○", "良い話への返事"),
     ("⑤", "それは残念ですね", "×", "逆", "悪い話への返事"),
     ("⑥", "そこへ行くのはとても危険", "×", "話に合わない", "")],
    "<b>良い話</b>には I'm glad to hear that.、<b>悪い話</b>には That's too bad.。"),
 CQ(14, "おすすめをたずねる",
    "Tourist：I see. I want to buy something to remember my trip. ( 14 )<br>Clerk：How about this hand-made fan?",
    "「旅の思い出に何か買いたい」のあと、旅行者が言った言葉。",
    [("( 14 )", "旅行者の言葉", "How about this hand-made fan?", "この手作りのうちわはどう？（次の返事）", "→", "（　）", "次の返事")],
    "①　What do you recommend?",
    [("①", "何がおすすめですか", "○", "○", "次に店員がすすめている"),
     ("②", "はい、どうぞ（わたすとき）", "×", "時がちがう", "まだ買う物が決まっていない"),
     ("⑧", "日本の伝統を学ぶのが大好き", "×", "話に合わない", "")],
    "次の店員の How about 〜?（〜はどうですか）は<b>すすめる</b>言い方 → 前は「何がおすすめ？」。"),
 CQ(15, "「おもしろい」に続ける気持ち",
    "Clerk：… They are also used in traditional dance.<br>Tourist：That's interesting. ( 15 )<br>Clerk：Thank you. Kamakura has many temples …",
    "伝統的なおどりの話を聞いて、旅行者が続けた言葉。",
    [("traditional dance", "伝統的なおどり（前の話）", "I love learning about Japanese traditions.", "日本の伝統を学ぶのが大好き", "→", "前の話", "選択肢")],
    "⑧　I love learning about Japanese traditions.",
    [("⑦", "東京とはずいぶんちがう", "×", "時がちがう", "16に入る（後ろの more quiet と組む）"),
     ("⑧", "日本の伝統を学ぶのが大好き", "○", "○", "traditional → traditions"),
     ("④", "それを聞いてうれしい", "×", "時がちがう", "13で使う")],
    "前の traditional（伝統的な）と、選択肢の traditions（伝統）が同じ仲間の言葉。店員の Thank you. にもつながる。"),
 CQ(16, "「もっと静か」の前に入る比べる文",
    "Clerk：Kamakura has many temples and old streets. You can feel the old Japan here.<br>Tourist：I agree. ( 16 ) It's more quiet and peaceful.",
    "「そうですね」と「もっと静かでおだやか」の間に入る言葉。",
    [("( 16 )", "", "It's more quiet and peaceful.", "もっと静かでおだやか（何と比べて？）", "→", "（　）", "すぐ後ろ")],
    "⑦　It's very different from Tokyo.",
    [("⑥", "そこへ行くのはとても危険", "×", "話に合わない", ""),
     ("⑦", "東京とはずいぶんちがう", "○", "○", "東京と比べて → more quiet"),
     ("⑧", "日本の伝統を学ぶのが大好き", "×", "時がちがう", "15で使う")],
    "後ろの <b>more</b>（もっと〜）は「何かと比べて」の言葉 → 東京と比べている⑦。"),
 CQ(17, "お金をわたすときの言葉",
    "Clerk：Great choice! That will be 1,200 yen.<br>Tourist：( 17 ) Thank you for the information.",
    "「1,200円になります」と言われた旅行者の言葉。",
    [("That will be 1,200 yen.", "1,200円になります", "Here you go.", "はい、どうぞ（お金をわたす）", "→", "前の言葉", "選択肢")],
    "②　Here you go.",
    [("①", "何がおすすめですか", "×", "時がちがう", "もう買う物は決まった"),
     ("②", "はい、どうぞ", "○", "○", "物やお金をわたすときの言葉"),
     ("⑤", "それは残念ですね", "×", "話に合わない", "")],
    "Here you go. ＝ Here you are.「はい、どうぞ」。お金を<b>わたす</b>場面。"),
 ])

def DQ(n, jp, en, opts, cells, a, how_list, miss_):
    b = (prob(f"{jp}<br>{en}<br>{opts}") + askline("日本文に合う英文を作り、（　）の中で<b>4番目</b>に来る語（句）の番号。") +
         steps(how_list, cap="並べ方") + order_fig(cells) + ans(a))
    if miss_:
        b += miss(miss_)
    return card(n, jp, b)

D = Dai("D", "並べかえ（4番目の語）",
 asklist([(1, "（私たちに）手伝ってほしい？", "want ＋ 人 ＋ to ＋ 原形"),
          (2, "弟が使っている自転車", "名詞 ← 過去分詞 ＋ by"),
          (3, "何か温かい飲み物", "something ＋ 形容詞 ＋ to ＋ 原形"),
          (4, "マイクほど速く走れない", "not as 〜 as …"),
          (5, "学校への行き方を教えて", "Could you tell ＋ 人 ＋ もの")]) +
 '<div class="lead"><b>並べかえの手順</b>（毎回この順）　①骨組み（主語＋動詞）を先に作る → ②「だれに・何を」→ ③説明のかたまり → ④<b>全部ならべてから</b>番号を数える。文頭に来る語も小文字になっている。</div>',
 [
 DQ(1, "（私たちに）今日手伝ってほしいですか？", "Do you (　)?", "① help　② want　③ today　④ us　⑤ to　⑥ you",
    [("② want", "ほしい", 1), ("④ us", "私たちに", 2), ("⑤ to", "", 3), ("{{① help}}", "手伝って", 4), ("⑥ you", "あなたを", 2), ("③ today", "今日", 0)],
    "①　help", ["「（人）に〜してほしい」→ <b>want ＋ 人 ＋ to ＋ 原形</b>。", "Do you want us to help you today?"],
    "「私たちに」を you の前に置かない。want のすぐあとが「してほしい相手（us）」。"),
 DQ(2, "これが私の弟が使っている自転車です。", "This (　).", "① brother　② used　③ the bike　④ is　⑤ by　⑥ my",
    [("④ is", "〜です", 1), ("③ the bike", "自転車", 1), ("② used", "使われている", 2), ("{{⑤ by}}", "〜によって", 4), ("⑥ my", "私の", 3), ("① brother", "弟", 3)],
    "⑤　by", ["骨組み：This is the bike.（これは自転車です）", "「弟が使っている」→「弟<b>によって使われている</b>」→ used by my brother を bike の後ろに。"],
    "used を bike の前に置かない。2語以上の説明は名詞の<b>後ろ</b>。"),
 DQ(3, "何か温かい飲み物を私にいただけませんか。", "Please (　).", "① hot　② me　③ drink　④ something　⑤ to　⑥ give",
    [("⑥ give", "ください", 1), ("② me", "私に", 2), ("④ something", "何か", 3), ("{{① hot}}", "温かい", 4), ("⑤ to", "", 3), ("③ drink", "飲む（ための）", 3)],
    "①　hot", ["骨組み：Please give me something.（私に何かください）", "<b>something ＋ 形容詞 ＋ to ＋ 原形</b> → something hot to drink。"],
    "hot something にしない。something・anything は形容詞を<b>後ろ</b>につける。"),
 DQ(4, "ジョンはマイクほど速く走れません。", "(　).", "① can't　② Mike　③ as　④ John　⑤ run　⑥ as fast",
    [("④ John", "ジョンは", 1), ("① can't", "できない", 2), ("⑤ run", "走る", 2), ("{{⑥ as fast}}", "同じくらい速く", 4), ("③ as", "〜ほど", 3), ("② Mike", "マイク", 3)],
    "⑥　as fast", ["<b>not as 〜 as …</b> ＝「…ほど〜ない」。", "John can't run as fast as Mike."],
    "⑥ as fast と ③ as の順に注意。「as fast」が先、「as Mike」があと。"),
 DQ(5, "学校への行き方を教えてくれませんか？", "(　) school?", "① tell　② could　③ the way　④ you　⑤ me　⑥ to",
    [("② could", "〜してくれませんか", 1), ("④ you", "あなたは", 1), ("① tell", "教える", 2), ("{{⑤ me}}", "私に", 4), ("③ the way", "道を", 3), ("⑥ to", "〜への", 3)],
    "⑤　me", ["ていねいなお願い → <b>Could you 〜?</b>", "tell ＋ 人 ＋ もの → tell me the way to school。"],
    "tell のすぐあとは「人（me）」、その次が「もの（the way）」。"),
 ])
