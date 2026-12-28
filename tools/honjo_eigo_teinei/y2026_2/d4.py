# -*- coding: utf-8 -*-
from nt2 import *
s = Src(4)
HEAD = head(s, '並べかえ（4番目・6番目の記号を書く）', '日本文に合うように語を並べる。(1)〜(3)は<b>4番目</b>、(4)だけ<b>6番目</b>の記号を書く。',
    [('(1)', '～をこわがる（be afraid of）', 3), ('(2)', '～してくれませんか（Will you ～?）', 2), ('(3)', '何か黄色いもの（something yellow）', 2), ('(4)', '～によって歌われている曲', 1)],
    extra=dougu('並べかえの順番', flow('日本文を<b>かたまり</b>に分ける', '型を思い出す', '全部並べる', '!<b>何番目</b>かを数える')))
A = dict(half=True)
q1 = card(s, 1, '(1)', 'ヘビをこわがります', '「彼らは」＋「～をこわがる」＋「ヘビ」の順に並べる。',
    ('be afraid of ～ ＝ ～をこわがる', tiles([('They', '彼らは', 1, 'だれが'), ('are afraid of', '～をこわがる', 4, '3語でセット'), ('snakes', 'ヘビ', 2, '何を')])),
    ('afraid を見つけたら、be と of をつける。', 'are・afraid・of は、いつも3つセットで使う。'),
    [('並べて数える', boxes([('They', 'オ', 'a'), ('are', 'ウ', 'a'), ('afraid', 'ア', 'a'), ('of', 'エ', 'a'), ('snakes', 'イ', 'a')]) + '<p>4番目 ＝ <span class="r">of（エ）</span>。</p>')],
    ['They afraid と続ける。→ afraid の前には <b>are</b> がいる。'], toan=['They are afraid of snakes.'], **A)
q2 = card(s, 2, '(2)', '鉛筆を貸してくれませんか', '「<b>～してくれませんか</b>」＋「私に」＋「あなたの鉛筆を」の順に並べる。',
    ('Will you ～? と lend 人 もの', tiles([('Will you', '～してくれませんか', 3, 'お願い'), ('lend', '貸す', 4, '動き'), ('me', '私に', 1, '人'), ('your pencil', 'あなたの鉛筆を', 2, 'もの')]) + '<p>「<b>人 → もの</b>」の順。</p>'),
    ('Will you を最初に置く。', '「～してくれませんか」とお願いする文だから。'),
    [('並べて数える', boxes([('Will', 'イ', 'a'), ('you', 'カ', 'a'), ('lend', 'ア', 'a'), ('me', 'エ', 'a'), ('your', 'ウ', 'a'), ('pencil', 'オ', 'a')]) + '<p>4番目 ＝ <span class="r">me（エ）</span>。</p>')],
    ['lend your pencil me とする。→ <b>人が先</b>（me）、ものがあと。'], toan=['Will you lend me your pencil?'], **A)
q3 = card(s, 3, '(3)', 'いつも何か黄色いもの', '「彼は」＋「いつも身に着けている」＋「何か黄色いものを」の順に並べる。',
    ('something は、ようすが<b>うしろ</b>', two('日本語', '<p>何か<b>黄色い</b>もの</p>', '英語', '<p>something <b>yellow</b></p>') + dt(['英語', '意味'], [['something <b>cold</b>', '何か冷たいもの'], ['something <b>hot</b>', '何か温かいもの']])),
    ('something yellow のかたまりを先に作る。', 'まちがえやすい所を先に固めておくと、あとは順番どおり。'),
    [('並べて数える', boxes([('He', 'オ', 'a'), ('always', 'イ', 'a'), ('wears', 'エ', 'a'), ('something', 'ウ', 'a'), ('yellow', 'ア', 'a')]) + '<p>always（いつも）は動きの<b>前</b>。4番目 ＝ <span class="r">something（ウ）</span>。</p>')],
    ['yellow something とする。→ 日本語の順のまま並べない。'], toan=['He always wears something yellow.'], **A)
q4 = card(s, 4, '(4)', 'そのグループによって歌われている曲', '「<b>曲は</b>人気がある」を先に作り、「～によって歌われている」を曲の<b>うしろ</b>につける。答えは<b>6番目</b>。',
    ('説明は名前のうしろ', two('日本語', '<p>［そのグループによって歌われている］<b>曲</b></p>', '英語', '<p><b>the song</b> [sung by that group]</p>') + '<p>sung ＝ 歌われている、by ～ ＝ ～によって。</p>'),
    ('「何が、どうだ」を見つける。', '文の中心は「曲は → 人気がある」。'),
    [('中心を作る', tiles([('The song', '曲は', 1), ('is', '～だ', 4), ('popular', '人気がある', 2)])),
     ('説明を入れて数える', boxes([('The', 'オ', 'a'), ('song', 'エ', 'a'), ('sung', 'キ', 'a'), ('by', 'ウ', 'a'), ('that group', 'ア', 'a'), ('is', 'カ', 'a'), ('popular', 'イ', 'a')]) + '<p><b>6番目</b> ＝ <span class="r">is（カ）</span>。</p>')],
    ['4番目を答える。→ この問題だけ<b>6番目</b>。', 'The song is sung by … と始める。→ popular が余ってしまう。'], toan=['The song sung by that group is popular.'], **A)
CARDS = [HEAD, NP(q1, q2), NP(q3, q4)]
