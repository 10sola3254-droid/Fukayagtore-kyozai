# -*- coding: utf-8 -*-
from ek import *   # noqa
U, FIELD = '大問2', '英語'
T = '2022 英語（学力検査）類題プリント　大問2'
SUB = '本番 大問2（日本語のメモ → 英語のお知らせ：1語×3・3語以上）問1・問2 と同じ型'
BSUB = '大問2 全2問（13点）。時間のめやす 8分'

A = [
    ('問1', 'メモの日本語を1語の英語にする（形に注意）', [
        ('次の日本語を英語1語で書きなさい。<br>(1) 10月　(2) 参加する　(3) many のあとの「種類」', 10),
        ('次の日本語を英語1語で書きなさい。<br>(1) 2月　(2) 楽しむ　(3) 中古の（使われた）', 10)],
     [('(1) October　(2) join　(3) kinds', '<p>月は大文字で始める。many ＋ 名詞の<b>複数形</b>（kind → kinds）。</p>'), ('(1) February　(2) enjoy　(3) used', '<p>used は「使われた → 中古の」。February のつづり（r が2つ）に注意。</p>')],
     '月は大文字。many のあとは s をつける'),
    ('問2', 'Please ＋ 動詞の原形 ～（3語以上）', [
        ('「水筒を持ってきてください。」<br>Please ' + blank() + '.', 8),
        ('「この部屋では静かにしてください。」<br>Please ' + blank() + ' in this room.', 8)],
     [('bring a water bottle', '<p>Please のあとは動詞の原形。bottle の前に a を忘れない。</p>'), ('be quiet', '<p>形容詞（quiet）は be をつけて「be quiet」。2語なので「be very quiet」などにすると3語。</p>')],
     'Please のすぐあとは動詞の原形（bring・be・come など）'),
]

MEMO = box('<b>〔日本語のメモ〕</b>　ボランティアで公園をきれいにしよう！<br>・いっしょに参加してください！<br>・公園をそうじして，たくさんの種類の花を植えます。<br>・日時：10月10日 日曜日　午前9時から11時まで<br>・場所：さくら公園<br>・そうじのために，手ぶくろを持ってきてください。')
POST = box('<b>〔英語のお知らせ〕</b>　Let\'s Clean Sakura Park!<br>Come and &nbsp;<b>A</b>&nbsp; us!<br>We will clean the park and plant many &nbsp;<b>B</b>&nbsp; of flowers.<br>Time and Date: From 9 a.m. to 11 a.m. on Sunday, &nbsp;<b>C</b>&nbsp; 10<br>Place: Sakura Park<br>Please &nbsp;<b>D</b>&nbsp; for cleaning.')

B = [
    ('中学生の Mika は，町のボランティア活動について〔日本語のメモ〕をもとに，留学生向けに〔英語のお知らせ〕を作りました。空欄 A 〜 C にあてはまる適切な1語を，それぞれ英語で書きなさい。なお，空欄 A 〜 C には省略した形や数字は使わないものとします。（各3点）' + MEMO + POST, 10, 'メモ → 1語', 'A　join　B　kinds　C　October',
     [('メモとお知らせを1行ずつ対応させる', tbl([['空欄', 'メモ', '英語'], ['A', 'いっしょに参加して', 'join（Come and join us!）'], ['B', 'たくさんの種類の（many のあと）', 'kinds'], ['C', '10月', 'October']], hl={(1, 2), (2, 2), (3, 2)})),
      ('形を確かめる', '<p>B：many のあとの名詞は複数形 → kind<b class="r">s</b>。C：月は大文字で始める → <b class="r">O</b>ctober。数字（10）は使えない。</p>')],
     ['× many kind → ○ many kinds', '× october → ○ October（大文字）', '× A に enjoy → 「参加して」なので join（us が続く）']),
    ('〔日本語のメモ〕をもとに，空欄 D に適切な3語以上の英語を書きなさい。（4点）', 8, 'Please ＋ 動詞 3語以上', 'bring your gloves（bring a pair of gloves なども可）',
     [('メモの最後の行', '<p>「手ぶくろを持ってきてください」の，Please と for cleaning の間。</p>'),
      ('型にあてはめる', flow(['Please', 'bring（持ってくる）', 'your gloves（あなたの手ぶくろ）', 'for cleaning.']) + '<p>bring(1) your(2) gloves(3)＝3語。</p>')],
     ['× bring gloves（2語）→ 条件に合わない。your や a pair of をつけて3語以上', '× brought → ○ Please のあとは原形']),
]
