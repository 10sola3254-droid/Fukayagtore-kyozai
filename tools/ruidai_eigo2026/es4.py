# -*- coding: utf-8 -*-
from ek import *   # noqa
U, FIELD = '大問4', '英語'
T = '2026 英語《学校選択》 類題プリント　大問4'
SUB = '本番 学校選択 大問4（意見と理由の英作文 40語以上50語程度）と同じ型'
BSUB = '大問4（10点）。時間のめやす 12分'

KATA = tbl([['順番', '書くこと', '使える表現'], ['① 意見', '賛成・反対／どちらがよいか', 'I think (that) ～. / I agree with ～.'], ['② 理由1', '1つ目の理由', 'First, ～. / One reason is that ～.'], ['③ 理由2', '2つ目の理由・具体例', 'Second, ～. / For example, ～.'], ['④ まとめ', '意見をもう一度', 'So, I think ～.']])

A = [
    ('問1', '意見の1文目', [
        ('「生徒が教室をそうじするのはよいことだと思います。」を英語で書きなさい。', 10),
        ('「私は，学校に制服は必要ないと思います。」を英語で書きなさい。', 10)],
     [('I think (that) it is good for students to clean their classrooms.', '<p>it is good for 人 to 〜「人が〜するのはよい」。</p>' + KATA), ('I don\'t think (that) we need school uniforms.', '<p>「〜ないと思う」は I don\'t think 〜 が自然。</p>')],
     '1文目で「意見」をはっきり書く'),
    ('問2', '理由を2つ書く', [
        ('「生徒が教室をそうじする」ことに賛成の理由を，First, Second, を使って2文で書きなさい。', 16),
        ('「学校で昼食を自分で選べる」ことに賛成の理由を2文で書きなさい。', 16)],
     [('（例）First, we can learn to take care of the things we use. Second, we can work together with our classmates.', ''), ('（例）First, we can eat food that we like. Second, we can choose the amount of food we need.', '')],
     '理由は「自分たちにとって何がよいか」を具体的に'),
    ('問3', '語数を数える・見直す', [
        ('次の文の語数を数えなさい（符号は数えない）。<br>I think it\'s important for students to clean their school.', 6),
        ('次の文のまちがいを直しなさい。<br>My school have many students. I enjoy to clean with my friends.', 10)],
     [('10語', '<p>it\'s は1語として数える。</p>'), ('have → has、to clean → cleaning', '<p>主語 My school（単数）→ has。enjoy のあとは 〜ing。</p>')],
     '書いたら「語数」「三単現の s」「enjoy ～ing」などを見直す'),
]

B = [
    ('次の英文を読んで，下線部の質問に対するあなたの考えを，その理由が伝わるように，〔記入上の注意〕に従って 40 語以上 50 語程度の英語で書きなさい。（10点）'
     + box('In Japan, many junior high school students eat the same school lunch in their classrooms. In some other countries, students go to a school cafeteria and choose the food they want to eat. <u>Which do you think is better for students?</u>')
     + box('〔記入上の注意〕① 解答欄の下線の上に1語ずつ書きなさい。符号（, . ? ! など）は語数に含めません。<br>② 英文の数は問いません。')
     , 40, '意見と理由の英作文',
     '（例）I think eating the same school lunch in the classroom is better. First, school lunch is good for our health because it has many kinds of vegetables. Second, we can enjoy talking with our classmates while we eat. Eating together makes our class better.（44語）',
     [('型にあてはめる', flow(['① 意見 I think ～', '② 理由1 First, ～', '③ 理由2 Second, ～', '④ まとめ'])), ('理由のヒント', tbl([['同じ給食がよい', '食堂で選ぶのがよい'], ['栄養のバランスがよい（good for our health）', '好きなものを食べられる（eat what we like）'], ['友だちと話しながら食べられる', '食べる量を選べる（choose the amount）'], ['苦手なものも食べられるようになる', '食べ残しが減る（less food waste）']])),
      ('書いたら確かめる', '<p>40〜50語か／意見 → 理由2つ になっているか／三単現の s・時制・つづり。</p>')], ['理由が「おいしいから」だけだと伝わりにくい。だれにとって何がよいかを書く']),
]
