# -*- coding: utf-8 -*-
from ek import *   # noqa
U, FIELD = '大問4', '英語'
T = '2022 英語（学力検査）類題プリント　大問4'
SUB = '本番 大問4（ALT へのプレゼントの話し合い：応答・理由・並べかえ・表・内容一致・自分の考え・会話の空欄）問1〜問8 と同じ型'
BSUB = '大問4 全8問（29点）。時間のめやす 20分'

A = [
    ('問1', '会話の応答（いいね・賛成）', [
        ('A: Let\'s go to the library after school.　B:（　）I want to borrow some books.<br>ア That sounds good.　イ No, thank you.　ウ You\'re welcome.', 4),
        ('A: How about making a card for her?　B:（　）She will be happy.<br>ア I don\'t think so.　イ That\'s a great idea.　ウ Here you are.', 4)],
     [('ア', '<p>うしろの「本を借りたい」→ 賛成している。</p>'), ('イ', '<p>うしろの「彼女は喜ぶよ」→ 賛成。</p>')],
     '空欄のうしろの文で「賛成か反対か」を決める'),
    ('問2', '名詞のうしろに〈主語＋動詞〉（関係代名詞の省略）', [
        ('〔 I / something / want 〕を並べかえて「私がほしいもの」に。<br>This is〔　　　〕.', 6),
        ('〔 she / him / something / likes 〕を並べかえて「彼女が好きなものを彼にあげる」に。<br>Give〔　　　〕.', 6)],
     [('something I want', '<p>名詞 ＋〈主語＋動詞〉で「～が…するもの」。</p>'), ('him something she likes', '<p>give 人 もの の順。もの（something）のうしろに she likes。</p>')],
     'give 人 もの ／ もの ＋〈主語＋動詞〉'),
    ('問3', 'I think we should ～（自分の考え＋理由）', [
        ('「私たちは彼に手紙を書くべきだと思います。」を英語で書きなさい。', 10),
        ('上の理由を1文書きなさい（「彼はそれを何度も読めるから」）。', 10)],
     [('I think we should write a letter to him.', '<p>should ＋ 動詞の原形。</p>'), ('He can read it many times.', '<p>理由は can ～ や because ～ で。</p>')],
     '1文目＝どれを選ぶか，2文目＝理由'),
    ('問4', '疑問詞で始まる質問（4語以上）', [
        ('A:（　　　）the party?　B: Next Friday.　「いつパーティーを開くべきですか」', 6),
        ('A:（　　　）the present?　B: At the station.　「どこでプレゼントを買えますか」', 6)],
     [('When should we have', '<p>答えが「時」→ When。When(1) should(2) we(3) have(4)。</p>'), ('Where can we buy', '<p>答えが「場所」→ Where。</p>')],
     '答えを見て疑問詞を決める（時→When，場所→Where）'),
]

SHEET = tbl([['Self-Introduction Sheet', ''], ['Name', 'Ellen Hill'], ['Country', 'Canada'], ['Favorite food', 'sushi'], ['Hobby', '【 B 】'], ['Message', 'I want to learn a lot about Japan!']])
TALK1 = talk([
    ('Yuto', 'Ms. Hill will go back to Canada next month. Let\'s have a farewell party for her in our English club.'),
    ('Mia', '【 A 】 I\'m sure she will be happy.'),
    ('Saki', 'Let\'s also give her a present. <u>We should tell the other members about our idea</u> because I think they will help us choose a good present.'),
    ('Mia', 'In my country, we often think about the person first. It\'s better to give〔 is / she / her / interested / something 〕in.'),
], [('farewell party', 'お別れ会')])
TALK2 = talk([
    ('Yuto', 'Look. This is the Self-Introduction Sheet Ms. Hill gave us in her first class.'),
    ('Saki', 'She said she often goes to the mountains to take pictures of birds. I think she loves nature.'),
    ('Yuto', 'Flowers are nice, but she will go back to Canada by plane. Something too big or heavy is not good.'),
    ('Mia', 'I agree with you, Yuto.'),
])
TALK3 = talk([
    ('Saki', 'I have an idea. We can make a photo album of our club activities. She can remember us when she sees it.'),
    ('Yuto', 'We can also write a message card in English. It\'s easy to carry.'),
    ('Mia', 'How about singing her favorite song at the party? If we sing, I\'ll play the guitar.'),
    ('Yuto', 'Which idea do you like, Saki?'),
    ('Saki', 'I think we should 【 C 】'),
])
BPRE = ['<p>中学生の Yuto と Saki，留学生の Mia が，ALT の Hill 先生（Ms. Hill）のお別れ会について話しています。①〜③を読んで，問1〜問8に答えなさい。（29点）</p>'
        + '<p><b>①</b></p>' + TALK1, '<p><b>②</b></p>' + SHEET + TALK2, '<p><b>③</b></p>' + TALK3]
BPRE_ANS = ['<p><b>会話（もう一度）</b></p>' + TALK1, SHEET + TALK2, TALK3]

B = [
    ('空欄 A にあてはまる最も適切なものを，次のア〜エの中から一つ選びなさい。（3点）' + ch('I don\'t believe it.', 'That sounds good.', 'Don\'t worry about it.', 'I\'ll give it to you.', cols=2), 4, '会話の応答', 'イ',
     [('うしろの文を見る', '<p>A のあと「きっと先生は喜ぶよ」→ お別れ会に<b>賛成</b> → That sounds good.（いいね）</p>')], ['ア「信じられない」，ウ「心配しないで」は流れに合わない']),
    ('本文①で，Saki は，自分たちの考えを他の部員たちに伝えるべきなのはなぜだと述べていますか。日本語で書きなさい。（4点）', 10, '理由（日本語）', '（他の部員たちが）よいプレゼントを選ぶのを手伝ってくれると思うから。',
     [('because のうしろ', '<p>... because I think <b class="r">they will help us choose a good present</b>.</p>'), ('日本語にする', '<p>they ＝ the other members（他の部員たち）。help 人 ～「人が～するのを手伝う」。</p>')], ['文の終わりは「～から」']),
    ('〔 is / she / her / interested / something 〕内のすべての語を，本文の流れに合うように，正しい順序に並べかえて書きなさい。（4点）<br>It\'s better to give〔　　　　　　〕in.', 6, '並べかえ', 'her something she is interested',
     [('give 人 もの', '<p>give <b>her</b>（人）<b>something</b>（もの）。</p>'), ('もの ＋〈主語＋動詞〉', flow(['give', 'her', 'something', 'she is interested', 'in']) + '<p>「彼女が興味をもっているもの」。in は最後に残る（be interested in）。</p>')],
     ['× give something her → ○ give 人 もの', '× she interested is → ○ she is interested']),
    ('本文②の内容と合うように，Self-Introduction Sheet の空欄 B にあてはまる最も適切なものを，次のア〜エの中から一つ選びなさい。（3点）' + ch('Playing the guitar', 'Taking pictures of birds', 'Cooking', 'Collecting stamps', cols=4), 4, '表', 'イ',
     [('Saki の発言', '<p>She often goes to the mountains to <b class="r">take pictures of birds</b>.</p>')], []),
    ('本文②の内容と合うように，次の英語に続く最も適切なものを，ア〜エの中から一つ選びなさい。（3点）<br>Yuto said that'
     + ch('flowers were the best present for Ms. Hill.', 'something too big or heavy was not good because she will go back by plane.', 'Ms. Hill didn\'t like nature.', 'Mia didn\'t agree with his idea.', cols=1), 4, '内容一致', 'イ',
     [('Yuto の発言', '<p>she will go back to Canada by plane. Something too big or heavy is not good.</p>')], ['エ：Mia は I agree with you（賛成）']),
    ('本文③の内容と合うものを，次のア〜エの中から一つ選びなさい。（4点）'
     + ch('Saki thinks a message card is easy to carry.', 'Yuto wants to make a photo album.', 'Mia will play the guitar if they sing a song.', 'Ms. Hill will sing a song at the party.', cols=1), 4, '内容一致', 'ウ',
     [('だれが何を言ったか', tbl([['', '本文', '○×'], ['ア', 'カードが運びやすいと言ったのは Yuto', '×'], ['イ', 'アルバムは Saki の案', '×'], ['ウ', 'If we sing, I\'ll play the guitar.（Mia）', '○'], ['エ', '歌うのは生徒たち', '×']]))], ['「だれが」を必ず確かめる']),
    ('空欄 C について，あなたなら，本文③の3つのプレゼントの案の中からどれを選びますか。I think we should に続けて，あなたが選んだ案について2文以上の英文を書きなさい。1文目は選んだ案を1つあげて，2文目以降はその理由が伝わるように書きなさい。（4点）', 20, '自分の考え（2文以上）',
     '（例）I think we should make a photo album. She can remember our club activities when she sees it.',
     [('1文目：案を1つ', tbl([['案', '1文目'], ['アルバム', 'make a photo album.'], ['カード', 'write a message card in English.'], ['歌', 'sing her favorite song.']])),
      ('2文目：理由', '<p>本文の言葉を使ってよい：She can remember us. ／ It\'s easy to carry. ／ She will be happy to hear it.</p>')], ['× I think we should making → ○ should ＋ 原形', '理由がないと2文目の条件に合わない']),
    ('次は，後日の Mia と Yuto の会話です。自然な会話になるように，（　）に適切な4語以上の英語を書きなさい。（4点）'
     + box('Mia: We finished the photo album.<br>Yuto: Great! （　　　　　　）it to her?<br>Mia: At the farewell party next Friday.'), 8, '会話の空欄（4語以上）', 'When should we give（When can we give なども可）',
     [('答えを見る', '<p>Mia の答え「次の金曜日のお別れ会で」＝<b>時</b> → When で始める。</p>'), ('型', flow(['When', 'should', 'we', 'give', 'it to her?']) + '<p>When(1) should(2) we(3) give(4)＝4語。</p>')], ['× Where → 答えが「時」なので When', '× When we give（3語・疑問文の形でない）']),
]
