# -*- coding: utf-8 -*-
from nt2 import *
s = Src(4)
HEAD = head(s, '並べかえ（4番目・5番目の記号を書く）', '日本文に合うように語を並べる。(1)(2)(4)は<b>4番目</b>、(3)だけ<b>5番目</b>の記号を書く。',
    [('(1)', '（人）に～してもらいたい', 1), ('(2)', '～をぬがなければならない', 3), ('(3)', '～するのが得意（be good at）', 3), ('(4)', 'だれも～ない（No one）', 2)],
    extra=dougu('並べかえの順番', flow('日本文を<b>かたまり</b>に分ける', '型を思い出す', '全部並べる', '!<b>何番目</b>かを数える')))
A = dict(half=True)
q1 = card(s, 1, '(1)', '山本先生に教えてもらいたい', '「<b>山本先生に～してもらいたい</b>」＋「私に数学を教える」の順に並べる。',
    ('want ＋ 人 ＋ to ＋ 動き', two('自分がする', '<p>I want <b>to teach</b></p><p>私が教えたい</p>', '人にしてもらう', '<p>I want <b>Ms. Yamamoto to teach</b></p><p>山本<b>先生に</b>教えてもらいたい</p>')),
    ('want のすぐあとに、<b>してもらう人</b>を置く。', '人を入れないと「私が教えたい」になってしまう。'),
    [('並べて数える', boxes([('I', '私は', 'fix'), ('want', 'エ', 'a'), ('Ms. Yamamoto', 'オ', 'a'), ('to', 'ウ', 'a'), ('teach', 'イ', 'a'), ('me', 'カ', 'a'), ('math', 'ア', 'a')]) + '<p>teach のあとは「人（me）→ もの（math）」。4番目 ＝ <span class="r">teach（イ）</span>。</p>')],
    ['Ms. Yamamoto を2つと数える。→ 記号は<b>1つ</b>。'], toan=['I want Ms. Yamamoto to teach me math.'], **A)
q2 = card(s, 2, '(2)', 'くつを脱がなければいけません', '「あなたは」＋「～しなければならない」＋「ぬぐ」＋「あなたのくつを」の順に並べる。',
    ('take off ＝ ぬぐ', tiles([('You', 'あなたは', 1, 'だれが'), ('must', '～しなければならない', 3, 'must'), ('take off', 'ぬぐ', 4, 'セット'), ('your shoes', 'あなたのくつを', 2, '何を')])),
    ('You を最初に置く。', '日本文には「だれが」がないが、英語にはいつも必要。'),
    [('並べて数える', boxes([('You', 'ウ', 'a'), ('must', 'オ', 'a'), ('take', 'エ', 'a'), ('off', 'イ', 'a'), ('your', 'ア', 'a'), ('shoes here.', 'くつをここで', 'fix')]) + '<p>4番目 ＝ <span class="r">off（イ）</span>。</p>')],
    ['take your の順にする。→ your off shoes となり、off の置き場がなくなる。'], toan=['You must take off your shoes here.'], **A)
q3 = card(s, 3, '(3)', 'ピザを作るのが得意', '「私の父は」＋「～が得意だ」＋「ピザを作ること」の順に並べる。答えは<b>5番目</b>。',
    ('be good at ～ing ＝ ～するのが得意', tiles([('My father', '私の父は', 1, 'だれが'), ('is good at', '～が得意だ', 4, '3語でセット'), ('making pizza', 'ピザを作ること', 2, '～ing')])),
    ('is good at のかたまりを作る。', 'good と at があれば「得意」の型。'),
    [('並べて数える', boxes([('My', '私の', 'fix'), ('father', 'オ', 'a'), ('is', 'イ', 'a'), ('good', 'ウ', 'a'), ('at', 'カ', 'a'), ('making', 'エ', 'a'), ('pizza', 'ア', 'a')]) + '<p><b>5番目</b> ＝ <span class="r">making（エ）</span>。</p>')],
    ['4番目の at を答える。→ この問題だけ<b>5番目</b>。'], toan=['My father is good at making pizza.'], **A)
q4 = card(s, 4, '(4)', 'だれも解決できなかった', '「<b>だれも～ない</b>」＋「解決できた」＋「その問題を」の順に並べる。',
    ('No one ＝ だれも～ない', flow('No one<small>0人</small>', 'could solve<small>解決できた</small>', '!だれも<b>できなかった</b>') + '<p>「できた人が0人」→「だれもできなかった」。</p>'),
    ('No one（だれも～ない）を「だれが」の所に置く。', 'もう「ない」の意味が入っているので、not はいらない。'),
    [('並べて数える', boxes([('No', '', 'fix'), ('one', 'ウ', 'a'), ('could', 'ア', 'a'), ('solve', 'エ', 'a'), ('the', 'オ', 'a'), ('problem', 'イ', 'a')]) + '<p>4番目 ＝ <span class="r">the（オ）</span>。</p>')],
    ['No から数える。→ No は（　）の<b>外</b>。one が1番目。'], toan=['No one could solve the problem.'], **A)
CARDS = [HEAD, NP(q1, q2), NP(q3, q4)]
