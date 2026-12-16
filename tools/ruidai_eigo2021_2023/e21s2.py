# -*- coding: utf-8 -*-
from ek import *   # noqa
import e21g4 as G
U, FIELD = '大問2', '英語'
T = '2021 英語《学校選択》 類題プリント　大問2'
SUB = '本番 学校選択 大問2（ビデオ通話と授業での発表：3語・理由・空欄の文・英問英答・グラフの並べかえ・内容一致・会話の空欄）と同じ型'
BSUB = '大問2 全7問（28点）。時間のめやす 20分'

A = [
    ('問1', 'have been to ～（～へ行ったことがある）', [
        ('「私は2回沖縄に行ったことがあります。」<br>I（　　　）Okinawa twice.（3語）', 6),
        ('「兄は一度も外国へ行ったことがありません。」<br>My brother（　　　）abroad.（3語）', 6)],
     [('have been to', '<p>have been to ＋ 場所「～へ行ったことがある」。</p>'), ('has never been', '<p>主語が My brother なので has。abroad の前は to がいらない。</p>')],
     'have（has）been to ～。主語が3人称単数なら has'),
    ('問2', 'so のうしろは「結果」：空欄に入る文を選ぶ', [
        ('It rained a lot, so（　）.　ア we went swimming　イ the game was stopped　ウ it was sunny', 4),
        ('Many houses have heaters now, so（　）.　ア people feel cold　イ people don\'t need fireplaces　ウ winter is short', 4)],
     [('イ', '<p>雨がたくさんふった → だから試合が中止された。</p>'), ('イ', '<p>ヒーターがある → だから暖炉がいらない。</p>')],
     'so の前＝理由，うしろ＝結果'),
    ('問3', '比べる文の並べかえ（more ＋ 名詞 ＋ than）', [
        ('〔 more / than / books / I / has / Ken 〕「ケンは私より多くの本を持っている。」', 6),
        ('〔 than / more / students / Class A / has / Class B 〕「A組はB組より生徒が多い。」', 6)],
     [('Ken has more books than I（do）', '<p>主語 → 動詞 → more ＋ 名詞 → than ～。</p>'), ('Class A has more students than Class B', '<p>than のあとは比べる相手。</p>')],
     '主語 → 動詞 → more ＋ 名詞 → than ＋ 相手'),
    ('問4', '英問英答（want 人 to ～ の質問）', [
        ('本文：<i>I want you to remember that kindness is important.</i><br>Q: What does the writer want us to remember?', 8),
        ('本文：<i>My mother told me to clean my room.</i><br>Q: What did the writer\'s mother tell the writer to do?', 8)],
     [('The writer wants us to remember that kindness is important.', '<p>質問の形をそのまま使って答える。</p>'), ('She told the writer to clean the writer\'s room.', '<p>To clean his（her）room. でもよい。</p>')],
     '質問の動詞・形をそのまま使って答える'),
]

TALK1 = talk([
    ('Lucy', 'Hi, Ken! How is the weather in your town? It\'s very hot here.'),
    ('Ken', 'It\'s cold. It snowed this morning!'),
    ('Lucy', 'Snow! I have never seen it. My father（　　　）many countries before, but he has never seen snow, either.'),
    ('Ken', 'Really? I\'ll send you some pictures of the snow later.'),
])
SPEECH3 = psg('''
Lucy also told me about summer in her school. It is very hot there, so students open the windows to keep their classrooms cool. Now, many schools in Australia have air conditioners, so【 A 】in summer. When we learn about other cultures, I want you to remember that each country has its own reasons for its ways of life.
''', [('air conditioner', 'エアコン')])
SPEECH4 = psg('''
Look at this graph. It shows the number of foreign students who came to our city last year. Students from Asia were the largest group. Well,〔 than / more / from / students / Europe / North America / from 〕came to our city. I want to talk with them and learn about their cultures.
''')
BPRE = ['<p>中学生の Ken が，オーストラリアの友だち Lucy とビデオ通話で話しています（①）。②〜④は，そのあと Ken が英語の授業で発表したものです。これを読んで，問1〜問7に答えなさい。（28点）</p><p><b>①</b></p>' + TALK1,
        '<p><b>②</b></p>' + G.SPEECH2 + '<p><b>③</b></p>' + SPEECH3,
        '<p><b>④</b></p>' + SPEECH4 + G.GRAPH.replace('①', 'アジア').replace('②', '北アメリカ').replace('③', 'ヨーロッパ').replace('<span style="width:10mm">', '<span style="display:inline-block;width:20mm">')]
BPRE_ANS = ['<p><b>本文（もう一度）</b></p>' + TALK1, G.SPEECH2 + SPEECH3, SPEECH4]

B = [
    ('下線部が「今までに，父は多くの国に行ったことがあります。」という意味になるように，（　）に適切な3語の英語を書きなさい。（3点）<br>My father（　　　　）many countries before.', 4, '3語', 'has been to',
     [('「行ったことがある」', flow(['My father', 'has', 'been', 'to', 'many countries']) + '<p>主語が My father（3人称単数）→ has。</p>')], ['× have been to → 主語が My father なので has', '× has gone to → 「行ってしまった（今いない）」の意味になる']),
    ('本文②で，Ken は，自分たちで教室をそうじすることがよいのはなぜだと述べていますか。日本語で書きなさい。（4点）', 10, '理由（日本語）', '毎日使うものを大切にすることを学ぶから。',
     [('because のうしろ', '<p>... because <b class="r">we learn to take care of the things we use every day</b>.</p>')], ['文の終わりは「～から」']),
    ('空欄 A にあてはまる最も適切なものを，次のア〜エの中から一つ選びなさい。（3点）' + ch('a lot of people visit Australia', 'you can enjoy swimming', 'students don\'t need to open the windows', 'it snows a lot', cols=2), 0, '空欄の文', 'ウ',
     [('so の前とうしろ', '<p>前：今は多くの学校にエアコンがある → だから夏に<b class="r">窓を開ける必要がない</b>。前の文「窓を開けて教室をすずしくする」とつながる。</p>')], ['イ：泳ぐ話はしていない']),
    ('本文③の内容に関する次の質問に，英語で答えなさい。（4点）<br>What does Ken want his classmates to remember when they learn about other cultures?', 10, '英問英答', 'He wants them to remember that each country has its own reasons for its ways of life.',
     [('I want you to remember の所', '<p>I want you to remember that <b class="r">each country has its own reasons for its ways of life</b>.</p>'), ('答えの形', '<p>Ken → He，his classmates → them。He wants them to remember that ～.</p>')], ['× I want you to … → 主語を He に，you を them にかえる']),
    ('次は，本文④で述べられているグラフです。本文④の〔　〕内のすべての語句を，本文の流れとグラフに合うように，正しい順序に並べかえて書きなさい。（4点）<br>Well,〔 than / more / from / students / Europe / North America / from 〕came to our city.', 6, 'グラフ＋並べかえ', 'more students from North America than from Europe',
     [('グラフで比べる', '<p>北アメリカ 25人 ＞ ヨーロッパ 15人 → 北アメリカの方が<b>多い</b>。</p>'), ('型', flow(['more students', 'from North America', 'than', 'from Europe', 'came to our city']))], ['× more students from Europe than from North America → グラフと逆']),
    ('本文①〜④の会話と発表の内容と合うように，次の (1)，(2) の英語に続く最も適切なものを，ア〜エの中から一つずつ選びなさい。（各3点）<br>(1) Lucy'
     + ch('has seen snow many times.', 'has never seen snow.', 'will send Ken some pictures.', 'lives in a cold town.', cols=2)
     + '(2) In Lucy\'s school,' + ch('students clean their classrooms.', 'cleaning staff clean the classrooms.', 'students don\'t wear hats.', 'there are no windows.', cols=2), 0, '内容一致（2つ）', '(1) イ　(2) イ',
     [('(1)', '<p>①：Snow! <b class="r">I have never seen it.</b> → イ。写真を送るのは Ken（ウ×），Lucy の町はとても暑い（エ×）。</p>'), ('(2)', '<p>②：In her school, <b class="r">cleaning staff clean the classrooms</b>. → イ。</p>')], ['本文にない内容は ○ にしない']),
    ('次は，後日の Ken と Lucy の会話です。自然な会話になるように，（　）に適切な3語の英語を書きなさい。（4点）'
     + box('Ken: Did you get the pictures?<br>Lucy: Yes! They were beautiful. I\'ve never seen snow, so I want to（　　　　）someday.<br>Ken: Then, please come to my town in winter!'), 6, '会話の空欄（3語）', 'see it myself（see real snow なども可）',
     [('うしろの返事を見る', '<p>Ken「では冬にぼくの町においでよ」→ Lucy は「いつか自分で（本物の雪を）見たい」。</p>'), ('型', flow(['want to', 'see', 'real', 'snow']) + '<p>see(1) real(2) snow(3)。</p>')], ['× go to Japan（3語だが，「雪を見たことがないので」とつながりが弱い）']),
]
