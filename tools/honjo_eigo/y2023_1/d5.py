# -*- coding: utf-8 -*-
from common import *

def t(spk, en_, ja):
    return sl(en_, ja, spk=spk, label="")

HEAD = howto("この大問の解き方", "（　）の<b>前の発言</b>に対する返事になっているか、<b>後ろの発言</b>につながるかの2つを確かめる。同じ選択肢は2回使えないので、決めやすい所から入れる。")

SEL = tbl(["記号", "選択肢", "意味"], [
    [">ア", "I see", "<b>なるほど</b>"], ["イ", "I think so", "そう思います"], ["ウ", "Only a minute", "1分だけ"],
    [">エ", "Yes", "<b>はい</b>"], ["オ", "I can't see", "見えません"], [">カ", "Wait", "<b>待って</b>"],
    [">キ", "I'm sorry", "<b>申しわけありません</b>"], ["ク", "This is the truth", "これが真実です"]])

P = passage("対話文（ヒロアキと店員 ― オーストラリアのアイスコーヒー）",
 t("Hiroaki", "Excuse me.", "すみません。") +
 t("Waiter", "Yes, / how may I help you?", "はい、 / どうなさいましたか。") +
 t("Hiroaki", "[[1:I ordered an iced coffee / 10 minutes ago, / but it still hasn't come.]]", "アイスコーヒーを注文しました / 10分前に、 / でもまだ来ていません。") +
 t("Waiter", "[[1:( 1 ). / I'll check and see / why it is taking so long.]]", "（ 1 ）。 / 確かめてまいります / なぜこんなに時間がかかっているのか。") +
 t("Hiroaki", "Thank you. / I'm in a hurry.", "ありがとう。 / 急いでいるんです。") +
 para("A few minutes later（数分後）") +
 t("Waiter", "Here you are. / One iced coffee.", "お待たせしました。 / アイスコーヒーです。") +
 t("Hiroaki", "I didn't order this! / I said / I want an iced coffee.", "これは注文していません！ / 言いました / アイスコーヒーがほしいと。") +
 t("Waiter", "This is an iced coffee.", "これがアイスコーヒーです。") +
 t("Hiroaki", "But there is ice-cream and cream in it. / In fact, / it looks like a parfait.", "でもアイスクリームとクリームが入っています。 / じっさい、 / パフェのように見えます。") +
 t("Waiter", "[[2:Perhaps you are from overseas?]]", "ひょっとして海外からいらっしゃいましたか。") +
 t("Hiroaki", "[[2:( 2 ). / But what does that have to do / with my iced coffee?]]", "（ 2 ）。 / でもそれが何の関係があるのですか / 私のアイスコーヒーと。") +
 t("Waiter", "[[3:Here in Australia, / iced coffee is made / with cream, ice-cream and milk.]]", "ここオーストラリアでは、 / アイスコーヒーは作られます / クリーム、アイスクリーム、牛乳で。") +
 t("Hiroaki", "[[3:( 3 ). / What about sugar?]]", "（ 3 ）。 / さとうはどうですか。") +
 t("Waiter", "No, it's not included. / If you want sugar / please add it yourself. / It's here on the table.", "いいえ、入っていません。 / さとうがほしければ / ご自分で入れてください。 / このテーブルの上にあります。") +
 t("Hiroaki", "Thank you. / Oh, and could I have some water please?", "ありがとう。 / ああ、それと水をいただけますか。") +
 t("Waiter", "Of course. / Just a moment.", "もちろんです。 / 少しお待ちください。") +
 para("One minute later（1分後）") +
 t("Waiter", "Here you are, / one water.", "お待たせしました、 / お水です。") +
 t("Hiroaki", "[[4:( 4 )! / Is this water?]]", "（ 4 ）！ / これは水ですか。") +
 t("Waiter", "[[4:It's sparkling water.]]", "炭酸水です。") +
 t("Hiroaki", "Okay, thank you. / Now, I only have a minute left / to drink them.", "わかりました、ありがとう。 / もう1分しか残っていない / これを飲むのに。"))

q1 = qcard(1, "( 1 )", "", "「注文がまだ来ない」と言われて",
 askline("直前：客「10分前に注文したのに、<b>まだ来ていない</b>」。直後：店員「確かめてまいります」。") +
 bub("待たせている客に、店員がまず言う言葉 → <b>I'm sorry.</b>（申しわけありません）") +
 ans("キ　I'm sorry"))

q2 = qcard(2, "( 2 )", "", "「海外から来ましたか」と聞かれて",
 askline("直前：店員「海外からいらっしゃいましたか」（Yes か No で答える質問）。直後：<b>But</b>（でも）それが何の関係が？") +
 bub("まず質問に答える → <b>Yes.</b>（はい）。イ I think so（そう思います）は、自分がどこから来たかを答えるのに合わない。") +
 ans("エ　Yes"))

q3 = qcard(3, "( 3 )", "", "オーストラリアのアイスコーヒーの説明を聞いて",
 askline("直前：店員が、オーストラリアのアイスコーヒーの<b>作り方を説明</b>した。直後：さとうは？と次の質問。") +
 bub("説明を聞いて「<b>なるほど</b>（わかりました）」→ <b>I see.</b>　この see は「わかる」。オ I can't see は「見えません」。") +
 ans("ア　I see"))

q4 = qcard(4, "( 4 )", "", "水を見て",
 askline("直後：「<b>これは水ですか</b>」→ 出てきた水がふつうの水に見えず、おどろいている。あとに「！」がある。") +
 bub("おどろいて相手を止める → <b>Wait!</b>（待って！）") +
 ans("カ　Wait"))

D5 = {"n": 5, "title": "対話文（適する表現をえらぶ）", "pt": "", "head": HEAD + prob("次の対話を読み、文中（ 1 ）〜（ 4 ）にあてはまる最も適切なものを選択肢ア〜クの中から1つ選びなさい。同じものを重複して使うことはできません。") + SEL + P, "qs": [q1, q2, q3, q4]}
