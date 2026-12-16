# -*- coding: utf-8 -*-
from ek import *   # noqa
U, FIELD = '大問2', '英語'
T = '2021 英語（学力検査）類題プリント　大問2'
SUB = '本番 大問2（日本語のメモ → ALT への英語の手紙：空欄 A〜D に1語ずつ）と同じ型'
BSUB = '大問2 全1問（A〜D 各3点・12点）。時間のめやす 6分'

A = [
    ('問1', '部活動・家族・月を1語の英語に', [
        ('次の日本語を英語1語で書きなさい。<br>(1) 美術部の「美術」　(2) 姉・妹　(3) 8月', 10),
        ('次の日本語を英語1語で書きなさい。<br>(1) 音楽部の「音楽」　(2) おじ　(3) 11月', 10)],
     [('(1) art　(2) sister　(3) August', '<p>「美術部」は art club。月は大文字で始める（August）。</p>'), ('(1) music　(2) uncle　(3) November', '<p>November のつづりに注意。</p>')],
     '部活は ～ club，月は大文字で始める'),
    ('問2', 'many ／ a lot of のあとは複数形', [
        ('次の日本語を英語1語で書きなさい。<br>(1) たくさんの「花」（many のあと）　(2) たくさんの「鳥」（a lot of のあと）', 8),
        ('次の日本語を英語1語で書きなさい。<br>(1) たくさんの「国」（many のあと）　(2) たくさんの「写真」（many のあと）', 8)],
     [('(1) flowers　(2) birds', '<p>数えられる名詞は s をつける。</p>'), ('(1) countries　(2) pictures（photos）', '<p>country → countries（y を i にかえて es）。</p>')],
     '名詞の前の many・a lot of・two などを見る → 複数形'),
]

MEMO = box('<b>〔日本語のメモ〕</b><br>・わたしは今，美術部に入っています。<br>・わたしの姉も部員です。<br>・8月に，わたしたちは美術館へ行って，たくさんの絵を見る予定です。')
LETTER = box('<b>〔英語の手紙〕</b><br>Dear Ms. Brown,<br>Hello. I\'m in the &nbsp;<b>A</b>&nbsp; club now. My &nbsp;<b>B</b>&nbsp; is a member, too.<br>In &nbsp;<b>C</b>&nbsp;, we are going to visit a museum and see many &nbsp;<b>D</b>&nbsp;.<br>I want to tell you about them later.<br>Yours,<br>Rina')

B = [
    ('中学生の Rina が ALT の Brown 先生（Ms. Brown）への手紙を英語で作成します。〔日本語のメモ〕をもとに，空欄 A 〜 D にあてはまる適切な1語を，それぞれ英語で書きなさい。なお，空欄 A 〜 D には省略した形や数字は使わないものとします。（各3点）' + MEMO + LETTER, 12, 'メモ → 1語', 'A　art　B　sister　C　August　D　pictures（paintings）',
     [('メモと手紙を1行ずつ対応させる', tbl([['空欄', 'メモ', '英語'], ['A', '美術部', 'art（art club）'], ['B', 'わたしの姉', 'sister'], ['C', '8月', 'August'], ['D', 'たくさんの絵（many のあと）', 'pictures（paintings）']], hl={(1, 2), (2, 2), (3, 2), (4, 2)})),
      ('形を確かめる', '<p>C：月は大文字で始める → <b class="r">A</b>ugust。数字（8）は使えない。<br>D：many のあとの名詞は複数形 → picture<b class="r">s</b>。</p>')],
     ['× august → ○ August（大文字）', '× many picture → ○ many pictures', '× B に old sister → 1語なので sister']),
]
