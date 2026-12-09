# -*- coding: utf-8 -*-
from tk import *

PM = [("第1段落", "災害（地震など）への備えは大切。【A】"), ("第2段落", "「フェーズフリー」＝ふだんも、緊急のときも使えるようにデザインする考え方"),
      ("第3段落", "店で、雨にぬれないバッグを見つけた。店員「水を貯めて、バケツのように運べる」【B】"),
      ("第4段落", "フェーズフリー商品を使うのは（　）な選択。ほかにも商品はたくさん。使ってみては？【C】")]

HEAD = daimon(3, "Riki の発表（フェーズフリー商品）", "18点",
    "Riki が、ふだんの生活でも、災害のときにも使える「<b>フェーズフリー商品</b>」について発表した。店で見つけた<b>バッグ</b>は、雨のときに中身がぬれず、災害のときは<b>バケツのように水を運べる</b>。",
    [("問1", "1文を入れる場所を選ぶ【A】〜【C】", "3点", 2), ("問2", "4語の並べかえ", "4点", 2), ("問3", "（　）に入る語を選ぶ", "3点", 3),
     ("問4", "英語の質問に英語で答える", "4点", 2), ("問5", "本文と合う文を選ぶ", "4点", 2)],
    extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "") + "<p>問題を読んだら、この地図で<b>どの段落を見ればいいか</b>を決める。読むのはその段落の1〜2文だけ。</p>"))

q1 = (qhead("大問3 問1", "1文を入れる場所を選ぶ", "3点") +
 mondai("本文中の【A】～【C】のいずれかに、<b>I was very surprised to learn about that.</b> という1文を補います。どこに補うのが最も適切ですか。") +
 yaru("「<b>それ（that）</b>を知って、とてもおどろいた」の「それ」が、すぐ前にある場所をさがす。") +
 dougu("that（それ）は「すぐ前の文」をさす",
  wg("I|was very surprised|to learn about|*that.", "私は|とてもおどろいた|～について知って|それ", "それを知って、とてもおどろいた。") +
  "<p>→ すぐ前に「<b>おどろくような、新しく知ったこと</b>」がある場所に入る。</p>") +
 first("【A】【B】【C】の<b>すぐ前の文</b>だけを読む（3か所）。", "that がさすのは直前の内容。ほかを読む必要はない。") +
 step(1, "3か所のすぐ前をくらべる", pmap(PM, 2, "おどろく話") +
  ox([("A", "前：備えることは命を救うかもしれない", "×", "話", "みんなが知っている話。おどろかない"),
      ("B", "前：バッグが水を貯めて、バケツのように運べる", "○", "○", "新しく知った → おどろく"),
      ("C", "前：使ってみてはどうですか？（呼びかけ）", "×", "話", "that がさす「事実」がない")])) +
 step(2, "【B】の前の文を1語ずつ",
  wg("The staff told us|^the bag|can store|and carry|water|*like a bucket", "店員は私たちに言った|そのバッグは|貯められる|そして運べる|水を|バケツのように", "店員は、そのバッグは水を貯めてバケツのように運べると教えてくれた。") +
  "<p>バッグがバケツになる → 「それを知っておどろいた」がぴったり。</p>") +
 kotae("B") +
 machi(["最後（C）にまとめのように入れる。→ that がさす内容が、すぐ前にあるかで決める。"]))

q2 = (qhead("大問3 問2", "4語を並べかえる", "4点") +
 mondai("〔 us / that / told / staff 〕内のすべての語を、本文の流れに合うように、正しい順序に並べかえて書きなさい。<br><span class='en'>The〔　　　　〕the bag can store and carry water like a bucket …</span>") +
 yaru("The のあとに4語を入れて、「<b>店員は私たちに～と言った</b>」の文にする。") +
 dougu("tell ＋ 人 ＋ that ～（人に～と言う）",
  tiles([("told", "言った", 4, "①"), ("us", "私たちに", 2, "②人"), ("that ～", "～ということを", 3, "③")]) +
  "<p>told（言った）のすぐあとに<b>人</b>、そのあとに <b>that ＋ 文</b>。この順番は決まっている。</p>") +
 first("The のあとに入る語を決める → staff（店員）。", "The（その）のあとは「物・人の名前」。4語の中で名前は staff だけ。") +
 step(1, "The staff（その店員は）",
  tiles([("The staff", "その店員は", 1, "だれが")]) + "<p>残りは told・us・that。</p>") +
 step(2, "told → us → that の順にならべる",
  tiles([("The staff", "店員は", 1), ("told", "言った", 4, "①"), ("us", "私たちに", 2, "②"), ("that", "～と", 3, "③"), ("the bag can …", "バッグは～できる", 0)]) +
  wg("The staff|told|us|that|the bag can store|and carry water", "その店員は|言った|私たちに|～と|バッグは貯められる|そして水を運べる", "店員は私たちに、バッグは水を貯めて運べると言った。")) +
 kotae("staff told us that", ["The（ <span class='r'>staff told us that</span> ）the bag can store and carry water like a bucket …"]) +
 machi(["told that us と書く。→ 人（us）が先。told us that の順。", "The us told … と書く。→ The のあとは名前（staff）。"]))

q3 = (qhead("大問3 問3", "（　）に入る語を選ぶ", "3点") +
 mondai("<span class='en'>I think using Phase Free products is a（　）choice.</span> の（　）にあてはまる最も適切なものを選びなさい。"
        "<br><span class='choices'><span>ア poor</span><span>イ smart</span><span>ウ fast</span><span>エ wrong</span></span>") +
 yaru("フェーズフリー商品を使うことは「<b>よい</b>選択」か「<b>わるい</b>選択」かを決めて、合う語を選ぶ。") +
 dougu("プラスの語・マイナスの語",
  dt(["語", "意味", "プラス？マイナス？"], [["poor", "へたな・まずい", "マイナス"], ["<span class='r'>smart</span>", "<span class='r'>かしこい</span>", "<span class='r'>プラス</span>"], ["fast", "速い", "（速さの話）"], ["wrong", "まちがった", "マイナス"]]) +
  "<p>（　）のすぐ<b>次の文</b>に「なぜそう思うか」が書いてある。よい話ならプラスの語。</p>") +
 first("（　）の次の文を読む。", "理由がよい話か、わるい話かがわかれば、選ぶ語が決まる。") +
 step(1, "次の文（理由）を1語ずつ", pmap(PM, 3) +
  wg("They|help us|prepare for disasters|*without|buying|more emergency items.", "それらは|私たちを助ける|災害に備えるのを|～しないで|買う|もっと防災用品を", "防災用品をもっと買わなくても、災害に備えるのを助けてくれる。") +
  "<p>買い足さなくても備えられる → <b>よい話（プラス）</b>。</p>") +
 step(2, "プラスの語を選ぶ",
  ox([("ア", "poor（まずい）", "×", "逆", "マイナス"), ("イ", "smart（かしこい）", "○", "○", "よい話 → プラス"), ("ウ", "fast（速い）", "×", "話", "速さの話ではない"), ("エ", "wrong（まちがった）", "×", "逆", "マイナス")])) +
 kotae("イ　smart") +
 machi(["語の意味が全部わからなくても大丈夫。プラスの語は smart だけ。次の文がよい話かどうかで決める。"]))

q4 = (qhead("大問3 問4", "英語の質問に、英語で答える", "4点") +
 mondai("<span class='en'>Question: What are Phase Free products?<br>Answer: They are daily items that we（　　）in emergencies.</span>") +
 yaru("（　）の<b>前の語（we）</b>と<b>あとの語（in emergencies）</b>を本文でさがし、その間の語を書く。") +
 dougu("答えの文の（　）の前後と同じ言葉を本文でさがす",
  tiles([("we", "私たちが", 1, "前"), ("（　　）", "？", 4), ("in emergencies", "緊急のときに", 1, "あと")]) +
  "<p>本文にも <b>we</b> と <b>in emergencies</b> がある文が1つだけある。その間の語が答え。</p>") +
 first("第2段落（フェーズフリーとは）を見る。", "質問は「フェーズフリー商品とは何？」。説明しているのは第2段落。") +
 step(1, "第2段落の文を1語ずつ", pmap(PM, 1) +
  wg("so that|^we|!can use|~them|not only in daily life,|but also|^in emergencies.", "～するように|私たちが|使える|それらを|ふだんの生活だけでなく|～も|緊急のときに", "ふだんの生活だけでなく、緊急のときにも私たちが使えるように") +
  "<p>we と in emergencies の間 → <span class='r'>can use</span>。them（それら）は答えの文では items が前にあるので入れない。</p>") +
 step(2, "マスに入れる", boxes([("… daily items that we", "", "fix"), ("can", "～できる", "a"), ("use", "使う", "a"), ("in emergencies.", "", "fix")])) +
 kotae("can use", ["They are daily items that we（ <span class='r'>can use</span> ）in emergencies."], note="can also use も正解") +
 machi(["can use them と書く。→ them はいらない。", "use だけ書く。→「使える」なので can を入れる。"]))

q5 = (qhead("大問3 問5", "本文と合う文を選ぶ", "4点") +
 mondai("本文の内容と合うものを、ア～エの中から一つ選びなさい。<br><span class='en'>ア People don't need to prepare for disasters.<br>イ Riki gave a Phase Free product to his friend.<br>"
        "ウ The bag Riki introduced is one of many Phase Free products.<br>エ Many people know Phase Free products well because they are expensive.</span>") +
 yaru("ア〜エを1つずつ本文とくらべて、<b>×を消していく</b>。残ったものが答え。") +
 dougu("選択肢を消す3つのチェック",
  dt(["チェック", "あったら"], [["本文に<b>ない言葉</b>が入っている", "×"], ["本文と<b>逆</b>のことを言っている", "×"], ["<b>人・時</b>がちがう", "×"]])) +
 first("選択肢をまず日本語にする。", "日本語にすると、本文のどこを見ればよいかがわかる。") +
 step(1, "選択肢を日本語にして、チェック",
  ox([("ア", "人々は災害に備える必要はない", "×", "逆", "第1段落：備えは命を救う"), ("イ", "Riki は友達に商品をあげた", "×", "ない", "家族と店で見つけただけ"),
      ("ウ", "Riki がしょうかいしたバッグは、たくさんある商品の1つ", "○", "○", "第4段落"), ("エ", "高いので、多くの人がよく知っている", "×", "ない", "expensive（高い）は本文にない")])) +
 step(2, "ウの根拠を1語ずつ", pmap(PM, 3) +
  wg("There are|^many other|interesting|^Phase Free products|*in addition to|^the bag", "ある|ほかにもたくさんの|おもしろい|フェーズフリー商品|～に加えて|そのバッグ", "そのバッグのほかにも、おもしろいフェーズフリー商品がたくさんある。") +
  "<p>「バッグは、たくさんある商品の<b>1つ</b>」と同じ意味。</p>") +
 kotae("ウ") +
 machi(["エ：expensive（高い）という言葉は本文に出てこない。本文にない言葉がある選択肢は、まず×。"]))

CARDS = [HEAD, q1, q2, q3, q4, q5]
