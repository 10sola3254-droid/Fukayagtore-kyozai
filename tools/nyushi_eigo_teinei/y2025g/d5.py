# -*- coding: utf-8 -*-
from tk import *

PM = [("第1段落", "図書館に漫画本を読みに行ったが、なかった。代わりに世界のことわざの本を見つけた"),
      ("第2段落", "日本のことわざの本も読んだ。お気に入りは「石の上にも三年」＝がんばり続ければ最後にはよくなる"),
      ("第3段落", "反対の意味の2つのことわざ：「虎穴に入らずんば虎子を得ず」と「石橋をたたいて渡る」"),
      ("第4段落", "質問：図書館は漫画本を置くべきでしょうか？")]

HEAD = daimon(5, "Mr. McDonald のスピーチ（ことわざ）", "12点",
    "ALT の Mr. McDonald が、図書館で読んだ<b>ことわざの本</b>について話す。最後に質問「図書館は漫画本を置くべき？」",
    [("問1", "（　）に入る1語を本文からぬき出す", "3点", 3), ("問2", "本文と合う文を選ぶ（日本語の選択肢）", "3点", 3), ("問3", "自分の意見を3文以上で書く", "6点", 2)],
    extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "") + "<p>問3（6点）は、本文が読めなくても<b>型だけで書ける</b>。先に問3をやってもよい。</p>"))

q1 = (qhead("大問5 問1", "（　）に入る1語を本文からぬき出す", "3点") +
 mondai("本文の内容に合うように、（　）にあてはまる最も適切な1語を、本文中から抜き出して書きなさい。<br><span class='en'>If you don't stop trying, the situation may be（　）someday.</span>") +
 yaru("「がんばるのをやめなければ、いつか状況は（　）かもしれない」。これと<b>同じ意味の文</b>を本文でさがす。") +
 dougu("問題の文は本文の「言いかえ」",
  dt(["問題の文", "本文の文"], [["don't stop trying（やめない）", "keep trying（がんばり続ける）"], ["the situation（状況）", "things（物事）"], ["someday（いつか）", "in the end（最後には）"]])) +
 first("本文で trying をさがす。", "問題の trying と同じ語が第2段落にある。") +
 step(1, "第2段落「石の上にも三年」の意味", pmap(PM, 1) +
  wg("if you|^keep trying|and never give up,|things|will be|!better|^in the end", "もし～なら|がんばり続ける|決してあきらめない|物事は|～になる|よりよく|最後には", "がんばり続けて決してあきらめなければ、最後には物事はよくなる。")) +
 kotae("better", ["If you don't stop trying, the situation may be（ <span class='r'>better</span> ）someday."]) +
 machi(["warm と書く。→ 温かくなるのは石（たとえの部分）。", "worse と書く。→ worse（もっと悪く）はイタリアのことわざ。"]))

q2 = (qhead("大問5 問2", "本文と合う文を選ぶ（日本語の選択肢）", "3点") +
 mondai("本文の内容と合うものを選びなさい。<br>ア ことわざについての本は、Mr. McDonald の自宅にあった。<br>イ Mr. McDonald は、日本で使われていることわざについての本を読んだ。<br>"
        "ウ Mr. McDonald は、日本では、二つのことわざが同じ意味で使われていることを知った。<br>エ Mr. McDonald は、図書館で日本の漫画本を読むことを楽しんだ。") +
 yaru("選択肢の日本語のキーワードを英語にして本文をさがし、×を消していく。") +
 dougu("キーワードを英語に",
  dt(["日本語", "英語"], [["自宅", "home / house"], ["日本で使われている", "used in Japan"], ["同じ意味", "same meaning"], ["反対の意味", "opposite meanings"], ["漫画本", "comic books"]])) +
 first("本文で used in Japan をさがす。", "イの「日本で使われている」がそのまま英語である。") +
 step(1, "第2段落", pmap(PM, 1) +
  wg("Some of the books|I read|were about|the proverbs|^used in Japan.", "本のいくつかは|私が読んだ|～についてだった|ことわざ|日本で使われている", "私が読んだ本のいくつかは、日本で使われていることわざについてだった。")) +
 step(2, "選択肢を消す",
  ox([("ア", "本は自宅にあった", "×", "ない", "本は図書館で見つけた"), ("イ", "日本で使われていることわざの本を読んだ", "○", "○", "上の文"),
      ("ウ", "2つのことわざが同じ意味", "×", "逆", "opposite meanings（<b>反対</b>の意味）"), ("エ", "図書館で漫画本を楽しんだ", "×", "逆", "図書館に漫画本は<b>なかった</b>")])) +
 kotae("イ") +
 machi(["ウを選ぶ。→ opposite は「反対の」。same（同じ）ではない。"]))

q3 = (qhead("大問5 問3", "自分の意見を3文以上で書く", "6点") +
 mondai("Should a library have comic books? について、空欄 A に3文以上の英文を書きなさい。<br>"
        "〔条件〕① 1文目は、あるべきかあるべきではないかを <b>A library should</b> に続けて書く。② 2文目以降は、その理由が伝わるように、2文以上で書く。") +
 yaru("① 置くべきか（1文）＋ ② 理由（2文）＝ <b>3文</b>。型に入れるだけ。") +
 dougu("6点をとる型（3文）",
  dt(["文", "型", "ポイント"], [["1文目", "A library should <b>have comic books</b> .<br>A library should <b>not have comic books</b> .", "問題の文をそのまま使う"],
     ["2文目", "<b>理由1</b> .", "～できる・～だ"], ["3文目", "<b>Also, 理由2</b> .", "Also＝また"]])) +
 first("理由を<b>英語で2つ書けるほう</b>を選ぶ（本当の気持ちでなくてよい）。", "採点されるのは英語の正しさ。") +
 step(1, "1文目",
  boxes([("A library should", "", "fix"), ("have", "置く", "a"), ("comic", "漫画", "a"), ("books.", "本", "a")])) +
 step(2, "2文目・3文目",
  dt(["立場", "そのまま使える文", "意味"], [["置くべき", "Comic books are easy to read.", "漫画本は読みやすい。"], ["置くべき", "Also, they can be the first step for reading books.", "また、本を読む最初の一歩になる。"],
     ["置くべきでない", "Students can read comic books at home.", "生徒は漫画本を家で読める。"], ["置くべきでない", "Also, a library should have more books for studying.", "また、図書館は勉強の本をもっと置くべき。"]])) +
 kotae("下の答案の形（3文）", ["A library should <span class='r'>have comic books</span>.", "<span class='r'>Comic books are easy to read.</span>", "<span class='r'>Also, they can be the first step for reading books.</span>"]) +
 machi(["I think a library should … と書く。→ 条件どおり A library should で始める。", "A library should has と書く。→ should のあとは元の形（have）。", "理由が1文だけ。→ Also, ～ で2つ目を足す。"]))

CARDS = [HEAD, q1, q2, q3]
