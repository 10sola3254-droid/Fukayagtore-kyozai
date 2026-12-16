# -*- coding: utf-8 -*-
from ek import *   # noqa
U, FIELD = '大問5', '英語'
T = '2021 英語（学力検査）類題プリント　大問5'
SUB = '本番 大問5（海外の友だちからのメール：1語のぬき出し・内容一致（日本語）・行きたい国としたいことを3文以上）問1〜問3 と同じ型'
BSUB = '大問5 全3問（12点）。時間のめやす 12分'

A = [
    ('問1', '本文から1語をぬき出す（同じ意味の所をさがす）', [
        ('本文：<i>My brother traveled to Okinawa. He enjoyed it a lot.</i><br>My brother enjoyed his（　）to Okinawa.', 6),
        ('本文：<i>I visited my uncle. His house is near the sea.</i><br>My uncle\'s（　）is near the sea.', 6)],
     [('trip', '<p>traveled ＝ 旅行した → his trip「彼の旅行」。</p>'), ('house', '<p>His house ＝ My uncle\'s house。</p>')],
     '問題の英文と本文で同じことを言っている所をさがす'),
    ('問2', '内容一致（日本語の選択肢：だれと・何日・だれが）', [
        ('本文：<i>My father stayed in Tokyo for three days.</i>　合うもの：ア 父は東京に3日間いた　イ 父は東京に3回行った', 4),
        ('本文：<i>She bought a cup for me.</i>　合うもの：ア 彼女は私にコップを買ってくれた　イ 私は彼女にコップを買った', 4)],
     [('ア', '<p>for three days ＝ 3日間。</p>'), ('ア', '<p>買ったのは She。for me ＝ 私のために。</p>')],
     '「だれが」「だれに」「何日・何回」を本文と比べる'),
    ('問3', '行きたい国 ＋ したいこと（3文以上）', [
        ('「私はイタリアに行きたいです。」を英語で書きなさい。', 8),
        ('「私はそこでピザを食べたいです。」「有名な建物も見たいです。」を英語で書きなさい。', 12)],
     [('I want to go to Italy.', '<p>want to go to ＋ 国名（大文字）。</p>'), ('I want to eat pizza there. I also want to see famous buildings.', '<p>there「そこで」。also で2つ目のしたいこと。</p>')],
     '1文目＝行きたい所，2文目以降＝そこでしたいこと'),
]

PSG = psg('''
Hi, Yuki. How are you? Last month, my mother went to Hokkaido for her job. She stayed there for four days. After her work, she walked around Otaru with her friend. She ate fresh * seafood, and she said it was wonderful. She bought me a glass cup as a * souvenir. My mother enjoyed her trip very much, and I want to visit Japan with her someday.

I\'ve never been to Japan, but I want to go there. Now I want to ask you a question. <u>If you go abroad in the future, where do you want to go?</u> Please tell me about it.
''', [('seafood', '魚介類'), ('souvenir', 'おみやげ')])
BPRE = ['<p>次は，中学生の Yuki が，アメリカに住む友だちの Emily から受け取ったメールです。これを読んで，問1〜問3に答えなさい。（12点）</p>' + PSG]
BPRE_ANS = ['<p><b>本文（もう一度）</b></p>' + PSG]

B = [
    ('本文の内容に合うように，次の英文の（　）にあてはまる最も適切な1語を，本文中から抜き出して書きなさい。（3点）<br>Emily wanted to tell Yuki about her mother\'s（　　　）to Hokkaido.', 4, '1語のぬき出し', 'trip',
     [('母の北海道の話 → 本文の言葉', '<p>My mother enjoyed her <b class="r">trip</b> very much. → her mother\'s trip「母の旅行」。</p>')], ['× job → 「北海道への～」に合うのは trip。to Hokkaido とつながるか確かめる']),
    ('本文の内容と合うものを，次のア〜エの中から一つ選び，その記号を書きなさい。（3点）'
     + ch('Emily と彼女の母は，一緒に北海道へ行った。', 'Emily の母は，4日間北海道に滞在した。', 'Emily の母は，一人で小樽を歩いた。', 'Emily は，母にガラスのコップを買った。', cols=2), 0, '内容一致（日本語）', 'イ',
     [('1つずつ本文と比べる', tbl([['', '本文', '○×'], ['ア', '行ったのは母だけ（Emily は日本に行ったことがない）', '×'], ['イ', 'She stayed there for four days.', '○'], ['ウ', 'with her friend（友だちと）', '×'], ['エ', 'She bought me a glass cup（母が Emily に）', '×']]))], ['エ：「だれが」「だれに」が逆になっている']),
    ('下線部について，あなたは，将来あなたが海外に行くならどこに行きたいかについて，Emily に英語でメールを書きます。〔条件〕に従い，Emily に伝わるように，A に3文以上の英文を書いて，メールを完成させなさい。（6点）'
     + box('Hi, Emily. Thank you for your e-mail.<br>【 A 】<br>See you, Yuki') + '<p>〔条件〕① 1文目は，あなたが行きたい国を書きなさい。　② 2文目以降は，①の国で何をしたいか，2文以上で書きなさい。</p>', 26, '行きたい国と，したいこと（3文以上）',
     '（例）I want to go to France. I want to see the Eiffel Tower. I also want to eat French food there.',
     [('1文目：行きたい国', '<p>I want to go to ＋ 国名.（国名は大文字で始める）</p>'),
      ('2文目以降：したいことを2つ', tbl([['型', '例'], ['I want to see ～.', 'I want to see famous buildings.'], ['I also want to eat ～ there.', 'I also want to eat pizza there.'], ['I want to talk with ～.', 'I want to talk with people there in English.']]))],
     ['× I want to go to france → 国名は大文字', '× 2文目以降が1文だけ → 合計3文以上にする', '× I want to going → want to ＋ 原形']),
]
