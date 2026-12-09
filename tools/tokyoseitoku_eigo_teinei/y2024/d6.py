# -*- coding: utf-8 -*-
from ts import *

HOW = dougu("3問とも同じやり方", dt(["順番", "やること"], [["①", "（　）の<b>前後</b>の語を見る"], ["②", "by ～（～によって）・enjoy・all など、<b>形を決める言葉</b>をさがす"], ["③", "選択肢を1つずつ入れて、合わないものを消す"]]))

HEAD = head(6, "文法の選択",
    "英文の（　）に入る語（句）を選ぶ。",
    [("(1)", "予定表は読まれる（受け身）", 2), ("(2)", "enjoy のあとの形", 3), ("(3)", "最上級のあとの of", 3)], extra=HOW)

q1 = card(6, 1, "受け身：is ＋ 過去分詞（～される）",
 en("Every morning, the daily schedule（　　）aloud by the teacher.") + ch("ア is reading", "イ reads", "ウ is read", "エ read"),
 "主語の「予定表」は、先生に<b>読まれる</b>ほう。<b>by</b>（～によって）がヒント。",
 ("受け身 ＝ be動詞 ＋ 過去分詞 ＋ by ～", tiles([("is", "", 1), ("read", "読まれる（過去分詞）", 4), ("by the teacher", "先生によって", 2)]) + "<p>read の過去分詞は read（読み方は「レッド」）。</p>"),
 ("（　）のあとの by the teacher に印をつける。", "by ～ があったら、受け身を考える。"),
 [("文を1語ずつ", wg("Every morning,|^the daily schedule|!(　　)|aloud|*by the teacher.", "毎朝|その日の予定は|？|声に出して|先生によって", "毎朝、その日の予定は先生によって声に出して（読まれる）。")),
  ("選択肢を消す", ox([("ア", "is reading（読んでいる）", "×", "話", "予定表が読むことになる"), ("イ", "reads（読む）", "×", "話", "予定表が読むことになる"), ("ウ", "is read（読まれる）", "○", "○", "受け身"), ("エ", "read（読んだ）", "×", "話", "")]))],
 "ウ　is read", ["is reading にする。→ 予定表は人ではない。読む<b>のではなく</b>読まれる。"])

q2 = card(6, 2, "enjoy ～ing（～して楽しむ）",
 en("We enjoyed（　　）a picnic in the park last weekend.") + ch("ア have", "イ having", "ウ had", "エ to have"),
 "<b>enjoyed</b>（楽しんだ）のすぐあとの形を選ぶ。",
 ("ing が来る動詞", tiles([("enjoy", "楽しむ", 1), ("having", "ing の形", 4)]) + "<p>enjoy・finish のあとは <b>～ing</b>。to ～ は使わない。</p>"),
 ("（　）の前の enjoyed に印をつける。", "enjoy のあとの形は決まっている。"),
 [("文を1語ずつ", wg("We|^enjoyed|!(　　)|a picnic|in the park|last weekend.", "私たちは|楽しんだ|？|ピクニックを|公園で|先週末", "先週末、公園でピクニックを（して）楽しんだ。")),
  ("選択肢を消す", ox([("ア", "have", "×", "形", "動詞が2つ続く"), ("イ", "having", "○", "○", "enjoy ～ing"), ("ウ", "had", "×", "形", "動詞が2つ続く"), ("エ", "to have", "×", "形", "enjoy to はない")]))],
 "イ　having", ["過去の話だから had と考える。→ 過去は enjoyed でもう表している。"])

q3 = card(6, 3, "最上級 ＋ of ＋ 仲間の集まり",
 en("Many students find English the most interesting（　　）all school subjects.") + ch("ア at", "イ in", "ウ into", "エ of"),
 "the most interesting（いちばんおもしろい）のあと、「～の中で」の語を選ぶ。",
 ("of と in の使い分け", dt(["後ろの語", "使う語", "例"], [["仲間の集まり（all ～・数）", "<span class='r'>of</span>", "of all school subjects"], ["場所・グループ", "in", "in Japan・in my class"]])),
 ("（　）のあとの all school subjects（全部の教科）を見る。", "all ～ は仲間の集まり → of。"),
 [("文を1語ずつ", wg("English|^the most interesting|!(　　)|*all school subjects.", "英語を|いちばんおもしろい|？|全部の教科", "英語は全部の教科の中でいちばんおもしろい。"))],
 "エ　of", ["日本語の「～の中で」から in にする。→ all ～ のときは of。"])

CARDS = [HEAD, q1, q2, q3]
