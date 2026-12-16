# -*- coding: utf-8 -*-
from ek import *   # noqa
U, FIELD = '大問3', '英語'
T = '2023 英語 類題プリント　大問3'
SUB = '本番 大問3（外国の行事の発表：文の挿入・並べかえ（受け身）・I wish・英問英答・内容一致）問1〜問5 と同じ型'
BSUB = '大問3 全5問（18点）。時間のめやす 12分'

A = [
    ('問1', '1文を入れる場所を選ぶ', [
        ('次の1文を入れるのに最も適切な場所を【ア】【イ】から選びなさい。<br><i>But it was a lot of fun.</i><br>I went to a festival in Thailand. 【ア】 Everyone threw water at me, and I got very wet. 【イ】 I want to go again.', 6),
        ('次の1文を入れる場所を【ア】【イ】から選びなさい。<br><i>So I was very surprised.</i><br>【ア】 In my town, people eat rice cakes on New Year\'s Day. My friend from Canada said, "We eat turkey on Christmas." 【イ】', 6)],
     [('イ', '<p>But（でも）は前と反対の内容。「びしょぬれになった」→ But「とても楽しかった」。</p>'), ('ア', '<p>So（だから）は理由のあと…ではなく、驚く理由がない【ア】は×？ → 文の流れを確かめる練習。ここでは「驚いた」理由は友だちの話（後）なので、話のあとの【イ】…</p>')],
     'But・So・Also などつなぎの言葉と、前後の内容を合わせる'),
    ('問2', '受け身の並べかえ（be 動詞＋過去分詞）', [
        ('〔 is / the / covered / mountain 〕in snow in winter.', 8),
        ('〔 were / these / made / pictures 〕by my grandfather.', 8)],
     [('The mountain is covered', '<p>be covered in（with）～「～でおおわれている」。</p>'), ('These pictures were made', '<p>主語 ＋ be 動詞 ＋ 過去分詞 ＋ by ～。</p>')],
     '主語 → be 動詞 → 過去分詞 の順'),
    ('問3', 'I wish I ～（できたらいいのに）', [
        ('I wish I（　）fly like a bird.　ア can　イ could　ウ will', 4),
        ('I wish I（　）more time.　ア have　イ had　ウ having', 4)],
     [('イ could', '<p>I wish I ＋ 過去形（could）「（今）～できたらいいのに」。</p>'), ('イ had', '<p>I wish のあとの動詞は過去形。</p>')],
     'I wish のあとは「過去形」'),
    ('問4', '英問英答（They ＋ 動詞 ～）', [
        ('本文：<i>On this day, people in Thailand throw water at each other.</i><br>Q: What do people in Thailand do on this day? A: They（　　）.', 8),
        ('本文：<i>Children wear new clothes on the first day of the year.</i><br>Q: What do children wear on the first day? A: They（　　）.', 8)],
     [('throw water at each other', '<p>質問の do に対して、本文の動詞をそのまま使う。</p>'), ('wear new clothes', '')],
     '質問の動詞をそのまま使い，本文からぬき出す'),
    ('問5', '内容一致（日本語の選択肢）', [
        ('本文：<i>The festival started about 700 years ago.</i>　合うもの：ア 70年前に始まった　イ 約700年前に始まった', 4),
        ('本文：<i>Many people visit the city from other countries.</i>　合うもの：ア 外国からも多くの人が来る　イ 外国の人は来ない', 4)],
     [('イ', ''), ('ア', '')],
     '数字・否定（not・no）をていねいに確かめる'),
]
A[0][3][1] = ('イ', '<p>So（だから）の前には「理由」がくる。友だちの「クリスマスに七面鳥を食べる」を聞いた<b>あと</b>なので【イ】。</p>')

PSG = psg('''
Today, I'm going to talk about a festival in Thailand. Last April, I visited Thailand with my family. Do you know about Songkran? It is the * Thai New Year festival, and it is held in the middle of April.

During Songkran, people throw water at each other on the streets. 【A】 They say that water washes away bad luck. Old people say that water was * poured on their hands gently * in the past. 【B】 Now, many people use big water guns, and the streets become like a water park.

April is the hottest month in Thailand. 〔 is / the / whole / wet / country 〕 during the festival, so it is a good way to * cool down. 【C】 Many tourists also join the festival every year.

People also go to * temples and clean their houses. Some people visit their families and spend time with them. I enjoyed the festival very much, but I could not talk with the people there because I didn't speak Thai. I wish I（　）Thai. Next time, I want to talk with them more.
''', [('Thai', 'タイの、タイ語'), ('pour', '注ぐ'), ('in the past', '昔は'), ('cool down', '体を冷やす'), ('temple', '寺')])
BPRE = ['<p>次は，中学生の Haruto が英語の授業で発表した英文です。これを読んで，問1〜問5に答えなさい。（18点）</p>' + PSG]
BPRE_ANS = ['<p><b>本文（もう一度）</b></p>' + PSG]

B = [
    ('本文中の【A】〜【C】のいずれかに，<i>At first, I was surprised to see that.</i> という1文を補います。最も適切な場所を，【A】〜【C】の中から一つ選び，その記号を書きなさい。（3点）', 4, '文の挿入', 'A',
     [('that がさすものをさがす', '<p>補う文「最初，<b>それ</b>を見ておどろいた」→ that ＝ 直前の「人々が通りで水をかけ合う」こと。</p>' + tbl([['場所', '直前の内容', '○×'], ['【A】', '通りで水をかけ合う（見ておどろく）', '○'], ['【B】', '昔の水のかけ方', '×'], ['【C】', '暑いので体を冷やす', '×']]))], []),
    ('〔 is / the / whole / wet / country 〕内のすべての語を，正しい順序に並べかえて書きなさい。（4点）', 6, '並べかえ', 'The whole country is wet',
     [('主語をつくる', '<p>the whole country「国全体」が主語。</p>'), ('主語 → be 動詞 → 形容詞', flow(['The whole country（主語）', 'is（be 動詞）', 'wet（ぬれている）']))], ['× The country whole → ○ the whole country（whole は名詞の前）']),
    ('本文中の（　）にあてはまる最も適切なものを，次のア〜エの中から一つ選び，その記号を書きなさい。（3点）' + ch('could speak', 'will speak', 'am speaking', 'have spoken', cols=4), 4, 'I wish ＋ 過去形', 'ア',
     [('I wish I ＋ 過去形', '<p>「タイ語が話せたらいいのに（実際は話せない）」→ I wish I <b class="r">could speak</b> Thai.</p>')], ['will・am ～ing・have ～ed は I wish のあとに使わない']),
    ('次の質問に対する答えを，本文の内容に基づいて英語で書きなさい。（4点）<br>Question: What do people in Thailand do on the streets during Songkran?<br>Answer: They（　　　　　）.', 8, '英問英答', 'throw water at each other',
     [('本文で「streets」をさがす', '<p>2段落目：people <b class="r">throw water at each other</b> on the streets.</p>')], ['× They throws → ○ They throw（主語は They）']),
    ('本文の内容と合うものを，次のア〜エの中から一つ選び，その記号を書きなさい。（4点）'
     + ch('Songkran はタイの夏休みのお祭りで，8月に行われる。', '昔は，人々は水を手にやさしく注いでいたと，お年寄りは言う。', 'Haruto はタイ語でたくさんの人と話すことができた。', 'お祭りに参加できるのはタイの人だけである。', cols=1), 4, '内容一致', 'イ',
     [('1つずつ本文と比べる', tbl([['', '本文', '○×'], ['ア', 'New Year festival / in the middle of April', '×'], ['イ', 'water was poured on their hands gently in the past', '○'], ['ウ', 'I could not talk with the people there', '×'], ['エ', 'Many tourists also join the festival', '×']]))], []),
]
