# -*- coding: utf-8 -*-
from common import *

ASK4 = asklist([
    (1, "a large vehicle that many people can ride together …", "大きな乗り物 ＋ たくさんの人"),
    (2, "a machine that helps people clean their clothes", "機械 ＋ 服をきれいに"),
    (3, "a food that is made from milk and can be cut or sliced", "牛乳から ＋ 切れる"),
    (4, "a place where people borrow and return books", "場所 ＋ 借りて返す"),
])
W4 = words([("vehicle", "ヴィーイクル", "乗り物"), ("ride", "ライド", "乗る"), ("travel", "トラヴェル", "移動する"),
            ("machine", "マシーン", "機械"), ("clothes", "クロウズ", "服"), ("be made from ～", "メイド フラム", "～から作られる"),
            ("slice", "スライス", "うすく切る"), ("borrow", "バロウ", "借りる"), ("return", "リターン", "返す")])

def Q(n, defn, chs, ask, head, rows, a, mi=""):
    return qcard(n, f"({n})", "", ask[0],
      prob("次の説明文を表す単語を、ア～エの中から1つ選び、記号で答えなさい。<br>" + en(defn) + cho(*chs)) +
      askline(ask[1]) + tbl(head, rows) + ans(a) + (miss(mi) if mi else ""))

q1 = Q(1, "a large vehicle that many people can ride together to travel in the city", ("ア car", "イ bus", "ウ bicycle", "エ motorcycle"),
       ("「大きい」「たくさんの人」「町で移動」", "<b>大きな乗り物</b>で、<b>たくさんの人がいっしょに</b>乗って町を移動するもの。"),
       ("選択肢", "大きな乗り物（large vehicle）", "たくさんの人がいっしょに乗る"),
       [("ア car（自動車）", "△", "×"), (">イ bus（バス）", "○", "○"), ("ウ bicycle（自転車）", "×", "×"), ("エ motorcycle（オートバイ）", "×", "×")], "イ　bus")
q2 = Q(2, "a machine that helps people clean their clothes", ("ア cleaner", "イ dishwasher", "ウ fan", "エ washing machine"),
       ("「機械」「服をきれいにする」", "<b>機械</b>で、<b>服（clothes）</b>をきれいにするもの。"),
       ("選択肢", "機械", "服（clothes）をきれいにする"),
       [("ア cleaner（掃除機）", "○", "× 部屋をきれいにする"), ("イ dishwasher（食器洗い機）", "○", "× 食器"), ("ウ fan（扇風機）", "○", "×"), (">エ washing machine（洗濯機）", "○", "○")],
       "エ　washing machine", "clean という語につられて cleaner を選ばない。何をきれいにするか（clothes ＝ 服）まで見る。")
q3 = Q(3, "a food that is made from milk and can be cut or sliced", ("ア ice cream", "イ bread", "ウ cheese", "エ yogurt"),
       ("「牛乳から作る」「切れる」", "<b>牛乳から作られる</b>食べ物で、<b>切ったりうすく切ったり</b>できるもの。"),
       ("選択肢", "牛乳から作る（made from milk）", "切ったりうすく切ったりできる"),
       [("ア ice cream（アイスクリーム）", "○", "×"), ("イ bread（パン）", "×", "○"), (">ウ cheese（チーズ）", "○", "○"), ("エ yogurt（ヨーグルト）", "○", "×")],
       "ウ　cheese", "パンも切れるが、牛乳から作るものではない。条件を全部みたすものを選ぶ。")
q4 = Q(4, "a place where people borrow and return books", ("ア bookstore", "イ bookmark", "ウ library", "エ museum"),
       ("「場所」「借りて返す」", "<b>場所</b>で、本を<b>借りて返す</b>（borrow and return）ところ。"),
       ("選択肢", "場所（place）", "本を借りて返す"),
       [("ア bookstore（本屋）", "○", "× 本を買う"), ("イ bookmark（しおり）", "×", "×"), (">ウ library（図書館）", "○", "○"), ("エ museum（博物館）", "○", "×")],
       "ウ　library", "book がつく語（bookstore・bookmark）につられない。borrow ＝ 借りる、return ＝ 返す。")

D4 = dict(n=4, title="単語の説明（定義）", pt="", head=ASK4 + W4 + INTRO4, qs=[q1, q2, q3, q4])
