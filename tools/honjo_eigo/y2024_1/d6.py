# -*- coding: utf-8 -*-
from common import *

HEAD = howto("この大問の解き方", "8〜10文は長く見えるが、<b>型</b>にあてはめれば書ける。むずかしい単語は使わず、<b>自分が正しく書ける文</b>だけで組み立てる。")

q1 = qcard(6, "英作文", "", "答え → 理由2つ → 自分の例 → まとめ",
 prob("次の英語の質問に対するあなた自身の考えや意見を8文から10文で英作文しなさい。解答欄は10行ありますが、1文ごとに改行する必要はありません。<br><b>Write about your favorite color.</b>") +
 askline("指示：<b>あなたのいちばん好きな色について書きなさい。</b>　はじめに色を1つ決め、理由を2つ書く。favorite（<b>フェ</b>イヴァリット）＝ いちばん好きな。") +
 kata(["① 答え（1文）　My favorite color is ___色___.",
       "② 理由がいくつか（1文）　I have two reasons.",
       "③ 理由1 ＋ 説明（3文）　First, ___理由___. ／ ___くわしく___. ／ ___気持ち___.",
       "④ 理由2 ＋ 説明（3文）　Second, ___理由___. ／ ___くわしく___. ／ ___気持ち___.",
       "⑤ まとめ（1文）　So, I like ___色___ the best."], cap="この形で書ける（型）― 合計9文") +
 touan("答えの例（9文）", "My favorite color is green. I have two reasons. First, it is the color of nature. I often walk in the park near my house. "
       "I feel relaxed when I see green trees. Second, my soccer team's uniform is green. I wear it in every game. It makes me strong. So, I like green the best.") +
 note("訳：私のいちばん好きな色は緑です。理由は2つあります。1つ目に、緑は自然の色です。私はよく家の近くの公園を歩きます。"
      "緑の木を見ると、気持ちが落ち着きます。2つ目に、私のサッカーチームのユニフォームは緑です。試合のたびにそれを着ます。それは私を強くしてくれます。だから、私は緑がいちばん好きです。") +
 tbl(["色", "英語", "読み方"], [["赤", "red", "<b>レ</b>ッド"], ["青", "blue", "ブ<b>ル</b>ー"], ["緑", "green", "グ<b>リ</b>ーン"],
                              ["黄色", "yellow", "<b>イェ</b>ロウ"], ["白", "white", "<b>ワ</b>イト"], ["むらさき", "purple", "<b>パ</b>ープル"]]) +
 gen([("My favorite color is a blue.", "My favorite color is <b>blue</b>.", "色の名前に a はつけない"),
      ("I like blue because is beautiful.", "I like blue because <b>it</b> is beautiful.", "because の後ろにも主語がいる"),
      ("Blue makes me happily.", "Blue makes me <b>happy</b>.", "make ＋ 人 ＋ 形容詞"),
      ("7文で終わる", "8〜10文を数えてから出す", "文の数が足りないと減点")]) +
 miss("どの色を選んでもよい。<b>持ち物・服・自然・気持ち</b>など、理由が書きやすい色をえらぶ。質問の形（What ～?）でなく Write about ～（～について書きなさい）でも、書き方は同じ。"))

D6 = {"n": 6, "title": "英作文（自分の考えを8〜10文で）", "pt": "", "head": HEAD, "qs": [q1]}
