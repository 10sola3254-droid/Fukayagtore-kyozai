# -*- coding: utf-8 -*-
from common import *

HEAD = howto("この大問の解き方", "上の文と下の文は<b>ほぼ同じ意味</b>。① 2つの文で<b>同じ所</b>に線を引く　② 残った部分どうしをくらべる　③ 下の文の（　）の前後の語に合う形にする。")

q1 = qcard(1, "(1)", "", "your notebook ＝ yours（あなたのもの）",
 prob("次の各組の英文がほぼ同じ意味を表す文になるように、（　）内に入る最も適切な1語を書きなさい。<br>Which is your notebook?<br>Which notebook is (　　　)?") +
 askline("上：どれが<b>あなたのノート</b>？　下：どのノートが<b>あなたのもの</b>？") +
 tbl(["～は", "～の", "～を・に", "<b>～のもの</b>"], [["I", "my", "me", "mine"], [">you", "your", "you", "<b>yours</b>"], ["he", "his", "him", "his"], ["she", "her", "her", "hers"]]) +
 ans("yours") +
 miss("your のままにしない。your の後ろには名詞がいる（your notebook）。後ろに名詞がないときは <b>yours</b>。"))

q2 = qcard(2, "(2)", "", "We know him well ＝ famous（有名な）",
 prob("Fred is a writer. We know him well.<br>Fred is a (　　　) writer.") +
 askline("みんなが彼を<b>よく知っている</b>作家 ＝ どんな作家？　a の後ろ・writer の前なので<b>形容詞</b>。") +
 chunks([("Fred is", "フレッドは", 1), ("a", "", 0), ("famous", "有名な", 4), ("writer.", "作家だ", 2)]) +
 bub("みんなによく知られている ＝ <b>famous</b>（有名な）。") +
 ans("famous") +
 miss("popular（人気のある）は「好かれている」という意味。「よく知っている」に合うのは famous。つづりは f-a-m-o-u-s。"))

q3 = qcard(3, "(3)", "", "if we don't have ～ ＝ without ～（～なしで）",
 prob("We cannot live if we don't have water.<br>We cannot live (　　　) water.") +
 askline("「もし水を<b>持っていなければ</b>」を1語で。（　）の後ろは名詞 water だけ。") +
 chunks([("We cannot live", "私たちは生きられない", 1), ("without", "～なしでは", 4), ("water.", "水", 3)]) +
 bub("<b>without ～</b> ＝「～<b>なしで</b>」。with（～といっしょに）の反対。") +
 ans("without") +
 miss("with にすると「水があると生きられない」になってしまう。no は live no water とは言えない。"))

q4 = qcard(4, "(4)", "", "not as difficult as ＝ easier than",
 prob("This problem is not as difficult as that one.<br>This problem is (　　　) than that one.") +
 askline("上：この問題はあの問題<b>ほどむずかしくない</b>。下：than があるので<b>比較級</b>。") +
 chunks([("この問題", "this", 1), ("＜", "むずかしさ", 0), ("あの問題", "that one", 3)]) +
 steps(["あの問題ほどむずかしくない ＝ この問題のほうが<b>かんたん</b>。", "difficult の反対は easy。比較級は y を i にかえて <b>easier</b>。"], cap="考え方") +
 ans("easier") +
 miss("easyer と書かない（y → i ＋ er）。more easy も×。<b>not as ～ as …</b> は「…ほど～ない」。"))

D3 = {"n": 3, "title": "書きかえ（同じ意味の文）", "pt": "", "head": HEAD, "qs": [q1, q2, q3, q4]}
