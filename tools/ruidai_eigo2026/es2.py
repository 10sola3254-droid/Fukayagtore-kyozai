# -*- coding: utf-8 -*-
from ek import *   # noqa
import e4
U, FIELD = '大問2', '英語'
T = '2026 英語《学校選択》 類題プリント　大問2'
SUB = '本番 学校選択 大問2（会話文 1〜4：語句補充・指示語・内容・並べかえ・英問英答・内容一致・会話の英作文）問1〜問8 と同じ型'
BSUB = '大問2 全8問（28点）。時間のめやす 15分'

A = [
    ('問1', '日本語に合う3語を入れる（関係代名詞）', [
        ('「それは多くの人が使う公園です。」<br>It is a park（　　　　　　）use.', 8),
        ('「これは私が昨日買った本です。」<br>This is（　　　　　　）yesterday.', 8)],
     [('which many people', '<p>名詞 park ＋ which（that）＋ 主語 ＋ 動詞。</p>'), ('the book I bought', '<p>the book (that) I bought。that を省略すると3語。</p>')],
     '名詞のあとに「which / that ＋ 主語 ＋ 動詞」で説明を足す'),
] + e4.A[:2] + [e4.A[4], e4.A[5]] + [
    ('問6', '英問英答（本文から答える）', [
        ('本文：<i>We clean the beach every month because a lot of trash comes from the sea.</i><br>Q: Why do they clean the beach every month?', 10),
        ('本文：<i>The staff move bikes by truck to the places that need them.</i><br>Q: How do the staff move bikes?', 8)],
     [('Because a lot of trash comes from the sea.', '<p>Why → Because ＋ 本文の理由。</p>'), ('They move them by truck.', '<p>How → 方法（by truck）。主語は They。</p>')],
     'Why → Because 〜 ／ How → 方法。主語を代名詞にして文で答える'),
    ('問7', '本文全体と合う英文を選ぶ', [
        ('本文：<i>Ken has visited Kyoto twice. He wants to go there again.</i><br>Ken ' + ch('has never been to Kyoto.', 'wants to visit Kyoto again.', cols=1), 4),
        ('本文：<i>The museum is closed on Mondays, so we went there on Tuesday.</i><br>They visited the museum ' + ch('on Monday.', 'on Tuesday.', cols=1), 4)],
     [('イ', ''), ('イ', '')],
     '選択肢の「人・時・回数」を本文と照らす'),
    e4.A[6],
]
# 番号をつけなおす
A = [('問%d' % (i + 1),) + tuple(a[1:]) for i, a in enumerate(A)]

P1 = talk([('Aoi', 'I used a shared bicycle in Kawagoe with my sister last Sunday.'), ('Sota', 'A shared bicycle? What is that?'), ('Aoi', '①<u>It is a bicycle（　　　　　　　）use together.</u> You can rent it at one * port and return it at another port. Have you ever used ②<u>this service</u>?'), ('Sota', 'No, I haven\'t. How do you rent a bicycle?'), ('Aoi', 'First, you need an app on your smartphone. Then you choose a port near you and pay with the app. The lock opens * automatically.'), ('Emma', 'That sounds easy. Where did you go?'), ('Aoi', 'We visited some old streets and a famous temple. We also ate sweet potato ice cream.')], e4.N1)
P2 = e4.P2.replace('②<u>the same thing</u>', '③<u>the same thing</u>')
P3 = talk([('Emma', 'I want to try one. But is it safe to ride a bicycle in a city?'), ('Sota', 'Some streets have bicycle * lanes. They are painted blue, so cars and bicycles can go * separately.'), ('Aoi', 'That\'s right. My town made more bicycle lanes last year. Many people say that the lanes〔 easier / made / have / riding / bicycles 〕. My grandfather also started to ride a bicycle to the hospital.'), ('Emma', 'Bicycles are not just for getting around. They are good for our health, too.'), ('Sota', 'That\'s true.')], e4.N3)
HD = e4.HD
BPRE = ['<p>次の 1〜4 は，中学生の Aoi，Sota と留学生の Emma の shared bicycle（シェアサイクル）についての会話です。これらを読んで，問1〜問8に答えなさい。（28点）</p>' + HD(1, 'One day, Aoi, Sota, and Emma are talking in the classroom.') + P1,
        HD(2, 'The students continue talking.') + P2, HD(3, 'Aoi talks about her town.') + P3, HD(4, 'The students talk about the problems of shared bicycles.') + e4.P4]
BPRE_ANS = ['<p><b>本文（もう一度）</b></p>' + HD(1, '') + P1, HD(2, '') + P2, HD(3, '') + P3, HD(4, '') + e4.P4]

B = [
    ('下線部①が「それは多くの人がいっしょに使える自転車です。」という意味になるように，（　　）に適切な3語の英語を書きなさい。（4点）', 8, '3語の英語', 'which many people（that many people も○）',
     [('a bicycle を後ろから説明する', '<p>It is a bicycle ＋ <b class="r">which many people</b> ＋ can use together.</p>')], ['can は空欄のあとにあるので入れない']),
    ('下線部②<u>this service</u> のさすものとして最も適切なものを，次のア〜エの中から一つ選び，その記号を書きなさい。（3点）' + e4.B[0][0].split('（3点）')[1], 4, '指示語', 'ウ', e4.B[0][4], []),
    ('下線部③<u>the same thing</u> のさす内容を，日本語で書きなさい。（4点）', 12, '同じこと', e4.B[1][3], e4.B[1][4], e4.B[1][5]),
    ('〔　　〕内のすべての語を，本文の流れに合うように，正しい順序に並べかえて書きなさい。（4点）', 8, '並べかえ', e4.B[4][3], e4.B[4][4], e4.B[4][5]),
    ('本文 3 の内容と合うものを，次のア〜エの中から一つ選び，その記号を書きなさい。（3点）'
     + ch('Bicycle lanes are painted blue so that cars can go faster.', 'Aoi\'s town made more bicycle lanes last year.', 'Emma thinks bicycles are only for getting around.', 'Aoi\'s grandfather stopped riding a bicycle.', cols=1), 4, '内容一致（本文3）', 'イ',
     [('本文3と比べる', '<p>Aoi: My town made more bicycle lanes last year. → イ。ア：車を速くするためではない。ウ：not just for getting around。エ：started to ride。</p>')], []),
    ('本文 4 の内容に関する次の質問に，英語で答えなさい。（4点）<br>How do some companies make people return bicycles to ports with few bicycles?', 10, '英問英答', '（例）They give points to the people（who return bicycles there）.',
     [('本文4：Some companies also give points to people who return bicycles to ports with few bicycles.', '<p>How（どうやって）→ 方法：ポイントをあげる。主語 They で文にする。</p>')], ['By giving points. も○']),
    ('本文 1〜4 の内容と合うように，次の (1)，(2) の英語に続く最も適切なものを，ア〜エの中から一つずつ選び，その記号を書きなさい。（各3点）<br>(1) Aoi says that'
     + ch('she rode a shared bicycle to the station every day.', 'her sister said riding a shared bicycle was faster than taking a bus.', 'shared bicycles are not good for the environment.', 'she bought a new bicycle last Sunday.', cols=1)
     + '(2) The students learned that' + ch('people can ride shared bicycles for free every day.', 'leaving bicycles in places that are not ports can be a problem.', 'there are no shared bicycles in Emma\'s country.', 'staff members ride the bicycles to the ports at night.', cols=1), 4, '内容一致（全体）', '(1) イ　(2) イ',
     [('(1) 本文2', '<p>My sister said it was faster than taking a bus.</p>'), ('(2) 本文4', '<p>Some people leave the bicycles in places that are not ports. Then the bicycles get in the way … → 問題になる。</p>')], []),
    ('次は，後日の Emma と Sota の会話です。自然な会話になるように，（　　）に適切な3語以上の英語を書きなさい。（4点）' + e4.B[6][0].split('（4点）')[1], 8, '会話の英作文', e4.B[6][3], e4.B[6][4], e4.B[6][5]),
]
