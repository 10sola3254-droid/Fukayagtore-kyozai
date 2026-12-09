# -*- coding: utf-8 -*-
from tk import *

PM = [("第1段落", "メイ・ジェミソン（初めて宇宙へ行ったアフリカ系アメリカ人女性）。子どものころ、宇宙へ行くことを夢見た【A】"),
      ("第2段落", "16才で大学へ。当時（　）女性やアフリカ系アメリカ人が大学に行っていた。だから苦労した"),
      ("第3段落", "医師になる → タイの難民キャンプ → ロサンゼルスで医師（並べかえ）→ アフリカ → 1985年アメリカへ。宇宙飛行士になる時だ【B】"),
      ("第4段落", "選ばれて、ほかの6人と1992年に宇宙へ。約8日間実験。みんな夢を追うべき【C】")]

HEAD = daimon(3, "Hitomi の発表（宇宙飛行士メイ・ジェミソン）", "18点",
    "Hitomi が、<b>宇宙飛行士メイ・ジェミソン</b>について発表した。子どものころの夢 → 16才で大学 → 医師 → 宇宙飛行士になって1992年に宇宙へ。"
    "<br><b>人の一生の話は、年の順に書いてある。</b>「いつ・何をしたか」をつかめば解ける。",
    [("問1", "1文を入れる場所を選ぶ【A】〜【C】", "3点", 2), ("問2", "（　）に入る語を選ぶ", "3点", 3), ("問3", "語句の並べかえ", "4点", 2),
     ("問4", "（　）に英語を書く（何を夢見た？）", "4点", 3), ("問5", "本文と合う文を選ぶ", "4点", 2)],
    extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "") + "<p>問題を読んだら、この地図で<b>どの段落を見ればいいか</b>を決める。</p>"))

q1 = (qhead("大問3 問1", "1文を入れる場所を選ぶ", "3点") +
 mondai("本文中の【A】～【C】のいずれかに、<span class='en'>A few years later, she took part in NASA's training program.</span> という1文を補います。どこに補うのが最も適切ですか。") +
 yaru("「<b>数年後</b>、NASA の<b>訓練</b>に参加した」が、話の順番に合う場所をさがす。") +
 dougu("A few years later（数年後）＝ 前のできごとの続き",
  wg("*A few years later,|she|took part in|^NASA's training program.", "数年後|彼女は|～に参加した|NASA の訓練プログラム", "数年後、彼女は NASA の訓練プログラムに参加した。") +
  "<p>この文の<b>前</b>には「宇宙飛行士をめざすきっかけ」、<b>あと</b>には「選ばれて宇宙へ行く」が来るはず。</p>") +
 first("【A】【B】【C】の<b>前の文</b>を地図で見る。", "話は年の順。訓練は「宇宙飛行士になろうと決めた」あと、「宇宙へ行った」前。") +
 step(1, "【B】の前の文", pmap(PM, 2) +
  wg("She thought|it was time|to use her knowledge and experience|*to become an astronaut.", "彼女は思った|時が来た|知識と経験を使う|宇宙飛行士になるために", "知識と経験を使って、宇宙飛行士になる時が来たと思った。") +
  "<p>なると決めた → <b>数年後に訓練</b> → 次の段落で「選ばれて宇宙へ」。ぴったりつながる。</p>") +
 step(2, "ほかの場所を消す",
  ox([("【A】", "子どものころの夢のあと", "×", "時", "まだ大学にも行っていない"), ("【B】", "宇宙飛行士になると決めたあと", "○", "○", "決めた → 訓練 → 選ばれる"), ("【C】", "宇宙飛行のあと", "×", "時", "宇宙へ行ったあとに訓練はおかしい")])) +
 kotae("B") +
 machi(["A の「宇宙を夢見た」だけで決める。→ A few years later の<b>前のできごと</b>がどれかで決める。"]))

q2 = (qhead("大問3 問2", "（　）に入る語を選ぶ", "3点") +
 mondai("<span class='en'>At that time,（　）women or African-American people went to university.</span> の（　）にあてはまる最も適切なものを選びなさい。<br>"
        "<span class='choices'><span>ア much</span><span>イ all</span><span>ウ a little</span><span>エ not many</span></span>") +
 yaru("当時、大学に行く女性やアフリカ系アメリカ人は<b>多かったか、少なかったか</b>を決める。") +
 dougu("So（だから）の前は理由",
  "<p>「Aだ。<b>So</b>（だから）Bだ。」→ A が B の理由。（　）の<b>次の文</b>の So を見る。</p>" +
  dt(["語", "意味", "人（people）に使える？"], [["much", "たくさんの", "×（数えられない物に使う）"], ["all", "すべての", "○"], ["a little", "少しの", "×（数えられない物に使う）"], ["<span class='r'>not many</span>", "<span class='r'>あまり多くない</span>", "○"]])) +
 first("（　）の次の文を読む。", "So のあとが「苦労した」なら、（　）は苦労する理由になる言葉。") +
 step(1, "次の文", pmap(PM, 1) +
  wg("*So,|she|sometimes|!had a hard time|at the university.", "だから|彼女は|ときどき|苦労した|大学で", "だから、彼女は大学でときどき苦労した。") +
  "<p>苦労した理由 → 女性やアフリカ系アメリカ人で大学に行く人は<b>あまり多くなかった</b> → not many。</p>") +
 step(2, "選択肢を消す",
  ox([("ア", "much", "×", "ない", "people には使えない"), ("イ", "all（すべての）", "×", "逆", "全員なら苦労しない"), ("ウ", "a little", "×", "ない", "people には使えない"), ("エ", "not many（あまり多くない）", "○", "○", "苦労した理由になる")])) +
 kotae("エ　not many") +
 machi(["（　）の文だけで考える。→ 次の <b>So, ～</b> がヒント。"]))

q3 = (qhead("大問3 問3", "語句を並べかえる", "4点") +
 mondai("〔 as a doctor / working / started / in 〕内のすべての語句を、正しい順序に並べかえて書きなさい。<br><span class='en'>she〔　　　　〕Los Angeles.</span>") +
 yaru("「彼女は<b>ロサンゼルスで医師として働き始めた</b>」の文にする。") +
 dougu("start ～ing（～し始める）・as ～（～として）",
  tiles([("started", "始めた", 4, "①動詞"), ("working", "働くことを", 2, "②"), ("as a doctor", "医師として", 3, "③"), ("in", "～で", 1, "④場所")])) +
 first("主語 she のすぐあとに動詞 started を置く。", "she のあとに来られる動詞は started（working だけでは文にならない）。") +
 step(1, "started → working",
  "<p>「働き始めた」＝ started <b>working</b>。</p>") +
 step(2, "as a doctor → in Los Angeles",
  wg("she|started|working|as a doctor|in|Los Angeles.", "彼女は|始めた|働くことを|医師として|～で|ロサンゼルス", "彼女はロサンゼルスで医師として働き始めた。")) +
 kotae("started working as a doctor in", ["she（ <span class='r'>started working as a doctor in</span> ）Los Angeles."]) +
 machi(["working started … と書く。→ she のすぐあとは started。", "in を真ん中に入れる。→ in のあとは場所（Los Angeles）。"]))

q4 = (qhead("大問3 問4", "英語の質問の答えの（　）をうめる", "4点") +
 mondai("<span class='en'>Question: What did Jemison dream about when she was a little girl?<br>Answer: She dreamed about（　　）someday.</span>") +
 yaru("質問と同じ言葉 <b>dream(ed) about</b> を本文でさがし、about と someday の<b>間の語</b>を写す。") +
 dougu("答えの文の（　）の前後と同じ言葉を本文でさがす",
  tiles([("dreamed about", "～を夢見た", 1, "前"), ("（　　）", "？", 4), ("someday", "いつか", 1, "あと")])) +
 first("第1段落で dreamed about をさがす。", "質問は「小さいころ」の話。子どものころは第1段落。") +
 step(1, "第1段落", pmap(PM, 0) +
  wg("and|^dreamed about|!going to space|^someday.", "そして|～を夢見た|宇宙へ行くこと|いつか", "そして、いつか宇宙へ行くことを夢見ていた。")) +
 step(2, "マスに入れる", boxes([("She dreamed about", "", "fix"), ("going", "行くこと", "a"), ("to", "～へ", "a"), ("space", "宇宙", "a"), ("someday.", "", "fix")])) +
 kotae("going to space", ["She dreamed about（ <span class='r'>going to space</span> ）someday."]) +
 machi(["go to space と書く。→ about のあとは ing 形（going）。", "someday まで書く。→ someday は答えの文にもうある。"]))

q5 = (qhead("大問3 問5", "本文と合う文を選ぶ", "4点") +
 mondai("本文の内容と合うものを選びなさい。<br><span class='small'>ア ジェミソンはアフリカからアメリカにもどったあとで、医師になると決めた。　イ 1992年9月12日に宇宙へ行った宇宙飛行士は7人だった。<br>"
        "ウ 難民キャンプの人々が、ジェミソンに宇宙飛行士になるよう頼んだ。　エ ジェミソンは小さいころ、本を読むのが好きではなかった。</span>", "選択肢は英語で書いてあります。上は日本語にしたものです。") +
 yaru("ア〜エを1つずつ本文とくらべて、×を消していく。") +
 dougu("数字の問題：other（ほかの）に注意",
  wg("with|!six|*other|astronauts", "～といっしょに|6人の|ほかの|宇宙飛行士", "ほかの6人の宇宙飛行士といっしょに") +
  "<p>six <b>other</b> ＝「彼女<b>以外の</b>6人」→ 彼女を入れると 6＋1＝<b>7人</b>。</p>") +
 first("イの「7人」を本文で確かめる（第4段落）。", "数字の選択肢は、本文で計算すると○か×かがはっきりする。") +
 step(1, "第4段落", pmap(PM, 3) +
  wg("with|six other astronauts,|she|went to space|^on September 12, 1992.", "～といっしょに|ほかの6人の宇宙飛行士|彼女は|宇宙へ行った|1992年9月12日に", "ほかの6人の宇宙飛行士といっしょに、彼女は1992年9月12日に宇宙へ行った。")) +
 step(2, "選択肢を消す",
  ox([("ア", "アフリカから帰ったあとで医師になると決めた", "×", "時", "医師になると決めたのは大学卒業後（アフリカより前）"), ("イ", "宇宙へ行ったのは7人", "○", "○", "6人＋本人"),
      ("ウ", "難民キャンプの人が頼んだ", "×", "ない", "書いていない"), ("エ", "本を読むのが好きではなかった", "×", "逆", "She loved to read books")])) +
 kotae("イ") +
 machi(["six を見て「6人」と思う。→ other（ほかの）がつくと、本人をたして7人。"]))

CARDS = [HEAD, q1, q2, q3, q4, q5]
