# -*- coding: utf-8 -*-
import os
from tk import *

# 学力検査 大問4 と同じ会話（少し長い）。同じ問題は学力のカードを使う。
G = {}
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "y2024g", "d4.py"), encoding="utf-8").read(), G)

PM = [("本文1", "来週の発表のテーマを決める → ピクトグラム。パリ大会のピクトグラムは東京2020とちがう。Jiro「大会ごとに新しく作られ、デザインは都市ごとにちがう」"),
      ("本文2", "1964年東京オリンピック：世界中の訪問者と伝え合う必要 → 別の方法を（考えなければならなかった）＝ピクトグラム"),
      ("本文3", "1964年より前は国ごとにちがった。ピクトグラムは外国人に情報をわかりやすくするのに役立った（並べかえ）。日本の簡素なものは今も世界中で使われる"),
      ("本文4", "非常口（this pictogram）。ウェブサイトは限られた場所に情報が多すぎて読みにくい → 文字の代わりにピクトグラム")]

HEAD = daimon(2, "Kento・Mandy・Jiro の会話（ピクトグラム）", "28点",
    "3人が<b>ピクトグラム</b>（トイレや非常口の絵の記号）について発表の準備をする。1964年の東京オリンピックで、ことばがちがう人にも伝わるように作られた。"
    "<br><b>問題には「本文1」「本文4」と場所が書いてある。</b>その本文だけ読めばよい。",
    [("問1", "本文1と合う文を選ぶ", "3点", 2), ("問2", "日本語に合うように3語（had to think）", "4点", 3), ("問3", "語句の並べかえ（7つ）", "4点", 1),
     ("問4", "this pictogram の絵を選ぶ", "3点", 3), ("問5", "なぜ読みにくい？ 英語で答える", "4点", 2), ("問6", "本文と合う文の続きを選ぶ (1)(2)", "各3点", 2),
     ("問7", "会話の（　）に3語以上", "4点", 2)],
    extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "")))

q1 = (qhead("大問2 問1", "本文1と合う文を選ぶ", "3点") +
 mondai("本文1の内容と合うものを選びなさい。<br><span class='small'>ア ピクトグラムはパリ大会で初めて作られた。　イ 生徒たちは、自分たちが選ぶテーマで発表をする予定だ。<br>"
        "ウ 東京は2020年に、パリ大会のものに似たピクトグラムを作った。　エ 生徒たちはオリンピックのピクトグラムのコンテストに参加する予定だ。</span>", "選択肢は英語で書いてあります。上は日本語にしたものです。") +
 yaru("ア〜エを1つずつ本文1とくらべて、×を消していく。") +
 dougu("「ちがう」と「似ている」", dt(["英語", "意味"], [["different from ～", "～と<b>ちがう</b>"], ["look like ～", "～に<b>似ている</b>"], ["for the first time", "初めて"]])) +
 first("本文1の<b>最初の文</b>を読む。", "会話の最初に、何の場面かが書いてある。") +
 step(1, "本文1の最初", pmap(PM, 0) +
  wg("We have|!a presentation|in class|next week.|What topic|do you want to talk about?", "～がある|発表|授業で|来週|どんなテーマ|話したい？", "来週、授業で発表があるね。どんなテーマについて話したい？", spk="Kento") +
  "<p>自分たちで<b>テーマを選んで発表する</b> → イ。</p>") +
 step(2, "選択肢を消す",
  ox([("ア", "パリ大会で初めて", "×", "ない", "初めて使ったのは1964年の東京（本文2）"), ("イ", "選ぶテーマで発表", "○", "○", "上の文"),
      ("ウ", "パリのものに似ている", "×", "逆", "different from（ちがう）"), ("エ", "コンテストに参加", "×", "ない", "書いていない")])) +
 kotae("イ") +
 machi(["ウにする。→ 本文は different from（ちがう）。look like（似ている）は逆。"]))

q2 = (qhead("大問2 問2", "日本語に合うように3語を書く", "4点") +
 mondai("下線部が「それで、東京は全ての人と意思疎通をするための別の方法について考えなければなりませんでした。」という意味になるように、（　）に適切な3語の英語を書きなさい。<br><span class='en'>So, Tokyo（　　　）of another way to communicate with everyone.</span>") +
 yaru("「～について<b>考えなければなりませんでした</b>」を3語で。うしろに of があることに注意。") +
 dougu("日本語を1つずつ英語に",
  dt(["日本語", "英語"], [["～しなければならなかった", "<b>had to</b>（must の過去）"], ["考える", "<b>think</b>（to のあとは元の形）"], ["～について", "of（うしろにもうある）"]])) +
 first("「しなければならなかった」→ had to を最初に置く。", "過去のことなので must ではなく had to。") +
 step(1, "マスに入れる",
  boxes([("So, Tokyo", "", "fix"), ("had", "", "a"), ("to", "しなければならなかった", "a"), ("think", "考える", "a"), ("of another way …", "", "fix")])) +
 kotae("had to think", ["So, Tokyo（ <span class='r'>had to think</span> ）of another way to communicate with everyone."]) +
 machi(["must think と書く。→ 過去のことは had to。must think では2語。", "had to think of と書く。→ of はうしろにもうある。"]))

q3 = (qhead("大問2 問3", "語句を並べかえる（make A easier for 人 to ～）", "4点") +
 mondai("〔 to / for / making / useful / easier for / the information / foreign visitors 〕内のすべての語句を、正しい順序に並べかえて書きなさい。<br><span class='en'>So, pictograms were〔　　　　　　〕understand.</span>") +
 yaru("「ピクトグラムは、<b>外国人訪問者にとって情報を理解しやすくするのに役立った</b>」の文にする。") +
 dougu("3つの形をつなぐ",
  dt(["形", "意味"], [["useful for ～ing", "～するのに役立つ"], ["make ＋ A ＋ easier", "A をより楽にする"], ["easier for 人 to ～", "人が～するのにより楽な"]]) +
  tiles([("useful for", "役立つ", 4, "①"), ("making", "～にすること", 2, "②"), ("the information", "情報を", 1, "③"), ("easier for", "より楽に", 3, "④"), ("foreign visitors", "外国人訪問者が", 1, "⑤"), ("to", "～するのに", 0, "⑥"), ("understand.", "理解する", 0)])) +
 first("were のすぐあとに useful を置く。", "were（～だった）のあとは「ようす」の言葉。useful（役立つ）。") +
 step(1, "useful for making", "<p>for のあとは ing の形 → <b>making</b>。</p>") +
 step(2, "making の「何を」と「どう」",
  wg("making|!the information|!easier|for foreign visitors|to understand.", "～にすること|情報を|より楽に|外国人訪問者にとって|理解するのが", "情報を、外国人訪問者が理解しやすくすること") +
  "<p>うしろの understand の前には to → <b>easier for foreign visitors to</b> understand。</p>") +
 kotae("useful for making the information easier for foreign visitors to", ["So, pictograms were（ <span class='r'>useful for making the information easier for foreign visitors to</span> ）understand."]) +
 machi(["making easier the information と書く。→ make のすぐあとは「何を」（the information）。", "to foreign visitors と書く。→ easier for のあとが人、そのあと to。"]))

q4 = G["q5"].replace("大問4 問5", "大問2 問4")

q5 = (qhead("大問2 問5", "英語の質問に英語で答える", "4点") +
 mondai("本文4の内容に関する次の質問に、英語で答えなさい。<br><span class='en'>Why is it often difficult to read the text on websites?</span>") +
 yaru("「ウェブサイトの文字を読むのは<b>なぜ</b>むずかしいことが多いのか」。質問とほぼ同じ文を本文4でさがす。") +
 dougu("because of ＋ 名詞 → Because ＋ だれが ＋ どうする",
  dt(["本文", "答え"], [["<b>because of</b> too much information（情報が多すぎるせいで）", "<b>Because there is</b> too much information.（情報が多すぎるからです）"]]) +
  "<p>information（情報）は数えられない → <b>there is</b>。</p>") +
 first("本文4で <b>difficult to read</b> をさがす。", "質問と同じ言葉の文に、理由が書いてある。") +
 step(1, "本文4", pmap(PM, 3) +
  wg("It is often|^difficult to read the text|*because of|!too much information|!in a limited space|^on websites.", "～なことが多い|文字を読むのはむずかしい|～のせいで|多すぎる情報|限られた場所に|ウェブサイトの", "ウェブサイトの限られた場所に情報が多すぎるせいで、文字を読むのはむずかしいことが多い。", spk="Kento")) +
 step(2, "Because の文にする",
  boxes([("Because", "", "fix"), ("there", "", "a"), ("is", "ある", "a"), ("too", "～すぎる", "a"), ("much", "多い", "a"), ("information", "情報", "a"), ("in", "", "a"), ("a", "", "a"), ("limited", "限られた", "a"), ("space.", "場所", "a")])) +
 kotae("Because there is too much information in a limited space.", ["<span class='r'>Because there is too much information in a limited space.</span>"]) +
 machi(["Because of too much information. と書く。→「だれが＋どうする」の文で答える。", "there are と書く。→ information は数えられないので is。"]))

q6 = (qhead("大問2 問6", "本文と合う文の続きを選ぶ (1)(2)", "各3点（6点）") +
 mondai("本文1～4の内容と合うように、(1)(2)に続く最も適切なものを選びなさい。<br><span class='small'>"
        "(1) 話し合いの中で、ア Mandy はレストランを意味するピクトグラムを見せた。　イ Kento は、外国語が必要な情報を見つけるのに役立ったと言った。"
        "　ウ Jiro は、オリンピックごとにちがうデザインのピクトグラムが作られると言った。　エ 日本のデザイナーが国際基準になろうとしたと知った。<br>"
        "(2) Kento の説明では、ア パリ大会のものは2020年東京のものをもとに作られた。　イ 日本のデザイナーが作ったピクトグラムは、1964年のあと世界に広がった。"
        "　ウ 英語を使わない日本人のために1964年に作られた。　エ ウェブサイトの語数をふやすために作られた。</span>", "選択肢は英語で書いてあります。上は日本語にしたものです。") +
 yaru("(1)(2) それぞれ、ア〜エを本文とくらべて×を消す。<b>だれが言ったか</b>にも注意。") +
 dougu("だれが言ったか（人のひっかけ）",
  "<p>選択肢の「Mandy は」「Kento は」「Jiro は」を見たら、本文のせりふの<b>名前</b>と合っているか確かめる。</p>") +
 first("(1) ウの every Olympics（大会ごと）を本文1でさがす。", "Jiro のせりふにある。") +
 step(1, "(1) 本文1の Jiro", pmap(PM, 0) +
  wg("New ones|are made|^for every Olympics.|The designs|are ^different|from city to city.", "新しいもの|作られる|オリンピックごとに|デザインは|ちがう|都市ごとに", "オリンピックごとに新しく作られる。デザインは都市ごとにちがう。", spk="Jiro") +
  ox([("ア", "Mandy が見せた", "×", "人", "見せたのは Kento"), ("イ", "外国語が役立った", "×", "逆", "役立ったのはピクトグラム"),
      ("ウ", "Jiro：大会ごとにちがうデザイン", "○", "○", "上の文"), ("エ", "国際基準になろうとした", "×", "ない", "書いていない")])) +
 step(2, "(2) 本文3の Kento", pmap(PM, 2) +
  wg("Simple pictograms|created by Japanese designers|many years ago|are|!still used|!around the world.", "簡素なピクトグラムは|日本のデザイナーが作った|何年も前に|～だ|今も使われている|世界中で", "何年も前に日本のデザイナーが作った簡素なピクトグラムは、今も世界中で使われている。", spk="Kento") +
  ox([("ア", "パリは東京2020をもとに", "×", "ない", "パリと東京はちがう"), ("イ", "1964年のあと世界に広がった", "○", "○", "still used around the world"),
      ("ウ", "英語を使わない日本人のため", "×", "人", "日本語がわからない<b>外国人</b>のため"), ("エ", "語数をふやすため", "×", "逆", "文字の代わりに使う")])) +
 kotae("(1) ウ　(2) イ") +
 machi(["(1) アにする。→ レストランの絵で答えたのは Mandy だが、<b>見せたのは Kento</b>。"]))

q7 = (qhead("大問2 問7", "会話の（　）に3語以上の英語を書く", "4点") +
 mondai("後日の Kento と Mandy の会話です。（　）に適切な3語以上の英語を書きなさい。<br>"
        "<span class='en'>Mandy: … Is there（　　　）do for our presentation?<br>Kento: Well, I'm writing a script. So, can you check my English?<br>Mandy: Sure. I'm happy to help.</span>") +
 yaru("「発表のために、<b>私にできることが何かある？</b>」を書く。") +
 dougu("Is there anything ＋ I can ＋ do?（私にできることが何かある？）",
  tiles([("Is there", "～がある？", 0), ("anything", "何か", 4), ("I", "私が", 1), ("can", "できる", 3), ("do", "する", 2), ("for our presentation?", "発表のために", 0)]) +
  "<p>anything（何か）のうしろから「私ができる」で説明する。</p>") +
 first("Kento の返事「英語を確認してくれる？」を見る。", "Mandy は「何か手伝えることある？」と聞いたとわかる。") +
 step(1, "マスに入れる",
  boxes([("Is there", "", "fix"), ("anything", "何か", "a"), ("I", "私が", "a"), ("can", "できる", "a"), ("do for our presentation?", "", "fix")])) +
 kotae("anything I can", ["Is there（ <span class='r'>anything I can</span> ）do for our presentation?"], note="anything else I can も正解") +
 machi(["anything can I と書く。→ 文の途中では I can の順。", "anything I can do と書く。→ do はうしろにもうある。"]))

CARDS = [HEAD, q1, q2, q3, q4, q5, q6, q7]
