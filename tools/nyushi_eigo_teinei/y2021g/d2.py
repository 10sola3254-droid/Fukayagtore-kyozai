# -*- coding: utf-8 -*-
from tk import *

HEAD = daimon(2, "日本語のメモ → ALT への手紙", "12点",
    "明夫くんが、中学校の ALT グリーン先生への手紙を英語で書く。〔日本語のメモ〕と英語の手紙は<b>同じ順に並んでいる</b>ので、空欄と同じ行の日本語を英語にすればよい。",
    [("A〜D", "空欄に英語1語", "各3点", 3)],
    extra=dougu("メモと手紙（同じ行どうしが同じ意味）", dt(["日本語のメモ", "英語の手紙"], [
        ["私は，<b>科学</b>部に入りました。", "I'm in the【 A 】club now."],
        ["部員は15人です。", "There are fifteen members."],
        ["<b>兄</b>も部員です。", "My【 B 】is a member, too."],
        ["<b>7月</b>には，たくさんの<b>星</b>を観察する計画をしています。", "In【 C 】, we are planning to look at many【 D 】."]])))

q1 = (qhead("大問2 A〜D", "メモをもとに、空欄に英語1語", "各3点（12点）") +
 mondai("〔日本語のメモ〕をもとに、空欄 A ～ D にあてはまる適切な1語を、それぞれ英語で書きなさい。（省略した形や数字は使わない）") +
 yaru("空欄と<b>同じ行</b>の日本語を見つけて、その1語を英語にする。") +
 dougu("1語の英語", dt(["空欄", "日本語", "英語"], [["A", "科学", "science"], ["B", "兄", "brother"], ["C", "7月", "<b>J</b>uly（大文字）"], ["D", "星（many のあと）", "star → <b>stars</b>"]]) +
  "<p>many（たくさんの）のあとの名詞は<b>複数形</b>（s をつける）。月の名前は<b>大文字</b>で始める。</p>") +
 first("A の行：「<b>科学</b>部」に線を引く。", "club（部）はもう書いてある。残りは「科学」だけ。") +
 step(1, "A：科学部", wg("I'm in the|!science|^club|now.", "私は～に入っている|科学|部|今", "私は今、科学部に入っている。")) +
 step(2, "B：兄", wg("My|!brother|is a member, too.", "私の|兄|も部員です", "私の兄も部員です。") +
  "<p>兄も弟も brother。My のあとは1人なので s はつけない。</p>") +
 step(3, "C：7月、D：星", wg("In|!July,|we are planning|to look at|^many|!stars.", "～に|7月|計画している|～を見ることを|たくさんの|星", "7月に、たくさんの星を見る計画をしている。") +
  "<p>6月 June、<b>7月 July</b>。many のあとなので star に <b>s</b>。</p>") +
 kotae("A science　B brother　C July　D stars", ["A science　B brother　C July（J は大文字）　D stars（s をつける）"]) +
 machi(["D を star と書く。→ many のあとは stars。", "C を June と書く。→ June は6月。7月は July。", "C を 7 や Jul. と書く。→ 数字・省略形は使わない。", "A を sience と書く。→ s-c-i-e-n-c-e。"]))

CARDS = [HEAD, q1]
