# -*- coding: utf-8 -*-
from tk import *

PM = [("本文1", "道の駅とは？　Miku がシンボルマーク①を見せて、左側・右側を説明"),
      ("本文2", "Tom「なぜ道の駅は人気なの？」→ Miku「私も②同じ疑問を持った」→ 文化的な体験ができる"),
      ("本文3", "農家の名前・写真つきのラベル → 安全だと感じる →［ A ］→ おじさんの話（並べかえ）"),
      ("本文4", "道の駅の問題（古い・農家が年をとる）→ 解決：協力して売る・ネット販売・大学と協力")]

HEAD = daimon(4, "道の駅についての会話（Miku・Keita・Tom）", "25点",
    "Miku が、家族で行った長野の<b>道の駅</b>について、Keita・Tom と話す。道の駅のシンボルマーク、人気の理由（文化体験）、Miku のおじさん（野菜を売る農家）、道の駅の問題とその解決のしかた。",
    [("問1", "①this symbol はどの絵か", "3点", 3), ("問2", "②the same question の中身を日本語で", "4点", 2), ("問3", "人気の理由（文の続き）を選ぶ", "4点", 2),
     ("問4", "会話の空らん［A］の返事を選ぶ", "3点", 3), ("問5", "5語の並べかえ", "4点", 2), ("問6", "本文4と合う文を選ぶ", "3点", 2), ("問7", "後日の会話に3語以上", "4点", 2)],
    extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "") + "<p>会話文は「だれが言ったか」が大事。問題に出てくる人の名前（Miku・Keita・Tom）の発言をさがす。</p>"))

q1 = (qhead("大問4 問1", "①this symbol（このシンボルマーク）はどの絵か", "3点") +
 mondai("下線部①this symbol のさすものとして最も適切なものを、ア～エの中から一つ選びなさい。" + pic("sym.png", "95mm")) +
 yaru("Miku が説明するマークの中身（<b>左側に何、右側に何</b>）と、全部合う絵を選ぶ。") +
 dougu("on the left side（左側に）・on the right side（右側に）",
  dt(["英語", "意味"], [["on the left side", "左側に"], ["on the right side", "右側に"], ["there are ～", "～がある"]])) +
 first("Keita の「What does it stand for?（何を表しているの？）」の<b>すぐあとの Miku の文</b>を読む。", "マークの説明は、聞かれたすぐあとにある。") +
 step(1, "左側と右側を1語ずつ", pmap(PM, 0) +
  wg("*On the left side,|there are|!two trees|and|!a parking space.", "左側に|～がある|2本の木|と|駐車場", "左側には、2本の木と駐車場がある。", spk="Miku") +
  wg("*On the right side,|there are|!a building|and|!a human figure.", "右側に|～がある|建物|と|人の形", "右側には、建物と人の形がある。", spk="Miku")) +
 step(2, "4つ全部そろう絵",
  ox([("ア", "木・駐車場（左）＋ 建物・i の人（右）", "○", "○", "4つ全部そろう"), ("イ", "i の人だけ", "×", "一部", "木・駐車場・建物がない"),
      ("ウ", "いすにすわった人", "×", "ない", "説明にない"), ("エ", "駐車場（P）だけ", "×", "一部", "木・建物・人がない")])) +
 kotae("ア", img=("syma.png", "55mm")) +
 machi(["「i」の人だけを見てイにする。→ 説明の<b>4つ全部</b>がある絵を選ぶ。"]))

q2 = (qhead("大問4 問2", "②the same question の中身を日本語で書く", "4点") +
 mondai("下線部②the same question のさす質問の具体的な内容を、日本語で書きなさい。") +
 yaru("Miku が「私も<b>同じ疑問</b>を持った」と言った。その疑問を、<b>すぐ前の Tom の文</b>から見つけて日本語にする。") +
 dougu("the same question（同じ質問）＝ すぐ前の「？」の文",
  "<p>the same ＝「同じ」。前の人が言った <b>？（クエスチョンマーク）で終わる文</b>をさがせばよい。</p>") +
 first("②の文のすぐ前を見て、「？」で終わる文をさがす。", "「同じ疑問」は、直前に出た疑問のこと。") +
 step(1, "すぐ前の Tom の文", pmap(PM, 1) +
  wg("But,|*why|are|^they|!popular?", "でも|なぜ|～である|それら（道の駅）は|人気がある", "でも、なぜ道の駅は人気なんだろう？", spk="Tom") +
  "<p>they（それら）は、前に出た <b>roadside stations（道の駅）</b>のこと。</p>") +
 step(2, "日本語で書く",
  dt(["英語", "日本語"], [["why", "なぜ"], ["they（＝roadside stations）", "道の駅は"], ["are popular", "人気があるのか"]])) +
 kotae("なぜ道の駅は人気があるのか（という質問）", ["なぜ<span class='r'>道の駅</span>は<span class='r'>人気がある</span>のか、という質問。"]) +
 machi(["「道の駅は人気がある。」と書く。→「なぜ～のか」まで書く。", "「なぜそれらは人気なのか」と書く。→「それら」は「道の駅」と書く。"]))

q3 = (qhead("大問4 問3", "人気の理由を選ぶ（文の続き）", "4点") +
 mondai("本文2の内容と合うように、<span class='en'>Some roadside stations are popular because</span> に続く最も適切なものを選びなさい。<br>"
        "<span class='en'>ア people can buy expensive vegetables there.<br>イ people who visit can have a cultural experience.<br>ウ Miku's uncle teaches tourists how to grow vegetables there.<br>エ tourists can buy local fruits and vegetables there only during special events.</span>") +
 yaru("「道の駅が人気なのは<b>なぜ</b>か」の答えを、本文2の Miku の文から見つける。") +
 dougu("言いかえ：offer（提供する）→ have（体験できる）",
  "<p>本文と選択肢は、<b>同じ意味を別の言葉</b>で書くことが多い。<b>cultural experience（文化的な体験）</b>のような、めずらしい言葉が同じなら、それが答えの近く。</p>") +
 first("選択肢を日本語にして、本文2で Miku が「なぜ人気？」に答えている文を読む。", "問2で見つけた疑問の、すぐあとに答えがある。") +
 step(1, "Miku の答えを1語ずつ", pmap(PM, 1) +
  wg("some roadside stations|offer|^cultural experiences|to|^people who visit.", "いくつかの道の駅は|提供する|文化的な体験|～に|訪れる人", "訪れる人に文化的な体験を提供する道の駅もある。", spk="Miku")) +
 step(2, "選択肢を消す",
  ox([("ア", "高い野菜が買える", "×", "ない", "expensive は本文にない"), ("イ", "訪れた人が文化的な体験をできる", "○", "○", "cultural experience が同じ"),
      ("ウ", "おじが観光客に育て方を教える", "×", "ない", "おじは野菜を売るだけ"), ("エ", "特別な行事のときだけ買える", "×", "ない", "only（～だけ）は本文にない")])) +
 kotae("イ") +
 machi(["vegetables があるのでア・エにする。→ expensive（高い）・only（～だけ）のような、本文にない言葉があれば×。"]))

q4 = (qhead("大問4 問4", "会話の空らん［ A ］に入る返事", "3点") +
 mondai("空欄［ A ］にあてはまる最も適切なものを選びなさい。<br><span class='choices'><span>ア We should be careful.</span><span>イ They look too old.</span><br><span>ウ I don't like labels.</span><span>エ You're right.</span></span>") +
 yaru("すぐ前の Keita の言葉に、Miku が<b>賛成</b>しているか<b>反対</b>しているかを決める。") +
 dougu("返事の決まった言い方",
  dt(["英語", "意味", "賛成？"], [["You're right.", "その通りね。", "賛成"], ["I agree.", "賛成。", "賛成"], ["I don't think so.", "そうは思わない。", "反対"]]) +
  dt(["選択肢", "意味"], [["ア We should be careful.", "気をつけるべきだ。"], ["イ They look too old.", "古すぎるように見える。"], ["ウ I don't like labels.", "ラベルは好きじゃない。"], ["エ You're right.", "その通りね。"]])) +
 first("［ A ］の<b>前</b>の Keita の文と、<b>あと</b>の Miku の文を読む。", "前がよい話で、あともよい話なら「賛成」。") +
 step(1, "前の Keita の文", pmap(PM, 2) +
  wg("*Thanks to|those labels,|we|can feel|that|the products|are|!safe.", "～のおかげで|それらのラベル|私たちは|感じられる|～ということ|商品は|～である|安全な", "ラベルのおかげで、商品が安全だと感じられる。", spk="Keita") +
  "<p>ラベルを<b>ほめている</b>（よい話）。そのあとの Miku も「お客さんと話すのを楽しんで、ファンもできた」と<b>よい話</b>を続けている。</p>") +
 step(2, "賛成の返事を選ぶ",
  ox([("ア", "気をつけるべきだ", "×", "話", "注意の話ではない"), ("イ", "古すぎるように見える", "×", "話", "古さの話ではない"),
      ("ウ", "ラベルは好きじゃない", "×", "逆", "よい話が続くので反対はおかしい"), ("エ", "その通りね", "○", "○", "賛成 → よい話が続く")])) +
 kotae("エ　You're right.") +
 machi(["labels があるのでウにする。→ 前の人に<b>賛成か反対か</b>で決める。"]))

q5 = (qhead("大問4 問5", "5語を並べかえる", "4点") +
 mondai("〔 of / has / him / made / proud 〕内のすべての語を、正しい順序に並べかえて書きなさい。<br><span class='en'>He also says that the roadside station〔　　　　〕his work.</span>") +
 yaru("「道の駅が、おじさんに<b>自分の仕事をほこりに思わせた</b>」の文にする。") +
 dougu("2つの形を合体させる",
  dt(["形", "意味"], [["make ＋ 人 ＋ ようす", "人を～（の気持ち）にする"], ["be proud of ～", "～をほこりに思う"], ["has ＋ made", "～させた（今までに）"]]) +
  tiles([("has made", "させた", 4, "①"), ("him", "彼を", 2, "②人"), ("proud", "ほこらしく", 3, "③ようす"), ("of", "～を", 1, "④")])) +
 first("has と made をくっつける（has made）。", "has のあとに来られる動詞は made だけ。先に2語決まると、残りは3語。") +
 step(1, "has made → 人 → ようす",
  tiles([("the roadside station", "道の駅は", 0), ("has made", "させた", 4, "①"), ("him", "彼を", 2, "②"), ("proud", "ほこらしく", 3, "③")]) +
  "<p>make ＋ <b>人</b> ＋ <b>ようす</b> → made <b>him proud</b>。</p>") +
 step(2, "残った of → his work の前",
  wg("the roadside station|has made|him|proud|of|his work.", "道の駅は|させた|彼を|ほこらしく|～を|彼の仕事", "道の駅は、彼が自分の仕事をほこりに思うようにさせた。")) +
 kotae("has made him proud of", ["… the roadside station（ <span class='r'>has made him proud of</span> ）his work."]) +
 machi(["has made proud him と書く。→ 人（him）が先、ようす（proud）があと。", "proud his work of と書く。→ proud of ＋ 名前 の順。"]))

q6 = (qhead("大問4 問6", "本文4と合う文を選ぶ", "3点") +
 mondai("本文4の内容と合うものを選びなさい。<br><span class='en'>ア People come to the roadside stations to meet the university students working there.<br>イ Some roadside stations will be closed because they are too old.<br>"
        "ウ Miku explains how roadside stations try to sell more products.<br>エ Local areas cannot develop without roadside stations.</span>") +
 yaru("ア〜エを日本語にして、本文4とくらべて<b>×を消していく</b>。") +
 dougu("選択肢を消す3つのチェック",
  dt(["チェック", "あったら"], [["本文に<b>ない言葉</b>（closed・cannot など）", "×"], ["本文と<b>逆</b>", "×"], ["<b>人・時</b>がちがう", "×"]])) +
 first("選択肢を日本語にする。", "日本語にすると、本文4のどこを見るかがわかる。") +
 step(1, "選択肢を日本語にして、チェック", pmap(PM, 3) +
  ox([("ア", "大学生に会うために人が来る", "×", "ない", "大学生は農場で働く・商品作りを手伝う"), ("イ", "古すぎて閉まる道の駅もある", "×", "ない", "修理（repair）の話。closed はない"),
      ("ウ", "Miku は、もっと売るための工夫を説明している", "○", "○", "下の文"), ("エ", "道の駅がないと地域は発展できない", "×", "ない", "書いていない")])) +
 step(2, "ウの根拠を1語ずつ",
  wg("Some roadside stations|are working together|to|^sell more products.", "いくつかの道の駅は|協力している|～するために|もっと商品を売る", "もっと商品を売るために、協力している道の駅もある。", spk="Miku") +
  "<p>ほかにも「ネットで売る」「イベントを開く」と説明している → ウ。</p>") +
 kotae("ウ") +
 machi(["old（古い）があるのでイにする。→ closed（閉まる）は本文にない。"]))

q7 = (qhead("大問4 問7", "後日の会話の（　）に3語以上を書く", "4点") +
 mondai("次は、後日の Tom と Keita の会話です。自然な会話になるように、（　）に適切な3語以上の英語を書きなさい。<br>"
        "<span class='en'>Tom: … I took part in an event to learn how to make soup with local vegetables. …<br>Keita: Great!（　　　）me how to make the soup?<br>Tom: Sure. How about this Sunday?</span>") +
 yaru("Keita が Tom に、スープの作り方を「<b>教えてくれる？</b>」とたのむ文にする。") +
 dougu("たのむ言い方：Can you ～？（～してくれる？）",
  tiles([("Can you", "～してくれる？", 1, "たのむ"), ("tell", "教える", 4, "動詞"), ("me", "私に", 2, "人"), ("how to make the soup?", "スープの作り方を", 0)]) +
  "<p>相手が <b>Sure.（いいよ）</b> と答えている → たのむ文。「人に～の仕方を教える」は <b>tell ＋ 人 ＋ how to ～</b>。</p>") +
 first("（　）のあとが me（私に）、最後が ?（たずねる文）、返事が Sure. ――この3つを見る。", "「私に～してくれる？」とたのむ文だとわかる。") +
 step(1, "マスに1語ずつ",
  boxes([("Can", "～できる", "a"), ("you", "あなたは", "a"), ("tell", "教える", "a"), ("me how to make the soup?", "", "fix")]) +
  "<p>3語ちょうど。<b>Will you teach</b>・<b>Could you show</b> でも正解。</p>") +
 kotae("Can you tell", ["（ <span class='r'>Can you tell</span> ）me how to make the soup?"], note="Will you teach なども正解") +
 machi(["Can you だけ書く（2語）。→ 動詞（tell）まで入れて3語。", "Please tell と書く。→ 最後が ? なので、たずねる形（Can you ～?）にする。"]))

CARDS = [HEAD, q1, q2, q3, q4, q5, q6, q7]
