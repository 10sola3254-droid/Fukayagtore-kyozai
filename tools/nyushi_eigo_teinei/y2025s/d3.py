# -*- coding: utf-8 -*-
from tk import *

PM = [("第1段落", "割り箸を調べたきっかけ"),
      ("第2段落", "家や家具の木は人工林で育てる【①】。間伐しないと森が密集しすぎ、草が育たない【②】。草がないと土地が雨で流される"),
      ("第3段落", "間伐材は小さすぎて大きな製品には使われない → 日本の割り箸はこの小さな木材から作る【③】"),
      ("第4段落", "高級な割り箸。作る人は家に持ち帰ってほしい（並べかえ）。外国からの観光客はおみやげに"),
      ("第5段落", "安い輸入木材で自給率が下がった。森で働く若い人をふやす・木を運ぶ道路を作る"),
      ("第6段落", "世界：木を植え始めて森林をふやす努力。森林を守ることも大切【A】"),
      ("第7段落", "失敗した国もある。政府だけでなく会社や個人も行動するべき。私は努力を（支える）ことから【B】")]

HEAD = daimon(3, "Ryuji の英文（割り箸と森林）", "30点",
    "Ryuji が<b>割り箸</b>について調べた。日本の割り箸は、森を育てるために間引いた<b>小さな木材（間伐材）</b>から作る → むだがない。"
    "後半は日本と世界の<b>森林を守る努力</b>。<br><b>長い文章でも、問題ごとに読む段落は1つ。</b>下の地図で場所を決めてから読む。",
    [("問1", "空らん ①〜③ に入る文を選ぶ", "各3点", 2), ("問2", "語句の並べかえ（want you to …）", "4点", 2), ("問3", "A・B に入る語を選んで形をかえる", "各3点", 2),
     ("問4", "英語の質問に英語で答える", "4点", 3), ("問5", "（　）に2語を書く（be used）", "3点", 2), ("問6", "本文と合う文をすべて選ぶ", "4点", 2)],
    extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "")))

q1 = (qhead("大問3 問1", "空らん ①〜③ に入る文を選ぶ", "各3点（9点）") +
 mondai("空欄 ①～③ にあてはまる最も適切な文を、ア～カの中から一つずつ選びなさい。<br><span class='small'>"
        "ア 世界中の森を守るのに使われている。　イ 割り箸を作るのに、木材がむだなく使われている。　ウ 日光がそれ（草）にとどかない。<br>"
        "エ 箸を使って木を育てている。　オ 森で働く人のためによい環境を作る必要がある。　カ 木材製品のための木の育て方。</span>", "選択肢は英語で書いてあります。上は日本語にしたものです。") +
 yaru("空らんの<b>前とうしろの文</b>を読んで、意味がつながる文を選ぶ。") +
 dougu("空らんのすぐ前の言葉がヒント",
  dt(["空らん", "すぐ前の言葉", "入るのは"], [["①", "you need to know（～を知る必要がある）", "知ること（名詞のかたまり）"], ["②", "because（なぜなら）", "<b>理由</b>"], ["③", "We can say that（～と言える）", "<b>まとめ</b>"]])) +
 first("いちばんわかりやすい ②（because ＝ 理由）からやる。", "決まったものを消すと、残りが選びやすくなる。") +
 step(1, "② 草が育たない理由", pmap(PM, 1) +
  wg("the forests|become|!too dense,|and|grass|cannot grow|*because【 ② 】", "森は|～になる|密集しすぎ|そして|草が|育たない|なぜなら【②】", "森が密集しすぎて、【②】ので草が育たない。") +
  "<p>木がぎっしり → <b>日光がとどかない</b> → ウ（it ＝ grass）。</p>") +
 step(2, "① 知る必要があること",
  wg("To explain|how disposable chopsticks are made,|you need to know【 ① 】", "説明するには|割り箸がどう作られるか|【①】を知る必要がある", "割り箸の作り方を説明するには、【①】を知る必要がある。") +
  "<p>このあと「人工林で木を育てる・間伐」の説明が続く → <b>木の育て方</b> → カ。</p>") +
 step(3, "③ まとめ", pmap(PM, 2) +
  wg("Wood from thinning|^is not used|to make large products.|Japanese disposable chopsticks|are made|!from these small pieces.|We can say that【 ③ 】", "間伐材は|使われない|大きな製品を作るのに|日本の割り箸は|作られる|これらの小さな木材から|【③】と言える", "間伐材は大きな製品に使われない。日本の割り箸は、この小さな木材から作られる。【③】と言える。") +
  "<p>使われない木材を使う → <b>むだなく使われている</b> → イ。</p>") +
 kotae("① カ　② ウ　③ イ") +
 machi(["③ でアにする。→ 前の文は「小さな木材から作る」（むだがない）の話。世界の森の話ではない。", "エを選ぶ。→「箸で木を育てる」は逆。木から箸を作る。"]))

q2 = (qhead("大問3 問2", "語句を並べかえる（want 人 to ～）", "4点") +
 mondai("〔 to / and / you / home / take / them / want 〕内のすべての語を、正しい順序に並べかえて書きなさい。<br><span class='en'>The makers〔　　　　　　〕use them there, too.</span>") +
 yaru("「作る人は、<b>あなたに</b>それを家に持ち帰って、そこでも使って<b>ほしい</b>」の文にする。") +
 dougu("want ＋ 人 ＋ to ～（人に～してほしい）",
  tiles([("want", "ほしい", 4, "①"), ("you", "あなたに", 1, "②人"), ("to take", "持って行く", 2, "③"), ("them", "それを", 3), ("home", "家に", 3), ("and", "そして", 0, "④")]) +
  "<p>and のあとの <b>use them there</b>（そこで使う）とつながる。</p>") +
 first("主語 The makers のすぐあとに動詞 want を置く。", "7語のうち、主語のすぐあとに来られる動詞は want。") +
 step(1, "want you to take", "<p>want <b>you</b> to ～ ＝ あなたに～してほしい。to のあとは動詞 take。</p>") +
 step(2, "them home and",
  wg("The makers|!want|!you|!to take|!them|!home|!and|use them there, too.", "作る人は|ほしい|あなたに|持って行く|それを|家に|そして|そこでも使う", "作る人は、あなたにそれを家に持ち帰って、そこでも使ってほしいと思っている。")) +
 kotae("want you to take them home and", ["The makers（ <span class='r'>want you to take them home and</span> ）use them there, too."]) +
 machi(["want to take you と書く。→「あなたを連れて行きたい」になる。人（you）は want のすぐあと。", "take home them と書く。→ them は take のすぐあと。"]))

q3 = (qhead("大問3 問3", "A・B に入る語を選んで形をかえる", "各3点（6点）") +
 mondai("空欄 A、B にあてはまる最も適切なものを選び、必要に応じて正しい形にかえて書きなさい。<br><span class='en'>be　break　cut　go　hold　sit　support　watch</span>") +
 yaru("① 意味で<b>どの語</b>かを決める　② 前後を見て<b>どの形</b>にするかを決める。") +
 dougu("形を決めるルール",
  dt(["こんなとき", "形", "例"], [["主語が「～すること」（ing のかたまり）", "1つとして考える → <b>is</b>", "Protecting forests <b>is</b> important."], ["by・of・for などのあと", "<b>ing</b> の形", "by <b>supporting</b>"]])) +
 first("A の前の <b>protecting forests</b> を見る。", "「森林を守ること<b>は</b>大切<b>だ</b>」→ 大切だ＝ be 動詞。") +
 step(1, "A", pmap(PM, 5) +
  wg("they realize|that|^protecting forests|!【 A 】|also important", "彼らは気づく|～ということに|森林を守ること|【A】|も大切", "森林を守ることも大切だと気づいている。") +
  "<p>主語は protecting（守ること）で<b>1つ</b>。今のこと → <span class='r'>is</span>。forests（複数）につられて are にしない。</p>") +
 step(2, "B", pmap(PM, 6) +
  wg("I would like to|start|*by|!【 B 】|efforts to protect forests.", "～したい|始める|～することで|【B】|森を守る努力", "森を守る努力を【B】ことから始めたい。") +
  "<p>努力を「<b>支える</b>」→ support。by のあとは ing → <span class='r'>supporting</span>。</p>") +
 kotae("A is　B supporting", ["protecting forests（ <span class='r'>is</span> ）also important", "start by（ <span class='r'>supporting</span> ）efforts to protect forests"]) +
 machi(["A を are にする。→ 主語は「守ること」で1つ。", "B を support のまま書く。→ by のあとは ing。"]))

q4 = (qhead("大問3 問4", "英語の質問に英語で答える", "4点") +
 mondai("本文の内容に関する次の質問に、英語で答えなさい。<br><span class='en'>What did some countries and areas do to increase forests after 2021?</span>") +
 yaru("「いくつかの国や地域は、森林を<b>ふやすために何をした</b>か」。質問と同じ言葉を本文でさがす。") +
 dougu("by ～ing（～することで）のあとが「したこと」",
  tiles([("They", "彼らは", 1, "だれが"), ("started", "始めた", 2, "どうした（過去）"), ("to plant", "植えること", 3), ("trees.", "木を", 3)])) +
 first("本文で <b>increase forests</b> をさがす（第6段落）。", "質問と同じ言葉の文に答えがある。") +
 step(1, "第6段落", pmap(PM, 5) +
  wg("^Some countries and areas|began efforts|^to increase forests|*by|!starting to plant trees.", "いくつかの国や地域は|努力を始めた|森林をふやすための|～することで|木を植え始める", "いくつかの国や地域は、木を植え始めることで、森林をふやす努力を始めた。")) +
 step(2, "答えの文にする",
  boxes([("They", "彼らは", "a"), ("started", "始めた", "a"), ("to", "", "a"), ("plant", "植える", "a"), ("trees.", "木", "a")]) +
  "<p>質問が did（過去）なので、答えも<b>過去形</b>（started）。</p>") +
 kotae("They started to plant trees.", ["<span class='r'>They started to plant trees.</span>"], note="They began planting trees. なども正解") +
 machi(["By starting to plant trees. と書く。→「何をした」には「だれが＋どうした」の文で。", "They start … と書く。→ 過去のことなので started。"]))

q5 = (qhead("大問3 問5", "（　）に2語を書く（be used）", "3点") +
 mondai("本文の内容に合うように、（　）にあてはまる適切な英語を2語で書きなさい。<br><span class='en'>Wood from thinning is so small that it cannot（　　　）to make a large product.</span>") +
 yaru("「間伐材は小さすぎて、大きな製品を作るのに<b>使われる</b>ことができない」の「使われる」を2語で。") +
 dougu("cannot のあとは元の形 → be ＋ 過去分詞",
  dt(["本文", "問題の文"], [["is not <b>used</b>（使われない）", "cannot <b>be used</b>（使われることができない）"]])) +
 first("本文で to make large products をさがす（第3段落）。", "問題の to make a large product とほぼ同じ言葉。") +
 step(1, "第3段落", pmap(PM, 2) +
  wg("Wood from thinning|^is not|!used|to make large products|because it is too small.", "間伐材は|～されない|使われ|大きな製品を作るのに|小さすぎるので", "間伐材は小さすぎるので、大きな製品を作るのに使われない。")) +
 step(2, "マスに入れる", boxes([("it cannot", "", "fix"), ("be", "", "a"), ("used", "使われる", "a"), ("to make a large product.", "", "fix")])) +
 kotae("be used", ["it cannot（ <span class='r'>be used</span> ）to make a large product."]) +
 machi(["is used と書く。→ cannot のあとは元の形 be。", "use と書く。→ 木材は「使われる」側。"]))

q6 = (qhead("大問3 問6", "本文と合う文をすべて選ぶ", "4点") +
 mondai("本文の内容と合うものを、ア～カの中から<b>すべて</b>選びなさい。<br><span class='small'>"
        "ア 日本製の割り箸は小さな木材から作られる。　イ 国は、道路を作る若い働き手をふやそうとしている。　ウ Ryuji は、森林の問題を解決するには個人の行動で十分だと思った。<br>"
        "エ 木を育てるよい土地に草は必要ない。　オ 森林を守る国際的な努力は、いつも成功するとはかぎらない。　カ 日本人は、外国製の割り箸を友達へのおみやげに買う。</span>", "選択肢は英語で書いてあります。上は日本語にしたものです。") +
 yaru("ア〜カ<b>6つ全部</b>に ○× をつけて、○を全部書く（いくつあるかは決まっていない）。") +
 dougu("not always ＝「いつも～とはかぎらない」",
  "<p>オの <b>not always successful</b> ＝「いつも成功するとはかぎらない」＝ 失敗することもある。</p>") +
 first("アの small wood pieces、オの not always を本文で確かめる。", "○になる文から先に見つけると、×の理由も見えやすい。") +
 step(1, "ア（第3段落）とオ（第7段落）",
  wg("Japanese disposable chopsticks|are made|!from these small pieces.", "日本の割り箸は|作られる|これらの小さな木材から", "日本の割り箸は、これらの小さな木材から作られる。") +
  wg("However,|^some of them|!failed|to achieve their goals|of protecting forests.", "しかし|そのうちのいくつかは|できなかった|目標を達成する|森林を守るという", "しかし、森林を守る目標を達成できなかった国もあった。")) +
 step(2, "6つに ○×",
  ox([("ア", "割り箸は小さな木材から", "○", "○", "made from these small pieces"), ("イ", "道路を作る若い働き手", "×", "一部", "若い人は「森で働く」人。道路は別の取り組み"),
      ("ウ", "個人の行動で十分", "×", "逆", "政府だけでなく会社や個人も"), ("エ", "よい土地に草は必要ない", "×", "逆", "草がないと土地が雨で流される"),
      ("オ", "いつも成功するとはかぎらない", "○", "○", "some of them failed"), ("カ", "日本人が外国製の割り箸をおみやげに", "×", "人", "おみやげにするのは<b>外国からの観光客</b>")])) +
 kotae("ア、オ") +
 machi(["1つだけ書く。→「すべて」は2つ以上のこともある。", "イにする。→ 本文の2つの取り組み（若い人・道路）を<b>まぜた</b>文。"]))

CARDS = [HEAD, q1, q2, q3, q4, q5, q6]
