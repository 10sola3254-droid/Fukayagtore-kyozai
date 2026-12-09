# -*- coding: utf-8 -*-
from nt import *
import nt
s = Src(nt.KEY, 3)

HEAD = daimon2(3, "（　）に入る語を選ぶ（文法）",
    "英文の（　）に入る語を4つから選ぶ。本文を読む問題ではないので、<b>（　）のまわりの2〜3語</b>だけ見ればよい。",
    [("(1)", "文の中の「いつ～か」の語順", 2), ("(2)", "もの ＋ which", 3), ("(3)", "魚は「つかまえられた」", 2), ("(4)", "pay attention to", 2), ("(5)", "写真を「とっている」人", 2)],
    extra=dougu("この大問の解き方（3つのチェック）",
      dt(["チェック", "見る所", "例"], [["① （　）の前", "人？ もの？", "a subject（もの）→ which"],
                                    ["② 主語", "する側？ される側？", "fish は つかまえ<b>られる</b>"],
                                    ["③ 文の動詞", "1つの文に動詞は1つ", "is がある → takes は入らない"]]) +
      "<p>1つでも合わない選択肢は×。<b>消していって</b>、残ったものが答え。</p>"))

q1 = (qhead("大問3 (1)", "文の中の「いつ～か」の語順", "") + mondai(s.prob(1)) +
 yaru("「彼女は、<b>私の誕生日がいつか</b>知らない」の正しい語順を選ぶ。") +
 dougu("文の中に入った疑問文は「ふつうの順」", dt(["", "語順"], [["ふつうの疑問文", "When <b>is my birthday</b>?（いつですか）"], ["文の中に入ると", "～ know when <b>my birthday is</b>.（いつか）"]]) +
  tiles([("when", "いつ", 3, "①疑問詞"), ("my birthday", "私の誕生日が", 1, "②主語"), ("is", "～である", 4, "③動詞")])) +
 first("（　）の前の know を見る。", "know のあとに「いつ～か」が入る → 疑問詞 ＋ 主語 ＋ 動詞 の順。") +
 step(1, "疑問詞 → 主語 → 動詞", wg("She|doesn't know|!when|!my birthday|!is.", "彼女は|知らない|いつ|私の誕生日が|～であるか", "彼女は、私の誕生日がいつか知らない。")) +
 step(2, "選択肢を消す", oxs(s, 1)) +
 kotae("④　when my birthday is") +
 machi(["③ when is my birthday にする。→ これは「いつですか？」とたずねる文の順。know のあとでは<b>主語 ＋ 動詞</b>の順にもどす。"]))

q2 = (qhead("大問3 (2)", "もの ＋ which", "") + mondai(s.prob(2)) +
 yaru("a subject（教科）を、後ろの「私がいちばん好きな」で説明する。つなぎの語を選ぶ。") +
 dougu("前が「もの」なら which、「人」なら who", dt(["（　）の前", "使う語"], [["もの・動物（subject・book・dog）", "<span class='r'>which</span>（that）"], ["人（boy・teacher）", "who（that）"]])) +
 first("（　）のすぐ前の言葉を見る。", "a subject（教科）は人ではなく「もの」。") +
 step(1, "（　）の前", wg("English|is|^a subject|( ? )|I like the best.", "英語は|～である|教科|（？）|私がいちばん好きな", "英語は、私がいちばん好きな教科です。")) +
 step(2, "選択肢を消す", oxs(s, 2)) +
 kotae("①　which") +
 machi(["who にする。→ who は「人」のとき。教科は「もの」なので which。"]))

q3 = (qhead("大問3 (3)", "魚は「つかまえられた」", "") + mondai(s.prob(3)) +
 yaru("主語の「とても大きな魚」は、つかまえる側か、<b>つかまえられる側</b>かを決めて、形を選ぶ。") +
 dougu("受け身 ＝ be動詞 ＋ 過去分詞（～される）", dt(["形", "意味"], [["catch", "つかまえる"], ["<span class='r'>was caught</span>", "<span class='r'>つかまえられた</span>（受け身・過去）"]])) +
 first("主語（A very big fish）が「する」のか「される」のかを決める。", "魚は人につかまえ<b>られる</b>もの → 受け身。") +
 step(1, "魚は「される」側", wg("^A very big fish|( ? )|in that river|*yesterday.", "とても大きな魚が|（？）|あの川で|きのう", "とても大きな魚が、きのうあの川で（？）。") +
  "<p>yesterday（きのう）なので過去 → was caught。</p>") +
 step(2, "選択肢を消す", oxs(s, 3)) +
 kotae("④　was caught", note="つかまえられた") +
 machi(["② caught にする。→ 「魚が（何かを）つかまえた」になってしまう。魚は<b>される</b>側。"]))

q4 = (qhead("大問3 (4)", "pay attention to", "") + mondai(s.prob(4)) +
 yaru("先生のアドバイスに「<b>注意をはらう</b>」。pay とセットになる語を選ぶ。") +
 dougu("pay attention to ～ ＝ ～に注意をはらう", tiles([("pay", "はらう", 4), ("attention", "注意を", 1), ("to ～", "～に", 0)]) +
  "<p>pay は「（お金を）はらう」だけでなく、<b>注意をはらう</b>にも使う。セットで覚える。</p>") +
 first("（　）の前後（pay ／ to the teacher's advice）を見る。", "pay ～ to のセットは pay attention to。") +
 step(1, "文の意味", wg("You|need to|^pay|( ? )|to the teacher's advice.", "あなたは|～する必要がある|はらう|（？）|先生のアドバイスに", "あなたは先生のアドバイスに（？）をはらう必要がある。")) +
 step(2, "選択肢を消す", oxs(s, 4)) +
 kotae("①　attention", note="注意") +
 machi(["② money にする。→ アドバイスにお金ははらわない。pay attention to をセットで。"]))

q5 = (qhead("大問3 (5)", "写真を「とっている」人", "") + mondai(s.prob(5)) +
 yaru("「写真を<b>とっている</b>人はダニエルだ」の「とっている」の形を選ぶ。") +
 dougu("名前 ＋ ～ing ＝ ～している（名前）", tiles([("The person", "人", 1, "名前"), ("taking pictures", "写真をとっている", 2, "説明"), ("is", "～である", 4, "文の動詞"), ("Daniel.", "ダニエル", 0)]) +
  "<p>1つの文に動詞は1つ。<b>is</b> がもうあるので、takes・took は入らない。</p>") +
 first("文の動詞（is）をさがす。", "is があるので、（　）には動詞（takes・took）は入らない。") +
 step(1, "is が文の動詞", wg("^The person|( ? ) pictures|*is|Daniel.", "その人は|写真を（？）|～である|ダニエル", "写真を（？）人はダニエルです。")) +
 step(2, "選択肢を消す", oxs(s, 5)) +
 kotae("③　taking", note="とっている") +
 machi(["① taken にする。→ 人が写真に「とられた」になってしまう。人は写真を<b>とっている</b>側。"]))

CARDS = [HEAD, q1, q2, q3, q4, q5]
