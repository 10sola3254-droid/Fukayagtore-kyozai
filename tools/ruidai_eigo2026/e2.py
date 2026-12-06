# -*- coding: utf-8 -*-
from ek import *   # noqa
U, FIELD = '大問2', '英語'
T = '2026 英語 類題プリント　大問2'
SUB = '本番 大問2（日本語のメモ → 英語のポスター・お礼の英文）問1〜問3 と同じ型'
BSUB = '大問2 全3問（17点）。時間のめやす 10分'

WORDS = tbl([['日本語', '英語'], ['1月〜6月', 'January, February, March, April, May, June'], ['7月〜12月', 'July, August, September, October, November, December'], ['曜日', 'Sunday, Monday, Tuesday, Wednesday, Thursday, Friday, Saturday'], ['美術・書道・劇・踊り・合唱', 'art, calligraphy, play, dance, chorus']])

A = [
    ('問1', 'メモの日本語を1語の英語にする', [
        ('次の日本語を英語1語で書きなさい。<br>(1) 11月　(2) 水曜日　(3) 2月', 10),
        ('次の日本語を英語1語で書きなさい。<br>(1) 美術　(2) 踊り　(3) 劇', 10)],
     [('(1) November　(2) Wednesday　(3) February', WORDS), ('(1) art　(2) dance　(3) play', '<p>「劇をする」も play。「書道」は calligraphy。</p>')],
     'つづりを1文字ずつ確かめる（月・曜日は大文字で始める）'),
    ('問2', 'メモに合う3語以上を入れる', [
        ('「きっとすてきな1日になると思います！」<br>We are sure that ' + blank() + ' a nice day!', 8),
        ('「きっと楽しんでいただけると思います。」<br>We are sure that ' + blank() + ' it.', 8)],
     [('it will be', '<p>that のあとは「主語＋動詞」。未来なので will be。</p>'), ('you will enjoy', '<p>主語 you ＋ will ＋ enjoy。</p>')],
     'that のあとは「主語＋動詞」の文の形'),
    ('問3', 'お礼の英文（2文）', [
        ('「私たちの合唱コンクールに来てくれてありがとう。」を英語で書きなさい。', 12),
        ('again を使って，「来年もまた来てください」という内容の英文を1文書きなさい。', 12)],
     [('Thank you for coming to our chorus contest.', '<p>Thank you for ＋ ～ing（動名詞）。</p>'), ('Please come again next year.', '<p>We hope to see you again next year. も○。</p>')],
     'Thank you for ～ing ＋ 来年もの誘い'),
]

MEMO = box('<b>〔日本語のメモ〕</b>　みどり中学校　スポーツフェスティバル<br>日時：11月15日 土曜日　午前9時～午後2時　場所：みどり中学校　体育館と校庭<br>・科学部の生徒による実験ショーが体育館で行われます。<br>・各クラスが練習してきたダンスを校庭で披露します。<br>・3年生が英語の劇を上演します。<br>きっと楽しんでいただけると思います！<br>くわしい情報は学校ウェブサイトをご覧ください。')
POSTER = box('<b>〔英語のポスター〕</b>　Sports Festival at Midori Junior High School<br>Time &amp; Date: From 9 a.m. to 2 p.m. on Saturday, &nbsp;<b>A</b>&nbsp; 15th　Place: The gym and the schoolyard<br>・Students in the &nbsp;<b>B</b>&nbsp; club will do an experiment show in the gym.<br>・Each class will show the dance they have practiced in the schoolyard.<br>・Third-year students will perform an English &nbsp;<b>C</b>&nbsp;.<br>We are sure that &nbsp;<b>D</b>&nbsp; it!<br>For more information, please check our school website.')

B = [
    ('スポーツフェスティバル実行委員の Ren が〔日本語のメモ〕をもとに，英語のポスターを作りました。〔日本語のメモ〕をもとに，空欄 A 〜 C にあてはまる英語を，それぞれ1語で書きなさい。なお，省略した形や数字は使わないものとします。（各3点）' + MEMO + POSTER, 10, 'メモ → 1語', 'A　November　B　science　C　play',
     [('メモと英文を1行ずつ対応させる', tbl([['空欄', 'メモ', '英語'], ['A', '11月', 'November'], ['B', '科学部（〜 club の前）', 'science'], ['C', '英語の劇（English のあと）', 'play']], hl={(1, 2), (2, 2), (3, 2)}))], ['× Novenber / Nobember → ○ November', '数字（11）や省略（Nov.）は不可']),
    ('〔日本語のメモ〕をもとに，空欄 D に適切な3語以上の英語を書きなさい。（3点）', 8, '3語以上の英語', '（例）you will enjoy',
     [('メモ：「きっと楽しんでいただけると思います」', '<p>We are sure that ＋ <b class="r">you will enjoy</b> ＋ it! → 主語 you・未来 will・動詞 enjoy で3語。</p>')], ['it は空欄のあとにあるので書かない']),
    ('次は，学校ウェブサイトの画面の一部です。Ren は，フェスティバル後，来場してくれた方に対して，お礼の文を英語で掲載します。あなたが Ren なら，どのようなお礼の英文を掲載しますか。空欄 E に2文以上の英文を書きなさい。1文目は Thank you に続けて，「私たちのスポーツフェスティバルに来てくれてありがとう。」となるように書き，2文目以降は，【語群】の中の語を1語のみ使って，来年も来場してもらえるような内容を書きなさい。（5点）'
     + box('To everyone who visited us,<br>　　　<b>E</b><br>【語群】・again　・more　・see'), 18, 'お礼の英文', '（例）Thank you for coming to our sports festival. We hope to see you again next year.',
     [('1文目：Thank you for ～ing', '<p>Thank you <b>for coming to</b> our sports festival.</p>'), ('2文目：語群から1語だけ使う', '<p>again を使う：Please come <b>again</b> next year.<br>see を使う：We want to <b>see</b> you next year, too.<br>more を使う：Next year, we will have <b>more</b> fun events.</p>')], ['語群の語は「1語のみ」。2語使うと条件に合わない']),
]
