# -*- coding: utf-8 -*-
from nt2 import *
s = Src(4)
HEAD = head(s, '並べかえ（4番目・5番目の記号を書く）', '日本文に合うように語を並べる。(1)(2)(4)は<b>4番目</b>、(3)だけ<b>5番目</b>の記号を書く。',
    [('(1)', '何をしますか（do が2つ）', 3), ('(2)', '行ったことがありますか', 3), ('(3)', 'AとBの間に来る', 1), ('(4)', '～できるほど十分に', 2)],
    extra=dougu('並べかえの順番', flow('日本文を<b>かたまり</b>に分ける', '型を思い出す', '全部並べる', '!<b>何番目</b>かを数える')))
A = dict(half=True)
q1 = card(s, 1, '(1)', '放課後に何をしますか', '「何を」＋「あなたはしますか」＋「放課後に」の順に並べる。',
    ('2つの do', two('1つ目の do', '<p><b>質問</b>の文を作る</p><p>What <b>do</b> you ～?</p>', '2つ目の do', '<p>「<b>する</b>」という動き</p><p>you <b>do</b></p>')),
    ('What のあとに do you を置く。', '質問の文は「do ＋ だれが ＋ 動き」の順。'),
    [('並べて数える', boxes([('What', '何を', 'fix'), ('do', 'イかウ', 'a'), ('you', 'オ', 'a'), ('do', 'イかウ', 'a'), ('after', 'エ', 'a'), ('school', 'ア', 'a')]) + '<p>4番目 ＝ <span class="r">after（エ）</span>。</p>')],
    ['What から数える。→ What は（　）の<b>外</b>。'], toan=['What do you do after school?'], **A)
q2 = card(s, 2, '(2)', 'ハワイに行ったことがありますか', '「あなたは今までに行ったことがありますか」＋「ハワイに」の順に並べる。',
    ('Have you ever been to ～?', tiles([('Have you', 'あなたは～ありますか', 3), ('ever', '今までに', 2), ('been to', '～に行ったことが', 4, 'セット'), ('Hawaii', 'ハワイ', 1)])),
    ('Have を最初に置く。', '質問の文なので、have が you の前に出る。'),
    [('並べて数える', boxes([('Have', 'オ', 'a'), ('you', 'ア', 'a'), ('ever', 'カ', 'a'), ('been', 'イ', 'a'), ('to', 'エ', 'a'), ('Hawaii', 'ウ', 'a')]) + '<p>4番目 ＝ <span class="r">been（イ）</span>。</p>')],
    ['been ever と並べる。→ ever は been の<b>前</b>。'], toan=['Have you ever been to Hawaii?'], **A)
q3 = card(s, 3, '(3)', '火曜日は月曜日と水曜日の間', '「週の中で」＋「火曜日は来る」＋「月曜日と水曜日の間に」の順に並べる。答えは<b>5番目</b>。',
    ('between A and B ＝ AとBの間に', flow('Monday<small>月</small>', '!Tuesday<small>火</small>', 'Wednesday<small>水</small>') + '<p>「はさまれている」＝「間に<b>来る</b>（comes）」。</p>'),
    ('In the のあとに week を置く。', '「週の中で」＝ In the week。先に決めると残りが楽になる。'),
    [('並べて数える', boxes([('In the', '', 'fix'), ('week', 'エ', 'a'), ('Tuesday', 'オ', 'a'), ('comes', 'ア', 'a'), ('between', 'カ', 'a'), ('Monday', 'ウ', 'a'), ('and', 'イ', 'a'), ('Wednesday.', '', 'fix')]) + '<p><b>5番目</b> ＝ <span class="r">Monday（ウ）</span>。</p>')],
    ['4番目の between を答える。→ この問題だけ<b>5番目</b>。'], toan=['In the week Tuesday comes between Monday and Wednesday.'], **A)
q4 = card(s, 4, '(4)', '会議を開けるほど広い', '「その教室は」＋「十分に広い」＋「会議を開くのに」の順に並べる。',
    ('～ enough to … ＝ …できるほど十分に～', tiles([('large', '広い', 2, 'ようす'), ('enough', '十分に', 4, 'うしろ'), ('to hold', '開くのに', 3, 'to ＋ 動き')]) + '<p>hold a meeting ＝ 会議を<b>開く</b>。</p>'),
    ('The classroom is large を先に作る。', '「教室は広い」が文の中心。enough はそのあとに足す。'),
    [('並べて数える', boxes([('The', '', 'fix'), ('classroom', 'イ', 'a'), ('is', 'オ', 'a'), ('large', 'エ', 'a'), ('enough', 'ア', 'a'), ('to', 'カ', 'a'), ('hold', 'ウ', 'a'), ('the meeting.', '', 'fix')]) + '<p>4番目 ＝ <span class="r">enough（ア）</span>。</p>')],
    ['日本語の順で enough large と並べる。→ <b>large enough</b> の順。'], toan=['The classroom is large enough to hold the meeting.'], **A)
CARDS = [HEAD, NP(q1, q2), NP(q3, q4)]
