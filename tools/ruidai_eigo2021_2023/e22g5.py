# -*- coding: utf-8 -*-
from ek import *   # noqa
U, FIELD = '大問5', '英語'
T = '2022 英語（学力検査）類題プリント　大問5'
SUB = '本番 大問5（海外の友だちからのメール：1語のぬき出し・内容一致・将来の夢を3文以上）問1〜問3 と同じ型'
BSUB = '大問5 全3問（12点）。時間のめやす 12分'

A = [
    ('問1', '本文から1語をぬき出す（言いかえ）', [
        ('本文：<i>I like this song the best of all.</i><br>This song is my（　）song.', 6),
        ('本文：<i>We read the book again and again.</i><br>We read the book many（　）.', 6)],
     [('favorite', '<p>like ～ the best ＝ favorite「いちばん好きな」。</p>'), ('times', '<p>again and again ＝ many times「何度も」。</p>')],
     '問題の文と本文で同じ意味の所をさがす'),
    ('問2', '内容一致（日本語の選択肢・回数と順番）', [
        ('本文：<i>I have visited Kyoto three times.</i>　合うもの：ア 京都に3回行ったことがある　イ 京都に3日間いた', 4),
        ('本文：<i>My sister showed me the picture last week. Before that, I didn\'t know about it.</i>　合うもの：ア 先週はじめてその写真を知った　イ 前からその写真を知っていた', 4)],
     [('ア', '<p>three times ＝ 3回。</p>'), ('ア', '<p>Before that（それより前）は知らなかった → 先週はじめて。</p>')],
     '回数（times）・時（before / after）を本文と比べる'),
    ('問3', '将来の夢（I want to be ～）', [
        ('「私は将来，看護師になりたいです。」を英語で書きなさい。', 10),
        ('その理由を1文で書きなさい（「病気の人を助けたいから」）。', 10)],
     [('I want to be a nurse in the future.', '<p>want to be ＋ 職業。a を忘れない。</p>'), ('I want to help sick people.', '<p>理由は want to ～ や because ～ で。</p>')],
     '1文目＝夢，2文目以降＝理由・そのためにしていること'),
]

PSG = psg('''
Hi, Haruka. How are you? Last month, my sister and I found an old comic book in our grandfather's room. It was about a boy who traveled to the moon. We read it together, and we liked it very much. We read it again and again, and it became our favorite book.

The comic book was written about fifty years ago. My grandfather bought it when he was a child. He said, "When I was young, many children wanted to go to space." Now I also want to be an * astronaut in the future. I'm studying science hard, and I run every morning to stay healthy.

My sister wants to be a writer. She says, "I want to write a story that many children will love, like this book."

By the way, <u>what is your dream for the future?</u> Please tell me about it.

Your friend, Lucas
''', [('astronaut', '宇宙飛行士')])
BPRE = ['<p>次は，Haruka がアメリカの友だちの Lucas から受け取ったメールです。これを読んで，問1〜問3に答えなさい。（12点）</p>' + PSG]
BPRE_ANS = ['<p><b>本文（もう一度）</b></p>' + PSG]

B = [
    ('本文の内容に合うように，次の英文の（　）にあてはまる最も適切な1語を，本文中から抜き出して書きなさい。（3点）<br>After Lucas and his sister read the old comic book, it became their（　）book.', 6, 'ぬき出し', 'favorite',
     [('「読んだあと」の所をさがす', '<p>1段落目：We read it again and again, and it became our <b class="r">favorite</b> book.</p>')], ['× old → 「古い」は読む前からのこと。読んだあとで変わったのは favorite']),
    ('本文の内容と合うものを，次のア〜エの中から一つ選び，その記号を書きなさい。（3点）'
     + ch('Lucas は，このメールを書くまでに何度もそのマンガを読んだ。', 'Lucas の祖父は宇宙飛行士で，月に行ったことがある。', 'Lucas は先月，祖父にそのマンガを買ってもらった。', 'Lucas の妹は，将来宇宙飛行士になりたいと思っている。', cols=1), 4, '内容一致', 'ア',
     [('1つずつ本文と比べる', tbl([['', '本文', '○×'], ['ア', 'We read it again and again（何度も）', '○'], ['イ', '月に行ったのはマンガの少年', '×'], ['ウ', '先月「見つけた」。買ったのは祖父が子どものころ', '×'], ['エ', '妹は writer（作家）', '×']]))], ['ウ：「先月」「祖父」は本文にあるが，できごとがちがう']),
    ('下線部について，あなたの将来の夢について，〔条件〕に従い，Lucas に伝わるように，A に3文以上の英文を書いて，メールを完成させなさい。（6点）'
     + box('Hi, Lucas. Thank you for your e-mail.<br>　　　<b>A</b><br>See you, Haruka')
     + box('〔条件〕① 1文目は，あなたの将来の夢を，I want to に続けて書きなさい。<br>② 2文目以降は，1文目について具体的に，2文以上で書きなさい。'), 26, '条件英作文',
     '（例）I want to be a doctor in the future. I want to help many sick people. So I\'m studying hard every day.',
     [('1文目：夢', '<p>I want to <b>be a teacher</b>. ／ I want to <b>work in a foreign country</b>. ／ I want to <b>open my own cake shop</b>.</p>'),
      ('2文目以降：理由・していること', tbl([['書くこと', '英文の例'], ['理由', 'I like teaching children. ／ I want to help sick people.'], ['きっかけ', 'My teacher was very kind to me.'], ['していること', 'I\'m studying English hard every day.']])),
      ('書いたら確かめる', '<p>3文以上か／want to のあとは原形か／職業に a・an をつけたか。</p>')], ['× I want to be teacher → ○ a teacher', '2文目以降が1文目と関係ないと条件②に合わない']),
]
