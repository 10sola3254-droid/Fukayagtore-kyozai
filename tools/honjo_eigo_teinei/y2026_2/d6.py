# -*- coding: utf-8 -*-
from nt2 import *
s = Src(6)
R = [('意見', '<b>Yes, I do.</b>', 'はい、思います。'), ('意見', '<b>I think it is important to</b> exercise every day.', '毎日運動することは大切だと思います。'), ('数', '<b>I have two reasons.</b>', '理由が2つあります。'),
     ('理由1', '<b>First,</b> exercise is good for our health.', '1つ目に、運動は体によいです。'), ('くわしく', 'If we exercise every day, we can sleep well at night.', '毎日運動すれば、夜よくねむれます。'),
     ('理由2', '<b>Second,</b> we can feel happy when we exercise.', '2つ目に、運動すると楽しい気持ちになれます。'), ('くわしく', 'When I am tired of studying, I go running and feel better.', '勉強につかれたとき、走ると気分がよくなります。'),
     ('自分の例', 'I walk to school with my friends every day.', '毎日、友だちと歩いて学校に行きます。'), ('まとめ', '<b>So, I think we should</b> exercise every day.', 'だから、毎日運動するべきだと思います。')]
CARDS = essay(s, '毎日運動することは大切だと思いますか', '「運動は大切」のほうが、理由を書きやすい。どちらの考えを書いても、点は同じ。（exercise ＝ 運動する）', R,
    [['体によい', 'It is good for our health.'], ['よくねむれる', 'We can sleep well.'], ['強くなれる', 'We can become strong.'], ['楽しい', 'It is fun.'], ['友だちができる', 'We can make friends.']],
    ('*If|we exercise|every day,|!we can sleep well|at night.', 'もし|運動すれば|毎日|よくねむれる|夜に', '毎日運動すれば、夜よくねむれる。', '<p>If ～, … ＝「もし～なら、…」。理由のあとにこの文を足すと、1文ふえる。</p>'),
    ('I|!walk to school|with my friends|*every day.', '私は|歩いて学校に行く|友だちと|毎日', '毎日、友だちと歩いて学校に行きます。', '<p>赤い所を、自分がする運動（play soccer サッカーをする・run 走る・ride my bike 自転車に乗る）にかえる。</p>'),
    ['everyday と1語で書く。→「毎日」は <b>every day</b> と2語。', 'good to our health と書く。→ good <b>for</b> ～（～によい）。', '7文で終わる。→ 8文より少ないと点がへる。くわしい文を1つ足す。'])
