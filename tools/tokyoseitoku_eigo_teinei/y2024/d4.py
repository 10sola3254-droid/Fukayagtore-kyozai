# -*- coding: utf-8 -*-
from ts import *

HOW = dougu("4問とも同じやり方", dt(["順番", "やること"], [["①", "説明の<b>最初の名詞</b>（a pen・a machine など）で、何の仲間かを決める"], ["②", "残りの説明を<b>条件</b>に分ける"], ["③", "選択肢を表で1つずつ○×。<b>全部○</b>のものが答え"]]))

HEAD = head(4, "単語の説明（定義）",
    "英語の<b>説明</b>を読んで、それが表す<b>単語</b>を選ぶ。文房具・台所の機械・月・コンピューターの道具の4問。",
    [("(1)", "大事な語に印をつけるペン", 3), ("(2)", "冷たく保つ台所の機械", 3), ("(3)", "4年に1回1日多い月", 3), ("(4)", "キーで文字を打つ道具", 3)], extra=HOW)

MON = "次の説明文を表す単語を、ア～エの中から1つ選び、記号で答えなさい。<br>"

q1 = card(4, 1, "大事な語に印をつけるペン",
 MON + en("a pen with bright ink to mark important words") + ch("ア pencil", "イ highlighter", "ウ eraser", "エ mechanical pencil"),
 "条件は2つ：<b>ペン</b>・<b>明るいインクで大事な語に印をつける</b>。",
 None, ("最初の名詞 a pen（ペン）を見る。", "pencil・eraser はペンではないので消える。"),
 [("説明を1語ずつ", wg("^a pen|with|^bright ink|to mark|^important words", "ペン|～がある|明るいインク|印をつけるための|大事な語に", "大事な語に印をつけるための、明るいインクのペン。")),
  ("条件の表", tb(["選択肢", "ペン", "明るいインクで印"], [["ア pencil（えんぴつ）", "×", "×"], ["<span class='r'>イ highlighter（蛍光ペン）</span>", "○", "○"], ["ウ eraser（消しゴム）", "×", "×"], ["エ mechanical pencil（シャープペンシル）", "×", "×"]], on=[1]))],
 "イ　highlighter", ["highlighter を知らなくても大丈夫。→ ほかの3つを×で消せば残る。"])

q2 = card(4, 2, "冷たく保つ台所の機械",
 MON + en("a big machine in the kitchen used to keep food and drinks cold") + ch("ア oven", "イ microwave", "ウ fridge", "エ dishwasher"),
 "条件は2つ：<b>台所の大きな機械</b>・食べ物や飲み物を<b>冷たく保つ</b>。",
 None, ("いちばん後ろの cold（冷たい）に印をつける。", "4つとも台所の機械。cold で1つにしぼれる。"),
 [("説明を1語ずつ", wg("^a big machine|in the kitchen|used to|keep|food and drinks|^cold", "大きな機械|台所の|～するために使われる|保つ|食べ物や飲み物を|冷たく", "食べ物や飲み物を冷たく保つための、台所の大きな機械。")),
  ("条件の表", tb(["選択肢", "台所の機械", "冷たく保つ"], [["ア oven（オーブン）", "○", "×（温める）"], ["イ microwave（電子レンジ）", "○", "×（温める）"], ["<span class='r'>ウ fridge（冷蔵庫）</span>", "○", "○"], ["エ dishwasher（食器洗い機）", "○", "×（洗う）"]], on=[2]))],
 "ウ　fridge", ["「台所の機械」だけで選ぶ。→ 4つとも台所の機械。cold で決める。"])

q3 = card(4, 3, "4年に1回1日多い月",
 MON + en("the month of the year that has one more day every four years") + ch("ア April", "イ January", "ウ February", "エ December"),
 "<b>月</b>で、<b>4年ごとに1日ふえる</b>もの（うるう年）を選ぶ。",
 ("言葉の意味", dt(["英語", "意味"], [["one more day", "もう1日"], ["every four years", "4年ごとに"]])),
 ("one more day と every four years に印をつける。", "4年に1回、2月29日ができる。"),
 [("説明を1語ずつ", wg("^the month|of the year|that has|^one more day|^every four years", "月|1年の|それは持っている|もう1日|4年ごとに", "4年ごとに1日多くなる、1年の中の月。")),
  ("条件の表", tb(["選択肢", "4年に1回1日ふえる"], [["ア April（4月）", "×"], ["イ January（1月）", "×"], ["<span class='r'>ウ February（2月）</span>", "○（2月29日）"], ["エ December（12月）", "×"]], on=[2]))],
 "ウ　February", ["月の英語を取りちがえる。→ January 1月、February 2月、April 4月、December 12月。"])

q4 = card(4, 4, "キーで文字を打つ道具",
 MON + en("a tool with keys for typing, often connected to a computer") + ch("ア printer", "イ monitor", "ウ mouse", "エ keyboard"),
 "条件は2つ：<b>文字を打つキーがある</b>・<b>コンピューターにつなぐ</b>。",
 None, ("keys for typing（文字を打つキー）に印をつける。", "4つともコンピューターにつなぐ。キーで決まる。"),
 [("説明を1語ずつ", wg("^a tool|with|^keys|for typing,|often|connected to a computer", "道具|～がある|キー|文字を打つための|よく|コンピューターにつながれた", "文字を打つキーがある道具で、よくコンピューターにつながっている。")),
  ("条件の表", tb(["選択肢", "コンピューター", "文字を打つキー"], [["ア printer（プリンター）", "○", "×"], ["イ monitor（画面）", "○", "×"], ["ウ mouse（マウス）", "○", "×"], ["<span class='r'>エ keyboard（キーボード）</span>", "○", "○"]], on=[3]))],
 "エ　keyboard", ["「コンピューター」だけで選ぶ。→ 4つとも当てはまる。キー（keys）で決める。"])

CARDS = [HEAD, q1, q2, q3, q4]
