# -*- coding: utf-8 -*-
"""東京成徳大深谷 2022年度 英語 くわしい解説（再設計版）の中身。
元の問題・選択肢・正解は Gトレ公開版（tokyoseitoku-2022-eigo-kaisetsu-v3.pdf）のまま。"""
from parts import Q, chunks, table, timeline, kakunin, line
from common import b, tagtxt, cover, tail as _tail, finish

H = []
H.append(cover(2022, 33, [
    ("大問1　長文読解（Eメール・ホームステイ先から）　8問", "d1"),
    ("大問2　長文読解（説明文・イルカの能力）　7問", "d2"),
    ("大問3　会話文（チャット・日曜日の予定）　4問", "d3"),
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
<li>設問を読んで、<b>何を答えるのか</b>（いつ・だれ・何・順番など）を決める。</li>
<li>設問の日本語を英語にして、<b>本文で探す英単語</b>を決める。</li>
<li>本文で見つけた文を、<b>意味のまとまり</b>ごとに区切って読む。I・we などが<b>だれ</b>かも確かめる。</li>
<li>選択肢を1つずつ本文と比べる。</li>
</ol></div>
<div class="psg-h">この大問の単語</div>
<table class="voc"><tr><th>単語</th><th>読み方</th><th>意味</th></tr>
<tr><td class="e">look forward to ～ing</td><td>ルック <b>フォー</b>ワード トゥ</td><td>～するのを楽しみにする</td></tr>
<tr><td class="e">weekend</td><td><b>ウィー</b>ケンド</td><td>週末（土曜日と日曜日）</td></tr>
<tr><td class="e">surf</td><td><b>サー</b>フ</td><td>サーフィンをする</td></tr>
<tr><td class="e">program</td><td><b>プロ</b>グラム</td><td>（テレビの）番組</td></tr>
<tr><td class="e">documentary</td><td>ドキュ<b>メン</b>タリー</td><td>ドキュメンタリー（記録番組）</td></tr>
<tr><td class="e">earlier than ～</td><td><b>アー</b>リアー ザン</td><td>～より早く</td></tr>
</table>
<div class="psg-h">本文　<span class="small">（左の番号は文の番号。メールを書いたのはホームステイ先の父マックスで、I＝マックス）</span></div>
""")
P1 = [
    ("はじめの説明", [
        ("前1", "Your homestay parents in Australia / have answered your e-mail about your stay this spring.", "オーストラリアのホームステイ先の両親が、この春の滞在についてのあなた（ケンタ）のメールに返事をくれた。", ""),
    ]),
    ("メール　Welcome!（ようこそ！）　Max Tucker（マックス・タッカー）より", [
        ("文1", "Hello, Kenta. Hope you are doing well.", "こんにちは、ケンタ。元気でいるといいな。", ""),
        ("文2", "Thank you for your e-mail yesterday.", "昨日はメールをありがとう。", ""),
        ("文3", "It was great to find out some information about you.", "君のことが少しわかって、とてもうれしかった。", ""),
        ("文4", "We are looking forward to seeing you ( ① ) homestay next spring.", "来年の春、ホームステイ（①）君に会えるのを楽しみにしています。", "(1)"),
        ("文5", "I will try to answer your questions in your e-mail.", "メールにあった君の質問に答えてみるね。", ""),
        ("文6", "First, at the weekends we often go to the beach.", "まず、週末には私たちはよく海に行きます。", "(2)"),
        ("文7", "Our two children, Jason and Kylie, / love to surf and swim.", "うちの2人の子ども、ジェイソンとカイリーは、サーフィンと水泳が大好きです。", "(3)"),
        ("文8", "I hope you like swimming too.", "君も水泳が好きだといいな。", ""),
        ("文9", "Sometimes we also go to the zoo, theme parks and shopping.", "ときどき動物園やテーマパーク、買い物にも行きます。", ""),
        ("文10", "Please tell us what you like to do in your free time.", "君がひまなときに何をするのが好きか教えてね。", ""),
        ("文11", "Second, we like to watch all kinds of TV programs and movies.", "2つ目に、私たちはあらゆる種類のテレビ番組や映画を見るのが好きです。", "(4)"),
        ("文12", "I like action and adventure movies, / and my wife, Sheila, likes them too.", "私はアクション映画とアドベンチャー映画が好きで、妻のシーラもそれが好きです。", "(4)"),
        ("文13", "Kylie loves ( ② ) animation movies, / even Japanese ones.", "カイリーはアニメ映画（②）が大好きで、日本のアニメ映画でさえ大好きです。", "(4)(5)"),
        ("文14", "Jason watches TV documentaries about travel and animals.", "ジェイソンは旅行や動物についてのテレビのドキュメンタリーを見ます。", "(4)"),
        ("文15", "About your last question, / we all leave home early in the morning.", "最後の質問について。私たちはみんな朝早く家を出ます。", "(6)"),
        ("文16", "I leave home before eight o'clock.", "私は8時前に家を出ます。", "(6)"),
        ("文17", "Both Kylie and Jason leave just after eight to go to school, / but Kylie is always earlier than Jason.", "カイリーとジェイソンはどちらも8時すぐあとに学校へ出かけますが、カイリーはいつもジェイソンより早いです。", "(6)"),
        ("文18", "Sheila leaves after them.", "シーラは2人のあとに出ます。", "(6)"),
        ("文19", "Kylie and Jason will go to school with you / ( ③ ) you stay.", "君が滞在する（③）、カイリーとジェイソンは君といっしょに学校に行きます。", "(7)"),
        ("文20", "We all get home at about five o'clock in the evening.", "私たちはみんな、夕方5時ごろに帰宅します。", ""),
        ("文21", "Sheila gets home before Kylie and Jason.", "シーラはカイリーとジェイソンより前に帰宅します。", "(6)"),
        ("文22", "Jason has club activity / and gets home after Kylie.", "ジェイソンは部活があって、カイリーのあとに帰宅します。", "(6)"),
        ("文23", "Then I get home just after them.", "そして私が2人のすぐあとに帰宅します。", "(6)"),
        ("文24", "We like to have dinner early and then relax.", "私たちは早めに夕食をとって、それからくつろぐのが好きです。", ""),
        ("文25", "I think you get home late from school in Japan. / It will be a big change for you here!", "日本では学校から帰るのがおそいと思う。こちらでは大きな変化になるね！", ""),
        ("文26", "Message us anytime if you have any more questions. Max", "ほかにも質問があったら、いつでもメッセージしてね。マックス", ""),
    ]),
]
for para, ls in P1:
    H.append(f'<div class="para">{para}</div>')
    for no, e, j, t in ls:
        H.append(line(no, e, j, tagtxt(t)))

H.append(Q(
    "大問1 (1)", "on homestay（ホームステイで）",
    f'<div class="en">We are looking forward to seeing you {b("①")} homestay next spring.</div><div class="ch">ア by　　イ for　　ウ from　　エ on</div>',
    [
        "<span class='h'>空所の後ろを見る。</span>空所の後ろは homestay（ホームステイ）。「ホームステイ<b>で</b>（ホームステイ<b>中に</b>）会える」となる語を選ぶ。",
        "<span class='h'>「～中で」を表す前置詞を思い出す。</span>on は「～の上に」のほか、旅行などの「<b>～中で</b>」を表す。例 on a trip（旅行中で）、on vacation（休暇中で）。"
        + chunks([("We are looking forward to", "楽しみにしている", ""), ("seeing you", "君に会うのを", ""), ("on homestay", "ホームステイで", "", "k"), ("next spring", "来春", "")]),
    ],
    "エ　on",
    oboe=['<span class="en">on a trip ／ on (a) homestay</span>　「旅行中で／ホームステイで」', '<span class="en">look forward to ～ing</span>　「～するのを楽しみにする」'],
    kak=kakunin('<span class="en">My father is ( 　　 ) a trip to Kyoto now.</span><br>ア on　　イ by　　ウ from', "ア　on", "on a trip「旅行中で」。父は今、京都へ旅行中です。")))

H.append(Q(
    "大問1 (2)", "weekends（週末）＝ 土曜日と日曜日",
    '<div class="ins">タッカー家の人々はいつ海へ出かけますか。</div><div class="ch">ア next spring　　イ Saturdays and Sundays　　ウ Saturdays only　　エ weekdays</div>',
    [
        "<span class='h'>探す英語を決める。</span>「海へ出かける」＝ go to the <b>beach</b>。文6にある。"
        + chunks([("First,", "まず", ""), ("at the weekends", "週末に", "いつ", "k"), ("we often go", "私たちはよく行く", ""), ("to the beach", "海に", "")]),
        "<span class='h'>weekend を選択肢の言い方に直す。</span>weekend＝週末＝<b>土曜日と日曜日</b> → イ。",
        "<span class='h'>ほかの選択肢。</span>エ weekdays は月〜金曜日（平日）。ア next spring はケンタが来る時期。ウ Saturdays only（土曜日だけ）は日曜日がぬけている。",
    ],
    "イ",
    oboe=['<span class="en">weekend</span>（週末＝土・日）⇔ <span class="en">weekday</span>（平日＝月〜金）'],
    miss="week（週）がつくので weekdays を選ぶ。weekday は平日。"))

H.append(Q(
    "大問1 (3)", "「子どもたち」の好きなこと",
    '<div class="ins">マックスの子供たちは自由な時間に何をしたいと思っていますか。</div>'
    '<div class="ch">ア They like to go shopping and traveling.<br>イ They like to go swimming and surfing.<br>ウ They watch animal and animation movies.<br>エ They watch Japanese movies and television together.</div>',
    [
        "<span class='h'>「子どもたち」を英語にして探す。</span>子どもたち＝ <b>children</b>。文7。"
        + chunks([("Our two children, Jason and Kylie,", "うちの2人の子ども、ジェイソンとカイリーは", "だれ", "k"), ("love to surf and swim", "サーフィンと水泳が大好き", "", "k")]),
        "<span class='h'>選択肢と比べる。</span>サーフィン＋水泳 → <b>イ</b>。ウの動物（ジェイソン）とアニメ（カイリー）は、1人ずつ別々に好きなもので、2人とも好きなことではない。アの買い物は家族で行く所（文9）。",
    ],
    "イ",
    oboe=['<span class="en">love to ～</span>　「～するのが大好きだ」']))

H.append(Q(
    "大問1 (4)", "家族が好きな「映画」を集める",
    '<div class="ins">タッカー家の人々はどのような映画を見るのが好きですか。</div>'
    '<div class="ch">ア Action, adventure, animal, and travel movies.<br>イ Action, animal, animation, and travel movies.<br>ウ Adventure, action, animation, and Japanese movies.<br>エ Adventure, animation, Japanese animation, and action movies.</div>',
    [
        "<span class='h'>文11〜14の「映画（movies）」の話を、人ごとに集める。</span>"
        + table(["だれ", "本文", "好きなもの"], [
            ["マックスとシーラ", "文12 action and adventure <b>movies</b>", "アクション・アドベンチャー映画"],
            ["カイリー", "文13 animation <b>movies</b>, even Japanese ones", "アニメ映画・日本のアニメ映画"],
            ["ジェイソン", "文14 <b>TV documentaries</b> about travel and animals", "テレビ番組（映画ではない）"]]),
        "<span class='h'>ones が何をさすか確かめる。</span>Japanese ones の ones＝animation movies。→ 日本の<b>アニメ</b>映画。",
        "<span class='h'>映画だけを選ぶ。</span>アドベンチャー・アニメ・日本のアニメ・アクション → <b>エ</b>。travel と animal はテレビ番組なのでア・イは×。ウの Japanese movies は日本の映画全部になるので×。",
    ],
    "エ",
    oboe=['<span class="en">ones</span>　前に出た名詞（複数）のくり返しをさける語'],
    miss="travel・animal を映画と考える。ジェイソンが見るのは TV documentaries（テレビの記録番組）。"))

H.append(Q(
    "大問1 (5)", "love ～ing（～するのが大好き）",
    f'<div class="en">Kylie loves {b("②")} animation movies, even Japanese ones.</div><div class="ch">ア watch　　イ watched　　ウ watches　　エ watching</div>',
    [
        "<span class='h'>空所の前の動詞を見る。</span>空所の前に loves（動詞）がある。1つの文に動詞をもう1つそのまま置くことはできない → ア・イ・ウは×。",
        "<span class='h'>「見ること」の形にする。</span>「～すること」は <b>～ing</b> の形（または to ～）。"
        + chunks([("Kylie", "カイリーは", "主語"), ("loves", "大好きだ", "動詞"), ("watching", "見ることが", "", "k"), ("animation movies", "アニメ映画を", "")]),
    ],
    "エ　watching",
    oboe=['<span class="en">love ～ing</span>　「～するのが大好きだ」（love to ～ も同じ意味）'],
    kak=kakunin('<span class="en">My brother likes ( 　　 ) baseball.</span><br>ア play　　イ playing　　ウ plays', "イ　playing", "likes のあとは ～ing（または to ～）。")))

H.append(Q(
    "大問1 (6)", "家を出る順・帰る順を図にする",
    '<div class="ins">朝二番目に家を出るのは誰ですか？また、一番最後に帰宅するのは誰ですか？</div>'
    '<div class="ch">ア 朝：Kylie　夕：Max　　イ 朝：Kylie　夕：Sheila<br>ウ 朝：Max　夕：Jason　　エ 朝：Max　夕：Sheila</div>',
    [
        "<span class='h'>I がだれかを確かめる。</span>メールを書いたのはマックス → 文中の <b>I＝Max</b>。",
        "<span class='h'>朝に家を出る順番を並べる（文16〜18）。</span>I leave before eight（マックスは8時前）／Kylie is always earlier than Jason（カイリーはジェイソンより早い）／Sheila leaves after them（シーラは2人のあと）"
        + timeline([("1番", "Max", False), ("2番", "Kylie", True), ("3番", "Jason", False), ("4番", "Sheila", False)]),
        "<span class='h'>夕方に帰る順番を並べる（文21〜23）。</span>Sheila … before Kylie and Jason／Jason … after Kylie／Then I get home just after them（マックスは2人のすぐあと）"
        + timeline([("1番", "Sheila", False), ("2番", "Kylie", False), ("3番", "Jason", False), ("最後", "Max", True)]),
    ],
    "ア　朝：Kylie　夕：Max",
    oboe=['<span class="en">before ～</span>（～の前に）⇔ <span class="en">after ～</span>（～のあとに）', '<span class="en">A is earlier than B</span>　「AはBより早い」'],
    miss="I（私）がだれかを考えずに読む。このメールの I は書いた人のマックス。"))

H.append(Q(
    "大問1 (7)", "接続詞 when（～するとき）",
    f'<div class="en">Kylie and Jason will go to school with you {b("③")} you stay.</div><div class="ch">ア before　　イ how　　ウ when　　エ where</div>',
    [
        "<span class='h'>空所の前後を見る。</span>"
        + chunks([("Kylie and Jason will go to school with you", "カイリーとジェイソンは君と学校に行く", "主語＋動詞"), ("( ③ )", "", "", "b"), ("you stay", "君が滞在する", "主語＋動詞")])
        + "前も後ろも〈主語＋動詞〉がある。2つの文をつなぐ語が入る。",
        "<span class='h'>意味が通る語を選ぶ。</span>「君が滞在する<b>とき</b>、いっしょに学校に行く」→ <b>when</b>。before だと「滞在する前に」になり、合わない（ケンタがいないのに学校に行くことになる）。",
    ],
    "ウ　when",
    oboe=['<span class="en">～ when 主語 ＋ 動詞 …</span>　「…するとき～」'],
    kak=kakunin('<span class="en">I was watching TV ( 　　 ) my mother came home.</span><br>ア when　　イ how　　ウ what', "ア　when", "「母が帰ってきたとき、テレビを見ていた」。")))

H.append(Q(
    "大問1 (8)", "メール全体の目的から題名を選ぶ",
    '<div class="ins">この文章の題名として最も適切なものを選びなさい。</div>'
    '<div class="ch">ア An e-mail about Australia　　イ E-mailing to Australia<br>ウ Homestay information　　エ What to bring to Australia</div>',
    [
        "<span class='h'>選択肢の意味をつかむ。</span>ア オーストラリアについてのメール　イ オーストラリアにメールを送ること　ウ ホームステイの情報　エ オーストラリアに持っていくもの",
        "<span class='h'>メール全体で何を書いているかまとめる。</span>"
        + table(["文", "書いてあること"], [["文6〜10", "週末のすごし方（海・動物園など）"], ["文11〜14", "家族が好きな映画やテレビ番組"], ["文15〜25", "家を出る時間・帰る時間"]])
        + "どれも、ケンタがホームステイする<b>家族の情報</b> → <b>ウ</b>。",
        "<span class='h'>ほかの選択肢を消す。</span>オーストラリアという国の説明（ア）、メールを送ること（イ）、持ち物（エ）の話はない。",
    ],
    "ウ",
    oboe=['題名は、1つの段落ではなく<b>文章全体</b>の内容を表すものを選ぶ']))

# ---------------------------------------------------------------- 大問2
H.append("""
<h1 class="dai pb" id="d2">大問2　長文読解（説明文・イルカの能力）</h1>
<div class="how"><div class="t">説明文の解き方</div>
<ol>
<li>まず段落ごとの<b>話題</b>をつかむ（❶言葉がわかる ❷超音波 ❸人を助ける ❹水族館）。</li>
<li>空所の問題は、空所の<b>前後の形</b>（as ～ as・ever＋過去分詞など）を見る。</li>
<li>内容の問題は、設問の語（ultrasound・Peru）を本文で探し、その文を区切って読む。</li>
</ol></div>
<div class="psg-h">この大問の単語</div>
<table class="voc"><tr><th>単語</th><th>読み方</th><th>意味</th></tr>
<tr><td class="e">clever / smart</td><td>ク<b>レ</b>ヴァー／ス<b>マー</b>ト</td><td>かしこい</td></tr>
<tr><td class="e">ability</td><td>ア<b>ビ</b>リティ</td><td>能力</td></tr>
<tr><td class="e">marine biologist</td><td>マ<b>リー</b>ン バイ<b>オ</b>ロジスト</td><td>海洋生物学者</td></tr>
<tr><td class="e">ultrasound</td><td><b>ウル</b>トラサウンド</td><td>超音波</td></tr>
<tr><td class="e">in danger</td><td>イン <b>デイ</b>ンジャー</td><td>危険な状態で</td></tr>
<tr><td class="e">drown</td><td>ド<b>ラウ</b>ン</td><td>おぼれる</td></tr>
</table>
<div class="psg-h">本文</div>
""")
P2 = [
    ("第1段落（イルカは言葉がわかる）", [
        ("文1", "The dolphin is a very ( ① ) animal / that lives in the sea around Japan.", "イルカは、日本のまわりの海にすむ、とても（①）動物だ。", "(1)"),
        ("文2", "Many people think that dolphins are very clever and friendly, / but many people don't know about their abilities.", "多くの人はイルカがとてもかしこくて人なつこいと思っているが、その能力について知らない人も多い。", "(1)"),
        ("文3", "A marine biologist found / that dolphins can understand some of our words.", "ある海洋生物学者は、イルカが人間の言葉をいくつか理解できることを発見した。", "(7)"),
        ("文4", "The scientist taught them English words like 'ball' and 'carry' / at an aquarium.", "その科学者は水族館で、イルカに「ボール」や「運ぶ」のような英単語を教えた。", "(7)"),
        ("文5", "Some dolphins understood the words a few days later / and carried the ball.", "数日後、何頭かのイルカは言葉を理解し、ボールを運んだ。", "(7)"),
        ("文6", "So, dolphins are as ( ② ) as dogs.", "だから、イルカは犬と同じくらい（②）。", "(2)"),
        ("文7", "After the news was reported on TV, / many aquariums around the world started dolphin shows / to show how clever they are.", "そのニュースがテレビで報道されたあと、世界中の多くの水族館が、イルカのかしこさを見せるためにイルカショーを始めた。", ""),
    ]),
    ("第2段落（超音波で話す）", [
        ("文8", "Needless to say, dolphins live in the sea.", "言うまでもなく、イルカは海にすんでいる。", ""),
        ("文9", "Another marine biologist said / that they could communicate with each other in the ocean.", "別の海洋生物学者は、イルカは海の中でおたがいに意思を伝え合うことができると言った。", ""),
        ("文10", "They don't have a language, / but they use 'ultrasound' to speak in the silent and dark sea.", "イルカは言語を持っていないが、静かで暗い海の中で話すために「超音波」を使う。", "(3)"),
        ("文11", "They give off ultrasonic waves / when their family or friends are in danger / or want to communicate where food is.", "家族や仲間が危険なとき、または食べ物がある場所を伝えたいとき、イルカは超音波を出す。", "(3)"),
    ]),
    ("第3段落（人を助ける）", [
        ("文12", "Surprisingly, dolphins have helped people.", "おどろくことに、イルカは人を助けてきた。", ""),
        ("文13", "( ③ ) you ever heard such a story?", "あなたは今までにそんな話を聞いた（③）？", "(4)"),
        ("文14", "In Australia, a man was surfing / when a shark attacked him.", "オーストラリアで、ある男の人がサーフィンをしていると、サメがおそってきた。", ""),
        ("文15", "A group of dolphins nearby swam to him / and protected him from the shark.", "近くにいたイルカの群れが彼のところへ泳いできて、サメから守った。", ""),
        ("文16", "The shark was driven away by the dolphins.", "サメはイルカに追い払われた。", ""),
        ("文17", "In Peru, a man was drowning at sea.", "ペルーでは、ある男の人が海でおぼれていた。", "(5)"),
        ("文18", "Suddenly, five dolphins came to the man / and took him to the nearest beach.", "突然、5頭のイルカがその人のところに来て、いちばん近い浜辺まで連れていった。", "(5)"),
        ("文19", "There are a lot of other reports all over the world / that dolphins help people.", "イルカが人を助けたという報告は、ほかにも世界中にたくさんある。", ""),
        ("文20", "Scientists are trying to understand ( ④ ) dolphins help people, / but the mystery is not clear yet.", "科学者はイルカが（④）人を助けるのかを理解しようとしているが、そのなぞはまだはっきりしない。", "(6)"),
    ]),
    ("第4段落（水族館への考え）", [
        ("文21", "These days, many people in foreign countries understand / how smart dolphins are.", "最近、外国の多くの人は、イルカがどれほどかしこいかを理解している。", ""),
        ("文22", "They think aquariums are too small, / and they don't think dolphins are happy.", "彼らは水族館はせますぎると考え、イルカが幸せだとは思っていない。", "(7)"),
        ("文23", "Many people don't want to go to aquariums anymore, / and many aquariums stopped dolphin shows.", "多くの人がもう水族館に行きたがらず、多くの水族館がイルカショーをやめた。", ""),
        ("文24", "They can live longer and better lives in the ocean.", "イルカは海でもっと長く、よい生活を送ることができる。", ""),
    ]),
]
for para, ls in P2:
    H.append(f'<div class="para">{para}</div>')
    for no, e, j, t in ls:
        H.append(line(no, e, j, tagtxt(t)))

H.append(Q(
    "大問2 (1)", "文の流れに合う形容詞を選ぶ",
    f'<div class="en">The dolphin is a very {b("①")} animal that lives in the sea around Japan.</div><div class="ch">ア important　　イ old　　ウ popular　　エ young</div>',
    [
        "<span class='h'>選択肢の意味をつかむ。</span>ア important（大切な）　イ old（年をとった）　ウ popular（人気のある）　エ young（若い）",
        "<span class='h'>すぐあとの文とつなげる。</span>文2。"
        + chunks([("Many people think", "多くの人が思っている", "", "k"), ("that dolphins are very clever and friendly", "イルカはとてもかしこくて人なつこい", "")])
        + "「多くの人がよいと思っている」動物 →「とても<b>人気のある</b>動物」が自然につながる。",
        "<span class='h'>ほかの選択肢を消す。</span>old・young は1頭ごとの年れいのことで、「イルカという動物」全体の説明には使えない。important は、次の文の「多くの人が好んでいる」という内容とつながらない。",
    ],
    "ウ　popular",
    oboe=['<span class="en">popular</span>　「人気のある」（<b>ポ</b>ピュラー）']))

H.append(Q(
    "大問2 (2)", "as ＋ もとの形 ＋ as（～と同じくらい）",
    f'<div class="en">So, dolphins are as {b("②")} as dogs.</div><div class="ch">ア smart　　イ smarter　　ウ smartest　　エ smarting</div>',
    [
        "<span class='h'>空所の前後を見る。</span>空所が <b>as と as</b> にはさまれている。",
        "<span class='h'>as ～ as の間の形を思い出す。</span>as と as の間は、er や est をつけない<b>もとの形</b>（原級）。"
        + chunks([("dolphins are", "イルカは～だ", ""), ("as smart as", "同じくらいかしこい", "", "k"), ("dogs", "犬と", "")]),
    ],
    "ア　smart",
    oboe=['<span class="en">as ～ as …</span>　「…と同じくらい～」（～はもとの形）'],
    miss="dogs と比べているので比較級 smarter を選ぶ。than がないので比較級は使わない。",
    kak=kakunin('<span class="en">Ken is as ( 　　 ) as his father.</span><br>ア tall　　イ taller　　ウ tallest', "ア　tall", "as と as の間はもとの形。")))

H.append(Q(
    "大問2 (3)", "when（～とき）のあとに使う場面がある",
    '<div class="ins">イルカはなぜ ultrasound（超音波）を使うのですか。その理由を選びなさい。</div>'
    '<div class="chj">ア 危険や食料の場所を知らせるため　　イ 自分の居場所を伝えるため<br>ウ 暗い海の中で敵を追い払うため　　エ サメなどの敵から逃げるため</div>',
    [
        "<span class='h'>ultrasound・ultrasonic を本文で探す。</span>第2段落の文10・文11。",
        "<span class='h'>文11を区切って読む。</span>"
        + chunks([("They give off ultrasonic waves", "超音波を出す", ""), ("when their family or friends are in danger", "家族や仲間が危険なとき", "場面①", "k"),
                  ("or want to communicate where food is", "食べ物がある場所を伝えたいとき", "場面②", "k")]),
        "<span class='h'>選択肢と比べる。</span>危険＋食べ物の場所 → <b>ア</b>。ウ（追い払う）・エ（サメ）は第3段落の、イルカが人を助けた別の話。",
    ],
    "ア",
    oboe=['<span class="en">in danger</span>　「危険な状態で」', '<span class="en">give off ～</span>　「～を出す」']))

H.append(Q(
    "大問2 (4)", "Have you ever ＋ 過去分詞 ～?",
    f'<div class="en">{b("③")} you ever heard such a story?</div><div class="ch">ア Are　　イ Did　　ウ Do　　エ Have</div>',
    [
        "<span class='h'>空所の後ろの形を見る。</span>"
        + chunks([("( ③ )", "", "", "b"), ("you", "あなたは", "主語"), ("ever", "今までに", "", "k"), ("heard", "聞いた", "過去分詞", "k"), ("such a story?", "そんな話を", "")])
        + "ever（今までに）と heard（hear の過去分詞）がある。",
        "<span class='h'>経験をたずねる形を思い出す。</span><b>Have you ever ＋ 過去分詞 ～?</b>＝「今までに～したことがありますか」。Did・Do のあとは動詞の原形（hear）になるので、heard とは合わない。",
    ],
    "エ　Have",
    oboe=['<span class="en">Have you ever ＋ 過去分詞 ～?</span>　「今までに～したことがありますか」'],
    kak=kakunin('<span class="en">( 　　 ) you ever visited Kyoto?</span><br>ア Did　　イ Have　　ウ Are', "イ　Have", "ever ＋ 過去分詞 visited なので Have。")))

H.append(Q(
    "大問2 (5)", "「ペルー」を探して、その文を読む",
    '<div class="ins">ペルーでイルカはどのようにして男の人を救ったのですか。</div>'
    '<div class="chj">ア 波を立てて泳ぎやすくした　　イ 近くにいた船まで案内した<br>ウ 近くの浜辺まで連れて行った　　エ 飛び跳ねて緊急事態を知らせた</div>',
    [
        "<span class='h'>Peru を本文で探す。</span>文17 In Peru, a man was drowning at sea.（ペルーで、男の人が海でおぼれていた）",
        "<span class='h'>次の文を意味のまとまりで読む。</span>文18。"
        + chunks([("Suddenly, five dolphins", "突然、5頭のイルカが", ""), ("came to the man", "男の人のところへ来て", ""), ("and took him", "彼を連れていった", "", "k"), ("to the nearest beach", "いちばん近い浜辺へ", "", "k")])
        + "took は take の過去形。take ＋ 人 ＋ to ＋ 場所＝「人を～へ連れていく」。",
        "<span class='h'>選択肢と比べる。</span>→ <b>ウ</b>。イの「船」は本文に出てこない。",
    ],
    "ウ",
    oboe=['<span class="en">take ＋ 人 ＋ to ＋ 場所</span>　「人を（場所）へ連れていく」']))

H.append(Q(
    "大問2 (6)", "why ＋ 主語 ＋ 動詞（なぜ～か）",
    f'<div class="en">Scientists are trying to understand {b("④")} dolphins help people, but the mystery is not clear yet.</div><div class="ch">ア how　　イ when　　ウ where　　エ why</div>',
    [
        "<span class='h'>but のあとをヒントにする。</span>the <b>mystery</b> is not clear yet＝「その<b>なぞ</b>はまだはっきりしない」。",
        "<span class='h'>何が「なぞ」なのかを考える。</span>イルカが人を助けた話（どのように・いつ・どこで）は文14〜19に書いてあり、わかっている。わからないのは「<b>なぜ</b>助けるのか」→ why。"
        + chunks([("Scientists are trying to understand", "科学者は理解しようとしている", ""), ("why", "なぜ", "", "k"), ("dolphins help people", "イルカが人を助けるのか", "主語＋動詞")]),
    ],
    "エ　why",
    oboe=['<span class="en">understand why ＋ 主語 ＋ 動詞</span>　「なぜ～なのかを理解する」'],
    kak=kakunin('<span class="en">I don\'t know ( 　　 ) she was angry.</span>「彼女がなぜ怒っていたのかわからない」<br>ア why　　イ where　　ウ when', "ア　why", "「なぜ」なので why ＋ 主語 ＋ 動詞。")))

H.append(Q(
    "大問2 (7)", "選択肢を1つずつ本文で確かめる",
    '<div class="ins">次の英文の中で、本文の内容に合っているものを1つ選びなさい。</div>'
    '<div class="ch">ア Dolphins are the smartest animals in the world.<br>イ Dolphins cannot understand our words at the moment.<br>ウ A scientist helped dolphins to understand basic human language.<br>'
    'エ Scientists can understand dolphins\' ultrasonic waves.<br>オ Most people think dolphins in aquariums have a happy life.</div>',
    [
        "<span class='h'>選択肢の意味をつかみ、本文のどこを見るか決める。</span>"
        + table(["選択肢", "本文", "○×"], [
            ["ア 世界一かしこい", "文6 as smart as dogs（犬と同じくらい）", "×"],
            ["イ 今は人の言葉がわからない", "文3 can understand some of our words", "×（反対）"],
            ["ウ 科学者が、人の基本的な言葉をわかるよう手助けした", "文4・5 taught them English words … understood the words", "○"],
            ["エ 科学者は超音波がわかる", "文10・11 超音波で話すとだけ書いてある", "×"],
            ["オ 水族館のイルカは幸せだと思う", "文22 they don't think dolphins are happy", "×（反対）"]], ok=2, mcols=(2,)),
    ],
    "ウ",
    oboe=['内容一致は、選択肢ごとに本文の場所を決めて、1つずつ○×をつける'],
    miss="アを選ぶ。本文は「犬と同じくらいかしこい」で、世界一とは言っていない。"))

# ---------------------------------------------------------------- 大問3
H.append("""
<h1 class="dai pb" id="d3">大問3　会話文（チャット）</h1>
<div class="how"><div class="t">会話文の解き方</div>
<ol>
<li>質問の最初の語（Why・Who・What）で、答えの種類（理由・人・何）を決める。</li>
<li>質問の中の語（hiking・Rodney・movie）を会話から探す。</li>
<li>見つけた発言を読み、選択肢の<b>言いかえ</b>（got back＝returned など）を見つける。</li>
</ol></div>
<div class="psg-h">この大問の単語</div>
<table class="voc"><tr><th>単語</th><th>読み方</th><th>意味</th></tr>
<tr><td class="e">lose weight</td><td><b>ルー</b>ズ <b>ウェイ</b>ト</td><td>体重を減らす</td></tr>
<tr><td class="e">indoors</td><td>イン<b>ドー</b>ズ</td><td>室内で</td></tr>
<tr><td class="e">get back</td><td>ゲット <b>バッ</b>ク</td><td>帰ってくる（＝return）</td></tr>
<tr><td class="e">adventure</td><td>アド<b>ヴェン</b>チャー</td><td>冒険</td></tr>
</table>
<div class="psg-h">本文（ミックとリンダのチャット）</div>
""")
for no, e, j, t in [
    ("発言1", "Mick: Hey, how are you? Are you free next Sunday?", "やあ、元気？ 今度の日曜日ひま？", ""),
    ("発言2", "Linda: It's been a long time! What do you want to do?", "ひさしぶり！ 何がしたいの？", ""),
    ("発言3", "Mick: If the weather is good, let's go hiking again. I need to lose some weight!", "天気がよければ、またハイキングに行こう。少し体重を減らさないと！", "(1)"),
    ("発言4", "Linda: I think it's going to rain next weekend. How about something indoors?", "今度の週末は雨になると思う。何か室内ですることはどう？", "(1)"),
    ("発言5", "Mick: No problem. Want to see if there are any good movies playing?", "いいよ。何かいい映画をやっているか見てみる？", ""),
    ("発言6", "Linda: Great idea! Can I invite my friend Rodney along? He just got back from traveling in U.S.A.", "いい考え！ 友達のロドニーもさそっていい？ アメリカ旅行から帰ってきたばかりなの。", "(2)"),
    ("発言7", "Mick: Rodney! He always has great travel stories. Let's meet in the café before the movie and talk. I love his stories.", "ロドニー！ 彼はいつもすごい旅行の話を持ってるよね。映画の前にカフェで会って話そう。彼の話が大好きなんだ。", "(2)"),
    ("発言8", "Linda: He had a bad time on his fishing trip. He'll tell you! What kind of movies are there out now?", "釣り旅行でひどい目にあったんだって。話してくれるよ！ 今どんな映画をやってる？", ""),
    ("発言9", "Mick: An exciting new one is called 'Modern-day Robinson Crusoe'. It's an adventure story about a man who is in danger.", "わくわくする新しいのは『現代のロビンソン・クルーソー』っていうんだ。危険な目にあう男の人の冒険の話だよ。", "(4)"),
    ("発言10", "Linda: That sounds like Rodney! He'll like that. Okay, let's meet on Sunday afternoon and I'll call Rodney.", "ロドニーみたい！ 彼は気に入るよ。じゃあ、日曜日の午後に会おう。私がロドニーに電話するね。", "(3)"),
]:
    H.append(line(no, e, j, tagtxt(t)))

H.append(Q(
    "大問3 (1)", "Why ～? には理由の文を探す",
    '<div class="en">Why does Mick want to go hiking?</div>'
    '<div class="ch">ア Because he doesn\'t like indoors.<br>イ Because he needs some exercise.<br>ウ Because Linda doesn\'t like movies.<br>エ Because the weather is good.</div>',
    [
        "<span class='h'>ミックが hiking と言った発言を探す。</span>発言3。"
        + chunks([("If the weather is good,", "もし天気がよければ", "条件"), ("let's go hiking again.", "またハイキングに行こう", "")])
        + chunks([("I need to lose some weight!", "少し体重を減らさないと！", "理由", "k")]),
        "<span class='h'>選択肢の言いかえを見つける。</span>体重を減らしたい＝<b>運動が必要</b> → イ some exercise（運動）。",
        "<span class='h'>まぎらわしい選択肢を確かめる。</span>エの weather is good は If（もし～なら）がついた<b>条件</b>で、理由ではない。しかも発言4で雨の予報。",
    ],
    "イ",
    oboe=['<span class="en">need to ～</span>　「～する必要がある」', '<span class="en">lose weight</span>　「体重を減らす」'],
    miss="weather is good が本文にあるのでエを選ぶ。If（もし～なら）がついている。"))

H.append(Q(
    "大問3 (2)", "Rodney について書いてある発言を集める",
    '<div class="en">Who is Rodney?</div>'
    '<div class="ch">ア Their friend who just returned.<br>イ Linda\'s friend who loves movies too.<br>ウ Their friend from Australia.<br>エ Mick\'s friend who tells great stories.</div>',
    [
        "<span class='h'>Rodney が出てくる発言を集める。</span>発言6（リンダ）"
        + chunks([("my friend Rodney", "友達のロドニー", "リンダの友達"), ("He just got back", "帰ってきたばかり", "", "k"), ("from traveling in U.S.A.", "アメリカ旅行から", "")])
        + "発言7（ミック）Rodney! He always has great travel stories. → ミックもロドニーを知っている。",
        "<span class='h'>選択肢と比べる。</span>2人とも知っている友達（their friend）で、帰ってきたばかり（got back＝<b>returned</b>）→ <b>ア</b>。オーストラリア（ウ）は会話に出てこない。映画好き（イ）も書いていない。",
    ],
    "ア",
    oboe=['<span class="en">get back ＝ return</span>　「帰ってくる」'],
    kak=kakunin('<span class="en">My father got back from China last week.</span> と同じ意味の文は？<br>ア My father returned from China last week.　イ My father went to China last week.', "ア", "get back＝return「帰ってくる」。")))

H.append(Q(
    "大問3 (3)", "「会う前に」リンダがすること",
    '<div class="en">What will Linda do before they meet on Sunday?</div><div class="ch">ア Call their friend.　　イ Choose a movie.　　ウ Go to the café.　　エ Go traveling.</div>',
    [
        "<span class='h'>リンダの最後の発言を読む。</span>発言10。"
        + chunks([("let's meet on Sunday afternoon", "日曜日の午後に会おう", ""), ("and I'll call Rodney.", "私がロドニーに電話するね", "", "k")]),
        "<span class='h'>選択肢の言いかえを見つける。</span>Rodney＝2人の友達（their friend）→ <b>ア</b>。ウのカフェは、会ってから3人で行く所（発言7）。",
    ],
    "ア",
    oboe=['<span class="en">I\'ll ～.</span>　「（これから）～するね」']))

H.append(Q(
    "大問3 (4)", "映画の説明の文を読む",
    '<div class="en">What kind of movie is Mick interested in?</div>'
    '<div class="ch">ア A film about men in danger.　　イ A film about traveling.<br>ウ A movie about two people in love.　　エ A movie about Robinson Crusoe.</div>',
    [
        "<span class='h'>ミックが映画を説明した発言を読む。</span>発言9。"
        + chunks([("It's an adventure story", "それは冒険の話", ""), ("about a man", "男の人についての", "", "k"), "←", ("who is in danger", "危険な目にあう", "", "k")]),
        "<span class='h'>選択肢と比べる。</span>「危険な目にあう男の人の話」→ <b>ア</b>（film＝movie）。エは題名の一部だが、映画は『<b>現代の</b>ロビンソン・クルーソー』で、ロビンソン・クルーソー本人の話とは書いていない。",
    ],
    "ア",
    why="※ 本文は a man（1人の男の人）、選択肢アは men（複数）ですが、教室で確かめた正解（ア）のままにしています。",
    oboe=['<span class="en">人 ＋ who is in danger</span>　「危険な目にあっている人」']))

# ---------------------------------------------------------------- 大問4
H.append("""
<h1 class="dai pb" id="d4">大問4　単語の定義（英語の説明に合う単語）</h1>
<div class="how"><div class="t">単語の定義の解き方</div>
<ol>
<li>説明の英文の<b>最初の名詞</b>（a building・a season・a part of your head・a thing）で、仲間を決める。</li>
<li>残りの説明を条件に区切り、選択肢と表にして○×をつける。</li>
<li><b>全部の条件に○がつくもの</b>を選ぶ。1つの単語だけを見て決めない。</li>
</ol></div>
""")
H.append(Q(
    "大問4 (1)", "条件を表にして比べる",
    '<div class="en">a building where people make something like food or products</div><div class="ch">ア factory　　イ hospital　　ウ museum　　エ office</div>',
    [
        "<span class='h'>英文を条件に区切る。</span>① a building（建物）　② where people make something like food or products（人が食べ物や製品などを作る）",
        "<span class='h'>選択肢と表で比べる。</span>"
        + table(["選択肢", "①建物", "②物を作る"], [["ア factory（工場）", "○", "○"], ["イ hospital（病院）", "○", "×"], ["ウ museum（博物館）", "○", "×"], ["エ office（事務所）", "○", "×"]], ok=0, mcols=(1, 2))
        + "①は4つとも○。②の make（作る）で1つにしぼる。",
    ],
    "ア　factory",
    oboe=['<span class="en">a building where ～</span>　「～する建物」']))
H.append(Q(
    "大問4 (2)", "最上級 coldest を見落とさない",
    '<div class="en">a season when you feel coldest in Japan</div><div class="ch">ア fall　　イ spring　　ウ summer　　エ winter</div>',
    [
        "<span class='h'>条件に区切る。</span>① a season（季節）　② when you feel coldest in Japan（日本で<b>いちばん</b>寒く感じる）",
        "<span class='h'>選択肢と表で比べる。</span>"
        + table(["選択肢", "①季節", "②いちばん寒い"], [["ア fall（秋）", "○", "×"], ["イ spring（春）", "○", "×"], ["ウ summer（夏）", "○", "×（いちばん暑い）"], ["エ winter（冬）", "○", "○"]], ok=3, mcols=(1,)),
    ],
    "エ　winter",
    oboe=['<span class="en">spring</span>（春）・<span class="en">summer</span>（夏）・<span class="en">fall／autumn</span>（秋）・<span class="en">winter</span>（冬）'],
    kak=kakunin('<span class="en">a season when you feel hottest in Japan</span><br>ア winter　　イ summer　　ウ spring', "イ　summer", "hottest＝いちばん暑い → 夏。")))
H.append(Q(
    "大問4 (3)", "体の部分と動作を結びつける",
    '<div class="en">a part of your head that you hear something with</div><div class="ch">ア ear　　イ eye　　ウ mouth　　エ nose</div>',
    [
        "<span class='h'>条件に区切る。</span>① a part of your head（頭の一部）　② that you hear something with（何かを聞くのに使う）",
        "<span class='h'>選択肢と表で比べる。</span>"
        + table(["選択肢", "①頭の一部", "②聞く（hear）"], [["ア ear（耳）", "○", "○"], ["イ eye（目）", "○", "×（見る）"], ["ウ mouth（口）", "○", "×（話す・食べる）"], ["エ nose（鼻）", "○", "×（においをかぐ）"]], ok=0, mcols=(1,)),
    ],
    "ア　ear",
    oboe=['<span class="en">hear with ～</span>　「～で聞く」']))
H.append(Q(
    "大問4 (4)", "条件を表にして比べる",
    '<div class="en">a thing which shows the time</div><div class="ch">ア air-conditioner　　イ clock　　ウ refrigerator　　エ washing machine</div>',
    [
        "<span class='h'>条件に区切る。</span>① a thing（物）　② which shows the time（時間を示す）",
        "<span class='h'>選択肢と表で比べる。</span>"
        + table(["選択肢", "②時間を示す"], [["ア air-conditioner（エアコン）", "×"], ["イ clock（時計）", "○"], ["ウ refrigerator（冷蔵庫）", "×"], ["エ washing machine（洗濯機）", "×"]], ok=1, mcols=(1,)),
    ],
    "イ　clock",
    oboe=['<span class="en">show the time</span>　「時間を示す」'],
    kak=kakunin('<span class="en">a place where you can see many kinds of animals</span><br>ア zoo　　イ bank　　ウ station', "ア　zoo", "a place（場所）・たくさんの種類の動物が見られる → 動物園。")))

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
    "大問5 (1)", "not any ＝ no（1つも～ない）",
    f'<div class="ins">2つの文がほぼ同じ意味になるように、（　）に入る1語を書きなさい。</div><div class="en">He didn\'t have any money when he wanted to buy something to drink.<br>He had {b("　　")} money when he wanted to buy something to drink.</div>',
    [
        "<span class='h'>2つの文の前半を比べる。</span>上は He <b>didn't</b> have <b>any</b> money（お金を少しも持っていなかった）、下は He had <span class=\"acc\">(　　)</span> money。<b>didn't（否定）がなくなった</b>。",
        "<span class='h'>否定の意味を1語で残す。</span>didn't がなくても「お金がなかった」にするには、money の前に「ゼロ」を表す語を置く。<b>not ～ any ＝ no</b>。"
        + chunks([("He", "彼は", ""), ("had", "持っていた", ""), ("no money", "0のお金を＝お金がなかった", "", "k")]),
    ],
    "no",
    oboe=['<span class="en">not ～ any …</span> ＝ <span class="en">no …</span>　「1つも…ない」'],
    kak=kakunin('同じ意味になるように1語を書きなさい。<br><span class="en">There aren\'t any eggs in the fridge.<br>＝ There are ( 　　　 ) eggs in the fridge.</span>', "no", "aren't any ＝ are no。")))
H.append(Q(
    "大問5 (2)", "文の中の疑問文は「疑問詞 ＋ 主語 ＋ 動詞」",
    f'<div class="en">When does the class start? Do you know?<br>Do you know when the class {b("　　")}?</div>',
    [
        "<span class='h'>2つの文を並べて、変わったところを見る。</span>"
        + table(["", "文"], [["上", "When <b>does</b> the class <b>start</b>?（いつ授業が始まる？）"], ["下", 'Do you know when the class <span class="acc">(　　)</span>?']])
        + "2つの文が1つになり、when のあとの <b>does がなくなった</b>。",
        "<span class='h'>文の中に入った疑問文の語順にする。</span>Do you know のあとに入ると、when のあとは〈主語＋動詞〉のふつうの語順。"
        + chunks([("Do you know", "知っていますか", ""), ("when", "いつ", "疑問詞"), ("the class", "授業が", "主語"), ("starts", "始まるか", "動詞", "k")]),
        "<span class='h'>動詞の形を決める。</span>does がなくなったので、主語 the class（1つ）・現在に合わせて start に s をつける → <b>starts</b>。",
    ],
    "starts",
    oboe=['<span class="en">Do you know ＋ 疑問詞 ＋ 主語 ＋ 動詞?</span>　「～か知っていますか」'],
    miss="start のまま書く。does にあった「3人称単数・現在」の s を動詞につける。",
    kak=kakunin('同じ意味になるように1語を書きなさい。<br><span class="en">Where does she live? Do you know?<br>＝ Do you know where she ( 　　　 )?</span>', "lives", "does がなくなるので live に s をつける。")))
H.append(Q(
    "大問5 (3)", "the way to ～（～への道・行き方）",
    f'<div class="en">How can I get to Fukaya Station?<br>Can you tell me the {b("　　")} to Fukaya Station?</div>',
    [
        "<span class='h'>2つの文の意味を比べる。</span>上「どうすれば深谷駅に行けますか」→ 下「深谷駅への（ ）を教えてくれますか」。",
        "<span class='h'>「行き方・道」を1語で表す。</span>How can I get to ～?（どうやって行くか）を <b>the way to ～</b>（～への行き方）にかえた。"
        + chunks([("Can you tell me", "教えてくれますか", ""), ("the way", "道・行き方", "", "k"), ("to Fukaya Station?", "深谷駅への", "")]),
    ],
    "way",
    oboe=['<span class="en">Can you tell me the way to ～?</span>　「～への行き方を教えてくれますか」']))

# ---------------------------------------------------------------- 大問6
H.append("""
<h1 class="dai pb" id="d6">大問6　適語（句）選択（文法）</h1>
<div class="how"><div class="t">文法問題の解き方</div>
<ol>
<li>空所の<b>前後の語</b>を見る。by（～によって）、A or B（AかB）などがヒントになる。</li>
<li>文の動詞がもうあるかを確かめ、使う文法（受け身・Which・～ing など）を決める。</li>
<li>まちがいの選択肢がなぜ×かも確かめる。</li>
</ol></div>
""")
H.append(Q(
    "大問6 (1)", "受け身 was ＋ 過去分詞 ＋ by ～",
    f'<div class="en">Michael {b("　　")} by many people.</div><div class="ch">ア is loving　　イ loved　　ウ loves　　エ was loved</div>',
    [
        "<span class='h'>空所のあとを見る。</span><b>by many people</b>（多くの人によって）がある → 「～される」受け身の文。",
        "<span class='h'>受け身の形を選ぶ。</span>受け身＝ <b>be動詞 ＋ 過去分詞</b>。選択肢で be動詞＋過去分詞なのは was loved だけ。"
        + chunks([("Michael", "マイケルは", "主語"), ("was loved", "愛された", "受け身", "k"), ("by many people", "多くの人によって", "")]),
        "<span class='h'>ほかの選択肢。</span>イ loved・ウ loves だと「マイケルが（人を）愛した・愛する」になり、by many people とつながらない。",
    ],
    "エ　was loved",
    oboe=['<span class="en">be動詞 ＋ 過去分詞 ＋ by ～</span>　「～によって…される」'],
    kak=kakunin('<span class="en">This song ( 　　 ) by many young people.</span><br>ア is liked　　イ likes　　ウ liking', "ア　is liked", "by ～ があり、歌は「好かれる」→ 受け身。")))
H.append(Q(
    "大問6 (2)", "Which ～ better, A or B?",
    f'<div class="en">{b("　　")} do you like better, soccer or baseball?</div><div class="ch">ア How　　イ What　　ウ Where　　エ Which</div>',
    [
        "<span class='h'>空所のあとを見る。</span>better（よりよく）と、<b>soccer or baseball</b>（サッカーか野球か）がある。→ 2つの中から選ぶ質問。",
        "<span class='h'>2つから選ぶ疑問詞を選ぶ。</span>"
        + chunks([("Which", "どちら", "", "k"), ("do you like better,", "のほうが好きですか", ""), ("soccer or baseball?", "サッカーと野球では", "A or B")]),
    ],
    "エ　Which",
    oboe=['<span class="en">Which ～ better, A or B?</span>　「AとBのどちらが（を）より～？」'],
    kak=kakunin('<span class="en">( 　　 ) is bigger, the sun or the moon?</span><br>ア What　　イ Which　　ウ Who', "イ　Which", "A or B から選ぶので Which。")))
H.append(Q(
    "大問6 (3)", "名詞 ＋ ～ing ＋ 語句（～している…）",
    f'<div class="en">The boy {b("　　")} along the street is my son.</div><div class="ch">ア is running　　イ ran　　ウ running　　エ runs</div>',
    [
        "<span class='h'>文の骨組みを見る。</span>"
        + chunks([("The boy", "その男の子は", "主語"), ("( 　 ) along the street", "通りを？", "説明"), ("is", "です", "動詞", "k"), ("my son", "私の息子", "")])
        + "この文の動詞は is。空所から street までは The boy を説明するまとまり。ア・イ・エを入れると動詞が2つになるので×。",
        "<span class='h'>「走っている男の子」の形にする。</span>名詞のあとに <b>～ing ＋ 語句</b>を置くと「～している（名詞）」。"
        + chunks([("The boy", "その男の子", "", "k"), "←", ("running along the street", "通りを走っている", "どんな男の子？")]),
    ],
    "ウ　running",
    oboe=['<span class="en">名詞 ＋ ～ing ＋ 語句</span>　「～している（名詞）」'],
    kak=kakunin('<span class="en">The girl ( 　　 ) the piano is my sister.</span><br>ア plays　　イ playing　　ウ played', "イ　playing", "文の動詞は is。The girl を playing the piano が説明する。")))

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
    "大問7 (1)", "have to be careful（気をつけなければならない）",
    '<div class="ins">火を使うときには気を付けなければならない。</div><div class="en">You ( ア to　イ be　ウ have　エ careful ) when you use fire.</div>',
    [
        "<span class='h'>「～しなければならない」の形を作る。</span><b>have to ＋ 動詞の原形</b>（ウ・ア）。",
        "<span class='h'>「気をつける」を動詞の形にする。</span>careful（注意深い）は動詞ではないので、be が必要 → <b>be careful</b>（気をつける）。"
        + chunks([("You", "あなたは", "主語"), ("have to", "～しなければならない", "", "k"), ("be careful", "気をつける", "", "k"), ("when you use fire", "火を使うとき", "")]),
    ],
    "ウ → ア → イ → エ",
    why="You have to be careful when you use fire.",
    oboe=['<span class="en">have to be ＋ 形容詞</span>　「～でなければならない」', '<span class="en">be careful</span>　「気をつける」'],
    miss="You have to careful … のように be を忘れる。careful は動詞ではない。",
    kak=kakunin('並べかえなさい。「あなたは静かにしなければならない。」<br><span class="en">You ( be / to / quiet / have ).</span>', "You have to be quiet.", "have to ＋ be ＋ quiet。")))
H.append(Q(
    "大問7 (2)", "～ing が主語（～することは）",
    '<div class="ins">ピアノを弾くことは私にとってとても楽しい。</div><div class="en">( ア the piano　イ a lot of fun　ウ is　エ playing ) for me.</div>',
    [
        "<span class='h'>主語を作る。</span>「ピアノを弾くこと」＝ <b>playing the piano</b>（エ・ア）。～ing で「～すること」になり、主語にできる。",
        "<span class='h'>骨組みを作る。</span>"
        + chunks([("Playing the piano", "ピアノを弾くことは", "主語", "k"), ("is", "～です", "動詞"), ("a lot of fun", "とても楽しい", ""), ("for me", "私にとって", "")])
        + "主語は「1つのこと」なので is。文の最初は大文字（Playing）。",
    ],
    "エ → ア → ウ → イ",
    why="Playing the piano is a lot of fun for me.",
    oboe=['<span class="en">～ing ＋ 語句 ＋ is …</span>　「～することは…だ」'],
    kak=kakunin('並べかえなさい。「本を読むことはおもしろい。」<br><span class="en">( interesting / reading / is / books ).</span>', "Reading books is interesting.", "Reading books が主語。文の最初は大文字。")))
H.append(Q(
    "大問7 (3)", "名詞 ＋ ～ing ＋ 語句（～している…）",
    '<div class="ins">マレーシアでは英語を話す多くの人々に会えるでしょう。</div><div class="en">In Malaysia, you will ( ア many people　イ meet　ウ speaking　エ English ).</div>',
    [
        "<span class='h'>骨組みを作る。</span>「あなたは　会えるでしょう」→ you will <b>meet</b>（イ）。",
        "<span class='h'>「だれに」を置き、説明を後ろにつける。</span>"
        + chunks([("you will meet", "あなたは会うだろう", ""), ("many people", "多くの人々に", "", "k"), "←", ("speaking English", "英語を話している", "どんな人々？")])
        + "speaking English が many people を後ろから説明する。",
    ],
    "イ → ア → ウ → エ",
    why="In Malaysia, you will meet many people speaking English.",
    oboe=['<span class="en">名詞 ＋ ～ing ＋ 語句</span>　「～している（名詞）」'],
    kak=kakunin('並べかえなさい。「公園で走っている犬を見た。」<br><span class="en">I saw ( running / a dog / the park / in ).</span>', "I saw a dog running in the park.", "a dog の後ろに running in the park。")))
H.append(Q(
    "大問7 (4)", "call A B（AをBと呼ぶ）",
    '<div class="ins">私たちは私たちの犬をシロと呼びます。</div><div class="en">We ( ア Shiro　イ our　ウ call　エ dog ).</div>',
    [
        "<span class='h'>骨組みを作る。</span>「私たちは　呼ぶ」→ We <b>call</b>（ウ）。",
        "<span class='h'>「だれを」「何と」の順番を決める。</span><b>call A B</b>＝「AをBと呼ぶ」。「を」の A が先、「と」の B があと。"
        + chunks([("We", "私たちは", "主語"), ("call", "呼ぶ", "動詞"), ("our dog", "私たちの犬を", "A", "k"), ("Shiro", "シロと", "B", "k")]),
    ],
    "ウ → イ → エ → ア",
    why="We call our dog Shiro.",
    oboe=['<span class="en">call A B</span>　「AをBと呼ぶ」', '<span class="en">name A B</span>　「AをBと名づける」'],
    miss="We call Shiro our dog. のように順番を逆にする。「〜を」が先。",
    kak=kakunin('並べかえなさい。「私たちは彼をケンと呼ぶ。」<br><span class="en">We ( Ken / him / call ).</span>', "We call him Ken.", "call ＋ him（A）＋ Ken（B）。")))

KEY = [
    ("大問1", "(1) エ　(2) イ　(3) イ　(4) エ　(5) エ　(6) ア　(7) ウ　(8) ウ"),
    ("大問2", "(1) ウ　(2) ア　(3) ア　(4) エ　(5) ウ　(6) エ　(7) ウ"),
    ("大問3", "(1) イ　(2) ア　(3) ア　(4) ア"),
    ("大問4", "(1) ア　(2) エ　(3) ア　(4) イ"),
    ("大問5", "(1) no　(2) starts　(3) way"),
    ("大問6", "(1) エ　(2) エ　(3) ウ"),
    ("大問7", "(1) ウアイエ　(2) エアウイ　(3) イアウエ　(4) ウイエア"),
]
finish(H)


def tail():
    return _tail(KEY)
