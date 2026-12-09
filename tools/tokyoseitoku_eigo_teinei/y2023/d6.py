# -*- coding: utf-8 -*-
from ts import *

HOW = dougu("3問とも同じやり方", dt(["順番", "やること"], [["①", "（　）の<b>前後</b>の語を見る"], ["②", "会話なら<b>答えの文</b>をヒントにする"], ["③", "選択肢を1つずつ入れて、合わないものを消す"]]))

HEAD = head(6, "文法の選択",
    "英文の（　）に入る語（句）を選ぶ。",
    [("(1)", "英語で書かれた本", 2), ("(2)", "答えの文から質問を決める", 3), ("(3)", "if のあとの形", 2)], extra=HOW)

q1 = card(6, 1, "名詞 ＋ 過去分詞（～された…）",
 en("What is your favorite book（　　）in English? ― Harry Potter!") + ch("ア is writing", "イ is written", "ウ writing", "エ written"),
 "本は「書く」のではなく<b>書かれる</b>。book を後ろから説明する形を選ぶ。",
 ("名詞 ＋ 過去分詞 ＋ 語句", tiles([("your favorite book", "あなたの好きな本", 1), ("written", "書かれた", 4), ("in English", "英語で", 0)])),
 ("文の動詞をさがす → What <b>is</b>。", "動詞はもうあるので、is のつく選択肢（ア・イ）は入らない。"),
 [("文を1語ずつ", wg("What|*is|^your favorite book|!(　　)|in English?", "何|ですか|あなたの好きな本|？|英語で", "英語で（書かれた）好きな本は何？")),
  ("選択肢を消す", ox([("ア", "is writing", "×", "形", "動詞が2つ"), ("イ", "is written", "×", "形", "動詞が2つ"), ("ウ", "writing（書いている）", "×", "話", "本が書いていることになる"), ("エ", "written（書かれた）", "○", "○", "名詞 ＋ 過去分詞")]))],
 "エ　written", ["is written（イ）にする。→ What is の is がもうある。"])

q2 = card(6, 2, "Must I ～? ― No, you don't have to.",
 en("（　　）I take off my shoes here? ― No, you don't have to.") + ch("ア Have", "イ Must", "ウ Shall", "エ Will"),
 "<b>答えの文</b>「いいえ、その必要はない」を見て、質問を決める。",
 ("質問と答えのセット", dt(["質問", "答え"], [["<span class='r'>Must I ～?</span>（しなければならない？）", "<span class='r'>No, you don't have to.</span>（その必要はない）"], ["Shall I ～?（～しましょうか）", "Yes, please. ／ No, thank you."], ["Will you ～?（～してくれる？）", "Sure."]])),
 ("答えの文 don't have to に印をつける。", "have to（しなければならない）で答えているので、質問も「しなければならない？」。"),
 [("2つの文を1語ずつ", wg("!(　　)|I|take off|my shoes|here?", "？|私は|ぬぐ|くつを|ここで", "ここでくつをぬが（なければなりませんか）？") +
   wg("No,|you|*don't have to.", "いいえ|あなたは|その必要はない", "いいえ、その必要はありません。"))],
 "イ　Must", ["Have にする。→ Have I take … とは言わない。"])

q3 = card(6, 3, "if のあとは未来でも現在形",
 en("If you（　　）free tomorrow, can you go to Hanazono Outlet Mall with me? ― Sure!") + ch("ア are", "イ be", "ウ will", "エ will be"),
 "<b>if（もし～なら）</b>のあとは、<b>明日のことでも現在形</b>。",
 ("if のルール", tiles([("If", "もし", 4), ("you", "", 1), ("are", "現在形", 2), ("free tomorrow", "明日ひま", 0)]) + "<p>tomorrow があっても、if の中では will を使わない。</p>"),
 ("（　）の前の If に印をつける。", "if の中は現在形と決まっている。"),
 [("文を1語ずつ", wg("*If|you|!(　　)|free|tomorrow,|can you go|with me?", "もし～なら|あなたが|？|ひまな|明日|行ける？|私と", "明日ひまなら、いっしょに行ける？")),
  ("選択肢を消す", ox([("ア", "are", "○", "○", "if の中は現在形"), ("イ", "be", "×", "形", "主語のあとに原形は置けない"), ("ウ", "will", "×", "形", "will free はない"), ("エ", "will be", "×", "時", "if の中に will は使わない")]))],
 "ア　are", ["tomorrow があるので will be にする。→ if の中は現在形。"])

CARDS = [HEAD, q1, q2, q3]
