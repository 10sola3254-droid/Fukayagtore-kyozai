# -*- coding: utf-8 -*-
from common import *

ASK6 = asklist([
    (1, "You（　）help your father tomorrow.", "tomorrow ＋ will のあとの形"),
    (2, "Who（　）to school with you every day?", "Who が主語 ＋ every day"),
    (3, "We haven't done our work（　）.", "否定文の最後の「まだ」"),
])

INTRO6 = ('<div class="lead"><b>この大問の解き方</b>　次の英文の（　）に最も適する語（句）を、ア～エの中から1つずつ選ぶ。'
          '（　）の<b>前後</b>を見て、「<b>いつの話か</b>」（tomorrow・every day など）と「<b>主語</b>」をヒントにする。</div>')

q1 = qcard(1, "(1)", "", "will have to ～（～しなければならないだろう）",
 prob("<span class='en'>You（　　）help your father tomorrow.</span><br><span class='en'><span class='ch'>ア will must</span><span class='ch'>イ will have to</span><span class='ch'>ウ will has to</span><span class='ch'>エ will had to</span></span>") +
 askline("tomorrow（明日）の文で「～しなければならない」を表す形。") +
 steps(["tomorrow があるので<b>未来</b>の文。選択肢はどれも will で始まる。",
        "will のあとは<b>動詞の原形</b>。また will と must はどちらも助動詞なので、2つ並べられない。",
        ("文に入れて確かめる。", chunks([("You", "あなたは", 0), ("will have to", "～しなければならないだろう", 4), ("help your father", "お父さんを手伝う", 1), ("tomorrow", "明日", 0)]))]) +
 ans("イ　will have to") +
 ox([("ア", "will must", "×", "助動詞が2つ", "will と must は並べられない"),
     ("イ", "will have to", "○", "○", "will ＋ 原形 have"),
     ("ウ", "will has to", "×", "原形でない", "has は原形ではない"),
     ("エ", "will had to", "×", "原形でない", "had は過去形")], head=("", "選択肢", "", "理由")) +
 miss("「must ＝ しなければならない」だけで ア を選ばない。will のあとに must は置けないので have to を使う。"))

q2 = qcard(2, "(2)", "", "疑問詞 Who が主語の文",
 prob("<span class='en'>Who（　　）to school with you every day?</span><br><span class='en'><span class='ch'>ア go</span><span class='ch'>イ goes</span><span class='ch'>ウ going</span><span class='ch'>エ to go</span></span>") +
 askline("Who（だれが）のすぐあとの<b>動詞の形</b>。") +
 steps([("この文には he や you のような主語がない。<b>Who</b>（だれが）がそのまま主語。",
         chunks([("Who", "主語：だれが", 1), ("(　　)", "動詞", 4), ("to school", "学校へ", 0), ("with you", "あなたと", 0), ("every day?", "毎日", 0)])),
        "Who は「1人」（3人称単数）としてあつかう。every day なので現在の文 → go に es をつけて <b>goes</b>。"]) +
 ans("イ　goes") +
 ox([("ア", "go", "×", "s がない", "Who は3人称単数あつかい"),
     ("イ", "goes", "○", "○", "Who ＋ 動詞（s のつく形）"),
     ("ウ", "going", "×", "動詞にならない", "be 動詞がない"),
     ("エ", "to go", "×", "動詞にならない", "to ＋ 原形は文の動詞にならない")], head=("", "選択肢", "", "理由")) +
 miss("「疑問文だから do を使う」と考えない。Who が主語のときは、ふつうの文と同じ語順で〈Who ＋ 動詞〉。"))

q3 = qcard(3, "(3)", "", "否定文の「まだ」は yet",
 prob("<span class='en'>We haven't done our work（　　）.</span><br><span class='en'><span class='ch'>ア still</span><span class='ch'>イ already</span><span class='ch'>ウ yet</span><span class='ch'>エ just</span></span>") +
 askline("現在完了の<b>否定文</b>の最後に置いて「まだ（～していない）」を表す語。") +
 bub("haven't done ＝ have not ＋ 過去分詞。否定文の最後に置く「まだ」は <b>yet</b>。") +
 ans("ウ　yet") +
 ox([("ア", "still　まだ（今も）", "×", "置く場所がちがう", "動詞の前などに置く"),
     ("イ", "already　もう・すでに", "×", "ふつうの文で使う", "否定文の最後には置かない"),
     ("ウ", "yet　（否定文で）まだ", "○", "○", "have not ＋ 過去分詞 ～ yet"),
     ("エ", "just　ちょうど", "×", "ふつうの文で使う", "have just ＋ 過去分詞")], head=("", "選択肢", "", "理由")) +
 miss("日本語の「まだ」から still を選ばない。否定文の最後なら yet。"))

D6 = dict(n=6, title="文法の選択", pt="", head=ASK6 + INTRO6, qs=[q1, q2, q3])
