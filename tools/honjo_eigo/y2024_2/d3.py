# -*- coding: utf-8 -*-
from common import *

HEAD = howto("この大問の解き方", "上の文と下の文は<b>ほぼ同じ意味</b>。① 2つの文で<b>同じ所</b>に線を引く　② 残った部分どうしをくらべる　③ 下の文の（　）の前後の語に合う形にする。")

q1 = qcard(1, "(1)", "", "watched ～ ＝ went to see ～",
 prob("次の各組の英文がほぼ同じ意味を表す文になるように、（　）内に入る最も適切な1語を書きなさい。<br>Akiko watched a movie at a theater yesterday.<br>Akiko (　　　) to see a movie at a theater yesterday.") +
 askline("下の文は（　）の後ろに <b>to see a movie</b>（映画を見るために）。映画館で見た ＝ 映画を見に<b>行った</b>。") +
 chunks([("Akiko", "アキコは", 1), ("went", "行った", 4), ("to see a movie", "映画を見るために", 2), ("at a theater yesterday.", "きのう映画館に", 3)]) +
 bub("<b>go to see a movie</b> ＝「映画を見に行く」。yesterday（きのう）なので過去形 <b>went</b>。") +
 ans("went") +
 miss("go・goes のままにしない。上の文が watched（過去形）なので、下の文も<b>過去形</b>。go の過去形は不規則で went。"))

q2 = qcard(2, "(2)", "", "2 ＋ 3 ＝ five",
 prob("Bob has two pencils, and David has three.<br>The two boys have (　　　) pencils in total.") +
 askline("<b>in total</b> ＝「合計で」。2人のえんぴつを合わせると？") +
 steps(["ボブ：two（2本）、デイビッド：three（3本）。", "2 ＋ 3 ＝ 5 → <b>five</b>。"], cap="考え方") +
 ans("five") +
 miss("数字の 5 ではなく、英語のつづり <b>five</b> で書く（「1語を書きなさい」）。fiv・faive としない。"))

q3 = qcard(3, "(3)", "", "～, right? ＝ 付加疑問（～, won't he?）",
 prob("Your brother will come back soon, right?<br>Your brother will come back soon, (　　　) he?") +
 askline("「～だよね？」と確かめる文。文の終わりに <b>否定の短い形 ＋ 主語</b>をつける（付加疑問）。") +
 tbl(["前の文", "文の終わり"], [["He <b>is</b> ～,", "<b>isn't</b> he?"], ["He <b>plays</b> ～,", "<b>doesn't</b> he?"], [">He <b>will</b> ～,", "<b>won't</b> he?"], ["He <b>can</b> ～,", "<b>can't</b> he?"]]) +
 bub("前が <b>will</b>（肯定）→ 終わりは否定の <b>won't</b>（will not の短い形）。") +
 ans("won't") +
 miss("willn't とは書かない。will not の短い形は <b>won't</b>。アポストロフィ（'）も忘れない。"))

q4 = qcard(4, "(4)", "", "how old ～ is ＝ ～'s age（年齢）",
 prob("I don't know how old my aunt is.<br>I don't know my aunt's (　　　).") +
 askline("上：おばが<b>何歳か</b>知らない。下：おば<b>の</b>（　）を知らない → （　）は<b>名詞</b>。") +
 chunks([("I don't know", "私は知らない", 1), ("my aunt's", "おばの", 2), ("age.", "年齢を", 4)]) +
 bub("how old ～（何歳か）を名詞1語で言うと <b>age</b>（年齢）。") +
 ans("age") +
 miss("old は形容詞なので my aunt's の後ろに置けない。years も×。同じ形：how tall ～ → height（身長）。"))

D3 = {"n": 3, "title": "書きかえ（同じ意味の文）", "pt": "", "head": HEAD, "qs": [q1, q2, q3, q4]}
