# -*- coding: utf-8 -*-
from tk import *

PM = [("本文1", "Taiga が宇都宮で LRT（路面電車）に乗った。Lisa「新しい公共交通機関について調べない？」→ Taiga「そうしよう（do it）」"),
      ("本文2", "Taiga：LRT は2023年に開業、停留所約20か所。人口は2018年までの3年間ふえた。小学校は開業の2年前に開校"),
      ("本文3", "Chiaki：自動運転バスはもういくつかの地域で使われている。運転手が足りないから。Taiga「生活がどう変わるか楽しみ」"),
      ("本文4", "Lisa：リニア中央新幹線。Chiaki【A】→ Lisa が理由を説明 → Chiaki「なぜ必要かわかった」")]

HEAD = daimon(4, "Taiga・Chiaki・Lisa の会話（新しい乗り物）", "25点",
    "3人が<b>新しい乗り物</b>について話す。本文1：LRT（宇都宮の新しい路面電車）　本文2：LRT の年表　本文3：自動運転バス　本文4：リニア中央新幹線。"
    "<br><b>問題には「本文2」「本文3」と場所が書いてある。</b>その本文だけ読めばよい。",
    [("問1", "do it が何をさすか日本語で書く", "4点", 3), ("問2", "本文2と合う文を選ぶ", "3点", 3), ("問3", "年表の年を計算する", "4点", 2),
     ("問4", "語句の並べかえ（how our lives …）", "4点", 2), ("問5", "本文3と合う文を選ぶ", "3点", 2), ("問6", "空らん A に入る質問を選ぶ", "3点", 2),
     ("問7", "会話の（　）に3語以上", "4点", 3)],
    extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "")))

q1 = (qhead("大問4 問1", "do it が何をさすか日本語で書く", "4点") +
 mondai("下線部 <span class='en'>Let's do it.</span> の do it は、どのようなことをさしていますか。日本語で書きなさい。") +
 yaru("「<b>それをしよう</b>」の「それ」を、<b>すぐ前の文</b>から見つけて日本語にする。") +
 dougu("Why don't we ～?（～しない？）→ Let's do it.（そうしよう）",
  "<p>「～しない？」とさそわれて「<b>それをしよう</b>」と答える。do it ＝ さそわれた<b>～</b>の部分。</p>") +
 first("Let's do it. の<b>1つ前の文</b>を読む。", "it（それ）は、すぐ前に出たことをさす。") +
 step(1, "すぐ前の文（Lisa）", pmap(PM, 0) +
  wg("*Why don't we|!do research on|!new kinds of|!public transportation?", "～しない？|～について調べる|新しい種類の|公共交通機関", "新しい種類の公共交通機関について調べない？")) +
 step(2, "日本語で「～こと。」",
  "<p>「何をさすか」には「<b>～こと。</b>」で答える。</p>" +
  dt(["英語", "日本語"], [["do research on", "～について調べる"], ["new kinds of", "新しい種類の"], ["public transportation", "公共交通機関"]])) +
 kotae("新しい種類の公共交通機関について調べること。") +
 machi(["「LRT に乗ること」と書く。→ すぐ前の文は Lisa の提案。", "「新しい種類の」をぬかす。→ 大事な言葉がないと減点。"]))

q2 = (qhead("大問4 問2", "本文2と合う文を選ぶ", "3点") +
 mondai("本文2の内容と合うように、<span class='en'>Taiga said that the LRT</span> に続く最も適切なものを選びなさい。<br><span class='small'>"
        "ア 宇都宮市の人口が増えたので、営業を始めた。　イ 宇都宮市に来る観光客のためだけに作られた。<br>"
        "ウ 停留所が約20か所あり、人々は駅や有名な場所へ楽に行ける。　エ 新しい小学校の生徒のために作られた。</span>", "選択肢は英語で書いてあります。上は日本語にしたものです。") +
 yaru("選択肢の目立つ言葉（<b>twenty stops</b>・station）を本文2でさがす。") +
 dougu("数字は見つけやすい目じるし", "<p>ウの <b>about twenty stops</b>（約20の停留所）は、本文2にそのままある。</p>") +
 first("本文2で twenty をさがす。", "数字はすぐ目に入る。") +
 step(1, "本文2", pmap(PM, 1) +
  wg("The company|set up|^about twenty stops.|Now,|it has become|!easier|to go to|^Utsunomiya Station|^or other famous places", "会社は|作った|約20の停留所|今では|～になった|より楽に|～へ行くこと|宇都宮駅|やほかの有名な場所", "会社は約20の停留所を作った。今では、宇都宮駅やほかの有名な場所へ行くのが楽になった。")) +
 step(2, "選択肢を消す",
  ox([("ア", "人口がふえたので営業を始めた", "×", "逆", "LRT の計画を聞いて人が住んだ（原因と結果が逆）"), ("イ", "観光客のためだけ", "×", "ない", "書いていない"),
      ("ウ", "停留所約20、駅や有名な場所へ楽に", "○", "○", "上の文"), ("エ", "小学校の生徒のため", "×", "ない", "小学校は開校しただけ")])) +
 kotae("ウ") +
 machi(["アの「人口」が本文にあるので選ぶ。→ because（なので）の向きが逆。"]))

q3 = (qhead("大問4 問3", "年表の年を計算する", "4点") +
 mondai("本文2の内容と合うように、年表の①と②にあてはまる数字の組み合わせを選びなさい。<br>"
        "① 宇都宮市の人口が増え始める。　② 新しい小学校が開校する。　2023 LRT が開業する。　2030頃 延長部分の運行が始まる予定。<br>"
        "ア ①2016 ②2021　イ ①2018 ②2020　ウ ①2016 ②2020　エ ①2018 ②2021") +
 yaru("①「人口が<b>増え始めた</b>年」と ②「小学校が<b>開校した</b>年」を、本文2の文から<b>計算</b>する。") +
 dougu("時の言葉",
  dt(["英語", "意味"], [["for three years", "3年間"], ["until 2018", "2018年まで"], ["two years before ～", "～の2年前"]])) +
 first("本文2で population（人口）と elementary school（小学校）の文をさがす。", "①②のそれぞれに1文ずつ答えがある。") +
 step(1, "① 人口", pmap(PM, 1) +
  wg("the population|continued to grow|*for three years|*until 2018.", "人口は|ふえ続けた|3年間|2018年まで", "人口は2018年までの3年間ふえ続けた。") +
  dt(["1年目", "2年目", "3年目"], [["<span class='r'>2016</span>", "2017", "2018"]]) + "<p>ふえ始めたのは <span class='r'>2016年</span>。</p>") +
 step(2, "② 小学校",
  wg("A new elementary school|opened|*two years before|^the LRT began operation", "新しい小学校が|開校した|2年前に|LRT が開業した", "LRT が開業する2年前に、新しい小学校が開校した。") +
  "<p>LRT の開業は 2023年 → 2023 − 2 ＝ <span class='r'>2021年</span>。</p>") +
 kotae("ア") +
 machi(["2018 − 3 ＝ 2015 とする。→ 3年間は 2016・2017・2018 の3つ。", "until 2018 を見て ① 2018 にする。→ 2018 は「ふえ終わった年」。"]))

q4 = (qhead("大問4 問4", "語句を並べかえる（how our lives will change）", "4点") +
 mondai("〔 change / lives / will / how / our 〕内のすべての語を、正しい順序に並べかえて書きなさい。<br><span class='en'>I'm looking forward to seeing〔　　　　〕in the future.</span>") +
 yaru("「将来、<b>私たちの生活がどう変わるのか</b>を見るのが楽しみ」の文にする。") +
 dougu("文の中の「どう～か」は　how ＋ だれが ＋ どうする",
  tiles([("how", "どのように", 4, "①"), ("our lives", "私たちの生活が", 1, "②だれが"), ("will change", "変わるのか", 2, "③どうする")]) +
  "<p>疑問文の順（how <b>will</b> our lives change）にしない。文の途中では<b>ふつうの順</b>。</p>") +
 first("how を最初に置く。", "seeing（見ること）のあとに「どう～か」が続く。") +
 step(1, "our と lives をセットに", "<p>our（私たちの）＋ lives（生活）＝ <b>our lives</b>。</p>") +
 step(2, "will change をうしろに",
  wg("I'm looking forward to|seeing|!how|!our lives|!will change|in the future.", "～を楽しみにしている|見ること|どのように|私たちの生活が|変わるのか|将来", "将来、私たちの生活がどう変わるのかを見るのが楽しみです。")) +
 kotae("how our lives will change", ["I'm looking forward to seeing（ <span class='r'>how our lives will change</span> ）in the future."]) +
 machi(["how will our lives change と書く。→ 文の途中では「だれが（our lives）→ どうする（will change）」の順。"]))

q5 = (qhead("大問4 問5", "本文3と合う文を選ぶ", "3点") +
 mondai("本文3の内容と合うものを選びなさい。<br><span class='small'>ア 日本のいくつかの地域の人々は、もう自動運転バスを使える。　イ 地域が広くないので、自動運転バスが使われている。<br>"
        "ウ 多くのお年寄りの助けで、自動運転バスが開発される。　エ バスの運転手が足りないので、お年寄りがバスを運転する。</span>", "選択肢は英語で書いてあります。上は日本語にしたものです。") +
 yaru("ア〜エを1つずつ本文3とくらべて、×を消していく。") +
 dougu("「使われている」＝「使える」",
  dt(["本文", "選択肢ア"], [["They are <b>already used</b> in some areas.<br>もういくつかの地域で<b>使われている</b>", "People can <b>already use</b> them.<br>人々はもう<b>使える</b>"]])) +
 first("本文3で already（もう）をさがす。", "アの already が、本文3の最初の段落にそのままある。") +
 step(1, "本文3", pmap(PM, 2) +
  wg("They|are|^already|!used|^in some areas.", "それら（自動運転バス）は|～されている|もう|使われ|いくつかの地域で", "自動運転バスは、もういくつかの地域で使われている。")) +
 step(2, "選択肢を消す",
  ox([("ア", "もう自動運転バスを使える", "○", "○", "上の文"), ("イ", "地域が広くないから", "×", "ない", "理由は運転手が足りないから"),
      ("ウ", "お年寄りの助けで開発", "×", "ない", "書いていない"), ("エ", "お年寄りが運転する", "×", "人", "運転手の代わりに乗るのは<b>係の人</b>")])) +
 kotae("ア") +
 machi(["エの「運転手が足りない」が本文にあるので選ぶ。→ 運転するのはお年寄りではない。"]))

q6 = (qhead("大問4 問6", "空らん A に入る質問を選ぶ", "3点") +
 mondai("空欄 A にあてはまる最も適切なものを選びなさい。<br><span class='en'>ア Which is the Linear Chuo Shinkansen?　イ How does the Linear Chuo Shinkansen run?<br>ウ Where is the Linear Chuo Shinkansen in Japan?　エ Why is the Linear Chuo Shinkansen necessary?</span>") +
 yaru("【A】は質問。<b>そのあとの答え</b>と、Chiaki の最後の言葉から、何を聞いたかを決める。") +
 dougu("質問の言葉（最初の1語で決まる）",
  dt(["最初の語", "意味", "答え方"], [["Which", "どれ", "これです"], ["How", "どうやって", "～して"], ["Where", "どこ", "場所"], ["<span class='r'>Why</span>", "<span class='r'>なぜ</span>", "<span class='r'>理由</span>"]])) +
 first("Chiaki の最後の言葉 <b>why it is needed</b> を見る。", "「なぜ必要かわかった」なら、【A】は「なぜ必要なの？」。") +
 step(1, "【A】のあと", pmap(PM, 3) +
  wg("Oh, I see.|Now|I understand|!why|!it is needed.", "ああ、なるほど|今|わかった|なぜ|それが必要なのか", "ああ、なるほど。なぜそれが必要なのか、わかった。") +
  "<p>needed（必要とされる）＝ エの <b>necessary</b>（必要な）。</p>") +
 step(2, "選択肢を消す",
  ox([("ア", "どれ？", "×", "話", "「どれか」の答えはない"), ("イ", "どうやって走る？", "×", "話", "走るしくみの話はない"),
      ("ウ", "どこ？", "×", "話", "東京・名古屋は出るが、場所は聞いていない"), ("エ", "なぜ必要？", "○", "○", "why it is needed")])) +
 kotae("エ") +
 machi(["Tokyo・Nagoya・Osaka が出てくるのでウ（どこ）にする。→ Chiaki の why it is needed が決め手。"]))

q7 = (qhead("大問4 問7", "会話の（　）に3語以上の英語を書く", "4点") +
 mondai("後日の Lisa と Taiga の会話です。（　）に適切な3語以上の英語を書きなさい。<br>"
        "<span class='en'>Taiga: Yes. Which new kinds of public transportation（　　　）to take?<br>Lisa: The Linear Chuo Shinkansen! I want to take it someday.</span>") +
 yaru("Lisa の答え「<b>乗りたい</b>（I want to take it）」に合う質問「どれに乗り<b>たい</b>ですか」を作る。") +
 dougu("答えに want → 質問にも want",
  tiles([("Which … transportation", "どの交通機関に", 0), ("do", "（疑問文の目じるし）", 4), ("you", "あなたは", 1), ("want", "～したい", 2), ("to take?", "乗る", 3)])) +
 first("Lisa の答えの <b>I want to take</b> を見る。", "答えの I を you にかえれば、質問になる。") +
 step(1, "マスに入れる",
  boxes([("Which new kinds of public transportation", "", "fix"), ("do", "", "a"), ("you", "あなたは", "a"), ("want", "～したい", "a"), ("to take?", "", "fix")])) +
 kotae("do you want", ["Which new kinds of public transportation（ <span class='r'>do you want</span> ）to take?"], note="would you like も正解") +
 machi(["you want と書く。→ 疑問文なので do が必要（2語では足りない）。", "do you want to と書く。→ to はうしろにもうある。"]))

CARDS = [HEAD, q1, q2, q3, q4, q5, q6, q7]
