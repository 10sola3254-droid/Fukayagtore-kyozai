# -*- coding: utf-8 -*-
from ek import *   # noqa
U, FIELD = '大問4', '英語'
T = '2021 英語（学力検査）類題プリント　大問4'
SUB = '本番 大問4（海外の友だちとのビデオ通話・授業での発表：空欄・内容一致・理由・並べかえ・グラフ・自分の考え・会話の空欄）問1〜問8 と同じ型'
BSUB = '大問4 全8問（30点）。時間のめやす 20分'

A = [
    ('問1', 'How ～? の疑問文（天気・期間・値段）', [
        ('答えに合う質問をア〜ウから選びなさい。<br>A: How（　）? B: It\'s sunny today.　ア is the weather　イ much is it　ウ long is it', 4),
        ('答えに合う質問をア〜ウから選びなさい。<br>A: How（　）here? B: For three years.　ア is the weather　イ long have you lived　ウ old are you', 4)],
     [('ア', '<p>答えが天気 → How is the weather?</p>'), ('イ', '<p>答えが期間（For ～）→ How long have you lived here?</p>')],
     '答えを見て How のあとを決める（天気・期間・値段・年れい）'),
    ('問2', 'keep ／ make ＋ もの ＋ ようす（～を…にしておく）', [
        ('〔 keep / the room / to / open / the window 〕<br>We〔　　　　　〕cool.', 6),
        ('〔 his room / clean / made / he 〕<br>Yesterday〔　　　　〕.', 6)],
     [('open the window to keep the room', '<p>to keep ～ cool「～をすずしく保つために」。</p>'), ('he made his room clean', '<p>make ＋ もの ＋ ようす「～を…にする」。</p>')],
     'keep（make）＋ もの ＋ ようすの語（cool・clean・warm）'),
    ('問3', '賛成か反対か ＋ 理由（2文以上）', [
        ('「朝ごはんは毎日食べるべきだ。」に賛成か反対かを英語1文で書き，理由を1文書きなさい。', 12),
        ('「本を読むのはテレビを見るよりよい。」に賛成か反対かを書き，理由を1文書きなさい。', 12)],
     [('（例）I agree. We need energy to study in the morning.', '<p>1文目は I agree.／I disagree. で始めるとよい。</p>'), ('（例）I agree. We can learn many new words from books.', '<p>2文目で理由。because でつないでもよい。</p>')],
     '1文目＝I agree. ／ I disagree.　2文目＝理由'),
    ('問4', '会話の（　）に3語以上（答えから質問を考える）', [
        ('A: I went to Kyoto.（　　　　）?　B: Yes, it was a lot of fun.', 6),
        ('A: I made a cake.（　　　　）?　B: Yes. It was delicious!', 6)],
     [('Did you enjoy it（Was it fun なども可）', '<p>Yes で答えている → Did ～? / Was ～? の質問。</p>'), ('Did you eat it（Did you like it なども可）', '<p>Did(1) you(2) eat(3) it(4)。</p>')],
     'Yes / No で答えている → Do（Did）・Is（Was）で始める'),
]

TALK1 = talk([
    ('Lucy', 'Hi, Ken! How【 A 】in your town? It\'s very hot here.'),
    ('Ken', 'It\'s cold. It snowed this morning!'),
    ('Lucy', 'Snow! In Australia, December is summer, so we go to the beach at Christmas.'),
    ('Ken', 'Wow, that\'s interesting.'),
    ('Lucy', 'I have never seen snow. Please send me some pictures of the snow later.'),
], [('Australia', 'オーストラリア')])
SPEECH2 = psg('''
Last week, I talked with Lucy, my friend in Australia. She was surprised to hear that we clean our classrooms by ourselves. In her school, cleaning staff clean the classrooms. I think cleaning by ourselves is good, because we learn to take care of the things we use every day.
''', [('cleaning staff', 'そうじをする職員')])
SPEECH3 = psg('''
Lucy also told me about summer in her school. It is very hot there, so students〔 open / to / the windows / keep / their classrooms 〕cool. Students also wear hats when they play outside. In Japan, many students don\'t wear hats at school. I think wearing hats is a good idea in summer.
''')
GRAPH = ('<div style="margin:1.5mm 0 1mm 3mm"><b>グラフ　わたしたちの市に来た留学生の数（地域別）</b>'
         + ''.join('<div style="display:flex;align-items:center;gap:2mm;margin:1mm 0"><span style="width:10mm">%s</span><span style="display:inline-block;height:5mm;width:%dmm;background:#90caf9;border:1px solid #1565c0"></span><span>%d人</span></div>' % (k, w, n)
                   for k, w, n in (('①', 80, 40), ('②', 50, 25), ('③', 30, 15))) + '</div>')
SPEECH4 = psg('''
Look at this graph. It shows the number of foreign students who came to our city last year. Students from Asia were the largest group. The number of students from Europe was smaller than the number of students from North America. I want to talk with them and learn about their cultures. Some people say, "<u>The best way to learn about foreign cultures is to talk with people from other countries.</u>"
''')
BPRE = ['<p>中学生の Ken が，オーストラリアの友だち Lucy とビデオ通話で話しています（①）。②〜④は，そのあと Ken が英語の授業で発表したものです。これを読んで，問1〜問8に答えなさい。（30点）</p><p><b>①</b></p>' + TALK1,
        '<p><b>②</b></p>' + SPEECH2 + '<p><b>③</b></p>' + SPEECH3,
        '<p><b>④</b></p>' + SPEECH4 + GRAPH]
BPRE_ANS = ['<p><b>本文（もう一度）</b></p>' + TALK1, SPEECH2 + SPEECH3, SPEECH4 + GRAPH]

B = [
    ('空欄 A にあてはまる最も適切なものを，次のア〜エの中から一つ選びなさい。（3点）' + ch('is the weather', 'do you like it', 'long have you lived', 'much is this book', cols=4), 0, '空欄の語句', 'ア',
     [('答えの文を見る', '<p>Ken の答え「寒いよ。けさ雪がふった」＝<b>天気</b> → How <b class="r">is the weather</b> in your town?</p>')], ['ウ「どのくらい住んでいるか」なら答えは期間（For ～）']),
    ('本文①の内容と合うように，次の英語に続く最も適切なものを，ア〜エの中から一つ選びなさい。（4点）<br>Lucy wants Ken'
     + ch('to come to Australia at Christmas.', 'to send her some pictures of the snow.', 'to go to the beach with her.', 'to tell her about summer in Japan.', cols=2), 0, '内容一致', 'イ',
     [('Lucy の最後の発言', '<p>Please <b class="r">send me some pictures of the snow</b> later. → want 人 to ～ の形にすると to send her some pictures of the snow。</p>')], ['ウ：ビーチへ行くのは Lucy たち']),
    ('本文②で，Ken は，自分たちで教室をそうじすることがよいのはなぜだと述べていますか。日本語で書きなさい。（4点）', 10, '理由（日本語）', '毎日使うものを大切にすることを学ぶから。',
     [('because のうしろ', '<p>... because <b class="r">we learn to take care of the things we use every day</b>.</p>'), ('日本語にする', '<p>take care of ～「～を大切にする」。the things we use every day「毎日使うもの」。</p>')], ['文の終わりは「～から」']),
    ('〔 open / to / the windows / keep / their classrooms 〕内のすべての語句を，本文の流れに合うように，正しい順序に並べかえて書きなさい。（4点）<br>It is very hot there, so students〔　　　　　　〕cool.', 4, '並べかえ', 'open the windows to keep their classrooms',
     [('動詞 → 目的 の順', flow(['students', 'open the windows（窓を開ける）', 'to keep（保つために）', 'their classrooms', 'cool（すずしく）']) + '<p>keep ＋ もの ＋ ようす「～を…に保つ」。</p>')],
     ['× keep the windows to open → cool なのは教室', '× to keep cool their classrooms → keep ＋ もの ＋ cool の順']),
    ('本文③の内容と合うものを，次のア〜エの中から一つ選びなさい。（4点）'
     + ch('Lucy\'s school is cold in summer.', 'Students in Lucy\'s school wear hats when they play outside.', 'Many students in Japan wear hats at school.', 'Ken doesn\'t like wearing hats.', cols=2), 0, '内容一致', 'イ',
     [('1つずつ比べる', tbl([['', '本文', '○×'], ['ア', 'It is very hot there', '×'], ['イ', 'Students also wear hats when they play outside.', '○'], ['ウ', 'many students don\'t wear hats', '×'], ['エ', 'wearing hats is a good idea', '×']]))], ['ウは not を見落とすと ○ にしてしまう']),
    ('本文④の内容と合うように，グラフの ①〜③ にあてはまるものを，次のア〜ウの中から一つずつ選びなさい。なお，同じ記号を2度以上使うことはありません。（3点）' + ch('アジア', 'ヨーロッパ', '北アメリカ', cols=3), 0, 'グラフ', '① ア　② ウ　③ イ',
     [('本文の比べる文', tbl([['本文', 'わかること'], ['Students from Asia were the largest group.', 'アジア＝いちばん多い → ①'], ['Europe was smaller than North America', 'ヨーロッパ＜北アメリカ → ② 北アメリカ，③ ヨーロッパ']]))],
     ['smaller than ～「～より少ない」を逆に読まない']),
    ('下線部について，あなたの考えを2文以上の英語で書きなさい。1文目は，賛成か反対かを書きなさい。2文目以降は，その理由が伝わるように書きなさい。（4点）', 18, '自分の考え（2文以上）',
     '（例）I agree. We can learn things that are not written in books when we talk with them.',
     [('1文目', '<p>I agree.（賛成）／ I disagree.（反対）</p>'), ('2文目：理由', tbl([['立場', '理由の例'], ['賛成', 'We can ask questions and learn many things from them.'], ['反対', 'We can also learn a lot from books and the internet.']]))],
     ['× I agree with（ここで終わる）→ I agree. だけでよい', '理由が1文目と同じことのくり返しにならないように']),
    ('次は，後日の Lucy と Ken のビデオ通話での会話です。自然な会話になるように，（　）に適切な3語以上の英語を書きなさい。（4点）'
     + box('Lucy: Thank you for the pictures of the snow, Ken!<br>Ken: You\'re welcome.（　　　　　　）?<br>Lucy: Yes, I did. They were beautiful.'), 6, '会話の空欄（3語以上）', 'Did you like them（Did you enjoy them なども可）',
     [('答えを見る', '<p>Lucy は Yes, I did. → <b>Did you ～?</b> の質問。そのあと「きれいだった」。</p>'), ('型', flow(['Did', 'you', 'like', 'them?']) + '<p>Did(1) you(2) like(3) them(4)＝4語。</p>')],
     ['× Do you like them → 答えが did なので Did', '× Were they beautiful → 答えが Yes, I did なので合わない']),
]
