# -*- coding: utf-8 -*-
from ek import *   # noqa
U, FIELD = '大問4', '英語'
T = '2023 英語《学校選択》 類題プリント　大問4'
SUB = '本番 学校選択 大問4（2つのうちどちらがよいか＋理由の英作文 40語以上50語程度）と同じ型'
BSUB = '大問4（10点）。時間のめやす 12分'

KATA = tbl([['順番', '書くこと', '使える表現'], ['① 意見', 'どちらがよいか', 'I prefer A. / I think A is better than B.'], ['② 理由1', '1つ目の理由', 'First, ～. / One reason is that ～.'], ['③ 理由2・例', '2つ目の理由・具体例', 'Second, ～. / For example, ～.'], ['④ まとめ', '意見をもう一度', 'So, I prefer A.']])

A = [
    ('問1', '「A のほうが好き」の1文目', [
        ('「私は海の近くに住むほうが好きです。」を prefer を使って書きなさい。', 10),
        ('「私は，都会に住むほうがいなかに住むよりよいと思います。」を英語で書きなさい。', 10)],
     [('I prefer living near the sea.', '<p>prefer ～ing「～するほうが好き」。</p>' + KATA), ('I think living in a city is better than living in the countryside.', '<p>A is better than B。</p>')],
     '1文目で「どちらか」をはっきり書く'),
    ('問2', '理由を具体的に2つ', [
        ('「いなかに住むほうがよい」理由を First, Second, を使って2文で書きなさい。', 16),
        ('「都会に住むほうがよい」理由を2文で書きなさい。', 16)],
     [('（例）First, the air is clean. Second, we can enjoy nature in every season.', ''), ('（例）First, there are many shops and hospitals. Second, it is easy to go anywhere by train.', '')],
     '理由は「自分にとって何がよいか」を具体的に'),
    ('問3', '語数・見直し', [
        ('次の文の語数を数えなさい（符号は数えない）。<br>I prefer living in the countryside because I like nature.', 6),
        ('まちがいを直しなさい。<br>There is many trees. I enjoy to walk in the forest.', 10)],
     [('10語', ''), ('is → are、to walk → walking', '<p>trees（複数）→ are。enjoy ～ing。</p>')],
     '語数・単数複数・enjoy ～ing を見直す'),
]

B = [
    ('次の英文を読んで，下線部の質問に対するあなたの考えを，その理由が伝わるように，〔記入上の注意〕に従って 40 語以上 50 語程度の英語で書きなさい。（10点）'
     + box('Where to live is an important question for everyone. Some people like living in a big city because it is convenient. Other people like living in the countryside because they can enjoy a quiet life. <u>Which do you prefer, living in a big city or in the countryside?</u>')
     + box('〔記入上の注意〕① 解答欄の下線の上に1語ずつ書きなさい。符号（, . ? ! など）は語数に含めません。<br>② 英文の数は問いません。'), 40, '2つのうちどちらがよいか',
     '（例）I prefer living in the countryside. First, the air is clean and I can enjoy nature in every season. Second, people know each other well, so they help each other when they have problems. I want to live a quiet life with my family there.（45語）',
     [('型にあてはめる', flow(['① 意見 I prefer ～', '② 理由1 First, ～', '③ 理由2 Second, ～', '④ まとめ・願い'])),
      ('理由のヒント', tbl([['大都会がよい', 'いなかがよい'], ['店・病院が多い（many shops and hospitals）', '空気がきれい（the air is clean）'], ['電車やバスが便利（convenient）', '自然を楽しめる（enjoy nature）'], ['仕事・学校を選べる', '近所の人と助け合える（help each other）']])),
      ('書いたら確かめる', '<p>40〜50語か／意見 → 理由2つ になっているか／三単現の s・単数複数・つづり。</p>')],
     ['「便利だから」だけでは弱い。何が・どう便利かを具体的に']),
]
