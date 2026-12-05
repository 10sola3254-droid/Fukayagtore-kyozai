# -*- coding: utf-8 -*-
"""東京成徳大深谷 2025年度 英語 くわしい解説（再設計版）の中身。
元の問題・選択肢・正解は Gトレ公開版（tokyoseitoku-2025-eigo-kaisetsu-v3.pdf）のまま。"""
from parts import Q, chunks, table, timeline, kakunin, line, clock
from common import b, tagtxt, cover, tail as _tail, finish

H = []
H.append(cover(2025, 33, [
    ("大問1　長文読解（Eメール・発表の準備）　8問", "d1"),
    ("大問2　長文読解（案内文・海外研修旅行）　7問", "d2"),
    ("大問3　会話文（チャット・休日の相談）　4問", "d3"),
    ("大問4　単語の定義（英語の説明に合う単語）　4問", "d4"),
    ("大問5　書きかえ（同じ意味の文にする）　3問", "d5"),
    ("大問6　適語（句）選択（文法）　3問", "d6"),
    ("大問7　並べかえ　4問", "d7"),
]))

# ---------------------------------------------------------------- 大問1
H.append("""
<h1 class="dai pb" id="d1">大問1　長文読解（Eメール）</h1>
<div class="how"><div class="t">長文問題の解き方の流れ（大問1・2で使う）</div>
<ol>
<li>設問を読んで、<b>何を答えるのか</b>（理由・テーマ・始め方・日数など）を決める。</li>
<li>設問の日本語を英語にして、<b>本文で探す英単語</b>を決める。</li>
<li>本文で見つけた文を、<b>意味のまとまり</b>ごとに区切って読む。</li>
<li>選択肢を1つずつ本文と比べる。</li>
</ol></div>
<div class="psg-h">この大問の単語</div>
<table class="voc"><tr><th>単語</th><th>読み方</th><th>意味</th></tr>
<tr><td class="e">presentation</td><td>プレゼン<b>テイ</b>ション</td><td>発表</td></tr>
<tr><td class="e">climate change</td><td><b>クライ</b>メット <b>チェ</b>インジ</td><td>気候変動</td></tr>
<tr><td class="e">pollution</td><td>ポ<b>ルー</b>ション</td><td>汚染</td></tr>
<tr><td class="e">put ～ together</td><td>プット トゥ<b>ゲ</b>ザー</td><td>～をまとめる</td></tr>
<tr><td class="e">introduction</td><td>イントロ<b>ダク</b>ション</td><td>導入（発表のはじめの部分）</td></tr>
<tr><td class="e">reason</td><td><b>リー</b>ズン</td><td>理由・原因</td></tr>
<tr><td class="e">solution</td><td>ソ<b>ルー</b>ション</td><td>解決策</td></tr>
</table>
<div class="psg-h">本文　<span class="small">（M＝メグのメール、J＝ジョンのメール。解き方の中で「M3」のように使います）</span></div>
""")
P1 = [
    ("はじめの説明", [
        ("前1", "Meg is working on a school project / and needs to prepare a presentation.", "メグは学校のプロジェクトに取り組んでいて、発表の準備をする必要がある。", ""),
        ("前2", "She feels worried about this, / so she emails her friend John for advice.", "彼女はそのことが心配なので、友達のジョンにアドバイスを求めてメールを送る。", ""),
    ]),
    ("メグのメール（Friday, September 20th　9月20日金曜日）　件名：Need Help with My Project（プロジェクトを手伝って）", [
        ("M1", "Hi John, I hope you are good.", "こんにちは、ジョン。元気でいることを願っています。", ""),
        ("M2", "I'm writing / because I need help with my school project.", "学校のプロジェクトで助けが必要なので、メールを書いています。", ""),
        ("M3", "My presentation is on Friday, November 8th, / and I have to give my report to my teacher / two weeks before that.", "私の発表は11月8日の金曜日で、その2週間前に先生にレポートを出さなければなりません。", "(1)(7)"),
        ("M4", "My topic is climate change, / and I want to talk about how it hurts our planet.", "テーマは気候変動で、それがどのように地球を傷つけているかを話したいです。", "(2)"),
        ("M5", "I will explain why it happens, / like pollution from factories and cars.", "工場や車からの汚染のような、それが起こる原因を説明するつもりです。", "(2)"),
        ("M6", "I also want to talk about what happens because of these things, / like warmer weather and big storms.", "暖かくなる天気や大きな嵐のような、それらのせいで起こることも話したいです。", "(2)"),
        ("M7", "I found some information, / but I don't know / how to put it together in one talk.", "情報をいくつか見つけましたが、それを1つの話にまとめる方法がわかりません。", "(3)"),
        ("M8", "Do you have any ideas / on how I can do it?", "どうすればできるか、何かアイデアはありますか。", "(3)"),
        ("M9", "Also, if you have more information, / that would be very helpful.", "それから、もっと情報を持っていたら、とても助かります。", ""),
        ("M10", "Thank you so much in advance! Best, Meg", "前もって本当にありがとう！　メグより", ""),
    ]),
    ("ジョンのメール（Friday, October 4th　10月4日金曜日）　件名：Ideas for Your Presentation（発表のアイデア）", [
        ("J1", "Hi Meg, It's good to hear from you!", "こんにちは、メグ。連絡をもらえてうれしいよ！", "(7)"),
        ("J2", "Your project on climate change sounds great. / I have some ideas to help you.", "気候変動のプロジェクト、すごくよさそうだね。手助けになるアイデアがいくつかあるよ。", ""),
        ("J3", "First, start with a short introduction.", "まず、短い導入から始めよう。", "(4)"),
        ("J4", "You can say / what climate change is / and why it is important.", "気候変動とは何か、そしてなぜそれが大切なのかを言うといいよ。", "(4)"),
        ("J5", "Then, talk about the reasons.", "それから、原因について話そう。", "(5)"),
        ("J6", "Don't just list them; / explain how each one makes things worse.", "ただ並べるだけではだめだよ。それぞれがどのように状況を悪くするかを説明しよう。", "(5)"),
        ("J7", "For example, \"Pollution from cars and factories releases bad gases in the air, / and it makes the Earth hotter.\"", "たとえば「車や工場からの汚染は空気中に悪いガスを出し、それが地球をより暑くする」のように。", ""),
        ("J8", "Next, when you talk about what happens, / connect it to the reasons.", "次に、何が起こるかを話すときは、それを原因とつなげよう。", "(5)"),
        ("J9", "For example, \"Because of these gases, the Earth gets warmer. / This makes ice melt and can cause big storms.\"", "たとえば「これらのガスのせいで地球は暖かくなる。それで氷がとけ、大きな嵐が起こることもある」のように。", ""),
        ("J10", "This way, / people will see how it is all connected.", "こうすれば、聞く人はすべてがどうつながっているかがわかるよ。", ""),
        ("J11", "In the end, you can talk about some solutions, / such as using clean energy, planting trees, and making less trash.", "最後に、クリーンエネルギーを使う、木を植える、ごみを減らすといった解決策について話すといいよ。", "(6)"),
        ("J12", "I hope this helps! / If you need more ideas, just let me know. / Best regards, John", "これが役に立つといいな！　もっとアイデアが必要なら、知らせてね。　ジョンより", "(8)"),
    ]),
]
for para, ls in P1:
    H.append(f'<div class="para">{para}</div>')
    for no, e, j, t in ls:
        H.append(line(no, e, j, tagtxt(t)))

H.append(Q(
    "大問1 (1)", "理由を「しなければならないこと」から読む",
    '<div class="ins">メグが早めに発表の準備をしている理由は何ですか。</div>'
    '<div class="ch">ア Because she has to give a present to her teacher.<br>イ Because she needs to hand in her report to the teacher.<br>'
    'ウ Because she wants to change her topic.<br>エ Because she has another project at the same time.</div>',
    [
        "<span class='h'>選択肢の意味をつかむ。</span>ア 先生にプレゼントをわたさないといけないから　イ 先生にレポートを提出する必要があるから　ウ テーマを変えたいから　エ 同時に別のプロジェクトがあるから",
        "<span class='h'>発表の日より前にしなければならないことを探す。</span>「～しなければならない」は <b>have to</b>。メグのメールの M3 にある。"
        + chunks([("My presentation is on Friday, November 8th,", "発表は11月8日金曜日", ""), ("and I have to give my report", "レポートを出さなければならない", "", "k"),
                  ("to my teacher", "先生に", ""), ("two weeks before that", "その2週間前に", "", "k")])
        + "発表より2週間も前にレポートのしめきりがある。だから早めに準備している。",
        "<span class='h'>本文の言い方と選択肢の言い方を結びつける。</span>本文の <b>give my report to my teacher</b>（先生にレポートを出す）＝ イの <b>hand in her report to the teacher</b>（先生にレポートを提出する）。",
    ],
    "イ",
    oboe=['<span class="en">hand in ～</span>　「～を提出する」', '<span class="en">have to ～</span>　「～しなければならない」'],
    miss="give という同じ語があるのでアを選ぶ。メグが出すのは present（プレゼント）ではなく report（レポート）。"))

H.append(Q(
    "大問1 (2)", "テーマ（topic）を探す",
    '<div class="ins">メグが発表で扱いたい問題は何ですか。</div>'
    '<div class="ch">ア The cost of renewable energy<br>イ How to reduce waste at home<br>ウ The effects of pollution on weather<br>エ The development of electric cars</div>',
    [
        "<span class='h'>選択肢の意味をつかむ。</span>ア 再生可能エネルギーの費用　イ 家でごみを減らす方法　ウ 汚染が天気にあたえる影響　エ 電気自動車の開発",
        "<span class='h'>「扱いたい」を表す英語を探す。</span>topic（テーマ）と want to talk about（～について話したい）を探すと、M4〜M6 にある。"
        + table(["文", "本文", "意味"], [
            ["M4", "My topic is climate change", "テーマは気候変動"],
            ["M5", "why it happens, like pollution from factories and cars", "原因：工場や車からの<b>汚染</b>"],
            ["M6", "what happens …, like warmer weather and big storms", "起こること：暖かい<b>天気</b>・大きな嵐"]]),
        "<span class='h'>原因と結果をつなげて、選択肢と比べる。</span>「汚染（原因）」が「天気（起こること）」を変える話 → <b>ウ</b>。ア・エ（エネルギーの費用・電気自動車）は本文に出てこない。イのごみ（trash）はジョンの解決策の例で、メグが扱いたい問題ではない。",
    ],
    "ウ",
    oboe=['<span class="en">the effects of A on B</span>　「AがBにあたえる影響」']))

H.append(Q(
    "大問1 (3)", "「助けてほしいこと」は質問の文を探す",
    '<div class="ins">メグがジョンに助けを求めていることは何ですか。</div>'
    '<div class="chj">ア 発表の題材を決めること　　イ 集めた情報をまとめること<br>ウ 話すための原稿を書くこと　　エ 工場見学を報告すること</div>',
    [
        "<span class='h'>メグが「わからない」と言っている文を探す。</span>M7 の <b>I don't know</b>（わからない）と、M8 の <b>Do you have any ideas?</b>（アイデアはある？）。"
        + chunks([("I found some information,", "情報をいくつか見つけた", ""), ("but I don't know", "でもわからない", ""),
                  ("how to put it together", "それをまとめる方法が", "", "k"), ("in one talk", "1つの話に", "")])
        + "it は前にある some information（見つけた情報）のこと。",
        "<span class='h'>選択肢を消していく。</span>ア：テーマは climate change ともう決まっている（M4）ので×。ウの原稿、エの工場見学の話は出てこない。→ <b>イ</b>。",
    ],
    "イ",
    oboe=['<span class="en">put ～ together</span>　「～をまとめる」', '<span class="en">how to ～</span>　「～する方法」'],
    kak=kakunin('<span class="en">I don\'t know ( 　　 ) to use this machine.</span>「この機械の使い方がわからない」<br>ア what　　イ how　　ウ where　　エ who', "イ　how", "how to ～「～する方法・～のしかた」。")))

H.append(Q(
    "大問1 (4)", "First（まず）のあとを読む",
    '<div class="ins">メグは発表をどのように始めるべきですか。</div>'
    '<div class="chj">ア 簡単な自己紹介から始める　　イ 解決する方法を説明する<br>ウ 聞き手に問題を投げかける　　エ 主題とその重要性を説明する</div>',
    [
        "<span class='h'>順番を表す語に印をつける。</span>ジョンのメールは順番どおりに書かれている。"
        + timeline([("First", "まず<br>（J3）", True), ("Then", "それから<br>（J5）", False), ("Next", "次に<br>（J8）", False), ("In the end", "最後に<br>（J11）", False)])
        + "「始め方」は <b>First</b> のあと。",
        "<span class='h'>J3・J4 を区切って読む。</span>"
        + chunks([("start with a short introduction", "短い導入から始めよう", ""), ("You can say", "言うといい", ""),
                  ("what climate change is", "気候変動とは何か", "", "k"), ("and why it is important", "なぜそれが大切か", "", "k")]),
        "<span class='h'>選択肢と比べる。</span>「気候変動とは何か」＝主題、「なぜ大切か」＝重要性 → <b>エ</b>。イの解決策は In the end（最後に）のあとで話すこと。",
    ],
    "エ",
    oboe=['<span class="en">First → Then → Next → In the end</span>　「まず → それから → 次に → 最後に」'],
    miss="introduction を「自己紹介」と考えてアを選ぶ。ここでは発表の「導入（はじめの部分）」のこと。"))

H.append(Q(
    "大問1 (5)", "Don't just ～（ただ～するだけではだめ）",
    '<div class="ins">メグは導入の後、その理由について述べる時、どのように話すべきですか。</div>'
    '<div class="ch">ア By showing how each cause leads to an effect<br>イ By listing them separately without explanation<br>ウ By focusing on how to solve this problem<br>エ By discussing the history of each cause in detail</div>',
    [
        "<span class='h'>選択肢の意味をつかむ。</span>ア それぞれの原因がどう影響につながるかを示して　イ 説明なしで別々に並べて　ウ 解決のしかたに集中して　エ それぞれの原因の歴史をくわしく話して",
        "<span class='h'>「導入の後」＝ Then のあとを読む。</span>J5・J6。"
        + chunks([("Then, talk about the reasons.", "それから原因を話そう", ""), ("Don't just list them;", "ただ並べるだけではだめ", "しないこと"),
                  ("explain how each one makes things worse", "それぞれがどう悪くするかを説明しよう", "すること", "k")])
        + "J8 でも connect it to the reasons（起こることを原因とつなげよう）と言っている。",
        "<span class='h'>選択肢と比べる。</span>「原因が、どう悪いこと（影響）につながるかを説明する」＝ <b>ア</b>。イは Don't just list them（並べるだけはだめ）と反対の内容。",
    ],
    "ア",
    oboe=['<span class="en">cause</span>（原因）⇔ <span class="en">effect</span>（影響・結果）', '<span class="en">lead to ～</span>　「～につながる」'],
    miss="list（並べる）が本文にあるのでイを選ぶ。本文は Don't just list them（ただ並べるのはだめ）と言っている。"))

H.append(Q(
    "大問1 (6)", "In the end（最後に）のあとを読む",
    '<div class="ins">メグは最後に何を話すべきですか。</div><div class="chj">ア 気候変動の原因　　イ ここ数年のデータ　　ウ 気候変動の解決策　　エ 参加者への感謝</div>',
    [
        "<span class='h'>「最後に」を表す英語を探す。</span>(4) で印をつけた <b>In the end</b>（J11）。",
        "<span class='h'>J11 を区切って読む。</span>"
        + chunks([("In the end,", "最後に", ""), ("you can talk about some solutions,", "解決策について話すといい", "", "k"),
                  ("such as using clean energy, planting trees, and making less trash", "クリーンエネルギーを使う・木を植える・ごみを減らすなど", "例")])
        + "solution＝解決策。such as ～（～など）のあとは解決策の例。",
        "<span class='h'>選択肢と比べる。</span>→ <b>ウ</b>。アの原因は Then（それから）のあとで話すこと。",
    ],
    "ウ",
    oboe=['<span class="en">in the end</span>　「最後に」', '<span class="en">such as ～</span>　「（たとえば）～など」']))

H.append(Q(
    "大問1 (7)", "2つの日付から週の数を計算する",
    '<div class="ins">メグがジョンのメールを受け取ってから発表当日まで、あとどれくらいありますか。</div><div class="ch">ア 2 weeks　　イ 3 weeks　　ウ 4 weeks　　エ 5 weeks</div>',
    [
        "<span class='h'>必要な2つの日付を集める。</span>ジョンのメールの日付 <b>Friday, October 4th</b>（10月4日金曜日）と、M3 の発表の日 <b>Friday, November 8th</b>（11月8日金曜日）。どちらも金曜日なので、ちょうど何週間かになる。",
        "<span class='h'>7日ずつ足して数える。</span>10月は31日まである。"
        + timeline([("10/4", "ジョンの<br>メール", True), ("10/11", "1週間後", False), ("10/18", "2週間後", False), ("10/25", "3週間後", False), ("11/1", "4週間後", False), ("11/8", "5週間後<br>発表", True)]),
    ],
    "エ　5 weeks",
    oboe=['<span class="en">～ weeks before that</span>　「その～週間前に」'],
    miss="メグのメールの日付（9月20日）から数える。聞かれているのは「ジョンのメールを受け取ってから」。",
    kak=kakunin("4月3日（月）から4月24日（月）までは何週間ですか。", "3週間", "4/3 → 4/10（1週間）→ 4/17（2週間）→ 4/24（3週間）。")))

H.append(Q(
    "大問1 (8)", "let me know（知らせてね）から行動を考える",
    '<div class="ins">さらなるアイデアが必要な場合、メグはどのような行動をとると思いますか。</div>'
    '<div class="ch">ア Visit the school library<br>イ Send John another email for more ideas<br>ウ Change her project topic completely<br>エ Ask another friend to finish it in time</div>',
    [
        "<span class='h'>「もっとアイデアが必要なら」を英語にして探す。</span>more ideas → J12。"
        + chunks([("If you need more ideas,", "もっとアイデアが必要なら", "もし"), ("just let me know.", "（私に）知らせてね", "", "k")]),
        "<span class='h'>知らせる方法を考える。</span>2人は<b>メール</b>でやりとりしている → ジョンにもう一度メールを送る ＝ <b>イ</b>。ア・ウ・エは本文に出てこない。",
    ],
    "イ",
    oboe=['<span class="en">let me know</span>　「（私に）知らせて」'],
    kak=kakunin('<span class="en">If you have any questions, please ( 　　 ) me know.</span><br>ア make　　イ let　　ウ have　　エ get', "イ　let", "let me know「知らせてね」。")))

# ---------------------------------------------------------------- 大問2
H.append("""
<h1 class="dai pb" id="d2">大問2　長文読解（案内文・海外研修旅行）</h1>
<div class="how"><div class="t">案内文の解き方</div>
<ol>
<li>設問の日本語を英語にする。例：大型動物→large animals、選ぶ→choose</li>
<li>その英語が「説明文」「旅行の表」「☆の日付」のどこにあるかを探す。</li>
<li>表は、<b>行（横）と列（たて）が交わる所</b>を指でたどって読む。</li>
</ol></div>
<div class="psg-h">この大問の単語</div>
<table class="voc"><tr><th>単語</th><th>読み方</th><th>意味</th></tr>
<tr><td class="e">study abroad</td><td><b>スタ</b>ディ アブ<b>ロー</b>ド</td><td>留学（する）</td></tr>
<tr><td class="e">offer</td><td><b>オー</b>ファー</td><td>提供する</td></tr>
<tr><td class="e">last（動詞）</td><td><b>ラ</b>スト</td><td>（時間が）続く</td></tr>
<tr><td class="e">depend on ～</td><td>ディ<b>ペン</b>ド オン</td><td>～による・～しだいだ</td></tr>
<tr><td class="e">budget</td><td><b>バ</b>ジェット</td><td>予算</td></tr>
<tr><td class="e">payment</td><td><b>ペイ</b>メント</td><td>支払い</td></tr>
<tr><td class="e">pack</td><td><b>パッ</b>ク</td><td>（荷物を）つめる</td></tr>
</table>
<div class="psg-h">本文（2025 High School Study Abroad Trip　2025年 高校の海外研修旅行）</div>
""")
for no, e, j, t in [
    ("文1", "In 2025, students can go on fun study abroad trips / to different countries.", "2025年、生徒はいろいろな国への楽しい研修旅行に行くことができる。", ""),
    ("文2", "( ① ) trip offers something special to see and do.", "（①）旅行には、見るもの・することに特別なものがある。", "(1)"),
    ("文3", "Students can visit places like the Great Wall of China, / the Eiffel Tower in France, / or the Amazon Jungle in Brazil.", "生徒は中国の万里の長城、フランスのエッフェル塔、ブラジルのアマゾンのジャングルのような場所を訪れることができる。", ""),
    ("文4", "They can also stay on a farm in Australia / or help with animals in South Africa.", "オーストラリアの農場に泊まったり、南アフリカで動物の世話を手伝ったりすることもできる。", "(3)"),
    ("文5", "The trips ( ② ) 2 to 4 weeks, / and the cost depends on the trip.", "旅行は2〜4週間（②）、費用は旅行によってちがう。", "(2)"),
    ("文6", "This way, students can choose the trip / that is right for their interests and budget.", "こうして生徒は、自分の興味と予算に合った旅行を選ぶことができる。", ""),
]:
    H.append(line(no, e, j, tagtxt(t)))
H.append('<div class="para">旅行の表</div>' + table(
    ["番号", "Country<br>国", "Length<br>期間（週）", "Program Highlights<br>プログラムの内容", "Cost<br>費用（円）"], [
        ["1", "China<br>中国", "2", "Visit Beijing and the Great Wall of China<br><span class='small'>北京と万里の長城を訪れる</span>", "300,000"],
        ["2", "France<br>フランス", "2.5", "See famous art and climb the Eiffel Tower<br><span class='small'>有名な美術を見て、エッフェル塔に登る</span>", "375,000"],
        ["3", "Australia<br>オーストラリア", "3", "Stay on a sheep farm, and go to Ayers Rock.<br><span class='small'>羊の牧場に泊まり、エアーズロックに行く</span>", "450,000"],
        ["4", "Brazil<br>ブラジル", "3.5", "Spend 3 weeks in the Amazon Jungle<br><span class='small'>アマゾンのジャングルで3週間過ごす</span>", "525,000"],
        ["5", "South Africa<br>南アフリカ", "4", "Help at a safari park with large animals like elephants and rhinos<br><span class='small'>ゾウやサイのような大型動物のいるサファリパークで手伝う</span>", "600,000"]],
    mcols=(0, 2)))
H.append('<div class="para">☆ 大切な日付</div><div class="notice">')
for no, e, j, t in [
    ("☆1", "Start Thinking About a Trip: By January 15, 2025", "旅行について考え始める：2025年1月15日までに", ""),
    ("☆2", "Choose Your Trip: By February 1, 2025 / Students must choose their trip and tell the school by this deadline.", "旅行を選ぶ：2025年2月1日までに。生徒はこのしめきりまでに旅行を選び、学校に伝えなければならない。", "(5)"),
    ("☆3", "Payment Dates: First Payment (50%) March 1 / Final Payment (50%) April 1 / Students need to pay in two parts.", "支払いの日：1回目（50％）3月1日／最後（50％）4月1日。生徒は2回に分けて支払う必要がある。", "(6)"),
    ("☆4", "Pack Your Bags: By May 15, 2025", "荷物をまとめる：2025年5月15日までに", "(7)"),
    ("☆5", "Flights and Leaving: Between June 1 and June 5, 2025", "飛行機と出発：2025年6月1日から6月5日の間", "(7)"),
]:
    H.append(line(no, e, j, tagtxt(t)))
H.append("</div>")

H.append(Q(
    "大問2 (1)", "each ＋ 単数の名詞（それぞれの～）",
    f'<div class="en">{b("①")} trip offers something special to see and do.</div><div class="ch">ア All　　イ A lot of　　ウ Each　　エ Many</div>',
    [
        "<span class='h'>空所の後ろの名詞と動詞を見る。</span>"
        + chunks([("( ① )", "", "", "b"), ("trip", "旅行（1つ）", "s がない", "k"), ("offers", "提供する", "s がある", "k"), ("something special", "特別なもの", "")])
        + "trip に s がない（単数）。動詞 offers にも s がついている。→ 旅行を「1つずつ」あつかっている。",
        "<span class='h'>単数の名詞の前に置ける語を選ぶ。</span>"
        + table(["語", "後ろの名詞の形", "trip に合う？"], [
            ["ア All", "複数（all trips）", "×"], ["イ A lot of", "複数（a lot of trips）", "×"],
            ["ウ Each", "単数（each trip）", "○"], ["エ Many", "複数（many trips）", "×"]], ok=2, mcols=(2,)),
    ],
    "ウ　Each",
    oboe=['<span class="en">each ＋ 単数名詞 ＋ 動詞（s がつく）</span>　「それぞれの～は…」'],
    kak=kakunin('<span class="en">( 　　 ) student has a computer.</span><br>ア All　　イ Each　　ウ Many', "イ　Each", "student（単数）と has（s の形）なので each。")))

H.append(Q(
    "大問2 (2)", "動詞 last（続く）",
    f'<div class="en">The trips {b("②")} 2 to 4 weeks, and the cost depends on the trip.</div><div class="ch">ア last　　イ begin　　ウ from　　エ until</div>',
    [
        "<span class='h'>文の骨組みを見る。</span>"
        + chunks([("The trips", "旅行は", "主語"), ("( ② )", "", "動詞が入る", "b"), ("2 to 4 weeks", "2〜4週間", "期間")])
        + "主語 The trips のあとに動詞がない → 空所には<b>動詞</b>が入る。from（～から）・until（～まで）は動詞ではないので×。",
        "<span class='h'>動詞の意味を比べる。</span>"
        + table(["語", "意味", "「旅行は2〜4週間（ ）」"], [["ア last", "続く", "旅行は2〜4週間<b>続く</b> ○"], ["イ begin", "始まる", "旅行は2〜4週間始まる ×"]], ok=0)
        + "last は「最後の」のほかに、動詞で「<b>続く</b>」の意味がある。",
    ],
    "ア　last",
    oboe=['<span class="en">last ＋ 期間</span>　「（期間）続く」'],
    kak=kakunin('<span class="en">The meeting will ( 　　 ) two hours.</span><br>ア last　　イ from　　ウ until', "ア　last", "will のあとには動詞が入る。「会議は2時間続くだろう」。")))

H.append(Q(
    "大問2 (3)", "表で探す英語を決めて行を見つける",
    '<div class="ins">大型動物の世話をするプログラムを提供しているのはどこですか。</div><div class="ch">ア Australia　　イ China　　ウ South Africa　　エ Amazon Jungle</div>',
    [
        "<span class='h'>探す英語を決める。</span>「大型動物」＝ <b>large animals</b>。表の Program Highlights（プログラムの内容）の列で探す。",
        "<span class='h'>表で見つける。</span>5番の行：Help at a safari park with <b>large animals</b> like elephants and rhinos（ゾウやサイのような大型動物のいるサファリパークで手伝う）→ Country は <b>South Africa</b>。文4 にも help with animals in South Africa とある。",
        "<span class='h'>ほかの選択肢を確かめる。</span>Australia は羊の牧場（sheep farm）、Amazon Jungle は国ではなくブラジルの場所で、内容は「3週間過ごす」だけ。",
    ],
    "ウ　South Africa",
    miss="ジャングルには動物がいそうなのでエを選ぶ。自分の想像ではなく、表に書いてあることで決める。"))

H.append(Q(
    "大問2 (4)", "2.5 weeks ＝ 2週間と半分",
    '<div class="ins">フランスへの留学期間はどれくらいですか。</div>'
    '<div class="ch">ア Less than two weeks　　イ More than three weeks<br>ウ Four weeks　　エ Two and a half weeks</div>',
    [
        "<span class='h'>表の France の行と Length の列が交わる所を見る。</span>→ <b>2.5</b>（週）。",
        "<span class='h'>2.5 を英語にする。</span>2.5週間＝2週間と半分＝ <b>two and a half weeks</b>。"
        + table(["選択肢", "意味", "2.5週間？"], [
            ["ア Less than two weeks", "2週間より少ない", "×"], ["イ More than three weeks", "3週間より多い", "×"],
            ["ウ Four weeks", "4週間", "×"], ["エ Two and a half weeks", "2週間と半分", "○"]], ok=3, mcols=(2,)),
    ],
    "エ",
    oboe=['<span class="en">less than ～</span>（～より少ない）／<span class="en">more than ～</span>（～より多い）', '<span class="en">two and a half</span>　「2と半分（2.5）」']))

H.append(Q(
    "大問2 (5)", "「選ぶ」＝ Choose の行",
    '<div class="ins">生徒たちはいつまでに留学先を選ばなくてはなりませんか。</div>'
    '<div class="chj">ア 2025年1月15日　　イ 2025年2月1日　　ウ 2025年3月1日　　エ 2025年5月15日</div>',
    [
        "<span class='h'>探す英語を決める。</span>「選ぶ」＝ <b>choose</b>、「～しなければならない」＝ <b>must</b>。☆の日付で探す。",
        "<span class='h'>☆の日付を順に整理する。</span>"
        + timeline([("1/15", "考え始める", False), ("2/1", "旅行を選ぶ<br>（しめきり）", True), ("3/1・4/1", "支払い", False), ("5/15", "荷造り", False), ("6/1〜5", "出発", False)]),
        "<span class='h'>☆2を読む。</span>Students must choose their trip and tell the school <b>by this deadline</b>（このしめきりまでに）→ By February 1, 2025。",
    ],
    "イ",
    oboe=['<span class="en">by ＋ 日付</span>　「～までに」'],
    miss="1月15日（ア）を選ぶ。1月15日は Start Thinking（考え始める）の日で、選ぶ日ではない。"))

H.append(Q(
    "大問2 (6)", "How many ～? には「数」で答える",
    '<div class="en">How many payments do students need to make?</div>'
    '<div class="ch">ア Two payments.　　イ March 1, 2025 and April 1, 2025.<br>ウ To confirm their spot on the trip.　　エ Each payment is 50%.</div>',
    [
        "<span class='h'>質問の最初の語で、答えの形を決める。</span><b>How many ～?</b>＝「いくつの～？」→ 答えは<b>数</b>。「生徒は何回支払いをする必要がありますか」。",
        "<span class='h'>答えの形に合わない選択肢を消す。</span>イは日付、ウは目的（旅行の席を確定するため）、エは割合なので×。",
        "<span class='h'>本文で回数を確かめる。</span>☆3 Students need to pay <b>in two parts</b>（2回に分けて払う）。First Payment と Final Payment の2回 → <b>ア</b>。",
    ],
    "ア　Two payments.",
    oboe=['<span class="en">How many ＋ 複数名詞 ～?</span>　「いくつの～？」→ 数で答える'],
    kak=kakunin('<span class="en">How many brothers do you have?</span> の答えとして正しいのは？<br>ア Yes, I do.　　イ Two.　　ウ In Tokyo.', "イ　Two.", "How many ～? には数で答える。")))

H.append(Q(
    "大問2 (7)", "What is the last date ～? には「日付」で答える",
    '<div class="en">What is the last date students should pack their luggage and be ready for the trip?</div>'
    '<div class="ch">ア Clothes, shoes, passports, and personal items.<br>イ May 15, 2025.<br>ウ Between June 1 and June 5, 2025.<br>エ After the exact flight dates are shared.</div>',
    [
        "<span class='h'>質問の意味をつかむ。</span>the last date＝最後の日、pack their luggage＝荷物をつめる。「荷物をまとめて準備しておくべき最後の日はいつですか」→ 答えは<b>日付</b>。アは持ち物なので×。",
        "<span class='h'>pack の行を探す。</span>☆4 <b>Pack</b> Your Bags: <b>By May 15, 2025</b> → イ。",
        "<span class='h'>まぎらわしい日付を確かめる。</span>ウ（6月1〜5日）は☆5 Flights and Leaving（出発）の日。荷物は出発<b>より前</b>にまとめる。",
    ],
    "イ　May 15, 2025.",
    oboe=['<span class="en">pack</span>　「（荷物を）つめる」', '<span class="en">the last date</span>　「最後の日（期限）」'],
    miss="「旅行」の日付なのでウを選ぶ。聞かれているのは荷造りの期限。"))

# ---------------------------------------------------------------- 大問3
H.append("""
<h1 class="dai pb" id="d3">大問3　会話文（チャット）</h1>
<div class="how"><div class="t">会話文の解き方</div>
<ol>
<li>質問の最初の語（What・Why・What time）で、答えの種類（何・理由・時刻）を決める。</li>
<li>質問の中の語（prefer・bring・meet）と同じ語や同じ意味の語を会話から探す。</li>
<li>見つけた発言と、<b>だれが言ったか</b>を確かめて選択肢と比べる。</li>
</ol></div>
<div class="psg-h">この大問の単語</div>
<table class="voc"><tr><th>単語</th><th>読み方</th><th>意味</th></tr>
<tr><td class="e">aquarium</td><td>ア<b>クエ</b>アリアム</td><td>水族館</td></tr>
<tr><td class="e">quiet / quieter</td><td><b>クワイ</b>エット</td><td>静かな／より静かな</td></tr>
<tr><td class="e">atmosphere</td><td><b>アト</b>モスフィア</td><td>雰囲気</td></tr>
<tr><td class="e">calming</td><td><b>カー</b>ミング</td><td>落ち着かせる</td></tr>
<tr><td class="e">prefer A to B</td><td>プリ<b>ファー</b></td><td>BよりAを好む</td></tr>
</table>
<div class="psg-h">本文（ミキとアイトのチャット）</div>
""")
for no, e, j, t in [
    ("発言1", "Miki: Hey Aito, we have some free time this weekend. Any ideas?", "ねえアイト、今週末ひまな時間があるね。何かアイデアある？", "(1)"),
    ("発言2", "Aito: I'm not sure. Maybe we could visit the aquarium?", "どうかな。水族館に行くのはどう？", "(1)"),
    ("発言3", "Miki: That sounds fun! But I also want to go to the zoo.", "楽しそう！ でも動物園にも行きたいな。", "(1)"),
    ("発言4", "Aito: The zoo could be interesting. I love seeing the animals up close.", "動物園もおもしろそうだね。動物を近くで見るのが大好き。", ""),
    ("発言5", "Miki: Me too! But the aquarium has a cool dolphin show.", "私も！ でも水族館にはかっこいいイルカショーがあるよ。", ""),
    ("発言6", "Aito: True. The dolphin show is always fun to watch.", "たしかに。イルカショーはいつ見ても楽しい。", ""),
    ("発言7", "Miki: Which one do you think is better for relaxing before our entrance exam?", "受験の前にくつろぐには、どっちがいいと思う？", ""),
    ("発言8", "Aito: Hmm, maybe the aquarium. It's quieter and has a calming atmosphere.", "うーん、水族館かな。もっと静かで、落ち着く雰囲気だし。", "(2)"),
    ("発言9", "Miki: That's a good point. The zoo can be crowded and noisy.", "それはいい点だね。動物園は混んでいてうるさいこともあるし。", ""),
    ("発言10", "Aito: Exactly. Plus, we can learn about marine life, which is educational.", "そのとおり。それに海の生き物について学べて、勉強になる。", ""),
    ("発言11", "Miki: Yeah, and it might help us relax more before the exam.", "うん、それに試験の前にもっとリラックスできるかも。", ""),
    ("発言12", "Aito: Right. And we can see the jellyfish exhibit, which is always beautiful.", "そうだね。それにクラゲの展示が見られる。いつもきれいなんだ。", ""),
    ("発言13", "Miki: I love that exhibit! The glowing jellyfish are so calming to watch.", "その展示大好き！ 光るクラゲは見ているととても落ち着く。", ""),
    ("発言14", "Aito: Yes, they are. So, are we going to the aquarium, then?", "うん。じゃあ、水族館に行く？", ""),
    ("発言15", "Miki: I think so! It seems like a better idea than the zoo.", "そうしよう！ 動物園よりいい考えみたい。", ""),
    ("発言16", "Aito: Agreed. Plus, we won't get tired from walking around too much.", "賛成。それに歩き回りすぎて疲れることもないし。", ""),
    ("発言17", "Miki: True! We need to save our energy for studying later.", "そうだね！ あとで勉強するために体力をとっておかないと。", ""),
    ("発言18", "Aito: Exactly. What time should we meet on Saturday?", "そのとおり。土曜日は何時に会う？", ""),
    ("発言19", "Miki: How about 10 a.m. at the train station?", "午前10時に駅はどう？", "(4)"),
    ("発言20", "Aito: Sounds perfect. I'll call you at 9 a.m. before I leave home and bring some snacks for the day!", "完ぺき。家を出る前の午前9時に電話するね。それと、その日のおやつを持っていくよ！", "(3)(4)"),
    ("発言21", "Miki: Great idea! I'll bring my camera to take pictures of the fish.", "いい考え！ 私は魚の写真をとるためにカメラを持っていくね。", "(3)"),
    ("発言22", "Aito: Wonderful! It's going to be a fun, relaxing day at the aquarium.", "すてき！ 水族館で楽しくてくつろげる1日になりそうだね。", ""),
]:
    H.append(line(no, e, j, tagtxt(t)))

H.append(Q(
    "大問3 (1)", "会話全体で何を決めているか",
    '<div class="en">What are Miki and Aito deciding on?</div>'
    '<div class="ch">ア Where to study for the entrance exam.<br>イ Which restaurant to go to.<br>ウ What time to study together.<br>エ Where to go for a day out.</div>',
    [
        "<span class='h'>質問の意味をつかむ。</span>decide on ～＝～を決める。「ミキとアイトは何を決めようとしていますか」。",
        "<span class='h'>会話の始まりを読む。</span>発言1 <b>Any ideas?</b>（週末、何かアイデアある？）→ 発言2 aquarium（水族館）、発言3 zoo（動物園）と、<b>行き先</b>の候補が出てくる。",
        "<span class='h'>会話全体の話題をまとめる。</span>発言14 are we going to the aquarium?（水族館に行く？）→ 発言15 I think so!（そうしよう）。「どこへ出かけるか」を決めている → <b>エ</b>。",
    ],
    "エ",
    oboe=['<span class="en">where to ～</span>　「どこへ～するか」', '<span class="en">a day out</span>　「1日の外出」'],
    miss="entrance exam（受験）が出てくるのでアを選ぶ。発言7は「受験の前にくつろぐには」と言っているだけで、勉強する場所の話ではない。"))

H.append(Q(
    "大問3 (2)", "prefer A to B（BよりAが好き）の理由",
    '<div class="en">Why does Aito prefer the aquarium to the zoo?</div>'
    '<div class="ch">ア The zoo is too expensive.<br>イ The zoo is far away.<br>ウ The aquarium is quieter and more relaxing.<br>エ The aquarium is bigger than the zoo.</div>',
    [
        "<span class='h'>質問の意味をつかむ。</span>Why＝なぜ（理由）。prefer A to B＝BよりAを好む。「なぜアイトは動物園より水族館のほうがいいのですか」。",
        "<span class='h'>アイトが水族館をすすめている発言を探す。</span>発言8。"
        + chunks([("maybe the aquarium.", "水族館かな", ""), ("It's quieter", "もっと静かだ", "理由①", "k"), ("and has a calming atmosphere", "落ち着く雰囲気がある", "理由②", "k")]),
        "<span class='h'>選択肢と比べる。</span>quieter（より静か）＋ calming（落ち着く）＝ ウ quieter and more relaxing。値段（ア）・遠さ（イ）・大きさ（エ）は会話に出てこない。",
    ],
    "ウ",
    oboe=['<span class="en">prefer A to B</span>　「BよりAを好む」'],
    kak=kakunin('<span class="en">I prefer tea ( 　　 ) coffee.</span>「私はコーヒーより紅茶が好きだ」<br>ア than　　イ to　　ウ for　　エ from', "イ　to", "prefer A to B。比べる文でも than ではなく to を使う。")))

H.append(Q(
    "大問3 (3)", "「ミキが」持っていくもの",
    '<div class="en">What is one thing Miki plans to bring to the aquarium?</div><div class="ch">ア A book.　　イ A camera.　　ウ A map.　　エ A notebook.</div>',
    [
        "<span class='h'>質問の中の語を会話で探す。</span><b>bring</b>（持っていく）は発言20と発言21の2か所にある。",
        "<span class='h'>だれが言ったかを表にする。</span>"
        + table(["発言", "だれ", "持っていくもの"], [["発言20 … bring some snacks", "アイト", "おやつ"], ["発言21 I'll bring my camera", "ミキ", "カメラ"]], ok=1),
        "<span class='h'>質問の主語で決める。</span>質問は <b>Miki</b>。→ イ A camera.",
    ],
    "イ　A camera.",
    oboe=['<span class="en">I\'ll ～.</span>　「（これから）～するつもりだ」']))

H.append(Q(
    "大問3 (4)", "What time ～? には時刻で答える",
    '<div class="en">What time do Miki and Aito plan to meet on Saturday?</div>'
    '<div class="ch">ア At 9 a.m.　　イ At 10 a.m.<br>ウ At the train station.　　エ At the entrance gate of the aquarium.</div>',
    [
        "<span class='h'>答えの形を決める。</span>What time（何時）→ 答えは<b>時刻</b>。場所を答えているウ・エは×。",
        "<span class='h'>会話に出てくる2つの時刻を比べる。</span>"
        + table(["発言", "時刻", "何の時刻？"], [["発言19 How about 10 a.m. at the train station?", "午前10時", "駅で<b>会う</b>時刻"], ["発言20 I'll call you at 9 a.m.", "午前9時", "アイトが<b>電話する</b>時刻"]], ok=0),
        "<span class='h'>決まったか確かめる。</span>発言20 Sounds perfect.（完ぺき）で10時に決まった。",
    ],
    "イ　At 10 a.m.",
    oboe=['<span class="en">How about ～?</span>　「～はどう？」（提案する言い方）'],
    miss="9 a.m. も出てくるのでアを選ぶ。9時は「電話する」時刻で、会う時刻ではない。"))

# ---------------------------------------------------------------- 大問4
H.append("""
<h1 class="dai pb" id="d4">大問4　単語の定義（英語の説明に合う単語）</h1>
<div class="how"><div class="t">単語の定義の解き方</div>
<ol>
<li>説明の英文の<b>最初の名詞</b>（a vehicle・a machine・a food・a place）で、仲間を決める。</li>
<li>残りの説明を条件に区切り、選択肢と表にして○×をつける。</li>
<li><b>全部の条件に○がつくもの</b>を選ぶ。1つの単語だけを見て決めない。</li>
</ol></div>
""")
H.append(Q(
    "大問4 (1)", "条件を表にして比べる",
    '<div class="en">a large vehicle that many people can ride together to travel in the city</div><div class="ch">ア car　　イ bus　　ウ bicycle　　エ motorcycle</div>',
    [
        "<span class='h'>英文を条件に区切る。</span>① a large vehicle（大きな乗り物）　② that many people can ride together（たくさんの人がいっしょに乗れる）　③ to travel in the city（町の中を移動するために）",
        "<span class='h'>選択肢と表で比べる。</span>"
        + table(["選択肢", "①大きい", "②たくさんの人"], [["ア car（自動車）", "△", "×"], ["イ bus（バス）", "○", "○"], ["ウ bicycle（自転車）", "×", "×"], ["エ motorcycle（オートバイ）", "×", "×"]], ok=1, mcols=(1, 2)),
    ],
    "イ　bus",
    oboe=['<span class="en">vehicle</span>　「乗り物」（<b>ヴィー</b>イクル）']))
H.append(Q(
    "大問4 (2)", "何をきれいにするかまで見る",
    '<div class="en">a machine that helps people clean their clothes</div><div class="ch">ア cleaner　　イ dishwasher　　ウ fan　　エ washing machine</div>',
    [
        "<span class='h'>条件に区切る。</span>① a machine（機械）　② that helps people clean <b>their clothes</b>（人が服をきれいにするのを助ける）",
        "<span class='h'>選択肢と表で比べる。</span>"
        + table(["選択肢", "①機械", "②服をきれいにする"], [["ア cleaner（掃除機）", "○", "×（部屋をきれいにする）"], ["イ dishwasher（食器洗い機）", "○", "×（食器）"], ["ウ fan（扇風機）", "○", "×"], ["エ washing machine（洗濯機）", "○", "○"]], ok=3, mcols=(1,)),
    ],
    "エ　washing machine",
    oboe=['<span class="en">clothes</span>　「服」（ク<b>ロウ</b>ズ）'],
    miss="clean という語につられて cleaner を選ぶ。何をきれいにするか（clothes＝服）まで見る。"))
H.append(Q(
    "大問4 (3)", "条件を表にして比べる",
    '<div class="en">a food that is made from milk and can be cut or sliced</div><div class="ch">ア ice cream　　イ bread　　ウ cheese　　エ yogurt</div>',
    [
        "<span class='h'>条件に区切る。</span>① a food（食べ物）　② that is made from milk（牛乳から作られる）　③ can be cut or sliced（切ったり、うすく切ったりできる）",
        "<span class='h'>選択肢と表で比べる。</span>"
        + table(["選択肢", "②牛乳から作る", "③切れる"], [["ア ice cream", "○", "×"], ["イ bread（パン）", "×", "○"], ["ウ cheese（チーズ）", "○", "○"], ["エ yogurt（ヨーグルト）", "○", "×"]], ok=2, mcols=(1, 2)),
    ],
    "ウ　cheese",
    oboe=['<span class="en">be made from ～</span>　「～（原料）から作られる」'],
    kak=kakunin('<span class="en">a fruit that is yellow and long, and monkeys like it</span><br>ア apple　　イ banana　　ウ orange　　エ grape', "イ　banana", "yellow（黄色）・long（長い）の2つの条件がそろうのは banana。")))
H.append(Q(
    "大問4 (4)", "条件を表にして比べる",
    '<div class="en">a place where people borrow and return books</div><div class="ch">ア bookstore　　イ bookmark　　ウ library　　エ museum</div>',
    [
        "<span class='h'>条件に区切る。</span>① a place（場所）　② where people borrow and return books（人が本を借りて返す）",
        "<span class='h'>選択肢と表で比べる。</span>"
        + table(["選択肢", "①場所", "②本を借りて返す"], [["ア bookstore（本屋）", "○", "×（本を買う）"], ["イ bookmark（しおり）", "×", "×"], ["ウ library（図書館）", "○", "○"], ["エ museum（博物館）", "○", "×"]], ok=2, mcols=(1,)),
    ],
    "ウ　library",
    oboe=['<span class="en">borrow</span>（借りる）⇔ <span class="en">return</span>（返す）'],
    miss="book がつく語（bookstore・bookmark）を選ぶ。本を「借りて返す」のは図書館。",
    kak=kakunin('<span class="en">a person who works in a hospital and helps sick people</span><br>ア teacher　　イ nurse　　ウ farmer', "イ　nurse", "a person（人）・hospital（病院）で働く・病気の人を助ける → 看護師。")))

# ---------------------------------------------------------------- 大問5
H.append("""
<h1 class="dai pb" id="d5">大問5　書きかえ（同じ意味の文にする）</h1>
<div class="how"><div class="t">書きかえの解き方</div>
<ol>
<li>上の文と下の文を、語の位置をそろえて並べる。</li>
<li>変わったところ（入れかわった語・なくなった語）に印をつける。</li>
<li>空所の前後の語とセットになる形を考え、意味が同じになるか日本語で確かめる。</li>
</ol></div>
""")
H.append(Q(
    "大問5 (1)", "主語が入れかわったら反対の意味の比較級",
    f'<div class="ins">2つの文がほぼ同じ意味になるように、（　）に入る1語を書きなさい。</div><div class="en">Riding a horse is more difficult than riding a bicycle.<br>Riding a bicycle is {b("　　")} than riding a horse.</div>',
    [
        "<span class='h'>2つの文を並べて、変わったところを見る。</span>"
        + table(["", "主語", "どうだ", "比べる相手"], [
            ["上", "Riding a <b>horse</b><br>馬に乗ること", "more difficult<br>より難しい", "than riding a <b>bicycle</b><br>自転車に乗ること"],
            ["下", "Riding a <b>bicycle</b><br>自転車に乗ること", '<span class="acc">(　　)</span>', "than riding a <b>horse</b><br>馬に乗ること"]])
        + "「馬」と「自転車」の位置が入れかわった。",
        "<span class='h'>意味を同じにするには、反対の語を使う。</span>「馬は自転車より難しい」＝「自転車は馬より<b>簡単だ</b>」。difficult の反対は <b>easy</b>。",
        "<span class='h'>than があるので比較級にする。</span>easy → y を i にかえて er → <b>easier</b>。",
    ],
    "easier",
    oboe=['<span class="en">A is more difficult than B.</span> ＝ <span class="en">B is easier than A.</span>'],
    miss="easyer と書く。y で終わる語は y を i にかえて er（easy → easier、happy → happier）。",
    kak=kakunin('同じ意味になるように1語を書きなさい。<br><span class="en">Tom is older than Ken. ＝ Ken is ( 　　　 ) than Tom.</span>', "younger", "主語が入れかわったので、old の反対の young を比較級にする。")))
H.append(Q(
    "大問5 (2)", "both A and B（AもBも両方）",
    f'<div class="en">Emma enjoys jogging in the morning, and Alex does, too.<br>{b("　　")} Emma and Alex like jogging in the morning.</div>',
    [
        "<span class='h'>2つの文を並べて、変わったところを見る。</span>"
        + table(["", "主語", "どうする"], [
            ["上", "Emma … , and Alex does, too<br>エマは～。アレックスも<b>そうだ</b>", "enjoys jogging"],
            ["下", '<span class="acc">(　　)</span> Emma <b>and</b> Alex<br>エマとアレックス', "like jogging"]])
        + "主語が「エマとアレックスの2人」になった。",
        "<span class='h'>「2人とも」を表す形を思い出す。</span>Emma <b>and</b> Alex の and とセットになるのは <b>both A and B</b>（AとBの両方とも）。"
        + chunks([("Both Emma and Alex", "エマとアレックスの両方とも", "主語", "k"), ("like jogging", "ジョギングが好き", "")]),
        "<span class='h'>大文字を確かめる。</span>文の最初なので <b>Both</b>。",
    ],
    "Both",
    oboe=['<span class="en">both A and B</span>　「AとBの両方とも」（動詞は複数のときの形）'],
    kak=kakunin('同じ意味になるように1語を書きなさい。<br><span class="en">I can play the piano, and my sister can, too.<br>＝ ( 　　　 ) my sister and I can play the piano.</span>', "Both", "both A and B「AとBの両方とも」。文の最初なので大文字。")))
H.append(Q(
    "大問5 (3)", "surprising（驚かせる）と surprised（驚いている）",
    f'<div class="en">It is surprising to hear that Saki won the first prize.<br>We are {b("　　")} to hear that Saki won the first prize.</div>',
    [
        "<span class='h'>2つの文の主語を比べる。</span>"
        + table(["", "主語", "どうだ"], [["上", "It（聞くこと）", "is surprising（驚くべきことだ）"], ["下", "We（私たち＝人）", 'are <span class="acc">(　　)</span>']])
        + "主語が「こと」から「人」に変わった。",
        "<span class='h'>人が主語なら ed の形にする。</span>"
        + table(["形", "意味", "主語になるもの"], [["surprising", "（人を）驚かせるような", "こと・もの"], ["surprised", "（人が）驚いている", "人"]], ok=1),
    ],
    "surprised",
    oboe=['<span class="en">be surprised to ～</span>　「～して驚く」', '人が主語 → <span class="en">surprised</span>、ことが主語 → <span class="en">surprising</span>（excited／exciting なども同じ）'],
    kak=kakunin('同じ意味になるように1語を書きなさい。<br><span class="en">The game was exciting. ＝ We were ( 　　　 ) at the game.</span>', "excited", "主語が We（人）なので ed の形。")))

# ---------------------------------------------------------------- 大問6
H.append("""
<h1 class="dai pb" id="d6">大問6　適語（句）選択（文法）</h1>
<div class="how"><div class="t">文法問題の解き方</div>
<ol>
<li>空所の<b>すぐ前とすぐ後ろ</b>の語を見る。会話の問題は<b>答えの文</b>もヒントになる。</li>
<li>それを手がかりに、使う文法（疑問詞・現在完了・to＋動詞の原形など）を決める。</li>
<li>まちがいの選択肢がなぜ×かも確かめる。</li>
</ol></div>
""")
H.append(Q(
    "大問6 (1)", "How long ～?（どのくらい長く）",
    f'<div class="en">"How {b("　　")} will it take to finish this homework?"<br>"I think it\'ll take me about an hour."</div><div class="ch">ア about　　イ long　　ウ often　　エ soon</div>',
    [
        "<span class='h'>答えの文を見る。</span>答えは <b>about an hour</b>（約1時間）＝時間の<b>長さ</b>。",
        "<span class='h'>時間の長さをたずねる言い方を選ぶ。</span>"
        + table(["疑問詞", "たずねること", "答えの例"], [["How long", "時間の長さ", "about an hour"], ["How often", "回数", "twice a week"], ["How soon", "あとどれくらいで", "in ten minutes"]], ok=0),
    ],
    "イ　long",
    oboe=['<span class="en">How long will it take to ～?</span>　「～するのにどのくらい（時間が）かかりますか」'],
    kak=kakunin('<span class="en">"How ( 　　 ) did you stay in Kyoto?"　"For three days."</span><br>ア long　　イ many　　ウ often', "ア　long", "答えが For three days（3日間）＝期間なので How long。")))
H.append(Q(
    "大問6 (2)", "have gone to ～（行ってしまって今いない）",
    f'<div class="en">My parents {b("　　")} to a school reunion, so I\'m home alone tonight.</div><div class="ch">ア have gone　　イ have been　　ウ go　　エ are</div>',
    [
        "<span class='h'>後ろの文をヒントにする。</span>so I'm home alone tonight＝「だから今夜、私は家でひとりだ」→ 両親は出かけて、<b>今は家にいない</b>。",
        "<span class='h'>「行ってしまって、今いない」を表す形を選ぶ。</span>"
        + table(["形", "意味"], [["have gone to ～", "～へ行ってしまった（今ここにいない）"], ["have been to ～", "～へ行ったことがある（経験）"]], ok=0),
        "<span class='h'>ほかの選択肢。</span>ウ go（ふだん行く）では「今夜ひとり」とつながらない。エ are to ～ は意味が合わない。",
    ],
    "ア　have gone",
    oboe=['<span class="en">have gone to ～</span>　「～へ行ってしまった」', '<span class="en">have been to ～</span>　「～へ行ったことがある」'],
    kak=kakunin('<span class="en">Ken isn\'t here. He ( 　　 ) to the library.</span><br>ア has been　　イ has gone　　ウ go', "イ　has gone", "「ここにいない」＝図書館へ行ってしまった。")))
H.append(Q(
    "大問6 (3)", "decide to ＋ 動詞の原形",
    f'<div class="en">David wants to improve his English skills. He decided {b("　　")} an online course.</div><div class="ch">ア take　　イ taking　　ウ to take　　エ takes</div>',
    [
        "<span class='h'>空所のすぐ前の動詞を見る。</span>decided（decide＝決める の過去形）。",
        "<span class='h'>decide のあとの形を思い出す。</span>decide のあとに動詞を続けるときは <b>to ＋ 動詞の原形</b>。"
        + chunks([("He", "彼は", "主語"), ("decided", "決めた", "動詞"), ("to take", "受けることに", "", "k"), ("an online course", "オンライン講座を", "")])
        + "decide のあとに ～ing の形（イ）は使わない。ア・エのように動詞を2つ直接並べることもできない。",
    ],
    "ウ　to take",
    oboe=['<span class="en">decide to ～</span>　「～することに決める」（want to・hope to も同じ形）'],
    miss="enjoy ～ing と同じように taking を選ぶ。decide のあとは to ～。",
    kak=kakunin('<span class="en">We decided ( 　　 ) to the sea.</span><br>ア go　　イ going　　ウ to go', "ウ　to go", "decide to ～「～することに決める」。")))

# ---------------------------------------------------------------- 大問7
H.append("""
<h1 class="dai pb" id="d7">大問7　並べかえ</h1>
<div class="how"><div class="t">並べかえの解き方</div>
<ol>
<li>日本語を見て、<b>文の骨組み</b>（だれが・どうする／何だ）を先に作る。</li>
<li>残った語を、<b>意味のまとまり</b>にしてから足す。</li>
<li>使った語に印をつけ、全部使ったか・文の最初が大文字かを確かめる。</li>
</ol></div>
""")
H.append(Q(
    "大問7 (1)", "受け身 be moved by ～（～に感動する）",
    '<div class="ins">クレイグはその映画の感動的な結末に心を動かされました。</div><div class="en">Craig ( ア the emotional ending　イ moved　ウ by　エ was ) of the movie.</div>',
    [
        "<span class='h'>骨組みを作る。</span>「クレイグは　心を動かされた」。「～された」は受け身 <b>be動詞 ＋ 過去分詞</b> → <b>Craig was moved</b>（エ・イ）。move＝心を動かす、was moved＝心を動かされた。",
        "<span class='h'>「何に」を by のあとに置く。</span>"
        + chunks([("Craig", "クレイグは", "主語"), ("was moved", "心を動かされた", "受け身", "k"), ("by the emotional ending", "感動的な結末によって", "何に？"), ("of the movie.", "その映画の", "")]),
    ],
    "エ → イ → ウ → ア",
    why="Craig was moved by the emotional ending of the movie.",
    oboe=['<span class="en">be moved by ～</span>　「～に感動する（心を動かされる）」'],
    miss="Craig moved was … のように was を後ろに置く。受け身は be動詞 → 過去分詞の順。",
    kak=kakunin('並べかえなさい。「私はその手紙に感動した。」<br><span class="en">I ( moved / by / was ) the letter.</span>', "I was moved by the letter.", "was moved（感動した）のあとに by ～（～によって）。")))
H.append(Q(
    "大問7 (2)", "What kind of ～?（どんな種類の～）",
    '<div class="ins">健康を維持するためにはどのような運動が最適ですか？</div><div class="en">What ( ア exercise　イ kind　ウ is　エ of ) best for staying healthy?</div>',
    [
        "<span class='h'>「どのような」の形を思い出す。</span>語群に kind（種類）と of がある → <b>What kind of ～</b>＝「どんな種類の～」。",
        "<span class='h'>主語のかたまりを作り、動詞を後ろにつける。</span>「どんな運動<b>が</b>最適ですか」なので、What kind of exercise が主語。そのあとに is。"
        + chunks([("What kind of exercise", "どんな運動が", "主語", "k"), ("is", "～ですか", "動詞"), ("best", "最適", ""), ("for staying healthy?", "健康を保つために", "")]),
    ],
    "イ → エ → ア → ウ",
    why="What kind of exercise is best for staying healthy?",
    oboe=['<span class="en">What kind of ＋ 名詞 ～?</span>　「どんな種類の～？」'],
    kak=kakunin('並べかえなさい。「あなたはどんな種類の音楽が好きですか。」<br><span class="en">( kind / music / of / what ) do you like?</span>', "What kind of music do you like?", "What kind of music のかたまりを先頭に置く。")))
H.append(Q(
    "大問7 (3)", "take good care of ～（～をしっかり世話する）",
    '<div class="ins">友達にもらった犬をしっかり世話すると約束しました。</div><div class="en">I promised to ( ア good　イ the dog　ウ care of　エ take ) that my friend gave me.</div>',
    [
        "<span class='h'>「世話する」の熟語を思い出す。</span><b>take care of ～</b>＝「～を世話する」。to のあとなので take（原形）から始める。",
        "<span class='h'>「しっかり」の good を入れる場所を決める。</span>good は care（世話）の前に置いて「よい世話」→ <b>take good care of ～</b>＝「～をしっかり世話する」。",
        "<span class='h'>of のあとに「何を」を置く。</span>"
        + chunks([("I promised", "私は約束した", ""), ("to take good care of", "しっかり世話することを", "", "k"), ("the dog", "犬を", "", "k"), "←", ("that my friend gave me", "友達が私にくれた", "どんな犬？")]),
    ],
    "エ → ア → ウ → イ",
    why="I promised to take good care of the dog that my friend gave me.",
    oboe=['<span class="en">take good care of ～</span>　「～をしっかり世話する」'],
    miss="good を take の前や the dog の前に置く。good は care の前。",
    kak=kakunin('並べかえなさい。「姉は花をしっかり世話している。」<br><span class="en">My sister takes ( care / good / the flowers / of ).</span>', "My sister takes good care of the flowers.", "takes good care of のあとに the flowers。")))
H.append(Q(
    "大問7 (4)", "make ＋ 人 ＋ 動詞の原形（人に～させる）",
    '<div class="ins">音楽を聴くことで、長い一日の後にリラックスできます。</div><div class="en">Listening to music can ( ア relaxed　イ you　ウ make　エ feel ) after a long day.</div>',
    [
        "<span class='h'>骨組みを作る。</span>主語は Listening to music（音楽を聴くこと）。can のあとは動詞の原形なので make か feel。",
        "<span class='h'>日本語を英語の形に読みかえる。</span>「音楽を聴くことで、リラックスできる」→「音楽を聴くことは、<b>あなたをリラックスした気分にさせる</b>ことができる」。",
        "<span class='h'>make ＋ 人 ＋ 動詞の原形 の順に並べる。</span>"
        + chunks([("Listening to music", "音楽を聴くことは", "主語"), ("can make", "させることができる", "", "k"), ("you", "あなたに", "人"), ("feel relaxed", "リラックスした気分になる", "動詞の原形～")]),
    ],
    "ウ → イ → エ → ア",
    why="Listening to music can make you feel relaxed after a long day.",
    oboe=['<span class="en">make ＋ 人 ＋ 動詞の原形</span>　「人に～させる」', '<span class="en">feel relaxed</span>　「リラックスする」'],
    miss="can feel you relaxed … のように feel を先に置く。「させる」の make を先に置き、人のあとに feel。",
    kak=kakunin('並べかえなさい。「その歌は私を幸せな気分にする。」<br><span class="en">The song ( me / makes / happy / feel ).</span>', "The song makes me feel happy.", "makes ＋ 人(me) ＋ 動詞の原形(feel) ＋ happy。")))

KEY = [
    ("大問1", "(1) イ　(2) ウ　(3) イ　(4) エ　(5) ア　(6) ウ　(7) エ　(8) イ"),
    ("大問2", "(1) ウ　(2) ア　(3) ウ　(4) エ　(5) イ　(6) ア　(7) イ"),
    ("大問3", "(1) エ　(2) ウ　(3) イ　(4) イ"),
    ("大問4", "(1) イ　(2) エ　(3) ウ　(4) ウ"),
    ("大問5", "(1) easier　(2) Both　(3) surprised"),
    ("大問6", "(1) イ　(2) ア　(3) ウ"),
    ("大問7", "(1) エイウア　(2) イエアウ　(3) エアウイ　(4) ウイエア"),
]
finish(H)


def tail():
    return _tail(KEY)
