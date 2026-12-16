# -*- coding: utf-8 -*-
from tk import *

PM = [("はじめ", "妹が小学生になり、ぼく（Toshiya）に自転車の乗り方を教えてとたのんだ"),
      ("ぼくの昔", "ぼくも小学生のとき乗り始めた（並べかえ）【A】。そのとき父が忍耐強く手伝ってくれた"),
      ("古い自転車", "妹に練習してほしくて、車庫から小さい古い自転車を出した【B】。きれいにして「まだ使えて」うれしかった"),
      ("練習", "妹はバランスがとれない → ハンドルを両手で持たせ、後ろを持った【C】。父のように忍耐強く手伝った"),
      ("今", "1週間後、妹はひとりで乗れた。来週、新しい自転車を買う予定")]

HEAD = daimon(3, "Toshiya の英文（妹の自転車の練習）", "18点",
    "中学生の Toshiya が、小学生の妹に自転車の乗り方を教えた話。自分が小さいころ使った古い自転車をきれいにして、父がしてくれたように忍耐強く手伝ったら、妹はひとりで乗れるようになった。",
    [("問1", "語句の並べかえ（started ～ing when I was）", "4点", 2), ("問2", "1文を入れる場所【A】〜【C】", "3点", 2), ("問3", "（　）に入る語句を選ぶ", "3点", 3),
     ("問4", "なぜ古い自転車を出した？（　）をうめる", "4点", 2), ("問5", "本文と合う文を選ぶ", "4点", 3)],
    extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "")))

q1 = (qhead("大問3 問1", "語句を並べかえる（started ～ing）", "4点") +
 mondai("〔 I ／ a bike ／ was ／ when ／ riding 〕を並べかえなさい。<br><span class='en'>I started〔　　　　　〕in elementary school, too.</span>") +
 yaru("「ぼくも<b>小学生のときに</b>、自転車に<b>乗り始めた</b>」の文にする。") +
 dougu("2つのかたまり", tiles([("I started", "ぼくは始めた", 0), ("riding a bike", "自転車に乗ることを", 2, "①"), ("when I was", "～だったとき", 4, "②"), ("in elementary school", "小学校に", 3)]) +
  "<p>started のあとは <b>～ing</b>（～することを）。when のあとは <b>主語＋動詞</b>（I was）。</p>") +
 first("started のすぐあとに riding を置く。", "「何を始めた？」→ 自転車に乗ることを。") +
 step(1, "① 何を始めた？", wg("I started|!riding a bike", "ぼくは始めた|自転車に乗ることを", "自転車に乗り始めた。")) +
 step(2, "② いつ？", wg("^when I was|in elementary school,|too.", "ぼくが～だったとき|小学校に|～も", "小学生のときに。") +
  boxes([("I started", "", "fix"), ("riding", "乗ること", "a"), ("a", "", "a"), ("bike", "自転車", "a"), ("when", "～とき", "a"), ("I", "", "a"), ("was", "", "a"), ("in elementary school, too.", "", "fix")])) +
 kotae("riding a bike when I was", ["I started〔 <span class='r'>riding a bike when I was</span> 〕in elementary school, too."]) +
 machi(["when I was riding a bike と書く。→ 何を始めたかがなくなる。started のすぐあとに riding。", "when was I と書く。→ 疑問文ではないので I was。"]))

q2 = (qhead("大問3 問2", "1文を入れる場所を選ぶ", "3点") +
 mondai("本文中の【A】～【C】のいずれかに、<span class='en'>My sister practiced hard, too.</span> という1文を補います。最も適切な場所を一つ選びなさい。", "妹も一生けんめい練習した。") +
 yaru("入れる文の <b>My sister</b>（妹）と <b>practiced</b>（練習した）が合う場面をさがす。") +
 dougu("見る2つ", dt(["見るところ", "この文では"], [["だれの話？", "<b>妹</b>"], ["いつの話？", "妹が<b>練習しているとき</b>（第3段落）"]])) +
 first("妹が練習を始める文（That weekend, we began to practice）をさがす。", "練習の前の【A】【B】には入らない。") +
 step(1, "【C】の前とうしろ", pmap(PM, 3) +
  wg("I held the back of the bike|for her.|【 C 】", "ぼくは自転車の後ろを持った|妹のために|", "妹のために自転車の後ろを持った。") +
  wg("!My sister practiced hard, too.", "妹も一生けんめい練習した", "（入れる文）") +
  wg("*So,|I tried to help her patiently|like my father.", "だから|忍耐強く手伝おうとした|父のように", "だから、父のように忍耐強く手伝った。") +
  "<p>ぼくが手伝う → 妹<b>も</b>がんばる → <b>だから</b>ぼくも手伝い続けた、とつながる。</p>") +
 kotae("C") +
 machi(["A に入れる。→ A はぼくの小学生のころの話。妹はまだ練習していない。", "B に入れる。→ 古い自転車を出したところ。練習はまだ。"]))

q3 = (qhead("大問3 問3", "（　）に入る語句を選ぶ", "3点") +
 mondai("<span class='en'>I was glad that we could（　）it.</span><br><span class='en'>ア even break　イ never drive　ウ wait for　エ still use</span>") +
 yaru("古い自転車を<b>どうできて</b>うれしかったかを選ぶ。") +
 dougu("選択肢の意味", dt(["", "英語", "意味"], [["ア", "even break", "こわすことさえ"], ["イ", "never drive", "決して運転しない"], ["ウ", "wait for", "待つ"], ["エ", "still use", "<b>まだ使える</b>"]])) +
 first("（　）の<b>前</b>の文を読む。", "前の文の「きれいにした」がヒント。") +
 step(1, "前とうしろ", pmap(PM, 2) + wg("I|!cleaned it up.", "ぼくは|それをきれいにした", "それ（古い自転車）をきれいにした。") +
  "<p>きれいにした → <b>まだ使える</b>。このあと妹はこの自転車で練習する → <b>エ</b>。</p>") +
 kotae("エ", note="still use ＝ まだ使える") +
 machi(["ア（こわす）にする。→ こわれてうれしい、はおかしい。"]))

q4 = (qhead("大問3 問4", "なぜ古い自転車を出した？（　）をうめる", "4点") +
 mondai("<span class='en'>Question: Why did Toshiya bring out his small, old bike from the garage?<br>Answer: Because he wanted his（　　　）.</span>", "Toshiya はなぜ車庫から小さい古い自転車を出したのですか。") +
 yaru("本文の <b>brought out</b>（出した）の文をさがし、<b>because</b> のうしろの理由を写す。") +
 dougu("want 人 to ～（人に～してほしい）", tiles([("wanted", "～してほしかった", 0), ("my sister", "妹に", 2, "人"), ("to practice", "練習して", 4, "to＋元の形"), ("with it", "それで", 3)]) +
  "<p>答えの文は <b>his</b> まで書いてある → my はいらない。</p>") +
 first("本文で <b>brought out</b> に線を引く。", "質問の bring out は、本文では過去形 brought out。") +
 step(1, "because のうしろ", pmap(PM, 2) +
  wg("I brought out a small, old bike|from the garage|*because|I wanted|!my sister|!to practice with it.", "小さい古い自転車を出した|車庫から|なぜなら|～してほしかった|妹に|それで練習して", "妹にそれで練習してほしかったので、車庫から古い自転車を出した。") +
  boxes([("he wanted his", "", "fix"), ("sister", "妹", "a"), ("to", "", "a"), ("practice", "練習する", "a"), ("with", "～で", "a"), ("it", "それ", "a")])) +
 kotae("sister to practice with it", ["Because he wanted his（ <span class='r'>sister to practice with it</span> ）."]) +
 machi(["my sister … と書く。→ his がもうあるので my はいらない。", "sister practice と書く。→ want 人 <b>to</b> ～。", "to practiced と書く。→ to のあとは元の形。"]))

q5 = (qhead("大問3 問5", "本文と合う文を選ぶ", "4点") +
 mondai("<span class='en'>ア Toshiya's sister decided to ride a bike because he told her to do so.<br>イ When Toshiya was learning to ride a bike, his father helped him.<br>"
        "ウ It was hard for Toshiya's sister to balance herself, but he just watched her.<br>エ Toshiya and his sister bought a new bike last week.</span>") +
 yaru("ア〜エの意味を読んで、本文と<b>ちがうところ</b>をさがして消す。") +
 dougu("消し方", "<p>本文と同じ言葉を使っていても、<b>時（last／next）</b>や<b>だれが</b>がちがう文が多い。</p>") +
 first("ア〜エを日本語にする。", "日本語にすると、本文とのちがいが見つけやすい。") +
 step(1, "イの根拠", pmap(PM, 1) + wg("At that time,|!my father helped me|patiently.", "そのとき|父がぼくを手伝ってくれた|忍耐強く", "そのとき（ぼくが自転車を習ったとき）、父が忍耐強く手伝ってくれた。")) +
 step(2, "1つずつ ○×", ox([("ア", "兄に言われたので、妹は自転車に乗ることにした", "×", "逆", "妹が自分から「教えて」とたのんだ"),
                       ("イ", "Toshiya が習っていたとき、父が手伝った", "○", "○", "本文と同じ"),
                       ("ウ", "妹はバランスがとれず、兄は見ていただけ", "×", "逆", "後ろを持って手伝った"),
                       ("エ", "先週、新しい自転車を買った", "×", "時", "買うのは next week（来週）")])) +
 kotae("イ") +
 machi(["エにする。→ 本文の buy a new bike があるが、来週の予定。"]))

CARDS = [HEAD, q1, q2, q3, q4, q5]
