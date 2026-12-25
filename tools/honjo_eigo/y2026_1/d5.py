# -*- coding: utf-8 -*-
from common import *

def t(spk, en_, ja):
    return sl(en_, ja, spk=spk, label="")

HEAD = howto("この大問の解き方", "（　）の<b>前の発言</b>に対する返事になっているか、<b>後ろの発言</b>につながるかの2つを確かめる。同じ選択肢は2回使えないので、決めやすい所から入れる。")

SEL = tbl(["記号", "選択肢", "意味"], [
    ["ア", "That's too good", "それはよすぎる"], [">イ", "Of course", "<b>もちろん</b>"], [">ウ", "I'd be happy to", "<b>よろこんで（するよ）</b>"],
    ["エ", "You can't be helped", "あなたは助けられない"], ["オ", "Not at all", "まったく～ない／どういたしまして"], ["カ", "It would be good", "それはよいだろう"],
    [">キ", "It can't be helped", "<b>しかたがない</b>"], [">ク", "That's too bad", "<b>それは大変だね</b>（お気の毒に）"]])

P = passage("対話文（リュウとミオ ― エッセイの印刷）",
 t("Ryu", "Good morning, Mio! / How was your summer vacation?", "おはよう、ミオ！ / 夏休みはどうだった？") +
 t("Mio", "Oh, hi Ryu. / It was great, / [[1:but I'm having a terrible morning now.]]", "あら、リュウ。 / 最高だったよ、 / でも今、ひどい朝なの。") +
 t("Ryu", "[[1:( 1 ). / What's wrong?]]", "（ 1 ）。 / どうしたの？") +
 t("Mio", "We have to hand in our English essays today, / but my home printer isn't working.", "今日、英語のエッセイを出さないといけないの、 / でも家のプリンターが動かないの。") +
 t("Ryu", "[[2:Do you think / Mr. Allen will get angry?]]", "思う？ / アレン先生はおこると。") +
 t("Mio", "[[2:( 2 ). / He often gets angry / if we don't hand in homework.]] / What should I do?", "（ 2 ）。 / 先生はよくおこるの / 宿題を出さないと。 / どうしたらいい？") +
 t("Ryu", "Don't panic. / Did you bring the essay data?", "あわてないで。 / エッセイのデータは持ってきた？") +
 t("Mio", "Yes, / it's on this USB memory stick.", "うん、 / このUSBメモリに入ってる。") +
 t("Ryu", "Perfect. / Let's go to the convenience store near the station / and print it out.", "かんぺきだ。 / 駅の近くのコンビニに行って / 印刷しよう。") +
 t("Mio", "I didn't know / you could do that! / [[3:Will you show me how?]]", "知らなかった / そんなことができるなんて！ / やり方を教えてくれる？") +
 t("Ryu", "[[3:( 3 ).]] / You can buy me a drink / as a thank-you present.", "（ 3 ）。 / 飲み物を買ってくれればいいよ / お礼のプレゼントとして。") +
 t("Mio", "Anything you like!", "好きなものを何でも！") +
 t("Ryu", "OK. / You have ¥20, right?", "よし。 / 20円持ってるよね？") +
 t("Mio", "[[4:No, / I don't have any coins.]] / I always use PayPay.", "ううん、 / 小銭は1枚もないの。 / いつも PayPay を使うから。") +
 t("Ryu", "[[4:( 4 ). / I'll lend you ¥20 now.]]", "（ 4 ）。 / 今、20円貸すよ。") +
 t("Mio", "You're the best! / I'll buy you two drinks.", "あなたは最高！ / 飲み物を2本買うね。") +
 t("Ryu", "I'm not that thirsty!", "そんなにのどはかわいてないよ！"))

q1 = qcard(1, "( 1 )", "", "相手のよくない話を聞いたとき",
 askline("直前：ミオ「今、<b>ひどい朝</b>なの」。直後：What's wrong?（どうしたの？）") +
 bub("よくない知らせを聞いたら <b>That's too bad.</b>（それは大変だね）。そのあとで理由をたずねている。") +
 ans("ク　That's too bad") +
 miss("ア That's too good は形が似ているだけ。too <b>bad</b> が決まった言い方。"))

q2 = qcard(2, "( 2 )", "", "Do you think ～? への返事",
 askline("直前：リュウ「アレン先生は<b>おこると思う？</b>」。直後：He often gets angry（よくおこる）。") +
 bub("直後で「よくおこる」と言っている → 返事は「<b>おこると思う</b>」＝ <b>Of course.</b>（もちろん）。") +
 ans("イ　Of course") +
 miss("オ Not at all（まったく～ない）は「おこらない」の意味になり、後ろの He often gets angry と合わない。"))

q3 = qcard(3, "( 3 )", "", "Will you ～?（～してくれる？）への返事",
 askline("直前：ミオ「<b>やり方を教えてくれる？</b>」（Will you ～? ＝ お願い）。") +
 bub("お願いを引き受けるとき <b>I'd be happy to.</b>（よろこんで）。to の後ろに show you how が省略されている。") +
 ans("ウ　I'd be happy to") +
 miss("Of course も意味は合うが、( 2 ) で使う。( 2 ) に I'd be happy to は入らないので、こちらが ウ。"))

q4 = qcard(4, "( 4 )", "", "どうしようもないとき",
 askline("直前：ミオ「<b>小銭がない</b>」。直後：I'll lend you ¥20 now.（今、20円貸すよ）") +
 bub("小銭がないのは今どうにもならない → <b>It can't be helped.</b>（しかたがない）→ だから貸すよ。") +
 ans("キ　It can't be helped") +
 miss("エ You can't be helped は「あなたは助けられない」。主語は <b>It</b>。"))

D5 = {"n": 5, "title": "対話文（適する表現をえらぶ）", "pt": "", "head": HEAD + prob("次の対話を読み、文中（ 1 ）〜（ 4 ）にあてはまる最も適切なものを選択肢ア〜クの中から1つ選びなさい。同じものを重複して使うことはできません。") + SEL + P, "qs": [q1, q2, q3, q4]}
