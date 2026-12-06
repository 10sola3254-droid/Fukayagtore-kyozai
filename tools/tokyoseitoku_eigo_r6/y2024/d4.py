# -*- coding: utf-8 -*-
from common import *

ASK4 = asklist([
    (1, "a pen with bright ink to mark important words", "ペン ＋ 大事な語に印"),
    (2, "a big machine in the kitchen used to keep food and drinks cold", "台所の機械 ＋ 冷たく保つ"),
    (3, "the month of the year that has one more day every four years", "月 ＋ 4年に1回1日多い"),
    (4, "a tool with keys for typing, often connected to a computer", "キーで文字を打つ"),
])
W4 = words([("bright", "ブライト", "明るい"), ("ink", "インク", "インク"), ("mark", "マーク", "印をつける"),
            ("machine", "マシーン", "機械"), ("kitchen", "キチン", "台所"), ("keep ～ cold", "キープ", "～を冷たく保つ"),
            ("one more day", "", "もう1日"), ("every four years", "", "4年ごとに"), ("type", "タイプ", "（キーで）打つ")])

def Q(n, defn, chs, ask, head, rows, a, mi=""):
    return qcard(n, f"({n})", "", ask[0],
      prob("次の説明文を表す単語を、ア～エの中から1つ選び、記号で答えなさい。<br>" + en(defn) + cho(*chs)) +
      askline(ask[1]) + tbl(head, rows) + ans(a) + (miss(mi) if mi else ""))

q1 = Q(1, "a pen with bright ink to mark important words", ("ア pencil", "イ highlighter", "ウ eraser", "エ mechanical pencil"),
       ("「ペン」「明るいインク」「大事な語に印」", "<b>ペン</b>で、<b>明るいインク</b>で<b>大事な語に印</b>をつけるもの。"),
       ("選択肢", "ペン（pen）", "明るいインクで大事な語に印をつける"),
       [("ア pencil（えんぴつ）", "×", "×"), (">イ highlighter（蛍光ペン）", "○", "○"), ("ウ eraser（消しゴム）", "×", "×"), ("エ mechanical pencil（シャープペンシル）", "×", "×")], "イ　highlighter")
q2 = Q(2, "a big machine in the kitchen used to keep food and drinks cold", ("ア oven", "イ microwave", "ウ fridge", "エ dishwasher"),
       ("「台所の大きな機械」「冷たく保つ」", "<b>台所の大きな機械</b>で、食べ物や飲み物を<b>冷たく保つ</b>もの。"),
       ("選択肢", "台所の機械", "食べ物や飲み物を冷たく保つ（keep … cold）"),
       [("ア oven（オーブン）", "○", "× 温める"), ("イ microwave（電子レンジ）", "○", "× 温める"), (">ウ fridge（冷蔵庫）", "○", "○"), ("エ dishwasher（食器洗い機）", "○", "× 食器を洗う")],
       "ウ　fridge", "台所の機械は4つとも同じ。cold（冷たく）で1つにしぼる。")
q3 = Q(3, "the month of the year that has one more day every four years", ("ア April", "イ January", "ウ February", "エ December"),
       ("「月」「4年に1回、1日多い」", "<b>月</b>で、<b>4年ごとに1日多い</b>もの（うるう年）。"),
       ("選択肢", "月", "4年に1回、日が1日ふえる"),
       [("ア April（4月）", "○", "×"), ("イ January（1月）", "○", "×"), (">ウ February（2月）", "○", "○ 2月29日"), ("エ December（12月）", "○", "×")],
       "ウ　February", "one more day ＝ もう1日、every four years ＝ 4年ごとに。")
q4 = Q(4, "a tool with keys for typing, often connected to a computer", ("ア printer", "イ monitor", "ウ mouse", "エ keyboard"),
       ("「キー」「タイプする」「コンピューターにつなぐ」", "<b>文字を打つキー</b>がある道具で、コンピューターにつなぐもの。"),
       ("選択肢", "コンピューターにつなぐ", "文字を打つキーがある（keys for typing）"),
       [("ア printer（プリンター）", "○", "×"), ("イ monitor（画面）", "○", "×"), ("ウ mouse（マウス）", "○", "×"), (">エ keyboard（キーボード）", "○", "○")],
       "エ　keyboard", "「コンピューターにつなぐ」だけでは4つとも当てはまる。2つ目の条件で1つにしぼる。")

D4 = dict(n=4, title="単語の説明（定義）", pt="", head=ASK4 + W4 + INTRO4, qs=[q1, q2, q3, q4])
