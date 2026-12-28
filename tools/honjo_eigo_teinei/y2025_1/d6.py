# -*- coding: utf-8 -*-
from nt2 import *
s = Src(6)
R = [('答え', '<b>My favorite month is</b> August.', '私のいちばん好きな月は8月です。'), ('数', '<b>I have two reasons.</b>', '理由が2つあります。'),
     ('理由1', '<b>First,</b> we have a long summer vacation in August.', '1つ目に、8月には長い夏休みがあります。'), ('くわしく', 'I can play soccer with my friends every day.', '毎日、友だちとサッカーができます。'), ('気持ち', 'It is a lot of fun.', 'とても楽しいです。'),
     ('理由2', '<b>Second,</b> there is a summer festival in my town.', '2つ目に、私の町で夏祭りがあります。'), ('くわしく', 'I enjoy watching fireworks with my family.', '家族と花火を見て楽しみます。'), ('気持ち', 'They are very beautiful.', '花火はとてもきれいです。'),
     ('まとめ', '<b>So, I like</b> August <b>the best.</b>', 'だから、8月がいちばん好きです。')]
CARDS = essay(s, 'あなたのいちばん好きな月は何ですか', '行事や休みが多い月は、理由を書きやすい。本当にいちばん好きかどうかは、点に関係ない。（誕生日の月・12月などでもよい）', R,
    [['夏休みがある', 'We have a summer vacation.'], ['誕生日がある', 'My birthday is in this month.'], ['クリスマスがある', 'We have Christmas.'], ['雪で遊べる', 'I can play in the snow.'], ['すずしい', 'It is cool.']],
    ('*I can|!play soccer|with my friends|every day.', '私はできる|サッカーをする|友だちと|毎日', '毎日、友だちとサッカーができます。', '<p>I can ～（～できる）は、どの月でも使える「くわしく」の文。赤い所をかえるだけ。</p>'),
    ('!It is|a lot of fun.', 'それは～だ|とても楽しい', 'とても楽しいです。', '<p>気持ちの短い文（It is a lot of fun. ／ I feel happy.）を足すと、1文ふえる。</p>'),
    ['august と小さい字で書く。→ 月の名前は<b>大文字</b>で始める（<b>A</b>ugust）。', 'I can swimming と書く。→ can のあとは<b>もとの形</b>（I can <b>swim</b>）。', '7文で終わる。→ 8文より少ないと点がへる。気持ちの文を1つ足す。'],
    yes='月を1つ（8月）', fixed=(0, 1))
