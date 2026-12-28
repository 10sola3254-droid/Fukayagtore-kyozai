# -*- coding: utf-8 -*-
from nt2 import *
s = Src(6)
R = [('答え', '<b>My favorite food is</b> curry and rice.', '私のいちばん好きな食べ物はカレーライスです。'), ('数', '<b>I have two reasons.</b>', '理由が2つあります。'),
     ('理由1', '<b>First,</b> my mother often cooks it for me.', '1つ目に、母がよく作ってくれます。'), ('くわしく', 'Her curry has a lot of vegetables in it.', '母のカレーには野菜がたくさん入っています。'), ('気持ち', 'It is very delicious.', 'とてもおいしいです。'),
     ('理由2', '<b>Second,</b> I can make it by myself.', '2つ目に、自分で作ることができます。'), ('くわしく', 'I sometimes cook it for my family on Sundays.', '日曜日に、ときどき家族に作ります。'), ('気持ち', 'They look happy when they eat it.', '食べるとき、家族はうれしそうです。'),
     ('まとめ', '<b>So, I like</b> curry and rice <b>the best.</b>', 'だから、カレーライスがいちばん好きです。')]
CARDS = essay(s, 'あなたのいちばん好きな食べ物は何ですか', '家でよく食べるものは、理由を書きやすい。本当にいちばん好きかどうかは、点に関係ない。（sushi・ramen もそのまま書ける）', R,
    [['おいしい', 'It is delicious.'], ['家族が作ってくれる', 'My mother cooks it for me.'], ['自分で作れる', 'I can make it.'], ['体によい', 'It is good for our health.'], ['安い', 'It is cheap.']],
    ('*I sometimes|!cook it|for my family|on Sundays.', '私はときどき|それを作る|家族に|日曜日に', '日曜日に、ときどき家族に作ります。', '<p>作らない人は eat it with my family（家族と食べる）にかえる。<b>だれと・いつ</b>を足すと「くわしく」の文になる。</p>'),
    ('!It is|very delicious.', 'それは～だ|とてもおいしい', 'とてもおいしいです。', '<p>気持ちの短い文（It is very delicious. ／ I feel happy.）を足すと、1文ふえる。</p>'),
    ['a sushi と書く。→ 料理の名前に <b>a</b> はつけない。', 'because is delicious と書く。→ because のあとにも「だれが・何が」がいる（because <b>it</b> is ～）。', '7文で終わる。→ 8文より少ないと点がへる。気持ちの文を1つ足す。'],
    yes='食べ物を1つ（カレーライス）', fixed=(0, 1))
