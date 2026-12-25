# -*- coding: utf-8 -*-
from common import *

HEAD = howto("この大問の解き方", "上の文と下の文は<b>ほぼ同じ意味</b>。① 2つの文で<b>同じ所</b>に線を引く　② 残った部分どうしをくらべる　③ 下の文の（　）の前後の語に合う形にする。")

q1 = qcard(1, "(1)", "", "have been to ～（～に行ったことがある）",
 prob("次の各組の英文がほぼ同じ意味を表す文になるように、（　）内に入る最も適切な1語を書きなさい。<br>I have never visited Hokkaido.<br>I have never (　　　) to Hokkaido.") +
 askline("下の文は（　）の後ろに <b>to</b> がある。visit は to がいらない動詞 → to を使う言い方は？") +
 chunks([("I", "私は", 1), ("have never", "一度も～ない", 2), ("been", "行った", 4), ("to Hokkaido.", "北海道に", 3)]) +
 bub("<b>have been to ～</b> ＝「～に<b>行ったことがある</b>」（経験）。never を入れると「一度も行ったことがない」。") +
 ans("been") +
 miss("gone にしない。have <b>gone</b> to ～ は「行ってしまった（今いない）」。経験は have <b>been</b> to ～。"))

q2 = qcard(2, "(2)", "", "play ～ well ＝ a good ～ player",
 prob("Akiko plays baseball well.<br>Akiko is a good baseball (　　　).") +
 askline("上：野球を<b>じょうずにする</b>（動詞 ＋ well）。下：じょうずな野球の<b>何</b>？（good ＋ 名詞）") +
 tbl(["動詞 ＋ well", "a good ＋ 人を表す名詞"], [
     [">play baseball well", "a good baseball <b>player</b>"], ["swim well", "a good swimmer"], ["sing well", "a good singer"]]) +
 ans("player") +
 miss("play のままにしない。a good の後ろは<b>名詞</b>。動詞に -er をつけると「～する人」になる（play → player）。"))

q3 = qcard(3, "(3)", "", "call A B（AをBとよぶ）",
 prob("What is the name of this tree in English?<br>What do you (　　　) this tree in English?") +
 askline("上：この木の<b>名前は何</b>ですか。＝ 下：この木を<b>何とよびますか</b>。") +
 chunks([("What", "何と（B）", 4), ("do you", "あなたたちは", 0), ("call", "よぶ", 4), ("this tree", "この木を（A）", 1), ("in English?", "英語で", 3)]) +
 bub("<b>call A B</b> ＝「AをBとよぶ」。B（よび名）をたずねるので What。答え方は We call it ～ .") +
 ans("call") +
 miss("say にしない。say は「（言葉を）言う」で、say this tree とはならない。"))

q4 = qcard(4, "(4)", "", "free ＝ have nothing to do",
 prob("I am free today.<br>I have (　　　) to do today.") +
 askline("free ＝「ひまな」。ひま ＝ <b>することが何もない</b>。") +
 chunks([("I have", "私は持っている", 1), ("nothing", "何も～ない", 4), ("to do", "するべき", 2), ("today.", "今日", 3)]) +
 bub("<b>nothing to do</b> ＝「するべきことが何もない」。to do が後ろから nothing を説明する。") +
 ans("nothing") +
 miss("anything を使うなら I <b>don't</b> have anything to do. と not がいる。1語で「何も～ない」は nothing。"))

D3 = {"n": 3, "title": "書きかえ（同じ意味の文）", "pt": "", "head": HEAD, "qs": [q1, q2, q3, q4]}
