# -*- coding: utf-8 -*-
# 2025年度 正智深谷 単願・第1回 英語　大問A〜D
from sg import *

A = Dai("A", "発音（下線部の発音が同じもの）",
 asklist([(1, "Chris<u>t</u>mas の t と同じ音", "読まない文字（黙字）"),
          (2, "sw<u>ea</u>t の ea と同じ音", "「エ」か「イー」か")]) +
 '<div class="lead"><b>発音問題のコツ</b>　1語ずつ小さく声に出す。<b>書いてあるのに読まない文字（黙字）</b>にも注意。' +
 tbl(["つづり", "音", "例"],
     [["t", "{{読まない}}", "Chris<u>t</u>mas（クリスマス）・lis<u>t</u>en（リスン）・of<u>t</u>en"], ["t", "ト", "ac<u>t</u>or・cus<u>t</u>om"],
      ["ea", "{{エ}}", "sw<u>ea</u>t・ah<u>ea</u>d・br<u>ea</u>d・h<u>ea</u>d"], ["ea", "イー", "b<u>ea</u>ch・m<u>ea</u>l・p<u>ea</u>ce・t<u>ea</u>"]]) + '</div>',
 [
 G(1, "Christmas の t（読まない）",
   "次の単語の下線部と発音が同じものを選びなさい。<br>Chris<u>t</u>mas　" + CH("① ac<u>t</u>or", "② ano<u>th</u>er", "③ cus<u>t</u>om", "④ lis<u>t</u>en"),
   "Chris<u>t</u>mas（クリスマス）の t は<b>読まない</b>。同じように読まない文字。", chunks([("Chris<u>t</u>mas", "クリスマス → t は読まない", 1)]),
   "④　lis<u>t</u>en",
   [("①", "ac<u>t</u>or　アク<b>ト</b>ァ", "×", "音がちがう", "t を読む"),
    ("②", "ano<u>th</u>er　アナ<b>ザ</b>ァ", "×", "音がちがう", "th の音"),
    ("③", "cus<u>t</u>om　カス<b>タ</b>ム", "×", "音がちがう", "t を読む"),
    ("④", "lis<u>t</u>en　リスン", "○", "同じ音", "t を読まない")],
   "「リステン」と読まない。listen は<b>リスン</b>。", head=("", "読み方", "", "音")),
 G(2, "sweat の ea と同じ音",
   "次の単語の下線部と発音が同じものを選びなさい。<br>sw<u>ea</u>t　" + CH("① ah<u>ea</u>d", "② b<u>ea</u>ch", "③ m<u>ea</u>l", "④ p<u>ea</u>ce"),
   "sw<u>ea</u>t（スウェット＝あせ）の ea ＝「エ」と同じ音の語。", chunks([("sw<u>ea</u>t", "スウェット → エ", 1)]),
   "①　ah<u>ea</u>d",
   [("①", "ah<u>ea</u>d　ア<b>ヘ</b>ッド", "○", "同じ音", "エ"),
    ("②", "b<u>ea</u>ch　<b>ビー</b>チ", "×", "音がちがう", "イー"),
    ("③", "m<u>ea</u>l　<b>ミー</b>ル", "×", "音がちがう", "イー"),
    ("④", "p<u>ea</u>ce　<b>ピー</b>ス", "×", "音がちがう", "イー")],
   "sweat を「スウィート」と読まない（sweet とはちがう語）。", head=("", "読み方", "", "音")),
 ])

B = Dai("B", "適語（句）選択",
 asklist([(1, "It was too (　), so I turned on the light.", "明かりをつけた理由"),
          (2, "the opening (　) of the Olympic Games", "「開会〜」"),
          (3, "(　) this book from the library", "図書館から本を"),
          (4, "he works (　) midnight", "「真夜中まで」"),
          (5, "speak (　) French and Chinese", "A and B"),
          (6, "interested (　) skateboarding", "be interested ＿"),
          (7, "absent (　) school", "be absent ＿"),
          (8, "I stopped (　) my video game", "stop のあとの形"),
          (9, "someone (　) Jake", "「ジェイクと呼ばれる」"),
          (10, "a hotel (　) was built …", "前がもの・後ろが動詞")]) +
 words([("turn on ～", "ターン オン", "～をつける"), ("be impressed", "インプレスト", "感動する"), ("ceremony", "セレモウニ", "式"),
        ("borrow", "バロウ", "借りる"), ("midnight", "ミッドナイト", "真夜中"), ("these days", "ズィーズ デイズ", "最近"),
        ("be absent from ～", "アブセント", "～を休む"), ("more than ～", "モア ザン", "～より多く")]),
 [
 G(1, "明かりをつけた理由",
   "It was too (　), so I turned on the light." + CH("① dark", "② long", "③ straight", "④ sunny"),
   "「あまりに（　）だったので、明かりをつけた」の（　）。",
   flow("あまりに<b>暗かった</b>", "だから（so）", "明かりをつけた"), "①　dark",
   [("①", "dark　暗い", "○", "○", "暗い → 明かりをつける"),
    ("②", "long　長い", "×", "意味が合わない", ""),
    ("③", "straight　まっすぐな", "×", "意味が合わない", ""),
    ("④", "sunny　晴れた", "×", "意味が合わない", "明るいなら明かりはいらない")],
   bub_="so（だから）の前が<b>理由</b>、後ろが<b>結果</b>。"),
 G(2, "opening ceremony ＝ 開会式",
   "I was impressed by the opening (　) of the Olympic Games in Paris." + CH("① accident", "② ceremony", "③ college", "④ volunteer"),
   "「パリオリンピックの開会（　）に感動した」の（　）。",
   chunks([("opening", "開会の", 1), ("ceremony", "式", 4)]) + '<div class="small">opening ceremony ＝ 開会式、closing ceremony ＝ 閉会式</div>', "②　ceremony",
   [("①", "accident　事故", "×", "意味が合わない", ""),
    ("②", "ceremony　式", "○", "○", "開会式"),
    ("③", "college　大学", "×", "意味が合わない", ""),
    ("④", "volunteer　ボランティア", "×", "意味が合わない", "")]),
 G(3, "borrow「借りる」",
   "I would like to (　) this book from the library." + CH("① borrow", "② invite", "③ spend", "④ win"),
   "「図書館から本を（　）したい」の（　）。",
   chunks([("borrow", "借りる", 4), ("this book", "この本を", 1), ("from the library", "図書館から", 2)]), "①　borrow",
   [("①", "borrow　借りる", "○", "○", "borrow A from B ＝ B から A を借りる"),
    ("②", "invite　招待する", "×", "意味が合わない", ""),
    ("③", "spend　（時間・お金を）使う", "×", "意味が合わない", ""),
    ("④", "win　勝つ", "×", "意味が合わない", "")],
   "borrow（借りる）と lend（貸す）を区別する。"),
 G(4, "until「〜まで（ずっと）」",
   "I hear he works (　) midnight these days." + CH("① among", "② by", "③ during", "④ until"),
   "「最近、彼は真夜中（　）働いている」の（　）。",
   '<div class="flow"><span class="bx">働き始め</span><span class="ar">━━ ずっと働く ━━▶</span><span class="bx">真夜中</span></div>' +
   tbl(["語", "意味"], [["{{until}} 〜", "〜まで<b>ずっと</b>（続く）"], ["by 〜", "〜までに（しめ切り）"]]), "④　until",
   [("①", "among　〜の間で（3つ以上）", "×", "意味が合わない", ""),
    ("②", "by　〜までに", "×", "意味が合わない", "「ずっと」ではなく「しめ切り」"),
    ("③", "during　〜の間に", "×", "形が合わない", "during のあとは期間（during the summer）"),
    ("④", "until　〜までずっと", "○", "○", "働き続ける")],
   "by と until はどちらも「〜まで」と訳すが、<b>続く</b>なら until、<b>しめ切り</b>なら by。"),
 G(5, "both A and B",
   "Sally can speak (　) French and Chinese." + CH("① both", "② either", "③ neither", "④ so"),
   "後ろが「フランス語 <b>and</b> 中国語」。",
   tbl(["形", "意味"], [["{{both}} A <b>and</b> B", "A も B も両方"], ["either A <b>or</b> B", "A か B のどちらか"], ["neither A <b>nor</b> B", "A も B も〜ない"]]), "①　both",
   [("①", "both", "○", "○", "both A and B"),
    ("②", "either", "×", "形が合わない", "either A or B"),
    ("③", "neither", "×", "形が合わない", "neither A nor B"),
    ("④", "so", "×", "形が合わない", "")],
   "and・or・nor のどれと組むかで決める。"),
 G(6, "be interested in 〜",
   "Jodie is interested (　) skateboarding now." + CH("① at", "② in", "③ on", "④ to"),
   "be interested ＿ 〜（〜に興味がある）の ＿。", chunks([("is interested", "興味がある", 1), ("in", "", 4), ("skateboarding", "スケートボードに", 2)]), "②　in",
   [("①", "at", "×", "形が合わない", "be good at 〜（得意）"),
    ("②", "in", "○", "○", "be interested in 〜"),
    ("③", "on", "×", "形が合わない", ""),
    ("④", "to", "×", "形が合わない", "")]),
 G(7, "be absent from 〜",
   "He was absent (　) school yesterday." + CH("① for", "② from", "③ of", "④ with"),
   "be absent ＿ 〜（〜を休む）の ＿。", chunks([("was absent", "休んだ", 1), ("from", "", 4), ("school", "学校を", 2)]), "②　from",
   [("①", "for", "×", "形が合わない", ""),
    ("②", "from", "○", "○", "be absent from 〜"),
    ("③", "of", "×", "形が合わない", ""),
    ("④", "with", "×", "形が合わない", "")],
   "学校から離れている → from とイメージする。"),
 G(8, "stop 〜ing「〜するのをやめる」",
   "I stopped (　) my video game to study." + CH("① play", "② played", "③ playing", "④ to play"),
   "「勉強するためにゲームを（　）のをやめた」の（　）。",
   chunks([("stopped", "やめた", 1), ("playing", "すること", 4), ("my video game", "ゲームを", 0), ("to study", "勉強するために", 2)]) +
   tbl(["形", "意味"], [["stop {{〜ing}}", "〜するのをやめる"], ["stop to 〜", "〜するために立ち止まる"]]), "③　playing",
   [("①", "play", "×", "形が合わない", ""),
    ("②", "played", "×", "形が合わない", ""),
    ("③", "playing", "○", "○", "ゲームをするのをやめた"),
    ("④", "to play", "×", "意味が合わない", "「ゲームをするために立ち止まった」になる")],
   "stop to 〜 は「〜するために止まる」。意味が逆になる。"),
 G(9, "名詞 ＋ 過去分詞「〜される」",
   "Is there someone (　) Jake in this office?" + CH("① call", "② calls", "③ called", "④ to call"),
   "「この事務所にジェイクと（　）人はいますか」の（　）。",
   chunks([("someone", "だれか", 1), ("called", "呼ばれている", 4), ("Jake", "ジェイクと", 2)]) + '<div class="small">someone ← <b>called Jake</b>（ジェイクと呼ばれている）</div>', "③　called",
   [("①", "call", "×", "形が合わない", ""),
    ("②", "calls", "×", "形が合わない", "is と動詞が2つになる"),
    ("③", "called　呼ばれている", "○", "○", "人は「呼ばれる」側"),
    ("④", "to call　呼ぶための", "×", "意味が合わない", "")],
   "人は名前を「呼ばれる」側 → 過去分詞 called。"),
 G(10, "もの ＋ that（主格）",
   "We stayed at a hotel (　) was built more than 200 years ago." + CH("① when", "② who", "③ whose", "④ that"),
   "a hotel（もの）を後ろから説明する語。すぐ後ろは動詞 was。",
   chunks([("a hotel", "ホテル（もの）", 1), ("that", "", 4), ("was built …", "200年以上前に建てられた", 2)]), "④　that",
   [("①", "when", "×", "形が合わない", "時を説明する"),
    ("②", "who", "×", "形が合わない", "人に使う"),
    ("③", "whose", "×", "形が合わない", "後ろに名詞が必要"),
    ("④", "that", "○", "○", "もの ＋ that ＋ 動詞（which も可）")],
   "「200年以上前」につられて when を選ばない。前の名詞が<b>もの</b>なら which / that。"),
 ])

CSEL = ("<div style='margin-top:1mm' class='small'>① I am good at getting up early.　② Never forget with a pen and black shoes.　③ Glad to meet you.　④ Is there any problem?<br>"
        "⑤ Is that okay?　⑥ I learned a lot.　⑦ What can I do?　⑧ Why do you want to work here?</div>")
C_PASS = passage("本文（カフェのアルバイト面接）",
 sl("Hello, I'm Hana Fukaya. / I have an appointment / of a job interview / with Mr. Ward.", "こんにちは、深谷ハナです。 / 約束があります / 仕事の面接の / ウォードさんと。", spk="A") +
 sl("Hi, I am Rob Ward, / a manager at this café. / [[13:Thanks for coming today.]]", "こんにちは、ロブ・ウォードです、 / この店の店長です。 / 今日は来てくれてありがとう。", spk="B") +
 sl("[[13:Thank you very much]] / [[13:for making time for me.]] / ( 13 )", "本当にありがとうございます / 時間を作ってくださって。 / （13）", spk="A") +
 sl("I have already checked your resume, / but could you introduce your career?", "履歴書はもう見ました、 / でも経歴を紹介してくれますか？", spk="B") +
 sl("Sure, / I have loved making coffee / since I was in junior high school.", "はい、 / コーヒーをいれるのが大好きです / 中学生のときから。", spk="A") +
 sl("I have worked at a café in Japan / for ten years.", "日本のカフェで働いてきました / 10年間。", spk="A") +
 sl("I came to Australia / with a student visa / last month.", "オーストラリアに来ました / 学生ビザで / 先月。", spk="A") +
 sl("I am a SF University student / and learning computer science.", "SF大学の学生で / コンピュータ科学を学んでいます。", spk="A") +
 sl("( 14 )", "（14）", spk="B") +
 sl("[[14:I was impressed with the flat white here.]] / It was very delicious!", "ここのフラットホワイトに感動しました。 / とてもおいしかった！", spk="A") +
 sl("[[14:I would like to share]] / [[14:how great this coffee is]] / with many people.", "伝えたいです / このコーヒーがどんなにすばらしいかを / 多くの人に。", spk="A") +
 sl("At that time, / I saw a poster, / which said “Hiring new staff”, / so I applied.", "そのとき、 / ポスターを見ました、 / 「新しいスタッフ募集」と書いてあった、 / それで応募しました。", spk="A") +
 sl("I see. Thanks. / How many hours can you work?", "なるほど。ありがとう。 / 何時間働けますか？", spk="B") +
 sl("I can work / three or four hours a day / before my school starts.", "働けます / 1日3〜4時間 / 学校が始まる前に。", spk="A") +
 sl("[[15:We need a staff]] / [[15:working from 5 to 8 am.]] / ( 15 )", "スタッフが必要です / 朝5時から8時まで働く。 / （15）", spk="B") +
 sl("[[15:I'd love to.]] / ( 16 ) / Also, / my school starts at 9 am. / It is the best for me.", "ぜひやりたいです。 / （16） / それに、 / 学校は9時に始まります。 / 私にはいちばん合っています。", spk="A") +
 sl("Good. / Let's work together. / When can you start working, Hana?", "いいですね。 / 一緒に働きましょう。 / いつから働けますか、ハナ？", spk="B") +
 sl("I appreciate it. / I can start working / from tomorrow.", "ありがとうございます。 / 働き始められます / 明日から。", spk="A") +
 sl("Okay, see you tomorrow. / ( 17 )", "では、また明日。 / （17）", spk="B") +
 sl("[[17:I got it]], thank you. / See you.", "わかりました、ありがとうございます。 / また明日。", spk="A"),
 how="（　）の<b>前</b>と<b>次の人の返事</b>を読む。色は答えの根拠。")

def CQ(n, ttl, around, ask, rows_link, a, oxrows, bub_, miss_=None):
    oxrows = [(r[0], r[1], r[2], ("会話" if r[3] == "○" else r[3]), r[4]) for r in oxrows]
    b = prob(around + CSEL) + askline(ask) + link(n, rows_link, cap="（　）の前後 と 選択肢 をつなぐ") + bub(bub_) + ans(a) + ox(oxrows)
    if miss_:
        b += miss(miss_)
    return card(n, ttl, b)

C = Dai("C", "会話文（適文選択：アルバイトの面接）",
 asklist([(13, "あいさつのあと、最初に言うこと", "初めて会った人どうし"),
          (14, "経歴を聞いたあとの店長の質問", "次のハナ「ここのコーヒーに感動した」"),
          (15, "「朝5時から8時」のあと", "次のハナ「ぜひ」"),
          (16, "「ぜひ」のあと、もう1つの理由", "Also（それに）"),
          (17, "「また明日」のあとの注意", "次のハナ「わかりました」")]) +
 words([("appointment", "アポイントメント", "（会う）約束"), ("job interview", "ジョブ インタヴュー", "仕事の面接"), ("manager", "マネジャ", "店長"),
        ("resume", "レズメイ", "履歴書"), ("introduce", "イントロデュース", "紹介する"), ("career", "カリア", "経歴"),
        ("be impressed with ～", "インプレスト", "～に感動する"), ("share", "シェア", "伝える・分け合う"), ("hire", "ハイア", "やとう"),
        ("apply", "アプライ", "応募する"), ("appreciate", "アプリーシエイト", "感謝する"), ("get up early", "ゲタップ アーリ", "早起きする")]) + C_PASS,
 [
 CQ(13, "初めて会ったときのあいさつ",
    "B：Hi, I am Rob Ward, a manager at this café. Thanks for coming today.<br>A：Thank you very much for making time for me. ( 13 )",
    "初めて会った店長へのあいさつ。",
    [("I'm Hana … / I am Rob Ward", "おたがいに名前を言った（初対面）", "Glad to meet you.", "お会いできてうれしいです", "→", "前の会話", "選択肢")],
    "③　Glad to meet you.",
    [("③", "お会いできてうれしいです", "○", "○", "初めて会ったときのあいさつ"),
     ("④", "何か問題がありますか", "×", "話に合わない", ""),
     ("⑥", "たくさん学びました", "×", "話に合わない", "")],
    "おたがいに名前を言い合った → 初対面のあいさつ Glad to meet you.（＝ Nice to meet you.）"),
 CQ(14, "店長がたずねた志望理由",
    "A：… I am a SF University student and learning computer science.<br>B：( 14 )<br>A：I was impressed with the flat white here. … I would like to share how great this coffee is with many people.",
    "店長がハナにたずねたこと。",
    [("( 14 )", "店長の質問", "I was impressed with the flat white here … I would like to share …", "ここのコーヒーに感動した・伝えたい（次の返事）", "→", "（　）", "次の返事")],
    "⑧　Why do you want to work here?",
    [("④", "何か問題がありますか", "×", "話に合わない", ""),
     ("⑦", "私に何ができる？", "×", "人がちがう", "店長が言う言葉ではない"),
     ("⑧", "なぜここで働きたいのですか", "○", "○", "次に理由（コーヒーに感動）を答えている")],
    "次のハナの答えが「ここで働きたい<b>理由</b>」→ 質問は Why 〜?"),
 CQ(15, "条件を確かめる",
    "B：We need a staff working from 5 to 8 am. ( 15 )<br>A：I'd love to. …",
    "「朝5時〜8時のスタッフが必要」のあとの店長の言葉。",
    [("( 15 )", "店長の質問", "I'd love to.", "ぜひやりたいです（次の返事）", "→", "（　）", "次の返事")],
    "⑤　Is that okay?",
    [("④", "何か問題がありますか", "×", "話に合わない", "I'd love to. と答えるとおかしい"),
     ("⑤", "それで大丈夫ですか", "○", "○", "→「ぜひ」と答える"),
     ("⑦", "私に何ができる？", "×", "話に合わない", "")],
    "I'd love to.（ぜひ）は「〜でいい？」「〜しない？」への返事。"),
 CQ(16, "朝早いのが平気な理由",
    "A：I'd love to. ( 16 ) Also, my school starts at 9 am. It is the best for me.",
    "「ぜひ」のあと、ハナが言った言葉（Also の前）。",
    [("from 5 to 8 am", "朝5時から（前の話）", "I am good at getting up early.", "早起きが得意です", "→", "前の話", "選択肢")],
    "①　I am good at getting up early.",
    [("①", "早起きが得意です", "○", "○", "朝5時からでも大丈夫な理由"),
     ("②", "ペンと黒い靴を忘れないで", "×", "人がちがう", "店長が言う注意"),
     ("⑥", "たくさん学びました", "×", "話に合わない", "")],
    "Also（それに）の前後は<b>同じ向き</b>の理由。「早起きが得意」＋「学校は9時から」→ 朝の仕事にぴったり。"),
 CQ(17, "初日の持ち物の注意",
    "B：Okay, see you tomorrow. ( 17 )<br>A：I got it, thank you. See you.",
    "「また明日」のあとの店長の言葉。",
    [("( 17 )", "店長の言葉", "I got it, thank you.", "わかりました（次の返事）", "→", "（　）", "次の返事")],
    "②　Never forget with a pen and black shoes.",
    [("②", "ペンと黒い靴を忘れないで", "○", "○", "注意 → 「わかりました」"),
     ("⑥", "たくさん学びました", "×", "話に合わない", ""),
     ("⑦", "私に何ができる？", "×", "話に合わない", "")],
    "I got it.（わかりました）は<b>注意や指示</b>への返事。"),
 ])

def DQ(n, jp, en, opts, cells, a, how_list, miss_):
    b = (prob(f"{jp}<br>{en}<br>{opts}") + askline("日本文に合う英文を作り、（　）の中で<b>4番目</b>に来る語（句）の番号。") +
         steps(how_list, cap="並べ方") + order_fig(cells) + ans(a))
    if miss_:
        b += miss(miss_)
    return card(n, jp, b)

D = Dai("D", "並べかえ（4番目の語）",
 asklist([(1, "富士山は日本のどの山よりも高い", "比較級 ＋ than any other ＋ 単数"),
          (2, "ワインはブドウから作られる", "be made from 〜"),
          (3, "私がヨーロッパ旅行で撮った写真", "名詞 ← 主語 ＋ 動詞"),
          (4, "食べる前に手を洗うこと", "〜ing が主語"),
          (5, "塩をとってもらえますか", "Could you ＋ 動詞 ＋ 人 ＋ もの")]) +
 '<div class="lead"><b>並べかえの手順</b>（毎回この順）　①骨組み（主語＋動詞）を先に作る → ②「だれに・何を」→ ③説明のかたまり → ④<b>全部ならべてから</b>番号を数える。文頭に来る語も小文字になっている。</div>',
 [
 DQ(1, "富士山は日本のどの山よりも高いです。", "Mt. Fuji is (　) in Japan.", "① any　② higher　③ mountain　④ other　⑤ than",
    [("② higher", "より高い", 1), ("⑤ than", "〜よりも", 2), ("① any", "どの", 3), ("{{④ other}}", "ほかの", 4), ("③ mountain", "山", 3)],
    "④　other", ["「どの〜よりも高い」→ <b>比較級 ＋ than any other ＋ 単数名詞</b>。", "Mt. Fuji is higher than any other mountain in Japan."],
    "mountain は単数のまま。any other の順番（other any にしない）。"),
 DQ(2, "ワインはブドウから作られます。", "(　).", "① from　② grapes　③ made　④ is　⑤ wine",
    [("⑤ wine", "ワインは", 1), ("④ is", "", 2), ("③ made", "作られる", 2), ("{{① from}}", "〜から", 4), ("② grapes", "ブドウ", 3)],
    "①　from", ["「作られる」→ 受け身 <b>is made</b>。", "材料が見た目でわからないとき → <b>be made from 〜</b>。"],
    "be made of 〜 は材料が見てわかるとき（木の机など）。ブドウ → ワインは形が変わるので from。"),
 DQ(3, "私がヨーロッパ旅行で撮ったこれらの写真は美しいです。", "(　) were beautiful.", "① I　② these photos　③ took　④ during the trip　⑤ to Europe",
    [("② these photos", "これらの写真", 1), ("① I", "私が", 2), ("③ took", "撮った", 2), ("{{④ during the trip}}", "旅行中に", 4), ("⑤ to Europe", "ヨーロッパへの", 3)],
    "④　during the trip", ["主語：「これらの写真」＋「私が撮った」→ these photos ← <b>I took</b>（that の省略）。", "そのあとに「ヨーロッパ旅行中に」→ during the trip to Europe。"],
    "主語は「写真」。I から始めない（文の動詞は were）。"),
 DQ(4, "食べる前に手を洗うことはとても重要です。", "Washing (　) very important.", "① your　② before　③ eating　④ hands　⑤ is",
    [("① your", "あなたの", 1), ("④ hands", "手を", 1), ("② before", "〜の前に", 2), ("{{③ eating}}", "食べる", 4), ("⑤ is", "〜です", 3)],
    "③　eating", ["主語は「手を洗うこと」→ Washing your hands。", "「食べる前に」→ before eating（前置詞のあとは 〜ing）。最後に is。"],
    "before eat にしない。前置詞のあとの動詞は<b>〜ing</b>。"),
 DQ(5, "塩をとってもらえますか？", "(　)?", "① you　② could　③ pass　④ the salt　⑤ me",
    [("② could", "〜してもらえますか", 1), ("① you", "あなたは", 1), ("③ pass", "わたす", 2), ("{{⑤ me}}", "私に", 4), ("④ the salt", "塩を", 3)],
    "⑤　me", ["ていねいなお願い → <b>Could you 〜?</b>", "pass ＋ 人 ＋ もの → pass me the salt。"],
    "pass のすぐあとは「人（me）」、その次が「もの（the salt）」。"),
 ])
