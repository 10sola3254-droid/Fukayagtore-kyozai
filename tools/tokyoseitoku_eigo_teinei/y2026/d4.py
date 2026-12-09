# -*- coding: utf-8 -*-
from ts import *

HOW = dougu("4問とも同じやり方", dt(["順番", "やること"], [["①", "説明の<b>最初の名詞</b>（A bird・A piece of furniture など）で、何の仲間かを決める"], ["②", "残りの説明を<b>条件</b>に分ける"], ["③", "選択肢を表で1つずつ○×。<b>全部○</b>のものが答え"]]))

HEAD = head(4, "単語の説明（定義）",
    "英語の<b>説明</b>を読んで、それが表す<b>単語</b>を選ぶ。文房具・鳥・食べ物・家具の4問。",
    [("(1)", "紙のあとを消すゴム", 3), ("(2)", "飛べない鳥で果物の名前", 3), ("(3)", "パン2枚に具をはさんだもの", 3), ("(4)", "1人がすわる家具", 3)], extra=HOW)

q1 = card(4, 1, "紙のあとを消すゴム",
 en("A small piece of rubber that you use to clean pencil or pen marks from paper.") + ch("ア ruler", "イ marker", "ウ brush", "エ eraser"),
 "説明を<b>条件</b>に分けて、4つの単語を表で○×にする。",
 None, ("最初の名詞 a small piece of rubber（小さなゴム）を見る。", "ゴムでできている物は、4つの中で1つだけ。"),
 [("説明を1語ずつ", wg("^A small piece of rubber|that|you use|to clean|^pencil or pen marks|from paper.", "小さなゴム|それは|あなたが使う|きれいにするために|鉛筆やペンのあと|紙から", "紙から鉛筆やペンのあとを消すのに使う、小さなゴム。")),
  ("条件の表", tb(["選択肢", "ゴム", "あとを消す"], [["ア ruler（定規）", "×", "×"], ["イ marker（マーカー）", "×", "×（書く道具）"], ["ウ brush（ブラシ）", "×", "×"], ["<span class='r'>エ eraser（消しゴム）</span>", "○", "○"]], on=[3]))],
 "エ　eraser", ["pen marks の mark から marker（イ）にする。→ marker は書く道具。消すのは eraser。"])

q2 = card(4, 2, "飛べない鳥で果物の名前",
 en("A bird that can't fly and lives in New Zealand. It is also a name of a fruit.") + ch("ア penguin", "イ kiwi", "ウ duck", "エ swallow"),
 "条件は3つ：<b>飛べない鳥</b>・<b>ニュージーランドにいる</b>・<b>果物の名前</b>。全部○のものを選ぶ。",
 None, ("説明を3つの条件に分ける。", "1つの条件だけで決めると、ペンギンとまちがえる。"),
 [("説明を1語ずつ", wg("^A bird|that|^can't fly|and lives|^in New Zealand.", "鳥|それは|飛べない|そして住んでいる|ニュージーランドに", "飛べなくて、ニュージーランドに住む鳥。") +
   wg("It is|also|^a name of a fruit.", "それは～だ|～でもある|果物の名前", "果物の名前でもある。")),
  ("条件の表", tb(["選択肢", "飛べない鳥", "ニュージーランド", "果物の名前"], [["ア penguin（ペンギン）", "○", "△", "×"], ["<span class='r'>イ kiwi（キウイ）</span>", "○", "○", "○"], ["ウ duck（カモ）", "×", "－", "×"], ["エ swallow（ツバメ）", "×", "－", "×"]], on=[1]))],
 "イ　kiwi", ["「飛べない鳥」だけでペンギンにする。→ 果物の名前でもあるのは kiwi（キウイ）。"])

q3 = card(4, 3, "パン2枚に具をはさんだもの",
 en("Two pieces of bread with cheese, ham, cooked egg etc. between them.") + ch("ア sandwich", "イ pancake", "ウ pizza", "エ donut"),
 "条件は2つ：<b>パン2枚</b>・その<b>間に</b>チーズやハムをはさむ。",
 None, ("Two pieces of bread（パン2枚）と between（～の間に）に印をつける。", "この2つで、どの食べ物かがすぐ決まる。"),
 [("説明を1語ずつ", wg("^Two pieces of bread|with|cheese, ham, cooked egg etc.|^between them.", "パン2枚|～といっしょに|チーズ・ハム・卵など|それらの間に", "チーズやハムや卵を、間にはさんだパン2枚。")),
  ("条件の表", tb(["選択肢", "パン2枚", "間にはさむ"], [["<span class='r'>ア sandwich（サンドイッチ）</span>", "○", "○"], ["イ pancake（パンケーキ）", "×", "×"], ["ウ pizza（ピザ）", "×（1枚）", "×（上にのせる）"], ["エ donut（ドーナツ）", "×", "×"]], on=[0]))],
 "ア　sandwich", ["チーズ・ハムからピザ（ウ）にする。→ ピザは生地が1枚で、具は<b>上</b>。"])

q4 = card(4, 4, "1人がすわる家具",
 en("A piece of furniture for one person to sit on, which has a back, a seat, and four legs.") + ch("ア desk", "イ horse", "ウ baby", "エ chair"),
 "最初の名詞 <b>furniture（家具）</b>で仲間を決め、「すわる」「背もたれ・座面・4本の脚」を確かめる。",
 None, ("最初の名詞 A piece of furniture（家具）を見る。", "家具でない horse と baby はここで消える。"),
 [("説明を1語ずつ", wg("^A piece of furniture|for one person|^to sit on,|which has|a back, a seat,|and four legs.", "家具|1人用の|すわるための|それは持っている|背もたれ・座面|そして4本の脚", "1人がすわるための家具で、背もたれ・座面・4本の脚がある。")),
  ("条件の表", tb(["選択肢", "家具", "すわる", "4本の脚"], [["ア desk（机）", "○", "×", "○"], ["イ horse（馬）", "×", "△", "○"], ["ウ baby（赤ちゃん）", "×", "×", "×"], ["<span class='r'>エ chair（いす）</span>", "○", "○", "○"]], on=[3]))],
 "エ　chair", ["four legs（4本の脚）だけで horse（イ）にする。→ 最初の名詞は furniture（家具）。"])

CARDS = [HEAD, q1, q2, q3, q4]
