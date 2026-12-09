# -*- coding: utf-8 -*-
from nt import *
import nt
s = Src(nt.KEY, 4)

HEAD = daimon2(4, "長文（物語：レストランの老夫婦）",
    "静かなレストランで、となりの老夫婦の夫が、花の色やサラダの中身を<b>大きな声で</b>くわしく話している。筆者はいらいらして注意しようと立ち上がるが、そのとき<b>白いつえ</b>を見て、"
    "妻は目が見えず、夫が<b>妻の目</b>になっていたと気づく。最後に筆者も、妻のハンカチの色を言葉で伝える話。",
    [("問1", "（㋐）was ～ what to eat", 2), ("問2", "並べかえ It is ～ for 人 to …", 1), ("問3", "like we do to a child の意味", 2), ("問4", "irritated に近い語", 3),
     ("問5", "They はだれか", 2), ("問6", "（㋕）夫が妻に言ったこと", 2), ("問7", "本文と<b>合わない</b>英文", 2)],
    extra=dougu("本文の地図（日本語で）", pm(s) + "<p>第3段落の「白いつえ」で話が大きく変わる。その前と後ろで、筆者の気持ちがどう変わるかを見る。</p>"))

q1 = (qhead("大問4 問1", "（㋐）was ～ what to eat", "") + mondai(s.prob(1)) +
 yaru("「何を食べようか<b>考えていた</b>とき」の（㋐）を選ぶ。前に was がある。") +
 dougu("was ＋ ～ing ＝ ～していた", dt(["形", "意味"], [["was <span class='r'>thinking of</span>", "<span class='r'>考えていた</span>"], ["was thought (of)", "考えられた（受け身）"], ["was think", "×（言わない）"]])) +
 first("（㋐）の前の was を見る。", "was のあとに来られるのは ～ing（していた）か過去分詞（された）。私は「考えていた」側。") +
 step(1, "（㋐）の文", pm(s, 0) + sen(s.S("While I was ( ㋐ )"), "*0", "何を食べようか（㋐）とき、男の人の声が聞こえた。")) +
 step(2, "選択肢を消す", oxs(s, 1)) +
 kotae("②　thinking of", note="考えていた") +
 machi(["③ thought にする。→ was thought は「考えられた」（受け身）。私は考える<b>側</b>。"]))

q2 = (qhead("大問4 問2", "並べかえ It is ～ for 人 to …", "") + mondai(s.prob(2)) +
 yaru("日本文「このサラダは箸の<b>ほうが食べやすい</b>と思う」に合わせて7語を並べ、3番目と5番目を答える。") +
 dougu("It is ～ for 人 to … ＝ 人にとって…するのは～だ", tiles([("it is", "それは～だ", 4), ("easier", "より簡単", 1), ("for me", "私にとって", 2, "人"), ("to eat", "食べるのは", 3)])) +
 first("It is を先に置く。", "この形はいつも It is ～ で始まる。") +
 step(1, "形に入れる", tiles([("it", "5", 4), ("is", "4", 4), ("easier", "1 より簡単", 1), ("for me", "3・6 私にとって", 2), ("to eat", "7・2 食べるのは", 3)])) +
 step(2, "全部並べてから数える",
  boxes([("I think", "", "fix"), ("it", "5", "a"), ("is", "4", "a"), ("easier", "1", "a"), ("for", "3", "a"), ("me", "6", "a"), ("to", "7", "a"), ("eat", "2", "a"), ("this salad …", "", "fix")]) +
  "<p>3番目 ＝ <span class='r'>easier（1）</span>、5番目 ＝ <span class='r'>me（6）</span> → 1－6。</p>") +
 kotae("②　1－6", ["I think it is easier for me to eat this salad with chopsticks."]) +
 machi(["for me を to eat の後ろに置く。→ for 人 は to ～ の<b>前</b>。"]))

q3 = (qhead("大問4 問3", "like we do to a child の意味", "") + mondai(s.prob(3)) +
 yaru("下線部「男性は妻に、私たちが子どもに<b>するように</b>話した」の意味を選ぶ。") +
 dougu("like ＋ 主語 ＋ 動詞 ＝ ～するように", "<p>like のあとに〈主語 ＋ 動詞〉（we do）が来たら「<b>～のように</b>」。do は前の talk（話す）のくり返し。</p>") +
 first("like のすぐ後ろを見る。", "we do（主語 ＋ 動詞）がある → 「好き」ではない。") +
 step(1, "下線部", pm(s, 1) + sen(s.S("The man talked to his wife"), "*1", "男性は、私たちが子どもにするように、妻に話しかけた。") +
  "<p>前の段落で、花の色やサラダの中身を1つずつ大きな声で説明していた → 子どもに話すような話し方。</p>") +
 step(2, "選択肢を消す", oxs(s, 3)) +
 kotae("②", note="男性は妻に子どもに話すような感じで話した") +
 machi(["①・④にする。→ like を「好き」と読んでいる。like ＋ 主語 ＋ 動詞は「～のように」。"]))

q4 = (qhead("大問4 問4", "irritated に近い語", "") + mondai(s.prob(4)) +
 yaru("知らない語 <b>irritated</b> の気持ちを、そのあとの<b>行動</b>から決める。") +
 dougu("so ～ that … ＝ とても～なので…", "<p>「とても irritated なので、<b>静かにしろと言いに</b>立ち上がった」。そんな行動をする気持ちは？</p>") +
 first("irritated のあとの行動を読む。", "「静かにしてと言うために立ち上がった」とある。") +
 step(1, "下線部の文", pm(s, 1) + sen(s.S("I felt so irritated"), "*0 !2", "とてもいらいらしたので、彼に静かにしてと言うために立ち上がった。") +
  "<p>注意しに行く ＝ <b>おこっている</b>。</p>") +
 step(2, "選択肢を消す", oxs(s, 4)) +
 kotae("①　angry", note="おこった") +
 machi(["④ surprised にする。→ おどろいただけなら、注意しに立ち上がらない。"]))

q5 = (qhead("大問4 問5", "They はだれか", "") + mondai(s.prob(5)) +
 yaru("「<b>彼ら</b>は夫婦の夕食をじゃましたくなかった」の「彼ら」がだれかを決めて、合う意味を選ぶ。") +
 dougu("They ＝ すぐ前の文の主語", "<p>すぐ前の文に <b>the other people</b>（ほかの客）がある。じゃましたくないのは <b>the couple's dinner</b>（夫婦の夕食）。</p>") +
 first("下線部のすぐ前の文を読む。", "ほかの客がなぜ静かだったかが書いてある。") +
 step(1, "すぐ前の文と下線部", pm(s, 2) + sen(s.S("I also understood"), "^1", "ほかの人たちがなぜあんなに静かだったのかもわかった。") +
  sen(s.S("They didn't want to interrupt"), "!0", "彼ら（ほかの客）は、夫婦の夕食をじゃましたくなかったのだ。")) +
 step(2, "選択肢を消す", oxs(s, 5)) +
 kotae("③", note="周りの人たちは二人の食事を邪魔したくなかった") +
 machi(["①にする。→「だれが」と「だれの」が逆。They ＝ 周りの人、じゃましないのは夫婦の夕食。"]))

q6 = (qhead("大問4 問6", "（㋕）夫が妻に言ったこと", "") + mondai(s.prob(6)) +
 yaru("筆者がハンカチの色を言葉で伝えたのを聞いて、夫が妻に言ったことを選ぶ。") +
 dougu("夫から見て、筆者は He", "<p>夫は景色を言葉にして妻の「<b>目</b>」になっていた。筆者も同じことをした → 夫が妻に「<b>彼</b>（筆者）<b>も</b>君の目だね」。too ＝ ～も（夫と同じように）。</p>") +
 first("筆者が最後に言ったことを読む。", "ハンカチの色を、目の見えない妻に言葉で伝えている。") +
 step(1, "筆者の言葉", pm(s, (2, 4)) + sen(s.S("He was her eyes!"), "!0", "彼（夫）は彼女の目だったのだ！") +
  sen(s.S("This blue handkerchief"), "!0", "この青いハンカチは美しい空のようで、あなたの青いドレスに合っていますね。")) +
 step(2, "選択肢を消す", oxs(s, 6)) +
 kotae("①　He is your eyes, too.") +
 machi(["② I am にする。→ 夫はもともと目の役。too（～も）に合うのは筆者（He）。"]))

q7 = (qhead("大問4 問7", "本文と<b>合わない</b>英文", "") + mondai(s.prob(7)) +
 yaru("4つのうち、本文と<b>合わないもの</b>を1つ選ぶ（合うものを3つ消す）。") +
 dougu("couple（2人）と woman（1人）", "<p>目が見えないのは<b>妻だけ</b>。夫は見えている（He was her eyes）。「老夫婦（2人とも）」だと逆。</p>") +
 first("①の The old couple couldn't see（老夫婦は目が見えない）を確かめる。", "目が見えないのは2人か、1人か。") +
 step(1, "①を本文で確かめる", pm(s, 2) + sen(s.S("It was a walking stick."), "") + sen(s.S("He was her eyes!"), "!0", "彼（夫）は彼女の目だった！") +
  "<p>夫は見えている → ①「2人とも見えない」は<b>逆</b>。</p>") +
 step(2, "全部の選択肢を確かめる", oxs(s, 7)) +
 kotae("①") +
 machi(["④にする。→ 筆者は注意しようと立ったが、トイレの場所を聞いただけ。本文と同じ。"]))

CARDS = [HEAD, q1, q2, q3, q4, q5, q6, q7]
