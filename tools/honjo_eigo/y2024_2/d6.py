# -*- coding: utf-8 -*-
from common import *

HEAD = howto("この大問の解き方", "8〜10文は長く見えるが、<b>型</b>にあてはめれば書ける。むずかしい単語は使わず、<b>自分が正しく書ける文</b>だけで組み立てる。")

q1 = qcard(6, "英作文", "", "答え → 理由2つ → 自分の例 → まとめ",
 prob("次の英語の質問に対するあなた自身の考えや意見を8文から10文で英作文しなさい。解答欄は10行ありますが、1文ごとに改行する必要はありません。<br><b>Write about your favorite subject at school.</b>") +
 askline("指示：<b>学校でいちばん好きな教科について書きなさい。</b>　はじめに教科を1つ決め、理由を2つ書く。subject（<b>サ</b>ブヂェクト）＝ 教科。") +
 kata(["① 答え（1文）　My favorite subject is ___教科___.",
       "② 理由がいくつか（1文）　I have two reasons.",
       "③ 理由1 ＋ 説明（3文）　First, ___理由___. ／ ___くわしく___. ／ ___気持ち___.",
       "④ 理由2 ＋ 説明（3文）　Second, ___理由___. ／ ___くわしく___. ／ ___気持ち___.",
       "⑤ まとめ（1文）　So, I like ___教科___ the best."], cap="この形で書ける（型）― 合計9文") +
 touan("答えの例（9文）", "My favorite subject is science. I have two reasons. First, I like doing experiments. We often use many kinds of tools in the science room. "
       "It is exciting for me. Second, I am interested in animals and plants. I can learn a lot about them in science class. I want to be a scientist in the future. So, I like science the best.") +
 note("訳：私のいちばん好きな教科は理科です。理由は2つあります。1つ目に、実験をするのが好きです。理科室でよくいろいろな道具を使います。"
      "それは私にとってわくわくすることです。2つ目に、動物や植物に興味があります。理科の授業でそれらについてたくさん学べます。しょうらいは科学者になりたいです。だから、私は理科がいちばん好きです。") +
 tbl(["教科", "英語", "読み方"], [["国語", "Japanese", "ヂャパ<b>ニ</b>ーズ"], ["数学", "math", "<b>マ</b>ス"], ["理科", "science", "<b>サ</b>イエンス"],
                              ["社会", "social studies", "<b>ソ</b>ウシャル ス<b>タ</b>ディズ"], ["音楽", "music", "<b>ミュ</b>ーズィック"], ["体育", "P.E.", "<b>ピ</b>ー<b>イ</b>ー"]]) +
 gen([("My favorite subject is english.", "My favorite subject is <b>English</b>.", "English・Japanese は<b>大文字</b>で始める"),
      ("I like math because is fun.", "I like math because <b>it</b> is fun.", "because の後ろにも主語がいる"),
      ("I am interesting in science.", "I am <b>interested</b> in science.", "人が「興味がある」は interested"),
      ("7文で終わる", "8〜10文を数えてから出す", "文の数が足りないと減点")]) +
 miss("どの教科を選んでもよい。<b>先生・授業ですること・しょうらいの夢</b>など、理由が書きやすい教科をえらぶ。質問の形（What ～?）でなく Write about ～（～について書きなさい）でも、書き方は同じ。"))

D6 = {"n": 6, "title": "英作文（自分の考えを8〜10文で）", "pt": "", "head": HEAD, "qs": [q1]}
