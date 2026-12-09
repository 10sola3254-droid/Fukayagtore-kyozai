# -*- coding: utf-8 -*-
from nt import *
import nt
s = Src(nt.KEY, 3)

HEAD = daimon2(3, "（　）に入る語を選ぶ（文法）",
    "英文の（　）に入る語を4つから選ぶ。本文を読む問題ではないので、<b>（　）のまわりの2〜3語</b>だけ見ればよい。",
    [("(1)", "「タマと呼ばれる」ねこ", 2), ("(2)", "「～してくれませんか」", 3), ("(3)", "「見ていた」の形", 2), ("(4)", "too ～ to …", 3), ("(5)", "give ＋ 人 ＋ もの", 2)],
    extra=dougu("この大問の解き方（3つのチェック）",
      dt(["チェック", "見る所", "例"], [["① 文の動詞", "1つの文に動詞は1つ", "is lying がある → was called は入らない"],
                                    ["② 時の言葉", "when のあとの動詞の時", "came（過去）→ was watching"],
                                    ["③ セットの言葉", "いっしょに使う語", "too ～ <b>to</b> …"]]) +
      "<p>1つでも合わない選択肢は×。<b>消していって</b>、残ったものが答え。</p>"))

q1 = (qhead("大問3 (1)", "「タマと呼ばれる」ねこ", "") + mondai(s.prob(1)) +
 yaru("「<b>タマと呼ばれる</b>ねこが、テーブルの下で寝ている」の「呼ばれる」の形を選ぶ。") +
 dougu("名前 ＋ 過去分詞 ＝ ～される（名前）", tiles([("The cat", "ねこ", 1, "名前"), ("called Tama", "タマと呼ばれる", 2, "説明"), ("is lying", "寝ている", 4, "文の動詞")]) +
  "<p>1つの文に動詞は1つ。<b>is lying</b> がもうあるので、was called は入らない。</p>") +
 first("文の動詞（is lying）をさがす。", "動詞がもうある → （　）は「ねこ」を説明する形。") +
 step(1, "is lying が文の動詞", wg("^The cat|( ? ) Tama|*is lying|under the table.", "そのねこ|タマと（？）|寝ている|テーブルの下で", "タマと（？）ねこが、テーブルの下で寝ている。") +
  "<p>ねこは「呼ぶ」側ではなく<b>呼ばれる</b>側 → called。</p>") +
 step(2, "選択肢を消す", oxs(s, 1)) +
 kotae("①　called", note="呼ばれる") +
 machi(["③ was called にする。→ 動詞が is と2つになる。動詞は1つ。"]))

q2 = (qhead("大問3 (2)", "「～してくれませんか」", "") + mondai(s.prob(2)) +
 yaru("「事故についてもっと<b>教えてくれませんか</b>」。相手にたのむ言い方を選ぶ。") +
 dougu("たのむ・さそう言い方", dt(["言い方", "意味"], [["<span class='r'>Will you ～?</span>", "<span class='r'>～してくれませんか</span>"], ["Can you ～?", "～してくれる？"], ["May I ～?", "～してもいいですか（I のとき）"], ["Shall I／we ～?", "～しましょうか（I・we のとき）"]])) +
 first("（　）のすぐ後ろの you を見る。", "May と Shall は I・we のときの形。you なら Will you。") +
 step(1, "（　）＋ you", wg("( ? )|^you|tell me|more|about the accident?", "（？）|あなたは|私に教える|もっと|事故について", "事故についてもっと教えて（？）。")) +
 step(2, "選択肢を消す", oxs(s, 2)) +
 kotae("④　Will", note="Will you ～? ＝ ～してくれませんか") +
 machi(["① May にする。→ May は May <b>I</b> ～?（～してもいいですか）。you にたのむなら Will you。"]))

q3 = (qhead("大問3 (3)", "「見ていた」の形", "") + mondai(s.prob(3)) +
 yaru("「父が帰ってきた<b>とき</b>、テレビを<b>見ていた</b>」の形を選ぶ。") +
 dougu("過去進行形 ＝ was ＋ ～ing（～していた）", dt(["形", "意味"], [["<span class='r'>was watching</span>", "<span class='r'>見ていた</span>（過去）"], ["is watching", "見ている（今）"], ["will watch", "見るだろう（これから）"]])) +
 first("when のあとの動詞 came を見る。", "came は過去 → 「見て<b>いた</b>」も過去。") +
 step(1, "came は過去", wg("I|( ? )|TV|*when|my father|^came home.", "私は|（？）|テレビを|～とき|父が|帰ってきた", "父が帰ってきたとき、私はテレビを（？）。")) +
 step(2, "選択肢を消す", oxs(s, 3)) +
 kotae("③　was watching", note="見ていた") +
 machi(["② is watching にする。→ came（過去）とそろえる。"]))

q4 = (qhead("大問3 (4)", "too ～ to …", "") + mondai(s.prob(4)) +
 yaru("「<b>疲れすぎて</b>一生けんめい勉強<b>できない</b>」。後ろの to とセットの語を選ぶ。") +
 dougu("too ～ to … ＝ ～すぎて…できない", tiles([("too", "～すぎて", 4), ("tired", "疲れた", 1), ("to", "…するには", 3), ("study", "勉強する", 2)]) +
  "<p>not がなくても「<b>できない</b>」の意味。</p>") +
 first("（　）の2つ後ろの to を見る。", "to とセットになるのは too。") +
 step(1, "（　）tired to", wg("I am|( ? )|tired|*to|study hard.", "私は～である|（？）|疲れた|…するには|一生けんめい勉強する", "私は（？）疲れて、一生けんめい勉強できない。")) +
 step(2, "選択肢を消す", oxs(s, 4)) +
 kotae("③　too", note="～すぎる") +
 machi(["④ very にする。→ very tired to study では意味が通らない。to があれば too。"]))

q5 = (qhead("大問3 (5)", "give ＋ 人 ＋ もの", "") + mondai(s.prob(5)) +
 yaru("「あなたに<b>カメラをあげる</b>」の正しい語順を選ぶ。") +
 dougu("give の2つの形", dt(["形", "例"], [["<span class='r'>give ＋ 人 ＋ もの</span>", "<span class='r'>give you a camera</span>"], ["give ＋ もの ＋ <b>to</b> ＋ 人", "give a camera to you"]]) +
  "<p>for を使うのは buy・make（buy a camera <b>for</b> you）。</p>") +
 first("選択肢で、人（you）とカメラの順番を見る。", "人が先なら to はいらない。カメラが先なら to が必要。") +
 step(1, "人 → もの", tiles([("give", "あげる", 4), ("you", "あなたに", 2, "人"), ("a camera", "カメラを", 1, "もの")])) +
 step(2, "選択肢を消す", oxs(s, 5)) +
 kotae("④　you a camera") +
 machi(["① a camera for you にする。→ give は to（a camera <b>to</b> you）。for は buy・make のとき。"]))

CARDS = [HEAD, q1, q2, q3, q4, q5]
