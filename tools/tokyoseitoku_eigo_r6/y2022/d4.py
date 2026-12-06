# -*- coding: utf-8 -*-
from common import *

ASK4 = asklist([
    (1, "a building where people make something like food or products", "建物 ＋ 作る"),
    (2, "a season when you feel coldest in Japan", "季節 ＋ いちばん寒い"),
    (3, "a part of your head that you hear something with", "頭の一部 ＋ 聞く"),
    (4, "a thing which shows the time", "時間を示す"),
])
W4 = words([("building", "ビルディング", "建物"), ("product", "プラダクト", "製品"), ("season", "スィーズン", "季節"),
            ("coldest", "コウルデスト", "いちばん寒い"), ("a part of ～", "パート", "～の一部"), ("head", "ヘッド", "頭"),
            ("hear", "ヒア", "聞こえる"), ("thing", "スィング", "もの"), ("show", "ショウ", "示す")])

def Q(n, defn, chs, ask, head, rows, a, mi=""):
    return qcard(n, f"({n})", "", ask[0],
      prob("次の説明文が表す単語を、ア～エの中から1つ選び、記号で答えなさい。<br>" + en(defn) + cho(*chs)) +
      askline(ask[1]) + tbl(head, rows) + ans(a) + (miss(mi) if mi else ""))

q1 = Q(1, "a building where people make something like food or products", ("ア factory", "イ hospital", "ウ museum", "エ office"),
       ("「建物」「食べ物や製品を作る」", "<b>建物</b>で、人が<b>食べ物や製品を作る</b>所。"),
       ("選択肢", "建物（building）", "食べ物や製品を作る（make）"),
       [(">ア factory（工場）", "○", "○"), ("イ hospital（病院）", "○", "× 病気を治す"), ("ウ museum（博物館）", "○", "× 見る"), ("エ office（事務所）", "○", "× 事務の仕事")],
       "ア　factory", "4つとも建物。make（作る）で1つにしぼる。")
q2 = Q(2, "a season when you feel coldest in Japan", ("ア fall", "イ spring", "ウ summer", "エ winter"),
       ("「季節」「いちばん寒い」", "日本で<b>いちばん寒い</b>と感じる<b>季節</b>。"),
       ("選択肢", "季節", "いちばん寒い（coldest）"),
       [("ア fall（秋）", "○", "×"), ("イ spring（春）", "○", "×"), ("ウ summer（夏）", "○", "× いちばん暑い"), (">エ winter（冬）", "○", "○")],
       "エ　winter", "coldest は cold（寒い）の最上級。fall は「秋」（autumn と同じ）。")
q3 = Q(3, "a part of your head that you hear something with", ("ア ear", "イ eye", "ウ mouth", "エ nose"),
       ("「頭の一部」「聞く」", "<b>頭の一部</b>で、それで何かを<b>聞く</b>もの。"),
       ("選択肢", "頭の一部", "何かを聞く（hear）"),
       [(">ア ear（耳）", "○", "○"), ("イ eye（目）", "○", "× 見る"), ("ウ mouth（口）", "○", "× 話す・食べる"), ("エ nose（鼻）", "○", "× においをかぐ")],
       "ア　ear", "hear ～ with … ＝ …で～を聞く。")
q4 = Q(4, "a thing which shows the time", ("ア air-conditioner", "イ clock", "ウ refrigerator", "エ washing machine"),
       ("「もの」「時間を示す」", "<b>時間を示す</b>もの。"),
       ("選択肢", "時間を示す（shows the time）"),
       [("ア air-conditioner（エアコン）", "×"), (">イ clock（時計）", "○"), ("ウ refrigerator（冷蔵庫）", "×"), ("エ washing machine（洗濯機）", "×")],
       "イ　clock")

D4 = dict(n=4, title="単語の説明（定義）", pt="", head=ASK4 + W4 + INTRO4, qs=[q1, q2, q3, q4])
