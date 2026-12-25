# -*- coding: utf-8 -*-
from common import *

HEAD = howto("この大問の解き方", "8〜10文は長く見えるが、<b>型</b>にあてはめれば書ける。むずかしい単語は使わず、<b>自分が正しく書ける文</b>だけで組み立てる。")

q1 = qcard(6, "英作文", "", "だれか → どんな人 → 理由・思い出 → まとめ",
 prob("次の英語の質問に対するあなた自身の考えや意見を8文から10文で英作文しなさい。解答欄は10行ありますが、1文ごとに改行する必要はありません。<br><b>Write about your favorite person.</b>") +
 askline("指示：<b>あなたのいちばん好きな人について書きなさい。</b>　家族・先生・スポーツ選手など、人を1人決め、「どんな人か」「なぜ好きか」を書く。") +
 kata(["① だれか（2文）　My favorite person is ___人___. ／ He（She）is ___何をしている人___.",
       "② どんな人（3文）　He（She）is ___性格___. ／ He（She）is good at ___得意なこと___. ／ ___くわしく___.",
       "③ 理由・思い出（3文）　I like him（her）because ___理由___. ／ ___思い出___. ／ ___気持ち___.",
       "④ まとめ（1文）　I want to be a person like him（her）."], cap="この形で書ける（型）― 合計9文") +
 touan("答えの例（9文）", "My favorite person is my grandmother. She lives near my house. She is kind and always smiling. She is good at cooking. "
       "Her curry is the best in the world. I like her because she always listens to me. When I was sad, she talked with me for a long time. I felt happy after that. I want to be a person like her.") +
 note("訳：私のいちばん好きな人は祖母です。祖母は私の家の近くに住んでいます。親切で、いつもにこにこしています。料理が得意です。"
      "祖母のカレーは世界一です。いつも私の話を聞いてくれるので、祖母が好きです。私が悲しかったとき、長い時間いっしょに話してくれました。そのあと、うれしい気持ちになりました。私は祖母のような人になりたいです。") +
 tbl(["人", "英語", "読み方"], [["祖父", "grandfather", "グ<b>ラ</b>ンドファーザァ"], ["祖母", "grandmother", "グ<b>ラ</b>ンドマザァ"], ["先生", "teacher", "<b>ティ</b>ーチャァ"],
                              ["選手", "player", "プ<b>レ</b>イァ"], ["歌手", "singer", "<b>スィ</b>ンガァ"], ["作家", "writer", "<b>ラ</b>イタァ"]]) +
 gen([("She cook very well.", "She <b>cooks</b> very well.", "主語が He・She のときは動詞に s"),
      ("I like she.", "I like <b>her</b>.", "動詞の後ろは her・him"),
      ("I want to be like a person her.", "I want to be a person <b>like her</b>.", "like ～ ＝ ～のような"),
      ("7文で終わる", "8〜10文を数えてから出す", "文の数が足りないと減点")]) +
 miss("人は1人にしぼる。主語が He・She になる文が多いので、<b>動詞の s</b>（lives・listens・plays）と、he – his – him ／ she – her – her の使い分けに気をつける。"))

D6 = {"n": 6, "title": "英作文（好きな人について8〜10文で）", "pt": "", "head": HEAD, "qs": [q1]}
