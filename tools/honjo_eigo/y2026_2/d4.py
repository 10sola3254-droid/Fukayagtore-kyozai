# -*- coding: utf-8 -*-
from common import *

HEAD = howto("この大問の解き方", "① 日本文の<b>主語（～は・～が）</b>と<b>動詞</b>を決める　② 文の型（セットの語・お願い・後ろから説明）を見ぬく　③ <b>全部並べてから</b>数える。(4)だけ「<b>6番目</b>」。")

q1 = qcard(1, "(1)", "", "be afraid of ～（～を怖がる）",
 prob("（　）内の語句を並べかえ、日本文に合う英文を作り、〔　〕の順番にくる語句の記号を書きなさい。<br>彼らはヘビを怖がります。〔4番目〕<br>( ア. afraid　イ. snakes　ウ. are　エ. of　オ. they ).") +
 askline("「～を怖がる」＝ <b>be afraid of ～</b>。主語は They。") +
 chunks([("They", "①", 1), ("are", "②", 1), ("afraid", "③", 2), ("of", "④", 4), ("snakes.", "⑤", 2)]) +
 ans("エ　of（4番目）") +
 miss("afraid は形容詞なので、前に <b>be動詞</b>（are）がいる。They afraid of ～ とは言わない。"))

q2 = qcard(2, "(2)", "", "Will you ～?（～してくれませんか）",
 prob("私にあなたの鉛筆を貸してくれませんか。〔4番目〕<br>( ア. lend　イ. will　ウ. your　エ. me　オ. pencil　カ. you )?") +
 askline("「～してくれませんか」＝ <b>Will you ＋ 動詞の原形 ～?</b>") +
 steps(["<b>Will you lend</b> で始める。", "<b>lend ＋ 人 ＋ もの</b>（人にものを貸す）→ lend <b>me</b> <b>your pencil</b>。"], cap="並べ方") +
 chunks([("Will", "①", 1), ("you", "②", 1), ("lend", "③", 2), ("me", "④", 4), ("your", "⑤", 3), ("pencil", "⑥", 3), ("?", "", 0)]) +
 ans("エ　me（4番目）") +
 miss("「人 → もの」の順。lend your pencil me とは言わない。borrow は<b>借りる</b>。"))

q3 = qcard(3, "(3)", "", "something ＋ 形容詞（後ろから説明）",
 prob("彼はいつも何か黄色いものを身に着けています。〔4番目〕<br>( ア. yellow　イ. always　ウ. something　エ. wears　オ. he ).") +
 askline("「何か黄色いもの」＝ <b>something yellow</b>。形容詞は something の<b>後ろ</b>。") +
 steps(["always（いつも）は<b>一般動詞の前</b> → He <b>always wears</b>。", "something ＋ 形容詞 → <b>something yellow</b>。"], cap="並べ方") +
 chunks([("He", "①", 1), ("always", "②", 3), ("wears", "③", 1), ("something", "④", 4), ("yellow.", "⑤", 2)]) +
 ans("ウ　something（4番目）") +
 miss("日本語の順のまま yellow something としない。something cold（何か冷たいもの）も同じ形。"))

q4 = qcard(4, "(4)", "", "名詞 ＋ 過去分詞 ～（後ろから説明）",
 prob("そのグループによって歌われている曲は人気がある。〔<b>6番目</b>〕<br>( ア. that group　イ. popular　ウ. by　エ. song　オ. the　カ. is　キ. sung ).") +
 askline("文の中心は「<b>曲は</b> 人気がある」。「そのグループによって歌われている」は曲を<b>後ろから</b>説明する。") +
 steps(["中心：<b>The song</b> … <b>is popular</b>.", "「歌われている」＝ 過去分詞 <b>sung</b>。sung by that group を The song のすぐ後ろに置く。"], cap="並べ方") +
 chunks([("The", "①", 1), ("song", "②", 1), ("sung", "③", 2), ("by", "④", 2), ("that group", "⑤", 2), ("is", "⑥", 4), ("popular.", "⑦", 1)]) +
 ans("カ　is（6番目）") +
 miss("The song is sung by that group … と始めると popular が余る。is は1つしかないので「人気がある」のほうに使う。that group は2語で<b>1つ</b>と数える。"))

D4 = {"n": 4, "title": "並べかえ", "pt": "", "head": HEAD, "qs": [q1, q2, q3, q4]}
