# -*- coding: utf-8 -*-
from ek import *   # noqa
U, FIELD = '大問5', '英語'
T = '2026 英語 類題プリント　大問5'
SUB = '本番 大問5（ALTのスピーチ：ぬき出し・内容一致・条件英作文）問1〜問3 と同じ型'
BSUB = '大問5 全3問（12点）。時間のめやす 12分'

A = [
    ('問1', '本文から1語をぬき出す', [
        ('本文：<i>Smartphones are useful because we can find information quickly.</i><br>Smartphones are（　）when we want to find information.', 8),
        ('本文：<i>Walking every day is important for our health.</i><br>Walking every day is（　）for our health.', 8)],
     [('useful', '<p>同じ意味の部分をさがし，形容詞を1語ぬき出す。</p>'), ('important', '')],
     '空欄の前後と同じ言葉を本文でさがす'),
    ('問2', '内容一致（日本語の選択肢）', [
        ('本文：<i>When I was a child, I didn\'t have a computer at home.</i> 合うものを選びなさい。' + ch('子どものころ，家にコンピュータがなかった。', '子どものころ，毎日コンピュータを使った。', cols=1), 4),
        ('本文：<i>More and more people are using e-books.</i> 合うものを選びなさい。' + ch('電子書籍を使う人は増えている。', '電子書籍を使う人は減っている。', cols=1), 4)],
     [('ア', ''), ('ア', '<p>more and more ＝「ますます多くの」→ 増えている。</p>')],
     '「増える・減る」「〜した・しなかった」を正確に'),
    ('問3', '条件英作文（どちらが好きか＋理由2文）', [
        ('「私は家で勉強するほうが好きです。」を英語で書きなさい。（I like studying で始める）', 10),
        ('理由を表す英文を「I can 〜」の形で1文書きなさい。（家で勉強するのが好きな理由）', 10)],
     [('I like studying at home better.', '<p>A と B のどちらが好きか → I like 〜 better.</p>'), ('（例）I can study at my own pace.', '<p>ほかに：I can watch the videos again and again. / I can concentrate in a quiet room.</p>')],
     '1文目「どちらが好きか」→ 2文目以降「理由」＋「具体例」'),
]

PSG = psg('''
Reading has changed a lot * over the years. When I was a junior high school student, I often went to the library to borrow books. I enjoyed the * smell of paper and the sound of turning pages. Paper books are useful when we want to write * notes on the pages.

Today, many people read e-books on their smartphones or * tablets. You can carry hundreds of books in one small * device. You can also make the letters bigger, so e-books are easy to read for older people. However, some reports say that reading on a screen for a long time is not good for our eyes.

I read an * article about a library in Japan. The library started to lend e-books a few years ago. A high school student in the article said, "I was not sure about e-books at first. But now I can borrow books at night, even when the library is closed."

What do you think about reading? Now, I'm going to ask you one question. <u>Which do you like better, reading paper books or reading e-books?</u>
''', [('over the years', '長年にわたって'), ('smell', 'におい'), ('note', 'メモ'), ('tablet', 'タブレット型のコンピュータ'), ('device', '機器'), ('article', '記事')])
BPRE = ['<p>次は，英語の授業で，ALT の Mr. Brown が行ったスピーチです。これを読んで，問1〜問3に答えなさい。（12点）</p>' + PSG]
BPRE_ANS = ['<p><b>本文（もう一度）</b></p>' + PSG]

B = [
    ('本文の内容に合うように，次の英文の（　　）にあてはまる最も適切な1語を，本文中から抜き出して書きなさい。（3点）<br>Paper books are（　　）because we can write notes on the pages.', 6, 'ぬき出し', 'useful',
     [('本文で「notes」を探す', '<p>1段落目：Paper books are <b class="r">useful</b> when we want to write notes on the pages. → when ～ が because ～ に言いかえられている。</p>')], []),
    ('本文の内容と合うものを，次のア〜エの中から一つ選び，その記号を書きなさい。（3点）'
     + ch('Mr. Brown は，中学生のころ，電子書籍をよく読んでいた。', '電子書籍は文字を大きくできるので，高齢の人にも読みやすい。', '記事の高校生は，はじめから電子書籍が好きだった。', '日本の図書館では，電子書籍を貸し出していない。', cols=1), 4, '内容一致', 'イ',
     [('1つずつ本文と比べる', tbl([['', '本文', '○×'], ['ア', 'went to the library to borrow books（紙の本）', '×'], ['イ', 'make the letters bigger, so e-books are easy to read for older people', '○'], ['ウ', 'I was not sure about e-books at first', '×'], ['エ', 'started to lend e-books', '×']]))], []),
    ('下線部について，あなたは英語の授業でスピーチを行います。〔条件〕に従い，空欄 A に3文以上の英文を書いて，スピーチ原稿を完成させなさい。（6点）'
     + box('Hi, everyone. Today, I\'m going to tell you which I like better.<br>　　　<b>A</b><br>Thank you.')
     + box('〔条件〕① 1文目は，紙の本と電子書籍のどちらで読むのが好きか，I like reading に続けて書きなさい。<br>② 2文目以降は，その理由が伝わるように，2文以上で書きなさい。'), 26, '条件英作文', '（例）I like reading paper books better. I can write notes on the pages. Also, my eyes don\'t get tired.',
     [('1文目：どちらが好きか', '<p>I like reading <b>paper books</b> better. ／ I like reading <b>e-books</b> better.</p>'),
      ('2文目以降：理由を2文', tbl([['紙の本の理由', '電子書籍の理由'], ['I can write notes on the pages.', 'I can carry many books in one device.'], ['My eyes don\'t get tired.', 'I can borrow books at night.'], ['I like the smell of paper.', 'I can make the letters bigger.']])),
      ('書いたら確かめる', '<p>3文以上か／主語と動詞があるか／三単現の s・時制・つづり。</p>')], ['理由が1文だけだと条件②に合わない']),
]
