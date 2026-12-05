# -*- coding: utf-8 -*-
"""東京成徳大深谷 2023年度 英語 くわしい解説（再設計版）の中身。
元の問題・選択肢・正解は Gトレ公開版（tokyoseitoku-2023-eigo-kaisetsu-v3.pdf）のまま。"""
from parts import Q, chunks, table, timeline, kakunin, line
from common import b, tagtxt, cover, tail as _tail, finish

H = []
H.append(cover(2023, 33, [
    ("大問1　長文読解（メッセージ・10代と携帯電話）　8問", "d1"),
    ("大問2　長文読解（案内文・奈良への修学旅行）　7問", "d2"),
    ("大問3　会話文（チャット・ホームステイ先）　4問", "d3"),
    ("大問4　単語の定義（英語の説明に合う単語）　4問", "d4"),
    ("大問5　書きかえ（同じ意味の文にする）　3問", "d5"),
    ("大問6　適語（句）選択（文法）　3問", "d6"),
    ("大問7　並べかえ　4問", "d7"),
]))

# ---------------------------------------------------------------- 大問1
H.append("""
<h1 class="dai pb" id="d1">大問1　長文読解（メッセージ）</h1>
<div class="how"><div class="t">長文問題の解き方の流れ（大問1・2で使う）</div>
<ol>
<li>設問を読んで、<b>何を答えるのか</b>（お願い・時間・ちがい・理由など）を決める。</li>
<li>設問の日本語を英語にして、<b>本文で探す英単語</b>を決める。</li>
<li>本文で見つけた文を、<b>意味のまとまり</b>ごとに区切って読む。<b>だれのこと</b>か（主語）も確かめる。</li>
<li>選択肢を1つずつ本文と比べる。</li>
</ol></div>
<div class="psg-h">この大問の単語</div>
<table class="voc"><tr><th>単語</th><th>読み方</th><th>意味</th></tr>
<tr><td class="e">strict</td><td>スト<b>リ</b>クト</td><td>厳しい</td></tr>
<tr><td class="e">allow</td><td>ア<b>ラウ</b></td><td>許可する</td></tr>
<tr><td class="e">on the other hand</td><td>オン ジ <b>アザー</b> ハンド</td><td>その一方で</td></tr>
<tr><td class="e">cram school</td><td>ク<b>ラム</b> スクール</td><td>塾</td></tr>
<tr><td class="e">improve</td><td>イン<b>プルー</b>ヴ</td><td>上達させる</td></tr>
<tr><td class="e">trouble</td><td><b>トラ</b>ブル</td><td>面倒・困ったこと</td></tr>
</table>
<div class="psg-h">本文　<span class="small">（K＝ケイコのメッセージ、Y＝ユイの返信。解き方の中で「K5」のように使います）</span></div>
""")
P1 = [
    ("はじめの説明", [
        ("前1", "Your teacher asked you / to think about information for a debate class next week.", "先生はあなたに、来週の討論の授業のための情報を考えるように言った。", ""),
        ("前2", "You sent a message / to a Japanese friend who is on a homestay in the U.K.", "あなたは、イギリスでホームステイしている日本人の友達にメッセージを送った。", ""),
    ]),
    ("ケイコのメッセージ（14:56）", [
        ("K1", "Hey, Yui. How is school and homestay in England?", "ねえ、ユイ。イギリスでの学校とホームステイはどう？", ""),
        ("K2", "I love hearing your stories about your life there.", "そこでの生活の話を聞くのが大好き。", ""),
        ("K3", "Can you help me ( ① ) some school homework?", "学校の宿題（①）手伝ってくれない？", "(1)(2)"),
        ("K4", "I have to research about teenagers and social media.", "10代とSNSについて調べなきゃいけないの。", ""),
        ("K5", "I read online / that 70 % of high school students in Japan / use cell phones for 250 minutes a day.", "日本の高校生の70％が1日に250分携帯電話を使うって、ネットで読んだよ。", "(3)"),
        ("K6", "My parents are strict, / and I can only use it for two hours every day.", "私の親は厳しくて、私は毎日2時間しか使えない。", "(3)"),
        ("K7", "I was surprised / that some students use cell phones for more than four hours a day.", "1日に4時間より長く携帯を使う生徒もいることにおどろいた。", "(3)"),
        ("K8", "I also checked how Japanese children use their cell phones.", "日本の子どもが携帯をどう使っているかも調べたよ。", ""),
        ("K9", "Most students use messaging apps, games and video apps.", "ほとんどの生徒は、メッセージアプリやゲーム、動画アプリを使う。", ""),
        ("K10", "At school now, we use study support applications.", "今、学校では勉強を助けるアプリを使っている。", ""),
        ("K11", "But my parents make me turn off the other apps when I study!", "でも親は、私が勉強するときはほかのアプリを切らせるの！", ""),
        ("K12", "What about in England? / Are your English classmates the same as Japanese high school students?", "イギリスではどう？ イギリスのクラスメートは日本の高校生と同じ？", ""),
        ("K13", "I have to go now because I have a lot to do! / I'll call you soon! Keiko", "やることがたくさんあるから、もう行かなきゃ！ すぐ電話するね！ ケイコ", ""),
    ]),
    ("ユイの返信（18:56）", [
        ("Y1", "Keiko! Are you still getting into ( ② ) using your cell phone?", "ケイコ！ まだ携帯を使って（②）になってるの？", "(5)"),
        ("Y2", "I told you to study more and message less!", "もっと勉強して、メッセージは減らしてって言ったでしょ！", "(5)"),
        ("Y3", "High school life is great here. / I want to stay for longer than six months.", "こっちの高校生活はすばらしいよ。6か月より長くいたいな。", ""),
        ("Y4", "I like your homework. It's interesting to think about that.", "あなたの宿題、いいね。考えるとおもしろい。", ""),
        ("Y5", "In England, many schools allow cell phones / but not in class time.", "イギリスでは、多くの学校が携帯電話を許可しているけど、授業時間はだめなの。", "(4)"),
        ("Y6", "We often use tablets and computers in class, / and our teachers say we don't need cell phones.", "授業ではよくタブレットやコンピューターを使っていて、先生は携帯はいらないって言う。", "(6)"),
        ("Y7", "On the other hand, my homestay brother loves his cell phone.", "その一方で、ホームステイ先のお兄さんは携帯が大好き。", ""),
        ("Y8", "English students are like Japanese students!", "イギリスの生徒も日本の生徒と同じだね！", ""),
        ("Y9", "Most students use cell phones for about three hours a day, / but they also play games and watch TV.", "ほとんどの生徒は1日に約3時間携帯を使うけど、ゲームをしたりテレビを見たりもする。", "(4)"),
        ("Y10", "School days are shorter here, / and there is no cram school.", "こっちは学校の1日が短くて、塾もない。", "(4)"),
        ("Y11", "My homestay parents ( ③ ) strict about cell phones, / but I try to be careful.", "ホストの両親は携帯について厳しく（③）けど、私は気をつけるようにしている。", "(7)"),
        ("Y12", "I talk to them every day / because I want to improve my English.", "英語を上達させたいから、毎日ホストの両親と話している。", "(8)"),
        ("Y13", "That has helped me to use my phone less.", "そのおかげで、携帯を使うのが減ったよ。", "(8)"),
        ("Y14", "Can't wait to speak to you!! Yui", "話せるのが待ちきれない！！ ユイ", ""),
    ]),
]
for para, ls in P1:
    H.append(f'<div class="para">{para}</div>')
    for no, e, j, t in ls:
        H.append(line(no, e, j, tagtxt(t)))

H.append(Q(
    "大問1 (1)", "help ＋ 人 ＋ with ＋ こと（人の～を手伝う）",
    f'<div class="en">Can you help me {b("①")} some school homework?</div><div class="ch">ア by　　イ for　　ウ to　　エ with</div>',
    [
        "<span class='h'>空所の前後を見る。</span>前は help me（私を手伝う）、後ろは some school homework（学校の宿題）。「人」と「手伝う内容」をつなぐ語を考える。",
        "<span class='h'>help とセットになる形を思い出す。</span><b>help ＋ 人 ＋ with ＋ こと</b>＝「人の（こと）を手伝う」。"
        + chunks([("Can you help", "手伝ってくれない？", ""), ("me", "私を", "人"), ("with", "", "", "k"), ("some school homework?", "学校の宿題", "こと")]),
    ],
    "エ　with",
    oboe=['<span class="en">help ＋ 人 ＋ with ～</span>　「人の～を手伝う」'],
    miss="「宿題のために」と考えて for を選ぶ。help のあとは with とセットで覚える。",
    kak=kakunin('<span class="en">My father helped me ( 　　 ) my English homework.</span><br>ア to　　イ with　　ウ by', "イ　with", "help ＋ 人 ＋ with ～「人の～を手伝う」。")))

H.append(Q(
    "大問1 (2)", "「助けてほしいこと」は Can you ～? の文",
    '<div class="ins">ケイコがユイに助けを求めていることは何ですか。</div><div class="ch">ア a report　　イ English vocabulary　　ウ some homework　　エ her cell phone</div>',
    [
        "<span class='h'>お願いの言い方を探す。</span><b>Can you ～?</b>＝「～してくれない？」。K3 Can you help me with <b>some school homework</b>?（学校の宿題を手伝ってくれない？）",
        "<span class='h'>選択肢と比べる。</span>宿題＝ homework → <b>ウ</b>。ア report（レポート）・イ English vocabulary（英単語）は本文に出てこない。エの携帯は宿題のテーマに関係するだけで、助けてほしいものではない。",
    ],
    "ウ",
    oboe=['<span class="en">Can you ～?</span>　「～してくれない？」（お願い）', '<span class="en">homework</span>　「宿題」（数えない名詞なので homeworks にしない）']))

H.append(Q(
    "大問1 (3)", "「ケイコの」時間を探す（ほかの数字と区別）",
    '<div class="ins">ケイコは毎日どのくらいの時間、携帯電話を使っていますか。</div><div class="chj">ア 1日に250分　　イ 1日に2時間　　ウ 1日に4時間以上　　エ 日によって異なる</div>',
    [
        "<span class='h'>本文の時間の数字を全部集めて、だれのことか表にする。</span>"
        + table(["文", "だれのこと", "時間"], [
            ["K5 70 % of high school students … 250 minutes a day", "日本の高校生の70％", "250分"],
            ["K6 <b>I</b> can only use it for two hours every day", "ケイコ（I）", "2時間"],
            ["K7 some students … more than four hours a day", "一部の生徒", "4時間より長く"]], ok=1),
        "<span class='h'>主語が I（ケイコ）の文を選ぶ。</span>K6 を区切って読む。"
        + chunks([("My parents are strict,", "親が厳しい", "理由"), ("and I can only use it", "私はそれを～しか使えない", "", "k"), ("for two hours every day", "毎日2時間", "", "k")])
        + "it＝cell phone（携帯電話）。",
    ],
    "イ",
    oboe=['<span class="en">can only ～</span>　「～しかできない」'],
    miss="最初に出てくる250分（ア）を選ぶ。250分は「日本の高校生の70％」の数字で、ケイコのことではない。"))

H.append(Q(
    "大問1 (4)", "イギリスと日本を比べる",
    '<div class="ins">イギリスの学校と日本の学校の違いについて正しいものを1つ選びなさい。</div>'
    '<div class="chj">ア イギリスの生徒は日本の生徒より携帯電話を長時間使います。<br>イ イギリスの学校では、授業中に携帯電話を使用することは許可されていません。<br>'
    'ウ イギリスの生徒は放課後、塾に通うので、携帯電話は使いません。<br>エ 学校に滞在する時間の長さは、イギリスと日本でほぼ同じです。</div>',
    [
        "<span class='h'>イギリスの学校について書いてある文を読む。</span>ユイの Y5。"
        + chunks([("many schools allow cell phones", "多くの学校は携帯を許可している", ""), ("but not in class time", "でも授業時間はだめ", "", "k")]),
        "<span class='h'>選択肢を1つずつ本文と比べる。</span>"
        + table(["選択肢", "本文", "○×"], [
            ["ア イギリスのほうが長く使う", "日本250分（K5）、イギリス約3時間＝180分（Y9）", "×"],
            ["イ 授業中は使えない", "but not in class time（Y5）", "○"],
            ["ウ 塾に通う", "there is no cram school（塾はない・Y10）", "×"],
            ["エ 学校の時間は同じ", "School days are shorter here（こちらが短い・Y10）", "×"]], ok=1, mcols=(2,)),
    ],
    "イ",
    oboe=['<span class="en">allow</span>　「許可する」', '<span class="en">A but not B</span>　「Aはよいが、Bはだめ」'],
    kak=kakunin('<span class="en">My parents don\'t ( 　　 ) me to watch TV after ten.</span>「両親は10時以降テレビを見るのを許さない」<br>ア allow　　イ say　　ウ tell　　エ ask', "ア　allow", "allow 人 to ～「人が～するのを許す」。")))

H.append(Q(
    "大問1 (5)", "get into trouble（面倒なことになる）",
    f'<div class="en">Are you still getting into {b("②")} using your cell phone? I told you to study more and message less!</div><div class="ch">ア fun　　イ peace　　ウ success　　エ trouble</div>',
    [
        "<span class='h'>すぐあとの文で、よいことか悪いことかを決める。</span>Y2 I told you to study more and message less!（もっと勉強して、メッセージは減らしてって言ったでしょ！）→ ユイは<b>注意</b>している → 空所は<b>悪いこと</b>。",
        "<span class='h'>選択肢を「よいこと／悪いこと」に分ける。</span>"
        + table(["語", "意味", "よい・悪い"], [["ア fun", "楽しみ", "よい"], ["イ peace", "平和", "よい"], ["ウ success", "成功", "よい"], ["エ trouble", "面倒・困ったこと", "悪い"]], ok=3),
        "<span class='h'>熟語を確かめる。</span><b>get into trouble</b>＝「面倒なことになる」。",
    ],
    "エ　trouble",
    oboe=['<span class="en">get into trouble</span>　「面倒なことになる・困ったことになる」']))

H.append(Q(
    "大問1 (6)", "in class（授業で）を探す",
    '<div class="ins">イギリスの生徒が授業でよく使うものは何ですか。その組み合わせを選びなさい。</div>'
    '<div class="ch">ア tablets and cell phones　　イ cell phones and computers<br>ウ computers and tablets　　エ tablets and TVs</div>',
    [
        "<span class='h'>「授業で」＝ in class を本文で探す。</span>Y6。"
        + chunks([("We often use", "よく使う", ""), ("tablets and computers", "タブレットとコンピューター", "", "k"), ("in class,", "授業で", "")])
        + chunks([("and our teachers say", "先生は言う", ""), ("we don't need cell phones", "携帯はいらない", "")]),
        "<span class='h'>選択肢と比べる。</span>タブレット＋コンピューター → <b>ウ</b>（順番はちがうが同じ組み合わせ）。携帯は「いらない」のでア・イは×。TV（エ）は Y9 の、授業以外の話。",
    ],
    "ウ",
    oboe=['<span class="en">in class</span>　「授業で・授業中に」']))

H.append(Q(
    "大問1 (7)", "but の前後は反対の内容",
    f'<div class="en">My homestay parents {b("③")} strict about cell phones, but I try to be careful.</div><div class="ch">ア weren\'t　　イ aren\'t　　ウ are　　エ were</div>',
    [
        "<span class='h'>but の前後の関係を見る。</span>"
        + chunks([("My homestay parents ( ③ ) strict", "ホストの両親は厳しく？", "前半"), ("but", "でも", "", "k"), ("I try to be careful", "私は気をつけている", "後半")])
        + "but の前後は反対の内容。「（自分で）気をつけている」とつながるのは「両親は厳しく<b>ない</b>」。→ not がつく ア・イ にしぼる。",
        "<span class='h'>時を決める。</span>後半の I try は現在形 → 今の話 → <b>aren't</b>。",
    ],
    "イ　aren't",
    oboe=['<span class="en">but</span> の前後は反対の内容', '<span class="en">be strict about ～</span>　「～に厳しい」'],
    miss="ケイコの親が strict（厳しい）なので are を選ぶ。ここはユイのホームステイ先の親の話。",
    kak=kakunin('<span class="en">This book ( 　　 ) easy, but I like it.</span>「この本はかんたんではないが、好きだ」<br>ア is　　イ isn\'t　　ウ are', "イ　isn't", "but の前後は反対。主語は This book（単数）・現在なので isn't。")))

H.append(Q(
    "大問1 (8)", "That（それ）が何をさすか",
    '<div class="ins">イギリス滞在中に、ユイが携帯電話をあまり使わない理由は何ですか。</div>'
    '<div class="ch">ア Her homestay brother loves his cell phone.<br>イ Her parents are strict about cell phones.<br>ウ She wants to stay in the U.K. for longer than six months.<br>エ She thinks it is important to talk to her homestay parents.</div>',
    [
        "<span class='h'>「携帯をあまり使わない」を表す英語を探す。</span>use my phone <b>less</b>（携帯を使うのが少なくなる）→ Y13。",
        "<span class='h'>Y12・Y13 を区切って読む。</span>"
        + chunks([("I talk to them every day", "毎日ホストの両親と話す", "", "k"), ("because I want to improve my English.", "英語を上達させたいから", "")])
        + chunks([("That", "そのこと", "", "k"), ("has helped me", "私に役立った", ""), ("to use my phone less", "携帯を使うのを減らすのに", "")]),
        "<span class='h'>That が何をさすか確かめる。</span>That＝すぐ前の「ホストの両親と毎日話すこと」。→ エ「ホストの両親と話すことが大切だと思っている」。",
    ],
    "エ",
    oboe=['<span class="en">That</span>（それ）は、ふつう<b>すぐ前の文</b>の内容をさす'],
    miss="イを選ぶ。ホストの両親は「厳しくない」（(7) の aren't）。"))

# ---------------------------------------------------------------- 大問2
H.append("""
<h1 class="dai pb" id="d2">大問2　長文読解（案内文・奈良への修学旅行）</h1>
<div class="how"><div class="t">案内文の解き方</div>
<ol>
<li>設問の日本語を英語にする。例：参加できる→apply、抽選→lottery</li>
<li>その英語が「説明文」「❖の注意」「スケジュール表」のどこにあるかを探す。</li>
<li>日付は<b>案内を出した日（May 6）</b>から数える。表は<b>同じ項目</b>（時刻・昼食）で日ごとに比べる。</li>
</ol></div>
<div class="psg-h">この大問の単語</div>
<table class="voc"><tr><th>単語</th><th>読み方</th><th>意味</th></tr>
<tr><td class="e">excursion</td><td>イクス<b>カー</b>ジョン</td><td>（学校の）旅行・遠足</td></tr>
<tr><td class="e">apply for ～</td><td>ア<b>プラ</b>イ フォー</td><td>～に申しこむ</td></tr>
<tr><td class="e">maximum</td><td><b>マ</b>クシマム</td><td>最大の</td></tr>
<tr><td class="e">lottery</td><td><b>ロッ</b>タリー</td><td>抽選・くじ引き</td></tr>
<tr><td class="e">reach</td><td><b>リー</b>チ</td><td>～に着く</td></tr>
<tr><td class="e">share</td><td><b>シェ</b>ア</td><td>いっしょに使う</td></tr>
</table>
<div class="psg-h">本文（May 6 (Fri)　Seitoku Excursion to Nara　5月6日（金）成徳 奈良への旅行）</div>
""")
for no, e, j, t in [
    ("文1", "This year, the special excursion / for students ( ① ) Japanese history / will go to Nara.", "今年、日本史（①）生徒のための特別な旅行は、奈良に行きます。", "(1)"),
    ("文2", "Any student from Grades 1-3 can apply for the trip.", "1〜3年のどの生徒でも、この旅行に申しこめます。", "(2)"),
    ("文3", "Please write your name and class number below / if you are interested.", "興味があれば、下に名前とクラス番号を書いてください。", ""),
    ("文4", "Give it to your homeroom teacher first.", "まず担任の先生にそれをわたしてください。", ""),
]:
    H.append(line(no, e, j, tagtxt(t)))
H.append('<div class="para">Date and Time: September 26 (Mon) to September 29 (Thu)（日程：9月26日（月）〜9月29日（木））</div><div class="notice">')
for no, e, j, t in [
    ("❖1", "There is a maximum number of spaces available. / Only 30 students can go.", "参加できる人数には上限があります。30人だけが行けます。", ""),
    ("❖2", "You will need to apply by the end of this month ( ② ).", "今月の終わり（②）までに申しこむ必要があります。", "(4)"),
    ("❖3", "If there are more than 30 student applications, / a lottery will be used to choose names.", "生徒の申しこみが30より多い場合は、抽選で名前を選びます。", "(3)"),
]:
    H.append(line(no, e, j, tagtxt(t)))
H.append("</div>" + table(["日", "予定"], [
    ["Monday,<br>September 26<br>（月）", "8 a.m. Leave Kumagaya Station (Shinkansen) <span class='small'>熊谷駅を出発（新幹線）</span><br>12 p.m. Arrive at Nara Station <span class='small'>奈良駅に着く</span>　1 p.m. Lunch <span class='small'>昼食</span><br>2 p.m. Nara Park and feed deer <span class='small'>奈良公園・鹿にえさ</span>　4 p.m. Go to the hotel <span class='small'>ホテルへ</span>"],
    ["Tuesday,<br>September 27<br>（火）", "10 a.m. Nara National Museum <span class='small'>奈良国立博物館</span>　12 p.m. Class photos <span class='small'>クラス写真</span><br>1 p.m. Lunch　2 p.m. Visit Tōdai-ji Temple <span class='small'>東大寺</span><br>4 p.m. Crawl through Buddha's Nostril <span class='small'>大仏殿の柱のくぐり抜け</span>"],
    ["Wednesday,<br>September 28<br>（水）", "10 a.m. Kasuga Taisha Shrine <span class='small'>春日大社</span>　11 a.m. Free time <span class='small'>自由時間</span><br>1 p.m. Lunch　2 p.m. Treasure Hunt around Nara Park <span class='small'>宝さがし</span><br>4 p.m. Green Tea party <span class='small'>お茶会</span>"],
    ["Thursday,<br>September 29<br>（木）", "9 a.m. Hōryū-ji Temple <span class='small'>法隆寺</span>　2 p.m. Lunch　3 p.m. Shopping time <span class='small'>買い物の時間</span><br>4 p.m. Leave Nara Station <span class='small'>奈良駅を出発</span>　8 p.m. ( ③ ) Kumagaya Station <span class='small'>熊谷駅（③）</span>"]])
    + '<div class="notice">')
for no, e, j, t in [
    ("❖4", "The final cost of the excursion will be announced on May 30.", "旅行の最終的な費用は5月30日に発表されます。", ""),
    ("❖5", "4-5 students will share a bedroom.", "4〜5人の生徒で1つの寝室を使います。", "(2)"),
    ("❖6", "There will be special homework for the trip.", "旅行のための特別な宿題があります。", ""),
]:
    H.append(line(no, e, j, tagtxt(t)))
H.append("</div>")

H.append(Q(
    "大問2 (1)", "名詞 ＋ interested in ～（～に興味がある…）",
    f'<div class="en">This year, the special excursion for students {b("①")} Japanese history will go to Nara.</div>'
    '<div class="ch">ア interested　　イ interesting　　ウ are interesting　　エ interested in</div>',
    [
        "<span class='h'>文の骨組みを見る。</span>"
        + chunks([("the special excursion", "特別な旅行は", "主語"), ("for students ( ① ) Japanese history", "日本史に？生徒のための", "説明"), ("will go", "行く", "動詞", "k"), ("to Nara", "奈良へ", "")])
        + "文の動詞は will go。空所から history までは students（生徒）を後ろから説明するまとまり。だから is・are を入れると動詞が2つになる → ウ×。",
        "<span class='h'>「日本史に興味がある生徒」の形を作る。</span>"
        + chunks([("students", "生徒", "", "k"), "←", ("interested in Japanese history", "日本史に興味がある", "どんな生徒？")])
        + "be interested in ～ から be がなくなって、名詞のすぐ後ろについた形。in がないと Japanese history につながらないので、ア・イは×。",
    ],
    "エ　interested in",
    oboe=['<span class="en">be interested in ～</span>　「～に興味がある」', '<span class="en">名詞 ＋ interested in ～</span>　「～に興味がある（名詞）」'],
    kak=kakunin('<span class="en">I have a friend ( 　　 ) Japanese anime.</span><br>ア interesting　　イ interested in　　ウ interested', "イ　interested in", "a friend の後ろに interested in ～「～に興味がある」を置く。")))

H.append(Q(
    "大問2 (2)", "Any student（どの生徒でも）",
    '<div class="ins">奈良の旅行に参加できるのは誰ですか。</div>'
    '<div class="chj">ア 1年生から3年生までのすべての生徒<br>イ 1年生から3年生までの奈良へ行ったことのない生徒<br>ウ 日本史の授業を選択している生徒<br>エ 4〜5人のグループで応募する生徒</div>',
    [
        "<span class='h'>「参加できる」を英語にして探す。</span>参加を申しこむ＝ <b>apply for</b>。文2。"
        + chunks([("Any student", "どの生徒でも", "", "k"), ("from Grades 1-3", "1〜3年の", ""), ("can apply for the trip", "旅行に申しこめる", "")])
        + "any ＝「どの～でも」。grade ＝ 学年。",
        "<span class='h'>条件のついた選択肢を消す。</span>イ「奈良へ行ったことがない」・ウ「日本史の授業」という条件は書いていない。エの4〜5人は❖5の「部屋を使う人数」。→ <b>ア</b>。",
    ],
    "ア",
    oboe=['<span class="en">any ～</span>　「どの～でも」（ふつうの文で）'],
    miss="(1) の interested in Japanese history から、ウを選ぶ。興味がある人向けの旅行だが、授業の条件はない。"))

H.append(Q(
    "大問2 (3)", "if（もし～なら）の文を探す",
    '<div class="ins">30人以上の応募があった場合、参加する生徒はどのように選びますか。</div>'
    '<div class="chj">ア 担任の先生が生徒を選ぶ　　イ 抽選で30名の生徒を選ぶ<br>ウ 日本史に詳しい知識を持つ生徒を選ぶ　　エ 特別な宿題を提出した生徒を選ぶ</div>',
    [
        "<span class='h'>「30人より多いとき」を英語にして探す。</span>more than 30 → ❖3。"
        + chunks([("If there are", "もし～あれば", ""), ("more than 30 student applications,", "30より多い生徒の申しこみが", "", "k")])
        + chunks([("a lottery", "抽選が", "", "k"), ("will be used", "使われる", ""), ("to choose names", "名前を選ぶために", "")]),
        "<span class='h'>選択肢と比べる。</span>lottery＝抽選（くじ引き） → <b>イ</b>。エの特別な宿題（❖6）は旅行のための宿題で、選ぶ方法ではない。",
    ],
    "イ",
    oboe=['<span class="en">more than ～</span>　「～より多い」', '<span class="en">lottery</span>　「抽選」']))

H.append(Q(
    "大問2 (4)", "「今月」は何月か",
    f'<div class="ins">文中の {b("②")} に入る最も適切な日にちを選びなさい。</div><div class="ch">ア May 6　　イ May 31　　ウ Sep 1　　エ Sep 30</div>',
    [
        "<span class='h'>空所の前を読む。</span>❖2 You will need to apply <b>by the end of this month</b> ( ② ).（<b>今月の終わり</b>（②）までに申しこむ必要がある）",
        "<span class='h'>「今月」が何月かを決める。</span>案内の一番上の日付は <b>May 6 (Fri)</b>（5月6日）＝この案内を出した日 → 今月＝5月。",
        "<span class='h'>「終わり」の日を出す。</span>5月は31日まである → <b>May 31</b>。"
        + timeline([("5/6", "案内を<br>出した日", False), ("5/31", "今月の終わり<br>申しこみしめきり", True), ("9/26〜29", "旅行", False)]),
    ],
    "イ　May 31",
    oboe=['<span class="en">the end of this month</span>　「今月の終わり」'],
    miss="旅行がある9月の日付（ウ・エ）を選ぶ。this month（今月）は案内を出した月。"))

H.append(Q(
    "大問2 (5)", "reach ＋ 場所（～に着く）",
    f'<div class="en">4 p.m. Leave Nara Station ／ 8 p.m. {b("③")} Kumagaya Station</div><div class="ch">ア Reach　　イ Finish　　ウ Change　　エ Get on</div>',
    [
        "<span class='h'>前の予定から考える。</span>4 p.m. Leave Nara Station（奈良駅を出発）→ 4時間後の 8 p.m. は熊谷駅に<b>着く</b>時刻。1日目は 8 a.m. Leave Kumagaya Station（熊谷駅を出発）なので、最後は熊谷駅にもどってくる。",
        "<span class='h'>「着く」を表す語を選ぶ。</span>"
        + table(["語", "意味", "合う？"], [["ア Reach", "～に着く", "○"], ["イ Finish", "～を終える", "×"], ["ウ Change", "～を変える", "×"], ["エ Get on", "（乗り物に）乗る", "× 帰ってきて乗るのはおかしい"]], ok=0)
        + "reach は後ろにすぐ場所を置く（reach to にしない）。",
    ],
    "ア　Reach",
    oboe=['<span class="en">reach ～ ＝ arrive at ～ ＝ get to ～</span>　「～に着く」'],
    kak=kakunin('<span class="en">We ( 　　 ) Tokyo Station at noon.</span><br>ア reached　　イ reached to　　ウ arrived', "ア　reached", "reach のあとはすぐ場所。arrived なら arrived at が必要。")))

H.append(Q(
    "大問2 (6)", "表で「お土産を買える時間」を探す",
    '<div class="ins">生徒は、いつお土産を買うことができますか。</div><div class="chj">ア 火曜日と水曜日　　イ 水曜日と木曜日　　ウ 月曜日と火曜日　　エ 4日間いつでも買える</div>',
    [
        "<span class='h'>買い物ができる時間を英語にして表で探す。</span>買い物＝ Shopping、自由に動ける時間＝ Free time。",
        "<span class='h'>見つけた行を整理する。</span>"
        + table(["日", "時刻", "予定"], [["水曜日", "11 a.m.", "Free time（自由時間）"], ["木曜日", "3 p.m.", "Shopping time（買い物の時間）"]])
        + "月曜日・火曜日には、自由時間も買い物の時間もない。",
    ],
    "イ",
    oboe=['<span class="en">free time</span>　「自由時間」', '<span class="en">souvenir</span>　「おみやげ」（スーヴェ<b>ニ</b>ア）']))

H.append(Q(
    "大問2 (7)", "4日間を同じ項目で比べる",
    '<div class="en">How is Thursday different from the other days?</div>'
    '<div class="ch">ア They will catch a train.　　イ They will go to a temple.<br>ウ Lunch is an hour later.　　エ It starts earlier than the other days.</div>',
    [
        "<span class='h'>質問の意味をつかむ。</span>be different from ～＝～とちがう。「木曜日はほかの日とどのようにちがいますか」→ <b>木曜日だけ</b>のことを探す。",
        "<span class='h'>4日間を同じ項目で表にする。</span>"
        + table(["日", "最初の予定", "Lunch", "お寺（Temple）", "電車"], [
            ["月", "8 a.m.", "1 p.m.", "－", "○ 新幹線"], ["火", "10 a.m.", "1 p.m.", "東大寺", "－"],
            ["水", "10 a.m.", "1 p.m.", "－（春日大社は神社）", "－"], ["木", "9 a.m.", "<b>2 p.m.</b>", "法隆寺", "○"]], ok=3, mcols=(1, 2)),
        "<span class='h'>木曜日だけちがう所を選ぶ。</span>昼食がほかの日（1 p.m.）より<b>1時間おそい</b>（2 p.m.）→ <b>ウ</b>。電車（ア）は月曜日も、お寺（イ）は火曜日もある。始まり（エ）は月曜日の8時のほうが早い。",
    ],
    "ウ",
    oboe=['<span class="en">be different from ～</span>　「～とちがう」', '<span class="en">an hour later</span>　「1時間おそく」']))

# ---------------------------------------------------------------- 大問3
H.append("""
<h1 class="dai pb" id="d3">大問3　会話文（チャット）</h1>
<div class="how"><div class="t">会話文の解き方</div>
<ol>
<li>質問の最初の語（Why・What）と主語（Mari・the new teacher・Haruka's parents）を確かめる。</li>
<li>その人が言ったこと・その人について書かれていることを会話から探す。</li>
<li>they・that などの語が<b>何をさすか</b>を前の発言で確かめて、選択肢と比べる。</li>
</ol></div>
<div class="psg-h">この大問の単語</div>
<table class="voc"><tr><th>単語</th><th>読み方</th><th>意味</th></tr>
<tr><td class="e">Austria</td><td><b>オー</b>ストリア</td><td>オーストリア（ヨーロッパの国）</td></tr>
<tr><td class="e">Australia</td><td>オースト<b>レイ</b>リア</td><td>オーストラリア</td></tr>
<tr><td class="e">hold</td><td><b>ホウ</b>ルド</td><td>だく・持つ</td></tr>
<tr><td class="e">cheap / cheaper</td><td><b>チー</b>プ</td><td>安い／より安い</td></tr>
<tr><td class="e">lamb</td><td><b>ラ</b>ム</td><td>子羊の肉</td></tr>
</table>
<div class="psg-h">本文（マリとハルカのチャット）</div>
""")
for no, e, j, t in [
    ("発言1", "Mari: Have you decided which homestay trip you are going on?", "どのホームステイに行くか、もう決めた？", ""),
    ("発言2", "Haruka: I want to go to America, but my parents think New Zealand is better. What about you?", "アメリカに行きたいけど、両親はニュージーランドのほうがいいと思ってる。あなたは？", "(3)"),
    ("発言3", "Mari: Maybe Austria! I want to hold a koala. Oh, and study!", "たぶんオーストリア！ コアラをだっこしたいの。あ、あと勉強も！", "(1)"),
    ("発言4", "Haruka: You mean Australia? It's too cold in Austria for koalas!", "オーストラリアのこと？ オーストリアはコアラには寒すぎるよ！", "(1)"),
    ("発言5", "Mari: Oh no! Yeah, Australia! I read about Brisbane and it looks like a great place.", "しまった！ そう、オーストラリア！ ブリスベンのことを読んだけど、すばらしい場所みたい。", "(1)"),
    ("発言6", "Haruka: I saw that too. It looks hot there, but the new English teacher at school is from there.", "私もそれ見た。暑そうだけど、学校の新しい英語の先生はそこの出身だよ。", "(2)"),
    ("発言7", "Mari: New teacher? I didn't know. I should ask him about the food and weather.", "新しい先生？ 知らなかった。食べ物や天気について先生に聞いてみなきゃ。", ""),
    ("発言8", "Haruka: He said they love outdoor sports and going to the beach.", "先生は、あっちの人は外でするスポーツと海に行くのが大好きだって言ってた。", "(2)"),
    ("発言9", "Mari: Wow! I want to go. If you go to New Zealand, we won't be far from each other.", "わあ！ 行きたい。あなたがニュージーランドに行くなら、私たちおたがいに遠くないね。", ""),
    ("発言10", "Haruka: It's over two thousand kilometers! But closer than America. I think New Zealand is cheaper than America, so my parents like it more.", "2000キロ以上あるよ！ でもアメリカよりは近い。ニュージーランドはアメリカより安いと思うから、両親はそっちが好きなの。", "(3)(4)"),
    ("発言11", "Mari: Maybe that's a better idea. And you can eat lots of lamb and play rugby!", "たぶんそのほうがいい考えだね。それに、ラム肉をたくさん食べてラグビーもできるよ！", "(4)"),
]:
    H.append(line(no, e, j, tagtxt(t)))

H.append(Q(
    "大問3 (1)", "Austria と Australia を区別する",
    '<div class="en">Why does Mari want to go on a homestay?</div>'
    '<div class="ch">ア She wants to study about koalas in Australia.<br>イ She wants to go to America or New Zealand.<br>ウ She wants to have a koala in Austria.<br>エ She wants to hold a koala in Australia.</div>',
    [
        "<span class='h'>マリの「したいこと」を探す。</span>発言3 I want to <b>hold a koala</b>.（コアラをだっこしたい）",
        "<span class='h'>国の名前の言いまちがいを直す。</span>発言3では Austria と言ったが、発言4でハルカが You mean <b>Australia</b>?（オーストラリアのこと？）と聞き、発言5でマリが Yeah, Australia! と直している。→ 行きたいのは<b>オーストラリア</b>。",
        "<span class='h'>2つの条件で選択肢を比べる。</span>"
        + table(["選択肢", "コアラをだく", "オーストラリア"], [["ア study about koalas", "×（勉強する）", "○"], ["イ America or New Zealand", "×", "×（ハルカの話）"], ["ウ have a koala in Austria", "×（飼う）", "×"], ["エ hold a koala in Australia", "○", "○"]], ok=3, mcols=(1, 2)),
    ],
    "エ",
    oboe=['<span class="en">You mean ～?</span>　「～のこと？（～という意味？）」'],
    miss="発言3の Austria のままウを選ぶ。発言4・5で Australia に直している。"))

H.append(Q(
    "大問3 (2)", "they ＝ ブリスベンの人々",
    '<div class="en">What did the new teacher say about Brisbane?</div>'
    '<div class="ch">ア Brisbane is two thousand kilometers from Japan.<br>イ Brisbane people love outdoor sports and going to the beach.<br>ウ It\'s a great place for outdoor sports and going to the beach.<br>エ It\'s cheaper than homestay in America.</div>',
    [
        "<span class='h'>先生が言ったことを探す。</span>He said（彼は言った）→ 発言8。"
        + chunks([("He said", "先生は言った", ""), ("they love", "彼らは大好きだ", "", "k"), ("outdoor sports and going to the beach", "外でするスポーツと海に行くことが", "")]),
        "<span class='h'>they が何をさすか確かめる。</span>発言6 the new English teacher at school is from there（先生はブリスベン出身）。they＝ブリスベンの<b>人々</b>。",
        "<span class='h'>選択肢と比べる。</span>「人々が大好き」→ <b>イ</b>。ウは「場所がすばらしい」になっていて、先生の言葉とちがう。ア・エは発言10のハルカの言葉（しかもアはニュージーランドまでの距離）。",
    ],
    "イ",
    oboe=['<span class="en">He said ～.</span>　「彼は～と言った」', '<span class="en">be from ～</span>　「～出身だ」']))

H.append(Q(
    "大問3 (3)", "so（だから）の前が理由",
    '<div class="en">What do Haruka\'s parents think about her homestay plans?</div>'
    '<div class="ch">ア It is better to go to Australia or New Zealand.<br>イ She can eat lots of lamb and play rugby.<br>ウ They don\'t want her to go on a homestay.<br>エ They don\'t want to pay too much money.</div>',
    [
        "<span class='h'>my parents を会話で探す。</span>発言2（ニュージーランドのほうがいいと思っている）と発言10。",
        "<span class='h'>発言10で理由を読む。</span>"
        + chunks([("I think New Zealand is cheaper than America,", "ニュージーランドはアメリカより安いと思う", "理由", "k"), ("so", "だから", ""), ("my parents like it more", "両親はそっちが好き", "結果")])
        + "cheaper＝cheap（安い）の比較級。",
        "<span class='h'>「安いほうがいい」を言いかえる。</span>安いほうを選ぶ＝お金をたくさん払いたくない → <b>エ</b>。アのオーストラリアは両親の考えに出てこない。イはマリの言葉。",
    ],
    "エ",
    oboe=['<span class="en">理由, so 結果.</span>　「～だから…」'],
    kak=kakunin('<span class="en">It was raining, ( 　　 ) I took a taxi.</span>「雨が降っていたので、タクシーに乗った」<br>ア so　　イ because　　ウ but', "ア　so", "理由（雨）, so 結果（タクシー）。")))

H.append(Q(
    "大問3 (4)", "that（それ）が何をさすか",
    '<div class="en">What does Mari think about Haruka\'s plan?</div>'
    '<div class="ch">ア Going to New Zealand sounds better for her.<br>イ Her parents shouldn\'t think about money.<br>ウ It\'s a better idea to go to America or Australia.<br>エ She should ask the new teacher about the food and weather.</div>',
    [
        "<span class='h'>マリの最後の発言を読む。</span>発言11 Maybe <b>that's a better idea</b>.（たぶん、それのほうがいい考えだね）",
        "<span class='h'>that が何をさすか確かめる。</span>that＝すぐ前の発言10の「（安くて近い）ニュージーランドに行くこと」。続く lamb（ラム肉）や rugby（ラグビー）もニュージーランドの話。→ <b>ア</b>。",
        "<span class='h'>ほかの選択肢。</span>エの「新しい先生に聞く」は、マリ自身のブリスベンのこと（発言7）。",
    ],
    "ア",
    oboe=['<span class="en">That\'s a better idea.</span>　「それのほうがいい考えだ」'],
    miss="エを選ぶ。先生に聞くのはマリが自分のために言ったことで、ハルカの計画への考えではない。"))

# ---------------------------------------------------------------- 大問4
H.append("""
<h1 class="dai pb" id="d4">大問4　単語の定義（英語の説明に合う単語）</h1>
<div class="how"><div class="t">単語の定義の解き方</div>
<ol>
<li>説明の英文の<b>最初の名詞</b>（a book・the 11th month・the main meal・a game）で、仲間を決める。</li>
<li>残りの説明を条件に区切り、選択肢と表にして○×をつける。</li>
<li><b>全部の条件に○がつくもの</b>を選ぶ。1つの単語だけを見て決めない。</li>
</ol></div>
""")
H.append(Q(
    "大問4 (1)", "日本語の「ノート」は notebook",
    '<div class="en">a book of plain paper or paper with lines, for writing on</div><div class="ch">ア dictionary　　イ note　　ウ notebook　　エ textbook</div>',
    [
        "<span class='h'>英文を条件に区切る。</span>① a book（本の形）　② of plain paper or paper with lines（無地の紙か線のある紙の）　③ for writing on（書くための）",
        "<span class='h'>選択肢と表で比べる。</span>"
        + table(["選択肢", "①本の形", "②③書くための紙"], [["ア dictionary（辞書）", "○", "×（読むもの）"], ["イ note（メモ）", "×（1枚）", "○"], ["ウ notebook（ノート）", "○", "○"], ["エ textbook（教科書）", "○", "×（読むもの）"]], ok=2, mcols=(1,)),
    ],
    "ウ　notebook",
    oboe=['日本語の「ノート」＝ <span class="en">notebook</span>　（<span class="en">note</span> は「メモ・短い手紙」）'],
    miss="カタカナの「ノート」から note を選ぶ。note は1枚のメモで、a book ではない。"))
H.append(Q(
    "大問4 (2)", "月の名前を順番で確かめる",
    '<div class="en">the 11th month of the year, between October and December</div><div class="ch">ア August　　イ July　　ウ November　　エ September</div>',
    [
        "<span class='h'>条件に区切る。</span>① the 11th month（11番目の月）　② between October and December（10月と12月の間）→ 11月。",
        "<span class='h'>選択肢の月を日本語にする。</span>"
        + table(["選択肢", "何月", "11月？"], [["ア August", "8月", "×"], ["イ July", "7月", "×"], ["ウ November", "11月", "○"], ["エ September", "9月", "×"]], ok=2, mcols=(1, 2)),
    ],
    "ウ　November",
    oboe=['<span class="en">September</span>（9月）・<span class="en">October</span>（10月）・<span class="en">November</span>（11月）・<span class="en">December</span>（12月）'],
    kak=kakunin('<span class="en">the first month of the year</span><br>ア June　　イ January　　ウ March', "イ　January", "the first month＝1番目の月＝1月。")))
H.append(Q(
    "大問4 (3)", "条件を表にして比べる",
    '<div class="en">the main meal of the day, eaten in the middle of the day or the evening</div><div class="ch">ア breakfast　　イ dinner　　ウ lunch　　エ supper</div>',
    [
        "<span class='h'>条件に区切る。</span>① the main meal of the day（1日の主な食事）　② eaten in the middle of the day or the evening（昼または夜に食べる）",
        "<span class='h'>選択肢と表で比べる。</span>"
        + table(["選択肢", "①主な食事", "②昼または夜"], [["ア breakfast（朝食）", "×", "×（朝）"], ["イ dinner（1日の主な食事）", "○", "○"], ["ウ lunch（昼食）", "×（軽い食事）", "昼だけ"], ["エ supper（軽い夕食）", "×", "夜だけ"]], ok=1, mcols=(1,)),
        "dinner は、1日でいちばんしっかり食べる食事。ふつうは夕食だが、昼に食べることもある。",
    ],
    "イ　dinner",
    oboe=['<span class="en">main meal</span>　「主な食事」']))
H.append(Q(
    "大問4 (4)", "3つの条件をそろえる",
    '<div class="en">a game played on a table by two or four players who hit a plastic ball to each other across a net</div><div class="ch">ア soccer　　イ table tennis　　ウ tennis　　エ volleyball</div>',
    [
        "<span class='h'>条件に区切る。</span>① played on a table（テーブルの上でする）　② by two or four players（2人か4人で）　③ hit a plastic ball … across a net（ネットごしにプラスチックのボールを打ち合う）",
        "<span class='h'>選択肢と表で比べる。</span>"
        + table(["選択肢", "①テーブル", "②2人か4人", "③ネットごし"], [["ア soccer", "×", "×", "×"], ["イ table tennis（卓球）", "○", "○", "○"], ["ウ tennis", "×", "○", "○"], ["エ volleyball", "×", "×", "○"]], ok=1, mcols=(1, 2, 3)),
        "テニスも②③に合うが、テーブルの上ではない。<b>3つともそろう</b>のは table tennis。",
    ],
    "イ　table tennis",
    miss="「2人か4人でネットごし」だけで tennis を選ぶ。最初の on a table まで確かめる。"))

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
    "大問5 (1)", "so ～ that … can't ＝ too ～ to …",
    f'<div class="ins">2つの文がほぼ同じ意味になるように、（　）に入る1語を書きなさい。</div><div class="en">I\'m so hungry that I can\'t concentrate. Let\'s eat out right now.<br>I\'m {b("　　")} hungry to concentrate. Let\'s eat out right now.</div>',
    [
        "<span class='h'>2つの文を並べて、変わったところを見る。</span>"
        + table(["", "", "", ""], [
            ["上", "I'm <b>so</b> hungry", "<b>that I can't</b>", "concentrate"],
            ["下", 'I\'m <span class="acc">(　　)</span> hungry', "<b>to</b>", "concentrate"]])
        + "so … that I can't がなくなり、to が出てきた。",
        "<span class='h'>「～すぎて…できない」の形を思い出す。</span>"
        + chunks([("too hungry", "おなかがすきすぎて", "too ＋ 形容詞", "k"), ("to concentrate", "集中できない", "to ＋ 動詞の原形")])
        + "too だけで「できない」の意味をふくむので、not は使わない。",
    ],
    "too",
    oboe=['<span class="en">so ～ that 人 can\'t …</span> ＝ <span class="en">too ～ to …</span>　「～すぎて…できない」'],
    kak=kakunin('同じ意味になるように1語を書きなさい。<br><span class="en">This box is so heavy that I can\'t carry it.<br>＝ This box is ( 　　　 ) heavy for me to carry.</span>', "too", "too ～ to …「～すぎて…できない」。")))
H.append(Q(
    "大問5 (2)", "go on foot ＝ walk",
    f'<div class="en">I have to go to school on foot today, because I\'ve lost my bike key.<br>I\'ve lost my bike key, so I have to {b("　　")} to school today.</div>',
    [
        "<span class='h'>2つの文を並べて、変わったところを見る。</span>"
        + table(["", "しなければならないこと"], [["上", "I have to <b>go</b> to school <b>on foot</b>（歩いて学校へ行く）"], ["下", 'I have to <span class="acc">(　　)</span> to school']])
        + "on foot（歩いて）がなくなった。go on foot を<b>1語の動詞</b>にする。",
        "<span class='h'>1語で「歩いて行く」を表す。</span>go on foot ＝ <b>walk</b>。have to のあとなので原形のまま。",
        "<span class='h'>前半・後半の入れかわりも確かめる。</span>上は「結果, because 理由」、下は「理由, so 結果」。意味は同じ。",
    ],
    "walk",
    oboe=['<span class="en">go to ～ on foot ＝ walk to ～</span>　「歩いて～へ行く」'],
    kak=kakunin('同じ意味になるように1語を書きなさい。<br><span class="en">My sister goes to the park on foot.<br>＝ My sister ( 　　　 ) to the park.</span>', "walks", "主語が My sister（3人称単数）・現在なので s をつける。")))
H.append(Q(
    "大問5 (3)", "a good cook ＝ good at cooking",
    f'<div class="en">My father is a good cook. He bakes delicious cakes!<br>My father is good {b("　　")} cooking. He bakes delicious cakes!</div>',
    [
        "<span class='h'>2つの文を並べて、変わったところを見る。</span>"
        + table(["", "文"], [["上", "My father is <b>a good cook</b>.（父は上手な料理人だ）"], ["下", 'My father is <b>good</b> <span class="acc">(　　)</span> <b>cooking</b>.（父は料理が上手だ）']]),
        "<span class='h'>「～が上手だ」の形を思い出す。</span><b>be good at ～</b>＝「～が上手だ・得意だ」。at のあとなので cook が cooking（～ing の形）になっている。",
    ],
    "at",
    oboe=['<span class="en">be good at ～ing</span>　「～するのが上手だ」', '<span class="en">a good cook</span>　「料理が上手な人」（cook は「料理人」）'],
    kak=kakunin('同じ意味になるように1語を書きなさい。<br><span class="en">Emi is a good swimmer. ＝ Emi is good ( 　　　 ) swimming.</span>', "at", "be good at ～ing「～するのが上手だ」。")))

# ---------------------------------------------------------------- 大問6
H.append("""
<h1 class="dai pb" id="d6">大問6　適語（句）選択（文法）</h1>
<div class="how"><div class="t">文法問題の解き方</div>
<ol>
<li>空所の<b>すぐ前とすぐ後ろ</b>の語を見る。会話の問題は<b>答えの文</b>もヒントになる。</li>
<li>文の動詞がもうあるかを確かめ、使う文法（過去分詞・must・if の文など）を決める。</li>
<li>まちがいの選択肢がなぜ×かも確かめる。</li>
</ol></div>
""")
H.append(Q(
    "大問6 (1)", "名詞 ＋ 過去分詞（～された…）",
    f'<div class="en">What is your favorite book {b("　　")} in English? ― Harry Potter!</div><div class="ch">ア is writing　　イ is written　　ウ writing　　エ written</div>',
    [
        "<span class='h'>文の骨組みを見る。</span>"
        + chunks([("What", "何", ""), ("is", "ですか", "動詞", "k"), ("your favorite book", "あなたの好きな本", ""), ("( 　 ) in English?", "英語で？", "説明")])
        + "この文の動詞は is。空所から in English までは book を説明するまとまり。ア・イのように is をもう一度入れると動詞が2つになるので×。",
        "<span class='h'>本と「書く」の関係を考える。</span>本は「書く」のではなく「<b>書かれる</b>」→ 過去分詞 <b>written</b>。"
        + chunks([("your favorite book", "あなたの好きな本", "", "k"), "←", ("written in English", "英語で書かれた", "どんな本？")]),
    ],
    "エ　written",
    oboe=['<span class="en">名詞 ＋ 過去分詞 ＋ 語句</span>　「～された（名詞）」'],
    kak=kakunin('<span class="en">This is a picture ( 　　 ) by my sister.</span><br>ア painting　　イ painted　　ウ is painted', "イ　painted", "絵は「かかれた」→ a picture painted by ～。")))
H.append(Q(
    "大問6 (2)", "Must I ～? ― No, you don't have to.",
    f'<div class="en">{b("　　")} I take off my shoes here? ― No, you don\'t have to.</div><div class="ch">ア Have　　イ Must　　ウ Shall　　エ Will</div>',
    [
        "<span class='h'>答えの文を見る。</span>No, you <b>don't have to</b>.＝「いいえ、その必要はありません（しなくてよい）」。",
        "<span class='h'>答えに合う質問を選ぶ。</span>"
        + table(["質問", "答え方"], [["Must I ～?（～しなければなりませんか）", "Yes, you must. ／ No, you don't have to."], ["Shall I ～?（～しましょうか）", "Yes, please. ／ No, thank you."]], ok=0)
        + "「しなければなりませんか」→ No のときは must not（してはいけない）ではなく don't have to（しなくてよい）。",
    ],
    "イ　Must",
    oboe=['<span class="en">Must I ～?</span>　「～しなければなりませんか」', '<span class="en">don\'t have to ～</span>　「～しなくてよい」'],
    kak=kakunin('<span class="en">"( 　　 ) I clean this room?"　"No, you don\'t have to."</span><br>ア Must　　イ Shall　　ウ Will', "ア　Must", "答えが don't have to なので Must I ～?。")))
H.append(Q(
    "大問6 (3)", "if のあとは未来のことでも現在形",
    f'<div class="en">If you {b("　　")} free tomorrow, can you go to Hanazono Outlet Mall with me? ― Sure!</div><div class="ch">ア are　　イ be　　ウ will　　エ will be</div>',
    [
        "<span class='h'>文の形を見る。</span>If＝「もし～なら」。tomorrow（明日）の話だが、<b>if のまとまりの中では未来のことも現在形</b>で書く。→ ウ・エは×。",
        "<span class='h'>主語に合う現在形を選ぶ。</span>主語は you → <b>are</b>。イ be は原形なので、主語のすぐあとに置けない。"
        + chunks([("If you are free tomorrow,", "もし明日ひまなら", "現在形", "k"), ("can you go … with me?", "いっしょに行ける？", "")]),
    ],
    "ア　are",
    oboe=['<span class="en">If ＋ 主語 ＋ 現在形 ～,</span>　「もし～なら」（未来のことでも現在形）'],
    miss="tomorrow につられて will be を選ぶ。",
    kak=kakunin('<span class="en">If it ( 　　 ) tomorrow, I will stay home.</span><br>ア rains　　イ will rain　　ウ rain', "ア　rains", "if の中は現在形。主語 it なので s をつける。")))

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
    "大問7 (1)", "like A better than B（BよりAが好き）",
    '<div class="ins">私は猫の方が犬よりも好きです。あなたはどうですか？</div><div class="en">I like ( ア better　イ cats　ウ dogs　エ than ). How about you?</div>',
    [
        "<span class='h'>骨組みを作る。</span>「私は　猫が好き」→ I like <b>cats</b>（イ）。",
        "<span class='h'>「～よりも」をつける。</span><b>like A better than B</b>＝「BよりAが好き」。"
        + chunks([("I like", "私は好き", ""), ("cats", "猫が", "A", "k"), ("better", "よりよく", ""), ("than dogs", "犬よりも", "B")]),
    ],
    "イ → ア → エ → ウ",
    why="I like cats better than dogs.",
    oboe=['<span class="en">like A better than B</span>　「BよりAが好き」'],
    miss="I like better cats than dogs. のように better を先に置く。better は好きなもの（A）のあと。",
    kak=kakunin('並べかえなさい。「私は冬より夏が好きです。」<br><span class="en">I like ( winter / better / summer / than ).</span>', "I like summer better than winter.", "好きなほう（summer）を like のすぐあとに置く。")))
H.append(Q(
    "大問7 (2)", "Can you pass me ～?（～をとってくれる？）",
    '<div class="ins">ごめん。ハサミをとってくれる？</div><div class="en">Sorry, can ( ア me　イ the scissors　ウ pass　エ you )?</div>',
    [
        "<span class='h'>お願いの文の骨組みを作る。</span>「～してくれる？」＝ <b>Can you ～?</b> → can のあとに you（エ）。",
        "<span class='h'>「私に　ハサミを　手わたす」の順番を決める。</span><b>pass ＋ 人 ＋ もの</b>＝「人にものを手わたす」。"
        + chunks([("can you", "～してくれる？", ""), ("pass", "手わたす", "動詞", "k"), ("me", "私に", "人"), ("the scissors?", "ハサミを", "もの")]),
    ],
    "エ → ウ → ア → イ",
    why="Sorry, can you pass me the scissors?",
    oboe=['<span class="en">pass ＋ 人 ＋ もの</span>　「人にものを手わたす」'],
    kak=kakunin('並べかえなさい。「塩をとってくれますか。」<br><span class="en">Can ( pass / me / you / the salt )?</span>', "Can you pass me the salt?", "Can you のあと pass ＋ 人 ＋ もの。")))
H.append(Q(
    "大問7 (3)", "something ＋ 形容詞 ＋ to ～",
    '<div class="ins">外はとても寒いですね。何か温かい飲み物はいかがですか？</div><div class="en">It\'s very cold outside. Would you like ( ア drink　イ hot　ウ something　エ to )?</div>',
    [
        "<span class='h'>骨組みを確かめる。</span>Would you like ～?＝「～はいかがですか」はもう書いてある。like のあとに「何か温かい飲み物」を置く。",
        "<span class='h'>something を中心にして、説明を後ろにつける。</span>something（何か）のときは、形容詞 hot を<b>後ろ</b>に置く。そのあとに to drink（飲むための）。"
        + chunks([("something", "何か", "", "k"), ("hot", "温かい", "形容詞"), ("to drink", "飲むための", "to ＋ 原形")]),
    ],
    "ウ → イ → エ → ア",
    why="Would you like something hot to drink?　※ Would you like to drink something hot?（エ → ア → ウ → イ）も正解です。",
    oboe=['<span class="en">something ＋ 形容詞 ＋ to ～</span>　「何か～な…するもの」'],
    miss="hot something のように形容詞を前に置く。something・anything は形容詞が後ろ。",
    kak=kakunin('並べかえなさい。「何か冷たい食べ物がほしい。」<br><span class="en">I want ( cold / something / eat / to ).</span>', "I want something cold to eat.", "something ＋ cold ＋ to eat。")))
H.append(Q(
    "大問7 (4)", "How many times ～?（何回～？）",
    '<div class="ins">イングランドには何回行ったことがありますか？ ― 2回ありますよ。</div><div class="en">( ア have　イ how　ウ times　エ many ) you been to England? ― I\'ve been there twice.</div>',
    [
        "<span class='h'>答えの文で、何をたずねているか確かめる。</span>答えは <b>twice</b>（2回）→ 回数をたずねる文 → <b>How many times</b>（何回）。",
        "<span class='h'>現在完了の疑問文の語順にする。</span>How many times のあとは have ＋ 主語 ＋ 過去分詞。"
        + chunks([("How many times", "何回", "疑問詞", "k"), ("have", "", ""), ("you", "あなたは", "主語"), ("been to England?", "イングランドに行ったことがある", "")]),
    ],
    "イ → エ → ウ → ア",
    why="How many times have you been to England?",
    oboe=['<span class="en">How many times have you ＋ 過去分詞 ～?</span>　「何回～したことがありますか」'],
    kak=kakunin('並べかえなさい。「あなたは何回その映画を見たことがありますか。」<br><span class="en">( many / how / have / times ) you seen the movie?</span>', "How many times have you seen the movie?", "How many times のかたまりのあとに have。")))

KEY = [
    ("大問1", "(1) エ　(2) ウ　(3) イ　(4) イ　(5) エ　(6) ウ　(7) イ　(8) エ"),
    ("大問2", "(1) エ　(2) ア　(3) イ　(4) イ　(5) ア　(6) イ　(7) ウ"),
    ("大問3", "(1) エ　(2) イ　(3) エ　(4) ア"),
    ("大問4", "(1) ウ　(2) ウ　(3) イ　(4) イ"),
    ("大問5", "(1) too　(2) walk　(3) at"),
    ("大問6", "(1) エ　(2) イ　(3) ア"),
    ("大問7", "(1) イアエウ　(2) エウアイ　(3) ウイエア（エアウイも正解）　(4) イエウア"),
]
finish(H)


def tail():
    return _tail(KEY)
