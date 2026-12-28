# -*- coding: utf-8 -*-
from nt2 import *
s = Src(6)
R = [('意見', '<b>Yes, I do.</b>', 'はい、思います。'), ('意見', '<b>I think it is important to</b> eat breakfast.', '朝食を食べることは大切だと思います。'), ('数', '<b>I have two reasons.</b>', '理由が2つあります。'),
     ('理由1', '<b>First,</b> breakfast gives us energy.', '1つ目に、朝食はエネルギーをくれます。'), ('くわしく', "If I don't eat breakfast, I feel tired at school.", '食べないと、学校でつかれます。'),
     ('理由2', '<b>Second,</b> I can study better after breakfast.', '2つ目に、朝食のあとはよく勉強できます。'), ('くわしく', 'I can listen to my teachers carefully in the morning.', '午前中、先生の話をよく聞けます。'),
     ('自分の例', 'I eat rice and miso soup every morning.', '毎朝、ごはんとみそ汁を食べます。'), ('まとめ', '<b>So, I think we should</b> eat breakfast every day.', 'だから、毎日食べるべきだと思います。')]
CARDS = essay(s, '朝食を食べることは大切だと思いますか', '「朝食は大切」のほうが、理由を書きやすい。どちらの考えを書いても、点は同じ。', R,
    [['元気が出る', 'It gives us energy.'], ['つかれる', 'I feel tired.'], ['おなかがすく', 'I get hungry.'], ['よく勉強できる', 'I can study better.'], ['体によい', 'It is good for our health.']],
    ("*If|I don't eat|breakfast,|!I feel tired|at school.", 'もし|食べないなら|朝食を|つかれる|学校で', 'もし朝食を食べないと、学校でつかれる。', '<p>If ～, … ＝「もし～なら、…」。理由のあとにこの文を足すと、1文ふえる。</p>'),
    ('I eat|!rice and miso soup|*every morning.', '私は食べる|ごはんとみそ汁を|毎朝', '毎朝、ごはんとみそ汁を食べます。', '<p>赤い所を、自分が食べるもの（bread パン・eggs たまご・fruit くだもの）にかえる。</p>'),
    ['I will tired と書く。→ I <b>feel</b> tired。tired の前には動きの言葉がいる。', 'I think important と書く。→ I think <b>it is</b> important。', '7文で終わる。→ 8文より少ないと点がへる。くわしい文を1つ足す。'])
