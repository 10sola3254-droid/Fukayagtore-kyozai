# -*- coding: utf-8 -*-
from tk import *

HEAD = daimon(4, "英作文（自分の考えを書く）", "10点",
    "「ほかの国から来た人は、日本の生徒が教室やろうかを<b>そうじする</b>のを知っておどろく。生徒がそうじしなくてよい国もある。<b>あなたはどう思いますか？</b>」に、40語以上50語程度で答える。"
    "<br><b>英作文は、型を覚えていれば毎年同じように書ける。</b>10点のうち、型どおりに書くだけで大きく点がとれる。",
    [("大問4", "自分の考えを40語以上50語程度で書く", "10点", 2)])

q1 = (qhead("大問4", "自分の考えを40語以上50語程度で書く", "10点") +
 mondai("<span class='en'>When people from other countries visit Japanese schools, they are often surprised to learn that students clean their classrooms or hallways. In some countries, schools have cleaning staff and students don't have to clean. What do you think about this?</span><br>"
        "下線部の質問に対するあなたの考えを、その理由が伝わるように、40語以上50語程度の英語で書きなさい。",
        "（訳）生徒が教室やろうかをそうじすることを、ほかの国の人はおどろく。そうじの係の人がいて生徒はそうじしなくてよい国もある。あなたはどう思いますか？") +
 yaru("「生徒が学校をそうじするのは<b>よい</b>か<b>よくない</b>か」＋<b>理由2つ</b>を、型に入れて書く。") +
 dougu("40語をこえる型（5文）",
  dt(["文", "型", "語数のめやす"], [["① 意見", "I think <b>it is good</b> for students to clean their schools.", "11語"], ["② 理由1", "<b>First,</b> they can learn to ～ .", "10語くらい"],
     ["③ 理由2", "<b>Second,</b> they can learn to ～ .", "10語くらい"], ["④ たし", "～ also makes them ～ .", "6語くらい"], ["⑤ まとめ", "<b>So, I think</b> students should clean their schools.", "8語"]])) +
 first("「よい」「よくない」のうち、<b>理由を英語で2つ書けるほう</b>を選ぶ。", "本当の気持ちでなくてよい。書きやすいほうがミスが少ない。") +
 step(1, "理由を日本語でメモする",
  dt(["立場", "理由1", "理由2"], [["よい", "使う場所を大切にできる", "友達と協力できる"], ["よくない", "その時間を勉強に使える", "係の人のほうが上手にそうじできる"]])) +
 step(2, "型に入れる（そのまま使える文）",
  dt(["文", "そのまま使える文", "意味"], [["理由1〔よい〕", "First, they can learn to take care of the places they use.", "使う場所を大切にすることを学べる。"],
     ["理由2〔よい〕", "Second, they can learn to work together with their friends.", "友達と協力することを学べる。"],
     ["理由1〔よくない〕", "First, students can use the time for studying.", "その時間を勉強に使える。"],
     ["理由2〔よくない〕", "Second, cleaning staff can clean the schools better.", "係の人のほうが上手にそうじできる。"]])) +
 step(3, "語数を数える",
  "<p>文の最後に語数を小さく書いていく。40語に足りなければ「So, I think ～.」（まとめ）を足す。符号（, .）は数えない。</p>") +
 kotae("下の答案の形（47語）", ["I think it is good for students to clean their schools. <span class='small'>(11)</span>",
   "First, they can learn to take care of the places they use. <span class='small'>(12)</span>",
   "Second, they can learn to work together with their friends. <span class='small'>(10)</span>",
   "Cleaning also makes them feel good. <span class='small'>(6)</span>　So, I think students should clean their schools. <span class='small'>(8)</span>"]) +
 machi(["「そうじはきらい」と好ききらいだけ書く。→「どう思うか（よい・よくない）」に答える。", "理由が1つで30語。→ First, ～. Second, ～. で2つ書く。",
        "for student to clean と書く。→ students（複数）。", "learn take care of と書く。→ learn <b>to</b> take care of。"]))

CARDS = [HEAD, q1]
