# -*- coding: utf-8 -*-
from ek import *   # noqa
U, FIELD = '大問4', '英語'
T = '2021 英語《学校選択》 類題プリント　大問4'
SUB = '本番 学校選択 大問4（「～するべきか」への自分の考え＋理由の英作文 40語以上50語程度）と同じ型'
BSUB = '大問4（10点）。時間のめやす 12分'

KATA = tbl([['順番', '書くこと', '使える表現'], ['① 考え', '賛成か反対か', 'I think ～ should .... ／ I don\'t think so.'], ['② 理由1', 'いちばん言いたい理由', 'First, ～. ／ Because ～.'], ['③ 例', '具体的な場面', 'For example, ～.'], ['④ 理由2・まとめ', 'もう1つの理由', 'Second, ～. ／ So, ～.']])

A = [
    ('問1', '1文目：考えをはっきり書く', [
        ('「中学生はもっと本を読むべきだと思います。」を英語で書きなさい。', 10),
        ('「私はそうは思いません。」を英語で書きなさい。', 6)],
     [('I think junior high school students should read more books.', '<p>should ＋ 動詞の原形。more books「もっと多くの本」。</p>'), ('I don\'t think so.', '<p>反対のときの1文目。</p>')],
     'I think ＋ 主語 ＋ should ＋ 原形'),
    ('問2', '理由と例（First, ／ For example,）', [
        ('「まず，彼らは新しいことを学べます。」を First で始めて英語で書きなさい。', 10),
        ('「たとえば，お年寄りを手伝うと，彼らは喜ぶでしょう。」を英語で書きなさい。', 12)],
     [('First, they can learn new things.', '<p>can ＋ 原形。</p>'), ('For example, if we help old people, they will be happy.', '<p>if ～「もし～なら」のあとは現在形。</p>')],
     '理由のあとに具体例を1つ入れると語数も内容もふえる'),
    ('問3', '語数を数える・見直す', [
        ('次の文の語数を数えなさい（符号は数えない）。<br>I don\'t think so, because they are busy.', 6),
        ('まちがいを直しなさい。<br>Students should to do more volunteer activity.', 8)],
     [('8語', '<p>don\'t は1語と数える。</p>'), ('Students should do more volunteer activities.', '<p>should のあとに to はいらない。more のあとの数えられる名詞は複数形。</p>')],
     'should ＋ 原形（to なし）・複数形を見直す'),
]

BOXQ = box('Many towns have volunteer activities, such as cleaning parks, visiting nursing homes, and helping at local festivals. Some junior high school students join them, but others don\'t have time because of school and club activities. <u>Should junior high school students do more volunteer activities?</u>')
BPRE = ['<p>次の英文を読んで，問1に答えなさい。</p>' + BOXQ + box('〔記入上の注意〕① 解答欄の下線の上に1語ずつ書きなさい。符号（, . ? ! など）は語数に含めません。<br>② 英文の数は問いません。')]
BPRE_ANS = ['<p><b>英文（もう一度）</b></p>' + BOXQ]

B = [
    ('上の英文の下線部の質問に対するあなたの考えを，その理由が伝わるように，〔記入上の注意〕に従って 40 語以上 50 語程度の英語で書きなさい。（10点）', 40, '自分の考えと理由',
     '下の解答例（賛成・反対どちらでもよい）',
     [('型（① 考え → ② 理由1 → ③ 例 → ④ 理由2）', KATA),
      ('賛成の例', '<p>I think junior high school students should do more volunteer activities. First, they can learn how to help other people. For example, when they clean a park, people in the town will be happy. Second, they can talk with people of different ages and learn a lot.（47語）</p>'),
      ('反対の例', '<p>I don\'t think so. Junior high school students are very busy with studying and club activities. If they do more volunteer activities, they will not have enough time to study. I think they should do volunteer activities only on holidays when they have time.（44語）</p>'),
      ],
     ['見直し：40〜50語か／1文目で賛成か反対かがわかるか／should のあとは原形か', '× 賛成と反対の両方を書く → どちらか1つにしぼる', '「いいことだから」だけでは理由にならない。何ができるかを具体的に']),
]
