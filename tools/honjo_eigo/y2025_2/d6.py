# -*- coding: utf-8 -*-
from common import *

HEAD = howto("この大問の解き方", "8〜10文は長く見えるが、<b>型</b>にあてはめれば書ける。むずかしい単語は使わず、<b>自分が正しく書ける文</b>だけで組み立てる。")

q1 = qcard(6, "英作文", "", "答え → 理由2つ → 自分の例 → まとめ",
 prob("次の英語の質問に対するあなた自身の考えや意見を8文から10文で英作文しなさい。解答欄は10行ありますが、1文ごとに改行する必要はありません。<br><b>What is your favorite food?</b>") +
 askline("質問：<b>あなたのいちばん好きな食べ物は何ですか。</b>　はじめに食べ物を1つ決め、理由を2つ書く。favorite（<b>フェ</b>イヴァリット）＝ いちばん好きな。") +
 kata(["① 答え（1文）　My favorite food is ___食べ物___.",
       "② 理由がいくつか（1文）　I have two reasons.",
       "③ 理由1 ＋ 説明（3文）　First, ___理由___. ／ ___くわしく___. ／ ___気持ち___.",
       "④ 理由2 ＋ 説明（3文）　Second, ___理由___. ／ ___くわしく___. ／ ___気持ち___.",
       "⑤ まとめ（1文）　So, I like ___食べ物___ the best."], cap="この形で書ける（型）― 合計9文") +
 touan("答えの例（9文）", "My favorite food is curry and rice. I have two reasons. First, my mother often cooks it for me. Her curry has a lot of vegetables in it. "
       "It is very delicious. Second, I can make it by myself. I sometimes cook it for my family on Sundays. They look happy when they eat it. So, I like curry and rice the best.") +
 note("訳：私のいちばん好きな食べ物はカレーライスです。理由は2つあります。1つ目に、母がよく作ってくれます。母のカレーには野菜がたくさん入っています。"
      "とてもおいしいです。2つ目に、自分で作ることができます。日曜日にときどき家族に作ります。食べるとき、家族はうれしそうです。だから、私はカレーライスがいちばん好きです。") +
 tbl(["使える言葉", "英語", "読み方"], [["おいしい", "delicious", "ディ<b>リ</b>シャス"], ["あまい", "sweet", "ス<b>ウィ</b>ート"], ["からい", "spicy", "ス<b>パ</b>イスィ"],
                                  ["健康によい", "healthy", "<b>ヘ</b>ルスィ"], ["野菜", "vegetable", "<b>ヴェ</b>ヂタブル"], ["自分で", "by myself", "バイ マイ<b>セ</b>ルフ"]]) +
 gen([("My favorite food is a sushi.", "My favorite food is <b>sushi</b>.", "料理名に a はつけない"),
      ("I like ramen because is delicious.", "I like ramen because <b>it</b> is delicious.", "because の後ろにも主語がいる"),
      ("I can cooking it.", "I can <b>cook</b> it.", "can の後ろは動詞の原形"),
      ("7文で終わる", "8〜10文を数えてから出す", "文の数が足りないと減点")]) +
 miss("どの食べ物を選んでもよい。<b>だれが作る・いつ食べる・どんな味</b>など、理由が書きやすいものをえらぶ。sushi・ramen など日本語の料理名はそのまま書ける。"))

D6 = {"n": 6, "title": "英作文（自分の考えを8〜10文で）", "pt": "", "head": HEAD, "qs": [q1]}
