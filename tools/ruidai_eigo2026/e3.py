# -*- coding: utf-8 -*-
from ek import *   # noqa
U, FIELD = '大問3', '英語'
T = '2026 英語 類題プリント　大問3'
SUB = '本番 大問3（発表文：文の挿入・並べかえ・語選択・英問英答・内容一致）問1〜問5 と同じ型'
BSUB = '大問3 全5問（18点）。時間のめやす 10分'

A = [
    ('問1', '文の挿入（どこに入るか）', [
        ('次の文が入る場所を【A】【B】から選びなさい。<br>入れる文：<i>So I decided to join it.</i><br>I heard about a volunteer event at the park. 【A】 I wanted to help my town. 【B】 It was a lot of fun.', 4),
        ('次の文が入る場所を【A】【B】から選びなさい。<br>入れる文：<i>That surprised me.</i><br>My grandmother is 80 years old. 【A】 She uses a smartphone every day. 【B】 I want to learn from her.', 4)],
     [('【B】', '<p>So（だから）の前に理由「町を助けたかった」が必要。it ＝ the volunteer event。</p>'), ('【B】', '<p>That ＝ 前の文「80歳で毎日スマホを使う」。驚いた内容が直前にある所。</p>')],
     '入れる文の「代名詞（it・that）」「つなぎ言葉（So・But）」が指すものを前の文にさがす'),
    ('問2', '並べかえ（動詞＋人＋that 〜）', [
        ('〔 me / that / told / my teacher 〕 the book was interesting.', 8),
        ('〔 us / showed / the guide / how 〕 to use the machine.', 8)],
     [('My teacher told me that', '<p>tell ＋ 人 ＋ that 〜「人に〜と言う」。</p>'), ('The guide showed us how', '<p>show ＋ 人 ＋ how to 〜「人に〜のしかたを見せる」。</p>')],
     '「主語 → 動詞 → 人 → もの・that」の順'),
    ('問3', '文脈に合う形容詞', [
        ('Using my own bottle is a（　）idea. I don\'t need to buy plastic bottles.' + ch('bad', 'good', 'slow', 'sad', cols=4), 4),
        ('This bag is very（　）. I can carry it easily with one hand.' + ch('heavy', 'light', 'dark', 'old', cols=4), 4)],
     [('イ', '<p>あとの文「買わなくてよい」→ よいこと → good。</p>'), ('イ', '<p>「片手で楽に運べる」→ 軽い light。</p>')],
     '空欄の前後の文が「プラス」か「マイナス」かで決める'),
    ('問4', '英問英答（本文の言いかえ）', [
        ('本文：<i>A "my bag" is a bag that we bring when we go shopping.</i><br>Q: What is a "my bag"? A: It is a bag that we（　　　　）when we go shopping.', 8),
        ('本文：<i>She started the club because she wanted to help animals.</i><br>Q: Why did she start the club? A: Because she（　　　　　）.', 8)],
     [('bring', '<p>本文の that 以下をそのまま使う。</p>'), ('wanted to help animals', '<p>because の後ろをぬき出し，主語 she に合わせる。</p>')],
     '質問の語を本文でさがし，その文の後ろ半分を使う'),
    ('問5', '内容一致', [
        ('本文に「Many people don\'t know about it yet.」とあります。合うものを選びなさい。' + ch('Everyone knows it well.', 'Not many people know it now.', cols=1), 4),
        ('本文に「It is cheap and easy to use.」とあります。合うものを選びなさい。' + ch('It costs a lot of money.', 'It doesn\'t cost much.', cols=1), 4)],
     [('イ', '<p>not … yet「まだ〜ない」＝ not many people。</p>'), ('イ', '<p>cheap ＝ doesn\'t cost much（安い）。</p>')],
     '本文と同じ意味の「言いかえ」を選ぶ（同じ単語の選択肢はひっかけに注意）'),
]

PSG = psg('''
Do you know how much food is thrown away in Japan? This is a big problem for everyone. Every year, a lot of food that we can still eat becomes * waste. This is called * food loss. 【 A 】

Today, I would like to tell you about a * food bank. A food bank is a group that * collects food which people don't need and gives it to people who need it.

Last month, I visited a food bank in my city with my mother. There were many boxes of rice, * canned food, and snacks. 〔 me / that / told / a staff member 〕 some of the food came from students like us. 【 B 】

I think joining food bank activities is <u>a（　　　）way</u> to reduce food loss. We can help people and the * environment at the same time. If you have food that you will not eat at home, why don't you bring it to a food bank? 【 C 】
''', [('waste', 'ごみ'), ('food loss', 'フードロス（食品ロス）'), ('food bank', 'フードバンク'), ('collect ～', '～を集める'), ('canned food', '缶詰'), ('environment', '環境')])

BPRE = ['<p>次は，food bank（フードバンク）について Yui がクラスで発表した英文です。これを読んで，問1〜問5に答えなさい。（18点）</p>' + PSG]
BPRE_ANS = ['<p><b>本文（もう一度）</b></p>' + PSG]

B = [
    ('本文中の【 A 】〜【 C 】のいずれかに，<i>I was glad to hear that.</i> という1文を補います。どこに補うのが最も適切ですか。【 A 】〜【 C 】の中から一つ選び，その記号を書きなさい。（3点）', 4, '文の挿入', '【 B 】',
     [('that が指すものをさがす', '<p>I was glad to hear <b>that</b>.「それを聞いてうれしかった」→ 直前に「聞いた内容」が必要。</p>'), ('【B】の直前', '<p>「スタッフが，食べ物の一部は私たちのような生徒から来たと教えてくれた」→ 聞いてうれしい内容。</p>')], ['【A】の前は問題（food loss）なので「うれしい」は合わない']),
    ('〔　　〕内のすべての語を，本文の流れに合うように，正しい順序に並べかえて書きなさい。（4点）', 8, '並べかえ', 'A staff member told me that',
     [('主語をさがす：a staff member（文の最初 → A は大文字）', ''), ('tell ＋ 人 ＋ that 〜', '<p><b>A staff member</b>（主語）<b>told</b>（動詞）<b>me</b>（人）<b>that</b> some of the food …</p>')], ['文の最初なので A を大文字に']),
    ('下線部について，（　　　）にあてはまる最も適切なものを，次のア〜エの中から一つ選び，その記号を書きなさい。（3点）' + ch('good', 'bad', 'slow', 'difficult', cols=4), 4, '語の選択', 'ア',
     [('次の文を見る', '<p>We can help people and the environment at the same time.「人と環境を同時に助けられる」→ プラスの内容 → <b class="r">good</b>。</p>')], []),
    ('本文の内容に関する次の質問の答えとなるように，（　　　）に適切な英語を書きなさい。（4点）<br>Question: What is a food bank?<br>Answer: It is a group that（　　　　　　　　）to people who need it.', 10, '英問英答', 'collects food which people don\'t need and gives it',
     [('本文：A food bank is a group that …', '<p>2段落目の文の that 以下をそのまま使う：collects food which people don\'t need and gives it（to people who need it）。</p>')], ['to people who need it は答えの文にもうあるので書かない']),
    ('本文の内容と合うものを，次のア〜エの中から一つ選び，その記号を書きなさい。（4点）'
     + ch('Food loss is not a problem in Japan.', 'Yui visited a food bank with her friends.', 'A food bank gives food to people who need it.', 'Yui says we should buy more food.', cols=1), 4, '内容一致', 'ウ',
     [('1つずつ本文と比べる', tbl([['', '本文', '○×'], ['ア', 'This is a big problem', '×'], ['イ', 'with my mother', '×'], ['ウ', 'gives it to people who need it', '○'], ['エ', '家の食べ物を持っていこう', '×']]))], []),
]
