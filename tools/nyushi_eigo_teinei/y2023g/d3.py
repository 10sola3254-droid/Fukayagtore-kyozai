# -*- coding: utf-8 -*-
from tk import *

PM = [("第1段落", "小学生のころアイルランドに住んでいた。おもしろい経験を話す"),
      ("第2段落", "セント・パトリックス・デー（3月17日）。人々は<b>緑の服</b>でおどり、通りが緑に【A】。なぜ緑？ → 別名「エメラルドの島」【B】＝国全体が緑でおおわれている"),
      ("第3段落", "その日、緑の服でパレードに参加。伝統的な音楽・服・食べ物を楽しんだ【C】。伝統的な楽器を（演奏できたらいいのに）"),
      ("第4段落", "今は人気になってきている。ニューヨークでも大きなパレード")]

HEAD = daimon(3, "Ayumi の発表（セント・パトリックス・デー）", "18点",
    "Ayumi が、小学生のころ住んでいた<b>アイルランド</b>のお祭り「セント・パトリックス・デー」について発表する。その日、人々は<b>緑の服</b>を着て通りでおどる。"
    "<br>4つの段落。<b>問題ごとに、読む段落は1つだけ。</b>",
    [("問1", "1文を入れる場所（A〜C）", "3点", 2), ("問2", "語の並べかえ（5語）", "4点", 2), ("問3", "I wish I（　）の形を選ぶ", "3点", 3),
     ("問4", "何を着る？（　）に英語を書く", "4点", 3), ("問5", "本文と合う文を選ぶ", "4点", 3)],
    extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "")))

q1 = (qhead("大問3 問1", "1文を入れる場所を選ぶ", "3点") +
 mondai("本文中の【A】～【C】のいずれかに、<span class='en'>At first, that looked very strange to me.</span> という1文を補います。最も適切な場所を一つ選びなさい。") +
 yaru("入れる文「<b>最初は、それは私にはとても奇妙に見えた</b>」の <b>that（それ）</b>が何をさすかを考える。") +
 dougu("that（それ）は前の文の中身", wg("At first,|^that|looked|very strange|to me.", "最初は|それは|～に見えた|とても奇妙|私には", "最初は、それは私にはとても奇妙に見えた。") +
  "<p>入れたあと、<b>前の文</b>が「それ」になり、<b>うしろの文</b>と話がつながれば正解。</p>") +
 first("【A】【B】【C】の<b>前の文</b>を1つずつ読む。", "「奇妙に見えるもの」が前にある所をさがす。") +
 step(1, "【A】の前とうしろ", pmap(PM, 1) +
  wg("So,|^the streets|!become green.|【 A 】|Why do people wear green clothes …?", "だから|通りが|緑になる|（奇妙に見えた）|なぜ人々は緑の服を着るの？",
     "通りが緑になる。【最初は奇妙に見えた】なぜ緑の服を着るの？") +
  "<p>通りが緑だらけ → 「奇妙に見えた」→ 「なぜ？」とつながる。</p>") +
 step(2, "【B】【C】は×", ox([("【A】", "通りが緑になる、のあと", "○", "○", "奇妙 → なぜ？"), ("【B】", "別名の説明のとちゅう", "×", "話", "that がさすものがない"),
                           ("【C】", "楽しんだ、のあと", "×", "逆", "wonderful（すばらしい）と strange（奇妙）が合わない")])) +
 kotae("A") +
 machi(["【C】にする。→ すばらしい時間だった、のあとに「奇妙」は合わない。"]))

q2 = (qhead("大問3 問2", "語を並べかえる（be covered in ～）", "4点") +
 mondai("〔 is / the / whole / covered / country 〕内のすべての語を、正しい順序に並べかえて書きなさい。<br><span class='en'>This name means that〔　　　　　　〕in green, …</span>") +
 yaru("「この名前は、<b>国全体が緑でおおわれている</b>ことを意味する」にする。") +
 dougu("2つの形", dt(["形", "意味"], [["the whole ＋ 名詞", "～全体"], ["be covered in ～", "～でおおわれている"]]) +
  tiles([("the", "", 1, "①"), ("whole", "全体の", 1, "②"), ("country", "国", 1, "③"), ("is", "", 4, "④"), ("covered", "おおわれている", 4, "⑤"), ("in green", "緑で", 0)])) +
 first("that のあとは「<b>だれが（何が）＋どうする</b>」。まず主語をつくる。", "主語が決まれば、動詞はそのうしろ。") +
 step(1, "主語：国全体が", boxes([("the", "", "a"), ("whole", "全体の", "a"), ("country", "国が", "a")])) +
 step(2, "動詞：おおわれている", boxes([("is", "", "a"), ("covered", "おおわれている", "a"), ("in green,", "緑で", "fix")])) +
 kotae("the whole country is covered", ["This name means that〔 <span class='r'>the whole country is covered</span> 〕in green, …"]) +
 machi(["the country whole と書く。→ whole は名詞の前。", "is the whole country covered と書く。→ that のあとはふつうの文の順。"]))

q3 = (qhead("大問3 問3", "I wish I（　）の形を選ぶ", "3点") +
 mondai("<span class='en'>I wish I（　）a traditional Irish instrument.</span><br>ア could play　イ will play　ウ are playing　エ have played") +
 yaru("「伝統的なアイルランドの楽器を<b>演奏できたらいいのに</b>」の形を選ぶ。") +
 dougu("I wish の形（仮定法）", dt(["形", "意味"], [["I wish I <b>could</b> ＋ 動詞", "～<b>できたらいいのに</b>（本当はできない）"]]) +
  "<p>I wish のうしろは<b>過去の形</b>（could・were）。今のことでも過去の形にする。</p>") +
 first("I wish を見たら、すぐ <b>could</b> をさがす。", "I wish ＋ I ＋ could はセットで覚える形。") +
 step(1, "選択肢を消す", ox([("ア", "could play", "○", "○", "I wish ＋ could"), ("イ", "will play", "×", "形", "I wish のあとに will はない"),
                         ("ウ", "are playing", "×", "形", "I のあとに are はない"), ("エ", "have played", "×", "形", "過去の形ではない")])) +
 kotae("ア") +
 machi(["イにする。→「これからやりたい」は will だが、I wish のあとは could。"]))

q4 = (qhead("大問3 問4", "何を着る？（　）に英語を書く", "4点") +
 mondai("<span class='en'>Question: What do people in Ireland wear on Saint Patrick's Day?<br>Answer: They usually（　　　）.</span>") +
 yaru("セント・パトリックス・デーに人々が<b>何を着るか</b>を、本文から写す。") +
 dougu("質問の言葉を使って答える", dt(["質問", "答え"], [["What do people <b>wear</b>?（何を着る？）", "They usually <b>wear</b> ～.（ふつう～を着る）"]])) +
 first("本文で <b>wear / wearing</b> をさがす。", "質問と同じ言葉の所に答えがある。") +
 step(1, "第2段落", pmap(PM, 1) +
  wg("people|are|^wearing|!green clothes", "人々は|～している|着て|緑の服を", "人々は緑の服を着ている。")) +
 step(2, "マスに入れる", boxes([("They usually", "", "fix"), ("wear", "着る", "a"), ("green", "緑の", "a"), ("clothes", "服", "a"), (".", "", "fix")])) +
 kotae("wear green clothes", ["They usually（ <span class='r'>wear green clothes</span> ）."]) +
 machi(["green clothes だけ書く。→ 前に動詞がないので wear から。", "wearing と書く。→ usually のあとは wear。"]))

q5 = (qhead("大問3 問5", "本文と合う文を選ぶ", "4点") +
 mondai("本文の内容と合うものを一つ選びなさい。<br><span class='small'>ア パレードはアイルランドだけで行われる、とアイルランドの人は言う。　イ「エメラルドの島」はこの日から来ている、と信じている。<br>"
        "ウ Ayumi はパレードに参加し、伝統的なアイルランドの音楽を楽しんだ。　エ この日はまだ世界で人気になっていない、と Ayumi は思っている。</span>", "選択肢は英語で書いてあります。上は日本語にしたものです。") +
 yaru("ア〜エを本文とくらべて、<b>×を消していく</b>。") +
 dougu("消し方", "<p>本文と<b>逆</b>・本文に<b>ない</b> → ×。最後に残ったものが答え。</p>") +
 first("ウの joined the parade を第3段落でさがす。", "選択肢の言葉がそのまま本文にあると、見つけやすい。") +
 step(1, "第3段落", pmap(PM, 2) +
  wg("I wore green clothes|^and joined the parade|with my family.|^… because I enjoyed traditional Irish music", "緑の服を着て|パレードに参加した|家族と|伝統的なアイルランドの音楽を楽しんだので",
     "緑の服を着て家族とパレードに参加した。伝統的な音楽を楽しんだ。")) +
 step(2, "選択肢を消す", ox([("ア", "アイルランドだけ", "×", "逆", "ニューヨークでも行われる"), ("イ", "名前はこの日から", "×", "逆", "国全体が緑だから"),
                           ("ウ", "パレードに参加・音楽を楽しんだ", "○", "○", "上の文"), ("エ", "まだ人気でない", "×", "逆", "is becoming popular")])) +
 kotae("ウ") +
 machi(["イにする。→ 本文の言葉を使っているが、関係が逆。"]))

CARDS = [HEAD, q1, q2, q3, q4, q5]
