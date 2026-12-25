# -*- coding: utf-8 -*-
from common import *

HEAD = howto("この大問の解き方", "① 日本文の<b>主語（～は・～が）</b>と<b>動詞</b>を決める　② 文の型（命令文・助動詞・感嘆文・後ろから説明）を見ぬく　③ " + SEIRI)

q1 = qcard(1, "(1)", "", "Tell me ＋ who ～（間接疑問）",
 prob("（　）内の語句を並べかえ、日本文に合う英文を作り、4番目にくる語句の記号を書きなさい。<br>誰がこれらの写真をとったのか私に教えて。<br>( ア. me　イ. these　ウ. took　エ. who　オ. tell ) pictures.") +
 askline("「教えて」→ <b>命令文</b>なので動詞 Tell から始める。「誰が～したのか」は who ＋ 動詞。") +
 steps(["<b>Tell me</b>（私に教えて）が先。", "「誰がとったのか」＝ <b>who took</b> ～。who が主語なので、すぐ後ろに動詞。", "「これらの写真」＝ <b>these</b> pictures。"], cap="並べ方") +
 chunks([("Tell", "①", 1), ("me", "②", 1), ("who", "③", 2), ("took", "④", 4), ("these", "⑤", 2), ("pictures.", "", 0)]) +
 ans("ウ　took（4番目）") +
 miss("Who took these pictures tell me. のように、日本語の順番のまま並べない。"))

q2 = qcard(2, "(2)", "", "may ＋ 動詞の原形（～してもよい）",
 prob("あなたたちはこの部屋を使ってもいいです。<br>( ア. this　イ. you　ウ. may　エ. room　オ. use ).") +
 askline("「～してもいい」＝ <b>may ＋ 動詞の原形</b>。主語 You から始める。") +
 chunks([("You", "①", 1), ("may", "②", 1), ("use", "③", 2), ("this", "④", 4), ("room.", "⑤", 2)]) +
 ans("ア　this（4番目）") +
 miss("May you use ～? は疑問文の形。ここは「。」で終わるふつうの文なので You may ～。"))

q3 = qcard(3, "(3)", "", "What a ＋ 形容詞 ＋ 名詞 ＋ 主語 ＋ 動詞！（感嘆文）",
 prob("これはなんて美しい山なんでしょう。<br>( ア. a　イ. mountain　ウ. is　エ. beautiful　オ. what　カ. this ) !") +
 askline("「なんて～な…でしょう」＝ <b>What a ＋ 形容詞 ＋ 名詞 ＋ 主語 ＋ 動詞！</b>") +
 chunks([("What", "①", 1), ("a", "②", 1), ("beautiful", "③", 2), ("mountain", "④", 4), ("this", "⑤", 3), ("is", "⑥", 3), ("!", "", 0)]) +
 ans("イ　mountain（4番目）") +
 miss("最後は <b>this is</b>（主語 ＋ 動詞）の順。疑問文の is this にしない。"))

q4 = qcard(4, "(4)", "", "名詞 ＋ 主語 ＋ 動詞（後ろから説明）",
 prob("私が先月買った本はとても面白い。<br>( ア. I　イ. bought　ウ. the book　エ. is　オ. very funny　カ. last month ).") +
 askline("文の中心は「<b>本は</b> とても面白い」。「私が先月買った」は本を<b>後ろから</b>説明する。") +
 steps(["中心：<b>The book</b> … <b>is very funny</b>.", "「私が先月買った」＝ <b>I bought last month</b> を the book のすぐ後ろに置く（which・that は省略）。"], cap="並べ方") +
 chunks([("The book", "①", 1), ("I", "②", 2), ("bought", "③", 2), ("last month", "④", 4), ("is", "⑤", 1), ("very funny.", "⑥", 1)]) +
 ans("カ　last month（4番目）") +
 miss("I bought the book … と始めると is が余る。主語は「本」。"))

D4 = {"n": 4, "title": "並べかえ", "pt": "", "head": HEAD, "qs": [q1, q2, q3, q4]}
