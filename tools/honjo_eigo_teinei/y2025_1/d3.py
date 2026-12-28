# -*- coding: utf-8 -*-
from nt2 import *
s = Src(3)
HEAD = head(s, '書きかえ（同じ意味の文）', '上の文と下の文は、<b>ほぼ同じ意味</b>。（　）に1語を入れる。長文を読まなくてよいので、<b>先に解くと時間が浮く</b>。',
    [('(1)', '3人の中でいちばん～', 3), ('(2)', '2人とも', 2), ('(3)', '私のもの', 3), ('(4)', 'おたがいに', 2)],
    extra=dougu('解き方はいつも同じ', flow('上の文を日本語にする', '下の文と<b>同じ所</b>を消す', '!残った意味を1語で書く')))
A = dict(half=True)
def bou(xs):
    return '<div style="display:flex;align-items:flex-end;gap:7mm;margin:1mm 0 1.5mm 4mm">' + ''.join(f'<div style="text-align:center"><div style="width:11mm;height:{h}mm;background:{c};border:1.2pt solid #1F4E79;border-radius:1mm 1mm 0 0"></div><b>{n}</b></div>' for n, h, c in xs) + '</div>'
q1 = card(s, 1, '(1)', '3人の中でいちばん～', '背の高さをくらべて、ピーターが<b>3人の中で何番目</b>かを1語で書く。',
    ('くらべる形', dt(['形', '意味'], [['tall', '背が高い'], ['tall<b>er</b> than ～', '～<b>より</b>高い'], ['the tall<b>est</b> of the three', '3人の中で<b>いちばん</b>高い']])),
    ('3人の背の高さを絵にかく。', '文だけだとこんがらがる。絵にすれば、すぐわかる。'),
    [('絵にかく', bou([('Jim', 13, '#eee'), ('Fred', 18, '#bbdefb'), ('Peter', 24, '#ffcdd2')]) + '<p>フレッドはジムより高く、ピーターより低い。</p>'),
     ('入れて読む', wg('Peter|is|*the|!tallest|*of the three boys.', 'ピーターは|～だ|その|いちばん背が高い|3人の男の子の中で', 'ピーターは3人の中でいちばん背が高い。'))],
    ['taller と書く。→ 前に <b>the</b>、うしろに <b>of the three</b> があれば <b>-est</b>。'], note='いちばん背が高い', **A)
q2 = card(s, 2, '(2)', '2人とも', '「メアリー<b>と</b>ジェーン」の<b>前</b>に1語を入れて、「2人とも」の意味にする。',
    ('both A and B ＝ AもBも両方', tiles([('Both', '両方とも', 4), ('Mary', 'メアリー', 1), ('and', 'と', 4), ('Jane', 'ジェーン', 1)])),
    ('and を見つける。', 'and とセットで使う「両方」の言葉は both。'),
    [('入れて読む', wg('!Both|Mary|*and|Jane|like swimming.', '両方とも|メアリー|と|ジェーンは|水泳が好き', 'メアリーもジェーンも、2人とも水泳が好きだ。'))],
    ['both と小さい字で書く。→ 文のはじめなので<b>大文字の B</b>。'], note='両方とも', **A)
q3 = card(s, 3, '(3)', '私のもの', '「この本は<b>私のものだ</b>」。belongs to me（私に属する）を1語で言いかえる。',
    ('～のもの', dt(['～は', '～の', '～を', '<b>～のもの</b>'], [['I', 'my', 'me', '<b>mine</b>'], ['you', 'your', 'you', '<b>yours</b>'], ['he', 'his', 'him', '<b>his</b>'], ['she', 'her', 'her', '<b>hers</b>']])),
    ('表の「私」の行、いちばん右を見る。', '1語で「私のもの」と言えるのは mine。'),
    [('入れて読む', wg('This book|is|!mine.', 'この本は|～だ|私のもの', 'この本は私のものだ。'))],
    ['my と書く。→ my のあとには名前がいる（my book）。', 'me と書く。→ me は「私を・私に」。'], note='私のもの', **A)
q4 = card(s, 4, '(4)', 'おたがいに', '「私は兄（弟）を助け、兄（弟）も私を助ける」＝「私たちは<b>おたがいを</b>助ける」。',
    ('each other ＝ おたがい', flow('私<small>助ける →</small>', '兄・弟<small>← 助ける</small>').replace('→</span>', '⇄</span>') + '<p>2語でひとかたまり：<b>each other</b>。</p>'),
    ('（　）のうしろの other を見る。', 'other の前に入って「おたがい」になるのは each。'),
    [('入れて読む', wg('We|help|!each|*other.', '私たちは|助ける|おたがい|（セット）', '私たちはおたがいを助け合う。'))],
    ['an と書く。→ another は1語の別の言葉。', '（　）に each other と2語書く。→ other はもう書いてある。'], note='each other で「おたがい」', **A)
CARDS = [HEAD, NP(q1, q2), NP(q3, q4)]
