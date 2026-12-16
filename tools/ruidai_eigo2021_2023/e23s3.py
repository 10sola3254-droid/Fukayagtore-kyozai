# -*- coding: utf-8 -*-
from ek import *   # noqa
U, FIELD = '大問3', '英語'
T = '2023 英語《学校選択》 類題プリント　大問3'
SUB = '本番 学校選択 大問3（ものの歴史と文化の長文：英問英答・意見を日本語で・語形変化・文の補充・並べかえ・まとめ文）と同じ型'
BSUB = '大問3 全6問（34点）。時間のめやす 20分'

A = [
    ('問1', '語群の語を形をかえて入れる', [
        ('（　）に語群から選び，必要なら形をかえて入れなさい。〔 make / become / use 〕<br>This bridge was（　）about 200 years ago.', 6),
        ('同じ語群から。<br>Bicycles have（　）popular around the world.', 6)],
     [('made', '<p>was ＋ 過去分詞（受け身）。</p>'), ('become', '<p>have ＋ 過去分詞（現在完了）。become は become-became-become。</p>')],
     '前の語（be 動詞・have・to）で形を決める'),
    ('問2', 'what ～ will be like の並べかえ', [
        ('I don\'t know〔 like / will / what / be / the weather 〕tomorrow.', 8),
        ('Can you imagine〔 be / our city / what / like / will 〕in 2050?', 8)],
     [('what the weather will be like', '<p>疑問詞 ＋ 主語 ＋ 動詞（間接疑問）。what ～ like「どのようなもの」。</p>'), ('what our city will be like', '')],
     '文の中の疑問文は「疑問詞 ＋ 主語 ＋ 動詞」の順'),
    ('問3', '筆者の意見を日本語で', [
        ('<i>I think we should take care of old things because they have their own stories.</i><br>筆者の意見を日本語で書きなさい。', 10),
        ('<i>In my opinion, more people should use bicycles to protect the environment.</i><br>筆者の意見を日本語で書きなさい。', 10)],
     [('古いものには物語があるので，大切にするべきだ。', '<p>I think ～ / In my opinion ～ のあとが意見。</p>'), ('環境を守るために，もっと多くの人が自転車を使うべきだ。', '')],
     'I think・In my opinion・should のある文が意見'),
]

PSG = psg('''
Do you ride a bicycle to school? Today, there are about one billion bicycles in the world. But do you know how bicycles began?

The first bicycle was（ A ）in Germany about 200 years ago. It had no * pedals, so people had to push the ground with their feet. ①　Later, pedals were added, and people could ride faster. However, the front wheel was very big, and riding it was dangerous.

About 140 years ago, a new type of bicycle with two wheels of the same size was made. ②　Many people began to use it to go to work or school. In Japan, bicycles became popular after a famous company started to make them at a low price.

Now, bicycles are（ B ）in many ways. Some people use them for sports, and others use them to carry * goods in cities. In some countries, the government makes special roads for bicycles. ③

Why are bicycles getting popular again? Bicycles don't * produce CO2, so they are good for the environment. Also, riding a bicycle is good for our health. In my opinion, we should choose bicycles more often when we go to near places. I sometimes think about〔 be / like / will / what / bicycles 〕in the future. Maybe they will fly in the sky!
''', [('pedal', 'ペダル'), ('goods', '品物'), ('produce', '出す')])
BPRE = ['<p>次は，中学生の Rina が書いた英文です。これを読んで，問1〜問6に答えなさい。（34点）</p>' + PSG]
BPRE_ANS = ['<p><b>本文（もう一度）</b></p>' + PSG]

B = [
    ('次の質問に英語で答えなさい。（4点）<br>Why were the first bicycles slow?', 10, '英問英答', '（例）Because they had no pedals.',
     [('「最初の自転車」の段落', '<p>It had no pedals, so people had to push the ground with their feet. → so の前が理由。Later, pedals were added, and people could ride <b>faster</b>.</p>')], ['It → they（質問の主語 bicycles に合わせる）']),
    ('Rina の意見を日本語で書きなさい。（4点）', 10, '意見を日本語で', '近い所に行くときは，もっと自転車を選ぶべきだ。',
     [('In my opinion をさがす', '<p>In my opinion, we should choose bicycles more often when we go to near places.</p>')], ['「自転車は環境によい」は理由。意見は should の文']),
    ('（ A ）（ B ）に入る最も適切な語を，〔 make / use / ride 〕から選び，必要に応じて形をかえて書きなさい。（各3点）', 8, '語形変化', 'A　made　B　used',
     [('A', '<p>The first bicycle <b>was（ A ）</b> → 受け身 → <b class="r">made</b></p>'), ('B', '<p>bicycles <b>are（ B ）</b> in many ways → 受け身 → <b class="r">used</b></p>')], ['× maked → ○ made（不規則）']),
    ('次の3つの文が，本文中の①〜③のいずれかに入ります。最も適切な組み合わせを選びなさい。（4点）<br>'
     'ア　It was much safer.<br>イ　People can ride there safely.<br>ウ　But it was very slow.' + ch('①ア ②イ ③ウ', '①ウ ②ア ③イ', '①イ ②ウ ③ア', '①ウ ②イ ③ア', cols=4), 4, '文の補充', 'イ',
     [('前後とつなぐ', tbl([['場所', '前の内容', '入る文'], ['①', 'ペダルがなく足で地面をおす', 'ウ But it was very slow.'], ['②', '同じ大きさの車輪の自転車', 'ア It was much safer.（前の dangerous と反対）'], ['③', '自転車専用の道', 'イ People can ride there safely.']]))], []),
    ('〔 be / like / will / what / bicycles 〕内のすべての語を，正しい順序に並べかえて書きなさい。（4点）', 6, '並べかえ', 'what bicycles will be like',
     [('間接疑問', flow(['what', 'bicycles（主語）', 'will be（動詞）', 'like']))], ['× what will bicycles be like → 文の中では疑問文の語順にしない']),
    ('次は，本文のまとめです。（1）〜（3）に入る適切な英語を，それぞれ2語で書きなさい。（各3点）'
     + box('The first bicycle didn\'t have pedals. About 140 years ago, people made a bicycle with two wheels of（1）size. Today, bicycles are good for the environment because they（2）CO2. Rina thinks we should use bicycles（3）when we go to near places.'), 12, 'まとめ文（2語ずつ）',
     '(1) the same　(2) don\'t produce　(3) more often',
     [('本文の言いかえをさがす', tbl([['', '本文', '答え'], ['(1)', 'two wheels of the same size', 'the same'], ['(2)', 'Bicycles don\'t produce CO2', 'don\'t produce'], ['(3)', 'choose bicycles more often', 'more often']]))], ['2語の条件を守る（don\'t は1語）']),
]
