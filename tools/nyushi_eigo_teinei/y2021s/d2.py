# -*- coding: utf-8 -*-
from tk import *

PM = [("本文①", "Haruka と Phil のビデオ通話。フィルが玄関のドアを開け閉め → <b>フィルの家のドアは内側に開く</b>。父は多くの国に（行ったことがある）"),
      ("本文②", "ベル先生に聞く。<b>家の中でくつをはかない → 玄関にくつ → 外に開けばドアがくつにぶつからない</b>。大掃除：日本は年末、春にする国も"),
      ("本文③", "Haruka のスピーチ。北の国は暖炉 → すす → 春にそうじ。今はほかの暖房 →【A】。習慣は残る。<b>人によって生活のしかたはちがう</b>ことをおぼえておいて"),
      ("本文④", "留学。グラフ：アジアがいちばん、<b>北アメリカ＞ヨーロッパ</b>（並べかえ）。理由を考えてから国を選ぶ")]

HEAD = daimon(2, "玄関のドア・春の大掃除・留学（Haruka・Phil・Mr. Belle）", "28点",
    "学力検査の大問4と同じ話（玄関のドアの向き・春の大掃除・留学のグラフ）。問題がちがう。"
    "<br>本文は①〜④に分かれている。<b>問題に「本文③」などと書いてあれば、そこだけ読む</b>。",
    [("問1", "（　）に3語（行ったことがある）", "3点", 3), ("問2", "理由を日本語で書く", "4点", 3), ("問3", "空欄 A に入る文を選ぶ", "3点", 3),
     ("問4", "英語の質問に英語で答える", "4点", 2), ("問5", "語句の並べかえ（比べる文）", "4点", 1), ("問6", "合う文を2つ選ぶ", "各3点", 2), ("問7", "（　）に3語（how to ～）", "4点", 2)],
    extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "")))

q1 = (qhead("大問2 問1", "（　）に3語（行ったことがある）", "3点") +
 mondai("下線部が「今までに、父は多くの国に行ったことがあります。」という意味になるように、（　）に適切な3語の英語を書きなさい。<br><span class='en'>My father（　　　）many countries before.</span>") +
 yaru("「<b>～に行ったことがある</b>」を3語の英語にする。") +
 dougu("行ったことがある", tiles([("has", "（主語が1人）", 1, "①"), ("been", "行ったことがある", 2, "②"), ("to", "～へ", 4, "③")]) +
  dt(["形", "意味"], [["has <b>been</b> to ～", "～に<b>行ったことがある</b>"], ["has gone to ～", "～に行ってしまった（今いない）"]]) +
  "<p>主語 My father は1人（3人称単数）→ have ではなく <b>has</b>。</p>") +
 first("主語を見る。", "My father（1人）→ has。") +
 step(1, "マスに入れる", boxes([("My father", "", "fix"), ("has", "", "a"), ("been", "行ったことがある", "a"), ("to", "～へ", "a"), ("many countries before.", "", "fix")])) +
 kotae("has been to", ["My father（ <span class='r'>has been to</span> ）many countries before."]) +
 machi(["have been to → 主語は My father（1人）なので has。", "has gone to → 「行ってしまって今いない」の意味になる。", "has visited to → visit のあとに to はいらない。"]))

q2 = (qhead("大問2 問2", "理由を日本語で書く", "4点") +
 mondai("本文②で、Haruka は、外側に開く玄関のドアが日本の家に適しているのはなぜだと述べていますか。日本語で書きなさい。") +
 yaru("「だから外側に開くドアは日本の家に合っている」の <b>So（だから）の前</b>を日本語にする。") +
 dougu("理由の目じるし", dt(["形", "理由はどこ？"], [["A. <b>So,</b> B.（A。だから B）", "So の<b>前</b>"], ["<b>If</b> A, B.", "もし A なら B"]])) +
 first("本文②で <b>good for houses in Japan</b> に線を引く。", "その文の前に理由がある。") +
 step(1, "So の前", pmap(PM, 1) +
  wg("You don't wear shoes|in the house,|*so|you put your shoes|!at the entrance.", "くつをはかない|家の中で|だから|くつを置く|玄関に", "家の中でくつをはかないので、玄関にくつを置く。", spk="Mr. Belle") +
  wg("*If|the front door opens|to the outside,|!the door will not hit|!the shoes.", "もし|玄関のドアが開けば|外側に|ドアはぶつからない|くつに", "外側に開けば、ドアがくつにぶつからない。", spk="Haruka")) +
 kotae("ドアが外側に開けば、玄関に置いたくつにドアがぶつからないから。", ["日本では家の中でくつをはかず玄関にくつを置くので、玄関のドアが外側に開けば、ドアがくつに当たらないから。"]) +
 machi(["くつ箱がないから → それは本文①でポイントではないと言われた話。", "「～から。」で終えない → 理由は「～から。」。"]))

q3 = (qhead("大問2 問3", "空欄 A に入る文を選ぶ", "3点") +
 mondai("<span class='en'>Now, many people in those countries have other heating systems in their houses, so【 A 】in winter.</span><br>"
        "<span class='en'>ア a lot of people visit those countries　イ you can enjoy skiing　ウ they don't need to use fireplaces　エ most of them burn more wood</span>") +
 yaru("<b>so（だから）</b>の前が理由。「ほかの暖房がある → だから冬に【A】」に合うものを選ぶ。") +
 dougu("選択肢の意味", dt(["", "英語", "意味"], [["ア", "a lot of people visit those countries", "たくさんの人がその国を訪れる"], ["イ", "you can enjoy skiing", "スキーを楽しめる"], ["ウ", "they don't need to use fireplaces", "<b>暖炉を使う必要がない</b>"], ["エ", "most of them burn more wood", "もっとまきを燃やす"]])) +
 first("so の<b>前</b>（理由）と、【A】の<b>次の文</b>を読む。", "前とうしろ、両方とつながるものが答え。") +
 step(1, "前とうしろ", pmap(PM, 2) +
  wg("many people|have|!other heating systems|in their houses,|*so|【 A 】|in winter.", "多くの人は|持っている|ほかの暖房装置を|家に|だから|【A】|冬に", "家にほかの暖房装置があるので、冬に【A】。") +
  wg("They don't need to clean their houses|in spring,", "家をそうじする必要はない|春に", "春にそうじする必要はない（すすが出ないから）。") +
  "<p>暖房がある → <b>暖炉はいらない</b> → すすが出ない → 春のそうじはいらない → <b>ウ</b>。</p>") +
 kotae("ウ") +
 machi(["エにする。→ 暖房があるのにまきをもっと燃やすのはおかしい（逆）。"]))

q4 = (qhead("大問2 問4", "英語の質問に英語で答える", "4点") +
 mondai("<span class='en'>What does Haruka want her classmates to remember to understand other cultures?</span>", "ほかの文化を理解するために、ハルカはクラスメートに何をおぼえておいてほしいですか。") +
 yaru("本文③の <b>this is an important thing for you to remember</b>（これはおぼえておくべき大切なこと）の <b>this</b> が指すものを答える。") +
 dougu("this ＝ 前の文", "<p>this（これ）は、すぐ<b>前の文</b>を指すことが多い。</p>" + dt(["質問の形", "答えの形"], [["What does Haruka want them to remember?", "<b>She wants them to remember</b> (that) ～."]])) +
 first("本文で <b>remember</b> に線を引く。", "質問と同じ言葉の文の前に答えがある。") +
 step(1, "this が指す文", pmap(PM, 2) +
  wg("!Different people|!have different ways|!of living.", "人によって|ちがうしかたがある|生活の", "人によって生活のしかたはちがう。") +
  wg("I think|^this|is an important thing|for you to remember", "～と思う|これは|大切なこと|おぼえておくべき", "これはおぼえておくべき大切なことだと思う。")) +
 step(2, "答えの文にする", boxes([("She wants them to remember", "", "fix"), ("that", "～ということ", "a"), ("different", "ちがう", "a"), ("people", "人々", "a"), ("have", "持つ", "a"), ("different", "ちがう", "a"), ("ways of living.", "生活のしかた", "a")])) +
 kotae("She wants them to remember that different people have different ways of living.", ["She wants them to remember that different people have different ways of living."]) +
 machi(["spring cleaning と答える。→ 春の大掃除は例。大切なことは最後の文。", "She want → 3人称単数の s（wants）。"]))

q5 = (qhead("大問2 問5", "語句を並べかえる（グラフに合わせる）", "4点") +
 mondai("グラフに合うように、〔　〕を並べかえなさい。<br><span class='en'>Well,〔 than ／ more ／ Europe ／ from ／ has ／ Japan ／ North America ／ students 〕has.</span>" + pic("y21s-graph.png", "70mm")) +
 yaru("グラフを見て、<b>どちらが多いか</b>を決めてから並べる。") +
 dougu("比べる文の形", tiles([("North America has", "北アメリカは持っている", 1, "①"), ("more students", "より多くの学生を", 2, "②"), ("from Japan", "日本からの", 3, "③"), ("than Europe (has)", "ヨーロッパ（が持つ）より", 4, "④")]) +
  "<p><b>more ＋ 名詞 ＋ than ～</b> ＝ ～より多くの…。最後の has は「ヨーロッパが持っている」の has。</p>") +
 first("グラフで、北アメリカとヨーロッパのどちらが長いかを見る。", "多い方が主語になる。") +
 step(1, "グラフ", "<p>北アメリカ ＞ ヨーロッパ → 主語は <b>North America</b>。</p>") +
 step(2, "マスに入れる", boxes([("Well,", "", "fix"), ("North America", "", "a"), ("has", "", "a"), ("more", "", "a"), ("students", "", "a"), ("from", "", "a"), ("Japan", "", "a"), ("than", "", "a"), ("Europe", "", "a"), ("has.", "", "fix")])) +
 kotae("North America has more students from Japan than Europe", ["Well,〔 <span class='r'>North America has more students from Japan than Europe</span> 〕has."]) +
 machi(["Europe has more … than North America → グラフと逆。", "more from Japan students → from Japan は students のうしろ。"]))

q6 = (qhead("大問2 問6", "会話と発表に合う文を選ぶ（2つ）", "各3点") +
 mondai("<span class='en'>(1) Phil wants Haruka<br>ア to call him more often on her tablet computer on rainy days.　イ to learn that the front door of his house opens to the inside.<br>"
        "ウ to know that he doesn't have a shoe box.　エ to look at his shoes carefully because his father bought them abroad.<br>"
        "(2) Haruka says that<br>ア winter is the best of all the seasons for cleaning.　イ she is interested in studying abroad in the future to learn English.<br>"
        "ウ people stopped doing \"spring cleaning\" after their way of living changed.　エ she will choose a country to study in after she thinks about her reasons to study abroad.</span>") +
 yaru("(1) フィルがドアを開け閉めした理由　(2) ハルカが言ったこと、を本文とくらべる。") +
 dougu("会話のヒント", dt(["英語", "意味"], [["that is not the point", "それがポイントではない（ちがう）"], ["That's right.", "その通り（正しい）"], ["and then ～", "それから～（順番）"]])) +
 first("(1) は「That's right.」、(2) は「and then」をさがす。", "正しい選択肢の根拠になる言葉。") +
 step(1, "(1) ドアの向きに「その通り」", pmap(PM, 0) +
  wg("Your door opens|!to the inside|of the house.", "あなたのドアは開く|内側に|家の", "あなたのドアは家の内側に開くんだね。", spk="Haruka") +
  wg("^That's right.", "その通り", "その通り。", spk="Phil") + "<p>→ <b>イ</b>（くつ箱は「ポイントじゃない」のでウは×）。</p>") +
 step(2, "(2) 理由を考えてから国を選ぶ", pmap(PM, 3) +
  wg("I will study a lot|and think about|!my reasons for studying abroad,|*and then|!I will choose a country.", "たくさん勉強する|そして考える|留学の理由を|それから|国を選ぶ", "留学の理由を考えて、それから国を選ぶ。", spk="Haruka") +
  ox([("ア", "冬がそうじにいちばんいい", "×", "ない", "言っていない"), ("イ", "英語を学ぶために留学に興味", "×", "ない", "理由はこれから考える"),
      ("ウ", "生活が変わって春の大掃除をやめた", "×", "逆", "they still have this custom"), ("エ", "理由を考えてから国を選ぶ", "○", "○", "and then I will choose a country")])) +
 kotae("(1) イ　(2) エ") +
 machi(["(1) ウにする。→ フィルは「それがポイントじゃない」と言った。", "(2) ウにする。→ 今でも習慣がある（やめていない）。"]))

q7 = (qhead("大問2 問7", "会話の（　）に3語（how to ～）", "4点") +
 mondai("後日の Haruka と Mr. Belle の会話です。（　）に適切な3語の英語を書きなさい。<br>"
        "<span class='en'>Haruka: Can you tell me（　　　）more friends from foreign countries?<br>Mr. Belle: I think there are many ways. For example, you can take part in many international events, …</span>") +
 yaru("返事が「<b>方法（ways）</b>はたくさんある」→ 質問は「友達を<b>作る方法</b>を教えて」。") +
 dougu("how to ～（～のしかた・～する方法）", dt(["英語", "意味"], [["how to make friends", "友達を<b>作る方法</b>"], ["what to make", "何を作るか"]]) + "<p>友達を作る ＝ <b>make</b> friends。</p>") +
 first("（　）の<b>あとの返事</b>の <b>ways</b>（方法）に線を引く。", "方法 → how to。") +
 step(1, "マスに入れる", boxes([("Can you tell me", "", "fix"), ("how", "どうやって", "a"), ("to", "", "a"), ("make", "作る", "a"), ("more friends …?", "", "fix")])) +
 kotae("how to make", ["Can you tell me（ <span class='r'>how to make</span> ）more friends from foreign countries?"]) +
 machi(["what to make → 返事は「方法」なので how。", "how to making → to のあとは元の形。", "how can I make → 4語になる。"]))

CARDS = [HEAD, q1, q2, q3, q4, q5, q6, q7]
