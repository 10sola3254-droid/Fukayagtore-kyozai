# -*- coding: utf-8 -*-
from tk import *

PM = [("第1段落", "趣味は映画。先週、バスケの<b>マイケル・カーター</b>の映画を見た。優勝3回・<b>金メダル</b> → ある日、試合中に<b>足を骨折</b> → 選手をやめる → でもバスケの仕事はあきらめず<b>コーチ</b>に。ふつうの人には乗りこえるのが<b>難しい</b>状況"),
      ("第2段落", "もとの本もある。質問：物語を楽しむなら、<b>本を読む</b>のと<b>映画を見る</b>のと、どちらが好き？")]

HEAD = daimon(5, "ALT の Jones 先生のスピーチ（本と映画）", "12点",
    "Jones 先生が、バスケットボール選手<b>マイケル・カーター</b>の映画の話をする。けがで選手をやめたが、<b>コーチ</b>になってチームを強くした。最後に「本と映画、どっちが好き？」と質問する。",
    [("問1", "（　）に入る1語を本文からぬき出す", "3点", 3), ("問2", "本文と合う文を選ぶ（日本語）", "3点", 3), ("問3", "本と映画どちらが好きか3文以上", "6点", 2)],
    extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "")))

q1 = (qhead("大問5 問1", "（　）に入る1語を本文からぬき出す", "3点") +
 mondai("<span class='en'>Though he was in a（　）situation, Michael Carter did not give up his work related to basketball.</span>") +
 yaru("「（　）な<b>状況</b>にあったけれど、あきらめなかった」の（　）を、本文の situation の文からさがす。") +
 dougu("同じ言葉をさがす", dt(["問題の文", "本文"], [["did not give up his work", "never gave up his work"], ["a（　）situation", "this <b>situation</b>"]])) +
 first("本文で <b>situation</b> をさがす。", "（　）は situation をくわしく言う言葉。") +
 step(1, "第1段落の最後", pmap(PM, 0) +
  wg("I thought|that it would be|!difficult|for an ordinary person|to overcome|^this situation,", "私は思った|～だろうと|難しい|ふつうの人には|乗りこえるのは|この状況を",
     "ふつうの人がこの状況を乗りこえるのは難しいだろうと思った。", spk="Mr. Jones") +
  "<p>乗りこえるのが<b>難しい</b>状況 → <b>difficult</b>。</p>") +
 kotae("difficult", ["Though he was in a（ <span class='r'>difficult</span> ）situation, …"]) +
 machi(["disappointed と書く。→ がっかりしたのは<b>人の気持ち</b>。状況には合わない。"]))

q2 = (qhead("大問5 問2", "本文と合う文を選ぶ（できごとの順番）", "3点") +
 mondai("本文の内容と合うものを選びなさい。<br>ア けがから復帰した後、選手として優勝した。　イ けがをした後、選手としてオリンピックに出場した。<br>"
        "ウ けがをする前に、選手としてオリンピックで金メダルを獲得した。　エ けがをしたが、選手としての競技生活を引退しなかった。") +
 yaru("できごとを<b>順番</b>にならべて、けがの<b>前</b>か<b>後</b>かを確かめる。") +
 dougu("順番の言葉", dt(["英語", "意味"], [["until one day everything changed", "ある日すべてが変わる<b>まで</b>は"], ["A few years later", "数年<b>後</b>"]])) +
 first("できごとを時間の順にならべる。", "選択肢はどれも「けがの前／後」で迷わせる。") +
 step(1, "順番にならべる", dt(["順番", "できごと"], [["けがの前", "選手権で3回優勝・オリンピックで<b>金メダル</b>"], ["けが", "試合中に<b>足を骨折</b>"], ["けがの後", "選手は続けられない → 数年後に<b>コーチ</b>"]]) +
  wg("He also joined the Olympics|!and got a gold medal.|His life seemed to be going well,|*until one day|everything changed.", "オリンピックにも出た|金メダルをとった|人生はうまくいっているようだった|ある日まで|すべてが変わった",
     "オリンピックで金メダル。ある日すべてが変わるまで、うまくいっていた。")) +
 step(2, "選択肢を消す", ox([("ア", "けがの後に優勝", "×", "時", "優勝はけがの前"), ("イ", "けがの後にオリンピック", "×", "時", "オリンピックはけがの前"),
                           ("ウ", "けがの前に金メダル", "○", "○", "上の文"), ("エ", "選手を引退しなかった", "×", "逆", "could not continue playing")])) +
 kotae("ウ") +
 machi(["エにする。→ あきらめなかったのは<b>コーチの仕事</b>。選手はやめた。"]))

q3 = (qhead("大問5 問3", "本と映画、どちらが好きか3文以上で書く", "6点") +
 mondai("あなたは本と映画のどちらで物語を楽しむのが好きかについてスピーチをします。〔条件〕① 1文目は <b>I like</b> に続けて、どちらが好きか書く。② 2文目以降は、理由が伝わるように<b>2文以上</b>で書く。") +
 yaru("① どちらが好き　② 理由　③ 理由をくわしく　の3文を、<b>型</b>に入れて書く。") +
 dougu("3文の型", dt(["文", "型", "例（本）"], [["1文目", "I like ～ing better.", "I like reading books better."],
                                          ["2文目", "I can ～.（理由）", "I can imagine the scenes freely."],
                                          ["3文目", "Also, ～. / For example, ～.", "Also, I can read a book anywhere."]]) +
  dt(["例（映画）", "意味"], [["I like watching movies better.", "映画を見るほうが好き。"], ["Movies have beautiful pictures and music.", "映画には美しい映像と音楽がある。"],
                         ["So, I can understand the story easily.", "だから物語がかんたんにわかる。"]])) +
 first("本文の質問の言葉 <b>reading the book / watching the movie</b> を使う。", "1文目がそのまま正しい英語になる。") +
 step(1, "1文目", boxes([("I like", "", "fix"), ("reading", "読むこと", "a"), ("books", "本を", "a"), ("better.", "より好き", "a")])) +
 step(2, "2・3文目（理由）", boxes([("I", "私は", "a"), ("can", "できる", "a"), ("imagine", "想像する", "a"), ("the", "", "a"), ("scenes", "場面を", "a"), ("freely.", "自由に", "a")]) +
  boxes([("Also,", "それに", "a"), ("I", "", "a"), ("can", "できる", "a"), ("read", "読む", "a"), ("a", "", "a"), ("book", "本を", "a"), ("anywhere.", "どこでも", "a")])) +
 kotae("（例）I like reading books better. I can imagine the scenes freely. Also, I can read a book anywhere.",
       ["I like <span class='r'>reading books better.</span>", "<span class='r'>I can imagine the scenes freely.</span>", "<span class='r'>Also, I can read a book anywhere.</span>"]) +
 machi(["I like read books. と書く。→ like のあとは reading。", "理由が1文だけ。→ 2文目以降は2文以上。"]))

CARDS = [HEAD, q1, q2, q3]
