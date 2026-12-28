# -*- coding: utf-8 -*-
from nt2 import *
s = Src(6)
R = [('しょうかい', '<b>I have a friend called</b> Ken.', '私にはケンという友だちがいます。'), ('出会い', '<b>We met in</b> elementary school.', '私たちは小学校で出会いました。'),
     ('性格', '<b>He is</b> kind and funny.', '彼は親切でおもしろいです。'), ('得意', '<b>He is good at</b> playing the guitar.', '彼はギターをひくのが得意です。'), ('くわしく', 'He sometimes plays it for us after school.', 'ときどき放課後に、私たちのためにひいてくれます。'),
     ('いっしょに', '<b>We often</b> study <b>together</b> in the library.', '私たちはよく図書館でいっしょに勉強します。'), ('くわしく', 'He helps me when I have a question.', '質問があるとき、彼は助けてくれます。'), ('気持ち', 'I always have a good time with him.', '彼といると、いつも楽しいです。'),
     ('まとめ', '<b>I hope we will be good friends forever.</b>', 'ずっとよい友だちでいたいです。')]
CARDS = essay(s, 'あなたの友だちの1人について書きなさい', '友だちは<b>1人</b>にしぼる。得意なことや、いっしょにすることが思いうかぶ友だちだと書きやすい。', R,
    [['親切だ', 'He is kind.'], ['おもしろい', 'She is funny.'], ['走るのが得意', 'He is good at running.'], ['絵をかくのが得意', 'She is good at drawing pictures.'], ['音楽が好き', 'He likes music.']],
    ('We often|!study|*together|in the library.', '私たちはよく|勉強する|いっしょに|図書館で', '私たちはよく図書館でいっしょに勉強します。', '<p>赤い所を、いっしょにすること（play soccer サッカーをする・play games ゲームをする）にかえる。</p>'),
    ('*He helps me|when I have|a question.', '彼は助けてくれる|もっているとき|質問を', '質問があるとき、彼は助けてくれます。', '<p>女の子の友だちなら、He を <b>She</b>、him を <b>her</b> にかえる。</p>'),
    ['He help me と書く。→ He・She のときは動きに <b>s</b>（help<b>s</b>）。', 'good at play と書く。→ at のあとは <b>～ing</b>（playing）。', '7文で終わる。→ 8文より少ないと点がへる。気持ちの文を1つ足す。'],
    yes='友だちを1人', fixed=(0, 1, 3), kata='しょうかい → どんな人 → いっしょにすること → まとめ', s1='名前・場所・得意なことだけ、自分の友だちにかえる。',
    s2=('「どんな人か」はかんたんな文でよい', '1つか2つ選んで、「性格」「得意」の所に書く。'))
