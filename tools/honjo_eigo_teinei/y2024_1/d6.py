# -*- coding: utf-8 -*-
from nt2 import *
s = Src(6)
R = [('答え', '<b>My favorite color is</b> green.', '私のいちばん好きな色は緑です。'), ('数', '<b>I have two reasons.</b>', '理由が2つあります。'),
     ('理由1', '<b>First,</b> it is the color of nature.', '1つ目に、緑は自然の色です。'), ('くわしく', 'I often walk in the park near my house.', '私はよく家の近くの公園を歩きます。'), ('気持ち', 'I feel relaxed when I see green trees.', '緑の木を見ると、気持ちが落ち着きます。'),
     ('理由2', "<b>Second,</b> my soccer team's uniform is green.", '2つ目に、サッカーチームのユニフォームが緑です。'), ('くわしく', 'I wear it in every game.', '試合のたびに、それを着ます。'), ('気持ち', 'It makes me strong.', 'それは私を強くしてくれます。'),
     ('まとめ', '<b>So, I like</b> green <b>the best.</b>', 'だから、緑がいちばん好きです。')]
CARDS = essay(s, 'あなたのいちばん好きな色について書きなさい', '持ち物や自然にある色は、理由を書きやすい。本当にいちばん好きかどうかは、点に関係ない。', R,
    [['空の色だ', 'It is the color of the sky.'], ['きれい', 'It is beautiful.'], ['自分のかばんの色', 'My bag is blue.'], ['自分の部屋の色', 'My room is white.'], ['元気になる', 'It makes me happy.']],
    ('*I often|!walk in the park|near my house.', '私はよく|公園を歩く|家の近くの', '私はよく家の近くの公園を歩きます。', '<p>I often ～（よく～する）は、どの題でも使える「くわしく」の文。赤い所をかえるだけ。</p>'),
    ('*It makes me|!strong.', 'それは私を～にする|強い', 'それは私を強くしてくれます。', '<p>It makes me happy.（うれしくしてくれる）のように、気持ちの短い文を足すと1文ふえる。</p>'),
    ['a green と書く。→ 色の名前に <b>a</b> はつけない。', 'It makes me happ<b>ily</b> と書く。→ make me のあとは <b>happy</b>。', '7文で終わる。→ 8文より少ないと点がへる。気持ちの文を1つ足す。'],
    yes='色を1つ（緑）', fixed=(0, 1))
