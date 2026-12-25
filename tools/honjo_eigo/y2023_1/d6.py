# -*- coding: utf-8 -*-
from common import *

HEAD = howto("この大問の解き方", "8〜10文は長く見えるが、<b>型</b>にあてはめれば書ける。むずかしい単語は使わず、<b>自分が正しく書ける文</b>だけで組み立てる。")

q1 = qcard(6, "英作文", "", "しょうかい → どんな人 → いっしょにすること → まとめ",
 prob("次の英語の質問に対するあなた自身の考えや意見を8文から10文で英作文しなさい。解答欄は10行ありますが、1文ごとに改行する必要はありません。<br><b>Write about one of your friends.</b>") +
 askline("指示：<b>あなたの友だちの1人について書きなさい。</b>　友だちを1人決め、「どんな人か」「いっしょに何をするか」を書く。") +
 kata(["① しょうかい（2文）　I have a friend called ___名前___. ／ We met ___いつ・どこで___.",
       "② どんな人（3文）　He（She）is ___性格___. ／ He（She）is good at ___得意なこと___. ／ ___くわしく___.",
       "③ いっしょにすること（3文）　We often ___すること___ together. ／ ___くわしく___. ／ ___気持ち___.",
       "④ まとめ（1文）　I hope we will be good friends forever."], cap="この形で書ける（型）― 合計9文") +
 touan("答えの例（9文）", "I have a friend called Ken. We met in elementary school. He is kind and funny. He is good at playing the guitar. "
       "He sometimes plays it for us after school. We often study together in the library. He helps me when I have a question. I always have a good time with him. I hope we will be good friends forever.") +
 note("訳：私にはケンという友だちがいます。私たちは小学校で出会いました。彼は親切でおもしろいです。彼はギターをひくのが得意です。"
      "ときどき放課後に私たちのためにひいてくれます。私たちはよく図書館でいっしょに勉強します。質問があるとき、彼は助けてくれます。彼といるといつも楽しいです。ずっとよい友だちでいたいです。") +
 tbl(["性格", "英語", "読み方"], [["親切な", "kind", "<b>カ</b>インド"], ["おもしろい", "funny", "<b>ファ</b>ニィ"], ["明るい", "cheerful", "<b>チ</b>アフル"],
                              ["まじめな", "serious", "<b>スィ</b>アリアス"], ["正直な", "honest", "<b>ア</b>ニスト"], ["人なつこい", "friendly", "フ<b>レ</b>ンドリィ"]]) +
 gen([("He play soccer well.", "He <b>plays</b> soccer well.", "主語が He・She のときは動詞に s"),
      ("He is good at play tennis.", "He is good at <b>playing</b> tennis.", "at の後ろは ～ing"),
      ("We often talk together about.", "We often talk <b>about music</b> together.", "about の後ろには名詞がいる"),
      ("7文で終わる", "8〜10文を数えてから出す", "文の数が足りないと減点")]) +
 miss("友だちは1人にしぼる（one of your friends）。主語が He・She になる文が多いので、<b>動詞の s</b>（plays・helps・likes）を忘れない。"))

D6 = {"n": 6, "title": "英作文（友だちについて8〜10文で）", "pt": "", "head": HEAD, "qs": [q1]}
