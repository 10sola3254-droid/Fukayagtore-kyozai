# -*- coding: utf-8 -*-
from nt2 import *
s = Src(6)
R = [('答え', '<b>My favorite subject is</b> science.', '私のいちばん好きな教科は理科です。'), ('数', '<b>I have two reasons.</b>', '理由が2つあります。'),
     ('理由1', '<b>First,</b> I like doing experiments.', '1つ目に、実験をするのが好きです。'), ('くわしく', 'We often use many kinds of tools in the science room.', '理科室で、よくいろいろな道具を使います。'), ('気持ち', 'It is exciting for me.', 'それは私にとって、わくわくすることです。'),
     ('理由2', '<b>Second,</b> I am interested in animals and plants.', '2つ目に、動物や植物に興味があります。'), ('くわしく', 'I can learn a lot about them in science class.', '理科の授業で、それらについてたくさん学べます。'), ('夢', 'I want to be a scientist in the future.', 'しょうらいは科学者になりたいです。'),
     ('まとめ', '<b>So, I like</b> science <b>the best.</b>', 'だから、理科がいちばん好きです。')]
CARDS = essay(s, '学校でいちばん好きな教科について書きなさい', '授業ですることを思い出せば、理由を書きやすい。本当にいちばん好きかどうかは、点に関係ない。', R,
    [['楽しい', 'It is fun.'], ['先生がおもしろい', 'The teacher is interesting.'], ['歌うのが好き', 'I like singing.'], ['体を動かすのが好き', 'I like playing sports.'], ['役に立つ', 'It is useful.']],
    ('We often|!use many kinds of tools|*in the science room.', '私たちはよく|いろいろな道具を使う|理科室で', '理科室で、よくいろいろな道具を使います。', '<p>赤い所を、授業ですることにかえる（sing songs 歌を歌う・play basketball バスケットボールをする）。</p>'),
    ('*I want to be|!a scientist|in the future.', '私は～になりたい|科学者|しょうらい', 'しょうらいは科学者になりたいです。', '<p>しょうらいの夢を足すと、1文ふえる。a teacher（先生）などにかえてもよい。</p>'),
    ['english と書く。→ English・Japanese は<b>大文字</b>で始める。', 'I am interest<b>ing</b> in と書く。→「興味がある」は interest<b>ed</b>。', '7文で終わる。→ 8文より少ないと点がへる。気持ちの文を1つ足す。'],
    yes='教科を1つ（理科）', fixed=(0, 1))
