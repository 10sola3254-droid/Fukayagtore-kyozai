# -*- coding: utf-8 -*-
from ek import *   # noqa
U, FIELD = '大問3', '英語'
T = '2022 英語（学力検査）類題プリント　大問3'
SUB = '本番 大問3（中学生の体験談：文の挿入・語句の選択・並べかえ（現在完了進行形）・英問英答・内容一致）問1〜問5 と同じ型'
BSUB = '大問3 全5問（18点）。時間のめやす 12分'

A = [
    ('問1', '1文を入れる場所を選ぶ（But の前後は反対）', [
        ('次の1文を入れるのに最も適切な場所を【ア】【イ】から選びなさい。<br><i>But it was very hard for me.</i><br>My sister can swim very fast. 【ア】 I tried to swim like her. 【イ】 So I practiced every day.', 6),
        ('次の1文を入れる場所を【ア】【イ】から選びなさい。<br><i>But he didn\'t give up.</i><br>Ken lost the first game. 【ア】 He was very sad. 【イ】 He practiced harder and won the next game.', 6)],
     [('イ', '<p>「姉のように泳ごうとした」→ But「でも，ぼくには難しかった」→ So「だから毎日練習した」。</p>'), ('イ', '<p>「とても悲しかった」→ But「あきらめなかった」→「もっと練習して勝った」。</p>')],
     'But の前とうしろが「反対」，うしろの文ともつながるか'),
    ('問2', 'あとのできごとから（　）を決める', [
        ('I（　）the bike I bought ten years ago. I ride it every day.　ア still use　イ never use　ウ often lose', 4),
        ('My father（　）the letter from his friend. He showed it to me last night.　ア threw away　イ still keeps　ウ forgot', 4)],
     [('ア still use', '<p>「毎日乗る」→ 今でも使っている。</p>'), ('イ still keeps', '<p>「昨夜見せてくれた」→ 今でも持っている。</p>')],
     '空欄のうしろの文がヒント。still ＝「今でも」'),
    ('問3', 'have been ～ing（ずっと～している）の並べかえ', [
        ('I〔 been / have / waiting 〕for you since ten.', 8),
        ('She〔 been / has / studying / English 〕for three years.', 8)],
     [('have been waiting', '<p>have → been → ～ing の順。</p>'), ('has been studying English', '<p>主語が She なので has。目的語（English）は ～ing のうしろ。</p>')],
     'have（has）→ been → 動詞の ing → 目的語'),
    ('問4', '英問英答（Because ～）', [
        ('本文：<i>I was surprised because my brother could speak French.</i><br>Q: Why was the writer surprised? A: Because his brother（　　）.', 8),
        ('本文：<i>She was happy to get a letter from her friend.</i><br>Q: Why was she happy? A: Because she（　　）.', 8)],
     [('could speak French', '<p>because のうしろをそのまま使う。</p>'), ('got a letter from her friend', '<p>to get（不定詞）を過去形 got にして文にする。</p>')],
     '本文の because・so・to ～ の所が理由'),
    ('問5', '内容一致（英語の選択肢）', [
        ('本文：<i>Yuki started to play the piano when she was five.</i>　合うもの：ア Yuki began the piano at the age of five.　イ Yuki began the piano five years ago.', 4),
        ('本文：<i>Tom didn\'t know how to use chopsticks.</i>　合うもの：ア Tom could use chopsticks well.　イ Tom couldn\'t use chopsticks.', 4)],
     [('ア', '<p>when she was five ＝ at the age of five（言いかえ）。</p>'), ('イ', '<p>didn\'t know how to use ＝ couldn\'t use。</p>')],
     '本文と同じ言葉より「同じ意味の言いかえ」をさがす'),
]

PSG = psg('''
Last year, we had a cooking class at school. We made curry and rice. My friend Mei cooked very well because she often cooked dinner with her mother. 【A】 Then our teacher, Ms. Ueda, said to me, "Practice at home. You will get better."

When I got home, I told my grandmother about the class. "Oh, I see. Do you want to see my old recipe book? I（　）the book I used when I was young," she said. She brought it from her room. I opened the book, and I found that all the recipes were written in English! I didn't know that my grandmother wrote recipes in English, so I was surprised. 【B】

She smiled and said, "I lived in London for three years when I was young." She taught me how to cook her curry with the book. 【C】 I〔 been / have / learning / how 〕to cook from her since then. Last Sunday, I cooked curry for my family, and they said, "It's delicious!" I want to make an English recipe book like hers someday.
''', [('recipe', 'レシピ，作り方'), ('London', 'ロンドン'), ('delicious', 'とてもおいしい')])
BPRE = ['<p>次は，中学生の Sota が英語の授業で書いた作文です。これを読んで，問1〜問5に答えなさい。（18点）</p>' + PSG]
BPRE_ANS = ['<p><b>本文（もう一度）</b></p>' + PSG]

B = [
    ('本文中の【A】〜【C】のいずれかに，<i>But it was very difficult for me to cook well.</i> という1文を補います。どこに補うのが最も適切ですか。【A】〜【C】の中から一つ選び，その記号を書きなさい。（3点）', 4, '文の挿入', 'A',
     [('But の前は「反対の内容」', '<p>補う文「でも，ぼくにはうまく料理するのはとても難しかった」。</p>' + tbl([['場所', '直前の内容', '○×'], ['【A】', 'Mei はとても上手に料理した → But ぼくには難しい → 先生「家で練習して」', '○'], ['【B】', 'レシピが英語でおどろいた', '×'], ['【C】', '祖母が作り方を教えてくれた', '×']]))], ['うしろの文（先生の助言）ともつながるかも確かめる']),
    ('下線部について，（　）にあてはまる最も適切なものを，次のア〜エの中から一つ選び，その記号を書きなさい。（3点）' + ch('still keep', 'never read', 'always forget', 'must lose', cols=4), 4, '語句の選択', 'ア',
     [('空欄のあとを読む', '<p>このあと祖母は部屋からその本を持ってくる → 今でも持っている → <b class="r">still keep</b>（今でも保管している）。</p>')], ['空欄の前だけで決めない。うしろのできごとがヒント']),
    ('〔 been / have / learning / how 〕内のすべての語を，本文の流れに合うように，正しい順序に並べかえて書きなさい。（4点）<br>I〔　　　　　　〕to cook from her since then.', 6, '並べかえ', 'have been learning how',
     [('since then がヒント', '<p>「それ以来ずっと習っている」→ 現在完了進行形 have been ～ing。</p>'), ('型にあてはめる', flow(['I', 'have', 'been', 'learning', 'how（to cook：料理の仕方）']))], ['× have learning been → ○ been は have のすぐあと', '× how have been learning → ○ how は to cook の前']),
    ('本文の内容に関する次の質問の答えとなるように，（　）に適切な英語を書きなさい。（4点）<br>Question: Why was Sota surprised when he opened the recipe book?<br>Answer: Because he didn\'t know that his grandmother（　　　　　）.', 8, '英問英答', 'wrote recipes in English',
     [('so（だから）の前が理由', '<p>I didn\'t know that my grandmother <b class="r">wrote recipes in English</b>, so I was surprised.</p>')], ['× write → 本文と同じ過去形 wrote（that のあとも過去の文）']),
    ('本文の内容と合うものを，次のア〜エの中から一つ選び，その記号を書きなさい。（4点）'
     + ch('Mei didn\'t like cooking because it was difficult for her.', 'Sota\'s grandmother lived in London when she was young.', 'Ms. Ueda taught Sota how to cook curry at his house.', 'Sota\'s family didn\'t like the curry he cooked.', cols=1), 4, '内容一致', 'イ',
     [('1つずつ本文と比べる', tbl([['', '本文', '○×'], ['ア', 'Mei cooked very well', '×'], ['イ', 'I lived in London for three years when I was young', '○'], ['ウ', '教えたのは祖母（She taught me）', '×'], ['エ', 'they said, "It\'s delicious!"', '×']]))], ['ウ：本文の言葉（how to cook）を使っているが，教えた人がちがう']),
]
