# -*- coding: utf-8 -*-
from core import *

ASK3 = asklist([
    (1, "But it was very difficult for me to play it well. を入れる場所", "it（それ）＝ギター。前の文で「ギターをやってみた」"),
    (2, "I（　）the guitar I played when I was young. に入る語句（ア〜エ）", "このあと母がギターを持ってくる"),
    (3, "〔 been / have / the / practicing 〕の並べかえ", "have been ～ing（ずっと～している）"),
    (4, "なぜ母と話しておどろいたか（she could（　））", "I didn't know that my mother could …"),
    (5, "本文と合う文を1つ選ぶ", "だれのギターを使ったか、Aki が上手な理由"),
])

W3 = words([
    ("instrument", "インストゥルメント", "楽器"), ("recently", "リースントリィ", "最近"), ("chance", "チャンス", "機会"),
    ("make a pair", "メイク ア ペア", "ペアをつくる"), ("practice", "プラクティス", "練習する"), ("elementary school", "エレメンタリィ", "小学校"),
    ("advice", "アドヴァイス", "助言"), ("yet", "イェット", "（否定文で）まだ"), ("surprised", "サプライズド", "おどろいた"),
    ("bring", "ブリング", "持ってくる"), ("thanks to ～", "サンクス トゥ", "～のおかげで"), ("get better", "ゲット ベタァ", "上達する"),
    ("make a mistake", "ミステイク", "まちがえる"), ("improve", "インプルーヴ", "上達する"), ("goal", "ゴウル", "目標"),
])

P3 = passage("本文（Daisuke の英文）",
 para("第1段落：音楽の授業でギター") +
 sl("I am a junior high school student / and I love music.", "ぼくは中学生で、 / 音楽が大好きです。") +
 sl("But I couldn't play instruments well / until recently.", "でも楽器をうまく演奏できませんでした / 最近まで。") +
 sl("[[1:One day, / I had a chance to try a guitar / in music class at school.]]", "ある日、 / ギターをやってみる機会がありました / 学校の音楽の授業で。") +
 sl("One of my friends, Aki, and I made a pair / and we practiced with one guitar.", "友達の1人のアキとぼくはペアをつくり、 / 1本のギターで練習しました。") +
 sl("[[5:Aki played the guitar well / because she learned the guitar / when she was an elementary school student.]] / 【 A 】", "アキはギターを上手にひきました / ギターを習っていたので / 小学生のときに。 / 【A】") +
 sl("Then, / our music teacher, Mr. Kishi, / gave me some advice for playing the guitar.", "それから、 / 音楽の岸先生が / ギターのひき方について助言をくれました。") +
 para("第2段落：母のギター") +
 sl("After coming back home, / I said to my mother, / \"I practiced the guitar / but I couldn't play it well yet.\"", "家に帰ってから、 / 母に言いました、 / 「ギターを練習したけど / まだうまくひけないんだ」。") +
 sl("\"Oh, I see. / Do you want to try my guitar? / [[2:I（　）the guitar / I played when I was young,\"]] / my mother said.", "「あら、そうなの。 / 私のギターをためしてみる？ / 私は（　）ギターを / 若いころにひいていた」と / 母は言いました。") +
 sl("[[4:I didn't know / that my mother {{could play the guitar}},]] / [[4:so I was surprised / to hear that.]]", "知りませんでした / 母がギターをひけるとは、 / だからおどろきました / それを聞いて。") +
 sl("[[5:She smiled / and {{brought the guitar from her room}} / and gave it to me.]] / 【 B 】", "母はほほえんで、 / 部屋からギターを持ってきて / ぼくにくれました。 / 【B】") +
 sl("\"Can I play this?\" I asked. / \"Of course!\" said my mother.", "「これ、ひいていいの？」とぼくはたずねました。 / 「もちろん！」と母は言いました。") +
 sl("Thanks to my mother's help and Mr. Kishi's advice, / I started to get better.", "母の助けと岸先生の助言のおかげで、 / ぼくは上達し始めました。") +
 para("第3段落：新しい目標") +
 sl("At the next music class, / I did my best to play the guitar, / but I made some mistakes.", "次の音楽の授業で、 / ギターを一生けんめいひきましたが、 / いくつかまちがえました。") +
 sl("Mr. Kishi and the other students were surprised / because I improved a lot since last time.", "岸先生とほかの生徒たちはおどろきました / 前回からとても上達したので。") +
 sl("Now, / I have a new goal. / 【 C 】", "今、 / 新しい目標があります。 / 【C】") +
 sl("I am going to play the guitar with Aki / at the school festival.", "アキといっしょにギターをひく予定です / 文化祭で。") +
 sl("[[3:We〔 been ／ have ／ the ／ practicing 〕guitar together / every day after school.]]", "ぼくたちは（ずっといっしょにギターを練習しています） / 毎日放課後に。") +
 '<div class="note2">〔注〕instrument 楽器／recently 最近／make a pair ペアをつくる／advice 助言／thanks to ～ ～のおかげで</div>')

q1 = qcard(3, "問1", "3点", "1文を入れる場所を選ぶ",
 prob("本文中の【A】～【C】のいずれかに、<span class='en'>But it was very difficult for me to play it well.</span> という1文を補います。どこに補うのが最も適切ですか。【A】～【C】の中から一つ選びなさい。") +
 askline("「<b>でも</b>、ぼくには<b>それ</b>をうまくひくのはとても<b>難しかった</b>」。But（でも）の前には「うまくいった話」、it＝ギター。") +
 link(1, [("But it was very difficult for me …", "でも ぼくには難しかった", "Aki played the guitar well …【 A 】", "アキはギターを上手にひいた", "←前", "入れる文", "本文"),
          ("（ぼくはうまくひけない）", "", "Then, Mr. Kishi gave me some advice …", "それで先生が助言をくれた", "→後ろ", "入れる文", "本文")]) +
 bub("「アキは<b>上手</b>」→「<b>でも</b>ぼくには難しかった」→「<b>それで</b>先生が助言をくれた」。A に入れると、But と Then の流れがつながる。") +
 ans("A") +
 ox([("【A】", "アキは上手、のあと", "○", "○", "But で対比 → 先生の助言へ"), ("【B】", "母がギターをくれた、のあと", "×", "話", "次は「これひいていい？」。難しかった話が入らない"),
     ("【C】", "新しい目標がある、のあと", "×", "逆", "上達したあとの話。was difficult（過去）と合わない")]) +
 miss("But（でも）の前には<b>反対の内容</b>が来る。前の文と入れる文が「反対」になっているか確かめる。"))

q2 = qcard(3, "問2", "3点", "（　）に入る語句を選ぶ",
 prob("下線部について、（　）にあてはまる最も適切なものを、次のア～エの中から一つ選びなさい。<br><span class='en'>I（　）the guitar I played when I was young.</span><br>ア always break　イ often forget　ウ still have　エ should make") +
 askline("母は「私のギターをためしてみる？　私は若いころひいていたギターを（　）」。") +
 link(2, [("I（　）the guitar I played when I was young", "若いころひいたギターを（　）", "brought the guitar from her room and gave it to me", "部屋からギターを持ってきてくれた", "→", "空欄の文", "本文")]) +
 bub("このあと母は<b>部屋からギターを持ってくる</b> → 今も<b>持っている</b> → <b>still have</b>（今でも持っている）。") +
 ans("ウ") +
 ox([("ア", "いつもこわす", "×", "話", "こわしたら ためせない"), ("イ", "よく忘れる", "×", "話", "ギターを持ってくる話と合わない"),
     ("ウ", "今でも持っている", "○", "○", "部屋から持ってきた"), ("エ", "作るべきだ", "×", "話", "ギターを作る話ではない")]) +
 miss("空欄の<b>あと</b>に起きたこと（ギターを持ってきた）がヒント。前だけでなく後ろも読む。"))

q3 = qcard(3, "問3", "4点", "語を並べかえる",
 prob("〔 been / have / the / practicing 〕内のすべての語を、本文の流れに合うように、正しい順序に並べかえて書きなさい。<br><span class='en'>We〔　　　　　　〕guitar together every day after school.</span>") +
 askline("「ぼくたちは毎日放課後、いっしょに<b>ずっとギターを練習している</b>」の文にする。") +
 steps([("主語 We のあとは動詞。have been ～ing ＝「（今まで）ずっと～している」（現在進行形の継続）。", chunks([("have been practicing", "① ずっと練習している", 3), ("the guitar", "② ギターを", 1)])),
        "楽器の前には <b>the</b> をつける（play the guitar と同じ）→ the guitar。",
        "うしろの together every day after school につながる。"]) +
 grp(ans("have been practicing the"),
     touan("この形で書けば4点", "We〔 <span class='fill'>have been practicing the</span> 〕guitar together every day after school.")) +
 miss("× have practicing been（been は have のすぐあと）　× the have been …（the は guitar の前）"))

q4 = qcard(3, "問4", "4点", "英語の質問に答える（（　）をうめる）",
 prob("本文の内容に関する次の質問の答えとなるように、（　）に適切な英語を書きなさい。<br><span class='en'>Question: Why was Daisuke surprised when he was talking with his mother?<br>Answer: Because he heard that she could（　　　）.</span>") +
 askline("母と話していたとき、Daisuke は<b>なぜおどろいた</b>か。") +
 link(4, [("Why was Daisuke surprised …?", "なぜおどろいた？", "I didn't know that my mother could play the guitar, so I was surprised", "母がギターをひけると知らなかった、だからおどろいた", "→", "質問", "本文")]) +
 bub("so（だから）の前が<b>理由</b>。she could のあとは <b>play the guitar</b>。") +
 grp(ans("play the guitar"),
     touan("この形で書けば4点", "Because he heard that she could（ <span class='fill'>play the guitar</span> ）.")) +
 gen([("play guitar", "play the guitar", "楽器の前に the"), ("played the guitar", "play the guitar", "could のあとは原形"), ("try my guitar", "play the guitar", "母がひけることにおどろいた")]))

q5 = qcard(3, "問5", "4点", "本文と合う文を1つ選ぶ",
 prob("本文の内容と合うものを、次のア～エの中から一つ選びなさい。<br><span class='en'>ア Daisuke couldn't play any instruments because he didn't like music.<br>イ Daisuke used the guitar that his mother brought from her room to practice.<br>"
      "ウ Aki couldn't play the guitar well because Daisuke brought the school guitar to his house.<br>エ Aki played the guitar well because Mr. Kishi taught her how to play it.</span>") +
 askline("ア〜エに1つずつ ○× をつける。") +
 link(5, [("used the guitar that his mother brought from her room", "母が部屋から持ってきたギターを使った", "brought the guitar from her room and gave it to me", "部屋からギターを持ってきてくれた", "＝", "選択肢イ", "本文")]) +
 bub("母が持ってきたギターで練習 → 上達した（Thanks to my mother's help）。イは本文と同じ内容。") +
 ans("イ") +
 ox([("ア", "音楽がきらいだから楽器がひけなかった", "×", "逆", "I love music（音楽が大好き）"),
     ("イ", "母が部屋から持ってきたギターで練習した", "○", "○", "brought the guitar from her room"),
     ("ウ", "Daisuke が学校のギターを持ち帰ったので、アキはひけなかった", "×", "話", "そんな話はない。アキは上手"),
     ("エ", "岸先生に習ったからアキは上手", "×", "話", "小学生のときに習っていたから")]) +
 miss("エは本文の言葉（Mr. Kishi・played the guitar well）を使っているが、<b>理由がちがう</b>。because のあとを本文と比べる。"))

D3 = dict(n=3, title="Daisuke の英文（ギターの練習）", pt="18点", head=ASK3 + W3 + P3, qs=[q1, q2, q3, q4, q5])
