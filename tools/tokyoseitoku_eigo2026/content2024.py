# -*- coding: utf-8 -*-
"""東京成徳大深谷 2024年度 英語 くわしい解説（再設計版）の中身。
元の問題・選択肢・正解は Gトレ公開版（tokyoseitoku-2024-eigo-kaisetsu-v3.pdf）のまま。"""
from parts import Q, chunks, table, timeline, kakunin, line
from common import b, tagtxt, cover, tail as _tail, finish

H = []
H.append(cover(2024, 33, [
    ("大問1　長文読解（Eメール・東京観光の計画）　8問", "d1"),
    ("大問2　長文読解（案内文・スポーツ大会）　7問", "d2"),
    ("大問3　会話文（チャット・修学旅行の計画）　4問", "d3"),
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
<li>設問を読んで、<b>何を答えるのか</b>（最初の計画・理由・提案・今の状態など）を決める。</li>
<li>設問の日本語を英語にして、<b>本文で探す英単語</b>を決める。At first（最初は）・However（しかし）・But（でも）のような<b>合図の語</b>に印をつける。</li>
<li>本文で見つけた文を、<b>意味のまとまり</b>ごとに区切って読む。</li>
<li>選択肢を1つずつ本文と比べる。本文と選択肢で<b>言い方がちがう</b>ことが多い。</li>
</ol></div>
<div class="psg-h">この大問の単語</div>
<table class="voc"><tr><th>単語</th><th>読み方</th><th>意味</th></tr>
<tr><td class="e">at first</td><td>アット <b>ファー</b>スト</td><td>最初は</td></tr>
<tr><td class="e">however</td><td>ハウ<b>エ</b>ヴァー</td><td>しかし</td></tr>
<tr><td class="e">sword</td><td><b>ソー</b>ド</td><td>刀</td></tr>
<tr><td class="e">whole</td><td><b>ホウ</b>ル</td><td>全体の</td></tr>
<tr><td class="e">electronics store</td><td>エレク<b>トロ</b>ニクス ストア</td><td>電気店</td></tr>
<tr><td class="e">amusement park</td><td>ア<b>ミュー</b>ズメント パーク</td><td>遊園地</td></tr>
</table>
<div class="psg-h">本文　<span class="small">（H＝ハルトのメール、E＝エマのメール。解き方の中で「H3」のように使います）</span></div>
""")
P1 = [
    ("はじめの説明", [
        ("前1", "Haruto, a student from Tokyo, / is excited about Emma's visit from France next month.", "東京の生徒ハルトは、来月エマがフランスから来ることにわくわくしている。", ""),
        ("前2", "They are sending emails each other / to plan where to go in Tokyo.", "2人は東京でどこへ行くかを計画するために、メールを送り合っている。", ""),
    ]),
    ("ハルトのメール　件名：Planning Our Tokyo Adventure!（ぼくたちの東京の冒険の計画）", [
        ("H1", "Hi Emma, I hope you're doing well! / I'm excited about your visit to Tokyo next month.", "やあエマ、元気でいるといいな！ 来月君が東京に来るのでわくわくしているよ。", ""),
        ("H2", "I've been thinking a lot / about where we should go.", "どこに行くべきか、ずっとたくさん考えているんだ。", ""),
        ("H3", "At first, I thought about taking you to Tokyo Disneyland.", "最初は、君を東京ディズニーランドに連れていこうと思った。", "(1)"),
        ("H4", "It's fun / with many kinds of rides, shows, and characters.", "たくさんの種類の乗り物やショー、キャラクターがいて楽しいよ。", "(1)"),
        ("H5", "However, I think you've already been to Disneyland Paris / and might want to see something different in Tokyo.", "でも、君はもうパリのディズニーランドに行ったことがあって、東京ではちがうものを見たいかもしれないと思うんだ。", "(2)"),
        ("H6", "So, how about the Tokyo National Museum?", "だから、東京国立博物館はどうかな？", "(3)"),
        ("H7", "It has amazing Japanese art, / samurai swords, and old kimonos.", "そこにはすばらしい日本の美術品や、侍の刀、昔の着物があるよ。", "(3)"),
        ("H8", "We can learn a lot about Japanese history there.", "そこで日本の歴史についてたくさん学べるよ。", "(3)"),
        ("H9", "And also, I have another idea – Tokyo Tower!", "それから、もう1つアイデアがあるんだ。東京タワーだよ！", "(4)"),
        ("H10", "It's a big red tower, / like the Eiffel Tower in your country.", "君の国のエッフェル塔のような、大きな赤い塔なんだ。", "(4)"),
        ("H11", "We can see the whole city from the top / and take great photos.", "てっぺんから町全体が見えて、すてきな写真がとれるよ。", "(4)"),
        ("H12", "I'm not sure which is best. What do you think? / I'm looking forward to hearing from you. Best, Haruto", "どれが一番いいかわからないな。君はどう思う？ 返事を楽しみにしているよ。ハルトより", ""),
    ]),
    ("エマのメール　件名：Re: Planning Our Tokyo Adventure!", [
        ("E1", "Hello Haruto, Thank you for your email! / I'm getting excited about my trip.", "こんにちはハルト、メールをありがとう！ 旅行が楽しみになってきたよ。", ""),
        ("E2", "Disneyland sounds fun, / but, as you think, I've already been to Disneyland in Paris.", "ディズニーランドは楽しそうだけど、あなたが思っているとおり、パリのディズニーランドにはもう行ったことがあるの。", "(2)"),
        ("E3", "The museum and Tokyo Tower sound amazing / and I'd love to visit them.", "博物館と東京タワーはすばらしそうだね。ぜひ行きたいな。", "(7)"),
        ("E4", "But my friend told me about Akihabara.", "でも、友達が秋葉原のことを教えてくれたの。", "(5)"),
        ("E5", "It's famous for anime, manga, and electronics stores.", "そこはアニメやマンガ、電気店で有名なんだって。", "(5)"),
        ("E6", "It would be so cool / to look around all the colorful shops / and buy some anime items!", "色とりどりのお店を全部見て回って、アニメグッズを買えたら、とってもすてきだろうな！", "(6)"),
        ("E7", "However, if you think Tokyo Tower is a better idea, / I'm happy with that too.", "でも、もし東京タワーのほうがいい考えだと思うなら、それでもうれしいよ。", "(7)"),
        ("E8", "We must be moved to see Tokyo from above.", "上から東京をながめたら、きっと感動するね。", ""),
        ("E9", "Let's make a plan that we both will enjoy.", "2人とも楽しめる計画を立てよう。", "(8)"),
        ("E10", "I can't wait to see you in Tokyo! / Let's decide soon. Cheers, Emma", "東京で会うのが待ちきれない！ 早く決めようね。エマより", "(8)"),
    ]),
]
for para, ls in P1:
    H.append(f'<div class="para">{para}</div>')
    for no, e, j, t in ls:
        H.append(line(no, e, j, tagtxt(t)))

H.append(Q(
    "大問1 (1)", "At first（最初は）のあとを読む",
    '<div class="ins">ハルトが最初に考えていた計画は何ですか。</div>'
    '<div class="ch">ア Visiting traditional Japanese shops<br>イ Going to an amusement park<br>ウ Visiting a Japanese temple<br>エ Walking around the streets in Tokyo</div>',
    [
        "<span class='h'>「最初に」を表す英語を探す。</span>最初に＝ <b>At first</b>。ハルトのメールの H3 にある。"
        + chunks([("At first,", "最初は", "合図", "k"), ("I thought about", "～しようと思った", ""), ("taking you", "君を連れていく", ""), ("to Tokyo Disneyland", "東京ディズニーランドに", "", "k")]),
        "<span class='h'>本文の語を選択肢の言い方に直す。</span>H4 によると、ディズニーランドは rides（乗り物）や shows（ショー）がある場所 ＝ <b>amusement park</b>（遊園地）。選択肢に Disneyland という語はないので、言いかえを探す。",
        "<span class='h'>選択肢を確かめる。</span>ア 伝統的な店　ウ お寺　エ 東京の通りを歩く　は、どれも H3 に出てこない。→ <b>イ</b>。",
    ],
    "イ",
    oboe=['<span class="en">at first</span>　「最初は」（あとで考えが変わる合図）', '<span class="en">amusement park</span>　「遊園地」']))

H.append(Q(
    "大問1 (2)", "However（しかし）のあとに理由がある",
    '<div class="ins">ハルトが最初に考えていた計画を変えた理由は何ですか。</div>'
    '<div class="ch">ア Because he thinks Emma is not interested in his plan.<br>イ Because the place is too crowded.<br>'
    'ウ Because Emma likes old kimonos.<br>エ Because he thinks Emma has already visited the place in Paris.</div>',
    [
        "<span class='h'>考えが変わる合図を探す。</span>At first（最初は）のあとに <b>However</b>（しかし）が来ると、考えが変わる。H5。",
        "<span class='h'>H5 を区切って読む。</span>"
        + chunks([("However, I think", "しかし、ぼくは思う", ""), ("you've already been to Disneyland Paris", "君はもうパリのディズニーランドに行ったことがある", "", "k"),
                  ("and might want to see something different", "ちがうものを見たいかもしれない", "")])
        + "have been to ～ ＝「～に行ったことがある」。",
        "<span class='h'>選択肢と比べる。</span>エ「エマがパリのその場所をもう訪れたと思うから」と同じ。イ（混んでいる）・ウ（着物が好き）は本文にない。アの「計画に興味がない」とは書いていない。",
    ],
    "エ",
    oboe=['<span class="en">however</span>　「しかし」（前と反対のことを言う合図）', '<span class="en">have been to ～</span>　「～に行ったことがある」'],
    kak=kakunin('<span class="en">I have ( 　　 ) to Kyoto three times.</span>「京都に3回行ったことがある」<br>ア go　　イ went　　ウ been　　エ going', "ウ　been", "have been to ～「～に行ったことがある」。")))

H.append(Q(
    "大問1 (3)", "It（＝博物館）について書いてある文を集める",
    '<div class="ins">ハルトが東京国立博物館について述べていたことは何ですか。</div>'
    '<div class="ch">ア It displays Japanese art and historical items.<br>イ It\'s the largest museum in Tokyo.<br>ウ It has a lot of modern art collections.<br>エ It\'s famous for anime and manga.</div>',
    [
        "<span class='h'>Tokyo National Museum が出てくる文を探し、そのあとの It の文を読む。</span>H6 のあとの H7・H8 の It と there は博物館のこと。"
        + chunks([("It has", "それ（博物館）にはある", ""), ("amazing Japanese art,", "すばらしい日本の美術品", "", "k"), ("samurai swords, and old kimonos", "侍の刀や昔の着物", "", "k")])
        + chunks([("We can learn a lot", "たくさん学べる", ""), ("about Japanese history", "日本の歴史について", "", "k"), ("there", "そこで", "")]),
        "<span class='h'>選択肢と比べる。</span>日本の美術品 ＋ 歴史の品（刀・着物）→ ア「日本の美術品と歴史的な品を展示している」。イ（いちばん大きい）は書いていない。ウの modern（現代の）は old（昔の）と逆。エのアニメは秋葉原の話。",
    ],
    "ア",
    oboe=['<span class="en">historical</span>　「歴史的な」（history＝歴史）', '<span class="en">display</span>　「展示する」']))

H.append(Q(
    "大問1 (4)", "Tokyo Tower のあとの文を集める",
    '<div class="ins">ハルトによると東京タワーの特別なところは何ですか。</div>'
    '<div class="ch">ア It looks like the Eiffel Tower and you can see city views.<br>イ There are a variety of Japanese art and historical items.<br>'
    'ウ You can learn a lot about its history.<br>エ It has a space for showing good photos.</div>',
    [
        "<span class='h'>Tokyo Tower が出てくる H9 のあとを読む。</span>H10・H11。"
        + chunks([("It's a big red tower,", "大きな赤い塔", ""), ("like the Eiffel Tower", "エッフェル塔のような", "", "k"), ("in your country", "君の国の", "")])
        + chunks([("We can see", "見える", ""), ("the whole city", "町全体が", "", "k"), ("from the top", "てっぺんから", "")]),
        "<span class='h'>選択肢と比べる。</span>「エッフェル塔に似ていて（like）、町の景色が見える」＝ <b>ア</b>。イ・ウは博物館の話。写真は「とれる」と言っているだけで、写真をかざる場所（エ）ではない。",
    ],
    "ア",
    oboe=['<span class="en">like ～</span>　「～のような」', '<span class="en">look like ～</span>　「～に似ている」'],
    miss="写真（photos）の語につられてエを選ぶ。本文は take great photos（写真がとれる）で、写真を見せる場所とは書いていない。"))

H.append(Q(
    "大問1 (5)", "エマの新しい提案は But のあと",
    '<div class="ins">エマが旅行に関して提案したことは何ですか。</div>'
    '<div class="ch">ア Going to an amusement park<br>イ Visiting the historical area of Tokyo<br>ウ Visiting both the museum and Tokyo Tower<br>エ Going to the famous area for anime and electronics</div>',
    [
        "<span class='h'>エマのメールで、ハルトの案にない場所を探す。</span>E3 で博物館と東京タワーに賛成したあと、<b>But</b>（でも）で新しい話が始まる。"
        + chunks([("But my friend told me", "でも友達が教えてくれた", ""), ("about Akihabara.", "秋葉原のことを", "", "k")])
        + chunks([("It's famous for", "～で有名だ", ""), ("anime, manga, and electronics stores", "アニメ・マンガ・電気店", "", "k")]),
        "<span class='h'>選択肢と比べる。</span>秋葉原＝「アニメと電気店で有名な場所」→ <b>エ</b>。ウの博物館と東京タワーはハルトが出した案。",
    ],
    "エ",
    oboe=['<span class="en">be famous for ～</span>　「～で有名だ」'],
    kak=kakunin('<span class="en">This town is famous ( 　　 ) its beautiful lake.</span><br>ア for　　イ in　　ウ at　　エ with', "ア　for", "be famous for ～「～で有名だ」。")))

H.append(Q(
    "大問1 (6)", "エマが秋葉原でしたいこと",
    '<div class="ins">エマが秋葉原に興味を持った理由は何ですか。</div>'
    '<div class="ch">ア Because it has many books with bright colors.<br>イ Because it\'s the center of art and music.<br>ウ Because she wants to buy anime items.<br>エ Because her parents advised her to visit the place.</div>',
    [
        "<span class='h'>秋葉原の説明のあとの文を読む。</span>E6。It would be so cool to ～＝「～したらとてもすてきだろう」。to のあとが、エマがしたいこと。"
        + chunks([("It would be so cool", "とてもすてきだろう", ""), ("to look around all the colorful shops", "色とりどりの店を全部見て回り", "したいこと①"), ("and buy some anime items!", "アニメグッズを買う", "したいこと②", "k")]),
        "<span class='h'>選択肢と比べる。</span>「アニメグッズを買いたいから」＝ <b>ウ</b>。colorful なのは shops（店）で、本（ア）ではない。秋葉原を教えてくれたのは friend（友達）で、親（エ）ではない。",
    ],
    "ウ",
    oboe=['<span class="en">look around ～</span>　「～を見て回る」'],
    miss="colorful につられてアを選ぶ。カラフルなのは shops（店）。"))

H.append(Q(
    "大問1 (7)", "2人のメールの両方に出てくる場所",
    '<div class="ins">ハルトとエマの両方が訪れようと考えている場所はどこですか。</div>'
    '<div class="ch">ア Tokyo Skytree　　イ Tokyo Tower　　ウ Tokyo Adventure　　エ the Eiffel Tower</div>',
    [
        "<span class='h'>2人が行きたい場所を表にする。</span>"
        + table(["場所", "ハルト", "エマ"], [
            ["ディズニーランド", "最初は考えた → やめた（H5）", "もう行った（E2）"],
            ["博物館", "○ 提案（H6）", "○ 行きたい（E3）"],
            ["東京タワー", "○ 提案（H9）", "○ 行きたい（E3・E7）"],
            ["秋葉原", "書いていない", "○ 行きたい（E4）"]], ok=2),
        "<span class='h'>選択肢にある場所を選ぶ。</span>両方に○がつくのは博物館と東京タワー。選択肢にあるのは東京タワー → <b>イ</b>。スカイツリー（ア）は出てこない。Tokyo Adventure（ウ）はメールの件名の言葉。エッフェル塔（エ）はフランスの塔。",
    ],
    "イ",
    oboe=['<span class="en">I\'d love to ～</span>　「ぜひ～したい」（＝ I would love to ～）']))

H.append(Q(
    "大問1 (8)", "計画は「決まった」のか「まだ考え中」か",
    '<div class="ins">メールのやりとりから、旅行の計画は今、どうなっていると考えられますか。</div>'
    '<div class="ch">ア They have decided to visit Tokyo Disneyland.<br>イ They are planning to go to the Tokyo National Museum.<br>'
    'ウ They are thinking about some places, like Tokyo Tower and Akihabara.<br>エ They have decided to visit only Akihabara.</div>',
    [
        "<span class='h'>メールの最後を読む。</span>"
        + chunks([("Let's make a plan", "計画を立てよう", ""), ("that we both will enjoy.", "2人とも楽しめる", "")])
        + chunks([("Let's decide soon.", "早く決めよう", "", "k")])
        + "「早く決めよう」と言っている → <b>まだ決まっていない</b>。",
        "<span class='h'>「決まった」と言っている選択肢を消す。</span>ア・エは have decided（もう決めた）なので×。イは博物館だけで、秋葉原などの話がぬけている。",
        "<span class='h'>残ったウを確かめる。</span>ウ「東京タワーや秋葉原のような、いくつかの場所について考えている」＝ まだ考え中で、本文と合う。",
    ],
    "ウ",
    oboe=['<span class="en">have decided</span>　「（もう）決めた」', '<span class="en">Let\'s decide soon.</span>　「早く決めよう」→ まだ決まっていない']))

# ---------------------------------------------------------------- 大問2
H.append("""
<h1 class="dai pb" id="d2">大問2　長文読解（案内文・スポーツ大会）</h1>
<div class="how"><div class="t">案内文の解き方</div>
<ol>
<li>設問の日本語を英語にする。例：チーム→team、持ってくる→bring</li>
<li>その英語が「説明文」「❖の注意」「スケジュール表」のどこにあるかを探す。</li>
<li>日付は曜日といっしょに、表の数字は<b>何の数か</b>を確かめてから読む。</li>
</ol></div>
<div class="psg-h">この大問の単語</div>
<table class="voc"><tr><th>単語</th><th>読み方</th><th>意味</th></tr>
<tr><td class="e">take part in ～</td><td>テイク <b>パー</b>ト イン</td><td>～に参加する</td></tr>
<tr><td class="e">event</td><td>イ<b>ヴェ</b>ント</td><td>（運動会などの）種目</td></tr>
<tr><td class="e">made of ～</td><td><b>メイ</b>ド オブ</td><td>～で作られた</td></tr>
<tr><td class="e">application</td><td>アプリ<b>ケイ</b>ション</td><td>申し込み</td></tr>
<tr><td class="e">lottery</td><td><b>ロッ</b>タリー</td><td>くじ引き</td></tr>
<tr><td class="e">forget to ～</td><td>フォ<b>ゲッ</b>ト トゥ</td><td>～するのを忘れる</td></tr>
</table>
<div class="psg-h">本文（Oct 2 (Wed)　Seitoku Sports Day!　10月2日（水）成徳スポーツ大会！）</div>
""")
for no, e, j, t in [
    ("文1", "This year, our special school sports day / will take place in the school.", "今年、特別なスポーツ大会が校内で行われます。", ""),
    ("文2", "You can choose ( ① ) sports events / you would like to take part in.", "あなたは参加したいのが（①）スポーツ種目かを選べます。", "(1)"),
    ("文3", "There will be three teams / made of all students in high school grades 1-3.", "高校1〜3年の全生徒で作られた3つのチームがあります。", "(2)"),
    ("文4", "The three teams are Red, White and Blue.", "3つのチームは赤・白・青です。", "(2)"),
    ("文5", "Look at the events in the table below / and choose which ones you want to take part in.", "下の表の種目を見て、どれに参加したいかを選びなさい。", "(3)"),
    ("文6", "You can choose one from each box.", "それぞれの枠から1つ選べます。", "(4)"),
    ("文7", "Color one circle black in each ( ② ).", "それぞれの（②）で丸を1つ黒くぬりなさい。", "(3)(4)"),
    ("文8", "Write your name and class name below.", "下に名前とクラス名を書きなさい。", "(3)"),
    ("文9", "Then, give it to your homeroom teacher / by this Friday.", "それから、今週の金曜日までにそれを担任の先生にわたしなさい。", "(3)(5)"),
]:
    H.append(line(no, e, j, tagtxt(t)))
H.append('<div class="para">Date and Time: Wednesday, October 16（日時：10月16日 水曜日）</div><div class="notice">')
for no, e, j, t in [
    ("❖1", "Choose one event from each box. / Each event will have four teams.", "それぞれの枠から1つの種目を選びなさい。各種目には4チームが出ます。", ""),
    ("❖2", "The number next to the event name / shows how many people are in one team.", "種目名の横の数字は、1チームに何人いるかを表します。", "(6)"),
    ("❖3", "You will need to give this form to your teacher by ( ③ ).", "この用紙を（③）までに先生にわたす必要があります。", "(5)"),
    ("❖4", "If there are more than student applications for an event, / a lottery will be used to choose names for each event.", "ある種目に申し込みが多すぎる場合は、くじ引きで各種目の名前を選びます。", ""),
]:
    H.append(line(no, e, j, tagtxt(t)))
H.append("</div>" + table(
    ["Event（種目）<br>横の数字＝1チームの人数", "1<br>8:55〜10:45", "2<br>10:55〜12:45", "Lunch（昼食）<br>12:45〜1:25", "3<br>1:30〜3:20"], [
        ["Softball（ソフトボール）(10)", "◎", "◎", "", "◎"],
        ["Football（サッカー）(11)", "◎", "◎", "", "◎"],
        ["Basketball（バスケットボール）(5)", "◎", "◎", "", "◎"],
        ["Dodgeball（ドッジボール）(10)", "◎", "◎", "", "◎"]], mcols=(1, 2, 3, 4))
    + '<p class="small">※ 問題用紙では表の◎の位置がわかりにくいため、ここでは各種目の行に◎を3つ並べています。</p><div class="notice">')
for no, e, j, t in [
    ("❖5", "The final places for each event / will be announced on Monday, October 7.", "各種目の最終的な割りふりは10月7日（月）に発表されます。", ""),
    ("❖6", "You will be placed in one of the three color teams / before Sports Day.", "大会の前に、3つの色のチームのどれかに入ります。", ""),
    ("❖7", "You will be given your own special colored T-shirt before Sports Day. / Don't forget to bring it to Sports Day!", "大会の前に、自分専用の色つきTシャツがわたされます。大会にそれを持ってくるのを忘れないで！", "(7)"),
]:
    H.append(line(no, e, j, tagtxt(t)))
H.append("</div>")

H.append(Q(
    "大問2 (1)", "choose which ～（どの～かを選ぶ）",
    f'<div class="en">You can choose {b("①")} sports events you would like to take part in.</div><div class="ch">ア which　　イ who　　ウ when　　エ how</div>',
    [
        "<span class='h'>空所の前後を見る。</span>"
        + chunks([("You can choose", "選べる", ""), ("( ① )", "", "", "b"), ("sports events", "スポーツ種目", "名詞", "k"), ("you would like to take part in", "参加したい", "")])
        + "空所のすぐ後ろが名詞 sports events。",
        "<span class='h'>名詞の前に置ける疑問詞を選ぶ。</span>"
        + table(["語", "意味", "合う？"], [["ア which ＋ 名詞", "どの～", "○ どのスポーツ種目に参加したいか"], ["イ who", "だれ", "× 種目は人ではない"], ["ウ when", "いつ", "×"], ["エ how", "どのように", "×"]], ok=0),
    ],
    "ア　which",
    oboe=['<span class="en">which ＋ 名詞</span>　「どの～」'],
    kak=kakunin('<span class="en">Do you know ( 　　 ) bus goes to the station?</span><br>ア who　　イ which　　ウ when', "イ　which", "which bus「どのバス」。どのバスが駅に行くか知っていますか。")))

H.append(Q(
    "大問2 (2)", "説明文でチームの数を読む",
    '<div class="ins">スポーツ大会に参加するのは何チームですか。</div>'
    '<div class="ch">ア Three teams from each grade<br>イ Three teams from grades 1-3<br>ウ Red, White and Blue teams from each grade<br>エ Four teams from grades 1-3</div>',
    [
        "<span class='h'>team を説明文で探す。</span>文3。"
        + chunks([("There will be three teams", "3つのチームがある", "", "k"), ("made of all students", "全生徒で作られた", ""), ("in high school grades 1-3", "高校1〜3年の", "", "k")])
        + "made of ～ ＝「～で作られた」。",
        "<span class='h'>選択肢を比べる。</span>1〜3年の全員で3チーム → <b>イ</b>。ア・ウの from each grade は「<b>学年ごとに</b>3チーム」（全部で9チーム）になるので×。",
    ],
    "イ",
    why="※ ❖1には Each event will have four teams.（各種目に4チーム）ともあり、エも考えられます。ここでは教室で確かめた正解（イ）のままにしています。",
    oboe=['<span class="en">each grade</span>　「それぞれの学年」', '<span class="en">grades 1-3</span>　「1〜3年」']))

H.append(Q(
    "大問2 (3)", "選んだあとの手順を順番に読む",
    '<div class="ins">参加したい種目を選んだあと、何をする必要がありますか。</div>'
    '<div class="ch">ア To tell your homeroom teacher by this Friday<br>イ To write the name of the event you chose<br>ウ To color all the circles in black<br>エ To give the form to the teacher</div>',
    [
        "<span class='h'>説明文の手順を順番に書き出す。</span>"
        + table(["順番", "英文", "すること"], [
            ["1", "choose which ones you want to take part in（文5）", "種目を選ぶ"],
            ["2", "Color one circle black（文7）", "丸を<b>1つ</b>黒くぬる"],
            ["3", "Write your name and class name（文8）", "名前とクラスを書く"],
            ["4", "give it to your homeroom teacher（文9）", "担任の先生に用紙をわたす"]], ok=3),
        "<span class='h'>選択肢と比べる。</span>文9の it は「この用紙」。用紙をわたす → <b>エ</b>。アは tell（伝える）で、用紙を出すこととちがう。イの種目名は書かない（丸をぬる）。ウの all（全部の丸）は×、ぬるのは1つだけ。",
    ],
    "エ",
    oboe=['<span class="en">give it to ～</span>　「それを～にわたす」']))

H.append(Q(
    "大問2 (4)", "前の文と同じ語を入れる",
    f'<div class="en">You can choose one from each box. Color one circle black in each {b("②")}.</div><div class="ch">ア event　　イ box　　ウ schedule　　エ name and class</div>',
    [
        "<span class='h'>すぐ前の文を見る。</span>文6 You can choose one from <b>each box</b>.（それぞれの枠から1つ選べる）",
        "<span class='h'>同じ言い方をくり返していることに気づく。</span>"
        + table(["", "each のあと", "すること"], [["文6", "each <b>box</b>", "1つ選ぶ"], ["文7", 'each <span class="acc">(　②　)</span>', "丸を1つぬる"]])
        + "「それぞれの枠から1つ選ぶ」→「それぞれの枠の丸を1つぬる」。each のあとは単数の名詞なので、box がそのまま入る。",
    ],
    "イ　box",
    oboe=['<span class="en">each ＋ 単数名詞</span>　「それぞれの～」'],
    kak=kakunin('<span class="en">( 　　 ) student has a locker.</span>「それぞれの生徒がロッカーを持っている」<br>ア All　　イ Each　　ウ Many', "イ　Each", "student（単数）・has なので each。")))

H.append(Q(
    "大問2 (5)", "「今週の金曜日」は何日か計算する",
    f'<div class="ins">文中の {b("③")} に入る最も適切な日にちを選びなさい。</div>'
    '<div class="ch">ア Friday, October 11　　イ Wednesday, October 16<br>ウ Friday, October 4　　エ Wednesday, October 2</div>',
    [
        "<span class='h'>用紙を出すしめきりを本文で探す。</span>文9 give it to your homeroom teacher <b>by this Friday</b>（今週の金曜日までに）。",
        "<span class='h'>案内の日付から「今週の金曜日」を出す。</span>案内の一番上 <b>Oct 2 (Wed)</b>＝10月2日 水曜日。"
        + timeline([("10/2（水）", "案内が出た日", False), ("10/4（金）", "今週の金曜日<br>しめきり", True), ("10/11（金）", "次の週の金曜日", False), ("10/16（水）", "大会の日", False)]),
    ],
    "ウ　Friday, October 4",
    oboe=['<span class="en">by this Friday</span>　「今週の金曜日までに」'],
    miss="大会の日（10月16日）や、次の週の金曜日（10月11日）を選ぶ。案内が出た水曜日から「今週の」金曜日を数える。"))

H.append(Q(
    "大問2 (6)", "数字の意味を確かめてから比べる",
    '<div class="ins">チームの人数が一番多い種目は何ですか。</div><div class="ch">ア dodgeball　　イ football　　ウ softball　　エ basketball</div>',
    [
        "<span class='h'>種目名の横の数字の意味を確かめる。</span>❖2 The number next to the event name shows <b>how many people are in one team</b>.（種目名の横の数字は、1チームの人数を表す）",
        "<span class='h'>数字を比べる。</span>"
        + table(["種目", "1チームの人数"], [["Softball", "10人"], ["Football", "11人"], ["Basketball", "5人"], ["Dodgeball", "10人"]], ok=1, mcols=(1,)),
    ],
    "イ　football",
    oboe=['<span class="en">how many people</span>　「何人」']))

H.append(Q(
    "大問2 (7)", "bring（持ってくる）を探す",
    '<div class="en">What do you have to bring to Sports Day?</div>'
    '<div class="ch">ア Your team color.　　イ Your lunch box.<br>ウ Your team colored T-shirt.　　エ The schedule sheet with your name and class.</div>',
    [
        "<span class='h'>質問の意味をつかむ。</span>have to bring＝持ってこなければならない。「スポーツ大会に何を持ってこなければなりませんか」。",
        "<span class='h'>bring を本文で探す。</span>❖7。"
        + chunks([("You will be given", "わたされる", ""), ("your own special colored T-shirt", "自分専用の色つきTシャツ", "", "k")])
        + chunks([("Don't forget", "忘れないで", ""), ("to bring it", "それを持ってくるのを", "", "k"), ("to Sports Day!", "スポーツ大会に", "")])
        + "it は前の文の T-shirt。",
    ],
    "ウ",
    oboe=['<span class="en">Don\'t forget to ～.</span>　「忘れずに～しなさい」'],
    miss="Lunch が表にあるのでイを選ぶ。表は昼食の時間を書いているだけで、弁当を持ってくるとは書いていない。",
    kak=kakunin('<span class="en">Don\'t forget ( 　　 ) your homework tomorrow.</span><br>ア bring　　イ to bring　　ウ brought', "イ　to bring", "Don't forget to ～「忘れずに～しなさい」。")))

# ---------------------------------------------------------------- 大問3
H.append("""
<h1 class="dai pb" id="d3">大問3　会話文（チャット）</h1>
<div class="how"><div class="t">会話文の解き方</div>
<ol>
<li>質問の最初の語（Why・When・What）で、答えの種類（理由・いつ・何）を決める。</li>
<li>質問の中の語（temple・deer・shopping）を会話から探す。</li>
<li>見つけた発言の<b>すぐ後ろ</b>も読み、選択肢の言いかえを見つける。</li>
</ol></div>
<div class="psg-h">この大問の単語</div>
<table class="voc"><tr><th>単語</th><th>読み方</th><th>意味</th></tr>
<tr><td class="e">pray for ～</td><td>プ<b>レイ</b> フォー</td><td>～を祈る</td></tr>
<tr><td class="e">deer</td><td><b>ディ</b>ア</td><td>鹿（複数も deer）</td></tr>
<tr><td class="e">feed</td><td><b>フィー</b>ド</td><td>えさをあげる</td></tr>
<tr><td class="e">souvenir</td><td>スーヴェ<b>ニ</b>ア</td><td>おみやげ</td></tr>
</table>
<div class="psg-h">本文（メグとコウヘイのチャット。京都・奈良への修学旅行の計画）</div>
""")
for no, e, j, t in [
    ("発言1", "Meg: Have you chosen where you want to go on our school trip to Kyoto and Nara?", "京都と奈良への修学旅行でどこに行きたいか、もう選んだ？", ""),
    ("発言2", "Kohei: I want to go to some temples and shrines. I need to pray for my exams!", "お寺や神社に行きたいな。試験のことをお祈りしないといけないんだ！", "(1)"),
    ("発言3", "Meg: Oh! Me too! Our teacher says we must choose by tomorrow, and Masa and Shin said the two of us can decide without them. They are happy to go anywhere.", "わあ！ 私も！ 先生は明日までに選ばないといけないって。マサとシンは、私たち2人で決めていいって言ってた。2人はどこでもいいんだって。", "(4)"),
    ("発言4", "Kohei: That's okay. What do you want to do?", "それでいいよ。君は何がしたい？", ""),
    ("発言5", "Meg: The first day is in Nara. Why don't we go to Nara Park and see the deer?", "1日目は奈良だね。奈良公園に行って鹿を見ない？", "(2)"),
    ("発言6", "Kohei: We can feed them and get some fun photos. How about in Kyoto on the second day?", "鹿にえさをあげて、楽しい写真がとれるね。2日目の京都はどうする？", "(2)"),
    ("発言7", "Meg: We should go to some famous temples and shrines. I think Kiyomizu is the best.", "有名なお寺や神社に行くべきだね。清水寺が一番だと思う。", ""),
    ("発言8", "Kohei: Nice idea, Meg. Let's go to Kiyomizu temple in the morning.", "いい考えだね、メグ。午前中に清水寺に行こう。", "(3)"),
    ("発言9", "Meg: We can buy some nice souvenirs there too. How about in the afternoon? We could go shopping. I also want to eat some Kyoto food.", "そこですてきなおみやげも買えるね。午後はどうする？ 買い物に行けるね。京都の食べ物も食べたいな。", ""),
    ("発言10", "Kohei: Masa and Shin love eating. Then, after lunch, we can go shopping!", "マサとシンは食べるのが大好きだよ。じゃあ、昼食のあとに買い物に行けるね！", "(3)"),
    ("発言11", "Meg: Hey Kohei! We are doing everything I said! You made me choose everything!", "ちょっとコウヘイ！ 私が言ったことを全部やることになってる！ あなたは私に全部選ばせたのね！", "(4)"),
    ("発言12", "Kohei: If you are happy, we will be happy!", "君がうれしければ、ぼくたちもうれしいよ！", ""),
]:
    H.append(line(no, e, j, tagtxt(t)))

H.append(Q(
    "大問3 (1)", "Why ～? には「理由」の発言を探す",
    '<div class="en">Why does Kohei want to visit a temple or shrine?</div>'
    '<div class="ch">ア Because he wants to study about them.<br>イ Because he wants to do well in his tests.<br>ウ Because he wants to take some photos there.<br>エ Because he wants to go with their teacher.</div>',
    [
        "<span class='h'>質問の意味をつかむ。</span>「なぜコウヘイはお寺か神社に行きたいのですか」。答えは<b>理由</b>。",
        "<span class='h'>コウヘイが temples and shrines と言った発言を探す。</span>発言2。"
        + chunks([("I want to go", "行きたい", ""), ("to some temples and shrines.", "お寺や神社に", "")])
        + chunks([("I need to pray", "お祈りしないといけない", "理由", "k"), ("for my exams!", "試験のことを", "", "k")]),
        "<span class='h'>選択肢の言いかえを見つける。</span>pray for my exams（試験のことを祈る）＝ 試験でよい結果を出したい ＝ イ <b>do well in his tests</b>。exams と tests は同じ「試験」。",
    ],
    "イ",
    oboe=['<span class="en">pray for ～</span>　「～を祈る」', '<span class="en">do well</span>　「うまくいく・よい成績をとる」']))

H.append(Q(
    "大問3 (2)", "鹿の話のあとのコウヘイの発言",
    '<div class="en">Why does Kohei think that seeing the deer in Nara Park is a good idea?</div>'
    '<div class="ch">ア Because they can have lunch there.<br>イ Because they can buy some deer souvenirs there.<br>ウ Because they can take some photos of the deer.<br>エ Because they can eat Kyoto food with the deer.</div>',
    [
        "<span class='h'>鹿（deer）が出てくる発言を探す。</span>発言5でメグが「鹿を見ない？」と言い、すぐあとの発言6でコウヘイが答えている。",
        "<span class='h'>発言6を区切って読む。</span>"
        + chunks([("We can feed them", "鹿にえさをあげられる", ""), ("and get some fun photos.", "楽しい写真がとれる", "", "k")])
        + "them＝the deer（鹿）。",
        "<span class='h'>選択肢と比べる。</span>get some fun photos ＝ take some photos → <b>ウ</b>。イのおみやげは清水寺（発言9）の話、エの京都の食べ物は2日目の話。",
    ],
    "ウ",
    oboe=['<span class="en">get photos ＝ take photos</span>　「写真をとる」'],
    kak=kakunin('<span class="en">Why don\'t we go to the park?</span> の意味として正しいのは？<br>ア なぜ公園に行かないの？　イ 公園に行かない？（行こうよ）', "イ", "Why don't we ～? は「～しませんか」とさそう言い方。")))

H.append(Q(
    "大問3 (3)", "When ～? には「いつ」の言葉を探す",
    '<div class="en">When are the four members going to go shopping?</div>'
    '<div class="ch">ア On the first day in Nara.<br>イ After they visit the deer in Nara Park.<br>ウ Before they go to Kiyomizu Temple.<br>エ After they have lunch in Kyoto.</div>',
    [
        "<span class='h'>go shopping を本文で探す。</span>発言10 Then, <b>after lunch</b>, we can go shopping!（じゃあ、昼食のあとに買い物に行ける）",
        "<span class='h'>「いつ・どこ」の流れを表にする。</span>"
        + table(["日", "場所", "予定"], [["1日目", "奈良", "奈良公園で鹿を見る（発言5）"], ["2日目 午前", "京都", "清水寺（発言8）"], ["2日目 午後", "京都", "昼食 → <b>買い物</b>（発言10）"]], ok=2),
        "<span class='h'>選択肢と比べる。</span>京都で昼食のあと → <b>エ</b>。ウ（清水寺の前）は、清水寺が午前なので逆。",
    ],
    "エ",
    oboe=['<span class="en">after ～</span>（～のあとで）⇔ <span class="en">before ～</span>（～の前に）']))

H.append(Q(
    "大問3 (4)", "メグがおどろいた発言を探す",
    '<div class="en">What surprised Meg about the plan?</div>'
    '<div class="ch">ア The four members will do all her plans.<br>イ She thinks the trip is too short.<br>ウ Kohei doesn\'t like her plans.<br>エ Masa and Shin want to do different things.</div>',
    [
        "<span class='h'>質問の意味をつかむ。</span>「計画について、何がメグをおどろかせましたか」。",
        "<span class='h'>おどろきが出ている発言を探す。</span>Hey Kohei!（ちょっとコウヘイ！）と言っている発言11。"
        + chunks([("We are doing", "私たちはやることになっている", ""), ("everything I said!", "私が言ったこと全部を", "", "k")])
        + chunks([("You made me", "あなたは私に～させた", ""), ("choose everything!", "全部選ぶ", "")]),
        "<span class='h'>4人の計画か確かめる。</span>発言3でマサとシンは They are happy to go anywhere.（どこでもいい）と言っている。→ 4人がメグの案を全部やる ＝ <b>ア</b>。",
    ],
    "ア",
    oboe=['<span class="en">make ＋ 人 ＋ 動詞の原形</span>　「人に～させる」（made me choose＝私に選ばせた）'],
    miss="エを選ぶ。マサとシンは「どこでもいい」と言っていて、ちがうことをしたいとは言っていない。"))

# ---------------------------------------------------------------- 大問4
H.append("""
<h1 class="dai pb" id="d4">大問4　単語の定義（英語の説明に合う単語）</h1>
<div class="how"><div class="t">単語の定義の解き方</div>
<ol>
<li>説明の英文の<b>最初の名詞</b>（a pen・a machine・the month・a tool）で、仲間を決める。</li>
<li>残りの説明を条件に区切り、選択肢と表にして○×をつける。</li>
<li><b>全部の条件に○がつくもの</b>を選ぶ。1つの単語だけを見て決めない。</li>
</ol></div>
""")
H.append(Q(
    "大問4 (1)", "条件を表にして比べる",
    '<div class="en">a pen with bright ink to mark important words</div><div class="ch">ア pencil　　イ highlighter　　ウ eraser　　エ mechanical pencil</div>',
    [
        "<span class='h'>英文を条件に区切る。</span>① a pen（ペン）　② with bright ink（明るいインクの）　③ to mark important words（大事な語に印をつけるための）",
        "<span class='h'>選択肢と表で比べる。</span>"
        + table(["選択肢", "①ペン", "②③明るいインクで印をつける"], [["ア pencil（えんぴつ）", "×", "×"], ["イ highlighter（蛍光ペン）", "○", "○"], ["ウ eraser（消しゴム）", "×", "×"], ["エ mechanical pencil（シャープペンシル）", "×", "×"]], ok=1, mcols=(1, 2)),
    ],
    "イ　highlighter",
    oboe=['<span class="en">highlighter</span>　「蛍光ペン」（<b>ハイ</b>ライター）']))
H.append(Q(
    "大問4 (2)", "条件を表にして比べる",
    '<div class="en">a big machine in the kitchen used to keep food and drinks cold</div><div class="ch">ア oven　　イ microwave　　ウ fridge　　エ dishwasher</div>',
    [
        "<span class='h'>条件に区切る。</span>① a big machine in the kitchen（台所の大きな機械）　② used to keep food and drinks cold（食べ物や飲み物を冷たく保つのに使う）",
        "<span class='h'>選択肢と表で比べる。</span>"
        + table(["選択肢", "①台所の機械", "②冷たく保つ"], [["ア oven（オーブン）", "○", "×（温める）"], ["イ microwave（電子レンジ）", "○", "×（温める）"], ["ウ fridge（冷蔵庫）", "○", "○"], ["エ dishwasher（食器洗い機）", "○", "×"]], ok=2, mcols=(1,)),
        "①は4つとも○。②の cold（冷たい）で1つにしぼる。",
    ],
    "ウ　fridge",
    oboe=['<span class="en">keep ＋ 物 ＋ cold</span>　「物を冷たく保つ」']))
H.append(Q(
    "大問4 (3)", "条件を表にして比べる",
    '<div class="en">the month of the year that has one more day every four years</div><div class="ch">ア April　　イ January　　ウ February　　エ December</div>',
    [
        "<span class='h'>条件に区切る。</span>① the month of the year（1年のうちの月）　② that has one more day（もう1日ある）　③ every four years（4年ごとに）",
        "<span class='h'>「4年に1回、1日ふえる」を日本語で考える。</span>4年に1回の「うるう年」には <b>2月29日</b>がある。",
        "<span class='h'>選択肢と表で比べる。</span>"
        + table(["選択肢", "①月", "②③4年に1回ふえる"], [["ア April（4月）", "○", "×"], ["イ January（1月）", "○", "×"], ["ウ February（2月）", "○", "○ 2月29日"], ["エ December（12月）", "○", "×"]], ok=2, mcols=(1,)),
    ],
    "ウ　February",
    oboe=['<span class="en">every four years</span>　「4年ごとに」'],
    kak=kakunin('<span class="en">the month that comes after March</span><br>ア February　　イ April　　ウ May', "イ　April", "comes after March＝3月のあとに来る月 → 4月。")))
H.append(Q(
    "大問4 (4)", "2つ目の条件で1つにしぼる",
    '<div class="en">a tool with keys for typing, often connected to a computer</div><div class="ch">ア printer　　イ monitor　　ウ mouse　　エ keyboard</div>',
    [
        "<span class='h'>条件に区切る。</span>① a tool with keys for typing（文字を打つキーがある道具）　② often connected to a computer（よくコンピューターにつながれる）",
        "<span class='h'>選択肢と表で比べる。</span>"
        + table(["選択肢", "②コンピューターにつなぐ", "①文字を打つキー"], [["ア printer（プリンター）", "○", "×"], ["イ monitor（画面）", "○", "×"], ["ウ mouse（マウス）", "○", "×"], ["エ keyboard（キーボード）", "○", "○"]], ok=3, mcols=(1, 2)),
        "「コンピューターにつなぐ」だけでは4つとも当てはまる。<b>keys for typing</b> で1つにしぼる。",
    ],
    "エ　keyboard",
    miss="computer の語だけを見て決める。4つともコンピューターにつなぐ物なので、ほかの条件まで見る。",
    kak=kakunin('<span class="en">a room in a house where you cook food</span><br>ア bedroom　　イ kitchen　　ウ bathroom', "イ　kitchen", "a room（部屋）・cook food（料理する）→ 台所。")))

# ---------------------------------------------------------------- 大問5
H.append("""
<h1 class="dai pb" id="d5">大問5　書きかえ（同じ意味の文にする）</h1>
<div class="how"><div class="t">書きかえの解き方</div>
<ol>
<li>上の文と下の文を、語の位置をそろえて並べる。</li>
<li>変わったところ（なくなった語・増えた語）に印をつける。</li>
<li>空所の前後の語とセットになる形を考え、意味が同じになるか日本語で確かめる。</li>
</ol></div>
""")
H.append(Q(
    "大問5 (1)", "your backpack ＝ yours（あなたのもの）",
    f'<div class="ins">2つの文がほぼ同じ意味になるように、（　）に入る1語を書きなさい。</div><div class="en">I have a new backpack for school; where is your backpack?<br>This is my new backpack for school; where is {b("　　")}?</div>',
    [
        "<span class='h'>2つの文の後半を比べる。</span>上は where is <b>your backpack</b>?（あなたのリュックはどこ？）、下は where is <span class=\"acc\">(　　)</span>?。2語の your backpack を<b>1語</b>にする。",
        "<span class='h'>「あなたの＋もの」を1語で表す。</span>"
        + table(["持ち主", "～の", "～のもの"], [["私", "my", "mine"], ["あなた", "your", "yours"], ["彼女", "her", "hers"]], ok=1),
    ],
    "yours",
    oboe=['<span class="en">your ＋ 名詞 ＝ yours</span>（あなたのもの）　<span class="en">my ＋ 名詞 ＝ mine</span>（私のもの）'],
    kak=kakunin('同じ意味になるように1語を書きなさい。<br><span class="en">This is not my pen. It\'s Ken\'s pen.<br>＝ This pen is not ( 　　　 ).</span>', "mine", "my pen（私のペン）＝ mine（私のもの）。")))
H.append(Q(
    "大問5 (2)", "If ～ ＝ 命令文, and ～（…しなさい、そうすれば～）",
    f'<div class="en">If you practice speaking English every day, you will get better at it.<br>Practice speaking English every day, {b("　　")} you will get better at it.</div>',
    [
        "<span class='h'>2つの文を並べて、変わったところを見る。</span>"
        + table(["", "前半", "つなぐ語", "後半"], [
            ["上", "<b>If you</b> practice … every day<br>もし毎日練習すれば", "", "you will get better at it<br>上手になるだろう"],
            ["下", "Practice … every day<br>毎日練習しなさい", '<span class="acc">(　　)</span>', "you will get better at it<br>上手になるだろう"]])
        + "If you が消えて、動詞 Practice で始まる<b>命令文</b>になった。",
        "<span class='h'>命令文のあとにつなぐ語を選ぶ。</span>「練習しなさい。<b>そうすれば</b>上手になる」→ <b>and</b>。",
    ],
    "and",
    oboe=['<span class="en">命令文, and ～.</span>　「…しなさい、そうすれば～」', '<span class="en">命令文, or ～.</span>　「…しなさい、さもないと～」'],
    miss="or を入れる。or は「さもないと（しないと悪いことが起こる）」で、意味が逆になる。",
    kak=kakunin('同じ意味になるように1語を書きなさい。<br><span class="en">If you get up early, you will catch the bus.<br>＝ Get up early, ( 　　　 ) you will catch the bus.</span>', "and", "命令文, and ～「…しなさい、そうすれば～」。")))
H.append(Q(
    "大問5 (3)", "for two years ＝ two years ago",
    f'<div class="en">I have lived in this city for two years since my dad\'s job brought us here.<br>I moved to this city two years {b("　　")} for my dad\'s job, and we still live here.</div>',
    [
        "<span class='h'>2つの文の「時」の部分を比べる。</span>"
        + table(["", "動詞", "時"], [["上", "have lived（ずっと住んでいる）", "for two years（2年間）"], ["下", "moved（引っ越した）", 'two years <span class="acc">(　　)</span>']]),
        "<span class='h'>年表で意味をそろえる。</span>"
        + timeline([("2年前", "この町に<br>引っ越した（moved）", True), ("今", "まだ住んでいる<br>（still live here）", False)])
        + "「2年間住んでいる」＝「2年<b>前</b>に引っ越してきた」。「今から～前」は <b>ago</b>。",
    ],
    "ago",
    oboe=['<span class="en">have lived ～ for ○ years</span>　「○年間ずっと住んでいる」', '<span class="en">○ years ago</span>　「○年前」'],
    miss="before を入れる。「今から2年前」は two years ago。",
    kak=kakunin('同じ意味になるように1語を書きなさい。<br><span class="en">I have had this dog for three years.<br>＝ I got this dog three years ( 　　　 ).</span>', "ago", "「3年間飼っている」＝「3年前に手に入れた」。")))

# ---------------------------------------------------------------- 大問6
H.append("""
<h1 class="dai pb" id="d6">大問6　適語（句）選択（文法）</h1>
<div class="how"><div class="t">文法問題の解き方</div>
<ol>
<li><b>主語</b>と、空所の<b>すぐ前の語</b>を見る。by ～・every morning などの手がかりも見る。</li>
<li>それを手がかりに、使う文法（受け身・～ing・最上級など）を決める。</li>
<li>まちがいの選択肢がなぜ×かも確かめる。</li>
</ol></div>
""")
H.append(Q(
    "大問6 (1)", "受け身 is ＋ 過去分詞（～される）",
    f'<div class="en">Every morning, the daily schedule {b("　　")} aloud by the teacher.</div><div class="ch">ア is reading　　イ reads　　ウ is read　　エ read</div>',
    [
        "<span class='h'>主語と動作の関係を考える。</span>"
        + chunks([("the daily schedule", "その日の予定は", "主語"), ("( 　 )", "", "", "b"), ("aloud", "声に出して", ""), ("by the teacher", "先生によって", "", "k")])
        + "予定表が「読む」のではなく、先生に「<b>読まれる</b>」。by the teacher（先生によって）もヒント。",
        "<span class='h'>受け身の形を選ぶ。</span>受け身＝ <b>be動詞 ＋ 過去分詞</b>。read の過去分詞は read（つづりは同じ、発音は「レッド」）。every morning（毎朝）なので現在 → <b>is read</b>。",
        "<span class='h'>ほかの選択肢。</span>ア is reading（読んでいる）・イ reads（読む）は、予定表が読むことになり×。エ read だけでは受け身にならない。",
    ],
    "ウ　is read",
    oboe=['<span class="en">be動詞 ＋ 過去分詞 ＋ by ～</span>　「～によって…される」'],
    kak=kakunin('<span class="en">This room ( 　　 ) by the students every day.</span><br>ア cleans　　イ is cleaned　　ウ is cleaning', "イ　is cleaned", "部屋は生徒によって「そうじされる」→ 受け身。")))
H.append(Q(
    "大問6 (2)", "enjoy ～ing（～して楽しむ）",
    f'<div class="en">We enjoyed {b("　　")} a picnic in the park last weekend.</div><div class="ch">ア have　　イ having　　ウ had　　エ to have</div>',
    [
        "<span class='h'>空所のすぐ前の動詞を見る。</span>enjoyed（enjoy の過去形）。",
        "<span class='h'>enjoy のあとの形を決める。</span>enjoy のあとに動詞を続けるときは <b>～ing</b> の形。to ～ の形（エ）は使わない。"
        + chunks([("We", "私たちは", "主語"), ("enjoyed", "楽しんだ", "動詞"), ("having a picnic", "ピクニックをすることを", "", "k"), ("in the park", "公園で", ""), ("last weekend", "先週末", "")]),
    ],
    "イ　having",
    oboe=['<span class="en">enjoy ～ing</span>　「～して楽しむ」（finish ～ing も同じ）'],
    kak=kakunin('<span class="en">I finished ( 　　 ) my homework.</span><br>ア do　　イ doing　　ウ to do', "イ　doing", "finish のあとも ～ing。")))
H.append(Q(
    "大問6 (3)", "最上級 ＋ of ＋ 複数（～の中で）",
    f'<div class="en">Many students find English the most interesting {b("　　")} all school subjects.</div><div class="ch">ア at　　イ in　　ウ into　　エ of</div>',
    [
        "<span class='h'>最上級の文だと気づく。</span>the most interesting＝「いちばんおもしろい」（最上級）。空所には「～の中で」が入る。",
        "<span class='h'>of か in かを、後ろの語で決める。</span>"
        + table(["後ろの語", "使う語", "例"], [["仲間の集まり（all ～・数）", "of", "of all school subjects ／ of the three"], ["場所・グループ", "in", "in Japan ／ in my class"]], ok=0)
        + "all school subjects（全部の教科）は仲間の集まり → <b>of</b>。",
    ],
    "エ　of",
    oboe=['<span class="en">the ＋ 最上級 ＋ of all ～</span>　「すべての～の中でいちばん…」（場所・グループなら in）'],
    kak=kakunin('<span class="en">Tom is the tallest ( 　　 ) the three.</span><br>ア in　　イ of　　ウ at', "イ　of", "the three（3人）は数なので of。")))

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
    "大問7 (1)", "want ＋ 人 ＋ to ～（人に～してほしい）",
    '<div class="ins">数学は、私にとって難しいので、あなたに助けてもらいたい。</div><div class="en">Math is hard for me, and I ( ア help　イ to　ウ you　エ want ) me.</div>',
    [
        "<span class='h'>骨組みを作る。</span>「私は　～してほしい」→ <b>I want</b>（エ）。",
        "<span class='h'>「あなたに助けてほしい」の形を作る。</span><b>want ＋ 人 ＋ to ＋ 動詞の原形</b>＝「人に～してほしい」。"
        + chunks([("I", "私は", "主語"), ("want", "～してほしい", "動詞", "k"), ("you", "あなたに", "人"), ("to help", "助けることを", "to ＋ 原形"), ("me.", "私を", "")]),
    ],
    "エ → ウ → イ → ア",
    why="Math is hard for me, and I want you to help me.",
    oboe=['<span class="en">want ＋ 人 ＋ to ～</span>　「人に～してほしい」'],
    miss="I want to help you me. のように to help を先に置く。「人」は want のすぐあと。",
    kak=kakunin('並べかえなさい。「私は兄に駅に来てほしい。」<br><span class="en">I ( to / want / come / my brother ) to the station.</span>', "I want my brother to come to the station.", "want ＋ 人(my brother) ＋ to come。")))
H.append(Q(
    "大問7 (2)", "give ＋ もの ＋ to ＋ 人",
    '<div class="ins">妹の誕生日に、私は彼女にプレゼントをあげました。</div><div class="en">For her birthday, I ( ア gave　イ my sister　ウ to　エ a present ).</div>',
    [
        "<span class='h'>骨組みを作る。</span>「私は　あげた」→ <b>I gave</b>（ア）。",
        "<span class='h'>「何を」「だれに」の順番を決める。</span>語群に <b>to</b> がある → <b>give ＋ もの ＋ to ＋ 人</b> の形。"
        + chunks([("I", "私は", "主語"), ("gave", "あげた", "動詞"), ("a present", "プレゼントを", "もの", "k"), ("to my sister", "妹に", "to ＋ 人", "k")]),
    ],
    "ア → エ → ウ → イ",
    why="For her birthday, I gave a present to my sister.",
    oboe=['<span class="en">give ＋ もの ＋ to ＋ 人</span> ＝ <span class="en">give ＋ 人 ＋ もの</span>　「人にものをあげる」'],
    miss="I gave my sister to a present. のように to の位置をまちがえる。to のあとは「人」。",
    kak=kakunin('並べかえなさい。「私は彼に本を見せた。」<br><span class="en">I ( to / showed / him / a book ).</span>', "I showed a book to him.", "show ＋ もの ＋ to ＋ 人。")))
H.append(Q(
    "大問7 (3)", "人 ＋ who ＋ 動詞（～する人）",
    '<div class="ins">私には、毎朝犬を散歩させている友達がいます。</div><div class="en">I have a ( ア walks　イ her dog　ウ friend　エ who ) every morning.</div>',
    [
        "<span class='h'>骨組みを作る。</span>「私には　友達がいる」→ I have a <b>friend</b>（ウ）。",
        "<span class='h'>who で friend に説明をつなぐ。</span>who は「人」を後ろから説明するときのつなぎの語。who のすぐあとに動詞を置く。"
        + chunks([("I have", "私にはいる", ""), ("a friend", "友達が", "", "k"), "←", ("who walks her dog", "犬を散歩させる", "どんな友達？"), ("every morning", "毎朝", "")])
        + "friend は1人なので walks に s がついている。",
    ],
    "ウ → エ → ア → イ",
    why="I have a friend who walks her dog every morning.",
    oboe=['<span class="en">人 ＋ who ＋ 動詞 ～</span>　「～する人」', '<span class="en">walk ＋ 犬</span>　「犬を散歩させる」'],
    kak=kakunin('並べかえなさい。「私にはフランス語を話すおじがいる。」<br><span class="en">I have an ( speaks / who / uncle ) French.</span>', "I have an uncle who speaks French.", "an uncle の後ろに who speaks French。")))
H.append(Q(
    "大問7 (4)", "much ＋ 比較級（ずっと～）",
    '<div class="ins">私の新しいスマホは、前のものよりずっとよい。</div><div class="en">My new smartphone ( ア than　イ much　ウ works　エ better ) my old one.</div>',
    [
        "<span class='h'>骨組みを作る。</span>主語 My new smartphone のあとに動詞が必要 → <b>works</b>（動く）。「よい」を「<b>よく動く</b>」と読みかえる。",
        "<span class='h'>「ずっとよく ～より」を並べる。</span>better は well（よく）の比較級。「ずっと」の <b>much は比較級の前</b>に置く。"
        + chunks([("My new smartphone", "新しいスマホは", "主語"), ("works", "動く", "動詞"), ("much better", "ずっとよく", "", "k"), ("than my old one", "前のものより", "")]),
    ],
    "ウ → イ → エ → ア",
    why="My new smartphone works much better than my old one.",
    oboe=['<span class="en">much ＋ 比較級 ＋ than ～</span>　「～よりずっと…」'],
    miss="better much のように much を後ろに置く。much は比較級の前。",
    kak=kakunin('並べかえなさい。「この箱はあの箱よりずっと重い。」<br><span class="en">This box is ( heavier / than / much ) that one.</span>', "This box is much heavier than that one.", "much heavier than ～。")))

KEY = [
    ("大問1", "(1) イ　(2) エ　(3) ア　(4) ア　(5) エ　(6) ウ　(7) イ　(8) ウ"),
    ("大問2", "(1) ア　(2) イ　(3) エ　(4) イ　(5) ウ　(6) イ　(7) ウ"),
    ("大問3", "(1) イ　(2) ウ　(3) エ　(4) ア"),
    ("大問4", "(1) イ　(2) ウ　(3) ウ　(4) エ"),
    ("大問5", "(1) yours　(2) and　(3) ago"),
    ("大問6", "(1) ウ　(2) イ　(3) エ"),
    ("大問7", "(1) エウイア　(2) アエウイ　(3) ウエアイ　(4) ウイエア"),
]
finish(H)


def tail():
    return _tail(KEY)
