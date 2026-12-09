# -*- coding: utf-8 -*-
from ts import *

HOW = dougu("4問とも同じやり方", dt(["順番", "やること"], [["①", "説明の<b>最初の名詞</b>（a vehicle・a machine など）で、何の仲間かを決める"], ["②", "残りの説明を<b>条件</b>に分ける"], ["③", "選択肢を表で1つずつ○×。<b>全部○</b>のものが答え"]]))

HEAD = head(4, "単語の説明（定義）",
    "英語の<b>説明</b>を読んで、それが表す<b>単語</b>を選ぶ。乗り物・機械・食べ物・場所の4問。",
    [("(1)", "たくさんの人が乗る大きな乗り物", 3), ("(2)", "服をきれいにする機械", 3), ("(3)", "牛乳から作る、切れる食べ物", 3), ("(4)", "本を借りて返す場所", 3)], extra=HOW)

MON = "次の説明文を表す単語を、ア～エの中から1つ選び、記号で答えなさい。<br>"

q1 = card(4, 1, "たくさんの人が乗る大きな乗り物",
 MON + en("a large vehicle that many people can ride together to travel in the city") + ch("ア car", "イ bus", "ウ bicycle", "エ motorcycle"),
 "条件は2つ：<b>大きな乗り物</b>・<b>たくさんの人がいっしょに</b>乗る。",
 None, ("最初の名詞 a large vehicle（大きな乗り物）を見る。", "乗り物の中で「大きい」ものにしぼれる。"),
 [("説明を1語ずつ", wg("^a large vehicle|that|^many people|can ride together|to travel|in the city", "大きな乗り物|それは|たくさんの人が|いっしょに乗れる|移動するために|町で", "町で移動するために、たくさんの人がいっしょに乗れる大きな乗り物。")),
  ("条件の表", tb(["選択肢", "大きな乗り物", "たくさんの人"], [["ア car（自動車）", "△", "×"], ["<span class='r'>イ bus（バス）</span>", "○", "○"], ["ウ bicycle（自転車）", "×", "×"], ["エ motorcycle（オートバイ）", "×", "×"]], on=[1]))],
 "イ　bus", ["vehicle（乗り物）だけで car にする。→ many people（たくさんの人）が乗れるのは bus。"])

q2 = card(4, 2, "服をきれいにする機械",
 MON + en("a machine that helps people clean their clothes") + ch("ア cleaner", "イ dishwasher", "ウ fan", "エ washing machine"),
 "条件は2つ：<b>機械</b>・<b>服（clothes）</b>をきれいにする。",
 None, ("clean（きれいにする）の<b>あと</b>の語（their clothes）を見る。", "4つとも機械。何をきれいにするかで決まる。"),
 [("説明を1語ずつ", wg("^a machine|that|helps people|^clean|^their clothes", "機械|それは|人が～するのを助ける|きれいにする|服を", "人が服をきれいにするのを助ける機械。")),
  ("条件の表", tb(["選択肢", "機械", "服をきれいにする"], [["ア cleaner（掃除機）", "○", "×（部屋）"], ["イ dishwasher（食器洗い機）", "○", "×（食器）"], ["ウ fan（扇風機）", "○", "×"], ["<span class='r'>エ washing machine（洗濯機）</span>", "○", "○"]], on=[3]))],
 "エ　washing machine", ["clean につられて cleaner（ア）にする。→ 掃除機は部屋。服は washing machine。"])

q3 = card(4, 3, "牛乳から作る、切れる食べ物",
 MON + en("a food that is made from milk and can be cut or sliced") + ch("ア ice cream", "イ bread", "ウ cheese", "エ yogurt"),
 "条件は2つ：<b>牛乳から作る</b>・<b>切れる</b>。",
 None, ("made from milk（牛乳から作られる）に印をつける。", "パンはここで消える。"),
 [("説明を1語ずつ", wg("^a food|that is|^made from milk|and|^can be cut|or sliced", "食べ物|それは～だ|牛乳から作られる|そして|切ることができる|またはうすく切る", "牛乳から作られ、切ったりうすく切ったりできる食べ物。")),
  ("条件の表", tb(["選択肢", "牛乳から作る", "切れる"], [["ア ice cream", "○", "×"], ["イ bread（パン）", "×", "○"], ["<span class='r'>ウ cheese（チーズ）</span>", "○", "○"], ["エ yogurt", "○", "×"]], on=[2]))],
 "ウ　cheese", ["「切れる」だけでパン（イ）にする。→ パンは牛乳から作らない。"])

q4 = card(4, 4, "本を借りて返す場所",
 MON + en("a place where people borrow and return books") + ch("ア bookstore", "イ bookmark", "ウ library", "エ museum"),
 "条件は2つ：<b>場所</b>・本を<b>借りて返す</b>。",
 None, ("borrow（借りる）と return（返す）に印をつける。", "本を「借りて返す」場所は1つ。本屋は「買う」。"),
 [("説明を1語ずつ", wg("^a place|where|people|^borrow|and|^return|books", "場所|そこで|人々が|借りる|そして|返す|本を", "人々が本を借りて返す場所。")),
  ("条件の表", tb(["選択肢", "場所", "借りて返す"], [["ア bookstore（本屋）", "○", "×（買う）"], ["イ bookmark（しおり）", "×", "×"], ["<span class='r'>ウ library（図書館）</span>", "○", "○"], ["エ museum（博物館）", "○", "×"]], on=[2]))],
 "ウ　library", ["book がつく bookstore・bookmark にする。→ 借りて返すのは library。"])

CARDS = [HEAD, q1, q2, q3, q4]
