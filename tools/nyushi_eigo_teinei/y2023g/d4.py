# -*- coding: utf-8 -*-
from tk import *

PM = [("本文1", "伊藤先生：来月けやき市へ校外学習。9時に公園集合、3時までにもどる。4つの場所の1つはチェックポイント。<b>写真をとる・したことのメモを取る</b>（These）"),
      ("本文2", "Ken：さくら草タワー。歩いて行ける。晴れなら<b>きれいな山</b>が見える。プラネタリウムは約30分。学生は大人の料金から<b>10％引き</b>"),
      ("本文3", "Yui：科学博物館（バスで約10分）。Emma：大学の伝統的な建物。ツアーは<b>チケットが必要</b>、歩くだけなら無料。Ken：動物園（遠い）"),
      ("本文4", "Emma：工芸センターで扇子づくり。Ken「家族へのおくり物になる」→ Emma【B】「母も喜ぶ」")]

TB = ('<table class="dt"><tr><th>年れい</th><th>展望デッキ または プラネタリウム</th><th>セット（両方）</th></tr>'
      '<tr><td>大人（13才以上）</td><td>1,500円</td><td>2,700円</td></tr><tr><td>学生（13〜18才）</td><td><b class="r">A</b></td><td>2,430円</td></tr><tr><td>子ども（13才未満）</td><td>500円</td><td>900円</td></tr></table>')

HEAD = daimon(4, "校外学習の行き先を決める話し合い", "25点",
    "伊藤先生が<b>校外学習</b>（けやき市）の説明をして、Ken・Yui・Emma が班で<b>どこへ行くか</b>を話し合う。タワー・博物館・大学・動物園・工芸センターが出てくる。"
    "<br><b>問題には「本文2」「本文3」と場所が書いてある。</b>その本文だけ読めばよい。",
    [("問1", "These がさすもの（日本語で2つ）", "4点", 3), ("問2", "タワーでできることを選ぶ", "4点", 3), ("問3", "料金表の A を計算", "3点", 2),
     ("問4", "語句の並べかえ（It takes ～）", "4点", 2), ("問5", "本文3と合う文を選ぶ", "3点", 3), ("問6", "【B】のせりふを選ぶ", "3点", 3), ("問7", "会話の（　）に3語以上", "4点", 2)],
    extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "")))

q1 = (qhead("大問4 問1", "These がさすものを日本語で2つ", "4点") +
 mondai("下線部 These は、どのようなことをさしていますか。日本語で二つ書きなさい。") +
 yaru("These（これら）の<b>すぐ前の文</b>から、「忘れないで」と言った<b>2つのこと</b>をさがす。") +
 dougu("These は前の文をさす", dt(["英語", "意味"], [["don't forget to ～", "～するのを忘れないで"], ["A and B", "A と B（2つ）"], ["These", "これら（2つ以上）"]])) +
 first("These の前の文で <b>and</b> をさがす。", "and の前とうしろが2つのこと。") +
 step(1, "本文1の最後", pmap(PM, 0) +
  wg("*don't forget|!to take pictures|and|!take notes about something you did.|^These|will help you", "忘れないで|写真をとること|と|したことについてメモを取ること|これらは|役に立つ",
     "写真をとることと、したことについてメモを取ることを忘れないで。これらは役に立つ。", spk="Mr. Ito")) +
 kotae("・写真をとること　・したことについてメモを取ること", ["① <span class='r'>（校外学習の間に）写真をとること。</span>", "② <span class='r'>自分たちがしたことについてメモを取ること。</span>"]) +
 machi(["「発表すること」と書く。→ 発表は These が役に立つ<b>先</b>のこと。", "「メモを取ること」だけ。→ 何についてのメモか（したこと）まで書く。"]))

q2 = (qhead("大問4 問2", "さくら草タワーでできることを選ぶ", "4点") +
 mondai("<span class='en'>At the Sakuraso Tower, the students will</span> に続くものを選びなさい。<br><span class='small'>ア プラネタリウムのレストランで特別な昼食をとる。　イ 天気がよければ、きれいな山を見る。<br>"
        "ウ 展望デッキに上ると賞品がもらえる。　エ 劇場で90分間、星のショーを見る。</span>", "選択肢は英語で書いてあります。上は日本語にしたものです。") +
 yaru("Ken のタワーの説明（本文2）とくらべて、×を消す。") +
 dougu("言いかえ", dt(["本文", "選択肢"], [["if it's sunny（晴れなら）", "if the weather is nice（天気がよければ）"]])) +
 first("イの mountains を本文2でさがす。", "同じ言葉がある所を読めば、すぐ確かめられる。") +
 step(1, "本文2", pmap(PM, 1) +
  wg("If it's sunny,|we will see|!the beautiful mountains.", "晴れていたら|見える|きれいな山が", "晴れていたら、きれいな山が見える。", spk="Ken") +
  wg("The show is|!about thirty minutes long|and performed|once every ninety minutes.", "ショーは|約30分の長さ|上演される|90分ごとに1回", "ショーは約30分で、90分ごとに1回。")) +
 step(2, "選択肢を消す", ox([("ア", "レストランで昼食", "×", "ない", "言っていない"), ("イ", "天気がよければ山", "○", "○", "If it's sunny"), ("ウ", "賞品", "×", "ない", "出てこない"), ("エ", "90分のショー", "×", "数", "ショーは30分")])) +
 kotae("イ") +
 machi(["エにする。→ 90分は「何分ごとに1回か」。ショーの長さは30分。"]))

q3 = (qhead("大問4 問3", "料金表の A を計算する", "3点") +
 mondai("料金表の空欄 A にあてはまるものを選びなさい。ア 1,350 yen　イ 1,500 yen　ウ 1,650 yen　エ 1,800 yen" + TB) +
 yaru("学生が、展望デッキ<b>または</b>プラネタリウムの<b>1つだけ</b>に入る料金を計算する。") +
 dougu("10％引き", "<p>10％ ＝ 10 分の 1。1,500円の10％は 1,500 ÷ 10 ＝ <b>150円</b>。</p>") +
 first("本文2で <b>discount</b>（割引）をさがす。", "学生の料金の決め方が書いてある。") +
 step(1, "本文2", wg("We are students,|so we can get|!a 10 percent discount|from the adult price.", "ぼくたちは学生|だから〜してもらえる|10％の割引|大人の料金から", "学生なので、大人の料金から10％割引になる。", spk="Ken")) +
 step(2, "計算する", dt(["", "計算"], [["大人の1つだけ", "1,500円"], ["10％", "1,500 ÷ 10 ＝ 150円"], ["学生", "1,500 − 150 ＝ <b class='r'>1,350円</b>"], ["確かめ（セット）", "2,700 − 270 ＝ 2,430円 ○"]])) +
 kotae("ア") +
 machi(["イ（1,500円）にする。→ それは大人の料金。学生は10％引き。"]))

q4 = (qhead("大問4 問4", "語句を並べかえる（It takes ～）", "4点") +
 mondai("〔 about / to / there / takes / get / it / ten minutes 〕を並べかえなさい。<br><span class='en'>It's on campus, and〔　　　　　　〕by bus from Keyaki West Park.</span>") +
 yaru("「そこへ行くのに<b>約10分かかる</b>」の文にする。") +
 dougu("時間がかかる の型", tiles([("It takes", "かかる", 4, "①"), ("about ten minutes", "約10分", 1, "②"), ("to get there", "そこへ着くのに", 2, "③")]) +
  "<p><b>It takes ＋ 時間 ＋ to ＋ 動詞</b> ＝「～するのに（時間が）かかる」</p>") +
 first("it と takes を先にならべる。", "「かかる」の文は必ず It takes から始まる。") +
 step(1, "マスに入れる", boxes([("it", "", "a"), ("takes", "かかる", "a"), ("about", "約", "a"), ("ten minutes", "10分", "a"), ("to", "", "a"), ("get", "着く", "a"), ("there", "そこに", "a")])) +
 kotae("it takes about ten minutes to get there", ["and〔 <span class='r'>it takes about ten minutes to get there</span> 〕by bus …"]) +
 machi(["to get to there と考える。→ there の前に to はいらない。", "ten minutes about と書く。→ about は数の前。"]))

q5 = (qhead("大問4 問5", "本文3と合う文を選ぶ", "3点") +
 mondai("本文3の内容と合うものを選びなさい。<br><span class='small'>ア Yui はけやき動物園に行って1日過ごした。　イ キャンパスを歩くのにチケットを買わなければならない。<br>"
        "ウ Emma は動物園の大きな動物に興味がある。　エ ガイド付きキャンパスツアーに参加するならチケットが必要だ。</span>", "選択肢は英語で書いてあります。上は日本語にしたものです。") +
 yaru("ア〜エを本文3とくらべて、<b>人</b>と<b>中身</b>がちがうものを消す。") +
 dougu("free（無料）", dt(["英語", "意味"], [["free", "<b>無料</b>（ただ）"], ["If you want to join it, yes.", "参加したいなら、必要だよ"]])) +
 first("イとエはチケットの話。本文3で tickets をさがす。", "2つの選択肢を同じ所で一度に確かめられる。") +
 step(1, "本文3", pmap(PM, 2) +
  wg("Do we need to buy tickets for the tour?", "ツアーのチケットを買う必要はある？", "", spk="Yui") +
  wg("!If you want to join it, yes.|Just walking around the campus|is|^free.", "参加したいなら、必要|キャンパスを歩き回るだけなら|～です|無料", "参加するなら必要。歩くだけなら無料。", spk="Emma")) +
 step(2, "選択肢を消す", ox([("ア", "Yui が動物園で1日", "×", "人", "動物園に行ったのは Ken"), ("イ", "歩くのにチケット", "×", "逆", "歩くだけなら free"),
                           ("ウ", "Emma は動物に興味", "×", "人", "Emma は伝統的な建物"), ("エ", "ツアーならチケット", "○", "○", "If you want to join it, yes.")])) +
 kotae("エ") +
 machi(["イにする。→ free（無料）は「自由」ではなく「ただ」。"]))

q6 = (qhead("大問4 問6", "【B】に入るせりふを選ぶ", "3点") +
 mondai("空欄 B にあてはまるものを選びなさい。ア It's not true.　イ I'm coming.　ウ You can't believe it.　エ I think so, too.") +
 yaru("Ken の言葉に、Emma が<b>さんせい</b>しているか<b>反対</b>しているかを決める。") +
 dougu("選択肢の意味", dt(["選択肢", "意味"], [["ア", "それは本当じゃない"], ["イ", "今行きます"], ["ウ", "信じられないでしょう"], ["エ", "私もそう思う"]])) +
 first("空欄の<b>うしろ</b>の文を読む。", "うしろの文が、さんせいか反対かを教えてくれる。") +
 step(1, "本文4", pmap(PM, 3) +
  wg("The fan|can be|a gift for my family.", "扇子は|なれる|家族へのおくり物に", "扇子は家族へのおくり物になる。", spk="Ken") +
  wg("【 B 】|^My mother|will be happy|to have one.", "（ ？ ）|私の母も|喜ぶだろう|1本もらったら", "母も1本もらったら喜ぶと思う。", spk="Emma") +
  "<p>うしろで「母も喜ぶ」→ <b>さんせい</b> → エ。</p>") +
 kotae("エ") +
 machi(["アにする。→ うしろで喜ぶと言っているので反対ではない。"]))

q7 = (qhead("大問4 問7", "会話の（　）に3語以上の英語を書く", "4点") +
 mondai("<span class='en'>Yui: I need more pictures to make our presentation better.<br>Emma: Oh, I remember Ken took a lot during the trip.<br>Yui: Thank you. I will ask（　　　）his pictures to us.</span>") +
 yaru("「Ken に写真を<b>送ってくれるようたのむ</b>」を書く。") +
 dougu("人に～するようたのむ", tiles([("ask", "たのむ", 0), ("Ken", "Ken に", 1, "①"), ("to", "", 2, "②"), ("send", "送る", 4, "③"), ("his pictures to us", "写真を私たちに", 0)]) +
  "<p><b>ask ＋ 人 ＋ to ＋ 動詞</b>（人に～するようたのむ）</p>") +
 first("うしろの <b>his pictures to us</b>（写真を私たちに）に合う動詞を決める。", "send（送る）・show（見せる）・give（あげる）が合う。") +
 step(1, "マスに入れる", boxes([("I will ask", "", "fix"), ("Ken", "Ken に", "a"), ("to", "", "a"), ("send", "送る", "a"), ("his pictures to us.", "", "fix")])) +
 kotae("Ken to send", ["I will ask（ <span class='r'>Ken to send</span> ）his pictures to us."], note="him to show なども正解") +
 machi(["Ken send と書く。→ ask 人 のあとは to。", "Ken to take と書く。→ 写真はもうとってある。"]))

CARDS = [HEAD, q1, q2, q3, q4, q5, q6, q7]
