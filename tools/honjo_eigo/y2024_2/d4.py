# -*- coding: utf-8 -*-
from common import *

HEAD = howto("この大問の解き方", "① 日本文の<b>主語（～は・～が）</b>と<b>動詞</b>を決める　② 文の型（be filled with ～・have just ＋ 過去分詞・Is there ～? など）を見ぬく　③ <b>全部並べてから</b>4番目を数える。")

q1 = qcard(1, "(1)", "", "be filled with ～（～でいっぱいだ）",
 prob("（　）内の語句を並べかえ、日本文に合う英文を作り、〔　〕に指示された語順にくる語句の記号を書きなさい。<br>その美術館は人々でいっぱいでした。〔4番目〕<br>The ( ア. with　イ. filled　ウ. museum　エ. was　オ. people ).") +
 askline("「～でいっぱいだ」＝ <b>be filled with ～</b>。") +
 chunks([("The", "", 0), ("museum", "①", 1), ("was", "②", 1), ("filled", "③", 2), ("with", "④", 4), ("people.", "⑤", 3)]) +
 ans("ア　with（4番目）") +
 miss("filled の後ろは by ではなく <b>with</b>。be full of ～ も同じ意味（The museum was full of people.）。"))

q2 = qcard(2, "(2)", "", "have just ＋ 過去分詞 ／ finish ～ing",
 prob("私の兄はちょうどその本を読み終えたところです。〔4番目〕<br>( ア. reading　イ. finished　ウ. the book　エ. my brother　オ. just　カ. has ).") +
 askline("「ちょうど～したところだ」＝ <b>have（has）just ＋ 過去分詞</b>。「～し終える」＝ <b>finish ～ing</b>。") +
 chunks([("My brother", "①", 1), ("has", "②", 1), ("just", "③", 2), ("finished", "④", 4), ("reading", "⑤", 3), ("the book.", "⑥", 3)]) +
 ans("イ　finished（4番目）") +
 miss("just は has と過去分詞の<b>間</b>。finish の後ろは to read ではなく <b>reading</b>。my brother・the book はそれぞれ<b>1つ</b>と数える。"))

q3 = qcard(3, "(3)", "", "My hobby is to ～（～することです）",
 prob("私の趣味は動物の写真を撮ることです。〔4番目〕<br>( ア. is　イ. my　ウ. pictures　エ. hobby　オ. take　カ. to ) of animals.") +
 askline("「～すること」＝ <b>to ＋ 動詞の原形</b>。「写真をとる」＝ <b>take pictures</b>。") +
 chunks([("My", "①", 1), ("hobby", "②", 1), ("is", "③", 2), ("to", "④", 4), ("take", "⑤", 3), ("pictures", "⑥", 3), ("of animals.", "", 0)]) +
 ans("カ　to（4番目）") +
 miss("is take とはならべない（動詞が2つ続く）。is の後ろに <b>to</b> を入れて「とる<b>こと</b>」にする。taking pictures でも同じ意味。"))

q4 = qcard(4, "(4)", "", "Is there anything I can do ～?",
 prob("あなたのために何か私にできることはありますか。〔4番目〕<br>( ア. there　イ. can　ウ. I　エ. is　オ. do　カ. anything ) for you?") +
 askline("「～はありますか」＝ <b>Is there ～?</b>　「私にできる何か」＝ <b>anything I can do</b>（後ろから説明）。") +
 steps(["<b>Is there anything</b>（何かありますか）。", "どんな「何か」？ → <b>I can do</b>（私ができる）を anything のすぐ後ろに置く。"], cap="並べ方") +
 chunks([("Is", "①", 1), ("there", "②", 1), ("anything", "③", 2), ("I", "④", 4), ("can", "⑤", 3), ("do", "⑥", 3), ("for you?", "", 0)]) +
 ans("ウ　I（4番目）") +
 miss("anything と I の間には that（関係代名詞）が省かれている。Can I do anything ～? とすると is・there があまる。"))

D4 = {"n": 4, "title": "並べかえ", "pt": "", "head": HEAD, "qs": [q1, q2, q3, q4]}
