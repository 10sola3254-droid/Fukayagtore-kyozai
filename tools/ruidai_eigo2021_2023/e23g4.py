# -*- coding: utf-8 -*-
from ek import *   # noqa
U, FIELD = '大問4', '英語'
T = '2023 英語 類題プリント　大問4'
SUB = '本番 大問4（行き先を決める話し合い：指示語・表の計算・並べかえ・内容一致・会話の空欄）問1〜問7 と同じ型'
BSUB = '大問4 全7問（25点）。時間のめやす 18分'

A = [
    ('問1', 'These / This がさすもの（日本語で）', [
        ('<i>You can ride a horse and feed rabbits. These are popular among children.</i><br>These がさす2つのことを日本語で書きなさい。', 8),
        ('<i>We can see old trains and drive a train simulator. This is my favorite.</i><br>This がさすものを日本語で書きなさい。', 8)],
     [('馬に乗ること・ウサギにえさをやること', '<p>These（複数）→ 直前の2つの「できること」。</p>'), ('電車の運転シミュレーターを運転すること', '<p>This（単数）→ 直前の1つ。</p>')],
     'These は直前の「2つ以上」、This は直前の「1つ」'),
    ('問2', '料金表の計算', [
        ('入場料：大人800円，中学生400円。中学生30人と先生2人の合計を求めなさい。', 10),
        ('20人以上の団体は1人300円引き。中学生（1人600円）25人の合計を求めなさい。', 10)],
     [('13,600円', '<p>400×30＋800×2＝12,000＋1,600。</p>'), ('7,500円', '<p>（600−300）×25。</p>')],
     '「団体」「割引」の条件を表から先に確かめる'),
    ('問3', 'It takes 時間 to ～ の並べかえ', [
        ('〔 takes / it / ten minutes 〕to walk to the station.', 6),
        ('〔 does / how long / it / take 〕to get to the zoo?', 6)],
     [('It takes ten minutes', '<p>It takes ＋ 時間 ＋ to ～「～するのに（時間）かかる」。</p>'), ('How long does it take', '<p>疑問文は How long does it take to ～?</p>')],
     'It ＋ takes ＋ 時間 ＋ to ～'),
    ('問4', '会話の空欄（3語以上・相手の言葉を使う）', [
        ('A: Did you decide where to go?  B: Yes. We decided（　　　）the zoo.', 6),
        ('A: What does Ms. Ito want us to do?  B: She wants（　　　）a report.', 6)],
     [('to go to', '<p>decide to ～「～することに決める」。</p>'), ('us to write', '<p>want 人 to ～「人に～してほしい」。</p>')],
     '空欄の前後の形（to ～・人 to ～）を見る'),
]

TABLE = tbl([['', 'Minami Zoo', 'City Science Museum'], ['入場料（中学生）', '500 yen', '600 yen'], ['団体（20人以上）', '1人 50 yen 引き', '1人 200 yen 引き'], ['駅からの時間', 'バス 20分', '歩いて 10分']])
TALK = talk([
    ('Ito', 'Next month, we will go on a school trip. Today, please choose a place to visit. Here are two places.'),
    ('Ken', 'At Minami Zoo, we can feed rabbits and ride a horse. <u>These</u> are very popular among children. I want to try them.'),
    ('Aya', 'At City Science Museum, we can watch a 3D movie about space and make a small robot. I\'m interested in robots.'),
    ('Ito', 'There are 30 students in our class. How much do we need for the museum?'),
    ('Aya', 'One student needs 600 yen, but we are a group of more than 20, so each of us pays（ A ）yen.'),
    ('Ken', 'How about the way to get there? 〔 it / takes / walk / to / ten minutes 〕to the museum from the station. The zoo is far from the station.'),
    ('Ito', 'That\'s right. 【 B 】'),
    ('Aya', 'OK. Let\'s go to the museum. I hope we can learn a lot about science.'),
    ('Ito', 'After the trip, I want each of you to write a report. Please take notes there.'),
], [('feed', 'えさをやる'), ('3D movie', '立体映画'), ('group', '団体')])
BPRE = ['<p>中学生の Ken と Aya が，伊藤先生（Ms. Ito）と校外学習の行き先について話しています。表と会話を読んで，問1〜問7に答えなさい。（25点）</p>' + TABLE + TALK]
BPRE_ANS = ['<p><b>表と会話（もう一度）</b></p>' + TABLE + TALK]

B = [
    ('下線部 These がさす内容を，日本語で2つ書きなさい。（4点）', 8, '指示語', '・ウサギにえさをやること　・馬に乗ること',
     [('These の直前を見る', '<p>Ken の発言：we can <b class="r">feed rabbits</b> and <b class="r">ride a horse</b>. These are ... → 2つ。</p>')], ['「動物園に行くこと」は ×。直前の2つの「できること」']),
    ('City Science Museum でできることを，次のア〜エの中から一つ選びなさい。（3点）' + ch('ウサギにえさをやる', '宇宙の立体映画を見る', '馬に乗る', '電車を運転する', cols=4), 4, '内容', 'イ',
     [('Aya の発言', '<p>At City Science Museum, we can watch a 3D movie about space and make a small robot.</p>')], []),
    ('表を参考にして，（ A ）にあてはまる数を書きなさい。（3点）', 4, '表の計算', '400',
     [('表の「団体」の行', '<p>30人は20人以上 → 1人 200 yen 引き。600−200＝<b class="r">400</b></p>')], ['× 600 のまま → 団体割引を忘れない']),
    ('〔 it / takes / walk / to / ten minutes 〕内のすべての語句を，正しい順序に並べかえて書きなさい。（4点）', 6, '並べかえ', 'It takes ten minutes to walk',
     [('型にあてはめる', flow(['It', 'takes', 'ten minutes（時間）', 'to walk（～するのに）']))], ['× It takes to walk ten minutes → ○ 時間は takes のすぐあと']),
    ('会話の内容と合うものを，次のア〜エの中から一つ選びなさい。（4点）'
     + ch('Ken は博物館でロボットを作りたいと言った。', 'クラスの生徒は20人より少ない。', '動物園は駅から遠い。', '伊藤先生は，旅行の前にレポートを書いてほしいと言った。', cols=1), 4, '内容一致', 'ウ',
     [('1つずつ会話と比べる', tbl([['', '会話', '○×'], ['ア', 'ロボットに興味があるのは Aya', '×'], ['イ', 'There are 30 students', '×'], ['ウ', 'The zoo is far from the station.', '○'], ['エ', 'After the trip', '×']]))], []),
    ('【 B 】に入る最も適切なものを，次のア〜エの中から一つ選びなさい。（3点）'
     + ch('The zoo is better because it is cheaper.', 'Let\'s go by bus to the zoo.', 'I don\'t like science.', 'The museum is cheaper and closer, so it\'s a good place.', cols=1), 4, '会話の流れ', 'エ',
     [('前後のつながり', '<p>前：博物館は駅から歩いて10分・動物園は遠い。後：Aya「OK. 博物館に行こう」→ 博物館をすすめる文。料金も 博物館 400 yen、動物園 500−50＝450 yen で博物館のほうが安い → エ。</p>')], []),
    ('次は，校外学習のあとの Ken と Aya の会話です。（　）に適切な3語以上の英語を書きなさい。（4点）<br>Ken: What did Ms. Ito ask us to do after the trip?<br>Aya: She wanted（　　　　　）a report.', 8, '会話の空欄', 'each of us to write',
     [('先生の言葉をさがす', '<p>I want <b>each of you to write</b> a report. → Aya から見ると you は us → She wanted <b class="r">each of us to write</b> a report.</p>')], ['you → us に変える（話す人が変わる）']),
]
