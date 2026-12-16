# -*- coding: utf-8 -*-
from ek import *   # noqa
import e23g4 as G
U, FIELD = '大問2', '英語'
T = '2023 英語《学校選択》 類題プリント　大問2'
SUB = '本番 学校選択 大問2（行き先を決める話し合い：並べかえ・内容一致・表の計算・3語・英問英答・続きを選ぶ・会話の空欄）と同じ型'
BSUB = '大問2 全7問（28点）。時間のめやす 18分'

A = [
    ('問1', 'want 人 to ～ の並べかえ', [
        ('I〔 to / want / you / come 〕to the party.', 6),
        ('My mother〔 me / wants / clean / to 〕my room.', 6)],
     [('I want you to come', '<p>want 人 to ～「人に～してほしい」。</p>'), ('My mother wants me to clean', '<p>主語が3人称単数 → wants。</p>')],
     'want ＋ 人 ＋ to ＋ 動詞の原形'),
    G.A[1],
    ('問3', '「～するものすべて」を3語で', [
        ('「私たちが必要なものすべて」を3語の英語で書きなさい。', 6),
        ('「あなたが見たいものすべて」を5語の英語で書きなさい。', 6)],
     [('everything we need', '<p>everything ＋ 主語 ＋ 動詞（関係代名詞 that の省略）。</p>'), ('everything you want to see', '<p>want to see「見たい」。語数を必ず数える（5語）。</p>')],
     'everything ＋ 主語 ＋ 動詞'),
    ('問4', 'Why ～? に英語で答える', [
        ('本文：<i>We chose the museum because it is close to the station.</i><br>Q: Why did they choose the museum?', 8),
        ('本文：<i>Ken was tired, so he went to bed early.</i><br>Q: Why did Ken go to bed early?', 8)],
     [('Because it is close to the station.', '<p>Why には Because ～. で答える。</p>'), ('Because he was tired.', '<p>so の前が理由。</p>')],
     'Because ＋ 主語 ＋ 動詞 ～.'),
]
A[3] = ('問4',) + A[3][1:]
A[1] = ('問2',) + G.A[1][1:]

TALK = talk([
    ('Ito', 'Next month, we will go on a school trip. Today, please choose a place to visit. Here are two places.'),
    ('Ken', 'At Minami Zoo, we can feed rabbits and ride a horse. I\'ve never ridden a horse.'),
    ('Aya', 'At City Science Museum, we can watch a 3D movie about space and make a small robot. My brother went there last year. He said it was a lot of fun.'),
    ('Ito', 'There are 30 students in our class. How much do we need for each place?'),
    ('Aya', 'For the museum, each of us pays（ A ）yen because we are a big group.'),
    ('Ken', 'The zoo is far from the station. It takes twenty minutes by bus. The museum is only ten minutes from the station on foot.'),
    ('Ito', 'I see. The museum is cheaper and closer. Also, we have science class this month. I〔 learn / you / to / want 〕more about science there.'),
    ('Aya', 'Great! The museum has a lot of things to see. I think we can\'t see（　　　）in one day.'),
    ('Ken', 'OK. Let\'s go to the museum. I\'ll ride a horse with my family on a holiday.'),
], [('feed', 'えさをやる'), ('3D movie', '立体映画'), ('on foot', '歩いて')])
BPRE = ['<p>中学生の Ken と Aya が，伊藤先生（Ito）と校外学習の行き先について話しています。表と会話を読んで，問1〜問7に答えなさい。（28点）</p>' + G.TABLE + TALK]
BPRE_ANS = ['<p><b>表と会話（もう一度）</b></p>' + G.TABLE + TALK]

B = [
    ('〔 learn / you / to / want 〕内のすべての語を，正しい順序に並べかえて書きなさい。（4点）', 6, '並べかえ', 'want you to learn',
     [('型にあてはめる', flow(['I', 'want', 'you（人）', 'to learn（～してほしい）']))], ['× I want to you learn → ○ want のすぐあとに人']),
    ('会話の内容と合うものを，次のア〜エの中から一つ選びなさい。（4点）'
     + ch('Ken は以前，馬に乗ったことがある。', 'Aya の兄は去年博物館に行き，とても楽しかったと言った。', '動物園は駅から歩いて10分だ。', '伊藤先生は動物園のほうが安いと言った。', cols=1), 4, '内容一致', 'イ',
     [('1つずつ確かめる', tbl([['', '会話', '○×'], ['ア', 'I\'ve never ridden a horse.', '×'], ['イ', 'My brother went there last year. He said it was a lot of fun.', '○'], ['ウ', 'It takes twenty minutes by bus.', '×'], ['エ', 'The museum is cheaper', '×']]))], ['I\'ve never ～ ＝「一度も～ない」']),
    ('表を参考にして，（ A ）にあてはまる数を書きなさい。（3点）', 4, '表の計算', '400',
     [('団体割引', '<p>30人 → 20人以上の団体。600−200＝<b class="r">400</b></p>')], []),
    ('会話が成り立つように，（　）に「（博物館で）見るべきものすべて」という意味の3語の英語を書きなさい。（4点）', 6, '3語で書く', 'everything to see',
     [('前の文を使う', '<p>The museum has a lot of <b>things to see</b>. → 「見るべきものすべて」＝ <b class="r">everything to see</b>（3語）。all the things は4語以上になる。</p>')], ['語数（3語）を必ず数える']),
    ('次の質問に，会話の内容に基づいて英語で答えなさい。（4点）<br>Why does Ms. Ito want the students to go to the museum? Give one reason.', 10, '英問英答', '（例）Because they have science class this month.',
     [('伊藤先生の発言', '<p>The museum is cheaper and closer. Also, <b>we have science class this month</b>. → 理由は3つのうち1つ。</p>' + tbl([['答え方', '例'], ['安い', 'Because it is cheaper than the zoo.'], ['近い', 'Because it is close to the station.'], ['理科', 'Because they have science class this month.']]))], ['we → they にかえる（先生と生徒の話を外から言う）']),
    ('次の英文が会話の内容と合うように，（1）（2）に入る最も適切なものをそれぞれ選びなさい。（各2点）<br>(1) Ken will（　）.' + ch('ride a horse on the school trip', 'ride a horse with his family on a holiday', 'make a robot at home', 'go to the zoo next month', cols=1)
     + '(2) The class will go to（　）.' + ch('the zoo by bus', 'the museum by bus', 'the museum on foot from the station', 'the zoo on foot', cols=1), 4, '続きを選ぶ', '(1) イ　(2) ウ',
     [('Ken の最後の発言', '<p>I\'ll ride a horse with my family on a holiday. → (1) イ</p>'), ('行き先と行き方', '<p>Let\'s go to the museum. 博物館は駅から on foot（歩いて）10分 → (2) ウ</p>')], []),
    ('次は，校外学習のあとの Ken と Aya の会話です。（　）に適切な3語以上の英語を書きなさい。（4点）<br>Ken: Why did we choose the museum?<br>Aya: Because Ms. Ito（　　　　　）more about science.', 8, '会話の空欄', 'wanted us to learn',
     [('先生の言葉', '<p>I want <b>you to learn</b> more about science. → Aya から言うと <b class="r">wanted us to learn</b>（過去・us）。</p>')], ['you → us、want → wanted（過去の話）']),
]
