# -*- coding: utf-8 -*-
from ek import *   # noqa
U, FIELD = '大問2', '英語'
T = '2022 英語《学校選択》 類題プリント　大問2'
SUB = '本番 学校選択 大問2（ALT へのプレゼントの話し合い：4語・並べかえ・アドバイス2文・内容一致・英問英答・続きを選ぶ・会話の空欄）と同じ型'
BSUB = '大問2 全7問（28点）。時間のめやす 20分'

A = [
    ('問1', '（　）に4語：前後の文から中身を決める', [
        ('A: We will give him a card. Should we（　　　　）him, too?　B: Yes, let\'s give him flowers, too.<br>（「ほかに何かを買う」の意味で4語）', 6),
        ('A: I finished my homework. What should I（　　　　）?　B: How about reading this book?<br>（「次にする」の意味で3語以上）', 6)],
     [('buy something else for', '<p>something else「ほかの何か」。buy(1) something(2) else(3) for(4)。</p>'), ('do next（do after that なども可）', '<p>What should I do next?「次に何をしたらいい？」</p>')],
     '空欄のあとの返事（flowers・reading）から何を聞いたか考える'),
    ('問2', 'help 人 ＋ 動詞の原形 の並べかえ（長い文）', [
        ('〔 me / helped / my homework / do / my brother 〕.', 8),
        ('I think〔 will / you / help / us / clean / the room 〕.', 8)],
     [('My brother helped me do my homework', '<p>help 人 原形「人が～するのを手伝う」。</p>'), ('you will help us clean the room', '<p>I think のあとに〈主語＋動詞〉の文を1つ。</p>')],
     '主語 → 動詞（will help）→ 人 → 原形 → 残り'),
    ('問3', 'I think you should ～（アドバイスを2文）', [
        ('英語を話す力をつけたい友だちへのアドバイスを，I think you should に続けて1文で書きなさい。', 10),
        ('そのアドバイスの理由や具体的な方法を1文で書きなさい。', 10)],
     [('（例）I think you should talk with your ALT every day.', '<p>should のあとは動詞の原形。</p>'), ('（例）You can learn many useful words from her.', '<p>2文目は理由（You can ～ ／ It is ～）や方法。</p>')],
     'should ＋ 原形。2文目で「なぜ・どうやって」'),
    ('問4', '英問英答（Why ～? → Because ～.）', [
        ('本文：<i>I\'ll go to the library to borrow some books.</i><br>Q: Why will you go to the library?', 8),
        ('本文：<i>She got up early because she wanted to catch the first train.</i><br>Q: Why did she get up early?', 8)],
     [('Because I want to borrow some books.', '<p>to ～（目的）を Because I want to ～ にかえる。</p>'), ('Because she wanted to catch the first train.', '<p>because のうしろをそのまま。主語は she。</p>')],
     'to ～（～するために）は Because ＋ 主語 ＋ want(s) to ～'),
]

T1 = talk([
    ('Saki', 'Ms. Hill will go back to Canada next month. Let\'s give her a present from our English club.'),
    ('Mia', 'That\'s nice. How about making a message card? All the members can write a message on it.'),
    ('Yuto', 'That sounds good. It\'s a popular present and easy to make. Should we（　　　　）her?'),
    ('Mia', 'We should give her the card and one more thing, but I cannot think of any good ideas right now.'),
    ('Saki', 'Let\'s tell the other members of our club about our ideas. I think〔 her / us / everyone / present for / help / will / choose / a good 〕.'),
])
SHEET = tbl([['Self-Introduction Sheet', ''], ['Name', 'Ellen Hill'], ['Favorite things', 'nature, birds, flowers'], ['Advice for students', '【 A 】']])
T2 = talk([
    ('Mia', 'That\'s a good idea. Oh, look at this. This is the Self-Introduction Sheet Ms. Hill gave us in her first class. She wrote advice for us. <u>Her advice really helped Saki.</u>'),
    ('Yuto', 'Yes, Saki\'s English is much better now!'),
    ('Saki', 'Thanks. I talked with her every day after school, and I read easy English books at home.'),
    ('Yuto', 'Based on this sheet, how about giving her some flower seeds, too? I\'m sure she\'ll like them.'),
    ('Mia', 'I don\'t think that\'s a good idea. I think there are rules for taking plants or seeds into other countries.'),
])
T3 = talk([
    ('Yuto', 'I see. Then, I have three ideas: singing songs, making a photo album, and making a video.'),
    ('Saki', 'I think we can use the music room at school if we ask our music teacher, Mr. Ono. If we choose to sing songs for her, I\'ll ask him.'),
    ('Mia', 'If we make a photo album, I can borrow a camera from my homeroom teacher, Ms. Kato, to take new pictures.'),
    ('Yuto', 'We don\'t have enough time to prepare all of them. We should give her the card and one more present. Let\'s choose one of the three.'),
    ('Saki', 'OK. I think a photo album is the best idea because she can look at it and remember her time in Japan.'),
    ('Mia', 'I agree with you. OK, I\'ll go to see Ms. Kato later. I hope Ms. Hill will like our presents.'),
], [('seed', '種'), ('prepare', '準備する')])
BPRE = ['<p>中学生の Yuto と Saki，留学生の Mia が，ALT の Hill 先生（Ms. Hill）へのプレゼントについて話しています。①〜③を読んで，問1〜問7に答えなさい。（28点）</p><p><b>①</b></p>' + T1,
        '<p><b>②</b></p>' + SHEET + T2, '<p><b>③</b></p>' + T3]
BPRE_ANS = ['<p><b>会話（もう一度）</b></p>' + T1, SHEET + T2, T3]

B = [
    ('本文①の会話が成り立つように，Should we（　　）her? の（　）に適切な4語の英語を書きなさい。（3点）', 6, '4語の補充', 'make something else for',
     [('次の Mia の返事を見る', '<p>「カードと<b>もう1つ何か</b>をあげよう」→ Yuto は「ほかに何か作るべき？」と聞いた。</p>'), ('4語にする', flow(['make', 'something', 'else', 'for']) + '<p>Should we make something else for her?</p>')], ['× something other（else を使う）', '4語ちょうど。for her の her は（　）の外']),
    ('〔　〕内のすべての語句を，本文の流れに合うように，正しい順序に並べかえて書きなさい。（4点）<br>I think〔 her / us / everyone / present for / help / will / choose / a good 〕.', 8, '並べかえ', 'everyone will help us choose a good present for her',
     [('I think のあとは〈主語＋動詞〉', '<p>主語は everyone，動詞は will help。</p>'), ('help 人 原形', flow(['everyone', 'will help', 'us', 'choose', 'a good present for', 'her']))], ['× help us to choosing → ○ help us choose（原形）', '× a good for present → ○ a good present for']),
    ('下線部 Her advice really helped Saki. について，Self-Introduction Sheet の空欄 A には，Ms. Hill から生徒へのアドバイスが入ります。あなたならどのようなアドバイスを書きますか。本文②の内容と合うように，I think you should に続けて，2文以上の英文を書きなさい。（4点）', 20, 'アドバイス（2文以上）',
     '（例）I think you should talk with me every day after school. You should also read easy English books at home.',
     [('Saki がしたことをさがす', '<p>I <b>talked with her every day after school</b>, and I <b>read easy English books</b> at home.</p>'), ('先生の立場で書く', '<p>her → me（先生自身）にかえる。2文目は You should also ～ や It will help you ～。</p>')], ['× I think you should talked → ○ should ＋ 原形', '本文②と関係ないアドバイスは条件に合わない']),
    ('本文③の内容と合うものを，次のア〜エの中から一つ選びなさい。（3点）'
     + ch('Saki will ask Mr. Ono to take pictures for the album.', 'Mia wants to make a video because it is easy.', 'Yuto thinks they have enough time to prepare all three presents.', 'Saki will ask Mr. Ono about the music room if they choose to sing songs.', cols=1), 4, '内容一致', 'エ',
     [('だれが何をするか', tbl([['', '本文', '○×'], ['ア', 'Mr. Ono は音楽の先生（写真はカメラを借りて自分たちで）', '×'], ['イ', 'video をすすめた人はいない', '×'], ['ウ', 'We don\'t have enough time', '×'], ['エ', 'If we choose to sing songs for her, I\'ll ask him.', '○']]))], []),
    ('本文①〜③の内容に関する次の質問に，英語で答えなさい。（4点）<br>Why will Mia go to see her homeroom teacher, Ms. Kato?', 10, '英問英答', 'Because she wants to borrow a camera (from her to take new pictures).',
     [('Ms. Kato の所をさがす', '<p>I can <b>borrow a camera</b> from my homeroom teacher, Ms. Kato, to take new pictures. ／ アルバムに決まった → I\'ll go to see Ms. Kato.</p>'),
      ('Because で答える', flow(['Because', 'she（Mia）', 'wants to', 'borrow a camera']))], ['× Because I want … → ○ 主語は she（Mia のこと）', '× want → ○ wants（三単現）']),
    ('本文①〜③の内容と合うように，次の(1)，(2)の英語に続く最も適切なものを，ア〜エの中から一つずつ選びなさい。（各3点）<br>(1) Yuto thinks the presents should be the card and one of the other three ideas because'
     + ch('Ms. Hill likes music very much.', 'they don\'t have enough time to prepare all of them.', 'Saki can borrow a camera.', 'the music room is not open.', cols=1)
     + '(2) Mia didn\'t agree with Yuto\'s idea of flower seeds because' + ch('Ms. Hill doesn\'t like flowers.', 'flowers are too expensive.', 'there may be rules for taking plants or seeds into other countries.', 'Saki gave her flowers before.', cols=1), 8, '続きを選ぶ', '(1) イ　(2) ウ',
     [('(1) Yuto の発言', '<p>We don\'t have enough time to prepare all of them. → イ</p>'), ('(2) Mia の発言', '<p>there are rules for taking plants or seeds into other countries. → ウ</p>')], ['(2) ア：Favorite things に flowers があるので ×']),
    ('次は，後日の Mia と Yuto の会話です。自然な会話になるように，（　）に適切な英語を書きなさい。（4点）'
     + box('Mia: I started taking pictures for the photo album. Here are some of them. What do you think?<br>Yuto: Wow, I really like（　　　　　）. Ms. Hill will be happy.'), 8, '会話の空欄', 'the pictures you took（your pictures なども可）',
     [('何をほめているか', '<p>Mia が見せたのは「とった写真」→ the pictures you took（あなたがとった写真）。</p>'), ('名詞 ＋〈主語＋動詞〉', flow(['the pictures', 'you took']))], ['× the pictures you take（もうとったので過去形 took）']),
]
