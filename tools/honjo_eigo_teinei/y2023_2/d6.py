# -*- coding: utf-8 -*-
from nt2 import *
s = Src(6)
R = [('だれか', '<b>My favorite person is</b> my grandmother.', '私のいちばん好きな人は祖母です。'), ('くわしく', 'She lives near my house.', '祖母は私の家の近くに住んでいます。'),
     ('性格', '<b>She is</b> kind and always smiling.', '親切で、いつもにこにこしています。'), ('得意', '<b>She is good at</b> cooking.', '料理が得意です。'), ('くわしく', 'Her curry is the best in the world.', '祖母のカレーは世界一です。'),
     ('理由', '<b>I like her because</b> she always listens to me.', 'いつも私の話を聞いてくれるので、祖母が好きです。'), ('思い出', 'When I was sad, she talked with me for a long time.', '私が悲しかったとき、長い時間話してくれました。'), ('気持ち', 'I felt happy after that.', 'そのあと、うれしい気持ちになりました。'),
     ('まとめ', '<b>I want to be a person like her.</b>', '私は祖母のような人になりたいです。')]
CARDS = essay(s, 'あなたのいちばん好きな人について書きなさい', '家族や先生など、よく知っている人だと書きやすい。人は<b>1人</b>にしぼる。', R,
    [['やさしい', 'He is kind.'], ['おもしろい', 'She is funny.'], ['歌うのが得意', 'She is good at singing.'], ['スポーツが得意', 'He is good at sports.'], ['いつも助けてくれる', 'He always helps me.']],
    ('*I like her because|!she always|!listens to me.', '彼女が好きだ、なぜなら|彼女はいつも|私の話を聞いてくれる', 'いつも私の話を聞いてくれるので、好きです。', '<p>because のあとに「だれが どうする」を書く。赤い所をかえるだけ。</p>'),
    ('*I felt happy|after that.', 'うれしく感じた|そのあと', 'そのあと、うれしい気持ちになりました。', '<p>思い出のあとに気持ちの短い文を足すと、1文ふえる。</p>'),
    ['She live と書く。→ He・She のときは動きに <b>s</b>（live<b>s</b>）。', 'I like <b>she</b> と書く。→ like のあとは <b>her</b>（男の人なら him）。', '7文で終わる。→ 8文より少ないと点がへる。気持ちの文を1つ足す。'],
    yes='人を1人（祖母）', fixed=(0, 3, 5), kata='だれか → どんな人 → 理由・思い出 → まとめ', s1='人と、その人のことだけをかえる。男の人なら She を He、her を him にする。',
    s2=('「どんな人か」はかんたんな文でよい', '1つか2つ選んで、「性格」「得意」「理由」の所に書く。'))
