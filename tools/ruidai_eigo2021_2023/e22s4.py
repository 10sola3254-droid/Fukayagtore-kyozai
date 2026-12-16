# -*- coding: utf-8 -*-
from ek import *   # noqa
U, FIELD = '大問4', '英語'
T = '2022 英語《学校選択》 類題プリント　大問4'
SUB = '本番 学校選択 大問4（道具をどのように使うか＋理由の英作文 40語以上50語程度）と同じ型'
BSUB = '大問4（10点）。時間のめやす 12分'

KATA = tbl([['順番', '書くこと', '使える表現'], ['① 考え', '何をどう使うか', 'I will use A to ～. / I will use A when ～.'], ['② 理由', 'なぜその使い方か', 'Because ～. / It is ～ to ...'], ['③ もう1つ・例', 'B の使い方・具体例', 'Also, I will use B to ～. / For example, ～.'], ['④ まとめ', 'まとめの1文', 'So, I can ～.']])

A = [
    ('問1', 'I will use ～ to ...（使い方の1文目）', [
        ('「私は単語の意味を調べるために辞書を使います。」を英語で書きなさい。', 10),
        ('「私は英語の歌を聞くためにスマートフォンを使います。」を英語で書きなさい。', 10)],
     [('I will use a dictionary to check the meanings of words.', '<p>use A to ～「～するために A を使う」。</p>' + KATA), ('I will use my smartphone to listen to English songs.', '<p>listen to ～ の to を忘れない。</p>')],
     'use ＋ 道具 ＋ to ＋ 動詞の原形'),
    ('問2', '理由・具体例を書く', [
        ('辞書を使う理由を Because で始めて1文で書きなさい（「例文がたくさんのっているから」）。', 12),
        ('スマートフォンを使う良い点を It is ～ to ... の形で1文書きなさい（「いつでもどこでも英語を聞くのは簡単だ」）。', 12)],
     [('Because it has many example sentences.', '<p>主語 it ＝ the dictionary。</p>'), ('It is easy to listen to English anytime and anywhere.', '<p>It is ～ to ...「…するのは～だ」。</p>')],
     '理由は「その道具だからできること」を具体的に'),
    ('問3', '語数・見直し', [
        ('次の文の語数を数えなさい（符号は数えない）。<br>I will use the Internet to watch English news.', 6),
        ('まちがいを直しなさい。<br>I use dictionary for check new word.', 10)],
     [('9語', ''), ('I use a dictionary to check new words.', '<p>a をつける／to ＋ 原形（for check は ×）／new words（複数）。</p>')],
     '冠詞 a・to ＋ 原形・複数形を見直す'),
]

B = [
    ('次の英文を読んで，下線部の質問に対するあなたの考えを，その理由が伝わるように，〔記入上の注意〕に従って 40 語以上 50 語程度の英語で書きなさい。（10点）'
     + box('Today, we have many things to help us learn English, such as paper dictionaries, smartphones, and English books. Each of them has good points. <u>How will you use things, such as dictionaries or smartphones, when you learn English?</u>')
     + box('〔記入上の注意〕① 解答欄の下線の上に1語ずつ書きなさい。符号（, . ? ! など）は語数に含めません。<br>② 英文の数は問いません。'), 40, '道具の使い方と理由',
     '（例）I will use a paper dictionary to check the meanings of new words, because it has many example sentences. Also, I will use my smartphone to listen to English songs and news. It is easy to listen to English anytime and anywhere, so I can improve my listening skills.（49語）',
     [('道具ごとのヒント（型：① I will use A to ～ → ② 理由 → ③ Also, B → ④ so I can ～）', tbl([['道具', '使い方', 'よい点'], ['紙の辞書', 'check the meanings of words', 'many example sentences'], ['スマートフォン', 'listen to English songs / watch videos', 'anytime and anywhere'], ['英語の本', 'read easy stories', 'learn many words'], ['図書館', 'borrow English books', 'free（無料）']]))],
     ['見直し：40〜50語か／「使い方」と「理由」の両方があるか', '「便利だから」だけでは弱い。何ができるかを具体的に', '× use for study → ○ use A to study']),
]
