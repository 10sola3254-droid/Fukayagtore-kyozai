# -*- coding: utf-8 -*-
from tk import *

PM = [("はじめ", "ぼく（Daisuke）は音楽が好き。でも楽器はうまくひけなかった"),
      ("授業", "音楽の授業でアキとペアでギター。アキは小学生のとき習っていたので上手【A】→ 岸先生が助言"),
      ("家で", "母に話す →「私が若いころひいたギターを（　）」。<b>母がギターをひけると知らなかった → おどろいた</b>"),
      ("母", "母は部屋からギターを持ってきてくれた【B】→ 母の助けと先生の助言で上達"),
      ("次の授業", "まちがえたけど、先生たちがおどろくほど上達した"),
      ("今", "新しい目標【C】：文化祭でアキとギター。毎日放課後いっしょに練習（並べかえ）")]

HEAD = daimon(3, "Daisuke の英文（ギターを始めた話）", "18点",
    "中学生の Daisuke が、音楽の授業でギターをやってみたが、うまくひけなかった。母が若いころひいていたギターを貸してくれて、岸先生の助言もあり、上達した。今は文化祭でアキとひくのが目標。",
    [("問1", "1文を入れる場所【A】〜【C】", "3点", 2), ("問2", "（　）に入る語句を選ぶ", "3点", 3), ("問3", "語の並べかえ（have been ～ing）", "4点", 2),
     ("問4", "なぜおどろいた？（　）をうめる", "4点", 2), ("問5", "本文と合う文を選ぶ", "4点", 3)],
    extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "")))

q1 = (qhead("大問3 問1", "1文を入れる場所を選ぶ", "3点") +
 mondai("本文中の【A】～【C】のいずれかに、<span class='en'>But it was very difficult for me to play it well.</span> という1文を補います。最も適切な場所を一つ選びなさい。", "でも、ぼくにはそれをうまくひくのはとても難しかった。") +
 yaru("入れる文の <b>But</b>（でも）と <b>it</b>（それ＝ギター）が、前の文とつながる場所をさがす。") +
 dougu("But の前後", "<p><b>But</b> の前とうしろは<b>反対の内容</b>になる。「アキは上手」→「<b>でも</b>ぼくには難しい」。</p>") +
 first("【A】の前の文を読む。", "But の前には「うまくいった話」が来るはず。") +
 step(1, "【A】の前とうしろ", pmap(PM, 1) +
  wg("Aki played the guitar well|because she learned the guitar|when she was an elementary school student.|【 A 】", "アキはギターを上手にひいた|習っていたので|小学生のときに|", "アキは小学生のとき習っていたので上手だった。") +
  wg("*But|it was very difficult for me|to play it well.", "でも|ぼくにはとても難しかった|それをうまくひくのは", "でも、ぼくにはうまくひくのは難しかった。") +
  wg("*Then,|Mr. Kishi|gave me some advice.", "それで|岸先生が|助言をくれた", "それで、岸先生が助言をくれた。") +
  "<p>上手（アキ）→ でも難しい（ぼく）→ それで先生が助言、とつながる。</p>") +
 kotae("A") +
 machi(["B に入れる。→ B の前は「母がギターをくれた」。まだひいていない。"]))

q2 = (qhead("大問3 問2", "（　）に入る語句を選ぶ", "3点") +
 mondai("<span class='en'>I（　）the guitar I played when I was young.</span><br><span class='en'>ア always break　イ often forget　ウ still have　エ should make</span>") +
 yaru("（　）のあとで母が<b>何をしたか</b>を見て、合う語句を選ぶ。") +
 dougu("選択肢の意味", dt(["", "英語", "意味"], [["ア", "always break", "いつもこわす"], ["イ", "often forget", "よく忘れる"], ["ウ", "still have", "<b>今も持っている</b>"], ["エ", "should make", "作るべき"]])) +
 first("（　）の<b>うしろ</b>の文を読む。", "空欄の答えは、前ではなく<b>あと</b>に書いてあることが多い。") +
 step(1, "母がしたこと", pmap(PM, 3) + wg("She smiled|!and brought the guitar from her room|and gave it to me.", "母はほほえんで|部屋からギターを持ってきて|ぼくにくれた", "母は部屋からギターを持ってきてくれた。") +
  "<p>ギターを持ってきた → 今も<b>持っている</b> → <b>ウ</b>。</p>") +
 kotae("ウ", note="I still have the guitar ＝ 今もそのギターを持っている") +
 machi(["イ（よく忘れる）にする。→ 忘れていたら持ってこられない。"]))

q3 = (qhead("大問3 問3", "語を並べかえる（have been ～ing）", "4点") +
 mondai("〔 been ／ have ／ the ／ practicing 〕を並べかえなさい。<br><span class='en'>We〔　　　　〕guitar together every day after school.</span>") +
 yaru("「ぼくたちは毎日放課後、<b>ずっと</b>いっしょにギターを<b>練習している</b>」の文にする。") +
 dougu("have been ～ing（ずっと～している）", tiles([("We", "ぼくたちは", 0), ("have been", "ずっと", 1, "①"), ("practicing", "練習している", 2, "②"), ("the guitar", "ギターを", 4, "③")]) +
  "<p>have のすぐあとに been、その次に ～ing。the は guitar の前。</p>") +
 first("have been をくっつける。", "been は have のすぐあと、と決まっている。") +
 step(1, "マスに入れる", boxes([("We", "", "fix"), ("have", "", "a"), ("been", "", "a"), ("practicing", "練習している", "a"), ("the", "", "a"), ("guitar", "", "fix")])) +
 kotae("have been practicing the", ["We〔 <span class='r'>have been practicing the</span> 〕guitar together every day after school."]) +
 machi(["have practicing been と書く。→ been は have のすぐあと。", "the を最初に置く。→ the は guitar の前。"]))

q4 = (qhead("大問3 問4", "なぜおどろいた？（　）をうめる", "4点") +
 mondai("<span class='en'>Question: Why was Daisuke surprised when he was talking with his mother?<br>Answer: Because he heard that she could（　　　）.</span>", "母と話していたとき、Daisuke はなぜおどろいたのですか。") +
 yaru("本文の <b>surprised</b> の文をさがし、<b>so</b>（だから）の前の理由を写す。") +
 dougu("理由の目じるし", dt(["形", "理由はどこ？"], [["A, <b>so</b> B（A だから B）", "so の<b>前</b>"], ["B <b>because</b> A", "because の<b>うしろ</b>"]])) +
 first("本文で <b>surprised</b> に線を引く。", "質問と同じ言葉の近くに答えがある。") +
 step(1, "so の前", pmap(PM, 2) +
  wg("I didn't know|that my mother|!could play the guitar,|*so|I was|^surprised", "知らなかった|母が|ギターをひけると|だから|ぼくは|おどろいた", "母がギターをひけると知らなかったので、おどろいた。") +
  boxes([("she could", "", "fix"), ("play", "ひく", "a"), ("the", "", "a"), ("guitar", "ギター", "a")])) +
 kotae("play the guitar", ["Because he heard that she could（ <span class='r'>play the guitar</span> ）."]) +
 machi(["play guitar と書く。→ 楽器の前に the。", "played と書く。→ could のあとは元の形。"]))

q5 = (qhead("大問3 問5", "本文と合う文を選ぶ", "4点") +
 mondai("<span class='en'>ア Daisuke couldn't play any instruments because he didn't like music.<br>イ Daisuke used the guitar that his mother brought from her room to practice.<br>"
        "ウ Aki couldn't play the guitar well because Daisuke brought the school guitar to his house.<br>エ Aki played the guitar well because Mr. Kishi taught her how to play it.</span>") +
 yaru("ア〜エの意味を読んで、本文と<b>ちがうところ</b>をさがして消す。") +
 dougu("消し方", "<p><b>because</b> のうしろ（理由）が本文とちがう文が多い。理由まで本文と同じかを見る。</p>") +
 first("ア〜エを日本語にする。", "日本語にすると、本文とのちがいが見つけやすい。") +
 step(1, "1つずつ ○×", ox([("ア", "音楽がきらいなので、楽器がひけなかった", "×", "逆", "音楽は大好き"),
                       ("イ", "母が部屋から持ってきたギターで練習した", "○", "○", "本文と同じ"),
                       ("ウ", "Daisuke が学校のギターを持ち帰ったので、アキはうまくひけなかった", "×", "ない", "アキは上手"),
                       ("エ", "岸先生に教わったので、アキは上手だった", "×", "逆", "小学生のとき習っていたから")])) +
 kotae("イ") +
 machi(["エにする。→ 本文の言葉（Mr. Kishi・well）があるが、理由がちがう。"]))

CARDS = [HEAD, q1, q2, q3, q4, q5]
