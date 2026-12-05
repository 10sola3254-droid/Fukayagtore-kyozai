# -*- coding: utf-8 -*-
"""東京成徳大深谷 2026年度 英語 くわしい解説（再設計版）の中身。
元の問題・選択肢・正解は 2026-12-05 時点の Gトレ公開版（tokyoseitoku-2026-eigo-kaisetsu-v2.pdf）のまま。"""
from parts import Q, chunks, table, timeline, step, kakunin, line, clock, KAK

B = "（　　）"


def b(x):
    return f"( {x} )"


H = []   # 出力するHTMLの部品

# ---------------------------------------------------------------- 表紙
H.append("""
<div class="cover">
<h1>東京成徳大深谷高校 2026年度<br>英語 くわしい解説</h1>
<div class="sub">大問1〜大問7　全33問の解き方と、確認問題19問</div>

<h3>この解説の使い方</h3>
<ol>
<li>まず問題を自分で解く（答えは書きこんでおく）。</li>
<li>1問ずつ「解き方」を①から順に読む。<b>正解を見る前に</b>、どこを見ればよかったかを確かめる。</li>
<li>まちがえた問題は「よくある間違い」を読み、自分のまちがいの原因を見つける。</li>
<li>「覚えること」（1問に1〜2個）をノートに書く。</li>
<li>「確認問題」（入試問題ではない練習）を解き、最後のページで答え合わせをする。</li>
</ol>
<p class="small" style="margin-top:2mm">※ 正解は教室で本文と照らし合わせて確かめたものです（学校からの正式な解答・配点は公表されていません）。<br>
※ 入試問題の著作権は出題者および各原著作者に帰属します。解説・確認問題・図解の著作権は学習空間 深谷上柴教室に帰属します。</p>

<h3>もくじ</h3>
<table class="toc">
<tr><td>大問1　長文読解（説明文・スノーモンキーパーク）　8問</td><td class="pg"><a href="#d1"></a></td></tr>
<tr><td>大問2　長文読解（案内文・部活動の紹介）　7問</td><td class="pg"><a href="#d2"></a></td></tr>
<tr><td>大問3　会話文（英語の質問に英語で答える）　4問</td><td class="pg"><a href="#d3"></a></td></tr>
<tr><td>大問4　単語の定義（英語の説明に合う単語）　4問</td><td class="pg"><a href="#d4"></a></td></tr>
<tr><td>大問5　書きかえ（同じ意味の文にする）　3問</td><td class="pg"><a href="#d5"></a></td></tr>
<tr><td>大問6　適語（句）選択（文法）　3問</td><td class="pg"><a href="#d6"></a></td></tr>
<tr><td>大問7　並べかえ　4問</td><td class="pg"><a href="#d7"></a></td></tr>
<tr><td>入試問題の正解一覧／確認問題の答え</td><td class="pg"><a href="#key"></a></td></tr>
</table>
</div>
""")

# ---------------------------------------------------------------- 大問1 本文
H.append("""
<h1 class="dai pb" id="d1">大問1　長文読解（説明文）</h1>
<div class="how"><div class="t">長文問題の解き方の流れ（大問1・2で使う）</div>
<ol>
<li>設問を読んで、<b>何を答えるのか</b>（理由・人・数・日付など）を決める。</li>
<li>設問の日本語を英語にして、<b>本文で探す英単語</b>を決める。</li>
<li>本文で見つけた文を、<b>意味のまとまり</b>ごとに区切って読む。</li>
<li>選択肢を1つずつ本文と比べる。</li>
</ol></div>
<div class="psg-h">この大問の単語</div>
<table class="voc"><tr><th>単語</th><th>読み方</th><th>意味</th></tr>
<tr><td class="e">be famous for ～</td><td>ビー フェイマス フォー</td><td>～で有名だ</td></tr>
<tr><td class="e">hot spring(s)</td><td>ホット スプリング</td><td>温泉</td></tr>
<tr><td class="e">suggest</td><td>サ<b>ジェ</b>スト</td><td>提案する</td></tr>
<tr><td class="e">distance</td><td><b>ディ</b>スタンス</td><td>距離</td></tr>
<tr><td class="e">permit</td><td>パー<b>ミッ</b>ト</td><td>許可する（is permitted＝許可されている）</td></tr>
<tr><td class="e">entrance fee</td><td><b>エ</b>ントランス <b>フィー</b></td><td>入場料</td></tr>
<tr><td class="e">anniversary</td><td>アニ<b>ヴァー</b>サリー</td><td>～周年（の記念日）</td></tr>
</table>
<div class="psg-h">本文　<span class="small">（左の番号は文の番号。解き方の中で「文3」のように使います）</span></div>
""")

P1 = [
    ("第1段落", [
        ("文1", "There is a wonderful place / called Jigokudani Snow Monkey Park in Japan.", "日本には、地獄谷スノーモンキーパークと呼ばれる、すばらしい場所がある。", ""),
        ("文2", "This park is located / in a deep beautiful forest.", "このパークは、深く美しい森の中にある。", ""),
        ("文3", "Since it opened in 1964, / the park has been famous ( ① ) its snow monkeys.", "1964年に開園して以来、このパークはスノーモンキー（①）有名だ。", "(1)(8)"),
        ("文4", "<span class='u'>These monkeys are special</span> / because they are the only monkeys in the world / that live in the snow and bathe in the hot springs.", "これらの猿は特別だ。なぜなら、雪の中で暮らし温泉に入る、世界でただ一つの猿だからだ。", "(2)"),
        ("文5", "The park is not surrounded by the fence like a zoo, / so we can observe monkeys in their natural habitat.", "パークは動物園のようにフェンスで囲まれていないので、自然のすみかにいる猿を観察できる。", ""),
        ("文6", "It is a very peaceful and beautiful sight.", "それはとても穏やかで美しい光景だ。", ""),
    ]),
    ("第2段落", [
        ("文7", "One day in the winter 2023, / a family from England visited the park.", "2023年の冬のある日、イギリスから来た一家がパークを訪れた。", "(8)"),
        ("文8", "Emma Smith had heard of the park / and suggested to her husband Oliver / that they visit the place / with their five-year-old son Liam.", "エマ・スミスはパークのことを聞いたことがあり、夫のオリバーに、5歳の息子リアムといっしょにそこを訪れようと提案した。", "(3)(5)"),
        ("文9", "At the entrance of the park, / they saw many visitors from abroad / and the information of the park was written in English.", "パークの入り口で、一家は外国から来た多くの人を見た。パークの案内は英語で書かれていた。", ""),
    ]),
]
NOTICE = [
    ("案内1", "Keep as much distance as possible / between yourself and the monkeys, / and do not touch or scare them. / You can't enter the spa area.", "自分と猿の間にできるだけ距離をとり、猿にさわったりこわがらせたりしないこと。温泉エリアには入れません。", "(4)(6)"),
    ("案内2", "Do not bring dogs, cats, or other pets.", "犬・猫などのペットを連れてこないこと。", "(4)"),
    ("案内3", "Do not show or give any food to the monkeys.", "猿に食べ物を見せたり与えたりしないこと。", "(4)(7)"),
    ("案内4", "Photography (camera and video) is permitted, / but do not bring your camera or mobile phone too close to the monkeys.", "写真撮影（カメラ・ビデオ）は許可されています。ただし、カメラや携帯電話を猿に近づけすぎないこと。", "(4)(6)"),
    ("料金", "Entrance fee: Adults (age 18 and older) 800 yen / Children (age 6 and older) 400 yen<br>(Group 20 people and more: 680 yen / 340 yen)", "入場料：大人（18歳以上）800円／子ども（6歳以上）400円　（20人以上の団体：680円／340円）", "(5)"),
]
P1b = [
    ("第3段落", [
        ("文10", "They saw wild monkeys bathing in the hot springs / just like human beings.", "一家は、野生の猿がまるで人間のように温泉に入っているのを見た。", ""),
        ("文11", "And they enjoyed ( ② ).", "そして一家は（②）を楽しんだ。", "(6)"),
        ("文12", "There was a new-born baby monkey, / and her name was Sakura.", "生まれたばかりの赤ちゃん猿がいて、名前はサクラだった。", ""),
        ("文13", "Liam said, \"The baby monkey over there is so cute! / Can I give her some food?\"", "リアムは「あそこの赤ちゃん猿、とてもかわいい！ 食べ物をあげてもいい？」と言った。", "(7)"),
        ("文14", "Then Oliver answered, \"( ③ ).\"", "するとオリバーは「（③）」と答えた。", "(7)"),
        ("文15", "After spending some time watching the monkeys, / the family decided to try out the hot springs themselves.", "しばらく猿を見て過ごしたあと、一家は自分たちも温泉に入ってみることにした。", ""),
    ]),
    ("第4段落", [
        ("文16", "They visited a nearby Japanese spa / and enjoyed the warm water.", "一家は近くの日本の温泉に行き、温かいお湯を楽しんだ。", ""),
        ("文17", "Then Oliver found a poster on the wall and said, / \"Next year Jigokudani Snow Monkey Park will hold a big festival / to celebrate ( ④ ) anniversary.\"", "それからオリバーは壁にポスターを見つけて言った。「来年、地獄谷スノーモンキーパークは（④）周年を祝う大きなお祭りを開くんだって。」", "(8)"),
        ("文18", "\"Oh, nice! Let's visit the park again!\" / Emma and Liam said in a loud voice and smiled.", "「いいね！ またパークに行こう！」とエマとリアムは大きな声で言って、ほほえんだ。", ""),
    ]),
    ("第5段落", [
        ("文19", "They had a wonderful time in Japan / and also learned about the importance of protecting the wild animals and their habitat.", "一家は日本ですばらしい時間を過ごし、野生動物とそのすみかを守ることの大切さも学んだ。", ""),
        ("文20", "They realized that the snow monkeys were a precious part of nature / and should be protected for the future generations to enjoy.", "スノーモンキーは自然の貴重な一部であり、未来の世代が楽しめるように守られるべきだと、一家は気づいた。", ""),
    ]),
]


def tagtxt(t):
    return "設問" + t if t else ""


for para, ls in P1:
    H.append(f'<div class="para">{para}</div>')
    for no, e, j, t in ls:
        H.append(line(no, e, j, tagtxt(t)))
H.append('<div class="para">パークの入り口の案内（文9のあとに出てくる）</div><div class="notice">')
for no, e, j, t in NOTICE:
    H.append(line(no, e, j, tagtxt(t)))
H.append("</div>")
for para, ls in P1b:
    H.append(f'<div class="para">{para}</div>')
    for no, e, j, t in ls:
        H.append(line(no, e, j, tagtxt(t)))

# ---------------------------------------------------------------- 大問1 設問
H.append(Q(
    "大問1 (1)", "前置詞を選ぶ（be famous for）",
    f'<div class="en">the park has been famous {b("①")} its snow monkeys.</div><div class="ch">ア at　　イ by　　ウ for　　エ in</div>',
    [
        "<span class='h'>空所のすぐ前の語を見る。</span>（①）の前は <b>famous</b>（有名な）。前置詞（at・by・for・in のような小さな語）は1語だけでは意味が決まらないので、<b>前の語とセットで覚えている形</b>がないかを考える。",
        "<span class='h'>famous とセットになる前置詞を思い出す。</span>「～で有名だ」は <b>be famous for ～</b>。has been famous は「（1964年から今まで）ずっと有名だ」という意味。"
        + chunks([("the park", "パークは", "だれが"), ("has been famous for", "～で有名だ", "どうだ", "k"), ("its snow monkeys", "そのスノーモンキー", "何で")]),
    ],
    "ウ　for", "訳：1964年に開園して以来、このパークはスノーモンキーで有名だ。（文3）",
    oboe=['<span class="en">be famous for ～</span>　「～で有名だ」'],
    miss="日本語の「～<b>で</b>」から in や at を選んでしまう。「～で有名」は for とセットで覚える。",
    kak=kakunin('<span class="en">Kyoto is famous ( 　　 ) its old temples.</span><br>ア at　　イ for　　ウ in　　エ to', "イ　for", "be famous for ～「～で有名だ」。京都は古いお寺で有名だ。")))

H.append(Q(
    "大問1 (2)", "下線部の理由を読み取る",
    '<div class="ins">下線部「These monkeys are special」の理由として正しいものを選びなさい。</div>'
    '<div class="chj">ア 周りをフェンスで囲まれており、野生の猿を安全に見学できるから。<br>イ ここの猿は性格が温和で、めったに争いごとが起きないから。<br>'
    'ウ 雪山の中に生息し、湧き出る温泉につかる猿はここにしかいないから。<br>エ 人間によく調教されており、雪を使って様々な芸ができるから。</div>',
    [
        "<span class='h'>何を答えるか決める。</span>下線部は「これらの猿は特別だ」（文4）。答えるのは、特別だと言える<b>理由</b>。",
        "<span class='h'>理由を表す語を探す。</span>下線部のすぐ後ろに <b>because</b>（なぜなら～だから）がある。<b>because のあとが理由</b>。",
        "<span class='h'>because のあとを意味のまとまりで読む。</span>they は前の文の These monkeys（これらの猿）のこと。that から後ろは「どんな猿か」を説明している。"
        + chunks([("they are", "それらは～だ", ""), ("the only monkeys in the world", "世界でただ一つの猿", "", "k"), "←",
                  ("that live in the snow", "雪の中で暮らし", "どんな猿？"), ("and bathe in the hot springs", "温泉に入る", "どんな猿？")],
                 "← は「後ろから前の語を説明している」という意味。"),
        "<span class='h'>選択肢と比べる。</span>「雪の中で暮らす」「温泉に入る」「世界でただ一つ」の3つがそろうのは<b>ウ</b>。アは文5に「フェンスで囲まれて<b>いない</b>（not surrounded）」とあり、本文と逆。イ・エは本文に書かれていない。",
    ],
    "ウ",
    oboe=['<span class="en">because ～</span>　「なぜなら～だから」…理由を聞かれたら、まず because を探す',
          '<span class="en">the only ～</span>　「ただ一つの～・唯一の～」']))

H.append(Q(
    "大問1 (3)", "提案した人物を探す",
    '<div class="ins">パークのことを知っていて、訪問を提案したのはだれか。</div><div class="ch">ア Emma　　イ Liam　　ウ Oliver　　エ Sakura</div>',
    [
        "<span class='h'>探す英単語を決める。</span>「提案した」は英語で <b>suggested</b>（サジェスティッド）。本文で suggested を探すと、文8に見つかる。",
        "<span class='h'>文8を区切って、主語（だれが）を確かめる。</span>"
        + chunks([("Emma Smith", "エマ・スミスは", "だれが", "k"), ("had heard of the park", "パークのことを聞いていた", "①した"),
                  ("and suggested", "そして提案した", "②した"), ("to her husband Oliver", "夫のオリバーに", "だれに")])
        + "had heard と suggested の2つの動作は and でつながっていて、<b>どちらも主語は Emma Smith</b>。",
        "<span class='h'>人物の関係を整理する。</span>"
        + table(["人物", "本文での説明"], [["Emma", "パークのことを聞いていて、提案した人"], ["Oliver", "提案を受けた人（夫）"], ["Liam", "いっしょに行く5歳の息子"], ["Sakura", "赤ちゃん猿の名前（文12）"]], ok=0),
    ],
    "ア　Emma",
    oboe=['<span class="en">suggest to 人 that ～</span>　「人に～しようと提案する」'],
    miss="suggested のすぐ後ろにある Oliver を選んでしまう。<b>to</b> Oliver は「オリバー<b>に</b>」で、提案を受けた人。"))

H.append(Q(
    "大問1 (4)", "案内のきまりを1つずつ確かめる",
    '<div class="ins">パーク内で許可されていることについて、正しいものを1つ選びなさい。</div>'
    '<div class="chj">ア パークで販売されている猿専用の食べ物を買って与えることができる。<br>イ 犬や猫などのペットは、一匹のみ一緒に入場することができる。<br>'
    'ウ 猿を怖がらせないように注意し、優しくなでることができる。<br>エ 猿から距離を十分にとり、カメラやビデオで撮影することができる。</div>',
    [
        "<span class='h'>見る場所を決める。</span>「パーク内のきまり」が書いてあるのは、入り口の<b>案内1〜4</b>。",
        "<span class='h'>きまりの言い方を確かめる。</span><b>Do not ～</b>＝「～してはいけない」、<b>can't</b>＝「できない」、<b>is permitted</b>＝「許可されている（してよい）」。",
        "<span class='h'>選択肢を1つずつ案内と比べる。</span>"
        + table(["選択肢", "案内の英語", "○×"], [
            ["ア 食べ物をあげる", "案内3 Do not show or give any food", "×"],
            ["イ ペット1匹なら入れる", "案内2 Do not bring dogs, cats, or other pets", "×"],
            ["ウ 優しくなでる", "案内1 do not touch or scare them", "×"],
            ["エ 距離をとって撮影", "案内1 Keep distance ／ 案内4 Photography is permitted", "○"]], ok=3, mcols=(2,)),
    ],
    "エ",
    oboe=['<span class="en">Do not ～.</span>　「～してはいけない」', '<span class="en">be permitted</span>　「許可されている（してよい）」'],
    miss="ウの「優しく」なら大丈夫と考えてしまう。案内1は touch（さわる）そのものを禁止している。"))

H.append(Q(
    "大問1 (5)", "入場料を計算する",
    '<div class="ins">スミスさん一家の入場料は全部でいくらでしたか。</div><div class="ch">ア 1,360円　　イ 1,600円　　ウ 1,700円　　エ 2,000円</div>',
    [
        "<span class='h'>一家の人数と年齢を本文から集める。</span>文8：Emma（母）、Oliver（父）、<b>five-year-old</b> son Liam（<b>5歳</b>の息子リアム）の3人。",
        "<span class='h'>料金表を読む。</span>Adults (age 18 and older) 800 yen＝大人（18歳以上）800円。Children (age <b>6 and older</b>) 400 yen＝子ども（<b>6歳以上</b>）400円。Group 20 people and more＝20人以上の団体なので、3人の一家には関係ない。",
        "<span class='h'>1人ずつ料金を表にして合計する。</span>"
        + table(["人", "年齢", "料金"], [["Emma", "大人", "800円"], ["Oliver", "大人", "800円"], ["Liam", "5歳（6歳以上ではない）", "0円"], ["<b>合計</b>", "", "<b>1,600円</b>"]], ok=3)
        + "料金表には6歳以上の子どもの料金しかないので、5歳のリアムは払わなくてよいと考える。選択肢にも1,600円がある。",
    ],
    "イ　1,600円",
    oboe=['<span class="en">age 6 and older</span>　「6歳以上」（6歳もふくむ）'],
    miss="リアムも子どもの400円として、800＋800＋400＝2,000円（エ）を選ぶ。リアムは5歳なので「6歳以上」に入らない。"))

H.append(Q(
    "大問1 (6)", "空所に合う語句を選ぶ（一家が楽しんだこと）",
    f'<div class="en">And they enjoyed {b("②")}.</div>'
    '<div class="ch">ア the hot springs with Snow Monkeys<br>イ taking apples from trees with Snow Monkeys<br>ウ holding Snow Monkeys in their arms<br>エ taking pictures of Snow Monkeys</div>',
    [
        "<span class='h'>空所の文と、その前の文を読む。</span>文10「一家は猿が温泉に入っているのを見た」→ 文11「そして一家は（②）を楽しんだ」。<b>enjoy ～ing</b>＝「～するのを楽しむ」。",
        "<span class='h'>選択肢の意味をつかむ。</span>ア スノーモンキーといっしょの温泉　イ 猿といっしょに木からりんごを取ること　ウ 猿を腕にだくこと　エ 猿の写真をとること",
        "<span class='h'>パークのきまり（案内）でしてよいことか確かめる。</span>"
        + table(["選択肢", "案内", "○×"], [
            ["ア 猿と温泉", "案内1 You can't enter the spa area（温泉エリアに入れない）", "×"],
            ["イ りんごを取る", "本文に出てこない", "×"],
            ["ウ 猿をだく", "案内1 do not touch（さわらない）", "×"],
            ["エ 写真をとる", "案内4 Photography is permitted（撮影は許可）", "○"]], ok=3, mcols=(2,)),
    ],
    "エ",
    oboe=['<span class="en">enjoy ～ing</span>　「～するのを楽しむ」', '<span class="en">take pictures of ～</span>　「～の写真をとる」'],
    kak=kakunin('<span class="en">We enjoyed ( 　　 ) songs at the party.</span><br>ア sing　　イ sings　　ウ singing　　エ to sing', "ウ　singing", "enjoy のあとの動詞は ～ing の形にする。")))

H.append(Q(
    "大問1 (7)", "会話の答えを選ぶ",
    f'<div class="en">Liam: "Can I give her some food?"<br>Oliver: "{b("③")}."</div>'
    "<div class=\"ch\">ア Yes, that's a good idea<br>イ No, you can't do that<br>ウ Yes, bananas and apples are better<br>エ No. I've already given her a lot</div>",
    [
        "<span class='h'>リアムの質問の意味をつかむ。</span><b>Can I ～?</b>＝「～してもいい？」と許可を求める文。her は赤ちゃん猿のサクラ。「サクラに食べ物をあげてもいい？」",
        "<span class='h'>Yes か No かを、案内で決める。</span>案内3 Do not show or give any food to the monkeys.（猿に食べ物をあげてはいけない）→ 答えは <b>No</b>。",
        "<span class='h'>No で始まるイとエを比べる。</span>エ「もうたくさんあげたよ」は、食べ物をあげたことになり、きまりに合わない。イ「いや、それはできないよ」が合う。",
    ],
    "イ",
    oboe=['<span class="en">Can I ～?</span>　「～してもいいですか」→ 答え方は <span class="en">Yes, you can.</span>／<span class="en">No, you can\'t.</span>'],
    kak=kakunin('<span class="en">A: Can I use your pen?　B: Yes, you ( 　　 ).</span><br>ア can　　イ do　　ウ are　　エ will', "ア　can", "Can I ～? には can を使って答える。"),
))

H.append(Q(
    "大問1 (8)", "何周年かを計算する",
    f'<div class="en">"Next year Jigokudani Snow Monkey Park will hold a big festival to celebrate {b("④")} anniversary."</div>'
    '<div class="ch">ア 60th　　イ 70th　　ウ 80th　　エ 90th</div>',
    [
        "<span class='h'>年を表す語を本文から2つ探す。</span>文3 Since it opened in <b>1964</b>（1964年に開園）、文7 One day in the winter <b>2023</b>（一家が来たのは2023年）。",
        "<span class='h'>お祭りの年を決める。</span>ポスターの文は <b>Next year</b>（来年）。一家がポスターを見たのは2023年なので、お祭りは<b>2024年</b>。"
        + timeline([("1964年", "パークが開園<br>（文3）", False), ("2023年", "一家が訪問・<br>ポスターを見る（文7）", False), ("2024年", "Next year＝来年<br>お祭り（文17）", True)]),
        "<span class='h'>引き算する。</span>2024 − 1964 ＝ 60 → 60周年＝<b>60th</b>",
    ],
    "ア　60th",
    oboe=['<span class="en">anniversary</span>　「～周年（の記念日）」　60th anniversary＝60周年'],
    miss="2023 − 1964 ＝ 59 で計算してしまう。Next year（来年）を見落とさない。"))

# ---------------------------------------------------------------- 大問2
H.append("""
<h1 class="dai pb" id="d2">大問2　長文読解（案内文）</h1>
<div class="how"><div class="t">案内文の解き方</div>
<ol>
<li>設問の日本語（日付・人・クラブ名）を英語にする。例：4月10日→April 10、大学→university</li>
<li>その英語を、日付の表やクラブの表から探す。</li>
<li>見つけた行を意味のまとまりで読み、選択肢と比べる。</li>
</ol></div>
<div class="psg-h">この大問の単語</div>
<table class="voc"><tr><th>単語</th><th>読み方</th><th>意味</th></tr>
<tr><td class="e">various</td><td><b>ヴェ</b>リアス</td><td>いろいろな</td></tr>
<tr><td class="e">application</td><td>アプリ<b>ケイ</b>ション</td><td>申し込み</td></tr>
<tr><td class="e">deadline</td><td><b>デッ</b>ドライン</td><td>しめきり</td></tr>
<tr><td class="e">hand in ～</td><td>ハンド <b>イン</b></td><td>～を提出する</td></tr>
<tr><td class="e">home-room teacher</td><td>ホームルーム <b>ティー</b>チャー</td><td>学級担任の先生</td></tr>
<tr><td class="e">perform</td><td>パ<b>フォー</b>ム</td><td>演じる・発表する</td></tr>
</table>
<div class="psg-h">本文</div>
""")
P2 = [
    ("文1", "Next spring, new high school students can join school clubs.", "来年の春、高校の新入生は学校のクラブに入ることができる。", ""),
    ("文2", "At the School Club Fair, / students can meet teachers and members ( ① ) various clubs.", "クラブ紹介フェアでは、生徒はいろいろなクラブ（①）先生や部員に会える。", "(1)"),
    ("文3", "Some clubs are for sports, like football or basketball.", "サッカーやバスケットボールのような、スポーツのクラブもある。", ""),
    ("文4", "Others focus on culture, such as tea ceremony or calligraphy.", "茶道や書道のような、文化に力を入れるクラブもある。", ""),
    ("文5", "There are also clubs for science, music, and English conversation.", "科学・音楽・英会話のクラブもある。", ""),
    ("文6", "Joining a club ( ② ) students make new friends, / practice teamwork, and learn skills.", "クラブに入ることは、生徒が新しい友達を作り、チームワークを練習し、技術を学ぶ（②）。", "(2)"),
    ("文7", "Clubs usually meet after school and sometimes on weekends.", "クラブはふつう放課後に、ときどき週末に活動する。", ""),
]
for no, e, j, t in P2:
    H.append(line(no, e, j, tagtxt(t)))
H.append('<div class="para">重要な日付</div><div class="notice">')
for no, e, j, t in [
    ("4/10", "April 10: Club Fair Day – students visit all clubs and ask questions.", "4月10日：クラブ紹介フェアの日 ― 生徒は全部のクラブを訪れ、質問する。", "(4)"),
    ("4/17", "April 17: Application Deadline – choose at least one club and hand in their form to their home-room teacher.", "4月17日：申し込みのしめきり ― 少なくとも1つのクラブを選び、申込書を学級担任の先生に提出する。", "(5)"),
    ("4/17", "April 17: First Club Meeting – students meet other members and start activities.", "4月17日：最初のクラブの集まり ― 生徒はほかの部員に会い、活動を始める。", "(6)"),
    ("6/15", "June 15: Mid-Year Check – teachers confirm that students are happy with their clubs.", "6月15日：年度途中の確認 ― 先生は、生徒がクラブに満足しているかを確かめる。", ""),
    ("9/20", "September 20: Cultural Festival – many clubs perform or show their activities.", "9月20日：文化祭 ― 多くのクラブが発表したり活動を見せたりする。", ""),
]:
    H.append(line(no, e, j, tagtxt(t)))
H.append('</div><div class="para">クラブの表</div><div class="notice">')
for no, e, j, t in [
    ("", "Football Club: Training and practice matches / Big city tournament in the summer", "サッカー部：トレーニングと練習試合／夏に大きな市の大会", ""),
    ("", "Science Club: Experiments, science fair projects / Chance to visit a university", "科学部：実験、科学展の研究／大学を訪問する機会", "(3)"),
    ("", "Tea Ceremony: Learn traditional Japanese culture / Perform at the school cultural festival", "茶道部：日本の伝統文化を学ぶ／学校の文化祭で発表する", "(7)"),
    ("", "Music Club: Play instruments, sing in a band or choir / End-of-year concert", "音楽部：楽器を演奏し、バンドや合唱で歌う／年末のコンサート", ""),
    ("", "English Club: Practice speaking and games in English / Chat with foreign guests", "英語部：英語で話す練習やゲーム／外国からのお客さんとおしゃべり", ""),
]:
    H.append(line(no, e, j, tagtxt(t)))
H.append("</div>")

H.append(Q(
    "大問2 (1)", "前置詞を選ぶ（名詞と名詞をつなぐ）",
    f'<div class="en">students can meet teachers and members {b("①")} various clubs.</div><div class="ch">ア from　　イ to　　ウ by　　エ on</div>',
    [
        "<span class='h'>空所の前後の名詞を見る。</span>前は teachers and members（先生と部員）、後ろは various clubs（いろいろなクラブ）。",
        "<span class='h'>2つの関係を日本語で考える。</span>「いろいろなクラブ<b>から来た</b>先生と部員」→「～から来た・～の」を表すのは <b>from</b>。"
        + chunks([("teachers and members", "先生と部員", "", "k"), "←", ("from various clubs", "いろいろなクラブから来た", "どこの？")]),
        "<span class='h'>ほかの選択肢を確かめる。</span>to（～へ）・by（～によって、～のそばに）・on（～の上に）では「クラブの先生や部員」という意味にならない。",
    ],
    "ア　from",
    oboe=['<span class="en">人 ＋ from ～</span>　「～から来た人・～の人」　例 a student from Canada（カナダから来た生徒）'],
    kak=kakunin('<span class="en">I have a friend ( 　　 ) Australia.</span><br>ア from　　イ on　　ウ by　　エ at', "ア　from", "「オーストラリアから来た友達・オーストラリア出身の友達」。")))

H.append(Q(
    "大問2 (2)", "動詞を選ぶ（help＋人＋動詞の原形）",
    f'<div class="en">Joining a club {b("②")} students make new friends, practice teamwork, and learn skills.</div>'
    '<div class="ch">ア lets　　イ helps　　ウ makes　　エ teaches</div>',
    [
        "<span class='h'>文の骨組みを見る。</span>主語は <b>Joining a club</b>（クラブに入ること）。空所には動詞が入る。"
        + chunks([("Joining a club", "クラブに入ることは", "主語"), ("( ② )", "", "動詞", "b"), ("students", "生徒が", "人"), ("make new friends ...", "新しい友達を作る…", "動詞の原形")]),
        "<span class='h'>空所の後ろの形を見る。</span>students のあとの make は、s も to もつかない<b>動詞の原形</b>。「人＋動詞の原形」が続けられるのは help・let・make。<b>teach</b> は teach 人 <b>to</b> ～ の形になるので×。",
        "<span class='h'>意味で選ぶ。</span>この文は、クラブに入るとよいことを紹介している。「クラブに入ることは、生徒が友達を作ったり技術を学んだりする<b>のに役立つ</b>」となる <b>helps</b> が一番合う。（make は「むりやり～させる」という意味になる。）",
    ],
    "イ　helps",
    oboe=['<span class="en">help ＋ 人 ＋ 動詞の原形</span>　「人が～するのを手伝う・～するのに役立つ」'],
    kak=kakunin('<span class="en">My brother helped me ( 　　 ) dinner.</span><br>ア cook　　イ cooks　　ウ cooking　　エ cooked', "ア　cook", "help ＋ 人 のあとは動詞の原形。「兄は私が夕食を作るのを手伝ってくれた」。"),
))

H.append(Q(
    "大問2 (3)", "クラブの表から条件に合うものを探す",
    '<div class="ins">大学を見学したいと考えている生徒にあうクラブはどこですか。</div><div class="ch">ア サッカー部　　イ 吹奏楽部　　ウ 英会話部　　エ 科学部</div>',
    [
        "<span class='h'>探す英単語を決める。</span>「大学」は英語で <b>university</b>（ユニ<b>ヴァー</b>シティ）。クラブの表で university を探す。",
        "<span class='h'>見つけた行を読む。</span>Science Club: … / <b>Chance to visit a university</b>（大学を訪問する機会）。chance to ～＝「～する機会」。",
        "<span class='h'>選択肢に直す。</span>Science Club＝科学部。ほかのクラブの行には university がない。",
    ],
    "エ　科学部",
    oboe=['<span class="en">chance to ～</span>　「～する機会」']))

H.append(Q(
    "大問2 (4)", "日付の表から予定を読む",
    '<div class="ins">2026年4月10日に予定されていることは何ですか。</div>'
    '<div class="chj">ア 新入生が顧問の先生に会う。　　イ 新入生がチームワークや技術を習得する。<br>ウ 新入生がクラブを訪れて質問する。　エ 先生が新入生の様子を確認する。</div>',
    [
        "<span class='h'>探す英語を決める。</span>4月10日＝<b>April 10</b>。「重要な日付」の表で April 10 の行を探す。",
        "<span class='h'>日付の表を整理する。</span>"
        + timeline([("4/10", "クラブ紹介<br>フェア", True), ("4/17", "申込しめきり<br>最初の集まり", False), ("6/15", "先生が<br>確認", False), ("9/20", "文化祭", False)]),
        "<span class='h'>April 10 の行を意味のまとまりで読む。</span>"
        + chunks([("students visit all clubs", "生徒は全部のクラブを訪れる", "", "k"), ("and ask questions", "そして質問する", "", "k")])
        + "→ ウと同じ内容。エは6月15日（Mid-Year Check）の内容。イは文6のクラブ全体の説明で、日付の予定ではない。アに近いことは文2にも書かれているが、設問は「予定」なので、日付の表の4月10日の行にそのまま書かれているウを選ぶ。",
    ],
    "ウ",
    oboe=['<span class="en">ask questions</span>　「質問する」'],
))

H.append(Q(
    "大問2 (5)", "申込書の提出先を読む",
    '<div class="ins">新入生は申込書を4月17日までに誰に提出する必要がありますか。</div><div class="ch">ア 自分の両親　　イ クラブの部長　　ウ 学級担任　　エ 顧問の先生</div>',
    [
        "<span class='h'>探す英語を決める。</span>4月17日＝April 17、提出する＝<b>hand in</b>、申込書＝<b>form</b>。April 17: Application Deadline の行にある。",
        "<span class='h'>その行を意味のまとまりで読む。</span>"
        + chunks([("choose at least one club", "少なくとも1つのクラブを選び", ""), ("and hand in their form", "申込書を提出する", ""), ("to their home-room teacher", "学級担任の先生に", "だれに？", "k")]),
        "<span class='h'>選択肢に直す。</span>home-room teacher＝学級担任の先生 → ウ。エの「顧問の先生」はクラブの先生なので違う。",
    ],
    "ウ　学級担任",
    oboe=['<span class="en">hand in A to B</span>　「AをBに提出する」'],
    kak=kakunin('<span class="en">Please hand ( 　　 ) your report by Friday.</span><br>ア in　　イ on　　ウ at　　エ for', "ア　in", "hand in ～「～を提出する」。金曜日までにレポートを提出してください。")))

H.append(Q(
    "大問2 (6)", "活動を始める日を読む",
    '<div class="ins">新入生がクラブの部員に初めて会い、活動を始めるのはいつですか。</div><div class="ch">ア 4月17日　　イ 6月15日　　ウ 新入生が決められる。　　エ 部活により異なる。</div>',
    [
        "<span class='h'>探す英語を決める。</span>部員に会う＝<b>meet other members</b>、活動を始める＝<b>start activities</b>。日付の表で探す。",
        "<span class='h'>見つけた行を読む。</span>April 17: <b>First Club Meeting</b>（最初のクラブの集まり）– students meet other members and start activities. → 4月17日。",
    ],
    "ア　4月17日",
    why="4月17日には「申し込みのしめきり」と「最初の集まり」の2つの予定がある。",
    oboe=['<span class="en">start activities</span>　「活動を始める」'],
))

H.append(Q(
    "大問2 (7)", "英語の質問に答える",
    '<div class="en">Which club performs at the school cultural festival?</div><div class="ch">ア Football Club.　　イ Tea Ceremony Club.<br>ウ Music Club.　　エ English Club.</div>',
    [
        "<span class='h'>質問の意味をつかむ。</span><b>Which club ～?</b>＝「どのクラブが～？」。perform＝発表する、school cultural festival＝文化祭。「どのクラブが文化祭で発表しますか」。",
        "<span class='h'>質問と同じ語をクラブの表で探す。</span><b>Perform at the school cultural festival</b> は Tea Ceremony（茶道部）の行にある。",
    ],
    "イ　Tea Ceremony Club.",
    oboe=['<span class="en">Which ＋ 名詞 ～?</span>　「どの～が（を）…？」'],
    miss="「音楽部なら演奏しそう」と考えてウを選ぶ。Music Club の行にあるのは End-of-year concert（年末のコンサート）で、文化祭ではない。"))

# ---------------------------------------------------------------- 大問3
H.append("""
<h1 class="dai pb" id="d3">大問3　会話文（英語の質問に英語で答える）</h1>
<div class="how"><div class="t">会話文の解き方</div>
<ol>
<li>質問の最初の語（What・Why・Who・What time）で、答えの種類（何・理由・人・時刻）を決める。</li>
<li>質問の中の動詞（plan・prefer・invite・meet）と同じ意味の語を会話から探す。</li>
<li>見つけた発言と、その前後の発言を読んで選択肢と比べる。</li>
</ol></div>
<div class="psg-h">この大問の単語</div>
<table class="voc"><tr><th>単語</th><th>読み方</th><th>意味</th></tr>
<tr><td class="e">crowded</td><td>ク<b>ラウ</b>ディッド</td><td>混んでいる</td></tr>
<tr><td class="e">not as ～ as …</td><td>ノット アズ ～ アズ</td><td>…ほど～ない</td></tr>
<tr><td class="e">invite</td><td>イン<b>ヴァイ</b>ト</td><td>招待する・誘う</td></tr>
<tr><td class="e">half past four</td><td><b>ハー</b>フ パスト <b>フォー</b></td><td>4時30分</td></tr>
</table>
<div class="psg-h">本文（フミとシュンタの会話）</div>
""")
P3 = [
    ("発言1", "Fumi: Hey, Shunta, have you heard about the new cake shop near Fukaya Station?", "ねえシュンタ、深谷駅の近くの新しいケーキ屋のこと聞いた？", ""),
    ("発言2", "Shunta: Yeah! Meg's Mega Cakes. It just opened last week, right?", "うん！ メグズ・メガ・ケイクスでしょ。先週オープンしたばかりだよね？", ""),
    ("発言3", "Fumi: Same here! The cakes look huge and really colorful.", "私も聞いた！ ケーキがすごく大きくてカラフルなんだって。", ""),
    ("発言4", "Shunta: I know! My cousin went there and said the strawberry shortcake was amazing.", "そうそう！ いとこが行って、イチゴのショートケーキがすばらしかったって言ってた。", ""),
    ("発言5", "Fumi: That's my favorite. We should go and try it after school.", "それ、私の大好物。放課後に行って食べてみようよ。", "(1)"),
    ("発言6", "Shunta: Good idea. It's also close to the station, so it's easy to get there.", "いい考えだね。駅にも近いから、行きやすいし。", "(2)"),
    ("発言7", "Fumi: True. And it's not as crowded as the coffee shops near the mall.", "そうだね。それに、モールの近くのコーヒー店ほど混んでいないし。", "(2)"),
    ("発言8", "Shunta: Right. Plus, we can relax and talk before studying for the entrance exam.", "そうだね。それに、受験勉強の前にくつろいで話せるね。", ""),
    ("発言9", "Fumi: Exactly. Should we invite Yuna, too? She loves sweets.", "そのとおり。ユナも誘おうか？ 甘い物が大好きだから。", "(3)"),
    ("発言10", "Shunta: Definitely. Let's ask her to come with us.", "もちろん。いっしょに来てって頼もう。", "(3)"),
    ("発言11", "Fumi: Okay, what time should we meet?", "オーケー、何時に会う？", ""),
    ("発言12", "Shunta: How about 4:30 p.m. at Fukaya Station?", "午後4時30分に深谷駅はどう？", "(4)"),
    ("発言13", "Fumi: Sounds good. I'll bring my phone so we can take pictures.", "いいね。写真をとれるようにスマホを持っていくね。", ""),
    ("発言14", "Shunta: Great! I'll save some money for a big slice of cake.", "いいね！ 大きなケーキのためにお金をとっておくよ。", ""),
    ("発言15", "Fumi: Perfect. It's going to be fun to check out the new shop!", "完ぺき。新しいお店を見に行くの、楽しみだね！", ""),
]
for no, e, j, t in P3:
    H.append(line(no, e, j, tagtxt(t)))

H.append(Q(
    "大問3 (1)", "2人の予定を答える",
    '<div class="en">What are Fumi and Shunta planning to do?</div>'
    '<div class="ch">ア They are planning to go shopping at the mall.<br>イ They are planning to visit the new cake shop.<br>ウ They are planning to go to the coffee shop near the mall.<br>エ They are planning to study at the library near the mall.</div>',
    [
        "<span class='h'>質問の意味をつかむ。</span><b>be planning to ～</b>＝「～する予定だ」。「フミとシュンタは何をする予定ですか」。",
        "<span class='h'>予定を表す言い方を会話で探す。</span>「～しよう」と誘う <b>We should ～</b> が発言5にある。"
        + chunks([("We should go", "行こう", ""), ("and try it", "そしてそれを食べてみよう", "", "k"), ("after school", "放課後に", "")]),
        "<span class='h'>it が何をさすかを確かめる。</span>前を見ると、話題は発言1の <b>the new cake shop</b>（新しいケーキ屋）のイチゴのショートケーキ。→ 新しいケーキ屋に行く予定 → イ。アのモールやウのコーヒー店は、くらべるために出てきただけ。エの図書館は会話に出てこない。",
    ],
    "イ",
    oboe=['<span class="en">We should ～.</span>　「～しよう（～したほうがいい）」']))

H.append(Q(
    "大問3 (2)", "理由を答える（not as ～ as …）",
    "<div class=\"en\">Why do they prefer Meg's Mega Cakes?</div>"
    '<div class="ch">ア Because it is cheaper than the mall and popular among students.<br>イ Because it has coffee and tea only, and they can relax and talk.<br>'
    'ウ Because it is bigger than the station and opened last week.<br>エ Because it is close to Fukaya Station and not too crowded.</div>',
    [
        "<span class='h'>質問の意味をつかむ。</span><b>Why</b>＝なぜ（理由を答える）。prefer＝（ほかより）～のほうを好む。「なぜ2人はメグズ・メガ・ケイクスのほうがいいのですか」。",
        "<span class='h'>お店のよい点を言っている発言を探す。</span>発言6と発言7。"
        + chunks([("It's also close to the station", "駅にも近い", "発言6", "k"), ("it's not as crowded", "混んでいない", "発言7", "k"), ("as the coffee shops near the mall", "モールの近くのコーヒー店ほど", "")]),
        "<span class='h'>選択肢を1つずつ比べる。</span>"
        + table(["選択肢", "本文", "○×"], [
            ["ア 安い・人気", "値段の話は出てこない", "×"],
            ["イ コーヒーと紅茶だけ", "ケーキ屋なので合わない", "×"],
            ["ウ 駅より大きい", "大きいのはケーキ（発言3）", "×"],
            ["エ 駅に近い・混んでいない", "発言6・発言7", "○"]], ok=3, mcols=(2,)),
    ],
    "エ",
    oboe=['<span class="en">A is not as ～ as B.</span>　「AはBほど～ない」'],
    kak=kakunin('<span class="en">My bag is not as ( 　　 ) as yours.</span><br>ア big　　イ bigger　　ウ biggest　　エ more big', "ア　big", "as と as の間は、形を変えないもとの形（原級）。")))

H.append(Q(
    "大問3 (3)", "ほかにだれを誘うか答える",
    '<div class="en">Who else do they want to invite?</div>'
    "<div class=\"ch\">ア They want to invite Fumi.<br>イ They want to invite Megu.<br>ウ They want to invite Shunta's cousin.<br>エ They want to invite Yuna.</div>",
    [
        "<span class='h'>質問の意味をつかむ。</span>Who else＝ほかにだれ、invite＝誘う。「2人はほかにだれを誘いたいですか」。",
        "<span class='h'>invite を会話で探す。</span>発言9 Should we <b>invite Yuna</b>, too?（ユナも誘おうか？）→ 発言10 <b>Definitely</b>.（もちろん）",
        "<span class='h'>ほかの選択肢を消す。</span>フミは話している本人。シュンタのいとこはケーキ屋に行った人。Megu は店の名前（Meg's）と似ているだけ。",
    ],
    "エ",
    oboe=['<span class="en">Should we ～?</span>　「～しようか？」'],
))

H.append(Q(
    "大問3 (4)", "待ち合わせの時刻を答える",
    '<div class="en">What time will they meet?</div><div class="ch">ア at ten to four　　イ at around five<br>ウ at half past four　　エ at four thirteen</div>',
    [
        "<span class='h'>会話で時刻を探す。</span>発言12 How about <b>4:30 p.m.</b> at Fukaya Station? → 発言13 Sounds good.（いいね）で決まり。",
        "<span class='h'>4:30 を選択肢の言い方に直す。</span>"
        + '<div style="display:flex; align-items:center; gap:5mm">' + clock(4, 30)
        + table(["英語", "時刻"], [["ten to four", "4時まで10分＝3:50"], ["around five", "5時ごろ"], ["half past four", "4時を半分（30分）過ぎ＝4:30"], ["four thirteen", "4:13"]], ok=2) + "</div>",
    ],
    "ウ　at half past four",
    oboe=['<span class="en">half past ～</span>　「～時半」　　<span class="en">ten to ～</span>　「～時10分前」'],
    miss="four <b>thirteen</b>（4:13）と four <b>thirty</b>（4:30）を取りちがえる。",
    kak=kakunin('7時30分の言い方：<span class="en">It\'s half past ( 　　 ).</span><br>ア six　　イ seven　　ウ eight　　エ thirty', "イ　seven", "half past seven＝7時を30分過ぎ＝7時30分。")))

# ---------------------------------------------------------------- 大問4
H.append("""
<h1 class="dai pb" id="d4">大問4　単語の定義（英語の説明に合う単語）</h1>
<div class="how"><div class="t">単語の定義の解き方</div>
<ol>
<li>説明の英文を、条件ごとに区切る（何でできているか・何をするものか・どこにあるか など）。</li>
<li>選択肢と条件を表にして、○×をつける。</li>
<li><b>全部の条件に○がつくもの</b>を選ぶ。1つの単語だけを見て決めない。</li>
</ol></div>
""")
H.append(Q(
    "大問4 (1)", "条件を表にして比べる",
    '<div class="en">A small piece of rubber that you use to clean pencil or pen marks from paper.</div><div class="ch">ア ruler　　イ marker　　ウ brush　　エ eraser</div>',
    [
        "<span class='h'>英文を条件に区切る。</span>① A small piece of rubber（小さなゴムのかけら）　② that you use to clean pencil or pen marks from paper（紙から鉛筆やペンの跡を消すのに使う）",
        "<span class='h'>選択肢と表で比べる。</span>"
        + table(["選択肢", "①ゴム", "②跡を消す"], [["ア ruler（定規）", "×", "×"], ["イ marker（マーカー）", "×", "×（線をかく物）"], ["ウ brush（ブラシ）", "×", "×"], ["エ eraser（消しゴム）", "○", "○"]], ok=3, mcols=(1,)),
    ],
    "エ　eraser",
    oboe=['<span class="en">物 ＋ that you use to ～</span>　「～するのに使う（物）」'],
    miss="pen marks の pen だけを見て marker を選ぶ。marker は線をかく物で、消す物ではない。",
    kak=kakunin('<span class="en">A thing that you use to cut paper.</span><br>ア pencil　　イ scissors　　ウ ruler　　エ eraser', "イ　scissors", "cut paper（紙を切る）に使う物＝はさみ。")))
H.append(Q(
    "大問4 (2)", "3つの条件をそろえる",
    "<div class=\"en\">A bird that can't fly and lives in New Zealand. It is also a name of a fruit.</div><div class=\"ch\">ア penguin　　イ kiwi　　ウ duck　　エ swallow</div>",
    [
        "<span class='h'>条件に区切る。</span>① can't fly（飛べない鳥）　② lives in New Zealand（ニュージーランドにすむ）　③ also a name of a fruit（果物の名前でもある）",
        "<span class='h'>選択肢と表で比べる。</span>"
        + table(["選択肢", "①飛べない", "②NZにすむ", "③果物"], [["ア penguin（ペンギン）", "○", "○", "×"], ["イ kiwi（キーウィ）", "○", "○", "○"], ["ウ duck（アヒル・カモ）", "×", "", "×"], ["エ swallow（ツバメ）", "×", "", "×"]], ok=1, mcols=(1, 2, 3)),
        "ペンギンも①②に合うが、③の果物の名前ではない。<b>3つともそろう</b>のは kiwi。",
    ],
    "イ　kiwi",
    miss="「飛べない鳥」だけで penguin を選ぶ。最後の条件まで確かめる。"))

H.append(Q(
    "大問4 (3)", "条件を表にして比べる",
    '<div class="en">Two pieces of bread with cheese, ham, cooked egg etc. between them.</div><div class="ch">ア sandwich　　イ pancake　　ウ pizza　　エ donut</div>',
    [
        "<span class='h'>条件に区切る。</span>① Two pieces of bread（2枚のパン）　② with cheese, ham, cooked egg etc. between them（その間にチーズ・ハム・卵などをはさむ）。them は2枚のパンのこと。",
        "<span class='h'>選択肢と表で比べる。</span>"
        + table(["選択肢", "①パン2枚", "②間にはさむ"], [["ア sandwich", "○", "○"], ["イ pancake", "×", "×"], ["ウ pizza", "×", "×（上にのせる）"], ["エ donut", "×", "×"]], ok=0, mcols=(1,)),
    ],
    "ア　sandwich",
    oboe=['<span class="en">between A and B ／ between them</span>　「（2つの）間に」']))
H.append(Q(
    "大問4 (4)", "条件を表にして比べる",
    '<div class="en">A piece of furniture for one person to sit on, which has a back, a seat, and four legs.</div><div class="ch">ア desk　　イ horse　　ウ baby　　エ chair</div>',
    [
        "<span class='h'>条件に区切る。</span>① furniture（家具）　② for one person to sit on（1人がすわるための）　③ a back, a seat, and four legs（背もたれ・座る面・4本の脚がある）",
        "<span class='h'>選択肢と表で比べる。</span>"
        + table(["選択肢", "①家具", "②すわる", "③背もたれ・脚4本"], [["ア desk（机）", "○", "×", "×"], ["イ horse（馬）", "×", "", "×"], ["ウ baby（赤ちゃん）", "×", "", "×"], ["エ chair（いす）", "○", "○", "○"]], ok=3, mcols=(1, 2, 3)),
    ],
    "エ　chair",
    oboe=['<span class="en">furniture</span>　「家具」（<b>ファー</b>ニチャー）'],
    miss="four legs（4本の脚）だけで horse や desk を選ぶ。sit on（すわる）まで確かめる。"))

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
    "大問5 (1)", "well（上手に）→ good（上手な）",
    f'<div class="ins">2つの文がほぼ同じ意味になるように、（　）に入る1語を書きなさい。</div><div class="en">They play baseball well.<br>They are {b("　　")} baseball players.</div>',
    [
        "<span class='h'>2つの文を並べて、変わったところを見る。</span>"
        + table(["", "だれが", "動詞", "説明", "何を／何だ"], [
            ["上", "They", "play", "well（上手に）", "baseball"],
            ["下", "They", "are", '<span class="acc">(　　)</span>', "baseball <b>players</b>（選手）"]], mcols=()),
        "<span class='h'>well と空所の役目のちがいを考える。</span>well は play（する）を説明して「<b>上手に</b>する」。下の文の空所は、後ろの players（選手＝人を表す語）を説明する場所なので「<b>上手な</b>選手」にする → <b>good</b>。",
        "<span class='h'>意味を確かめる。</span>「彼らは野球を上手にする」＝「彼らは上手な野球選手だ」。",
    ],
    "good",
    oboe=['<span class="en">動作 ＋ well</span>（上手に～する） ⇔ <span class="en">good ＋ 人・物</span>（上手な～）<br>例 <span class="en">She sings well. ＝ She is a good singer.</span>'],
    kak=kakunin('同じ意味になるように1語を書きなさい。<br><span class="en">Ken swims well. ＝ Ken is a good ( 　　　 ).</span>', "swimmer", "swim well（上手に泳ぐ）＝ a good swimmer（上手な泳ぐ人）。swimmer は m を重ねる。")))
H.append(Q(
    "大問5 (2)", "like ～ → be fond of ～",
    f'<div class="en">I like to fish in the sea.<br>I am {b("　　")} of fishing in the sea.</div>',
    [
        "<span class='h'>2つの文を並べて、変わったところを見る。</span>"
        + table(["", "だれが", "動詞", "何を"], [
            ["上", "I", "<b>like</b>（好きだ）", "<b>to fish</b>（釣りをすること）"],
            ["下", "I", "<b>am</b> <span class='acc'>(　　)</span> <b>of</b>", "<b>fishing</b>（釣りをすること）"]]),
        "<span class='h'>空所の前後とセットになる形を考える。</span>like の代わりに入るのは「am（ ）of」。<b>be fond of ～</b>＝「～が好きだ」。",
        "<span class='h'>of のあとの形を確かめる。</span>of のあとに動詞を置くときは ～ing の形。だから to fish が fishing に変わっている。",
    ],
    "fond",
    oboe=['<span class="en">be fond of ～ing</span>　「～するのが好きだ」（＝ like to ～）'],
    kak=kakunin('同じ意味になるように1語を書きなさい。<br><span class="en">My mother likes to cook. ＝ My mother is fond of ( 　　　 ).</span>', "cooking", "of のあとの動詞は ～ing の形。")))
H.append(Q(
    "大問5 (3)", "so（だから）→ because（なぜなら）",
    f'<div class="en">I didn\'t have a dictionary, so I didn\'t understand this word.<br>I didn\'t understand this word {b("　　")} I didn\'t have a dictionary.</div>',
    [
        "<span class='h'>2つの文の「理由」と「結果」の位置を見る。</span>"
        + table(["", "前半", "つなぐ語", "後半"], [
            ["上", "I didn't have a dictionary<br><b>理由</b>（辞書がなかった）", "<b>so</b>（だから）", "I didn't understand this word<br><b>結果</b>（この語がわからなかった）"],
            ["下", "I didn't understand this word<br><b>結果</b>（この語がわからなかった）", "<span class='acc'>(　　)</span>", "I didn't have a dictionary<br><b>理由</b>（辞書がなかった）"]])
        + "下の文では、理由と結果の順番が逆になっている。",
        "<span class='h'>結果のあとに理由をつなぐ語を入れる。</span>「結果 ＋ <b>because</b> ＋ 理由」＝「…なぜなら～だから」。",
    ],
    "because",
    why="※ as・since にも「～なので」の意味があるが、まずは because を覚えよう。",
    oboe=['<span class="en">理由, so 結果.</span> ＝ <span class="en">結果 because 理由.</span>'],
    miss="上の文と同じ so を入れる。so のあとには結果がくるので、理由の前には置けない。",
    kak=kakunin('同じ意味になるように1語を書きなさい。<br><span class="en">It was rainy, so we stayed home.<br>＝ We stayed home ( 　　　 ) it was rainy.</span>', "because", "結果（家にいた）＋ because ＋ 理由（雨だった）。")))

# ---------------------------------------------------------------- 大問6
H.append("""
<h1 class="dai pb" id="d6">大問6　適語（句）選択（文法）</h1>
<div class="how"><div class="t">文法問題の解き方</div>
<ol>
<li>空所の<b>すぐ前とすぐ後ろ</b>の語、文の最後の「時を表す語」（tomorrow・every day など）を見る。</li>
<li>それを手がかりに、使う文法（未来・3人称単数・現在完了など）を決める。</li>
<li>まちがいの選択肢がなぜ×かも確かめる。</li>
</ol></div>
""")
H.append(Q(
    "大問6 (1)", "未来の「～しなければならない」",
    f'<div class="en">You {b("　　")} help your father tomorrow.</div><div class="ch">ア will must　　イ will have to　　ウ will has to　　エ will had to</div>',
    [
        "<span class='h'>時を表す語を見る。</span>最後に <b>tomorrow</b>（明日）→ 未来の文なので will を使う（選択肢は全部 will つき）。",
        "<span class='h'>will のあとの形を考える。</span>will のあとは<b>動詞の原形</b>（s も ed もつかない形）。ウ has・エ had は原形ではないので×。",
        "<span class='h'>助動詞を2つ並べられるか考える。</span>will も must も「助動詞」（動詞の前について意味をそえる語）なので、2つ並べられない → ア×。must の代わりに同じ意味の <b>have to</b> を使う。"
        + chunks([("You", "あなたは", "主語"), ("will have to", "～しなければならないだろう", "", "k"), ("help", "手伝う", "動詞の原形"), ("your father", "お父さんを", ""), ("tomorrow", "明日", "")]),
    ],
    "イ　will have to",
    oboe=['<span class="en">will have to ＋ 動詞の原形</span>　「～しなければならないだろう」', 'will・can・must は2つ並べない'],
    kak=kakunin('<span class="en">She will ( 　　 ) get up early tomorrow.</span><br>ア must　　イ has to　　ウ have to　　エ had to', "ウ　have to", "will のあとは原形の have to。主語が she でも has にしない。")))
H.append(Q(
    "大問6 (2)", "Who が主語の文（3人称単数）",
    f'<div class="en">Who {b("　　")} to school with you every day?</div><div class="ch">ア go　　イ goes　　ウ going　　エ to go</div>',
    [
        "<span class='h'>主語を見つける。</span>Who のすぐ後ろが空所なので、<b>Who</b>（だれが）が主語。空所には文の動詞が入る。"
        + chunks([("Who", "だれが", "主語", "k"), ("( 　 )", "行く", "動詞", "b"), ("to school", "学校へ", ""), ("with you", "あなたと", ""), ("every day?", "毎日", "")]),
        "<span class='h'>動詞の形を決める。</span>Who が主語のときは、ふつう he や she と同じ<b>3人称単数</b>としてあつかう。every day（毎日）なので現在の文 → go に es をつけて <b>goes</b>。",
        "<span class='h'>ほかの選択肢。</span>going・to go は、それだけでは文の動詞にならない。",
    ],
    "イ　goes",
    oboe=['<span class="en">Who ＋ 動詞(s/es) ～?</span>　「だれが～しますか」'],
    miss="with you の you につられて go にする。主語は you ではなく Who。",
    kak=kakunin('<span class="en">Who ( 　　 ) the piano in your family?</span><br>ア play　　イ plays　　ウ playing　　エ to play', "イ　plays", "Who が主語の現在の文なので、動詞に s をつける。")))
H.append(Q(
    "大問6 (3)", "現在完了の否定文の「まだ」",
    f'<div class="en">We haven\'t done our work {b("　　")}.</div><div class="ch">ア still　　イ already　　ウ yet　　エ just</div>',
    [
        "<span class='h'>文の形を見る。</span>haven't done＝have not ＋ done（do の過去分詞）→ 現在完了の<b>否定文</b>「まだ～していない」。",
        "<span class='h'>否定文の最後に置ける語を選ぶ。</span>"
        + table(["語", "意味", "使う文・位置"], [
            ["yet", "まだ（～ない）", "否定文の最後"],
            ["already", "もう・すでに", "ふつうの文。have と過去分詞の間"],
            ["just", "ちょうど", "ふつうの文。have と過去分詞の間"],
            ["still", "まだ（続いている）", "この文の最後には置かない"]], ok=0),
    ],
    "ウ　yet",
    oboe=['<span class="en">have not ＋ 過去分詞 ～ yet.</span>　「まだ～していない」'],
    kak=kakunin('<span class="en">I haven\'t finished my homework ( 　　 ).</span><br>ア yet　　イ already　　ウ just　　エ ever', "ア　yet", "現在完了の否定文の最後に yet で「まだ～していない」。"),
))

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
    "大問7 (1)", "名詞を後ろから説明する（過去分詞）",
    f'<div class="ins">これは昨日割られた窓です。</div><div class="en">( ア this　イ broken　ウ the window　エ is ) yesterday.</div>',
    [
        "<span class='h'>骨組みを作る。</span>「これは　窓です」→ <b>This is the window.</b>（ア・エ・ウ）",
        "<span class='h'>残りの語の意味を考える。</span>残りは broken。broken は break（割る）の過去分詞で「<b>割られた</b>」。broken yesterday＝「昨日割られた」は、窓を説明する。",
        "<span class='h'>説明のかたまりを、説明する名詞の後ろに置く。</span>英語では、2語以上の説明は名詞の<b>後ろ</b>に置く。"
        + chunks([("This", "これは", "主語"), ("is", "です", "動詞"), ("the window", "窓", "", "k"), "←", ("broken yesterday", "昨日割られた", "どんな窓？")]),
    ],
    "ア → エ → ウ → イ",
    why="This is the window broken yesterday.",
    oboe=['<span class="en">名詞 ＋ 過去分詞 ～</span>　「～された（名詞）」　例 <span class="en">a book written in English</span>（英語で書かれた本）'],
    miss="日本語の順番のまま broken を window の前に置く（This is the broken window yesterday.）。",
    kak=kakunin('並べかえなさい。「これは英語で書かれた手紙です。」<br><span class="en">This is ( written / a letter / in ) English.</span>', "This is a letter written in English.", "a letter（手紙）の後ろに written in English（英語で書かれた）を置く。")))
H.append(Q(
    "大問7 (2)", "one of the ＋ 最上級 ＋ 複数形",
    f'<div class="ins">これは日本で最も高い山の一つです。</div><div class="en">This is ( ア highest　イ the　ウ of　エ one ) mountains in Japan.</div>',
    [
        "<span class='h'>骨組みを確かめる。</span>「これは～です」の <b>This is</b> はもう書いてある。",
        "<span class='h'>日本語をまとまりに分ける。</span>「～の一つ」＝<b>one of</b>、「最も高い」＝<b>the highest</b>。"
        + chunks([("one of", "～の一つ", "", "k"), ("the highest", "最も高い", ""), ("mountains", "山々（複数）", ""), ("in Japan", "日本で", "")]),
        "<span class='h'>複数形を確かめる。</span>one of のあとは「たくさんある中の一つ」なので<b>複数形</b>（mountains）。問題の mountains と合う。",
    ],
    "エ → ウ → イ → ア",
    why="This is one of the highest mountains in Japan.",
    oboe=['<span class="en">one of the ＋ 最上級 ＋ 複数形</span>　「最も～な…の一つ」'],
    kak=kakunin('（　）から正しいほうを選びなさい。「彼は日本で最も有名な歌手の一人です。」<br><span class="en">He is one of the most famous ( singer / singers ) in Japan.</span>', "singers", "one of のあとは複数形。")))
H.append(Q(
    "大問7 (3)", "疑問詞で始まる現在完了の疑問文",
    f'<div class="ins">あなたのお兄さんはどの国へ行ったことがありますか。</div><div class="en">( ア your brother　イ has　ウ what country　エ been ) to?</div>',
    [
        "<span class='h'>文の種類を決める。</span>「～へ行ったことがありますか」＝経験をたずねる文 → <b>Has ＋ 主語 ＋ been to ～?</b>（現在完了の疑問文）。",
        "<span class='h'>疑問詞を先頭に置く。</span>「どの国」＝<b>what country</b>。たずねたい語（疑問詞）は文の最初に置く。",
        "<span class='h'>残りを疑問文の順に並べる。</span>"
        + chunks([("What country", "どの国", "疑問詞", "k"), ("has", "", ""), ("your brother", "あなたのお兄さんは", "主語"), ("been", "行ったことがある", "過去分詞"), ("to?", "～へ", "")]),
    ],
    "ウ → イ → ア → エ",
    why="What country has your brother been to?",
    oboe=['<span class="en">疑問詞 ＋ have/has ＋ 主語 ＋ 過去分詞 ～?</span>', '<span class="en">have been to ～</span>　「～へ行ったことがある」'],
    miss="What country your brother has been to? のように、has を主語の後ろに置く。疑問文では has が主語の前。",
    kak=kakunin('並べかえなさい。「あなたは何回京都に行ったことがありますか。」<br><span class="en">How many times ( you / have / been ) to Kyoto?</span>', "How many times have you been to Kyoto?", "疑問詞のかたまり How many times のあとは have ＋ 主語 ＋ 過去分詞。")))
H.append(Q(
    "大問7 (4)", "名詞を which で後ろから説明する",
    f'<div class="ins">彼女はミーという名前の猫を飼っている。</div><div class="en">She has ( ア called　イ a cat　ウ is　エ which ) Mie.</div>',
    [
        "<span class='h'>骨組みを作る。</span>「彼女は　猫を　飼っている」→ <b>She has a cat</b>（イ）。",
        "<span class='h'>残りの語でかたまりを作る。</span>「ミーと呼ばれる」＝<b>is called Mie</b>（be called ～＝～と呼ばれる）。猫を説明するので、<b>which</b> を先頭につけて a cat の後ろに置く。"
        + chunks([("She", "彼女は", "主語"), ("has", "飼っている", "動詞"), ("a cat", "猫を", "", "k"), "←", ("which is called Mie", "ミーと呼ばれる", "どんな猫？")]),
    ],
    "イ → エ → ウ → ア",
    why="She has a cat which is called Mie.",
    oboe=['<span class="en">物・動物 ＋ which ＋ 動詞 ～</span>　「～する（物・動物）」', '<span class="en">be called ～</span>　「～と呼ばれる」'],
    miss="which called is のように is の位置をまちがえる。「呼ばれる」は is called（be動詞 ＋ 過去分詞）。",
    kak=kakunin('並べかえなさい。「私はポチという名前の犬を飼っています。」<br><span class="en">I have a dog ( is / which / called ) Pochi.</span>', "I have a dog which is called Pochi.", "a dog の後ろに which is called Pochi を置く。")))

# ---------------------------------------------------------------- 正解一覧・確認問題の答え
KEY = [
    ("大問1", "(1) ウ　(2) ウ　(3) ア　(4) エ　(5) イ　(6) エ　(7) イ　(8) ア"),
    ("大問2", "(1) ア　(2) イ　(3) エ　(4) ウ　(5) ウ　(6) ア　(7) イ"),
    ("大問3", "(1) イ　(2) エ　(3) エ　(4) ウ"),
    ("大問4", "(1) エ　(2) イ　(3) ア　(4) エ"),
    ("大問5", "(1) good　(2) fond　(3) because"),
    ("大問6", "(1) イ　(2) イ　(3) ウ"),
    ("大問7", "(1) アエウイ　(2) エウイア　(3) ウイアエ　(4) イエウア"),
]


def tail():
    rows = "".join(f"<tr><td><b>{a}</b></td><td>{x}</td></tr>" for a, x in KEY)
    out = [f'<h1 class="dai pb" id="key">入試問題の正解一覧</h1><table class="key"><tr><th style="width:22mm">大問</th><th>正解</th></tr>{rows}</table>'
           '<p class="small" style="margin-top:2mm">（並べかえは記号を左から順に並べたもの）</p>']
    out.append('<h1 class="dai" style="margin-top:8mm">確認問題の答え</h1>')
    for n, q, a, why in KAK:
        out.append(f'<div class="ka" id="ka{n}"><span class="h">確認問題 {n}</span>　<span class="a">{a}</span><br><span class="small" style="font-size:11.5pt;color:#333">{why}</span></div>')
    return "".join(out)
