# -*- coding: utf-8 -*-
from nt import *
import nt
s = Src(nt.KEY, 5)

HEAD = daimon2(5, "長文（説明文：オードリー・タン）",
    "台湾のコロナ対策は世界でほめられた。その対策を進めたのは、デジタル大臣の<b>オードリー・タン</b>。"
    "<b>Fast（速く）・Fair（公平に）・Fun（楽しく）</b>の3つのFで、マスクを買える店の地図をすぐに作り、だれでも使えるようにし、ジョークで正しい情報を広めた、という説明文。",
    [("問1", "デジタル大臣になった年れい", 2), ("問2", "this information の中身", 3), ("問3", "並べかえ（3番目と5番目）", 1), ("問4", "\"Fair\" の説明", 2),
     ("問5", "（㋒）less と fewer", 2), ("問6", "本文と合う英文", 2), ("問7", "本文の主題", 2)],
    extra=dougu("本文の地図（日本語で）", pm(s) + "<p>3つのF（Fast・Fair・Fun）が段落ごとに1つずつ。問題の F で読む段落を決める。</p>"))

q1 = (qhead("大問5 問1", "デジタル大臣になった年れい", "") + mondai(s.prob(1)) +
 yaru("タンが<b>デジタル大臣</b>になったのは何歳かを選ぶ。") +
 dougu("later（～後）があれば足し算", "<p>Two years later ＝「その2年後」。前の文の年れいに <b>2を足す</b>。</p>") +
 first("Digital Minister を本文でさがし、その前の文の年れいを見る。", "前の文に「33歳で引退」とある。") +
 step(1, "33歳 → 2年後", pm(s, 0) + sen(s.S("But at the age of 33"), "^0", "でも33歳で、仕事から引退した。") +
  sen(s.S("Two years later"), "*0 ^1", "その2年後、台湾のデジタル大臣になった。") +
  "<p>33 ＋ 2 ＝ <span class='r'>35</span>歳。</p>") +
 step(2, "選択肢を消す", oxs(s, 1)) +
 kotae("④　35歳") +
 machi(["③ 33歳にする。→ 33歳は引退した年れい。Two years <b>later</b> で2を足す。"]))

q2 = (qhead("大問5 問2", "this information の中身", "") + mondai(s.prob(2)) +
 yaru("「<b>この情報</b>」の中身を選ぶ。") +
 dougu("this ＋ 名前 ＝ すぐ前の同じ名前", "<p>this information（この情報）は、すぐ前の文に出た <b>information</b> をさがせばよい。</p>") +
 first("下線部のすぐ前の文で information をさがす。", "information about stores with masks がある。") +
 step(1, "すぐ前の文", pm(s, 1) + sen(s.S("Some people used LINE"), "!1", "マスクのある店についての情報を共有するために、LINE を使う人もいた。") +
  sen(s.S("An engineer named Howard Wu"), "*0", "ハワード・ウーというエンジニアがこの情報を集め、地図つきのウェブサイトにのせた。")) +
 step(2, "選択肢を消す", oxs(s, 2)) +
 kotae("④", note="マスクを売っているお店の情報") +
 machi(["③ ウーさんの個人情報 にする。→ ウーさんが<b>集めた</b>情報。すぐ前の information をさがす。"]))

q3 = (qhead("大問5 問3", "並べかえ（3番目と5番目）", "") + mondai(s.prob(3)) +
 yaru("日本文「人々は<b>マスクを買える場所</b>を<b>見つけることができた</b>」に合わせて7つを並べ、3番目と5番目を答える。") +
 dougu("were able to ～ ＝ ～できた ／ 名前 ＋ to ～", tiles([("were able to find", "見つけることができた", 4), ("places", "場所", 1, "名前"), ("to buy masks", "マスクを買える", 2, "説明")]) +
  "<p>to が2つある。able の後ろは <b>to find</b>、places の後ろは <b>to buy</b>。</p>") +
 first("骨組み「人々は見つけることができた」＝ people were able to find を作る。", "able の後ろの to は find とセット。") +
 step(1, "かたまりを作る", tiles([("people", "3 人々は", 1), ("were able", "7・1 できた", 4), ("to find", "6 見つけることが", 4), ("places", "4 場所を", 2), ("to buy masks", "5・2 マスクを買える", 3)])) +
 step(2, "全部並べてから数える",
  boxes([("people", "3", "a"), ("were", "7", "a"), ("able", "1", "a"), ("to find", "6", "a"), ("places", "4", "a"), ("to buy", "5", "a"), ("masks", "2", "a")]) +
  "<p>3番目 ＝ <span class='r'>able（1）</span>、5番目 ＝ <span class='r'>places（4）</span> → 1－4。</p>") +
 kotae("②　1－4", ["… people were able to find places to buy masks."]) +
 machi(["to buy と to find を入れかえる。→ able の後ろは to <b>find</b>（見つけることができた）。"]))

q4 = (qhead("大問5 問4", "\"Fair\" の説明", "") + mondai(s.prob(4)) +
 yaru("Fair（公平に）の段落とくらべて、合うものを選ぶ。") +
 dougu("only had to ～ ＝ ～するだけでよかった", dt(["英語", "意味"], [["only had to show", "見せるだけでよかった（見せる必要はあった）"], ["didn't have to show", "見せる必要がなかった"]])) +
 first("第3段落（Fair）の最初の文を読む。", "Fair の意味が書いてある。") +
 step(1, "Fair の意味", pm(s, 2) + sen(s.S("means / that all people"), "^0 !1", "Fair とは、すべての人がサービスを同じように使えるということだ。") +
  sen(s.S("Tang listened to their needs"), "!0", "タンは人々の声を聞き、サービスをよくした。")) +
 step(2, "選択肢を消す", oxs(s, 4)) +
 kotae("①", note="新しいマスク政策はすべての人のためにつくられた") +
 machi(["②にする。→ 本文は only had to show（<b>見せるだけでよかった</b>）。見せなくてよい（didn't have to）とは逆。"]))

q5 = (qhead("大問5 問5", "（㋒）less と fewer", "") + mondai(s.prob(5)) +
 yaru("「ジョークは速く広まった。だから、まちがった情報は（㋒）しか広まらなかった」の（㋒）を選ぶ。") +
 dougu("「より少ない」は2つ", dt(["語", "使う名前", "例"], [["fewer", "数えられる", "fewer books"], ["<span class='r'>less</span>", "<span class='r'>数えられない</span>", "less information・less water"]]) +
  "<p>information（情報）は<b>数えられない</b> → less。</p>") +
 first("（㋒）の1つ前の文を読む。", "ジョークがまちがった情報より速く広まった → まちがった情報は<b>少なく</b>なった。") +
 step(1, "前の文と（㋒）の文", pm(s, 3) + sen(s.S("The jokes spread faster"), "!0") +
  sen(s.S("( ㋒ ) false information"), "*0 ^1")) +
 step(2, "選択肢を消す", oxs(s, 5)) +
 kotae("②　less", note="より少ない（量）") +
 machi(["① fewer にする。→ fewer は数えられる名前（books など）。information は数えられない → less。"]))

q6 = (qhead("大問5 問6", "本文と合う英文", "") + mondai(s.prob(6)) +
 yaru("①〜④を日本語にして、本文とくらべて<b>×を消していく</b>。") +
 dougu("だれが・何のために、まで確かめる", "<p>②は LINE も masks も本文にあるが、LINE を使ったのは<b>一部の人々</b>で、<b>店の情報</b>を共有するため。タンがマスクを配ったのではない。</p>") +
 first("④の jokes を本文でさがす。", "第4段落（Fun）にある。") +
 step(1, "④の言葉を本文でさがす", pm(s, 3) + sen(s.S("Tang used fun pictures"), "^0 !1", "タンは楽しい絵やジョークを使って、正しい情報を広めた。")) +
 step(2, "全部の選択肢を消す", oxs(s, 6)) +
 kotae("④") +
 machi(["②にする。→ LINE を使ったのは<b>一部の人々</b>。タンが LINE でマスクを配ったとは書いていない。"]))

q7 = (qhead("大問5 問7", "本文の主題", "") + mondai(s.prob(7)) +
 yaru("文章<b>全体</b>で言いたいこと（主題）を選ぶ。") +
 dougu("主題は「最初と最後でくり返す言葉」", "<p>1つの段落だけの話（IT企業・大臣になった話・マスク）は主題にならない。<b>response（対応）</b>が最初と最後に出てくる。</p>") +
 first("最初の文と最後の段落で、同じ言葉をさがす。", "response（対応）が両方に出てくる。") +
 step(1, "最初と最後", pm(s, (0, 4)) + sen(s.S("The Taiwanese government's response"), "!0", "台湾政府のコロナへの対応は、世界中でほめられた。") +
  sen(s.S("Today, / other countries"), "!1", "今、ほかの国々が彼女の対応から学んでいる。")) +
 step(2, "選択肢を消す", oxs(s, 7)) +
 kotae("③", note="タンが世界的流行にどう対応したか") +
 machi(["④ マスクの効果 にする。→ マスクは Fast の例の1つ。全体の主題ではない。"]))

CARDS = [HEAD, q1, q2, q3, q4, q5, q6, q7]
