# -*- coding: utf-8 -*-
from common import *

HEAD = howto("この大問の解き方", "① 日本文の<b>主語（～は・～が）</b>と<b>動詞</b>を決める　② 文の型（always の位置・have never ＋ 過去分詞・help ＋ 人 ＋ 動詞 など）を見ぬく　③ <b>全部並べてから</b>4番目を数える。")

q1 = qcard(1, "(1)", "", "always の位置 ／ stay at home",
 prob("（　）内の語句を並べかえ、日本文に合う英文を作り、〔　〕に指示された語順にくる語句の記号を書きなさい。<br>私の父は日曜日にいつも家にいます。〔4番目〕<br>( ア. always　イ. home　ウ. father　エ. on　オ. at　カ. my　キ. stays ) Sundays.") +
 askline("<b>always</b>（いつも）は<b>一般動詞の前</b>。「家にいる」＝ stay at home。「日曜日に」＝ on Sundays。") +
 chunks([("My", "①", 1), ("father", "②", 1), ("always", "③", 2), ("stays", "④", 4), ("at", "⑤", 3), ("home", "⑥", 3), ("on", "⑦", 3), ("Sundays.", "", 0)]) +
 ans("キ　stays（4番目）") +
 miss("stays always とはならべない。always・usually・often は<b>一般動詞の前</b>、be動詞の<b>後ろ</b>（He is always ～）。"))

q2 = qcard(2, "(2)", "", "have never ＋ 過去分詞（一度も～ない）",
 prob("ジョンは今までに納豆を食べてみたことがありません。〔4番目〕<br>( ア. natto　イ. tried　ウ. John　エ. has　オ. never ) before.") +
 askline("「一度も～したことがない」＝ <b>have（has）never ＋ 過去分詞</b>。try ＝ ためしに食べてみる。") +
 chunks([("John", "①", 1), ("has", "②", 1), ("never", "③", 2), ("tried", "④", 4), ("natto", "⑤", 3), ("before.", "", 0)]) +
 ans("イ　tried（4番目）") +
 miss("never は has と過去分詞の<b>間</b>。never has とはならべない。try の過去分詞は y を i にかえて tried。"))

q3 = qcard(3, "(3)", "", "help ＋ 人 ＋ 動詞の原形",
 prob("その男性は彼女がその箱を運ぶのを手伝いました。〔4番目〕<br>( ア. her　イ. helped　ウ. carry　エ. the man　オ. the box ).") +
 askline("「（人）が～するのを手伝う」＝ <b>help ＋ 人 ＋ 動詞の原形</b>。") +
 chunks([("The man", "①", 1), ("helped", "②", 1), ("her", "③", 2), ("carry", "④", 4), ("the box.", "⑤", 3)]) +
 ans("ウ　carry（4番目）") +
 miss("helped her <b>carried</b> とはしない。help の後ろの動詞は、過去の文でも<b>原形</b>。the man・the box はそれぞれ<b>1つ</b>と数える。"))

q4 = qcard(4, "(4)", "", "all ＋ 主語 ＋ 動詞（～するすべて）",
 prob("それは私が言いたかったことのすべてです。〔4番目〕<br>That ( ア. say　イ. is　ウ. to　エ. I　オ. all　カ. wanted ).") +
 askline("まず「それは<b>すべて</b>です」＝ That is all。そのあと「<b>私が言いたかった</b>」を all の後ろに置く。") +
 steps(["<b>That is all</b>（それがすべてだ）。", "どんな「すべて」？ → <b>I wanted to say</b>（私が言いたかった）を all のすぐ後ろに置く。"], cap="並べ方") +
 chunks([("That", "", 0), ("is", "①", 1), ("all", "②", 1), ("I", "③", 2), ("wanted", "④", 4), ("to", "⑤", 3), ("say.", "⑥", 3)]) +
 ans("カ　wanted（4番目）") +
 miss("all と I の間には that（関係代名詞）が省かれている。That is I wanted to say all. とはならべない。"))

D4 = {"n": 4, "title": "並べかえ", "pt": "", "head": HEAD, "qs": [q1, q2, q3, q4]}
