# -*- coding: utf-8 -*-
from ts import *

HOW = dougu("3問とも同じやり方", dt(["順番", "やること"], [["①", "（　）の<b>前後</b>の語を見る"], ["②", "「<b>いつの話か</b>」（tomorrow・every day など）と「<b>主語</b>」をたしかめる"], ["③", "選択肢を1つずつ入れて、形が合わないものを消す"]]))

HEAD = head(6, "文法の選択",
    "英文の（　）に入る語（句）を選ぶ。<b>意味</b>より<b>形</b>で決まる問題が多い。",
    [("(1)", "will のあとの形（明日の文）", 3), ("(2)", "Who が主語の文の動詞", 2), ("(3)", "否定文の「まだ」", 3)], extra=HOW)

q1 = card(6, 1, "will have to（～しなければならないだろう）",
 en("You（　　）help your father tomorrow.") + ch("ア will must", "イ will have to", "ウ will has to", "エ will had to"),
 "tomorrow（明日）の文。<b>will のあとは動詞の原形</b>で、「～しなければならない」を作る。",
 ("will のあとは原形", dt(["形", "○か×か"], [["will must", "×（will と must は並べられない）"], ["will <b>have</b> to", "<span class='r'>○（have は原形）</span>"], ["will has to", "×（has は原形でない）"], ["will had to", "×（had は過去形）"]])),
 ("文の最後の tomorrow（明日）を見る。", "明日の話 → will を使う未来の文。"),
 [("文を1語ずつ", wg("You|!(　　)|help|your father|*tomorrow.", "あなたは|？|手伝う|お父さんを|明日", "あなたは明日お父さんを手伝わ（なければならないだろう）。")),
  ("当てはめる", wg("You|!will have to|help your father|tomorrow.", "あなたは|～しなければならないだろう|お父さんを手伝う|明日"))],
 "イ　will have to", ["must ＝ しなければならない、だけでアにする。→ will と must は2つ並べられない。"])

q2 = card(6, 2, "Who が主語の文の動詞",
 en("Who（　　）to school with you every day?") + ch("ア go", "イ goes", "ウ going", "エ to go"),
 "<b>Who（だれが）</b>が主語。そのすぐあとの<b>動詞の形</b>を選ぶ。",
 ("Who は「1人」あつかい", tiles([("Who", "だれが", 1, "主語"), ("goes", "行く", 4, "s がつく"), ("to school", "学校へ", 0)]) + "<p>he goes と同じように、Who のあとの動詞には <b>s（es）</b>がつく。</p>"),
 ("この文に he や you の主語があるか見る → ない。", "主語がないので、Who が主語。"),
 [("文を1語ずつ", wg("^Who|!(　　)|to school|with you|*every day?", "だれが|？|学校へ|あなたと|毎日", "だれが毎日あなたと学校へ（行く）の？")),
  ("選択肢を消す", ox([("ア", "go", "×", "s がない", "Who は1人あつかい"), ("イ", "goes", "○", "○", "Who ＋ 動詞（s）"), ("ウ", "going", "×", "形", "be 動詞がない"), ("エ", "to go", "×", "形", "文の動詞にならない")]))],
 "イ　goes", ["「疑問文だから do」と考えて go にする。→ Who が主語のときは〈Who ＋ 動詞〉。"])

q3 = card(6, 3, "否定文の「まだ」は yet",
 en("We haven't done our work（　　）.") + ch("ア still", "イ already", "ウ yet", "エ just"),
 "haven't（～していない）の文の<b>最後</b>に置く「まだ」を選ぶ。",
 ("「まだ」「もう」の使い分け", dt(["語", "意味", "使う文"], [["<span class='r'>yet</span>", "<span class='r'>まだ（～していない）</span>", "<span class='r'>否定文の最後</span>"], ["already", "もう・すでに", "ふつうの文"], ["just", "ちょうど", "ふつうの文"], ["still", "まだ（今も）", "動詞の前など"]])),
 ("haven't の n't（not）に印をつける。", "否定文かどうかで、入る語が決まる。"),
 [("文を1語ずつ", wg("We|*haven't done|our work|!(　　).", "私たちは|していない|私たちの仕事を|？", "私たちは（まだ）仕事をしていない。")),
  ("否定文の最後 → yet", "<p>We haven't done our work <span class='r'>yet</span>.</p>")],
 "ウ　yet", ["日本語の「まだ」から still にする。→ 否定文の最後なら yet。"])

CARDS = [HEAD, q1, q2, q3]
