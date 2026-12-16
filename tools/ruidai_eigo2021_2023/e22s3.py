# -*- coding: utf-8 -*-
from ek import *   # noqa
U, FIELD = '大問3', '英語'
T = '2022 英語《学校選択》 類題プリント　大問3'
SUB = '本番 学校選択 大問3（身近な物の歴史の説明文：英問英答・文の挿入3つ・並べかえ・語の形・this の内容・要約文）と同じ型'
BSUB = '大問3 全6問（34点）。時間のめやす 20分'

A = [
    ('問1', '英問英答（Why ～? → Because ～.）', [
        ('本文：<i>Many people like this park because it has a lot of cherry trees.</i><br>Q: Why do many people like this park?', 8),
        ('本文：<i>Paper bags are popular in this shop because they are easy to carry.</i><br>Q: Why are paper bags popular in this shop?', 8)],
     [('Because it has a lot of cherry trees.', '<p>because のうしろをそのまま使う。</p>'), ('Because they are easy to carry.', '<p>主語 they ＝ paper bags。</p>')],
     'because のうしろの〈主語＋動詞〉をそのまま'),
    ('問2', '文の挿入（But・That is why・Then）', [
        ('【　】に入る文を選びなさい。<br>Long ago, people wrote on stone. 【　】 So people started to use paper.<br>ア But stone was heavy and hard to carry.　イ Stone was very light.', 4),
        ('【　】に入る文を選びなさい。<br>The town has many old bridges. 【　】<br>ア That is why it is called "the town of bridges."　イ Then, a man built a new school.', 4)],
     [('ア', '<p>So（だから）紙を使い始めた → 前に「石の問題点」。</p>'), ('ア', '<p>That is why ～「そういうわけで～」。前の文が理由。</p>')],
     '空欄の前とうしろ，両方とつながる文を選ぶ'),
    ('問3', '語の形をかえる（受け身・If ＋ 過去形）', [
        ('（make）を正しい形に。This bag was（　）in Italy.', 4),
        ('（be）を正しい形に。If there（　）no cars, our life would be very different.', 4)],
     [('made', '<p>was ＋ 過去分詞（受け身）。</p>'), ('were', '<p>If ～, ... would ～（仮定法）。be は主語に関係なく were。</p>')],
     'be 動詞 ＋ 過去分詞／If ＋ 過去形, would ＋ 原形'),
    ('問4', '要約文に2語ずつ入れる', [
        ('本文：<i>I played tennis in junior high school, but I stopped playing it in high school.</i><br>He played tennis in junior high school, but he stopped（　　）in high school.', 6),
        ('本文：<i>I was surprised when I learned the history of my town.</i><br>She was（　　）learn the history of her town.', 6)],
     [('playing it（playing tennis）', '<p>stop ～ing「～するのをやめる」。</p>'), ('surprised to', '<p>be surprised to ～「～しておどろく」。</p>')],
     '本文の言いかえ。stop ～ing／surprised to'),
]

PSG = psg('''
In Japan, many students use plastic erasers. Why are plastic erasers the most popular in Japan? It is because they erase pencil lines very clearly. I always used erasers in elementary school, but after that, I didn't think about them. One day, I found an article about erasers while I was reading a magazine.

Long ago, people used * bread to erase pencil lines. 【 ① 】 In 1770, an English scientist found that * rubber could erase pencil lines well. 【 ② 】 But rubber had a problem. It became soft and * sticky on hot days. 【 ③ 】 After that, rubber erasers became popular around the world.

In my town, a small shop〔 has / selling / that / been / the eraser / children / love 〕for more than sixty years. I went there last week, and the shop owner told me about the history of erasers in Japan.

Plastic erasers were first【 A 】in Japan in the 1950s. They erased lines better than rubber erasers, so many students began to use them. If there【 B 】no erasers, it would be much harder for students to fix their mistakes.

I also read an article on the Internet. It said that you can cut an eraser into small pieces, and each piece can still erase well. <u>I thought this was useful!</u> Now I know the long history of erasers, and I want to take care of the small things I use every day.
''', [('bread', 'パン'), ('rubber', 'ゴム'), ('sticky', 'べたべたする'), ('sulfur', '硫黄')])
CHO = ch('Then, a man found a way to make rubber stronger by mixing it with sulfur and heating it.', 'That is why erasers are called "rubbers" in England.', 'Plastic erasers were sold all over Japan.', 'Some people still use stone to write.', 'But bread soon got old and dirty.', 'Rubber was very cheap in 1770.', cols=1)
BPRE = ['<p>次は，中学生の Hina が書いた英文です。これを読んで，問1〜問6に答えなさい。（34点）</p>' + PSG]
BPRE_ANS = ['<p><b>本文（もう一度）</b></p>' + PSG]

B = [
    ('本文の内容に関する次の質問に，英語で答えなさい。（4点）<br>Why are plastic erasers the most popular in Japan?', 10, '英問英答', 'Because they erase pencil lines very clearly.',
     [('同じ質問文をさがす', '<p>1段落目に Why are plastic erasers the most popular in Japan? がある → すぐあとの It is because ～ が答え。</p>'), ('主語をかえる', '<p>it is because they ～ → <b class="r">Because they erase pencil lines very clearly.</b></p>')], ['× Because it is …（they ＝ plastic erasers）']),
    ('空欄 ①〜③ にあてはまる最も適切な文を，次のア〜カの中から一つずつ選びなさい。なお，同じ記号を2度以上使うことはありません。（各3点）' + CHO, 6, '文の挿入3つ', '① オ　② イ　③ ア',
     [('① 前：パンで消していた → 後：1770年にゴムが見つかる', '<p>パンの「問題点」→ オ But bread soon got old and dirty.</p>'),
      ('② 前：イギリスの科学者がゴムで消せると見つけた', '<p>→ イ That is why erasers are called "rubbers" in England.（そういうわけでイギリスでは rubber とよばれる）</p>'),
      ('③ 前：暑い日にべたべたする問題 → 後：世界中で人気に', '<p>問題を解決した文 → ア Then, a man found a way to make rubber stronger ….</p>')], ['ウ・エ・カは本文の流れに合わない（カ cheap は本文にない）']),
    ('〔　〕内のすべての語句を，本文の流れに合うように，正しい順序に並べかえて書きなさい。（3点）<br>In my town, a small〔 has / selling / that / been / the eraser / children / love 〕for more than sixty years.', 8, '並べかえ', 'shop has been selling the eraser that children love',
     [('文の骨組み', '<p>a small shop（主語）＋ has been selling（ずっと売っている）＋ the eraser（何を）。</p>'), ('the eraser をくわしく', flow(['the eraser', 'that', 'children love']) + '<p>「子どもたちが大好きな消しゴム」。</p>')],
     ['× has selling been → ○ has been selling', '〔　〕の前の small のあとに shop が来る']),
    ('空欄 A，B にあてはまる最も適切なものを，次の中から一つずつ選び，それぞれ正しい形にかえて書きなさい。（各3点）<br>break　be　give　make　show　take　use　write', 6, '語の形', 'A made　B were',
     [('A：were ＋ 過去分詞（受け身）', '<p>「1950年代に日本で初めて<b>作られた</b>」→ make → <b class="r">made</b></p>'), ('B：If ＋ 過去形, it would ～', '<p>「もし消しゴムがなかったら」→ be → <b class="r">were</b>（仮定法では were）</p>')], ['× A maked → ○ made（不規則）', '× B was → 仮定法は were']),
    ('下線部 I thought this was useful! の this は何をさしていますか。日本語で書きなさい。（3点）', 10, 'this の内容', '消しゴムを小さく切っても，それぞれの小さい消しゴムでまだよく消せること。',
     [('直前の文を見る', '<p>It said that <b>you can cut an eraser into small pieces, and each piece can still erase well</b>.</p>'), ('日本語にする', '<p>that のうしろを「～こと」で終える。</p>')], ['「インターネットの記事」は ×。記事に書いてあった中身']),
    ('次の英文は，本文の内容をまとめたものです。（1）〜（3）に適切な英語を，それぞれ2語で書きなさい。（各3点）'
     + box('Hina used erasers in elementary school, but she didn\'t（ 1 ）them after that. One day, she became interested in erasers because of an article in a magazine. She learned that, long ago, people（ 2 ）to erase pencil lines. She was（ 3 ）learn the long history of erasers.'), 8, '要約文', '(1) think about　(2) used bread　(3) surprised to（interested to なども可）',
     [('(1)', '<p>本文：after that, I didn\'t <b>think about</b> them.</p>'), ('(2)', '<p>本文：people <b>used bread</b> to erase pencil lines.</p>'), ('(3)', '<p>本文にはない言いかえ。be ～ to learn「学んで～」→ surprised to（おどろいた）など。</p>')], ['2語ちょうど', '(3) was のあとなので形容詞（surprised）']),
]
