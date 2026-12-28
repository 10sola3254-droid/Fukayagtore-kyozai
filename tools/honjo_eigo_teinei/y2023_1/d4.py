# -*- coding: utf-8 -*-
from nt2 import *
s = Src(4)
HEAD = head(s, '並べかえ（4番目の記号を書く）', '日本文に合うように語を並べる。4つとも<b>4番目</b>の記号を書く。',
    [('(1)', 'いつも家にいる（always）', 3), ('(2)', '一度も～ない（has never）', 3), ('(3)', '人が～するのを手伝う', 2), ('(4)', '私が言いたかったすべて', 1)],
    extra=dougu('並べかえの順番', flow('日本文を<b>かたまり</b>に分ける', '型を思い出す', '全部並べる', '!<b>4番目</b>を数える')))
A = dict(half=True)
q1 = card(s, 1, '(1)', '日曜日にいつも家にいます', '「私の父は」＋「いつも」＋「家にいる」＋「日曜日に」の順に並べる。',
    ('always の場所', tiles([('My father', '私の父は', 1, 'だれが'), ('always', 'いつも', 2, '動きの前'), ('stays at home', '家にいる', 4, '動き'), ('on Sundays', '日曜日に', 3, 'いつ')])),
    ('My father を先に置く。', '「だれが」が英語の最初。そのあと always、動きの順。'),
    [('並べて数える', boxes([('My', 'カ', 'a'), ('father', 'ウ', 'a'), ('always', 'ア', 'a'), ('stays', 'キ', 'a'), ('at', 'オ', 'a'), ('home', 'イ', 'a'), ('on', 'エ', 'a'), ('Sundays.', '', 'fix')]) + '<p>4番目 ＝ <span class="r">stays（キ）</span>。</p>')],
    ['stays always と並べる。→ always は動きの<b>前</b>。'], toan=['My father always stays at home on Sundays.'], **A)
q2 = card(s, 2, '(2)', '納豆を食べたことがない', '「ジョンは」＋「一度も食べてみたことがない」＋「納豆を」の順に並べる。',
    ('has never ～ ＝ 一度も～したことがない', tiles([('has', '', 3), ('never', '一度も～ない', 4, 'まん中'), ('tried', '食べてみた', 2)]) + '<p>try ＝ ためす。食べ物なら「食べてみる」。</p>'),
    ('John has を先に置く。', 'never は has と tried の<b>間</b>に入る。先に has を置くと入れやすい。'),
    [('並べて数える', boxes([('John', 'ウ', 'a'), ('has', 'エ', 'a'), ('never', 'オ', 'a'), ('tried', 'イ', 'a'), ('natto', 'ア', 'a'), ('before.', '', 'fix')]) + '<p>4番目 ＝ <span class="r">tried（イ）</span>。</p>')],
    ['never has と並べる。→ <b>has never</b> の順。'], toan=['John has never tried natto before.'], **A)
q3 = card(s, 3, '(3)', '箱を運ぶのを手伝った', '「その男性は手伝った」＋「彼女が」＋「箱を運ぶのを」の順に並べる。',
    ('help ＋ 人 ＋ 動き', tiles([('helped', '手伝った', 4), ('her', '彼女が', 1, '人'), ('carry', '運ぶのを', 2, 'もとの形'), ('the box', '箱を', 3)])),
    ('The man helped を先に置く。', '手伝ったのは「その男性」。helped のあとに、手伝う<b>相手</b>が来る。'),
    [('並べて数える', boxes([('The man', 'エ', 'a'), ('helped', 'イ', 'a'), ('her', 'ア', 'a'), ('carry', 'ウ', 'a'), ('the box', 'オ', 'a')]) + '<p>4番目 ＝ <span class="r">carry（ウ）</span>。</p>')],
    ['helped carry the box her と並べる。→ help のすぐあとは<b>人</b>（her）。'], toan=['The man helped her carry the box.'], **A)
q4 = card(s, 4, '(4)', '言いたかったことのすべて', '「それはすべてです」を作り、あとから「<b>私が言いたかった</b>」をつける。',
    ('all I wanted to say', tiles([('That is all', 'それはすべてです', 1, '中心'), ('I wanted to say', '私が言いたかった', 4, '説明')]) + '<p>英語は、説明を<b>うしろ</b>につける。</p>'),
    ('That is all を先に作る。', '文の中心を先に決めると、残りは説明だけになる。'),
    [('並べて数える', boxes([('That', '', 'fix'), ('is', 'イ', 'a'), ('all', 'オ', 'a'), ('I', 'エ', 'a'), ('wanted', 'カ', 'a'), ('to', 'ウ', 'a'), ('say', 'ア', 'a')]) + '<p>4番目 ＝ <span class="r">wanted（カ）</span>。</p>')],
    ['That から数える。→ That は（　）の<b>外</b>。is が1番目。'], toan=['That is all I wanted to say.'], **A)
CARDS = [HEAD, NP(q1, q2), NP(q3, q4)]
