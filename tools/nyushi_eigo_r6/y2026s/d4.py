# -*- coding: utf-8 -*-
from core import *

ASK4 = asklist([
    (1, "生徒が学校をそうじすることを、どう思うか（40語以上50語程度）", "立場＋理由2つを型に入れる"),
])

W4 = words([
    ("clean", "クリーン", "そうじする"), ("classroom", "クラスルーム", "教室"), ("hallway", "ホールウェイ", "ろうか"),
    ("cleaning staff", "クリーニング スタッフ", "そうじの係の人"), ("don't have to ～", "ドウント ハフトゥ", "～しなくてよい"), ("take care of ～", "テイク ケア オヴ", "～を大切にする"),
    ("work together", "ワーク トゥゲザァ", "協力する"), ("learn to ～", "ラーン トゥ", "～できるようになる"), ("study time", "スタディ タイム", "勉強の時間"),
    ("useful", "ユースフル", "役に立つ"),
])

P4 = passage("問題の英文",
 sl("When people from other countries / visit Japanese schools, / they are often surprised / to learn / that students clean their classrooms or hallways.", "ほかの国から来た人々が / 日本の学校を訪れると、 / よくおどろきます / 知って / 生徒が教室やろうかをそうじすることを。") +
 sl("In some countries, / schools have cleaning staff / and students don't have to clean.", "いくつかの国では、 / 学校にそうじの係の人がいて / 生徒はそうじしなくてよいのです。") +
 sl("[[1:What do you think / about this?]]", "あなたはどう思いますか / このことについて。"))

q1 = qcard(1, "大問4", "10点", "自分の考えを40語以上50語程度で書く",
 prob("下線部の質問（What do you think about this?）に対するあなたの考えを、その理由が伝わるように、40語以上50語程度の英語で書きなさい。符号（, . ? ! など）は語数に含めません。英文の数は問いません。") +
 askline("「生徒が学校をそうじすること」について、<b>自分の考え</b>と<b>理由</b>を40〜50語で。") +
 kata(["① I think ___it is good / it is not good___ for students to clean their schools.",
       "② First, ___理由1___ .　③ Second, ___理由2___ .",
       "④ So, I think ___①をもう一度___ ."],
      [("First, they can learn to take care of the places they use.", "第一に、自分たちが使う場所を大切にすることを学べます。〔よい〕"),
       ("Second, they can learn to work together with their friends.", "第二に、友達と協力することを学べます。〔よい〕"),
       ("First, students can use the time for studying.", "第一に、生徒はその時間を勉強に使えます。〔よくない〕"),
       ("Second, cleaning staff can clean the schools better.", "第二に、そうじの係の人のほうが上手にそうじできます。〔よくない〕")],
      note="立場は「理由を英語で2つ書ける方」を選ぶ。最初と最後に同じ意見を書くと、語数も足りる。") +
 steps([("立場を決める → 「よい」（書きやすいほう）。", chunks([("I think", "私は思う", 1), ("it is good", "よいと", 4), ("for students to clean their schools", "生徒が学校をそうじするのは", 2)])),
        "理由を日本語で2つメモ → ① 使う場所を大切にできる　② 友達と協力できる。",
        "型に入れて英語にし、語数を数える（40語に足りなければ、最後に So, I think … を足す）。"]) +
 touan("答え（例）　この形で書けば10点",
  "I think it is good for students to clean their schools. <span class='wc'>(11)</span> First, they can learn to take care of the places they use. <span class='wc'>(12)</span> "
  "Second, they can learn to work together with their friends. <span class='wc'>(10)</span> Cleaning also makes them feel good. <span class='wc'>(6)</span> "
  "So, I think students should clean their schools. <span class='wc'>(8)</span><br><span class='wc'>合計47語（40語以上50語程度）</span>") +
 gen([("I don't like cleaning.（好ききらいだけ）", "I think it is good / not good …", "「どう思うか」に答える"),
      ("理由が1つで30語", "理由を2つ", "First, ～. Second, ～. で40語をこえる"),
      ("for student to clean", "for students to clean", "生徒たち（複数）は s"),
      ("They can learn take care of", "They can learn to take care of", "learn のあとは to ＋ 動詞")]))

D4 = dict(n=4, title="英作文（自分の考えを書く）", pt="10点", head=ASK4 + W4 + P4, qs=[q1])
