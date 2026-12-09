# -*- coding: utf-8 -*-
from tk import *

PM = [("本文1", "Kento・Mandy・Jiro が発表のテーマを決める → ピクトグラム。Mandy「なぜ日本人は簡素なピクトグラムを作ったの？」→ Kento「きみの質問に答えるために調べる」"),
      ("本文2", "1964年東京オリンピック：世界中の訪問者と伝え合う必要 → でも外国語はむずかしい → 別の方法（並べかえ）＝ピクトグラム"),
      ("本文3", "1964年より前もあったが、国ごとにちがった。羽田の掲示は日本語でわかりにくかった。勝見さんがだれでもわかるものを作った"),
      ("本文4", "今もいろいろ使われる：非常口（this pictogram）、ウェブの虫眼鏡アイコン【A】")]

HEAD = daimon(4, "Kento・Mandy・Jiro の会話（ピクトグラム）", "25点",
    "3人が<b>ピクトグラム</b>（トイレや非常口の絵の記号）について発表の準備をする。1964年の東京オリンピックで、ことばがちがう人にも伝わるように作られた。"
    "<br><b>問題には「本文2」「本文3」と場所が書いてある。</b>その本文だけ読めばよい。",
    [("問1", "your question の中身を日本語で書く", "4点", 3), ("問2", "語句の並べかえ（had to）", "4点", 2), ("問3", "本文2と合う文を選ぶ", "4点", 3),
     ("問4", "本文3と合う文を選ぶ", "3点", 2), ("問5", "this pictogram の絵を選ぶ", "3点", 3), ("問6", "空らん A に入る返事を選ぶ", "3点", 3),
     ("問7", "会話の（　）に3語以上", "4点", 2)],
    extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "")))

q1 = (qhead("大問4 問1", "your question の中身を日本語で書く", "4点") +
 mondai("下線部 <span class='en'>your question</span> のさす質問の具体的な内容を、日本語で書きなさい。") +
 yaru("Kento が「<b>きみの質問</b>に答えるために」と言った、その質問を<b>すぐ前</b>から見つけて日本語にする。") +
 dougu("your（きみの）＝ 話している相手",
  "<p>Kento が Mandy に話している → your question ＝ <b>Mandy の質問</b>。すぐ前の <b>Why ～?</b>（なぜ）の文。</p>") +
 first("下線部の<b>1つ前の Mandy のせりふ</b>を読む。", "質問は ? で終わる文。") +
 step(1, "すぐ前の Mandy の質問", pmap(PM, 0) +
  wg("*Why|did|Japanese people|make|!simple|pictograms?", "なぜ|（過去の疑問）|日本の人々は|作った|簡素な|ピクトグラム", "なぜ日本の人々は簡素なピクトグラムを作ったの？", spk="Mandy") +
  wg("I'm going to|look for some books and websites|*to answer|!your question.", "～するつもり|本やウェブサイトをさがす|答えるために|きみの質問", "きみの質問に答えるために、本やウェブサイトをさがしてみるよ。", spk="Kento")) +
 kotae("なぜ日本の人々は簡素なピクトグラムを作ったのか（という質問）。") +
 machi(["「ピクトグラムとは何か」と書く。→ それはもっと前の質問。すぐ前の Why の文。", "「簡素な」をぬかす。→ simple まで書く。"]))

q2 = (qhead("大問4 問2", "語句を並べかえる（had to）", "4点") +
 mondai("〔 to / had / way / another / think of 〕内のすべての語句を、正しい順序に並べかえて書きなさい。<br><span class='en'>So, Tokyo〔　　　　　　〕to communicate with everyone.</span>") +
 yaru("「だから東京は、みんなと伝え合うための<b>別の方法を考え出さなければならなかった</b>」の文にする。") +
 dougu("had to ～（～しなければならなかった）",
  tiles([("had to", "～しなければならなかった", 4, "①"), ("think of", "考え出す", 2, "②"), ("another way", "別の方法を", 1, "③"), ("to communicate …", "伝え合うための", 0)])) +
 first("主語 Tokyo のすぐあとに had to を置く。", "Tokyo のあとに来られる動詞は had。had to でセット。") +
 step(1, "had to → think of", "<p>to のあとは動詞の元の形 → think of（～を考え出す）。</p>") +
 step(2, "think of → another way",
  wg("So,|Tokyo|!had to|!think of|!another way|to communicate with everyone.", "だから|東京は|～しなければならなかった|考え出す|別の方法を|みんなと伝え合うための", "だから東京は、みんなと伝え合うための別の方法を考え出さなければならなかった。")) +
 kotae("had to think of another way", ["So, Tokyo（ <span class='r'>had to think of another way</span> ）to communicate with everyone."]) +
 machi(["had another way to think of と書く。→「考えるための方法を持っていた」になり意味が合わない。"]))

q3 = (qhead("大問4 問3", "本文2と合う文を選ぶ", "4点") +
 mondai("本文2の内容と合うように、<span class='en'>Pictograms were used in the 1964 Tokyo Olympics because</span> に続くものを選びなさい。<br><span class='small'>"
        "ア 日本人にとって外国語を話すのはかんたんだった。　イ 東京は外国に日本の文化を学んでほしかった。<br>ウ スポーツに興味のあるデザイナーがたくさんいた。　エ 日本の人々は外国からの多くの訪問者と伝え合う必要があった。</span>", "選択肢は英語で書いてあります。上は日本語にしたものです。") +
 yaru("1964年の東京オリンピックでピクトグラムが使われた<b>理由</b>を本文2でさがす。") +
 dougu("言いかえ", dt(["本文", "選択肢エ"], [["visitors from <b>all over the world</b>（世界中から）", "visitors from <b>other countries</b>（外国から）"]])) +
 first("本文2で <b>1964</b> をさがす。", "数字は見つけやすい目じるし。") +
 step(1, "本文2", pmap(PM, 1) +
  wg("In the 1964 Tokyo Olympics,|Japanese people|!needed to communicate|^with visitors|^from all over the world,|but|it was ~difficult|to support visitors in their languages.", "1964年の東京オリンピックで|日本の人々は|伝え合う必要があった|訪問者と|世界中からの|でも|むずかしかった|訪問者をその人の言葉で支えるのは", "1964年の東京オリンピックで、日本の人々は世界中の訪問者と伝え合う必要があったが、その人の言葉で支えるのはむずかしかった。")) +
 step(2, "選択肢を消す",
  ox([("ア", "外国語がかんたん", "×", "逆", "difficult（むずかしい）"), ("イ", "日本の文化を学んでほしい", "×", "ない", "書いていない"),
      ("ウ", "スポーツ好きのデザイナー", "×", "ない", "書いていない"), ("エ", "訪問者と伝え合う必要", "○", "○", "上の文")])) +
 kotae("エ") +
 machi(["アにする。→ 本文は difficult。easy とは逆。"]))

q4 = (qhead("大問4 問4", "本文3と合う文を選ぶ", "3点") +
 mondai("本文3の内容と合うものを選びなさい。<br><span class='small'>ア 1964年より前、外国からの多くの訪問者は羽田空港の掲示を理解した。　イ 1964年より前、公共の場所のピクトグラムは国ごとにちがうものが作られていた。<br>"
        "ウ 勝見さんのピクトグラムは日本語をもとにデザインされた。　エ 多くの国は、簡素なピクトグラムより自分の国のピクトグラムが好きだ。</span>", "選択肢は英語で書いてあります。上は日本語にしたものです。") +
 yaru("ア〜エを1つずつ本文3とくらべて、×を消していく。") +
 dougu("「国ごとに持っていた」＝「国ごとに作られた」",
  dt(["本文", "選択肢イ"], [["each country <b>had</b> different pictograms<br>国ごとにちがうピクトグラムを<b>持っていた</b>", "different pictograms <b>were made</b> in each country<br>国ごとにちがうピクトグラムが<b>作られた</b>"]])) +
 first("本文3で <b>before 1964</b> をさがす。", "ア・イの before 1964 と同じ言葉。") +
 step(1, "本文3", pmap(PM, 2) +
  wg("There were pictograms|in public places|^before 1964.|*But|!each country|!had different pictograms.", "ピクトグラムはあった|公共の場所に|1964年より前に|でも|国ごとに|ちがうピクトグラムを持っていた", "1964年より前にも公共の場所のピクトグラムはあった。でも、国ごとにちがっていた。")) +
 step(2, "選択肢を消す",
  ox([("ア", "訪問者は掲示を理解した", "×", "逆", "日本語の掲示で<b>わかりにくかった</b>"), ("イ", "国ごとにちがうものが作られた", "○", "○", "上の文"),
      ("ウ", "日本語をもとにした", "×", "ない", "だれでもわかるように作った"), ("エ", "自分の国のほうが好き", "×", "ない", "書いていない")])) +
 kotae("イ") +
 machi(["アにする。→ understood（理解した）は本文と逆。"]))

q5 = (qhead("大問4 問5", "this pictogram の絵を選ぶ", "3点") +
 mondai("下線部 this pictogram のさすものとして最も適切なものを、ア～エの中から一つ選びなさい。" + pic("y24g-picto.png", "100mm")) +
 yaru("Kento が見せたピクトグラムは<b>どの絵</b>か。<b>すぐあとの説明</b>を読む。") +
 dougu("絵を英語で言ってみる",
  dt(["絵", "何？", "英語"], [["ア", "非常口（走って出る人）", "a door to leave the building"], ["イ", "レストラン", "restaurant"], ["ウ", "虫眼鏡（検索）", "search"], ["エ", "カンガルー注意", "kangaroo"]])) +
 first("下線部の<b>すぐあとの Mandy のせりふ</b>を読む。", "this（これ）の説明は、すぐあとにある。") +
 step(1, "Mandy の説明", pmap(PM, 3) +
  wg("It shows|!a door|that is used|!to leave the building|*when there is a fire or an earthquake.", "それは示している|ドアを|使われる|建物から出るのに|火事や地震のときに", "火事や地震のとき、建物から出るのに使うドアを示している。", spk="Mandy")) +
 kotae("ア", note="非常口", img=("y24g-pictoa.png", "62mm")) +
 machi(["ウ（虫眼鏡）にする。→ それは<b>このあと</b>に出てくる別の例。"]))

q6 = (qhead("大問4 問6", "空らん A に入る返事を選ぶ", "3点") +
 mondai("空欄 A にあてはまる最も適切なものを選びなさい。<br><span class='choices'><span>ア Have you?</span><span>イ Who is it?</span><span>ウ No, thank you.</span><span>エ Of course.</span></span>") +
 yaru("「虫眼鏡のアイコンを<b>見たことある？</b>」への Jiro の返事を選ぶ。") +
 dougu("返事の意味",
  dt(["選択肢", "意味", "使うとき"], [["Have you?", "そうなの？", "相手の話にあいづち"], ["Who is it?", "だれ？", "人をたずねる"], ["No, thank you.", "けっこうです", "すすめられて断る"], ["<span class='r'>Of course.</span>", "<span class='r'>もちろん</span>", "「はい」を強く"]])) +
 first("【A】の<b>うしろの文</b>を読む。", "Jiro がアイコンを知っているかどうかがわかる。") +
 step(1, "【A】の前とうしろ", pmap(PM, 3) +
  wg("*Have you seen|a magnifying glass icon?", "見たことある？|虫眼鏡のアイコン", "虫眼鏡のアイコンを見たことある？", spk="Kento") +
  wg("!【 A 】|It means|^\"search.\"", "？|それは意味する|「検索」", "【A】「検索」という意味だよね。", spk="Jiro") +
  "<p>意味まで知っている → 見たことが<b>ある</b> → 「もちろん」→ エ。</p>") +
 kotae("エ　Of course.") +
 machi(["アにする。→ Have you? は相手の話へのあいづち。「見たことある？」への答えにならない。"]))

q7 = (qhead("大問4 問7", "会話の（　）に3語以上の英語を書く", "4点") +
 mondai("後日の Kento と Mandy の会話です。（　）に適切な3語以上の英語を書きなさい。<br>"
        "<span class='en'>Mandy: Thank you. I hope that our（　　　）it.<br>Kento: I'm sure everyone will be interested.</span>") +
 yaru("「<b>クラスのみんなが</b>それ（発表）を<b>楽しんでくれる</b>といいな」を3語で書く。") +
 dougu("our ＋ だれ ＋ will ＋ 動詞",
  tiles([("our", "私たちの", 0), ("classmates", "クラスメートが", 1, "だれが"), ("will", "～だろう", 3), ("enjoy", "楽しむ", 2, "どうする"), ("it.", "それを", 0)]) +
  "<p>Kento の返事 <b>everyone</b>（みんな）から、だれ ＝ classmates（クラスメート）。</p>") +
 first("our のあとに「だれが」を置く。", "our（私たちの）のあとは名詞。") +
 step(1, "マスに入れる",
  boxes([("I hope that our", "", "fix"), ("classmates", "クラスメートが", "a"), ("will", "～だろう", "a"), ("enjoy", "楽しむ", "a"), ("it.", "", "fix")])) +
 kotae("classmates will enjoy", ["I hope that our（ <span class='r'>classmates will enjoy</span> ）it."], note="classmates will like なども正解") +
 machi(["classmate will enjoy と書く。→ クラスのみんな → classmates（s がつく）。", "our will enjoy と書く。→ our のあとには「だれ」がいる。"]))

CARDS = [HEAD, q1, q2, q3, q4, q5, q6, q7]
