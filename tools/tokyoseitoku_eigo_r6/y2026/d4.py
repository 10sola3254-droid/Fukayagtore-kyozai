# -*- coding: utf-8 -*-
from common import *

ASK4 = asklist([
    (1, "A small piece of rubber … pencil or pen marks", "ゴム ＋ 消す"),
    (2, "A bird that can't fly … New Zealand … a fruit", "飛べない鳥 ＋ 果物の名前"),
    (3, "Two pieces of bread with cheese, ham …", "パン2枚 ＋ 間にはさむ"),
    (4, "A piece of furniture for one person to sit on …", "家具 ＋ すわる ＋ 4本の脚"),
])

W4 = words([
    ("a piece of ～", "ア ピース", "1つの～・1枚の～"), ("rubber", "ラバァ", "ゴム"), ("mark", "マーク", "あと・しるし"),
    ("fly", "フライ", "飛ぶ"), ("fruit", "フルート", "果物"), ("bread", "ブレッド", "パン"),
    ("between ～", "ビトウィーン", "～の間に"), ("furniture", "ファーニチャア", "家具"), ("seat", "スィート", "座面・座席"),
])

INTRO4 = ('<div class="lead"><b>この大問の解き方</b>（4問とも同じ）　① 説明文の<b>最初の名詞</b>（A bird ／ A piece of furniture など）で仲間を決める　'
          '② 残りの説明を<b>条件</b>に分ける　③ 選択肢を表で1つずつ○×にする。1つの単語だけを見て決めない。</div>')

def tbl(head, rows):
    h = "".join(f"<th>{x}</th>" for x in head)
    b = ""
    for r in rows:
        ok = r[0].startswith(">")
        cells = [r[0].lstrip(">")] + list(r[1:])
        b += f'<tr{" class=o" if ok else ""}>' + "".join(f"<td>{mk(c)}</td>" for c in cells) + "</tr>"
    return f'<table class="ox"><tr>{h}</tr>{b}</table>'

q1 = qcard(1, "(1)", "", "条件を2つ確かめる",
 prob("<span class='en'>A small piece of rubber that you use to clean pencil or pen marks from paper.</span><br><span class='ch'>ア ruler</span><span class='ch'>イ marker</span><span class='ch'>ウ brush</span><span class='ch'>エ eraser</span>") +
 askline("「<b>小さなゴム</b>」で、「紙から鉛筆やペンのあとを<b>消す</b>」もの。") +
 tbl(("選択肢", "小さなゴム（a small piece of rubber）", "鉛筆やペンのあとを消す"),
     [("ア ruler（定規）", "×", "×"), ("イ marker（マーカー）", "×", "× 書く道具"), ("ウ brush（ブラシ・筆）", "×", "×"), (">エ eraser（消しゴム）", "○", "○")]) +
 ans("エ　eraser"))

q2 = qcard(2, "(2)", "", "「飛べない鳥」だけで決めない",
 prob("<span class='en'>A bird that can't fly and lives in New Zealand. It is also a name of a fruit.</span><br><span class='ch'>ア penguin</span><span class='ch'>イ kiwi</span><span class='ch'>ウ duck</span><span class='ch'>エ swallow</span>") +
 askline("<b>飛べない鳥</b>で、<b>ニュージーランド</b>に住み、<b>果物の名前</b>でもあるもの。") +
 tbl(("選択肢", "飛べない鳥", "ニュージーランド", "果物の名前でもある"),
     [("ア penguin（ペンギン）", "○", "△", "×"), (">イ kiwi（キウイ）", "○", "○", "○"), ("ウ duck（アヒル・カモ）", "×", "－", "×"), ("エ swallow（ツバメ）", "×", "－", "×")]) +
 ans("イ　kiwi") +
 miss("ペンギンも飛べないが、果物の名前ではない。条件を<b>全部</b>みたすものを選ぶ。"))

q3 = qcard(3, "(3)", "", "食べ物の形を条件にする",
 prob("<span class='en'>Two pieces of bread with cheese, ham, cooked egg etc. between them.</span><br><span class='ch'>ア sandwich</span><span class='ch'>イ pancake</span><span class='ch'>ウ pizza</span><span class='ch'>エ donut</span>") +
 askline("<b>パン2枚</b>の<b>間に</b>チーズ・ハム・卵などをはさんだもの。") +
 tbl(("選択肢", "パン2枚（two pieces of bread）", "間にはさむ（between them）"),
     [(">ア sandwich（サンドイッチ）", "○", "○"), ("イ pancake（パンケーキ）", "×", "×"), ("ウ pizza（ピザ）", "× 1枚の生地", "× 上にのせる"), ("エ donut（ドーナツ）", "×", "×")]) +
 ans("ア　sandwich"))

q4 = qcard(4, "(4)", "", "「家具」と「すわる」を両方確かめる",
 prob("<span class='en'>A piece of furniture for one person to sit on, which has a back, a seat, and four legs.</span><br><span class='ch'>ア desk</span><span class='ch'>イ horse</span><span class='ch'>ウ baby</span><span class='ch'>エ chair</span>") +
 askline("<b>1人がすわる家具</b>で、背もたれ・座面・4本の脚があるもの。") +
 tbl(("選択肢", "家具（furniture）", "1人がすわる", "背もたれ・座面・4本の脚"),
     [("ア desk（机）", "○", "×", "×"), ("イ horse（馬）", "×", "○ 乗れる", "× 脚は4本だが家具でない"), ("ウ baby（赤ちゃん）", "×", "×", "×"), (">エ chair（いす）", "○", "○", "○")]) +
 ans("エ　chair") +
 miss("four legs（4本の脚）だけを見て horse を選ばない。最初の名詞 furniture（家具）で仲間を決める。"))

D4 = dict(n=4, title="単語の説明（定義）", pt="", head=ASK4 + W4 + INTRO4, qs=[q1, q2, q3, q4])
