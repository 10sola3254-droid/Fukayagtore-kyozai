# -*- coding: utf-8 -*-
from common import *

HEAD = howto("この大問の解き方", "上の文と下の文は<b>ほぼ同じ意味</b>。① 2つの文で<b>同じ所</b>に線を引く　② 残った部分どうしをくらべる　③ 下の文の（　）の前後の語（to・our・Jane's・数）に合う形にする。")

q1 = qcard(1, "(1)", "", "nothing to ～（～するものが何もない）",
 prob("次の各組の英文がほぼ同じ意味になるように、（　）に入る最も適切な1語を書きなさい。<br>The woman didn't have any books.<br>The woman had nothing to (　　　).") +
 askline("「本を1冊も持っていなかった」＝「<b>読む</b>ものが何もなかった」。") +
 chunks([("had", "持っていた", 0), ("nothing", "何も～ない", 1), ("to read", "読むための", 4)]) +
 steps(["didn't have any ～ ＝ had <b>no</b> ～ ＝ had <b>nothing</b>（何も持っていなかった）。",
        "nothing <b>to ＋ 動詞の原形</b> ＝「～するためのものが何もない」。本は読むもの → <b>read</b>。"], cap="考え方") +
 ans("read") +
 miss("to の後ろは<b>動詞の原形</b>。reading・reads にしない。"))

q2 = qcard(2, "(2)", "", "teach（動詞）→ teacher（名詞）",
 prob("Mr. Hayashi taught us English last year.<br>Mr. Hayashi was our English (　　　) last year.") +
 askline("「私たちに英語を教えた」＝「私たちの英語の<b>先生</b>だった」。") +
 chunks([("taught us English", "私たちに英語を教えた", 1), ("＝", "", 0), ("was our English teacher", "私たちの英語の先生だった", 4)]) +
 ans("teacher") +
 miss("our English の後ろは<b>名詞</b>。taught・teach（動詞）は入らない。つづりは t-e-a-c-h-e-r。"))

q3 = qcard(3, "(3)", "", "when ～ was born → birthday",
 prob("Do you know when Jane was born?<br>Do you know Jane's (　　　)?") +
 askline("「ジェーンがいつ生まれたか」＝「ジェーンの<b>誕生日</b>」。") +
 chunks([("when Jane was born", "ジェーンがいつ生まれたか", 1), ("＝", "", 0), ("Jane's birthday", "ジェーンの誕生日", 4)]) +
 ans("birthday") +
 miss("Jane<b>'s</b>（ジェーンの）の後ろは名詞。be born ＝ 生まれる。"))

q4 = qcard(4, "(4)", "", "数える：3つの言語",
 prob("She can speak English, German and French.<br>She can speak (　　　) languages.") +
 askline("英語・ドイツ語・フランス語 → 言語はいくつか<b>数える</b>。") +
 chunks([("English", "英語", 1), ("German", "ドイツ語", 1), ("French", "フランス語", 1), ("→", "", 0), ("three languages", "3つの言語", 4)]) +
 ans("three", "（foreign「外国の」でも正解）") +
 miss("数字ではなく英語で書く（3 ではなく three）。languages が複数形なので、two 以上の数が入る。"))

D3 = {"n": 3, "title": "書きかえ（同じ意味の文）", "pt": "", "head": HEAD, "qs": [q1, q2, q3, q4]}
