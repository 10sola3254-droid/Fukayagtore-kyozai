# -*- coding: utf-8 -*-
from common import *

def t(spk, en_, ja):
    return sl(en_, ja, spk=spk, label="")

HEAD = howto("この大問の解き方", "（　）の<b>前の発言</b>に対する返事になっているか、<b>後ろの発言</b>につながるかの2つを確かめる。同じ選択肢は2回使えないので、決めやすい所から入れる。")

SEL = tbl(["記号", "選択肢", "意味"], [
    [">ア", "I'm not sure", "<b>どうかな（自信がない）</b>"], [">イ", "Why not", "<b>どうして（できないの）</b>"], ["ウ", "Don't you", "あなたはしないの"],
    [">エ", "How about you", "<b>あなたはどう</b>"], ["オ", "It's joking", "―"], [">カ", "Stop", "<b>やめて・ストップ</b>"],
    ["キ", "How are you", "元気ですか"], ["ク", "I'm really sure", "本当に自信がある"]])

P = passage("対話文（クリスとリサ ― 理科のレポート）",
 t("Chris", "Have you finished / your science report?", "終わった？ / 理科のレポートは。") +
 t("Lisa", "Yes, of course. / I looked at the stars for three weeks, / and wrote about how they moved.", "うん、もちろん。 / 3週間星を見て、 / どう動いたかについて書いたの。") +
 t("Chris", "[[1:That's nice. / Your report must be good.]]", "いいね。 / きみのレポートはきっといいものだよ。") +
 t("Lisa", "[[1:( 1 ). / It was hard / looking at the stars every evening / at eight o'clock.]]", "（ 1 ）。 / 大変だった / 毎晩星を見るのは / 8時に。") +
 t("Lisa", "Sometimes it was cold, / sometimes it was cloudy, / and sometimes I couldn't watch my favorite TV program.", "寒いときもあれば、 / くもりのときもあったし、 / 好きなテレビ番組を見られないときもあった。") +
 t("Chris", "At least / you finished it.", "少なくとも / きみは終わらせたんだ。") +
 t("Lisa", "[[2:Yes. / ( 2 )? / What topic did you choose?]]", "うん。 / （ 2 ）？ / どんなテーマをえらんだの？") +
 t("Chris", "Actually, to be honest, / I haven't decided on a topic yet.", "じつは、正直に言うと、 / まだテーマを決めていないんだ。") +
 t("Lisa", "What? / You have only one week left / to complete it.", "えっ？ / あと1週間しか残っていないよ / 仕上げるのに。") +
 t("Chris", "I know. / There are so many things / that I want to write about.", "わかってる。 / とてもたくさんあるんだ / 書きたいことが。") +
 t("Chris", "[[3:I visited a science museum / and saw many things. / I even bought two books about rocks. / Did you know that there are …]]", "科学館に行って / いろいろな物を見た。 / 岩石の本も2冊買った。 / 知ってた？ … があるって") +
 t("Lisa", "[[3:( 3 )! / Rocks are interesting, / so just start writing your report.]]", "（ 3 ）！ / 岩石はおもしろいよ、 / だからとにかくレポートを書き始めなよ。") +
 t("Chris", "You are right. / I have the books in my bag. / I think I'll go to the library now.", "そのとおりだね。 / 本はかばんに入っている。 / 今から図書館に行こうと思う。") +
 t("Lisa", "I hope / you finish on time.", "願っているよ / 間に合うように終わることを。") +
 t("Chris", "[[4:Thanks. / Oh no, / I can't write my report now.]]", "ありがとう。 / しまった、 / 今はレポートを書けないよ。") +
 t("Lisa", "[[4:( 4 )?]]", "（ 4 ）？") +
 t("Chris", "[[4:I forgot my pencil case.]]", "筆箱を忘れたんだ。") +
 t("Lisa", "Here, / use this pen.", "はい、 / このペンを使って。"))

q1 = qcard(1, "( 1 )", "", "「きっといいレポートだね」と言われて",
 askline("直前：クリス「きみのレポートは<b>きっといい</b>（must be good）」。直後：リサ「<b>大変だった</b>」と苦労を話す。") +
 bub("ほめられたが、自信をもって「そうだ」とは言えない → <b>I'm not sure.</b>（どうかな・わからない）") +
 ans("ア　I'm not sure"))

q2 = qcard(2, "( 2 )", "", "自分の話が終わって",
 askline("直後：「<b>あなたは</b>どんなテーマをえらんだの？」→ 話を<b>相手に向けている</b>。") +
 bub("自分のことを話したあと、相手にたずねる決まった言い方 → <b>How about you?</b>（あなたはどう？）") +
 ans("エ　How about you") +
 miss("キ How are you?（元気ですか）は会ったときのあいさつ。about があるかどうかで意味が変わる。"))

q3 = qcard(3, "( 3 )", "", "クリスの話が止まらない",
 askline("直前：クリスは岩石の話を始めて「知ってた？…」と<b>話し続けている</b>（文が … で切れている）。直後：「とにかく書き始めなよ」。") +
 bub("話をさえぎって止める → <b>Stop!</b>（ストップ！）。「…」は話のとちゅうで止められたしるし。") +
 ans("カ　Stop"))

q4 = qcard(4, "( 4 )", "", "「今は書けない」と聞いて",
 askline("直前：クリス「今はレポートを<b>書けない</b>（I can't ～）」。直後：クリスが<b>理由</b>（筆箱を忘れた）を答えている。") +
 bub("否定の文（～できない）を受けて理由を聞く → <b>Why not?</b>（どうしてできないの？）") +
 ans("イ　Why not"))

D5 = {"n": 5, "title": "対話文（適する表現をえらぶ）", "pt": "", "head": HEAD + prob("次の対話を読み、文中（ 1 ）〜（ 4 ）にあてはまる最も適切なものを選択肢ア〜クの中から1つ選びなさい。同じものを重複して使うことはできません。") + SEL + P, "qs": [q1, q2, q3, q4]}
