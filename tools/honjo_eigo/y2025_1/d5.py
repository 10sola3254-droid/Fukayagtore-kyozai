# -*- coding: utf-8 -*-
from common import *

def t(spk, en_, ja):
    return sl(en_, ja, spk=spk, label="")

HEAD = howto("この大問の解き方", "（　）の<b>前の発言</b>に対する返事になっているか、<b>後ろの発言</b>につながるかの2つを確かめる。同じ選択肢は2回使えないので、決めやすい所から入れる。")

SEL = tbl(["記号", "選択肢", "意味"], [
    ["ア", "Do we", "私たち、そうだっけ？"], [">イ", "It's too hot", "<b>（それは）熱すぎる</b>"], ["ウ", "I'm too hot", "ぼくは暑すぎる"],
    [">エ", "We do", "<b>（うん）あるね</b>"], [">オ", "No, not my cat", "<b>いや、ぼくのネコのことじゃない</b>"], ["カ", "Now, I will have it today", "さあ、今日それを飲むぞ"],
    [">キ", "I can't have it now", "<b>今は飲んでいられない</b>"], ["ク", "No, it's his cat", "いや、それは彼のネコだ"]])

P = passage("対話文（マーカスとマサキ ― バレーボールの練習とホットチョコレート）",
 t("Marcus", "[[1:Why are you still here? / We have volleyball practice today.]]", "どうしてまだここにいるの？ / 今日はバレーボールの練習があるよ。") +
 t("Masaki", "[[1:( 1 ), / but this chocolate drink / is so delicious!]]", "（ 1 ）、 / でもこのチョコレートの飲み物が / すごくおいしいんだ！") +
 t("Marcus", "What do you mean? / Hurry up!", "どういう意味？ / 急いで！") +
 t("Masaki", "Wait a minute. / I want to finish my drink / before going to practice.", "ちょっと待って。 / 飲み物を飲み終えたいんだ / 練習に行く前に。") +
 t("Marcus", "[[2:Then drink faster.]]", "じゃあ、もっと速く飲みなよ。") +
 t("Masaki", "[[2:I can't. / ( 2 ). / I have a cat's tongue.]]", "できないよ。 / （ 2 ）。 / ぼくは猫舌なんだ。") +
 t("Marcus", "We are already five minutes late. / Coach Brown won't be happy. / In fact, / she'll be very angry.", "もう5分おくれているよ。 / ブラウンコーチはよく思わないよ。 / じっさい、 / すごくおこるよ。") +
 t("Marcus", "[[3:Sorry, / what did you say / about your cat?]]", "ごめん、 / 何て言ったの？ / きみのネコについて。") +
 t("Masaki", "[[3:( 3 ). / Don't worry, / just forget it.]]", "（ 3 ）。 / 気にしないで、 / わすれて。") +
 t("Marcus", "Well, / either finish your drink / or leave it. / We have to go!", "じゃあ、 / 飲み終えるか / 置いていくかだ。 / 行かなくちゃ！") +
 t("Masaki", "Okay, / I'm coming.", "わかった、 / 今行くよ。") +
 t("Marcus", "Wait! / It's okay, / don't worry. / You can enjoy your drink now.", "待って！ / だいじょうぶ、 / 心配ないよ。 / 今は飲み物を楽しんでいいよ。") +
 t("Masaki", "Why? / Did something happen?", "どうして？ / 何かあったの？") +
 t("Marcus", "Volleyball practice is on Wednesdays, / and I've just realized / it's Tuesday today.", "バレーボールの練習は水曜日で、 / 今気づいたんだけど / 今日は火曜日だ。") +
 t("Masaki", "[[4:Tuesday? / ( 4 ).]]", "火曜日？ / （ 4 ）。") +
 t("Marcus", "[[4:Why not?]]", "どうしてだめなの？") +
 t("Masaki", "[[4:I'm late for my piano lesson. / I have to go. / See you tomorrow.]]", "ピアノのレッスンにおくれちゃう。 / 行かなくちゃ。 / また明日。") +
 t("Marcus", "What about your hot chocolate?", "きみのホットチョコレートはどうするの？"))

q1 = qcard(1, "( 1 )", "", "「練習があるよ」と言われて",
 askline("直前：マーカス「今日は練習が<b>ある</b>（We <b>have</b> ～）」。直後：<b>but</b> ～（でも、飲み物がおいしい）。") +
 bub("「うん、<b>あるね</b>」とみとめてから but でつなぐ → <b>We do</b>, but ～。do は have practice の代わり。") +
 ans("エ　We do") +
 miss("ア Do we?（そうだっけ？）は<b>たずねる</b>形。後ろが「, but ～」と続くので、文の形の エ。"))

q2 = qcard(2, "( 2 )", "", "速く飲めないわけ",
 askline("直前：「もっと速く飲みなよ」「<b>できない</b>」。直後：I have a cat's tongue.（ぼくは<b>猫舌</b>だ）") +
 bub("飲めない<b>理由</b>が入る。飲み物は hot chocolate → <b>It's too hot.</b>（熱すぎる）。") +
 ans("イ　It's too hot") +
 miss("ウ <b>I'm</b> too hot は「ぼくが暑い」。熱いのは飲み物なので、主語は <b>It</b>。"))

q3 = qcard(3, "( 3 )", "", "「ネコが何だって？」と聞かれて",
 askline("直前：マーカス「きみの<b>ネコ</b>について何て言った？」。直後：Don't worry, just forget it.（気にしないで、わすれて）") +
 bub("cat's tongue（猫舌）を「ネコの話」と聞きまちがえている → 「<b>いや、ぼくのネコのことじゃないよ</b>」<b>No, not my cat.</b>") +
 ans("オ　No, not my cat") +
 miss("ク No, it's his cat は「彼のネコだ」。そもそも<b>ネコの話ではない</b>。"))

q4 = qcard(4, "( 4 )", "", "火曜日だと気づいて",
 askline("直後：マーカス「<b>Why not?</b>（どうして<b>だめ</b>なの？）」→（ 4 ）は「～<b>ない</b>」という文。そのあと「ピアノのレッスンにおくれる」。") +
 bub("Why not? は<b>否定の文</b>を受けて理由を聞く → <b>I can't have it now.</b>（今は飲んでいられない）。have ＝ 飲む。") +
 ans("キ　I can't have it now") +
 miss("カ（今日飲むぞ）は否定がないので、Why not? とつながらない。"))

D5 = {"n": 5, "title": "対話文（適する表現をえらぶ）", "pt": "", "head": HEAD + prob("次の対話を読み、文中（ 1 ）〜（ 4 ）にあてはまる最も適切なものを選択肢ア〜クの中から1つ選びなさい。同じものを重複して使うことはできません。") + SEL + P, "qs": [q1, q2, q3, q4]}
