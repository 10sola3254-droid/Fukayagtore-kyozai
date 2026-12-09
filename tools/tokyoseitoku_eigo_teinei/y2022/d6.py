# -*- coding: utf-8 -*-
from ts import *

HOW = dougu("3問とも同じやり方", dt(["順番", "やること"], [["①", "（　）の<b>前後</b>の語を見る（by・or・is など）"], ["②", "文の<b>動詞</b>がもうあるかを確かめる"], ["③", "選択肢を1つずつ入れて、合わないものを消す"]]))

HEAD = head(6, "文法の選択",
    "英文の（　）に入る語（句）を選ぶ。",
    [("(1)", "by many people（～によって）", 2), ("(2)", "soccer or baseball（どちら）", 2), ("(3)", "The boy（　）along the street", 3)], extra=HOW)

q1 = card(6, 1, "受け身：was ＋ 過去分詞 ＋ by ～",
 en("Michael（　　）by many people.") + ch("ア is loving", "イ loved", "ウ loves", "エ was loved"),
 "<b>by many people</b>（多くの人によって）があるので「～<b>される</b>」の形にする。",
 ("受け身 ＝ be動詞 ＋ 過去分詞", tiles([("was", "be動詞", 4), ("loved", "過去分詞", 4), ("by many people", "多くの人によって", 2)])),
 ("（　）のあとの by に印をつける。", "by ～ を見たら受け身を考える。"),
 [("文を1語ずつ", wg("Michael|!(　　)|*by many people.", "マイケルは|愛された|多くの人によって", "マイケルは多くの人に愛された。")),
  ("選択肢を消す", ox([("ア", "is loving", "×", "形", "～している"), ("イ", "loved", "×", "形", "be動詞がない＝「愛した」"), ("ウ", "loves", "×", "形", "by とつながらない"), ("エ", "was loved", "○", "○", "be動詞 ＋ 過去分詞")]))],
 "エ　was loved", ["loved（イ）にする。→ loved だけでは「愛した」。「愛された」には was が必要。"])

q2 = card(6, 2, "Which ～ better, A or B?",
 en("（　　）do you like better, soccer or baseball?") + ch("ア How", "イ What", "ウ Where", "エ Which"),
 "<b>soccer or baseball</b>（サッカーか野球）の<b>2つから選ぶ</b>質問。",
 ("2つから選ぶ質問", tiles([("Which", "どちら", 4), ("do you like better,", "が好き？", 1), ("A or B?", "AかBか", 2)])),
 ("文の最後の A or B に印をつける。", "決まった中から選ぶ ＝ Which。"),
 [("文を1語ずつ", wg("!(　　)|do you like|better,|^soccer or baseball?", "どちら|好きですか|より|サッカーか野球か", "サッカーと野球では、どちらが好きですか？")),
  ("選択肢を消す", ox([("ア", "How（どのように）", "×", "ちがう", ""), ("イ", "What（何）", "×", "ちがう", "選ぶときは Which"), ("ウ", "Where（どこ）", "×", "ちがう", ""), ("エ", "Which（どちら）", "○", "○", "")]))],
 "エ　Which", ["What にする。→ 2つのうち「どちら」は Which。"])

q3 = card(6, 3, "名詞 ＋ ～ing ＋ 語句（～している…）",
 en("The boy（　　）along the street is my son.") + ch("ア is running", "イ ran", "ウ running", "エ runs"),
 "この文の<b>動詞は is</b>。（　）から street までは The boy を<b>後ろから説明</b>する。",
 ("名詞 ＋ ～ing ＋ 語句", tiles([("The boy", "男の子", 1), ("running along the street", "通りを走っている", 4), ("is", "です", 0), ("my son", "私の息子", 2)])),
 ("文の後ろの is に印をつける。", "動詞はもうあるので、is・ran・runs は入らない。"),
 [("文を1語ずつ", wg("^The boy|!(　　)|along the street|*is|my son.", "その男の子|走っている|通りを|です|私の息子", "通りを走っている男の子は、私の息子です。")),
  ("選択肢を消す", ox([("ア", "is running", "×", "形", "動詞が2つ"), ("イ", "ran", "×", "形", "動詞が2つ"), ("ウ", "running", "○", "○", "名詞 ＋ ～ing"), ("エ", "runs", "×", "形", "動詞が2つ")]))],
 "ウ　running", ["is running（ア）にする。→ 後ろに is があるので、動詞が2つになる。"])

CARDS = [HEAD, q1, q2, q3]
