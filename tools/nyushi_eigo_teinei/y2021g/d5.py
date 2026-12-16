# -*- coding: utf-8 -*-
from tk import *

PM = [("写真", "父が大阪に昔の友達に会いに行ったときの写真（大きなお城・日本の食べ物）"),
      ("旅行", "エミリーは父のそこへの<b>旅行</b>に興味 → 聞いた。<b>2年前の8月に5日間</b>。初めての日本"),
      ("大阪で", "<b>友達と</b>大阪城へ。友達が案内し神社へ。有名な店でたこ焼き・お好み焼き"),
      ("さいご", "父「次はおまえを大阪に連れて行く」。エミリー「世界中に行きたい。あなたは将来<b>どこに行きたい</b>？」")]

HEAD = daimon(5, "Emily からのメール（父の大阪旅行）", "12点",
    "アメリカの友達 Emily からのメール。お父さんが大阪の昔の友達に会いに行ったときの写真を見て、旅行の話を聞いた。最後に「あなたは将来どこに行きたい？」と聞いている。",
    [("問1", "（　）に入る1語を本文からぬき出す", "3点", 3), ("問2", "本文と合う文（日本語）", "3点", 3), ("問3", "行きたい所としたいことを3文以上", "6点", 2)],
    extra=dougu("本文の地図（日本語で）", pmap(PM, set(), "")))

q1 = (qhead("大問5 問1", "（　）に入る1語を本文からぬき出す", "3点") +
 mondai("<span class='en'>Emily wanted to know more about her father's（　　）to Osaka.</span>", "エミリーは父の大阪への（　）についてもっと知りたかった。") +
 yaru("「<b>もっと知りたかった</b>」と同じ意味の文を本文でさがし、father's のあとに入る<b>1語</b>を写す。") +
 dougu("言いかえ", dt(["問題の文", "本文"], [["wanted to know more about ～（～をもっと知りたかった）", "was very interested in ～（～にとても興味があった）"], ["her father's ～（父の）", "his ～（彼の）"]])) +
 first("本文で <b>interested in</b> に線を引く。", "「知りたい」＝「興味がある」の言いかえ。") +
 step(1, "本文の文", pmap(PM, 1) +
  wg("I was very interested in|his|!trip|there,|*so|I asked him about it.", "とても興味があった|父の|旅行|そこ（大阪）への|だから|父に聞いた", "父の大阪への旅行にとても興味があったので、父に聞いた。") +
  boxes([("her father's", "", "fix"), ("trip", "旅行", "a"), ("to Osaka.", "", "fix")])) +
 kotae("trip") +
 machi(["friend と書く。→ 興味があったのは旅行。", "photos と書く。→ 1語で、to Osaka とつながる名詞は trip。"]))

q2 = (qhead("大問5 問2", "本文と合う文を選ぶ（日本語の選択肢）", "3点") +
 mondai("ア Emily と彼女の父は、2年前に一緒に大阪へ行った。<br>イ Emily の父は、5日間大阪に滞在した。<br>ウ Emily の父は、一人で大阪城周辺を散策した。<br>エ Emily は、彼女の父にたこ焼きとお好み焼きをつくった。") +
 yaru("選択肢は日本語。<b>だれと・何日・だれが</b>を本文とくらべる。") +
 dougu("見るところ", dt(["選択肢", "本文で見る言葉"], [["ア・ウ", "with his friend（友達と）"], ["イ", "for five days（5日間）"], ["エ", "they ate（父と友達が食べた）"]])) +
 first("数字（5日間・2年前）をさがす。", "数字は本文で見つけやすい。") +
 step(1, "イの根拠", pmap(PM, 1) + wg("He said|he stayed in Osaka|!for five days|in August two years ago.", "父は言った|大阪に滞在した|5日間|2年前の8月に", "2年前の8月に5日間大阪に滞在したと言った。")) +
 step(2, "1つずつ ○×", ox([("ア", "Emily と父が一緒に大阪へ", "×", "ない", "父は友達に会いに行った。Emily は「次に連れて行く」"),
                       ("イ", "父は5日間大阪に滞在した", "○", "○", "for five days"),
                       ("ウ", "父は一人で大阪城のまわりを散策", "×", "逆", "友達と行き、案内してもらった"),
                       ("エ", "Emily がたこ焼き・お好み焼きを作った", "×", "ない", "父と友達がお店で食べた")])) +
 kotae("イ") +
 machi(["アにする。→ two years ago（2年前）は合うが、行ったのは父と友達。"]))

q3 = (qhead("大問5 問3", "行きたい所としたいことを3文以上で書く", "6点") +
 mondai("将来あなたが海外に行くならどこに行きたいかについて、Emily に英語でメールを書きます。〔条件〕に従い、A に3文以上の英文を書きなさい。<br>"
        "〔条件〕① 1文目は、どこに行きたいかを、<span class='en'>I would like to</span> に続けて書く。② 2文目以降は、そこで具体的にどのようなことをしたいかを、2文以上で書く。") +
 yaru("① <b>I would like to go to</b> ＋ 国　② そこで<b>したいこと</b>を2つ（I want to ～／I also want to ～）。") +
 dougu("そのまま使える文", dt(["国", "1文目", "したいこと（2文）"], [
     ["オーストラリア", "I would like to <b>go to Australia.</b>", "I want to see koalas there. ／ I also want to swim in the sea."],
     ["アメリカ", "I would like to <b>go to America.</b>", "I want to watch a baseball game there. ／ I also want to talk with people in English."],
     ["イギリス", "I would like to <b>go to the UK.</b>", "I want to visit London. ／ I also want to eat fish and chips."]]) +
  "<p>would like to のあとは<b>元の形</b>（go）。理由ではなく<b>したいこと</b>を書く。</p>") +
 first("知っている国を1つ決める。", "その国で「見る・食べる・話す」ことを2つ思いうかべる。") +
 step(1, "マスに入れる（オーストラリアの例）",
  boxes([("I would like to", "", "fix"), ("go", "行く", "a"), ("to", "～へ", "a"), ("Australia.", "オーストラリア", "a")]) +
  boxes([("I", "", "a"), ("want", "したい", "a"), ("to", "", "a"), ("see", "見る", "a"), ("koalas", "コアラを", "a"), ("there.", "そこで", "a")]) +
  boxes([("I", "", "a"), ("also", "～も", "a"), ("want", "したい", "a"), ("to", "", "a"), ("swim", "泳ぐ", "a"), ("in the sea.", "海で", "a")])) +
 kotae("下の答案の形", ["I would like to go to Australia.", "I want to see koalas there.", "I also want to swim in the beautiful sea."]) +
 machi(["I would like to Australia. → go to が必要。", "I would like to go Australia. → go のあとに to。", "2文だけ書く。→ 行きたい所＋したいこと2つで3文以上。", "2文目に理由（because …）を書く。→ 条件は「したいこと」。"]))

CARDS = [HEAD, q1, q2, q3]
