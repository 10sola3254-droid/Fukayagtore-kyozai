# -*- coding: utf-8 -*-
from nt2 import *
s = Src(4)
HEAD = head(s, '並べかえ（5番目・4番目の記号を書く）', '日本文に合うように語を並べる。(1)(3)(4)は<b>5番目</b>、(2)だけ<b>4番目</b>の記号を書く。',
    [('(1)', 'ほかのどの～よりも', 2), ('(2)', '～すぎて…できない（too ～ to）', 3), ('(3)', '～している友だち（who）', 2), ('(4)', '～への行き方（how to）', 3)],
    extra=dougu('並べかえの順番', flow('日本文を<b>かたまり</b>に分ける', '型を思い出す', '全部並べる', '!<b>何番目</b>かを数える')))
A = dict(half=True)
q1 = card(s, 1, '(1)', 'ほかのどの生徒よりも', '「マイクは」＋「～より背が高い」＋「ほかのどの生徒」の順に並べる。',
    ('than any other ～ ＝ ほかのどの～よりも', tiles([('is taller', 'もっと高い', 4, 'くらべる'), ('than', '～よりも', 3), ('any other', 'ほかのどの', 2, 'セット'), ('student', '生徒', 1, '1人の形')])),
    ('Mike のあとに is を置く。', '「背が高い」はようすの言葉。be動詞の is がいる。'),
    [('並べて数える', boxes([('Mike', 'マイクは', 'fix'), ('is', 'オ', 'a'), ('taller', 'ウ', 'a'), ('than', 'カ', 'a'), ('any', 'イ', 'a'), ('other', 'エ', 'a'), ('student', 'ア', 'a')]) + '<p>5番目 ＝ <span class="r">other（エ）</span>。</p>')],
    ['other any と並べる。→ <b>any other</b> の順。'], toan=['Mike is taller than any other student in his class.'], **A)
q2 = card(s, 2, '(2)', '熱すぎて飲めません', '「そのスープは」＋「熱すぎる」＋「飲むには」の順に並べる。答えは<b>4番目</b>。',
    ('too ～ to … ＝ ～すぎて…できない', flow('*too hot<small>熱すぎる</small>', 'to drink<small>飲むには</small>', '!<b>飲めない</b>') + '<p>「飲むには熱すぎる」→「熱すぎて飲めない」。</p>'),
    ('too と to を見つける。', '2つがそろっていたら、この型。not がなくても「できない」になる。'),
    [('並べて数える', boxes([('The soup', 'そのスープは', 'fix'), ('is', 'エ', 'a'), ('too', 'オ', 'a'), ('hot', 'ウ', 'a'), ('to', 'イ', 'a'), ('drink', 'ア', 'a')]) + '<p><b>4番目</b> ＝ <span class="r">to（イ）</span>。</p>')],
    ['5番目の drink を答える。→ この問題だけ<b>4番目</b>。'], toan=['The soup is too hot to drink.'], **A)
q3 = card(s, 3, '(3)', 'イタリアに住んでいる友だち', '「私は友だちを持っている」を作り、あとから「<b>イタリアに住んでいる</b>」をつける。',
    ('who ＝ 人のうしろに説明をつける', tiles([('I have', '私にはいる', 4), ('a friend', '友だちが', 1, '人'), ('who', 'その人は', 3, 'つなぐ'), ('lives in Italy', 'イタリアに住んでいる', 2, '説明')])),
    ('I have a friend を先に作る。', '英語は、大事なこと（友だちがいる）を先に言い、説明はあと。'),
    [('並べて数える', boxes([('I', 'キ', 'a'), ('have', 'カ', 'a'), ('a friend', 'ア', 'a'), ('who', 'エ', 'a'), ('lives', 'ウ', 'a'), ('in', 'オ', 'a'), ('Italy', 'イ', 'a')]) + '<p>5番目 ＝ <span class="r">lives（ウ）</span>。</p>')],
    ['a friend を2つと数える。→ 記号は<b>1つ</b>（ア）。'], toan=['I have a friend who lives in Italy.'], **A)
q4 = card(s, 4, '(4)', '駅への行き方', '「彼女は」＋「知っている」＋「駅への行き方を」の順に並べる。',
    ('how to ～ ＝ ～のしかた', tiles([('how to', '～のしかた', 4, 'セット'), ('get to', '～に行く・着く', 2, 'セット'), ('the station', '駅', 1)]) + '<p>to は<b>2つ</b>ある。how to の to と、get to の to。</p>'),
    ('She knows を先に置く。', '「だれが どうする」が英語の最初。'),
    [('並べて数える', boxes([('She', 'イ', 'a'), ('knows', 'エ', 'a'), ('how', 'ウ', 'a'), ('to', 'アかオ', 'a'), ('get', 'カ', 'a'), ('to', 'アかオ', 'a'), ('the station.', '駅', 'fix')]) + '<p>5番目 ＝ <span class="r">get（カ）</span>。</p>')],
    ['get the station と並べる。→ get <b>to</b> the station。'], toan=['She knows how to get to the station.'], **A)
CARDS = [HEAD, NP(q1, q2), NP(q3, q4)]
