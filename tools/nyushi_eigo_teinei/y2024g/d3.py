# -*- coding: utf-8 -*-
from tk import *

PM = [("第1段落", "人口が一番少ない国はバチカン市国。2番目はニウエ（2020年に約1,900人）【A】"),
      ("第2段落", "ニウエの場所・サンゴ礁の島。1974年に自治権【B】。人口は1963年に約5,000人 → 1970年に空港ができて人が去った"),
      ("第3段落", "しかし農地と水が（　）。実は産業もあまりない【C】。自然を観光に使えると気づいた"),
      ("第4段落", "Ryo：最近までニウエという国を知らなかった（並べかえ）。今は地図を見るのが好き")]

HEAD = daimon(3, "Ryo の発表（人口が2番目に少ない国ニウエ）", "18点",
    "Ryo が、<b>人口が2番目に少ない国「ニウエ」</b>について発表した。空港ができて人が出ていった → 農地も産業も少ない → <b>自然を観光に使う</b>ことにした。"
    "<br><b>数字（人口・年）がたくさん出る。</b>数字は「何年の何の数字か」をセットで読む。",
    [("問1", "1文を入れる場所を選ぶ【A】〜【C】", "3点", 2), ("問2", "（　）に入る語句を選ぶ", "3点", 2), ("問3", "語句の並べかえ（called）", "4点", 2),
     ("問4", "（　）に英語を書く（何をするのが好き？）", "4点", 3), ("問5", "本文と合う文を選ぶ", "4点", 2)],
    extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "")))

q1 = (qhead("大問3 問1", "1文を入れる場所を選ぶ", "3点") +
 mondai("本文中の【A】～【C】のいずれかに、<span class='en'>So, Niue needed to look for a way to make money, and found it.</span> という1文を補います。どこに補うのが最も適切ですか。") +
 yaru("「<b>だから</b>、お金をかせぐ方法をさがす必要があり、<b>見つけた</b>」が、前とうしろにつながる場所をさがす。") +
 dougu("So（だから）の前は「原因」",
  wg("*So,|Niue|needed to|look for|^a way to make money,|and|found it.", "だから|ニウエは|～する必要があった|さがす|お金をかせぐ方法|そして|それを見つけた", "だから、ニウエはお金をかせぐ方法をさがす必要があり、それを見つけた。") +
  "<p>前には「<b>お金をかせぐものがない</b>」、うしろには「<b>見つけた方法</b>」が来るはず。</p>") +
 first("【A】【B】【C】の<b>前の文</b>を地図で見る。", "お金がない話（農地・産業が少ない）の直後をさがす。") +
 step(1, "【C】の前とうしろ", pmap(PM, 2) +
  wg("Actually,|there was|!not much industry|in Niue.|【 C 】", "実は|あった|産業があまりない|ニウエには|", "実は、ニウエには産業があまりなかった。【C】") +
  wg("The people of Niue|realized|their country has a lot of nature|and it can be used|^for tourist activities.", "ニウエの人々は|気づいた|自然がたくさんある|そしてそれは使える|観光の活動に", "人々は、自然がたくさんあって観光に使えると気づいた。") +
  "<p>産業がない（原因）→ <b>So</b> → 観光（見つけた方法）。ぴったりつながる。</p>") +
 step(2, "ほかの場所を消す",
  ox([("【A】", "人口2番目の国の紹介のあと", "×", "話", "お金の話がまだ出ていない"), ("【B】", "自治権を得たあと", "×", "話", "次は人口の話"), ("【C】", "産業が少ない話のあと", "○", "○", "原因 → So → 方法")])) +
 kotae("C") +
 machi(["So だけ見て決める。→ found it（見つけた）の it が何かも、うしろの文で確かめる。"]))

q2 = (qhead("大問3 問2", "（　）に入る語句を選ぶ", "3点") +
 mondai("<span class='en'>However, there is（　）farmland and water to grow fruits to sell to other countries.</span> の（　）にあてはまるものを選びなさい。<br>"
        "<span class='choices'><span>ア not enough</span><span>イ full of</span><span>ウ a few</span><span>エ a lot of</span></span>") +
 yaru("外国に売る果物を育てる農地と水は、<b>足りるか、足りないか</b>を決める。") +
 dougu("However（しかし）・Actually（実は）",
  dt(["語", "意味"], [["<span class='r'>not enough</span>", "<span class='r'>十分ではない</span>"], ["full of", "～でいっぱい"], ["a few", "少しある（数えられる物）"], ["a lot of", "たくさんの"]]) +
  "<p>However のあとは、前と<b>反対</b>の話。そのあとの Actually（実は）の文も同じ向き。</p>") +
 first("（　）の<b>次の文</b>を読む。", "次の文が「よい話」か「よくない話」かで決まる。") +
 step(1, "次の文", pmap(PM, 2) +
  wg("*Actually,|there was|!not much|^industry|in Niue.", "実は|あった|あまりない|産業|ニウエには", "実は、ニウエには産業があまりなかった。") +
  "<p>「よくない話」が続く → 農地と水も<b>十分ではない</b> → not enough。</p>") +
 step(2, "選択肢を消す",
  ox([("ア", "not enough（十分ではない）", "○", "○", "あとの not much industry と同じ向き"), ("イ", "full of（いっぱい）", "×", "逆", "よい話になる"),
      ("ウ", "a few（少しある）", "×", "ない", "farmland・water（数えられない物）には使えない"), ("エ", "a lot of（たくさん）", "×", "逆", "However とつながらない")])) +
 kotae("ア　not enough") +
 machi(["果物を育てる → たくさんある（エ）と考える。→ However（しかし）と次の文を見る。"]))

q3 = (qhead("大問3 問3", "語句を並べかえる（called）", "4点") +
 mondai("〔 a / was / called / country 〕内のすべての語を、正しい順序に並べかえて書きなさい。<br><span class='en'>I did not know that there〔　　　　〕Niue until recently.</span>") +
 yaru("「最近まで、<b>ニウエと呼ばれる国があること</b>を知らなかった」の文にする。") +
 dougu("there was ～（～があった）と called ～（～と呼ばれる）",
  tiles([("there", "", 0), ("was", "あった", 4, "①"), ("a country", "国が", 1, "②"), ("called", "～と呼ばれる", 2, "③"), ("Niue", "ニウエ", 3)]) +
  "<p>called ～ は、<b>名詞のうしろ</b>から「～と呼ばれる」と説明する。</p>") +
 first("there のすぐあとに was を置く。", "there was ＝「～があった」。") +
 step(1, "was a country", "<p>was のあとに「何が」→ a country（国が）。</p>") +
 step(2, "called Niue",
  wg("there|!was|!a country|!called|^Niue", "|あった|国が|～と呼ばれる|ニウエ", "ニウエと呼ばれる国があった。")) +
 kotae("was a country called", ["I did not know that there（ <span class='r'>was a country called</span> ）Niue until recently."]) +
 machi(["there a country was と書く。→ there のすぐあとは was。", "called a country と書く。→ called は国（a country）のうしろ。"]))

q4 = (qhead("大問3 問4", "英語の質問の答えの（　）をうめる", "4点") +
 mondai("<span class='en'>Question: What does Ryo like to do now, after learning about Niue?<br>Answer: He（　　）at maps.</span>") +
 yaru("質問と同じ言葉 <b>like to</b> ・ <b>after learning about Niue</b> を本文でさがし、He に合わせて書く。") +
 dougu("I → He にすると動詞に s",
  dt(["本文", "答えの文"], [["<b>I like</b> to look at maps", "<b>He likes</b> to look at maps"]])) +
 first("本文の最後の段落で after learning about Niue をさがす。", "質問の言葉がそのまま本文にある。") +
 step(1, "第4段落", pmap(PM, 3) +
  wg("I|!like to look|^at maps|now,|^after learning about Niue.", "私は|見るのが好き|地図を|今|ニウエについて学んだあと", "ニウエについて学んでから、今は地図を見るのが好きです。")) +
 step(2, "マスに入れる", boxes([("He", "", "fix"), ("likes", "好き", "a"), ("to", "", "a"), ("look", "見る", "a"), ("at maps.", "", "fix")])) +
 kotae("likes to look", ["He（ <span class='r'>likes to look</span> ）at maps."]) +
 machi(["like to look と書く。→ 主語が He なので likes（s がつく）。", "at maps まで書く。→ at maps は答えの文にもうある。"]))

q5 = (qhead("大問3 問5", "本文と合う文を選ぶ", "4点") +
 mondai("本文の内容と合うものを選びなさい。<br><span class='small'>ア ニウエは世界で最も人口が少ない国だ。　イ Ryo は、地図でニウエより小さい島をさがすことに興味がある。<br>"
        "ウ ニウエの人々は、観光の活動に使える自然があると気づいた。　エ ニウエは1970年に空港を開き、そのとき人口は約1,900人だった。</span>", "選択肢は英語で書いてあります。上は日本語にしたものです。") +
 yaru("ア〜エを1つずつ本文とくらべて、×を消していく。<b>数字は年とセット</b>で確かめる。") +
 dougu("数字と年をセットで",
  dt(["数字", "何の数字か"], [["約1,900人", "<b>2020年</b>の人口"], ["約5,000人", "1963年の人口"], ["1970年", "空港ができた年（このあと人が去った）"], ["1番", "バチカン市国（ニウエは2番目）"]])) +
 first("ウの tourist activities（観光の活動）を本文でさがす。", "選択肢と同じ言葉がそのまま本文にある。") +
 step(1, "第3段落", pmap(PM, 2) +
  wg("The people of Niue|^realized|that their country has|^a lot of nature|and it can be used|^for tourist activities.", "ニウエの人々は|気づいた|自分たちの国には～がある|たくさんの自然|そしてそれは使える|観光の活動に", "ニウエの人々は、自然がたくさんあって観光に使えると気づいた。")) +
 step(2, "選択肢を消す",
  ox([("ア", "最も人口が少ない国", "×", "一部", "最も少ないのはバチカン。ニウエは<b>2番目</b>"), ("イ", "小さい島をさがしたい", "×", "ない", "書いていない"),
      ("ウ", "観光に使える自然があると気づいた", "○", "○", "上の文"), ("エ", "1970年に人口1,900人", "×", "時", "1,900人は<b>2020年</b>")])) +
 kotae("ウ") +
 machi(["エを選ぶ。→ 1970 も 1,900 も本文にあるが、<b>組み合わせ</b>がちがう。"]))

CARDS = [HEAD, q1, q2, q3, q4, q5]
