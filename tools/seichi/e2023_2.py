# -*- coding: utf-8 -*-
# 2023年度 正智深谷 第2回 英語
from seigen import sl, table, oxtable, cards, mk
from e2026_1 import ch, three

META = dict(year=2023, kai="第2回", subj="英語", chip="中3 英語",
    lead="この1冊だけで、本番の問題と答えの理由がわかるようにしています。英文はかたまりごとに区切り、すぐ下にその部分の日本語訳をつけました。答えの根拠は<span class='mk'>薄い黄色のマーカー</span>、答えの語は<span class='r'>赤</span>で示しています。第2回は公式の解説がないため、解答をもとに解説を作りました。",
    lead2="例題（本番の問題）の解説を読んだら、すぐ下の「練習」を解きましょう。練習の答えは点線の下にあります。解いてから見ること。")
MADE = "※練習用に作成した問題です。"
def P(q, hint, a, exp): return dict(q=q, hint=hint, a=a, exp=exp, made=MADE)
def Q(no, ttl, ask, prob, fig, ans, steps, terms, miss, prac):
    return dict(no=no, ttl=ttl, ask=ask, prob=prob, fig=fig, ans=ans, steps=steps, terms=terms, miss=miss, prac=prac)
def bq(no, ttl, ask, en, choices, ans, fig, steps, terms, miss, prac):
    return Q(no, ttl, ask, f"{en}{ch(choices)}", fig, ans, steps, terms, miss, prac)
def vocab(rows):
    return '<div class="cap" style="margin-top:1mm">重要語句（読み）</div>' + table(["英語", "読み", "意味"], rows)

A = dict(id="大問A", title="アクセント（いちばん強く読む位置）", qs=[
 Q("(1)", "2音節の語", "強く読む部分がほかと異なるもの。", "① con-trol　② ef-fort　③ al-low　④ gui-tar",
   table(["語", "読み", "強い位置", ""], [["① control", "コント<b>ロウ</b>ル", "後ろ", "o:"], ["② effort", "<b>エ</b>フォト", "前", "x:異"], ["③ allow", "ア<b>ラウ</b>", "後ろ", "o:"], ["④ guitar", "ギ<b>ター</b>", "後ろ", "o:"]]), "②", ["声に出して強い所を確かめる。", "effort だけ前 → ②。"], ["effort…努力"], ["× ④ guitar → 日本語の「ギター」につられて前と思わない"],
   P("強く読む位置がほかと異なるものは？　① ho-tel　② wa-ter　③ ja-pan（Japan）", "", "② water", "water は前（ウォーター）、ほかは後ろ。")),
 Q("(2)", "3音節の語", "強く読む部分がほかと異なるもの。", "① in-stru-ment　② or-ches-tra　③ en-er-gy　④ vol-un-teer",
   table(["語", "読み", "強い位置", ""], [["① instrument", "<b>イ</b>ンストルメント", "1番目", "o:"], ["② orchestra", "<b>オ</b>ーケストラ", "1番目", "o:"], ["③ energy", "<b>エ</b>ナジー", "1番目", "o:"], ["④ volunteer", "ヴァラン<b>ティ</b>ア", "3番目", "x:異"]]), "④", ["-eer で終わる語は後ろを強く読む。", "→ ④。"], ["volunteer…ボランティア"], ["× 日本語の「ボランティア」の読み方につられる"],
   P("強く読む位置がほかと異なるものは？　① en-gi-neer　② fam-i-ly　③ hos-pi-tal", "-eer。", "① engineer", "")),
])

B = dict(id="大問B", title="適語（句）選択", qs=[
 bq("(1)", "wear glasses", "「ロバートは10歳のときにめがねをかけ始めた」。", "Robert began to wear (　) when he was ten years old.", "① actions　② cups　③ glasses　④ goods", "③ glasses", cards(["wear", "{{glasses}}"], "c1"), ["wear（身につける）＋ glasses（めがね）。"], ["glasses…めがね"], ["× ② cups → 身につけるものではない"], P("She wears (　) to read books.　① glasses　② cups", "", "① glasses", "")),
 bq("(2)", "draw a map", "「母は郵便局の場所を示す地図をかいてくれた」。", "My mother (　) a map to show me where the post office was.", "① drew　② took　③ drove　④ had", "① drew", table(["語", "意味"], [["{{draw（drew）}}", "{{線で絵・図をかく}}"], ["paint", "絵の具でかく"], ["write", "文字を書く"]]), ["地図を「かく」→ draw の過去形 drew。"], ["draw-drew-drawn"], ["× ③ drove → drive（運転する）"], P("He (　) a picture of a cat.　① drew　② wrote", "", "① drew", "")),
 bq("(3)", "目的の to 〜", "「英語を勉強するために海外へ行く」。", "More and more people go abroad (　) English.", "① study　② studied　③ studying　④ to study", "④ to study", cards(["go abroad", "{{to study}}（〜するために）"], "c1"), ["目的を表す → to ＋ 原形。"], ["to不定詞の副詞的用法"], ["× ③ studying"], P("I went to the library (　) books.　① to read　② read", "", "① to read", "")),
 bq("(4)", "関係代名詞 that", "「昨日公園で歌っていたたくさんの鳥」。", "There are many birds (　) sang in the park yesterday.", "① who　② whom　③ what　④ that", "④ that", table(["先行詞", "主格の関係代名詞"], [["人", "who・that"], ["{{動物・もの}}", "{{which・that}}"]]), ["birds（動物）→ which か that。", "選択肢にあるのは that → ④。"], ["先行詞…関係代名詞の前の名詞"], ["× ① who → 人のとき"], P("I have a dog (　) runs fast.　① that　② who", "", "① that", "")),
 bq("(5)", "the day after tomorrow", "「明後日、医者にみてもらう」。", "I will go to see a doctor day (　) tomorrow.", "① before　② after　③ above　④ beside", "② after", table(["英語", "意味"], [["the day {{after}} tomorrow", "{{明後日}}"], ["the day before yesterday", "おととい"]]), ["will（未来）→ 明後日 → after。", "※正しくは the day after tomorrow（the がぬけている）。"], ["the day after tomorrow…明後日"], ["× ① before → before と組むのは yesterday"], P("「おととい」は英語で？　① the day before yesterday　② the day after tomorrow", "", "①", "")),
])

C = dict(id="大問C", title="書きかえ（同じ意味の文）", qs=[
 bq("(1)", "受け身", "「カナダでは多くの人がフランス語を話す」＝「フランス語が話されている」。", "Many people speak French in Canada.<br>French (　) in Canada.", "① speaks　② is spoken　③ is speaking　④ will speak", "② is spoken", cards(["French", "{{is spoken}}"], "c1"), ["主語が French（話されるもの）→ 受け身 be ＋ 過去分詞。"], ["speak-spoke-spoken"], ["× ① speaks → 言語が話すことになる"], P("They use English in this class. ＝ English (　) in this class.　① is used　② uses", "", "① is used", "")),
 bq("(2)", "比較の書きかえ", "「父は姉より上手に歌える」＝「姉は父ほど上手に歌えない」。", "My father can sing better than my sister.<br>My sister cannot sing (　) my father.", "① as well as　② as bad as　③ better than　④ worse than", "① as well as", cards(["父 ＞ 姉"], "c1") + '<span class="arrow">＝</span>' + cards(["姉 cannot sing {{as well as}} 父"], "c2"), ["not as 〜 as …＝…ほど〜ない。", "well の原級 → as well as。"], ["not as 〜 as"], ["× ③ better than → 姉のほうが上手になってしまう"], P("Ken runs faster than Taro. ＝ Taro can't run (　) Ken.　① as fast as　② faster than", "", "①", "")),
 bq("(3)", "on 〜ing", "「東京に着くとすぐに」。", "As soon as I arrived in Tokyo, I visited him.<br>(　) arriving in Tokyo, I visited him.", "① At　② In　③ On　④ Of", "③ On", cards(["As soon as 〜"], "c1") + '<span class="arrow">＝</span>' + cards(["{{On}} 〜ing"], "c2"), ["on 〜ing＝〜するとすぐに。"], ["as soon as…〜するとすぐに"], ["× ② In"], P("On hearing the news, she cried. の意味は？　① その知らせを聞くとすぐに泣いた", "", "①", "")),
 bq("(4)", "belong to ＝ be a member of", "「野球部に所属している」＝「野球部の部員だ」。", "I belong to the baseball club.<br>I'm a (　) of the baseball club.", "① group　② school　③ member　④ number", "③ member", cards(["belong to"], "c1") + '<span class="arrow">＝</span>' + cards(["be a {{member}} of"], "c2"), ["member＝一員。"], ["belong to…〜に所属する"], ["× ④ number"], P("She belongs to the tennis team. ＝ She is a (　) of the tennis team.　① member　② group", "", "① member", "")),
 bq("(5)", "not only A but also B ＝ both A and B", "「高いだけでなく健康にも悪い」。", "Smoking is not only expensive but also bad for our health.<br>Smoking is (　) expensive and bad for our health.", "① all　② either　③ neither　④ both", "④ both", cards(["not only A but also B"], "c1") + '<span class="arrow">＝</span>' + cards(["{{both}} A and B"], "c2"), ["A も B も → both A and B。"], ["either A or B…AかB"], ["× ③ neither → 「どちらも〜ない」"], P("He can speak not only English but also French. ＝ He can speak (　) English and French.　① both　② either", "", "① both", "")),
])

D = dict(id="大問D", title="会話文（返事を選ぶ）", qs=[
 bq("(1)", "時計がほしい理由", "「もう持っているでしょ」への返事。", "A：But you have one already.<br>B：(　)", "① Thank you very much.　② It's not working well.　③ I can get one tomorrow.　④ It was not my birthday present.", "②", three("つながりは？", "持っているのに[[need a watch]]", "こわれている → ②"), ["持っているのにほしい理由 → 調子が悪い。"], ["work…（機械が）動く"], ["× ③ → 理由にならない"], P("A: You have a bike.<br>B: (　) I need a new one.　① It's broken.　② Thank you.", "", "①", "")),
 bq("(2)", "And you?", "「新しいくつをさがしている。あなたは？」への返事。", "A：I'm looking for a new pair of shoes. And you?<br>B：(　)", "① They look very nice on you.　② Just buying a shirt for work.　③ I'm fixing my computer here.　④ I'm sleepy now.", "②", three("聞かれたこと", "（お店で）[[あなたは何をしているの？]]", "シャツを買っている → ②"), ["And you?＝あなたは（何をしているの）？", "店での買い物 → ②。"], ["And you?…あなたは？"], ["× ① → 相手をほめることば"], P("A: I'm buying a cake. And you?<br>B: (　)　① Just looking for a book.　② Good night.", "", "①", "")),
 bq("(3)", "You can use it.", "「スマホを家に忘れた」「これ（私の）をどうぞ」。", "A：Here's mine. (　)<br>B：That's very kind of you.", "① You should buy it.　② You can use it.　③ You will like it.　④ You may try it.", "②", three("つながりは？", "電話をかけたい／[[Here's mine.]]", "使っていいよ → ②"), ["自分のスマホを貸す → You can use it."], ["That's very kind of you.…ご親切に"], ["× ④ try → 試着・試食のとき"], P("A: I forgot my pen.<br>B: Here's mine. (　)　① You can use it.　② You should buy it.", "", "①", "")),
 bq("(4)", "今は忙しい", "「仕事はありますか」「はい、（　）」「では後でまた来ます」。", "B：Yes, (　)<br>A：OK. I'll be back later.", "① but our position has just closed.　② so we need a person who is well organized.　③ so we have to tell you a lot of work to do.　④ but I'm a little busy with customers right now.", "④", three("つながりは？", "Aが[[I'll be back later.]]／5時以降なら[[more time to talk]]", "今は忙しい → ④"), ["後で来る理由 → 今は忙しい。"], ["customer…客"], ["× ① → 仕事はもうない、なら Yes と合わない"], P("A: Can we talk now?<br>B: Sorry, (　) Come back at five.　① I'm busy now.　② Sure.", "", "①", "")),
 bq("(5)", "別のものと交換", "「セーターが大きすぎる。（　）」「レシートはありますか」。", "A：…it's too big. (　)<br>B：Do you have the receipt? … we can exchange the sweater for another one.", "① Can I get another one?　② Can I get a refund?　③ I would like to let you know about it.　④ I would like to see a new one.", "①", three("店員の答え", "[[exchange the sweater for another one]]（別のものと交換）", "→ ①"), ["店員は「交換できる」と答えている。", "→ ① 別のものをもらえますか。"], ["exchange…交換する、refund…返金"], ["× ② refund → 店員は返金の話をしていない"], P("A: This bag is broken. (　)<br>B: Sure. Here's a new one.　① Can I get another one?　② How much is it?", "", "①", "")),
])

def eq(no, jp, en, words, ans, fig, steps, terms, miss, prac):
    return Q(no, jp, f"「{jp}」で、（　）の中の4番目の語（句）。", f"{jp}<br>{en}<br>{words}", fig, ans, steps, terms, miss, prac)

E = dict(id="大問E", title="並べかえ（4番目の語）", intro='<div class="intro"><div class="cap">並べかえの手順</div>①文の種類 → ②主語 → ③動詞のかたまり → ④何を・だれに → ⑤時・場所 → ⑥残りの語。</div>', qs=[
 eq("(1)", "私が昨日会った男性はRobの兄です。", "(　) yesterday was Rob's brother.", "① I　② the　③ met　④ man　⑤ who", "① I", cards(["② The", "④ man"], "c1") + '<span class="arrow">←</span>' + cards(["⑤ who", "{{① I}}", "③ met"], "c2"), ["主語：The man ← who I met（私が会った）。", "4番目は I。"], ["関係代名詞（目的格）"], ["× The man I who met"], P("私が好きな歌手 ＝ the singer (① like ② I ③ who) 2番目は？", "who I like。", "② I", "")),
 eq("(2)", "図書館への行き方を私に教えてくれますか。", "(　) to the library?", "① you　② could　③ tell　④ the way　⑤ me", "⑤ me", cards(["② Could", "① you", "③ tell"], "c1") + cards(["{{⑤ me}}", "④ the way"], "c2"), ["Could you 〜?（〜していただけますか）。", "tell ＋ 人 ＋ もの。4番目は me。"], ["Could you 〜?"], ["× tell the way me"], P("駅への道を教えてくれますか。<br>(① you ② could ③ tell ④ me) the way? 3番目は？", "Could you tell me。", "③ tell", "")),
 eq("(3)", "お会いできることを楽しみにしています。", "(　) you.", "① I'm　② seeing　③ looking　④ forward　⑤ to", "⑤ to", cards(["① I'm", "③ looking", "④ forward"], "c1") + cards(["{{⑤ to}}", "② seeing"], "c2"), ["look forward to 〜ing（〜を楽しみにする）。", "to のあとは 〜ing。4番目は to。"], ["look forward to 〜ing"], ["× to see → to は前置詞なので 〜ing"], P("夏休みを楽しみにしている。<br>I'm looking (① to ② forward) the summer vacation. 1番目は？", "", "② forward", "")),
 eq("(4)", "すべてのお金をちょうど使い切ってしまった。", "(　).", "① spent　② I　③ just　④ all my money　⑤ have", "① spent", cards(["② I", "⑤ have", "③ just"], "c1") + cards(["{{① spent}}", "④ all my money"], "c2"), ["完了の現在完了 have just ＋ 過去分詞。", "4番目は spent。"], ["have just 〜…ちょうど〜したところ"], ["× I just have spent"], P("ちょうど宿題を終えたところだ。<br>I (① finished ② have ③ just) my homework. 2番目は？", "have just finished。", "③ just", "")),
 eq("(5)", "私を6時に起こしてもらえますか。", "(　) at 6?", "① you　② me　③ up　④ wake　⑤ will", "② me", cards(["⑤ Will", "① you", "④ wake"], "c1") + cards(["{{② me}}", "③ up"], "c2"), ["Will you 〜?（〜してくれますか）。", "wake ＋ 人 ＋ up（代名詞は間に入れる）。4番目は me。"], ["wake 人 up…人を起こす"], ["× wake up me → 代名詞は wake と up の間"], P("それを着てみて。<br>Try (① on ② it). 1番目は？", "代名詞は間。", "② it", "Try it on.")),
])

F_PASS = ('<div class="passage"><div class="cap">本文の要点とスラッシュ訳（小笠原諸島）</div>'
 + sl("Just a hop, skip and a 24-hour ferry ride / from mainland Tokyo, / … [[It is the only way]] / to go to Tokyo's island paradise.", "ほんの少し、24時間のフェリーの旅で / 東京の本土から / これが唯一の方法だ / 東京の楽園の島へ行くための")
 + sl("They also offer various outdoor activities / such as ( ア ).", "いろいろな野外活動もできる / たとえば（ア）")
 + sl("In order to maintain the unique environment, / visitors must pay attention / [[not to import any seeds or alien species]]", "独特な環境を守るために / 訪れる人は気をつけなければならない / 種や外来種を持ちこまないように")
 + sl("they were controlled by the US military / [[for 23 years]] after World War Ⅱ ended in 1945.", "アメリカ軍に統治された / 1945年に第二次世界大戦が終わってから23年間")
 + sl("Only a small number of hotels and shops / accepts credit cards; / ( エ ), / cash withdrawal is possible / through the postal ATMs.", "わずかなホテルや店しか / クレジットカードを受けつけない / （エ） / 現金は引き出せる / 郵便局のATMで")
 + '<div class="small">※本文には “south part of Tokyo”（正しくは south of Tokyo）、“accepts”（主語に合わせると accept）など、原文の誤りと思われる所がある。</div>'
 + vocab([["ferry", "フェリー", "フェリー（船）"], ["volcanic", "ヴォルキャニック", "火山の"], ["climate", "クライメット", "気候"], ["species", "スピーシーズ", "種（しゅ）"], ["prohibit", "プロヒビット", "禁止する"]]) + '</div>')

F = dict(id="大問F", title="長文読解（説明文：小笠原諸島）", passage=F_PASS, qs=[
 Q("(1)", "空欄（ア）", "野外活動の例。", "① snorkeling, swimming with dolphins, and hiking ② sea kayaking, diving and snowboarding ③ surfing, skiing, and whale watching ④ glacial trekking, ice skating, and visiting hot springs", three("小笠原の気候", "[[subtropical climate with warm temperatures]]（亜熱帯・一年中あたたかい）", "雪・氷の活動はない → ①"), "①", ["雪や氷が必要な活動（snowboarding・skiing・ice skating）は×。", "→ ①。"], ["subtropical…亜熱帯の"], ["× ② → snowboarding がある"], P("Okinawa is warm all year. Which can you do there?　① swimming in the sea　② skiing", "", "①", "")),
 Q("(2)", "最も適切でない理由", "キャンプや道からはずれたハイキングが禁止の理由として適切でないもの。", "① 独特の生態環境を守る ② 外来種を持ち込ませない ③ 島の固有種を外に放さない ④ 野生生物が多く危険な環境であるため", three("本文の理由", "[[maintain the unique environment]]／[[not to import any seeds or alien species]]", "「危険だから」ではない → ④"), "④", ["理由は環境を守るため。", "危険だからとは書いていない → ④。"], ["alien species…外来種"], ["× ② → 本文どおり"], P("（本文）Don't feed the birds to protect them.　理由は？　① 鳥を守るため　② 鳥が危険だから", "", "①", "")),
 Q("(3)", "日本に復帰した年", "1945年から23年間アメリカ軍が統治。", "① 1727年 ② 1899年 ③ 1945年 ④ 1968年", three("計算", "1945年＋[[23年]]", "1968年 → ④"), "④", ["1945＋23＝1968 → ④。"], ["territory…領土"], ["× ③ 1945年 → 戦争が終わった年"], P("2000年から15年後は何年？", "", "2015年", "")),
 Q("(4)", "空欄（エ）", "接続語。", "① thus ② however ③ furthermore ④ moreover", three("前後", "カードが使える店は少ない ⇔ [[ATMで現金は引き出せる]]", "反対の内容 → however"), "②", ["不便な点 ⇔ 安心な点 → 逆接 however。"], ["furthermore・moreover…さらに"], ["× ① thus → だから"], P("It was cold; (　), we went swimming.　① however　② moreover", "", "① however", "")),
 Q("(5)", "一致するもの", "本文の内容と一致するもの。", "① 小笠原諸島に行くための唯一の手段は船便である ② 平均気温は毎月30℃をこえる ③ 小笠原貞任の祖先が発見した ④ 携帯電話は一切使用できない",
   oxtable([["①", "唯一の手段は船", "○", "[[It is the only way]]（24時間のフェリー）"], ["②", "毎月30℃以上", "×", "数字は書いていない"], ["③", "祖先が発見", "×", "falsely（偽って）主張した"], ["④", "一切使えない", "×", "人が住む地域では使える"]]), "①", ["○×表で確かめる。→ ①。"], ["falsely…偽って"], ["× ④ → 「一切」は言いすぎ"], P("（本文）The only way to the island is by boat.　合うのは？　① 船でしか行けない", "", "①", "")),
])

G_PASS = ('<div class="passage"><div class="cap">メールの要点とスラッシュ訳</div>'
 + sl("I went to Hawaii / to see my relatives last week. / [[I was very surprised]] / when I saw the price of Japanese Udon noodles.", "ハワイに行った / 先週、親せきに会いに / とてもおどろいた / うどんの値段を見たとき")
 + sl("Lisa's birthday is coming next month. / I am planning to have a birthday party", "リサの誕生日が来月だ / 誕生日パーティーを計画している")
 + sl("It is ( ア ) Sunday / so how about watching baseball games / and doing sushi party at lunch?", "（ア）日曜日だから / 野球の試合を見て / 昼にすしパーティーをするのはどう？")
 + sl("[[she looked enjoying making hand rolled sushi at my home]].", "彼女は私の家で手巻きずしを楽しんでいるようだった")
 + sl("( イ ) the rental fee, / how about getting presents / and preparing more food for her?", "レンタル代（イ） / プレゼントを買って / 料理をもっと用意するのはどう？")
 + sl("Let me share the plan / once school starts. / [[See you in a week.]]", "計画を伝えるね / 学校が始まったら / 1週間後に会おう")
 + vocab([["relative", "レラティヴ", "親せき"], ["economy", "イコノミー", "経済"], ["membership", "メンバーシップ", "会員資格"], ["rental fee", "レンタル フィー", "レンタル代"], ["instead of", "インステッド オヴ", "〜のかわりに"]]) + '</div>')

G = dict(id="大問G", title="長文読解（Eメール）", passage=G_PASS, qs=[
 Q("(1)", "メールの目的", "Eメールの目的。", "① 夏休みの出来事 ② 物価 ③ 友人同士でイベントを企画すること ④ 時間割", three("メールの中心", "[[Lisa's birthday]] のパーティー／[[Do you have any ideas?]]", "→ ③"), "③", ["3通ともリサの誕生日の計画の話。", "→ ③。"], ["suggestion…提案"], ["× ① → 最初の話題だけ"], P("Subject: Party plans … Any ideas?　メールの目的は？　① パーティーの計画　② 天気", "", "①", "")),
 Q("(2)", "一致するもの", "本文の内容と一致するもの。", "① Alitaはハワイに住んでいる ② Alitaはハワイの物価に衝撃を受けている ③ Masatomoはハワイに行ったことがある ④ Masatomoはハワイの物価に驚いている",
   oxtable([["①", "ハワイに住む", "×", "親せきに会いに行った"], ["②", "物価に衝撃", "○", "[[I was very surprised]]（うどん15ドル）"], ["③", "Masatomo が行った", "×", "I have never been abroad"], ["④", "Masatomo が驚く", "×", "日本が安すぎると言う"]]), "②", ["人物をまちがえないように確かめる。→ ②。"], ["abroad…外国へ"], ["× ④ → 驚いたのは Alita"], P("I have never been abroad.　意味は？　① 外国に行ったことがない", "", "①", "")),
 Q("(3)", "空欄（ア）", "「（ア）日曜日」。", "① at ② in ③ on ④ to", table(["前置詞", "使う場面"], [["{{on}}", "{{曜日・日付}}"], ["at", "時刻"], ["in", "月・年"]]), "③", ["曜日 → on。"], ["on Sunday"], ["× ② in"], P("I play soccer (　) Saturday.　① on　② in", "", "① on", "")),
 Q("(4)", "空欄（イ）", "「レンタル代（イ）、プレゼントや料理はどう？」。", "① Because of ② Even though ③ For instance ④ Instead of", three("つながり", "家を使える → [[レンタル代を使うかわりに]]", "→ ④"), "④", ["部屋を借りない → そのお金のかわりに → Instead of。"], ["instead of…〜のかわりに"], ["× ① Because of → 〜のために（理由）"], P("(　) going out, let's stay home.　① Instead of　② Because of", "", "①", "")),
 Q("(5)", "次に会う日", "When will Alita and Masatomo meet next?", "① On August 23. ② On August 29. ③ On September 1. ④ On September 7.", three("メール", "日付：[[August 20, 2022]]／[[See you in a week.]]／once school starts", "1週間後ごろ、学校が始まる → ②"), "②", ["8月20日の約1週間後。", "選択肢の中で「1週間後」に合うのは8月29日（月曜日、学校が始まるころ）→ ②。"], ["in a week…1週間後に"], ["× ③ → 約10日以上あと"], P("Today is May 1. “See you in a week.” 次に会うのは？　① May 8　② May 2", "", "① May 8", "")),
 Q("(6)", "一致するもの", "本文の内容と一致するもの。", "① Alita decided everything without any advice. ② David is good at playing baseball. ③ Masatomo has a membership of an event space. ④ Lisa has visited Alita's home before.",
   oxtable([["①", "相談なしに決めた", "×", "Masa の案を聞いている"], ["②", "Davidは野球が上手", "×", "書いていない"], ["③", "Masatomo が会員", "×", "会員は David"], ["④", "Lisa はAlita の家に来たことがある", "○", "[[making hand rolled sushi at my home]]"]]), "④", ["→ ④。"], ["hand rolled sushi…手巻きずし"], ["× ③ → David has a membership"], P("（本文）She cooked curry at my house last year.　合うのは？　① 彼女は私の家に来たことがある", "", "①", "")),
])


H_PASS = ('<div class="passage"><div class="cap">本文の要点とスラッシュ訳（ソーピー）</div>'
 + sl("Soapy sat on a seat / in Madison Square, New York", "ソーピーはベンチにすわっていた / ニューヨークのマディソン広場で")
 + sl("He wanted three months / in a nice, warm prison", "彼は3か月をすごしたかった / 快適で暖かい刑務所で")
 + sl("[[a policeman, who was standing near, / laughed and walked away]].", "近くに立っていた警官が / 笑って去っていった")
 + sl("Just because he wanted to go to prison, / [[they did not want to send him there]].", "刑務所に行きたいときに限って / 警官は彼を送ろうとしなかった")
 + sl("Soapy decided to change his life / and be a ( エ ) man. / ‘Tomorrow, I'll go into town and find work.’", "ソーピーは人生を変えようと決めた / （エ）人間になろうと / 「明日、町で仕事を見つけよう」")
 + sl("‘Three months in prison,’ / they told Soapy the next day.", "「刑務所に3か月」 / 次の日そう言われた")
 + '<div class="small">※オー・ヘンリーの短編「警官と賛美歌」をもとにした文章。</div>'
 + vocab([["prison", "プリズン", "刑務所"], ["policeman", "ポリースマン", "警官"], ["trousers", "トラウザーズ", "ズボン"], ["umbrella", "アンブレラ", "かさ"], ["church", "チャーチ", "教会"]]) + '</div>')

H = dict(id="大問H", title="長文読解（物語：ソーピー）", passage=H_PASS, qs=[
 Q("(1)", "his seat の場所", "下線部(ア)がある場所。", "① In Madison Square ② In the sky ③ In a prison ④ In his hometown", three("1文目", "Soapy sat on a seat [[in Madison Square]]", "→ ①"), "①", ["最初の文に場所が書いてある → ①。"], ["seat…座席・ベンチ"], ["× ② → 空を見上げただけ"], P("Ken sat on a bench in the park.　ベンチはどこ？　① 公園", "", "①", "")),
 Q("(2)", "He felt worse の理由", "さらに気分が悪くなった理由。", "① 服装を不審そうに見られ笑われた ② 食事をさせてもらえなかった ③ 代金を払わなかった ④ Soapyの近くにいた警察官に笑われ去っていかれたため", three("直後の because", "because [[a policeman … laughed and walked away]]", "→ ④"), "④", ["because のあとが理由。", "→ ④。"], ["worse…もっと悪い"], ["× ② → 食事はした（2軒目）"], P("I felt worse because my friend laughed at me.　理由は？　① 友達に笑われた", "", "①", "")),
 Q("(3)", "本当に怒った理由", "Soapy was really angry now の理由。", "① 女の子にうつつ ② 傘の女性 ③ 自ら進んで警察官の前で問題を起こしているにも関わらず、逮捕されないため ④ からかわれた", three("直後", "[[they did not want to send him there]]（刑務所に行きたいのに送ってくれない）", "→ ③"), "③", ["何をしても逮捕されない → ③。"], ["arrest…逮捕する"], ["× ② → 傘の持ち主は男性"], P("（本文）He wanted to be caught, but nobody caught him. He got angry.　理由は？　① つかまえてもらえなかったから", "", "①", "")),
 Q("(4)", "空欄（エ）", "「人生を変えて（エ）人間になろう」。", "① brave ② honest ③ lazy ④ new", three("決心の中身", "仕事を見つける／[[Everything will be different.]]", "生まれ変わる → new（解答 ④）"), "④", ["「すべてが変わる」＝新しい人間になる → ④ new。"], ["different…ちがった"], ["× ③ lazy → なまけ者（反対）"], P("He decided to start a (　) life in a new town.　① new　② lazy", "", "① new", "")),
 Q("(5)", "出来事の順番", "ア〜オを起きた順に。", "ア 刑務所で冬をすごすと決める イ 代金を払わずに食べた ウ 通りでさわいだ エ 高級店で追い出された オ 仕事を見つけて人生を変えると決めた<br>① ア→エ→ウ→イ→オ ② ア→ウ→エ→イ→オ ③ ア→エ→イ→ウ→オ ④ ア→ウ→イ→エ→オ",
   cards(["ア 決心"], "c1") + '<span class="arrow">→</span>' + cards(["エ 高級店"], "c2") + '<span class="arrow">→</span>' + cards(["イ 小さな店"], "c3") + '<span class="arrow">→</span>' + cards(["ウ さわぐ"], "c1") + '<span class="arrow">→</span>' + cards(["オ 教会"], "c2"), "③", ["本文の順：決心 → Broadway の店で追い出される → 向かいの店で食べる → 劇場の通りでさわぐ → 教会。", "→ ③。"], ["order…順番"], ["× ① → さわいだのは食事のあと"], P("朝起きた → 学校へ行った → 家に帰った。2番目は？", "", "学校へ行った", "")),
 Q("(6)", "一致しないもの", "本文の内容と一致しないもの。", "① 刑務所の経験がある ② 服装で入店を断られた ③ Soapy had breakfast and left his umbrella at a restaurant before going to the prison. ④ 子どものころ母親と友達がいた",
   oxtable([["①", "刑務所の経験", "○", "This was how he usually spent his winters"], ["②", "服装で断られた", "○", "dirty old trousers"], ["③", "朝食後に傘を置いてきた", "×", "傘をレストランから持ってきたのは別の男"], ["④", "昔は母と友達", "○", "he had a mother, and friends"]]), "③", ["傘の話は「傘の男」のこと → ③。"], ["dress code…服装のきまり"], ["× ① → usually（いつも）冬は刑務所"], P("（本文）The man took the umbrella from a restaurant.　かさを持ってきたのは？　① その男　② Soapy", "", "① その男", "")),
])

DAIMON = [A, B, C, D, E, F, G, H]
