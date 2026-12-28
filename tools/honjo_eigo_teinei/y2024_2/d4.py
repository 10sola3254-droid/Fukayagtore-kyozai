# -*- coding: utf-8 -*-
from nt2 import *
s = Src(4)
HEAD = head(s, '並べかえ（4番目の記号を書く）', '日本文に合うように語を並べる。4つとも<b>4番目</b>の記号を書く。',
    [('(1)', '～でいっぱい（filled with）', 3), ('(2)', 'ちょうど～したところ（just）', 2), ('(3)', '～すること（to ～）', 3), ('(4)', '私にできる何か', 1)],
    extra=dougu('並べかえの順番', flow('日本文を<b>かたまり</b>に分ける', '型を思い出す', '全部並べる', '!<b>4番目</b>を数える')))
A = dict(half=True)
q1 = card(s, 1, '(1)', '人々でいっぱいでした', '「その美術館は」＋「～でいっぱいだった」＋「人々」の順に並べる。',
    ('be filled with ～ ＝ ～でいっぱいだ', tiles([('was filled with', '～でいっぱいだった', 4, '3語でセット'), ('people', '人々', 1)])),
    ('The museum を先に作る。', '「だれが・何が」が最初。The のうしろは museum。'),
    [('並べて数える', boxes([('The', '', 'fix'), ('museum', 'ウ', 'a'), ('was', 'エ', 'a'), ('filled', 'イ', 'a'), ('with', 'ア', 'a'), ('people', 'オ', 'a')]) + '<p>4番目 ＝ <span class="r">with（ア）</span>。</p>')],
    ['The から数える。→ The は（　）の<b>外</b>。museum が1番目。'], toan=['The museum was filled with people.'], **A)
q2 = card(s, 2, '(2)', 'ちょうど読み終えたところ', '「私の兄は」＋「ちょうど終えた」＋「その本を読むことを」の順に並べる。',
    ('has just ～ ＝ ちょうど～したところ', tiles([('has', '', 3), ('just', 'ちょうど', 2, 'まん中'), ('finished', '終えた', 4)]) + '<p>finish のあとは <b>～ing</b>：finished reading ＝ 読み終えた。</p>'),
    ('My brother has を置く。', '「だれが」のあとに has。just は has と finished の間に入る。'),
    [('並べて数える', boxes([('My brother', 'エ', 'a'), ('has', 'カ', 'a'), ('just', 'オ', 'a'), ('finished', 'イ', 'a'), ('reading', 'ア', 'a'), ('the book', 'ウ', 'a')]) + '<p>4番目 ＝ <span class="r">finished（イ）</span>。</p>')],
    ['My brother を2つと数える。→ 記号は<b>1つ</b>（エ）。'], toan=['My brother has just finished reading the book.'], **A)
q3 = card(s, 3, '(3)', '写真を撮ること', '「私の趣味は」＋「～です」＋「写真を撮ること」の順に並べる。',
    ('to ＋ 動き ＝ ～すること', two('take pictures', '<p>写真を<b>撮る</b></p>', '<span>to take pictures</span>', '<p>写真を<b>撮ること</b></p>')),
    ('My hobby is を先に作る。', '「私の趣味は～です」が文の中心。'),
    [('並べて数える', boxes([('My', 'イ', 'a'), ('hobby', 'エ', 'a'), ('is', 'ア', 'a'), ('to', 'カ', 'a'), ('take', 'オ', 'a'), ('pictures', 'ウ', 'a'), ('of animals.', '', 'fix')]) + '<p>4番目 ＝ <span class="r">to（カ）</span>。</p>')],
    ['is take と並べる。→ 動きの前に <b>to</b> を入れて「～すること」にする。'], toan=['My hobby is to take pictures of animals.'], **A)
q4 = card(s, 4, '(4)', '私にできることはありますか', '「何かありますか」を作り、あとから「<b>私にできる</b>」をつける。',
    ('anything I can do ＝ 私にできる何か', tiles([('Is there', 'ありますか', 4), ('anything', '何か', 1, 'もの'), ('I can do', '私にできる', 2, '説明')]) + '<p>英語は、説明を<b>うしろ</b>につける。</p>'),
    ('Is there を最初に置く。', '「～はありますか」は Is there ～?。'),
    [('並べて数える', boxes([('Is', 'エ', 'a'), ('there', 'ア', 'a'), ('anything', 'カ', 'a'), ('I', 'ウ', 'a'), ('can', 'イ', 'a'), ('do', 'オ', 'a'), ('for you?', '', 'fix')]) + '<p>4番目 ＝ <span class="r">I（ウ）</span>。</p>')],
    ['Can I do から始める。→ is と there の置き場がなくなる。'], toan=['Is there anything I can do for you?'], **A)
CARDS = [HEAD, NP(q1, q2), NP(q3, q4)]
