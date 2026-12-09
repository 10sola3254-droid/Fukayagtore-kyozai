# -*- coding: utf-8 -*-
from tk import *

PM = [("第1段落", "教室の道具が変わった：今はプロジェクター・スクリーン。Ms. King が中学生のころは黒板だけ"),
      ("第2段落", "小学校の教科担任制がふえている。ある生徒「最初は緊張 → 今はうれしい」"),
      ("第3段落", "質問：教室で先生・友達と学ぶのと、家で動画で学ぶのと、どちらが好き？")]

HEAD = daimon(5, "Ms. King のスピーチ（学校の変化）", "12点",
    "ALT の Ms. King が、日本の学校の変化について話す。①教室の道具（昔は黒板だけ → 今はプロジェクター）　②小学校の教科担任制　③最後に質問「教室で学ぶのと、家で動画で学ぶのと、どちらが好き？」",
    [("問1", "（　）に入る1語を本文からぬき出す", "3点", 3), ("問2", "本文と合う文を選ぶ（日本語の選択肢）", "3点", 3), ("問3", "自分の考えを3文以上で書く", "6点", 2)],
    extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "") + "<p>問3（6点）は、本文が読めなくても<b>型だけで書ける</b>。先に問3をやってもよい。</p>"))

q1 = (qhead("大問5 問1", "（　）に入る1語を本文からぬき出す", "3点") +
 mondai("本文の内容に合うように、次の英文の（　）にあてはまる最も適切な1語を、本文中から抜き出して書きなさい。<br><span class='en'>New teaching tools, such as projectors and screens, are（　　）when students study at school.</span>") +
 yaru("新しい道具（プロジェクターなど）は「<b>どんな</b>」ものか。本文で tools（道具）を説明している1語をさがす。") +
 dougu("are（　）には「ようす」の言葉が入る",
  "<p>are のあとの1語は「<b>どんな</b>」を表す言葉（ようすの言葉＝形容詞）。本文で <b>tools</b> のすぐ前についている言葉をさがす。</p>") +
 first("本文で <b>tools</b> という言葉をさがす。", "（　）は tools（道具）の説明。同じ tools のそばに答えがある。") +
 step(1, "tools のすぐ前の1語", pmap(PM, 0) +
  wg("Without|all the|!useful|^tools|we have now,", "～がなかったら|すべての|役に立つ|道具|今ある", "今ある、役に立つ道具がすべてなかったら、") +
  "<p>tools の前の <span class='r'>useful</span>（役に立つ）。「授業がわかりやすくなる」という話とも合う。</p>") +
 kotae("useful", ["New teaching tools, such as projectors and screens, are（ <span class='r'>useful</span> ）when students study at school."]) +
 machi(["new と書く。→ New は文の最初にもうある。", "usefull とつづる。→ 本文のとおり useful（l は1つ）。ぬき出しは本文をそのまま写す。"]))

q2 = (qhead("大問5 問2", "本文と合う文を選ぶ（日本語の選択肢）", "3点") +
 mondai("本文の内容と合うものを、ア～エの中から一つ選びなさい。<br>ア プロジェクターやスクリーンによって、生徒は授業を理解することに苦労している。<br>イ 教科によって先生が変わるので、ある小学生は今でも緊張している。<br>"
        "ウ Ms. King が中学生の頃、授業は黒板を使って行われていた。<br>エ 教科担任制を採用する学校は、減ってきている。") +
 yaru("選択肢の日本語の<b>キーワードを英語にして</b>本文をさがし、×を消していく。") +
 dougu("「今」と「昔」、「ふえた」と「減った」",
  dt(["英語", "意味"], [["at first", "最初は（昔）"], ["now", "今は"], ["when I was a junior high school student", "私が中学生だったころ"], ["more and more", "ますますふえる"], ["without ～", "～がなかったら"]])) +
 first("イ・エのような「今でも」「減って」に印をつける。", "時と、ふえた／減ったが逆になっている選択肢が多い。") +
 step(1, "ウの根拠を1語ずつ", pmap(PM, 0) +
  wg("*when|^I was|^a junior high school student,|we|only had|!a blackboard", "～のとき|私が～だった|中学生|私たちは|～しかなかった|黒板", "私が中学生だったころ、黒板しかなかった。")) +
 step(2, "ほかの選択肢を消す",
  ox([("ア", "道具のせいで、授業の理解に苦労している", "×", "逆", "道具が<b>なかったら</b>苦労した（without）"),
      ("イ", "ある小学生は<b>今でも</b>緊張している", "×", "時", "nervous at first（最初は）→ happy now（今はうれしい）"),
      ("ウ", "Ms. King が中学生の頃、授業は黒板で", "○", "○", "上の文"), ("エ", "教科担任制の学校は<b>減って</b>いる", "×", "逆", "more and more（ますますふえている）")])) +
 kotae("ウ") +
 machi(["「緊張」が本文にあるのでイにする。→ 緊張は<b>最初</b>だけ。今はうれしい。"]))

q3 = (qhead("大問5 問3", "自分の考えを3文以上で書く", "6点") +
 mondai("Ms. King の質問（教室で先生や友達と学ぶことと、家で動画を見て学ぶことの、どちらが好きか）について、空欄 A に3文以上の英文を書きなさい。<br>"
        "〔条件〕① 1文目は、どちらが好きかを <b>I like studying</b> に続けて書く。② 2文目以降は、その理由が伝わるように、2文以上で書く。") +
 yaru("① どちらが好きか（1文）＋ ② 理由（2文）＝ <b>3文</b>。型に入れるだけ。") +
 dougu("6点をとる型（3文）",
  dt(["文", "型", "ポイント"], [["1文目", "I like studying <b>＿＿＿</b> .", "本文の言葉をそのまま写す"], ["2文目", "<b>I can ＋ 動詞</b> ～ .", "理由1（できること）"], ["3文目", "<b>Also, I can ＋ 動詞</b> ～ .", "理由2（Also＝また）"]]) +
  "<p>本文の言葉：教室 → <b>in a classroom with teachers and friends</b>　家 → <b>by watching videos at home</b></p>") +
 first("理由を<b>英語で2つ書けるほう</b>を選ぶ（本当の気持ちでなくてよい）。", "採点されるのは英語の正しさ。書きやすいほうを選べば、ミスが減る。") +
 step(1, "1文目：本文の言葉を写す",
  boxes([("I like studying", "", "fix"), ("in", "～で", "a"), ("a", "1つの", "a"), ("classroom", "教室", "a"), ("with", "～と", "a"), ("teachers", "先生", "a"), ("and", "と", "a"), ("friends.", "友達", "a")])) +
 step(2, "2文目・3文目：I can ～ ／ Also, I can ～",
  dt(["どちら", "そのまま使える文", "意味"], [["教室", "I can ask my teachers questions.", "先生に質問できる。"], ["教室", "Also, I can learn different ideas from my friends.", "また、友達からちがう考えを学べる。"],
     ["家", "I can watch the videos again and again.", "動画を何度も見られる。"], ["家", "Also, I can study at my own speed.", "また、自分のペースで勉強できる。"]]) +
  "<p>can のあとの動詞は<b>元の形</b>（ask・learn・watch・study）。</p>") +
 kotae("下の答案の形（3文）", ["I like studying <span class='r'>in a classroom with teachers and friends</span>.", "<span class='r'>I can ask my teachers questions.</span>", "<span class='r'>Also, I can learn different ideas from my friends.</span>"]) +
 machi(["I like study と書く。→ 問題に書いてある I like studying をそのまま使う。", "理由を1文しか書かない。→ Also, ～ で2つ目を足して、合計3文。", "I can asked と書く。→ can のあとは元の形（ask）。"]))

CARDS = [HEAD, q1, q2, q3]
