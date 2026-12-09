# -*- coding: utf-8 -*-
from ts import *

HOW = dougu("4問とも同じやり方", dt(["順番", "やること"], [["①", "説明の<b>最初の名詞</b>（a book・the 11th month など）で、何の仲間かを決める"], ["②", "残りの説明を<b>条件</b>に分ける"], ["③", "選択肢を表で1つずつ○×。<b>全部○</b>のものが答え"]]))

HEAD = head(4, "単語の説明（定義）",
    "英語の<b>説明</b>を読んで、それが表す<b>単語</b>を選ぶ。文房具・月・食事・スポーツの4問。",
    [("(1)", "書くための紙の本", 3), ("(2)", "11番目の月", 3), ("(3)", "1日の主な食事", 2), ("(4)", "テーブルの上のスポーツ", 3)], extra=HOW)

MON = "次の説明文が表す単語を、ア～エの中から1つ選び、記号で答えなさい。<br>"

q1 = card(4, 1, "書くための紙の本",
 MON + en("a book of plain paper or paper with lines, for writing on") + ch("ア dictionary", "イ note", "ウ notebook", "エ textbook"),
 "条件は2つ：<b>本の形</b>・<b>書くため</b>の紙。",
 None, ("for writing on（書くための）に印をつける。", "辞書・教科書は「読む」もの。"),
 [("説明を1語ずつ", wg("^a book|of plain paper|or paper with lines,|^for writing on", "本|無地の紙の|または線のある紙の|書くための", "書くための、無地か線のある紙の本。")),
  ("条件の表", tb(["選択肢", "本の形", "書くため"], [["ア dictionary（辞書）", "○", "×（読む）"], ["イ note（メモ）", "×（1枚）", "○"], ["<span class='r'>ウ notebook（ノート）</span>", "○", "○"], ["エ textbook（教科書）", "○", "×（読む）"]], on=[2]))],
 "ウ　notebook", ["日本語の「ノート」から note にする。→ note は「メモ」。ノートは notebook。"])

q2 = card(4, 2, "11番目の月",
 MON + en("the 11th month of the year, between October and December") + ch("ア August", "イ July", "ウ November", "エ September"),
 "1年の<b>11番目</b>の月、<b>10月と12月の間</b>。",
 ("月の英語", dt(["7月", "8月", "9月", "10月", "11月", "12月"], [["July", "August", "September", "October", "<span class='r'>November</span>", "December"]])),
 ("between October and December（10月と12月の間）を見る。", "10月と12月の間は11月だけ。"),
 [("説明を1語ずつ", wg("^the 11th month|of the year,|between|^October|and|^December", "11番目の月|1年の|～の間|10月|と|12月", "1年の11番目の月で、10月と12月の間。"))],
 "ウ　November", ["September（9月）と November を取りちがえる。→ 上の表で確かめる。"])

q3 = card(4, 3, "1日の主な食事",
 MON + en("the main meal of the day, eaten in the middle of the day or the evening") + ch("ア breakfast", "イ dinner", "ウ lunch", "エ supper"),
 "条件は2つ：<b>1日の主な（しっかりした）食事</b>・<b>昼か夜</b>に食べる。",
 ("食事の英語", dt(["英語", "意味"], [["breakfast", "朝食"], ["lunch", "昼食（軽め）"], ["<span class='r'>dinner</span>", "<span class='r'>1日のいちばんしっかりした食事</span>（ふつう夜、昼のことも）"], ["supper", "軽い夕食"]])),
 ("the main meal（主な食事）に印をつける。", "昼でも夜でもよいのは dinner だけ。"),
 [("説明を1語ずつ", wg("^the main meal|of the day,|eaten|in the middle of the day|^or|the evening", "主な食事|1日の|食べられる|昼に|または|夜", "1日の主な食事で、昼か夜に食べる。")),
  ("条件の表", tb(["選択肢", "主な食事", "昼か夜"], [["ア breakfast", "×", "×（朝）"], ["<span class='r'>イ dinner</span>", "○", "○"], ["ウ lunch", "×", "昼だけ"], ["エ supper", "×", "夜だけ"]], on=[1]))],
 "イ　dinner", ["「昼」の言葉だけで lunch にする。→ or the evening（または夜）もある。両方当てはまるのは dinner。"])

q4 = card(4, 4, "テーブルの上のスポーツ",
 MON + en("a game played on a table by two or four players who hit a plastic ball to each other across a net") + ch("ア soccer", "イ table tennis", "ウ tennis", "エ volleyball"),
 "条件は3つ：<b>テーブルの上</b>・<b>2人か4人</b>・<b>ネットごしに打ち合う</b>。",
 None, ("on a table（テーブルの上で）に印をつける。", "テーブルの上でするスポーツは1つだけ。"),
 [("説明を1語ずつ", wg("a game|played|^on a table|^by two or four players|who hit a plastic ball|^across a net", "ゲーム|行われる|テーブルの上で|2人か4人によって|プラスチックのボールを打つ|ネットごしに", "テーブルの上で、2人か4人がネットごしにボールを打ち合うゲーム。")),
  ("条件の表", tb(["選択肢", "テーブル", "2人か4人", "ネットごし"], [["ア soccer", "×", "×", "×"], ["<span class='r'>イ table tennis（卓球）</span>", "○", "○", "○"], ["ウ tennis", "×", "○", "○"], ["エ volleyball", "×", "×", "○"]], on=[1]))],
 "イ　table tennis", ["tennis にする。→ テニスもネットごしだが、テーブルの上ではない。"])

CARDS = [HEAD, q1, q2, q3, q4]
