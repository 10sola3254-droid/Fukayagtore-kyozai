# -*- coding: utf-8 -*-
from nt import *
import nt
s = Src(nt.KEY, 3)

HEAD = daimon2(3, "（　）に入る語を選ぶ（文法）",
    "英文の（　）に入る語を4つから選ぶ。本文を読む問題ではないので、<b>（　）のまわりの2〜3語</b>だけ見ればよい。",
    [("(1)", "曜日の順番", 3), ("(2)", "場所がすぐ後ろに来る動詞", 2), ("(3)", "「たくさんの子どもたち」の形", 2), ("(4)", "期間（a week）の前の語", 2), ("(5)", "くつを「ぬぐ」", 3)],
    extra=dougu("この大問の解き方（3つのチェック）",
      dt(["チェック", "見る所", "例"], [["① （　）のすぐ後ろ", "to がある？ 場所？ 期間？", "（　）Kyoto ／（　）a week"],
                                    ["② 主語・be動詞", "1人か、2人以上か", "There <b>were</b> → 2人以上"],
                                    ["③ セットの言葉", "いっしょに使う語", "take <b>off</b>（ぬぐ）"]]) +
      "<p>1つでも合わない選択肢は×。<b>消していって</b>、残ったものが答え。</p>"))

q1 = (qhead("大問3 (1)", "曜日の順番", "") + mondai(s.prob(1)) +
 yaru("「水曜日と金曜日の<b>間</b>」の曜日を選ぶ。") +
 dougu("between A and B ＝ AとBの間", wg("( ? )|is|*between|^Wednesday|and|^Friday.", "（？）は|～である|～の間|水曜日|と|金曜日", "（？）は水曜日と金曜日の間にある。") +
  dt(["月", "火", "水", "木", "金", "土", "日"], [["Monday", "Tuesday", "Wednesday", "<span class='r'>Thursday</span>", "Friday", "Saturday", "Sunday"]])) +
 first("between のあとの2つの曜日（Wednesday・Friday）を日本語にする。", "水と金がわかれば、間は1つだけ。") +
 step(1, "水 → ？ → 金", tiles([("Wednesday", "水曜日", 0), ("Thursday", "木曜日", 4, "ここ"), ("Friday", "金曜日", 0)])) +
 step(2, "選択肢を消す", oxs(s, 1)) +
 kotae("③　Thursday", note="木曜日") +
 machi(["Tuesday（火）と Thursday（木）をまちがえる。→ <b>Thu</b>rsday ＝ 木曜日（サーズデイ）。Tue ＝ 火曜日（チューズデイ）。"]))

q2 = (qhead("大問3 (2)", "場所がすぐ後ろに来る動詞", "") + mondai(s.prob(2)) +
 yaru("（　）のすぐ後ろに <b>Kyoto（場所）</b>がある。to や in なしで、場所をすぐ置ける動詞を選ぶ。") +
 dougu("visit だけは to がいらない",
  dt(["動詞", "場所の前", "例"], [["go（行く）", "to が必要", "went <b>to</b> Kyoto"], ["come（来る）", "to が必要", "came <b>to</b> Kyoto"],
                              ["arrive（着く）", "in / at が必要", "arrived <b>in</b> Kyoto"], ["<span class='r'>visit（訪れる）</span>", "<span class='r'>何もいらない</span>", "<span class='r'>visited Kyoto</span>"]])) +
 first("（　）と Kyoto の間に、to や in があるかを見る。", "間に何もない → 場所をすぐ置ける動詞しか入らない。") +
 step(1, "（　）の後ろを見る", wg("We|( ? )|^Kyoto|on our school trip|last year.", "私たちは|（？）|京都|修学旅行で|去年", "私たちは去年、修学旅行で京都を（？）。") +
  "<p>（　）のすぐ後ろが Kyoto。to も in もない。</p>") +
 step(2, "選択肢を消す", oxs(s, 2)) +
 kotae("③　visited", note="訪れた") +
 machi(["「京都に行った」と考えて went を選ぶ。→ went なら went <b>to</b> Kyoto。to がないので visited。"]))

q3 = (qhead("大問3 (3)", "「たくさんの子どもたち」の形", "") + mondai(s.prob(3)) +
 yaru("were（2人以上のときの形）に合う「<b>たくさんの子どもたち</b>」を選ぶ。") +
 dougu("many と much・child と children",
  dt(["語", "意味", "後ろに来るもの"], [["many", "たくさんの", "<b>数えられる</b>名詞の複数形（children）"], ["much", "たくさんの", "<b>数えられない</b>名詞（water など）"],
                                ["child", "子ども（1人）", "―"], ["children", "子どもたち（2人以上）", "―"]])) +
 first("were を見る。", "were は「2人以上」のときの形。だから名詞は children（複数形）。") +
 step(1, "were → children", wg("There|*were|( ? )|on the bus.", "～がいた|（2人以上）|（？）|バスに", "バスに（？）がいた。") +
  "<p>children があるのは③と④だけ。①②に×。</p>") +
 step(2, "many か much か", "<p>child（子ども）は<b>数えられる</b> → many。much は数えられない名詞用なので④に×。</p>" + oxs(s, 3)) +
 kotae("③　many children", note="たくさんの子どもたち") +
 machi(["much children を選ぶ。→ 数えられる名詞には <b>many</b>。", "childs と考える。→ child の複数形は <b>children</b>。"]))

q4 = (qhead("大問3 (4)", "期間（a week）の前の語", "") + mondai(s.prob(4)) +
 yaru("has been（ずっと～している）＋（　）＋ <b>a week（1週間）</b>。期間の前に置く語を選ぶ。") +
 dougu("for と since のちがい",
  dt(["語", "後ろに来るもの", "例"], [["<span class='r'>for</span>", "<b>長さ</b>（どのくらいの間）", "for a week（1週間）"], ["since", "<b>始まった時</b>（いつから）", "since Monday（月曜から）"]])) +
 first("（　）の後ろの a week を見る。", "a week は「長さ」。長さの前は for。") +
 step(1, "a week は長さ", wg("He|*has been sick in bed|( ? )|^a week.", "彼は|ずっと病気で寝ている|（？）|1週間", "彼は1週間（？）病気で寝ている。")) +
 step(2, "選択肢を消す", oxs(s, 4)) +
 kotae("①　for", note="～の間") +
 machi(["「1週間<b>前から</b>」と考えて since を選ぶ。→ since の後ろは「月曜日」「去年」のような始まった時。a week は長さなので for。"]))

q5 = (qhead("大問3 (5)", "くつを「ぬぐ」", "") + mondai(s.prob(5)) +
 yaru("家に入る前に、くつを「<b>ぬぐ</b>」。take とセットで「ぬぐ」になる語を選ぶ。") +
 dougu("take ＋ 1語 で意味が変わる",
  dt(["セット", "意味"], [["<span class='r'>take off</span>", "<span class='r'>ぬぐ</span>"], ["put on", "着る・はく（反対）"], ["take away", "持ち去る"], ["take back", "取り返す"]])) +
 first("文の意味を日本語でつかむ：「日本では、家に入る前にくつを（　）必要がある」。", "くつを「ぬぐ」とわかれば、take off だけ。") +
 step(1, "文の意味", wg("In Japan,|you need to|^take ( ? )|your shoes|before entering the house.", "日本では|～する必要がある|（？）|あなたのくつを|家に入る前に", "日本では、家に入る前にくつを（？）必要がある。")) +
 step(2, "選択肢を消す", oxs(s, 5)) +
 kotae("④　off", note="take off ＝ ぬぐ") +
 machi(["take away（持ち去る）にする。→「ぬぐ」は take <b>off</b>。反対の put on（はく）とセットで覚える。"]))

CARDS = [HEAD, q1, q2, q3, q4, q5]
