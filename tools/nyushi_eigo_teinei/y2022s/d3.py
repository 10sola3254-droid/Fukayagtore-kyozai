# -*- coding: utf-8 -*-
from tk import *

PM = [("第1段落", "小学校では木の鉛筆。<b>なぜ鉛筆が小学生の最初の筆記用具？</b>　中学ではシャープペンシルだけ"),
      ("第2段落", "新聞の記事：鉛筆は1960年代の約13％しか作られない。興味をもってネットで調べた"),
      ("第3段落", "1564年イギリスで黒鉛。手がよごれる【①】→ 最初の鉛筆。約200年で黒鉛がなくなる【②】→ 硫黄をまぜる"),
      ("第4段落", "フランス：ナポレオンが科学者に → 黒鉛＋粘土で最高の芯。【③】アメリカの会社が6本いっしょに作る方法"),
      ("第5段落", "日本：家康が最初に使った（並べかえ）。明治、小池卯八郎が最初の鉛筆 → 1877年博覧会で【A】"),
      ("第6段落", "長所：1本で約50km の線（<b>this</b>）。寒い所でも使える。<b>こわれにくいから小学生の最初の筆記用具</b>。鉛筆がなかったら【B】"),
      ("第7段落", "鉛筆の歴史はおもしろい。<b>知っておどろいた</b>。ほかの筆記用具も知りたい")]

HEAD = daimon(3, "Tsuneo の英文（鉛筆の歴史）", "34点",
    "Tsuneo が新聞の記事で鉛筆に興味をもち、歴史を調べた。イギリスの黒鉛 → フランスの粘土の芯 → アメリカの作り方 → 日本の鉛筆、そして鉛筆の長所。"
    "<br>長い文章だが、<b>問題ごとに読む段落は1つ</b>。下の地図で場所を決めてから読む。",
    [("問1", "なぜ鉛筆が最初の筆記用具？ 英語で答える", "4点", 3), ("問2", "①〜③ に入る文を選ぶ", "各3点", 2), ("問3", "語の並べかえ（has been ～ing）", "3点", 1),
     ("問4", "A・B に語群の語（形をかえる）", "各3点", 2), ("問5", "this の中身を日本語で", "3点", 3), ("問6", "まとめの文に2語ずつ", "各3点", 1)],
    extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "")))

q1 = (qhead("大問3 問1", "なぜ鉛筆が最初の筆記用具？ 英語で答える", "4点") +
 mondai("<span class='en'>Why are pencils the first writing tools used by elementary school students in Japan?</span>", "日本で、なぜ鉛筆が小学生の最初の筆記用具なのですか。") +
 yaru("本文で <b>the first writing tools</b> と <b>because</b> がある文をさがし、because のあとを写す。") +
 dougu("答え方", "<p>Why ～? には <b>Because ＋ だれが ＋ どうする.</b> で答える。</p>") +
 first("第6段落で <b>the first writing tools</b> に線を引く。", "第1段落は「問いかけ」だけ。答えはあとの段落にある。") +
 step(1, "第6段落", pmap(PM, 5) +
  wg("In Japan,|pencils are|^the first writing tools|elementary school students use|*because|!pencils are hard to break.", "日本では|鉛筆は～だ|最初の筆記用具|小学生が使う|なぜなら|鉛筆はこわれにくいから", "日本では、鉛筆はこわれにくいので、小学生が使う最初の筆記用具だ。") +
  boxes([("Because", "", "a"), ("pencils", "鉛筆は", "a"), ("are", "", "a"), ("hard", "～しにくい", "a"), ("to", "", "a"), ("break.", "こわれる", "a")])) +
 kotae("Because pencils are hard to break.", ["Because pencils are hard to break."]) +
 machi(["hard to broke → to のあとは元の形 break。", "第1段落の文を写す。→ そこは問いかけ。答えは第6段落。"]))

q2 = (qhead("大問3 問2", "①〜③ に入る文を選ぶ", "各3点（9点）") +
 mondai("空欄 ①～③ にあてはまる文を選びなさい（同じ記号は使わない）。<br><span class='small'>ア 新しい黒鉛を見つける前、200年間同じ作り方をしていた。　イ そのあと、その人々がついに鉛筆をイギリスに持ってきた。<br>"
        "ウ そして19世紀、アメリカのある鉛筆会社が新しい作り方を見つけた。　エ そして科学者たちは、もうけるためにアメリカの会社に売った。<br>オ だから、彼らは鉛筆を作る別の方法を見つけなければならなかった。　カ だから、彼らは黒鉛を2枚の木の間にはさんだ。</span>", "選択肢は英語で書いてあります。上は日本語にしたものです。") +
 yaru("空欄の<b>前</b>（何がこまった？）と<b>あと</b>（次に何が出る？）の両方につながる文を選ぶ。") +
 dougu("つながりの目じるし", dt(["目じるし", "意味"], [["So,", "だから（前がこまったこと → 対策）"], ["These were the first pencils.", "これが最初の鉛筆（前に「作った」話がいる）"], ["The company", "その会社（前に company が出ている）"]])) +
 first("③ のあとの <b>The company</b> に線を引く。", "The（その）は「前に出てきた」の合図。前の文に company がある選択肢がはいる。") +
 step(1, "① 手がよごれる → 木ではさむ", pmap(PM, 2) +
  wg("if you hold graphite,|!your hands get dirty.|【 ① 】|These were the first pencils.", "黒鉛を持つと|手がよごれる|（カ）|これが最初の鉛筆", "黒鉛を持つと手がよごれる。だから木ではさんだ。これが最初の鉛筆。") + "<p>→ <b>カ</b></p>") +
 step(2, "② よい黒鉛がない → 別の方法", wg("People in England|!couldn't find better graphite.|【 ② 】|After trying many ways to make pencils,", "イギリスの人々は|よりよい黒鉛を見つけられなかった|（オ）|いろいろな作り方をためして", "よい黒鉛がない。だから別の方法を見つけなければならなかった。") + "<p>→ <b>オ</b></p>") +
 step(3, "③ The company の前", pmap(PM, 3) + wg("【 ③ 】|!The company|put six pieces of lead|between two boards,", "（ウ）|その会社は|6本の芯を置いた|2枚の板の間に", "アメリカの会社が新しい方法を見つけた。その会社は6本の芯を板の間に置いた。") + "<p>→ <b>ウ</b></p>") +
 kotae("① カ　② オ　③ ウ") +
 machi(["③ をエにする。→ エも company があるが、「科学者が売った」話は本文にない。"]))

q3 = (qhead("大問3 問3", "語の並べかえ（has been ～ing）", "3点") +
 mondai("〔 he ／ protecting ／ shrine ／ has ／ that ／ been ／ the pencil 〕を並べかえなさい。<br><span class='en'>In Shizuoka Prefecture, a〔　　　　　　〕used since 1617.</span>") +
 yaru("「静岡県では、ある<b>神社が</b>、<b>家康が使った鉛筆を</b> 1617年から<b>ずっと守っている</b>」の文にする。") +
 dougu("2つの形", dt(["形", "意味"], [["has been ～ing", "ずっと～している"], ["the pencil <b>that he used</b>", "彼が使った鉛筆"]]) +
  tiles([("a shrine", "神社が", 0, "①"), ("has been protecting", "ずっと守っている", 1, "②"), ("the pencil", "鉛筆を", 2, "③"), ("that he used", "彼が使った", 4, "④")])) +
 first("a のすぐあとに <b>shrine</b>（神社）を置く。", "a のあとは名詞1つ。the pencil は the がついているので a のあとに来ない。") +
 step(1, "マスに入れる", boxes([("a", "", "fix"), ("shrine", "神社", "a"), ("has", "", "a"), ("been", "", "a"), ("protecting", "守っている", "a"), ("the pencil", "鉛筆を", "a"), ("that", "", "a"), ("he", "彼が", "a"), ("used", "使った", "fix")])) +
 kotae("shrine has been protecting the pencil that he", ["a〔 <span class='r'>shrine has been protecting the pencil that he</span> 〕used since 1617."]) +
 machi(["he has been protecting → 家康が400年守り続けることはできない。守るのは神社。"]))

q4 = (qhead("大問3 問4", "A・B に語群の語を入れ、形をかえる", "各3点（6点）") +
 mondai("空欄 A、B にあてはまるものを語群から選び、正しい形にかえて書きなさい。<br>ask　be　give　go　have　show　turn　write<br>"
        "<span class='en'>A：These pencils made in Japan were【 A 】in an exposition in Ueno, Tokyo in 1877.<br>B：If there【 B 】no pencils, it would be much more difficult for children in Japan to practice writing.</span>") +
 yaru("意味で語を選び、<b>前とうしろの言葉</b>で形を決める。") +
 dougu("形のきまり", dt(["目じるし", "形"], [["were ＋（　）", "受け身 → <b>過去分詞</b>（show → shown）"], ["If there（　）…, it would ～", "「もし～なら」（今ではないこと）→ <b>過去形</b>（be → were）"]])) +
 first("A の前の <b>were</b>、B のうしろの <b>would</b> に丸をつける。", "形を決める手がかりは、まわりの言葉。") +
 step(1, "A：博覧会で見せられた", pmap(PM, 4) + wg("These pencils|were|!【 shown 】|in an exposition", "これらの鉛筆は|～された|見せる|博覧会で", "これらの鉛筆は博覧会で展示された。") + "<p>were ＋ 過去分詞 → show → <b>shown</b></p>") +
 step(2, "B：もし鉛筆がなかったら", pmap(PM, 5) + wg("If there|!【 were 】|no pencils,|it|*would be|much more difficult", "もし|あったら|鉛筆が1本も～ない|それは|～だろう|ずっと難しい", "もし鉛筆がなかったら、ずっと難しいだろう。") + "<p>would がある → 「もし～なら（本当はちがう）」→ <b>were</b></p>") +
 kotae("A shown　B were") +
 machi(["A を showed にする。→ were のあとは shown。", "B を are にする。→ would があるので were。"]))

q5 = (qhead("大問3 問5", "this の中身を日本語で", "3点") +
 mondai("下線部 <span class='en'>I thought <u>this</u> was amazing!</span> の this は何をさしていますか。日本語で書きなさい。") +
 yaru("this（これ）は<b>すぐ前の文</b>の内容。前の文を日本語にする。") +
 dougu("this のきまり", "<p>this・that・it がさすものは、たいてい<b>すぐ前</b>にある。</p>") +
 first("第6段落で this の1つ前の文を読む。", "前の文に「すごい」と思うことが書いてある。") +
 step(1, "this の前の文", pmap(PM, 5) +
  wg("It said|!you can draw a line|!about 50 km long!|I thought|^this|was amazing!", "それによると|線を引くことができる|約50kmの長さの|思った|これは|すごい", "記事によると、約50kmの長さの線が引ける！ これはすごいと思った。") +
  "<p>前の文に「How long you can write with just one pencil?（<b>1本の鉛筆</b>でどのくらい書けるか）」とある。</p>") +
 kotae("1本の鉛筆で、約50kmの長さの線を引くことができること。", ["（たった）1本の鉛筆で、約50kmの長さの線を引くことができること。"]) +
 machi(["「鉛筆が長く書けること」→ 50km まで書く。", "「記事を読んだこと」→ 記事に書いてあった中身。"]))

q6 = (qhead("大問3 問6", "まとめの文の（1）〜（3）に2語ずつ", "各3点（9点）") +
 mondai("本文の内容をまとめた英文の（1）～（3）に、それぞれ<b>2語</b>の英語を書きなさい。<br><span class='en'>Tsuneo used pencils in elementary school, but he stopped（ 1 ）in junior high school. … he learned how people（ 2 ）better and how pencils were introduced to Japan. … Tsuneo was（ 3 ）learn about the interesting history of pencils.</span>") +
 yaru("本文の同じ場所をさがし、まとめの文の<b>形に合わせて言いかえる</b>。") +
 dougu("言いかえの形", dt(["まとめの文", "入る形"], [["stopped（　）", "stop ＋ <b>～ing</b>（～するのをやめる）"], ["how people（　）better", "people ＋ <b>過去形</b> ＋ 何を"], ["was（　）learn", "<b>surprised to</b>（～して驚いた）"]])) +
 first("(1) は第1段落、(2) は第3・4段落、(3) は第7段落。", "まとめの文は本文の順にならんでいる。") +
 step(1, "(1) 鉛筆を使うのをやめた", pmap(PM, 0) +
  wg("after that,|!I only used mechanical pencils.", "そのあと|シャープペンシルしか使わなかった", "中学では、シャープペンシルしか使わなかった。") +
  boxes([("stopped", "", "fix"), ("using", "使うこと", "a"), ("them", "それらを", "a")])) +
 step(2, "(2) よりよい鉛筆を作った", pmap(PM, 3) +
  wg("the scientist was finally able to|!make the best lead.", "科学者はついに～できた|最高の芯を作る", "科学者はついに最高の芯を作れた。") +
  boxes([("how people", "", "fix"), ("made", "作った", "a"), ("pencils", "鉛筆を", "a"), ("better", "", "fix")])) +
 step(3, "(3) 知って驚いた", pmap(PM, 6) +
  wg("It was|!very surprising|to learn about.", "それは～だった|とても驚く|知ることは", "それを知ってとても驚いた。") +
  boxes([("was", "", "fix"), ("surprised", "驚いた", "a"), ("to", "～して", "a"), ("learn", "", "fix")])) +
 kotae("(1) using them　(2) made pencils　(3) surprised to", note="(1) は using pencils も正解") +
 machi(["(1) to use → stop to ～ は「～するために立ち止まる」。using。", "(2) make pencils → 過去のこと。made。", "(3) surprising to → 人が驚く → surprised。"]))

CARDS = [HEAD, q1, q2, q3, q4, q5, q6]
