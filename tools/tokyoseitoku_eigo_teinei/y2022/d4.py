# -*- coding: utf-8 -*-
from ts import *

HOW = dougu("4問とも同じやり方", dt(["順番", "やること"], [["①", "説明の<b>最初の名詞</b>（a building・a season など）で、何の仲間かを決める"], ["②", "残りの説明を<b>条件</b>に分ける"], ["③", "選択肢を表で1つずつ○×。<b>全部○</b>のものが答え"]]))

HEAD = head(4, "単語の説明（定義）",
    "英語の<b>説明</b>を読んで、それが表す<b>単語</b>を選ぶ。建物・季節・体・家の中の物の4問。",
    [("(1)", "食べ物や製品を作る建物", 2), ("(2)", "いちばん寒い季節", 2), ("(3)", "聞くための頭の一部", 2), ("(4)", "時間を示す物", 2)], extra=HOW)

MON = "次の説明文が表す単語を、ア～エの中から1つ選び、記号で答えなさい。<br>"

q1 = card(4, 1, "食べ物や製品を作る建物",
 MON + en("a building where people make something like food or products") + ch("ア factory", "イ hospital", "ウ museum", "エ office"),
 "条件は2つ：<b>建物</b>・人が<b>食べ物や製品を作る</b>所。",
 None, ("make（作る）に印をつける。", "4つとも建物なので、make で1つにしぼる。"),
 [("説明を1語ずつ", wg("^a building|where|people|!make|something like food or products", "建物|そこで|人々が|作る|食べ物や製品のようなもの", "人々が食べ物や製品を作る建物。")),
  ("条件の表", tb(["選択肢", "建物", "作る"], [["<span class='r'>ア factory（工場）</span>", "○", "○"], ["イ hospital（病院）", "○", "×（病気を治す）"], ["ウ museum（博物館）", "○", "×（見る）"], ["エ office（事務所）", "○", "×（事務の仕事）"]], on=[0]))],
 "ア　factory", ["office にする。→ 事務所は仕事をする所で、物は作らない。"])

q2 = card(4, 2, "いちばん寒い季節",
 MON + en("a season when you feel coldest in Japan") + ch("ア fall", "イ spring", "ウ summer", "エ winter"),
 "<b>季節</b>で、日本で<b>いちばん寒い</b>と感じるもの。",
 ("季節の英語", dt(["春", "夏", "秋", "冬"], [["spring", "summer", "fall（autumn）", "<span class='r'>winter</span>"]])),
 ("coldest に印をつける。", "coldest ＝ cold（寒い）の「いちばん」の形。"),
 [("説明を1語ずつ", wg("^a season|when|you feel|!coldest|in Japan", "季節|そのとき|あなたが感じる|いちばん寒い|日本で", "日本でいちばん寒いと感じる季節。"))],
 "エ　winter", ["fall を「落ちる」と考えてまよう。→ 季節の fall は「秋」。"])

q3 = card(4, 3, "聞くための頭の一部",
 MON + en("a part of your head that you hear something with") + ch("ア ear", "イ eye", "ウ mouth", "エ nose"),
 "条件は2つ：<b>頭の一部</b>・それで何かを<b>聞く</b>。",
 ("hear ～ with … ＝ …で～を聞く", tiles([("hear", "聞く", 1), ("something", "何かを", 0), ("with", "～で（道具）", 4)])),
 ("hear（聞く）に印をつける。", "4つとも頭の一部なので、hear で1つにしぼる。"),
 [("説明を1語ずつ", wg("^a part of your head|that|you|!hear|something with", "頭の一部|それで|あなたが|聞く|何かを～で", "それで何かを聞く、頭の一部。")),
  ("条件の表", tb(["選択肢", "頭の一部", "聞く"], [["<span class='r'>ア ear（耳）</span>", "○", "○"], ["イ eye（目）", "○", "×（見る）"], ["ウ mouth（口）", "○", "×（話す・食べる）"], ["エ nose（鼻）", "○", "×（におい）"]], on=[0]))],
 "ア　ear", ["ear と eye を見まちがえる。→ ear ＝ 耳（イヤホンの「イヤ」）、eye ＝ 目。"])

q4 = card(4, 4, "時間を示す物",
 MON + en("a thing which shows the time") + ch("ア air-conditioner", "イ clock", "ウ refrigerator", "エ washing machine"),
 "<b>時間を示す</b>物を選ぶ。",
 None, ("shows the time に印をつける。", "時間を示す物は1つだけ。"),
 [("説明を1語ずつ", wg("a thing|which|!shows|^the time", "物|それは|示す|時間を", "時間を示す物。")),
  ("条件の表", tb(["選択肢", "時間を示す"], [["ア air-conditioner（エアコン）", "×"], ["<span class='r'>イ clock（時計）</span>", "○"], ["ウ refrigerator（冷蔵庫）", "×"], ["エ washing machine（洗濯機）", "×"]], on=[1]))],
 "イ　clock", ["show を「見せる・ショー」と考えてまよう。→ show the time ＝ 時間を示す。"])

CARDS = [HEAD, q1, q2, q3, q4]
