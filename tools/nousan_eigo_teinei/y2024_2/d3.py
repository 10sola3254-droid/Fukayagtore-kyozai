# -*- coding: utf-8 -*-
from nt import *
import nt
s = Src(nt.KEY, 3)

HEAD = daimon2(3, "（　）に入る語を選ぶ（文法）",
    "英文の（　）に入る語を4つから選ぶ。本文を読む問題ではないので、<b>（　）のまわりの2〜3語</b>だけ見ればよい。",
    [("(1)", "ago → 過去形", 3), ("(2)", "「あなたがはいている」くつ", 1), ("(3)", "祖母の息子は？", 3), ("(4)", "かぎは「見つけられた」", 2), ("(5)", "as ～ as you can", 2)],
    extra=dougu("この大問の解き方（3つのチェック）",
      dt(["チェック", "見る所", "例"], [["① 時の言葉", "ago・yesterday など", "five years ago → 過去形"],
                                    ["② 主語", "する側？ される側？", "key は見つけ<b>られる</b>"],
                                    ["③ 文の動詞", "1つの文に動詞は1つ", "look がある → are wearing だけは入らない"]]) +
      "<p>1つでも合わない選択肢は×。<b>消していって</b>、残ったものが答え。</p>"))

q1 = (qhead("大問3 (1)", "ago → 過去形", "") + mondai(s.prob(1)) +
 yaru("「家族は<b>5年前</b>ロンドンに住んでいた」の形を選ぶ。") +
 dougu("ago があれば過去形", dt(["時の言葉", "形"], [["～ ago（～前）", "<span class='r'>過去形</span>（lived）"], ["yesterday・last ～", "過去形"], ["for ～・since ～", "現在完了（have lived）"]])) +
 first("文の最後の five years ago を見る。", "ago（～前）ははっきりした過去 → 過去形。") +
 step(1, "ago を見る", wg("My family|( ? )|in London|*five years ago.", "私の家族は|（？）|ロンドンに|5年前", "家族は5年前ロンドンに（？）。")) +
 step(2, "選択肢を消す", oxs(s, 1)) +
 kotae("③　lived", note="住んでいた") +
 machi(["① have lived にする。→ 現在完了は ago といっしょに使えない。"]))

q2 = (qhead("大問3 (2)", "「あなたがはいている」くつ", "") + mondai(s.prob(2)) +
 yaru("「<b>あなたがはいている</b>くつは高そうに見える」の「あなたがはいている」を選ぶ。") +
 dougu("名前 ＋ 主語 ＋ 動詞 ＝ （主語）が～している（名前）", tiles([("The shoes", "くつ", 1, "名前"), ("you are wearing", "あなたがはいている", 2, "説明"), ("look expensive", "高そうに見える", 4, "文の動詞")]) +
  "<p>くつ（the shoes）のすぐ後ろに <b>you ＋ 動詞</b> を置いて説明する。</p>") +
 first("はいているのはだれかを考える。", "くつは「はく」側ではない。はいているのは<b>あなた</b>。") +
 step(1, "文の動詞は look", wg("^The shoes|( ? )|*look|expensive.", "そのくつ|（？）|見える|高い", "（？）くつは高そうに見える。")) +
 step(2, "選択肢を消す", oxs(s, 2)) +
 kotae("④　you are wearing", note="あなたがはいている") +
 machi(["② that are wearing にする。→ くつが（何かを）はいていることになる。はいているのは you。"]))

q3 = (qhead("大問3 (3)", "祖母の息子は？", "") + mondai(s.prob(3)) +
 yaru("「ジョンは私の<b>祖母の息子</b>です。彼は私の（　）です」の（　）を選ぶ。") +
 dougu("家族の言葉", dt(["英語", "意味"], [["<span class='r'>uncle</span>", "<span class='r'>おじ</span>（親の兄弟）"], ["aunt", "おば（親の姉妹）"], ["brother", "兄弟"], ["child", "子ども"]])) +
 first("祖母の息子は、自分から見てだれかを考える。", "祖母の息子 ＝ お父さん・お母さんの兄弟（男）＝ おじ。") +
 step(1, "家族の図で考える", tiles([("grandmother", "祖母", 0), ("son（男）", "祖母の息子", 4, "→"), ("uncle", "私のおじ", 2)]) +
  wg("John|is|^my grandmother's son.", "ジョンは|～である|私の祖母の息子", "ジョンは私の祖母の息子です。")) +
 step(2, "選択肢を消す", oxs(s, 3)) +
 kotae("④　uncle", note="おじ") +
 machi(["① aunt にする。→ aunt は「おば」（女性）。son（息子）は男 → uncle。"]))

q4 = (qhead("大問3 (4)", "かぎは「見つけられた」", "") + mondai(s.prob(4)) +
 yaru("「私のかぎはどこで<b>見つけられた</b>のか」の形を選ぶ。") +
 dougu("受け身 ＝ be動詞 ＋ 過去分詞", dt(["形", "意味"], [["was <span class='r'>found</span>", "<span class='r'>見つけられた</span>"], ["was finding", "見つけていた（かぎが？）"]]) +
  "<p>疑問文になっても受け身の形は同じ。Where が最初に出ているだけ。</p>") +
 first("主語（my key）が「する」のか「される」のかを決める。", "かぎは人に見つけ<b>られる</b>もの → 受け身。") +
 step(1, "主語はかぎ", wg("Where|*was|^my key|( ? )?", "どこで|（受け身の was）|私のかぎは|（？）", "私のかぎはどこで（？）のか。")) +
 step(2, "選択肢を消す", oxs(s, 4)) +
 kotae("③　found", note="見つけられた") +
 machi(["② finding にする。→ かぎが何かを見つけていたことになる。かぎは<b>される</b>側。"]))

q5 = (qhead("大問3 (5)", "as ～ as you can", "") + mondai(s.prob(5)) +
 yaru("「<b>できるだけ速く</b>歩いてください」。as と as の間に入る形を選ぶ。") +
 dougu("as ～ as の間は「もとの形」", tiles([("as", "", 1), ("fast", "速く（もとの形）", 4), ("as you can", "できるだけ", 1)]) +
  "<p>as と as の間には -er や more をつけない。faster・slower・more slowly は than とセット。</p>") +
 first("選択肢の中で、-er も more もついていない語をさがす。", "もとの形は fast だけ。") +
 step(1, "as ～ as", wg("Please walk|*as|( ? )|*as you can.", "歩いてください|同じくらい|（？）|あなたができる", "できるだけ（？）歩いてください。")) +
 step(2, "選択肢を消す", oxs(s, 5)) +
 kotae("①　fast", note="速く") +
 machi(["② faster にする。→ as と as の間に比較級（-er）は入らない。"]))

CARDS = [HEAD, q1, q2, q3, q4, q5]
