# -*- coding: utf-8 -*-
from ek import *   # noqa
U, FIELD = '大問3', '英語'
T = '2021 英語（学力検査）類題プリント　大問3'
SUB = '本番 大問3（中学生の体験談：並べかえ・文の挿入・語句の選択・英問英答（want 人 to）・内容一致）問1〜問5 と同じ型'
BSUB = '大問3 全5問（18点）。時間のめやす 12分'

A = [
    ('問1', 'start ～ing ／ when I was ～ の並べかえ', [
        ('〔 swimming / I / when / was 〕<br>I started〔　　　　〕seven.', 6),
        ('〔 I / was / soccer / playing / when 〕<br>My brother started〔　　　　〕in the first grade, too.（「ぼくが1年生のとき」）', 6)],
     [('swimming when I was', '<p>start ～ing「～し始める」→ when I was ＋ 年れい。</p>'), ('playing soccer when I was', '<p>playing のうしろに目的語 soccer。when のあとは〈主語＋動詞〉。</p>')],
     'started ＋ ～ing（何を）→ when ＋ 主語 ＋ 動詞（いつ）'),
    ('問2', '1文を入れる場所（he・she が指す人を見る）', [
        ('次の1文を入れる場所を【ア】【イ】から選びなさい。<br><i>But she didn\'t give up.</i><br>I went to the park with my sister. 【ア】 She fell off her bike many times. 【イ】 Finally, she could ride it.', 6),
        ('次の1文を入れる場所を【ア】【イ】から選びなさい。<br><i>He was very kind.</i><br>I met a man at the station. 【ア】 He showed me the way to the museum. 【イ】 I was tired, so I went home.', 6)],
     [('イ', '<p>「何度も転んだ」→ But「あきらめなかった」→「ついに乗れた」。</p>'), ('ア', '<p>「男の人に会った」→「親切だった」→「道を教えてくれた」。</p>')],
     '入れる文の主語（she・he）がだれかを前の文で確かめる'),
    ('問3', 'あとの流れから（　）を選ぶ（still ～「今でも～」）', [
        ('I found my old bike. I was glad that I could（　）it. I rode it to school.　ア still ride　イ never ride　ウ lose', 4),
        ('My grandfather\'s watch is very old, but he can（　）it. He looks at it every day.　ア still use　イ break　ウ sell', 4)],
     [('ア', '<p>うしろの「学校まで乗った」→ まだ乗れる。</p>'), ('ア', '<p>「毎日見る」→ まだ使える。</p>')],
     '空欄の前と後ろの両方から考える'),
    ('問4', 'want 人 to ～（人に～してほしい）', [
        ('「私は弟にこの本を読んでほしい。」<br>I want（　　　　）this book.', 6),
        ('本文：<i>I gave her my old racket because I wanted her to play tennis with me.</i><br>Q: Why did the writer give her the racket? A: Because the writer wanted her（　　　）.', 8)],
     [('my brother to read', '<p>want ＋ 人 ＋ to ＋ 動詞の原形。</p>'), ('to play tennis with the writer', '<p>答えでは me を the writer（または him/her）にかえる。</p>')],
     'want ＋ 人 ＋ to ＋ 原形'),
]

PSG = psg('''
My little brother, Sho, is six years old. Last month, he said to me, "I want to play the piano like you."

I started〔 the piano / was / when / playing / I 〕six years old, too. 【A】 At that time, my mother taught me patiently.

The next day, I took out a small, old keyboard from the closet because I wanted my brother to practice with it. 【B】 I cleaned it up. I was glad that we could（　）it.

That weekend, we began to practice with the keyboard. It was hard for Sho to move his fingers well. 【C】 So, I tried to teach him patiently like my mother.

Now, he can play a short song. We are going to play it together for our grandparents next month.
''', [('patiently', '忍耐強く，根気よく'), ('keyboard', '電子キーボード'), ('closet', '物入れ'), ('finger', '指')])
PSG = PSG.replace('font-size:12pt', 'font-size:11pt').replace('line-height:1.75', 'line-height:1.6').replace('grid-template-columns:1fr 1fr', 'grid-template-columns:1fr 1fr 1fr 1fr')
BPRE = ['<p>次は，中学生の Kana が英語の授業で書いた作文です。これを読んで，問1〜問5に答えなさい。（18点）</p>' + PSG]
BPRE_ANS = ['<p><b>本文（もう一度）</b></p>' + PSG]

B = [
    ('〔 the piano / was / when / playing / I 〕内のすべての語句を，本文の流れに合うように，正しい順序に並べかえて書きなさい。（4点）<br>I started〔　　　　　　〕six years old, too.', 2, '並べかえ', 'playing the piano when I was',
     [('「何を始めたか」→「いつ」', flow(['I started', 'playing the piano（ピアノをひくことを）', 'when I was（私が～だったとき）', 'six years old']))],
     ['× when I was playing the piano → 何を始めたかがなくなる', '× playing when I was the piano → the piano は playing のすぐあと']),
    ('本文中の【A】〜【C】のいずれかに，<i>But he didn\'t give up and practiced every day.</i> という1文を補います。どこに補うのが最も適切ですか。【A】〜【C】の中から一つ選び，その記号を書きなさい。（3点）', 0, '文の挿入', 'C',
     [('he ＝ Sho。Sho が練習している場面をさがす', tbl([['場所', '前後の内容', '○×'], ['【A】', '私（Kana）が昔ピアノを始めた話', '×'], ['【B】', 'キーボードを出した（まだ練習していない）', '×'], ['【C】', 'Sho は指をうまく動かせない → But あきらめずに練習 → So 私も根気よく教えた', '○']]))],
     ['But の前は「うまくいかない」内容になっているか確かめる']),
    ('下線部について，（　）にあてはまる最も適切なものを，次のア〜エの中から一つ選び，その記号を書きなさい。（3点）' + ch('still play', 'never sell', 'wait for', 'even break', cols=4), 4, '語句の選択', 'ア',
     [('前とうしろを見る', '<p>前：古いキーボードをきれいにして音を確かめた。うしろ：そのキーボードで練習を始めた → まだひける → <b class="r">still play</b>。</p>')], ['イ「決して売らない」，エ「こわすことさえ」は流れに合わない']),
    ('本文の内容に関する次の質問の答えとなるように，（　）に適切な英語を書きなさい。（4点）<br>Question: Why did Kana take out the small, old keyboard from the closet?<br>Answer: Because she wanted her（　　　　　　）.', 2, '英問英答', 'brother to practice with it',
     [('because のうしろ', '<p>... because I wanted <b class="r">my brother to practice with it</b>.</p>'), ('答えの文に合わせる', '<p>答えにはもう her があるので my はいらない → her（brother to practice with it）。</p>')],
     ['× her my brother → my はとる', '× brother practice → want 人 to ～ の to をわすれない']),
    ('本文の内容と合うものを，次のア〜エの中から一つ選び，その記号を書きなさい。（4点）'
     + ch('Kana told Sho to play the piano.', 'Kana\'s mother helped her learn the piano.', 'Kana bought Sho a new keyboard.', 'Sho played a song for his grandparents last month.', cols=2), 4, '内容一致', 'イ',
     [('1つずつ本文と比べる', tbl([['', '本文', '○×'], ['ア', 'Sho が自分から「ひきたい」と言った', '×'], ['イ', 'At that time, my mother taught me patiently.（ピアノを習い始めたとき）', '○'], ['ウ', '新しいのではなく古いキーボードを出した', '×'], ['エ', 'next month（来月）に演奏する予定', '×']]))],
     ['エは本文の言葉を使っているが，時がちがう（last ↔ next）']),
]
