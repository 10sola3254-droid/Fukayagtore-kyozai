# -*- coding: utf-8 -*-
from tk import *

HEAD = daimon(2, "フリーマーケットの案内を英語で書く", "13点",
    "けやき街フリーマーケットの〔日本語のメモ〕を、英語の案内にする。日本語と英語は<b>同じ順に並んでいる</b>ので、空欄と同じ行の日本語を英語にすればよい。",
    [("問1", "A・B・C に英語1語", "各3点", 3), ("問2", "D に3語以上（バッグを持ってきて）", "4点", 2)],
    extra=dougu("メモと案内（同じ行どうしが同じ意味）", dt(["日本語のメモ", "英語の案内"], [
        ["けやき街フリーマーケットに<b>来て楽しんで</b>ください！", "Come and【 A 】the Keyaki Town Flea Market!"],
        ["<b>たくさんの種類</b>の中古の本，CD，DVD や食器などがあります。", "There will be many【 B 】of used books, CDs, DVDs and dishes."],
        ["日時：<b>6月</b>18日（土）午前9時～午後5時", "Time and Date: From 9 a.m. to 5 p.m. on Saturday,【 C 】18"],
        ["<b>買い物のためのバッグを持ってきて</b>ください。", "Please【 D 】for shopping."]])))

q1 = (qhead("大問2 問1", "メモをもとに、A・B・C に英語1語", "各3点（9点）") +
 mondai("〔日本語のメモ〕をもとに、空欄 A ～ C にあてはまる適切な1語を、それぞれ英語で書きなさい。（省略した形や数字は使わない）") +
 yaru("空欄と<b>同じ行</b>の日本語を見つけて、その1語を英語にする。") +
 dougu("1語の英語", dt(["空欄", "日本語", "英語"], [["A", "楽しむ", "enjoy"], ["B", "種類（many のあと）", "kind → <b>kinds</b>"], ["C", "6月", "<b>J</b>une（大文字）"]]) +
  "<p>many（たくさんの）のあとの名詞は<b>複数形</b>（s をつける）。月の名前は<b>大文字</b>で始める。</p>") +
 first("A の行：「来て<b>楽しんで</b>」に線を引く。", "Come and（来て）のあとに残っている日本語は「楽しんで」だけ。") +
 step(1, "A：来て楽しんで", wg("^Come and|!enjoy|the Keyaki Town Flea Market!", "来て|楽しんで|けやき街フリーマーケットを", "来て、けやき街フリーマーケットを楽しんで！")) +
 step(2, "B：たくさんの種類", wg("There will be|^many|!kinds|of used books, …", "～がある|たくさんの|種類|中古の本などの", "中古の本などの、たくさんの種類がある。") +
  "<p>many kinds of ～ ＝ たくさんの種類の～（kind に <b>s</b>）。</p>") +
 step(3, "C：6月", wg("on Saturday,|!June|18", "土曜日|6月|18日", "6月18日（土）") + "<p>月は大文字：January, February, … <b>June</b>, July …</p>") +
 kotae("A enjoy　B kinds　C June", ["A enjoy　B kinds（s をつける）　C June（J は大文字）"]) +
 machi(["B を kind と書く。→ many のあとは kinds。", "C を june と書く。→ 月は大文字で始める。", "C を 6 と書く。→ 数字は使わない。"]))

q2 = (qhead("大問2 問2", "D に3語以上の英語を書く", "4点") +
 mondai("〔日本語のメモ〕をもとに、空欄 D に適切な3語以上の英語を書きなさい。<br><span class='en'>Please【 D 】for shopping.</span>", "メモ：買い物のためのバッグを持ってきてください。") +
 yaru("「<b>バッグを持ってきて</b>」を3語以上の英語にする。") +
 dougu("Please の文", dt(["日本語", "英語"], [["～してください", "Please ＋ <b>動詞の元の形</b>"], ["持ってくる", "bring"], ["バッグ（1つ）", "a bag ／ your bag"]])) +
 first("Please のすぐあとに<b>動詞</b>（bring）を置く。", "Please のあとは「何をするか」が来る。") +
 step(1, "マスに入れる", boxes([("Please", "", "fix"), ("bring", "持ってくる", "a"), ("a", "1つの", "a"), ("bag", "バッグ", "a"), ("for shopping.", "", "fix")])) +
 kotae("bring a bag", ["Please <span class='r'>bring a bag</span> for shopping."], note="bring your bag ／ bring your own bag なども正解") +
 machi(["bring bag と2語で書く。→ bag の前に a か your（3語以上の条件）。", "brings a bag と書く。→ Please のあとは元の形。"]))

CARDS = [HEAD, q1, q2]
