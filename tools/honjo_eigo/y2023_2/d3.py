# -*- coding: utf-8 -*-
from common import *

HEAD = howto("この大問の解き方", "上の文と下の文は<b>ほぼ同じ意味</b>。① 2つの文で<b>同じ所</b>に線を引く　② 残った部分どうしをくらべる　③ 下の文の（　）の前後の語に合う形にする。")

q1 = qcard(1, "(1)", "", "They sell ～ ＝ ～ are sold（受け身）",
 prob("次の各組の英文がほぼ同じ意味を表す文になるように、（　）内に入る最も適切な1語を書きなさい。<br>They sell books at that shop.<br>Books are (　　　) at that shop.") +
 askline("上：（店の人が）本を<b>売っている</b>。下：本が主語 → 本は<b>売られている</b>（受け身 ＝ be動詞 ＋ 過去分詞）。") +
 tbl(["原形", "過去形", "過去分詞"], [[">sell（売る）", "sold", "<b>sold</b>"], ["tell（言う）", "told", "told"], ["buy（買う）", "bought", "bought"]]) +
 ans("sold") +
 miss("selled とは書かない。sell は不規則動詞で sell – sold – sold。are selling にすると「本が売っている」になってしまう。"))

q2 = qcard(2, "(2)", "", "faster ⇔ slower（主語が入れかわる）",
 prob("Chris is a faster runner than Bob.<br>Bob is a (　　　) runner than Chris.") +
 askline("<b>主語が入れかわっている</b>。クリスはボブより速い ＝ ボブはクリスより？") +
 chunks([("Bob", "ボブ", 3), ("＜", "速さ", 0), ("Chris", "クリス", 1)]) +
 bub("ボブのほうが<b>おそい</b> → slow の比較級 <b>slower</b>。") +
 ans("slower") +
 miss("faster のままにしない（主語が逆になっている）。slow のままも×。than があれば比較級（-er）。"))

q3 = qcard(3, "(3)", "", "March ＝ the third month（3番目の月）",
 prob("In Japan, cherry trees bloom in March.<br>In Japan, cherry trees bloom in the third (　　　).") +
 askline("March（3月）は、1年の中で<b>3番目の</b>何？") +
 steps(["January（1月）＝ the first month、February（2月）＝ the second month。", "March（3月）＝ the third <b>month</b>（3番目の月）。"], cap="考え方") +
 ans("month") +
 miss("week（週）や day（日）にしない。つづりは m-o-n-t-h（mouth ＝ 口 とまちがえない）。"))

q4 = qcard(4, "(4)", "", "with me ＝ together（いっしょに）",
 prob("John went to the library with me.<br>John and I went to the library (　　　).") +
 askline("上：ジョンは<b>私と</b>図書館に行った。下：主語が「ジョンと私」→ 2人は<b>いっしょに</b>行った。") +
 chunks([("John and I", "ジョンと私は", 1), ("went to the library", "図書館に行った", 2), ("together.", "いっしょに", 4)]) +
 ans("together") +
 miss("下の文は主語にもう I が入っているので、with me は使えない。つづりは to-get-her と区切ると覚えやすい。"))

D3 = {"n": 3, "title": "書きかえ（同じ意味の文）", "pt": "", "head": HEAD, "qs": [q1, q2, q3, q4]}
