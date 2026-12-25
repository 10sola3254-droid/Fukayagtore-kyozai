# -*- coding: utf-8 -*-
from common import *

HEAD = howto("この大問の解き方", "8〜10文は長く見えるが、<b>型</b>にあてはめれば書ける。むずかしい単語は使わず、<b>自分が正しく書ける文</b>だけで組み立てる。")

q1 = qcard(6, "英作文", "", "答え → 理由2つ → 自分の例 → まとめ",
 prob("次の英語の質問に対するあなた自身の考えや意見を8文から10文で英作文しなさい。解答欄は10行ありますが、1文ごとに改行する必要はありません。<br><b>What is your favorite month?</b>") +
 askline("質問：<b>あなたのいちばん好きな月は何ですか。</b>　はじめに月を1つ決め、理由を2つ書く。favorite（<b>フェ</b>イヴァリット）＝ いちばん好きな。") +
 kata(["① 答え（1文）　My favorite month is ___月___.",
       "② 理由がいくつか（1文）　I have two reasons.",
       "③ 理由1 ＋ 説明（3文）　First, ___理由___. ／ ___くわしく___. ／ ___気持ち___.",
       "④ 理由2 ＋ 説明（3文）　Second, ___理由___. ／ ___くわしく___. ／ ___気持ち___.",
       "⑤ まとめ（1文）　So, I like ___月___ the best."], cap="この形で書ける（型）― 合計9文") +
 touan("答えの例（9文）", "My favorite month is August. I have two reasons. First, we have a long summer vacation in August. I can play soccer with my friends every day. "
       "It is a lot of fun. Second, there is a summer festival in my town. I enjoy watching fireworks with my family. They are very beautiful. So, I like August the best.") +
 note("訳：私のいちばん好きな月は8月です。理由は2つあります。1つ目に、8月には長い夏休みがあります。毎日友だちとサッカーができます。とても楽しいです。"
      "2つ目に、私の町で夏祭りがあります。家族と花火を見るのを楽しみます。花火はとてもきれいです。だから、私は8月がいちばん好きです。") +
 tbl(["月", "英語", "読み方"], [["1月", "January", "<b>ヂャ</b>ニュアリィ"], ["2月", "February", "<b>フェ</b>ブルアリィ"], ["4月", "April", "<b>エ</b>イプリル"],
                              ["8月", "August", "<b>オ</b>ーガスト"], ["10月", "October", "アク<b>ト</b>ウバァ"], ["12月", "December", "ディ<b>セ</b>ンバァ"]]) +
 gen([("My favorite month is august.", "My favorite month is <b>August</b>.", "月の名前は<b>大文字</b>で始める"),
      ("I like August because is hot.", "I like August because <b>it</b> is hot.", "because の後ろにも主語がいる"),
      ("I can swimming in the sea.", "I can <b>swim</b> in the sea.", "can の後ろは動詞の原形"),
      ("7文で終わる", "8〜10文を数えてから出す", "文の数が足りないと減点")]) +
 miss("どの月を選んでもよい。誕生日・行事・季節など、<b>理由が書きやすい月</b>をえらぶ。in August（8月に）の前置詞は in。文の終わりのピリオドも忘れない。"))

D6 = {"n": 6, "title": "英作文（自分の考えを8〜10文で）", "pt": "", "head": HEAD, "qs": [q1]}
