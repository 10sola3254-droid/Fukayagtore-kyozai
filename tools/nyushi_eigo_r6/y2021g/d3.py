# -*- coding: utf-8 -*-
from core import *

ASK3 = asklist([
    (1, "〔 I / a bike / was / when / riding 〕の並べかえ", "started ～ing（～し始めた）＋ when I was ～（～だったとき）"),
    (2, "My sister practiced hard, too. を入れる場所", "too（～も）＝だれかと同じ。妹が練習している場面"),
    (3, "I was glad that we could（　）it. に入る語句（ア〜エ）", "古い自転車を、きれいにした"),
    (4, "なぜ古い自転車を出したか（he wanted his（　））", "because I wanted my sister to …"),
    (5, "本文と合う文を1つ選ぶ", "だれがだれを手伝ったか、新しい自転車はいつ買うか"),
])

W3 = words([
    ("younger sister", "ヤンガァ スィスタァ", "妹"), ("elementary school", "エレメンタリィ", "小学校"), ("show 人 how to ～", "ショウ ハウ", "人に～のしかたを見せる"),
    ("ride", "ライド", "乗る（過去形 rode）"), ("patiently", "ペイシェントリィ", "忍耐強く"), ("for the first time", "ファースト タイム", "初めて"),
    ("bring out", "ブリング アウト", "持ち出す（過去形 brought）"), ("garage", "ガラーヂ", "車庫"), ("want 人 to ～", "ワント", "人に～してほしい"),
    ("clean up", "クリーン アップ", "きれいにする"), ("glad", "グラッド", "うれしい"), ("balance", "バランス", "バランスをとる"),
    ("hold", "ホウルド", "持つ（過去形 held）"), ("handlebar", "ハンドゥルバー", "ハンドル"), ("all by herself", "バイ ハーセルフ", "ひとりで"),
])

P3 = passage("本文（Toshiya の英文）",
 para("第1段落：妹が自転車を習いたい") +
 sl("My younger sister started / to go to elementary school / last year.", "妹は始めました / 小学校に行くことを / 去年。") +
 sl("One day in spring, / she asked me / to show her how to ride a bike.", "春のある日、 / 妹はぼくにたのみました / 自転車の乗り方を見せてと。") +
 sl("[[1:I started〔 I ／ a bike ／ was ／ when ／ riding 〕 / in elementary school, too.]] / 【 A 】", "ぼくも（自転車に乗り始めました / 小学生のときに）。 / 【A】") +
 sl("[[5:At that time, / my father helped me patiently.]]", "そのとき、 / 父がぼくを忍耐強く手伝ってくれました。") +
 sl("I practiced hard.", "ぼくは一生けんめい練習しました。") +
 sl("I remember / my father looked very happy / when I rode a bike for the first time.", "ぼくはおぼえています / 父がとてもうれしそうだったのを / ぼくが初めて自転車に乗れたとき。") +
 para("第2段落：古い自転車") +
 sl("[[4:The next day, / I brought out a small, old bike / from the garage / because I wanted {{my sister to practice with it}}.]] / 【 B 】", "次の日、 / 小さな古い自転車を出しました / 車庫から / 妹にそれで練習してほしかったので。 / 【B】") +
 sl("It was my first bike, / and I practiced with it / when I was younger.", "それはぼくの最初の自転車で、 / それで練習しました / もっと小さいころに。") +
 sl("[[3:I cleaned it up.]] / [[3:I was glad / that we could（　）it.]]", "ぼくはそれをきれいにしました。 / うれしかったです / それを（　）ことができて。") +
 para("第3段落：いっしょに練習") +
 sl("[[2:That weekend, / we began to practice with the bike.]]", "その週末、 / ぼくたちはその自転車で練習を始めました。") +
 sl("When my sister tried to ride the bike / for the first time, / she couldn't balance herself well.", "妹が自転車に乗ろうとしたとき / 初めて、 / うまくバランスがとれませんでした。") +
 sl("I told her / to hold the handlebars with both hands / and I held the back of the bike for her. / 【 C 】", "ぼくは言いました / 両手でハンドルを持つように / そして妹のために自転車の後ろを持ちました。 / 【C】") +
 sl("[[2:So, / I tried to help her patiently / like my father.]]", "だから、 / ぼくは妹を忍耐強く手伝おうとしました / 父のように。") +
 para("第4段落：ひとりで乗れた") +
 sl("A week later, / she could finally ride the bike / all by herself!", "1週間後、 / 妹はついに自転車に乗れました / ひとりで！") +
 sl("She was really happy / and I was happy for her.", "妹はとてもうれしそうで、 / ぼくも妹のことがうれしかったです。") +
 sl("[[5:Now, / we're going to buy her a new bike / next week.]]", "今、 / 妹に新しい自転車を買う予定です / 来週。") +
 '<div class="note2">〔注〕patiently 忍耐強く／garage 車庫／balance ～ ～のバランスをとる／handlebar ハンドル／all by herself ひとりで</div>')

q1 = qcard(3, "問1", "4点", "語句を並べかえる",
 prob("〔 I / a bike / was / when / riding 〕内のすべての語句を、本文の流れに合うように、正しい順序に並べかえて書きなさい。<br><span class='en'>I started〔　　　　　　〕in elementary school, too.</span>") +
 askline("「ぼくも<b>小学生のときに</b>自転車に<b>乗り始めた</b>」の文にする。") +
 steps([("started のあとは <b>～ing</b>（～し始めた）。何に乗る？ → <b>riding a bike</b>。", chunks([("riding a bike", "① 自転車に乗ることを", 1), ("when I was", "② ～だったときに", 3)])),
        "when のあとは <b>主語＋動詞</b>（I was）。うしろの in elementary school とつながって「小学校にいたとき＝小学生のとき」。"]) +
 grp(ans("riding a bike when I was"),
     touan("この形で書けば4点", "I started〔 <span class='fill'>riding a bike when I was</span> 〕in elementary school, too.")) +
 miss("× when I was riding a bike（「自転車に乗っていたとき…を始めた」になり、何を始めたかがなくなる）"))

q2 = qcard(3, "問2", "3点", "1文を入れる場所を選ぶ",
 prob("本文中の【A】～【C】のいずれかに、<span class='en'>My sister practiced hard, too.</span> という1文を補います。どこに補うのが最も適切ですか。【A】～【C】の中から一つ選びなさい。") +
 askline("「<b>妹も</b>一生けんめい練習した」。妹が自転車で<b>練習している場面</b>で、ぼくも何かがんばっている所。") +
 link(2, [("My sister practiced hard, too.", "妹も一生けんめい練習した", "I held the back of the bike for her.【 C 】", "ぼくは自転車の後ろを持った", "←前", "入れる文", "本文"),
          ("（妹もがんばった）", "", "So, I tried to help her patiently like my father.", "だから父のように忍耐強く手伝った", "→後ろ", "入れる文", "本文")]) +
 bub("妹が練習を始めたのは第3段落（That weekend …）。ぼくが手伝う → 妹<b>も</b>がんばる → <b>だから</b>ぼくも忍耐強く手伝った。C に入れると流れがつながる。") +
 ans("C") +
 ox([("【A】", "ぼくが小学生のころの話", "×", "話", "妹はまだ練習を始めていない"),
     ("【B】", "古い自転車を出した、のあと", "×", "話", "次は「それはぼくの最初の自転車」。練習はまだ"),
     ("【C】", "自転車の後ろを持った、のあと", "○", "○", "妹の練習の場面 → So で手伝う")]) +
 miss("入れる文の<b>主語（My sister）</b>と<b>時（いつの話か）</b>を見る。A はぼくの昔の話なので、妹の練習は入らない。"))

q3 = qcard(3, "問3", "3点", "（　）に入る語句を選ぶ",
 prob("下線部について、（　）にあてはまる最も適切なものを、次のア～エの中から一つ選びなさい。<br><span class='en'>I was glad that we could（　）it.</span><br>ア even break　イ never drive　ウ wait for　エ still use") +
 askline("古い自転車を<b>きれいにした</b>。そして「それを（　）ことができてうれしかった」。") +
 link(3, [("we could（　）it", "それを（　）できた", "I cleaned it up.", "それをきれいにした", "←", "空欄の文", "本文")]) +
 bub("小さいころ乗った古い自転車をきれいにした → <b>まだ使える</b> → <b>still use</b>（まだ使う）。このあと妹はこの自転車で練習する。") +
 ans("エ") +
 ox([("ア", "こわすことさえできた", "×", "逆", "こわしてうれしい、はおかしい"), ("イ", "決して運転しない", "×", "話", "このあと妹が乗って練習する"),
     ("ウ", "待つ", "×", "話", "自転車を待つ話ではない"), ("エ", "まだ使える", "○", "○", "きれいにして、妹の練習に使う")]) +
 miss("空欄の<b>前</b>（きれいにした）と<b>後ろ</b>（その自転車で練習した）の両方から考える。"))

q4 = qcard(3, "問4", "4点", "英語の質問に答える（（　）をうめる）",
 prob("本文の内容に関する次の質問の答えとなるように、（　）に適切な英語を書きなさい。<br><span class='en'>Question: Why did Toshiya bring out his small, old bike from the garage?<br>Answer: Because he wanted his（　　　）.</span>") +
 askline("Toshiya は<b>なぜ</b>古い自転車を車庫から出したか。") +
 link(4, [("Why did Toshiya bring out his small, old bike …?", "なぜ古い自転車を出した？", "because I wanted my sister to practice with it", "妹にそれで練習してほしかったから", "→", "質問", "本文")]) +
 bub("because のあとが<b>理由</b>。want 人 to ～＝人に～してほしい。答えの文は his なので、my sister → his のあとは <b>sister to practice with it</b>。") +
 grp(ans("sister to practice with it"),
     touan("この形で書けば4点", "Because he wanted his（ <span class='fill'>sister to practice with it</span> ）.")) +
 gen([("my sister to practice …", "sister to …", "his がもうあるので my はいらない"), ("sister practice with it", "sister to practice", "want 人 <b>to</b> ～"),
      ("sister to practiced", "sister to practice", "to のあとは原形")]))

q5 = qcard(3, "問5", "4点", "本文と合う文を1つ選ぶ",
 prob("本文の内容と合うものを、次のア～エの中から一つ選びなさい。<br><span class='en'>ア Toshiya's sister decided to ride a bike because he told her to do so.<br>イ When Toshiya was learning to ride a bike, his father helped him.<br>"
      "ウ It was hard for Toshiya's sister to balance herself, but he just watched her.<br>エ Toshiya and his sister bought a new bike last week.</span>") +
 askline("ア〜エに1つずつ ○× をつける。") +
 link(5, [("When Toshiya was learning to ride a bike, his father helped him.", "乗り方を習っていたとき、父が手伝った", "At that time, my father helped me patiently.", "そのとき、父が忍耐強く手伝ってくれた", "＝", "選択肢イ", "本文")]) +
 bub("At that time＝ぼくが自転車に乗り始めたとき。父が手伝ってくれた → イは本文と同じ内容。") +
 ans("イ") +
 ox([("ア", "兄に言われたから妹は乗ることにした", "×", "逆", "妹が自分から「教えて」とたのんだ"),
     ("イ", "Toshiya が習っていたとき、父が手伝った", "○", "○", "my father helped me patiently"),
     ("ウ", "妹はバランスがとれず、兄は見ていただけ", "×", "逆", "後ろを持って手伝った"),
     ("エ", "先週新しい自転車を買った", "×", "時", "買うのは next week（来週）")]) +
 miss("エは本文の言葉（buy her a new bike）を使っているが、<b>時がちがう</b>（last week ↔ next week）。"))

D3 = dict(n=3, title="Toshiya の英文（妹の自転車の練習）", pt="18点", head=ASK3 + W3 + P3, qs=[q1, q2, q3, q4, q5])
