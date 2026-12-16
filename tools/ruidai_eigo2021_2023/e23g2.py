# -*- coding: utf-8 -*-
from ek import *   # noqa
U, FIELD = '大問2', '英語'
T = '2023 英語 類題プリント　大問2'
SUB = '本番 大問2（日本語のメモ → さそいの英語メール・断る返信）問1〜問3 と同じ型'
BSUB = '大問2 全3問（17点）。時間のめやす 10分'

A = [
    ('問1', 'メモの日本語を1語の英語にする', [
        ('次の日本語を英語1語で書きなさい。<br>(1) 5月　(2) 有名な　(3) きっと（〜と確信して）', 10),
        ('次の日本語を英語1語で書きなさい。<br>(1) 8月　(2) 人気のある　(3) 無料の', 10)],
     [('(1) May　(2) famous　(3) sure', '<p>I\'m sure (that) ～「きっと～」。</p>'), ('(1) August　(2) popular　(3) free', '<p>free は「ひまな」「無料の」の2つの意味。</p>')],
     '月は大文字で始める。形容詞は be 動詞のあと・名詞の前'),
    ('問2', 'さそう表現（3語以上）', [
        ('「いっしょに来てはどうですか。」<br>' + blank() + ' come with us?', 8),
        ('「映画を見に行きませんか。」<br>' + blank() + ' going to see a movie?', 8)],
     [('Why don\'t you', '<p>Why don\'t you ～?「～してはどう？」。you のあとは動詞の原形。</p>'), ('How about', '<p>How about ～ing?「～するのはどう？」。2語なので「What do you say to」なども可。</p>')],
     'Why don\'t you ＋ 動詞の原形 ／ How about ＋ ～ing'),
    ('問3', '断る返信（2文）', [
        ('「ごめんなさい，でも土曜日は行けません。」を I\'m sorry, but に続けて書きなさい。', 12),
        ('行けない理由を1文で書きなさい（「その日は祖母を訪ねなければなりません」）。', 12)],
     [('I\'m sorry, but I can\'t go on Saturday.', '<p>can\'t ＋ 動詞の原形。</p>'), ('I have to visit my grandmother that day.', '<p>have to ＋ 動詞の原形「～しなければならない」。</p>')],
     '1文目は「行けない」、2文目は理由（have to ～）'),
]

MEMO = box('<b>〔日本語のメモ〕</b>　市民ホールで吹奏楽部のコンサート<br>日時：8月20日 日曜日　午後2時から<br>・有名な曲をたくさん演奏します。<br>・入場は無料です。<br>・きっと楽しんでもらえると思います。<br>・あなたの友だちや家族もいっしょに来てはどうですか。')
MAIL = box('<b>〔英語のメール〕</b>　Hi, Emma.<br>Our brass band will have a concert at the city hall on &nbsp;<b>A</b>&nbsp; 20th. It will start at 2 p.m.<br>We will play many &nbsp;<b>B</b>&nbsp; songs. You don\'t have to pay money because it is &nbsp;<b>C</b>&nbsp;.<br>I\'m sure you will enjoy it.<br>&nbsp;<b>D</b>&nbsp; come with your friends and family, too?<br>Your friend, Yui')

B = [
    ('吹奏楽部の Yui は，留学生の Emma をコンサートにさそうために〔日本語のメモ〕をもとに英語のメールを書きました。空欄 A 〜 C にあてはまる適切な1語を，それぞれ英語で書きなさい。なお，省略した形や数字は使わないものとします。（各3点）' + MEMO + MAIL, 10, 'メモ → 1語', 'A　August　B　famous　C　free',
     [('メモとメールを1行ずつ対応させる', tbl([['空欄', 'メモ', '英語'], ['A', '8月', 'August'], ['B', '有名な曲（songs の前）', 'famous'], ['C', '無料（it is のあと）', 'free']], hl={(1, 2), (2, 2), (3, 2)}))],
     ['× Augast → ○ August', 'C は「お金をはらわなくてよい」の理由 → free']),
    ('〔日本語のメモ〕をもとに，空欄 D に適切な3語以上の英語を書きなさい。（4点）', 8, 'さそう3語以上', 'Why don\'t you',
     [('メモ：「〜来てはどうですか」', '<p>空欄のあとが <b>come</b>（動詞の原形）→ <b class="r">Why don\'t you</b> come ～? の形。</p>' + tbl([['形', 'あとに続く語'], ['Why don\'t you', '動詞の原形（come）'], ['How about', '～ing（coming）']]))],
     ['How about は come の前に置けない（How about coming になる）']),
    ('次は，Yui のさそいを断る，Emma の返信メールです。空欄 E に2文以上の英文を書きなさい。1文目は I\'m sorry, but に続けて「コンサートに行けない」と伝え，2文目以降は，行けない理由を書きなさい。（4点）'
     + box('Hi, Yui.<br>Thank you for your e-mail.<br>　　　<b>E</b><br>I hope I can go to your next concert.<br>Emma'), 16, '断る返信', '（例）I\'m sorry, but I can\'t go to the concert. I have to help my mother at home that day.',
     [('1文目：I\'m sorry, but ＋ 行けない', '<p>I\'m sorry, but <b>I can\'t go to the concert.</b></p>'),
      ('2文目：理由', tbl([['使える理由', '英文'], ['予定がある', 'I have to go to the hospital that day.'], ['家の用事', 'I have to help my mother at home.'], ['旅行', 'I will visit my grandparents in Osaka.']]))],
     ['× I can\'t went → ○ can\'t ＋ 原形（go）', '理由が書いていないと条件に合わない']),
]
