# -*- coding: utf-8 -*-
"""農三 2025年度 第1回 英語 類題プリント（大問3 適語選択／大問4 物語・パン屋の親切／大問5 説明文・サンゴ礁）"""
from nk import *   # noqa
K = '251'
Q3 = '次の文の（　　）に入る最も適当なものを選び、その番号を書きなさい。'

# ============================ 大問3 ============================
D3 = mod(K, 3,
    SUB='本番 大問3（適語選択 5問：間接疑問・関係代名詞 which・受け身・pay attention to・名詞を後ろから説明する ～ing）と同じ型',
    BSUB='大問3 全5問。時間のめやす 5分',
    A=[
        ('問1', '間接疑問：疑問詞 ＋ 主語 ＋ 動詞', [
            ('I don\'t know (　　).' + c4('where does he live', 'where he lives', 'he lives where', 'does he live where', cols=2), 3),
            ('Can you tell me (　　)?' + c4('what time is it', 'it is what time', 'what time it is', 'is it what time', cols=2), 3)],
         [('② where he lives', '<p>文の中に入った疑問文は〈疑問詞 ＋ 主語 ＋ 動詞〉の順。does は使わない。</p>'),
          ('③ what time it is', '<p>What time is it? が文の中に入ると what time <b>it is</b>。</p>')],
         'know・tell me・ask などのあとの疑問文は「ふつうの文の順」になる'),
        ('問2', '関係代名詞 which（もの）・who（人）', [
            ('This is the book (　　) I bought yesterday.' + c4('which', 'who', 'whose', 'where'), 3),
            ('I have a friend (　　) lives in London.' + c4('which', 'who', 'whose', 'what'), 3)],
         [('① which', '<p>前の名詞 the book は「もの」→ which（that でもよい）。</p>'),
          ('② who', '<p>前の名詞 a friend は「人」→ who。</p>')],
         '空所の前の名詞が「もの」→ which、「人」→ who'),
        ('問3', '受け身 〈be ＋ 過去分詞〉「～される」', [
            ('This temple (　　) about 500 years ago.' + c4('builds', 'built', 'was building', 'was built', cols=2), 3),
            ('English (　　) in many countries.' + c4('speaks', 'is spoken', 'is speaking', 'spoke', cols=2), 3)],
         [('④ was built', '<p>寺は「建てられた」側 → 受け身 was built。</p>'),
          ('② is spoken', '<p>英語は「話される」側 → is spoken。</p>')],
         '主語が「する側」か「される側」かを考える。魚・寺・言葉は「される側」'),
        ('問4', 'pay attention to ～「～に注意をはらう」など動詞とセットの名詞', [
            ('Please pay (　　) to the signs on the road.' + c4('attention', 'money', 'respect', 'time', cols=2), 3),
            ('Let\'s take (　　) of our little sister.' + c4('care', 'part', 'place', 'time', cols=2), 3)],
         [('① attention', '<p>pay attention to ～「～に注意をはらう」。</p>'),
          ('① care', '<p>take care of ～「～の世話をする」。</p>')],
         'pay attention to ～、take care of ～、take part in ～ はセットで覚える'),
        ('問5', '名詞を後ろから説明する ～ing（～している）', [
            ('The boy (　　) under the tree is my brother.' + c4('sit', 'sat', 'sitting', 'sits', cols=2), 3),
            ('Look at the girl (　　) the piano.' + c4('play', 'playing', 'played', 'plays', cols=2), 3)],
         [('③ sitting', '<p>The boy sitting under the tree「木の下にすわっている少年」。is が本当の動詞なので sits・sat は×。</p>'),
          ('② playing', '<p>the girl playing the piano「ピアノをひいている少女」。</p>')],
         '文に動詞がもうあるときは、空所は ～ing（している）か 過去分詞（された）'),
    ],
    B=[
        (Q3 + '<br>Do you know (　　)?' + c4('where is the station', 'where the station is', 'is the station where', 'the station is where', cols=2), 3, '間接疑問', '②',
         [('文の中の疑問文', '<p>Do you know のあと → 〈疑問詞 ＋ 主語 ＋ 動詞〉＝ <b class="r">where the station is</b>。</p>')], ['Where is the station? の順のまま入れない']),
        (Q3 + '<br>The cake (　　) my mother made was delicious.' + c4('who', 'whose', 'which', 'where'), 3, '関係代名詞 which', '③',
         [('前の名詞はもの', '<p>The cake（もの）＋ <b class="r">which</b> my mother made「母が作ったケーキ」。</p>')], ['who は人のとき']),
        (Q3 + '<br>These pictures (　　) by my father last year.' + c4('take', 'took', 'were taken', 'were taking', cols=2), 3, '受け身（過去）', '③',
         [('写真は「撮られる」側', '<p>by my father（父によって）→ 受け身。last year・複数の pictures → <b class="r">were taken</b>。</p>')], ['by ～ があれば受け身のサイン']),
        (Q3 + '<br>You should pay (　　) to your health.' + c4('money', 'attention', 'time', 'care', cols=2), 3, 'pay attention to', '②',
         [('pay ＋ ？ ＋ to', '<p>pay <b class="r">attention</b> to ～「～に注意をはらう」。</p>')], ['pay money to ～ は「～にお金をはらう」で意味が合わない']),
        (Q3 + '<br>The man (　　) with my father is our new teacher.' + c4('talks', 'talked', 'talking', 'talk', cols=2), 3, '後ろから説明する ～ing', '③',
         [('本当の動詞は is', '<p>The man <b class="r">talking</b> with my father「父と話している男性」が主語。動詞 is がもうあるので talks・talked は×。</p>')], ['動詞が2つになる文はない']),
    ])

# ============================ 大問4 ============================
P4 = [
    ('Long ago, there was a baker named Ben in a small village. He made simple bread in his small bakery, and he was known for his kind heart. (　㋐　) Ben was not rich, he often gave bread to people who were hungry. One rainy evening, Ben saw a young boy standing in front of his shop. The boy was wet and cold, and he had no money.',
     'むかし、小さな村にベンというパン屋がいた。彼は小さな店でかんたんなパンを作り、やさしい心で知られていた。㋐ベンはお金持ちではなかったけれども、おなかをすかせた人によくパンをあげた。ある雨の夕方、ベンは店の前に立っている少年を見た。少年はぬれて寒そうで、お金を持っていなかった。'),
    ('The boy said, "I lost my bag, and I can\'t find my father." ' + u('Ben took him into the shop', '㋑') + ' because he thought that nobody should be cold and hungry. He gave the boy warm bread and his own umbrella. The boy smiled and said, "Thank you."',
     '少年は「かばんをなくして、お父さんが見つからないんです」と言った。だれも寒くておなかがすいた思いをするべきではないと考えたので、㋑ベンは少年を店に入れた。ベンは少年に温かいパンと自分のかさをあげた。少年はほほえんで「ありがとう」と言った。'),
    ('Later, the boy\'s father found him. He said to Ben, "Many people help others only when they can (　㋒　) something back. But you helped my son and asked for nothing."',
     'あとで少年の父親が少年を見つけた。父親はベンに言った。「多くの人は、何かを（㋒得られる）ときだけ人を助けます。でもあなたは息子を助けて、何も求めませんでした。」'),
    ('A month later, the boy and his father came back to the bakery in a big car. The father was the owner of a large hotel in the city. He wanted ' + u('to thank', '㋓') + ' Ben again. The boy said, "' + u('You were the only person (1 who　2 me　3 lost　4 was　5 helped　6 I　7 when).', '㋔') + '" The father asked Ben to make bread for his hotel every day.',
     '1か月後、少年と父親は大きな車でパン屋にもどってきた。父親は町の大きなホテルの持ち主だった。彼はもう一度ベンに㋓お礼を言いたかった。少年は言った。「㋔あなたは、ぼくが道に迷っていたときに助けてくれたただ一人の人でした。」父親はベンに、毎日ホテルのためにパンを作ってほしいとたのんだ。'),
    ('Ben was very happy, but he did not change. He still gave bread to hungry people. The boy said, "I will never (　㋕　) that rainy evening." Ben\'s story shows that kindness can come back to us in a surprising way.',
     'ベンはとても喜んだが、変わらなかった。彼は今もおなかをすかせた人にパンをあげた。少年は「あの雨の夕方のことは決して（㋕忘れ）ません」と言った。ベンの話は、親切が思いがけない形で自分にもどってくることがあると教えてくれる。'),
]
N4 = [('baker', 'パン屋'), ('bakery', 'パン屋（店）'), ('owner', '持ち主'), ('surprising', '思いがけない')]

D4 = mod(K, 4,
    SUB='本番 大問4（物語文：つなぎの語・下線部の理由・空所の動詞・不定詞の用法・並べかえ・空所の動詞・一致しないもの）と同じ型',
    BSUB='大問4 全7問。時間のめやす 12分',
    A=[
        ('問1', 'Although ～, … 「～だけれども、…」', [
            ('(　　) it was raining, we played soccer.' + c4('Although', 'But', 'So', 'If', cols=2), 3),
            ('(　　) he was tired, he helped his mother.' + c4('However', 'Because', 'Although', 'But', cols=2), 3)],
         [('① Although', '<p>文の最初に置いて2つの文をつなげるのは Although。But・However は前の文のあとに使う。</p>'),
          ('③ Although', '<p>疲れていた ⇔ 手伝った（反対）→ Although。Because だと理由になり合わない。</p>')],
         '文の最初で「～だけれども」と2つの文をつなぐ → Although（Though）。However・But は1つの文の最初では2文をつなげない'),
        ('問2', '下線部の理由は because のあと', [
            ('Mai opened the window because the room was hot.<br>窓を開けた理由は？' + c4('部屋が暑かったから', '部屋が寒かったから', '外を見たかったから', '母に言われたから', cols=2), 3),
            ('He went to bed early because he had a test the next day.<br>早く寝た理由は？' + c4('疲れていたから', '次の日にテストがあったから', '眠かったから', '病気だったから', cols=2), 3)],
         [('①', '<p>because the room was hot（部屋が暑かったから）。</p>'), ('②', '<p>because he had a test the next day。</p>')],
         '下線部のすぐ後ろの because ～ を日本語にして、選択肢とくらべる'),
        ('問3', '不定詞の用法（名詞的 ＝ want to・decide to・plan to）', [
            ('I want <u>to be</u> a doctor. と同じ用法は？' + c4('She decided <u>to study</u> abroad.', 'I went out <u>to buy</u> eggs.', 'I have no time <u>to play</u>.', 'I was happy <u>to meet</u> him.', cols=1), 3),
            ('He went to the station <u>to meet</u> his friend. と同じ用法は？' + c4('I like <u>to cook</u>.', 'She got up early <u>to catch</u> the train.', 'Give me something <u>to eat</u>.', 'My dream is <u>to travel</u>.', cols=1), 3)],
         [('①', '<p>want to be ＝「～になること（を望む）」名詞的。decided to study も「勉強すること（を決めた）」名詞的。</p>'),
          ('②', '<p>to meet ＝「会うために」副詞的（目的）。② to catch「乗るために」。</p>')],
         'want・decide・plan・hope・like ＋ to ～ は名詞的、「～するために」は副詞的'),
        ('問4', '並べかえ（the only person who ～ when …）', [
            ('「彼は私を笑わなかったただ一人の人だった」<br>He was the only person (1 at　2 laugh　3 didn\'t　4 me　5 who).　3番目と5番目は？', 4),
            ('「私がひとりのとき話しかけてくれたのはあなただけだった」<br>You were the only one (1 alone　2 talked　3 to　4 me　5 when　6 who　7 I　8 was).　3番目と5番目は？', 4)],
         [('3番目 2 laugh／5番目 4 me', '<p>who(5) didn\'t(3) <b>laugh</b>(2) at(1) <b>me</b>(4)。</p>'),
          ('3番目 3 to／5番目 5 when', '<p>who(6) talked(2) <b>to</b>(3) me(4) <b>when</b>(5) I(7) was(8) alone(1)。</p>')],
         '〈名詞 ＋ who ＋ 動詞 ～〉のあとに〈when ＋ 主語 ＋ 動詞〉をつなげる'),
        ('問5', '空所の動詞は「反対の言葉」がヒント', [
            ('Don\'t forget your umbrella. Please (　　) it.' + c4('remember', 'lose', 'catch', 'break', cols=2), 3),
            ('He didn\'t give anything. He only wanted to (　　) money.' + c4('give', 'get', 'lose', 'spend', cols=2), 3)],
         [('① remember', '<p>forget（忘れる）⇔ remember（覚えている）。</p>'), ('② get', '<p>give（あげる）⇔ get（もらう）。</p>')],
         'give ⇔ get、forget ⇔ remember、lose ⇔ find'),
    ],
    BPRE=['<p>次の英文を読み、後の問いに答えなさい。</p>' + psg('\n\n'.join(e for e, j in P4), N4)],
    BPRE_ANS=[ptr(P4, N4)],
    B=[
        ('本文中の空欄（　㋐　）に入る最も適当なものを選びなさい。' + c4('But', 'However', 'Although', 'If'), 3, 'Although', '③',
         [('文の形を見る', '<p>（　）Ben was not rich, he often gave bread …「お金持ちではなかった<b>けれども</b>、よくパンをあげた」。文の最初で2つの文をつなぐのは <b class="r">Although</b>。</p>')], ['But・However では「, he often gave …」とつながらない']),
        ('下線部㋑の理由として最も適当なものを選びなさい。' + c4('少年がベンの知り合いだったから', '少年がパンを買いに来たから', '少年の父親にたのまれたから', 'だれも寒くておなかがすいた思いをするべきではないと考えたから', cols=1), 3, '下線部の理由', '④',
         [('because のあと', '<p>because he thought that <b>nobody should be cold and hungry</b>.</p>')], ['③ 父親に会うのはあと']),
        ('本文中の空欄（　㋒　）に入る最も適当なものを選びなさい。' + c4('give', 'lose', 'get', 'take'), 3, '空所の動詞', '③',
         [('あとの文とくらべる', '<p>But you helped my son and <b>asked for nothing</b>（何も求めなかった）。多くの人は何かを<b class="r">get</b> back（返してもらえる）ときだけ助ける。</p>')], ['give back は「返す」で、助けた人がもらう話にならない']),
        ('下線部㋓ to thank と同じ用法の不定詞を含む文を選びなさい。' + c4('I went to the park <u>to play</u> tennis.', 'She decided <u>to study</u> in Canada.', 'I have no time <u>to watch</u> TV.', 'I was sad <u>to hear</u> the news.', cols=1), 3, '不定詞の用法', '②',
         [('㋓の用法', '<p>He wanted <b>to thank</b> Ben ＝「お礼を言うこと（を望んだ）」→ 名詞的用法。</p>'),
          ('同じ形', '<p>② decided <b>to study</b>「勉強すること（を決めた）」も名詞的。①目的 ③形容詞的 ④感情の原因。</p>')], ['want to ～ は「～したい」と訳すが、用法は名詞的']),
        ('下線部㋔の（　　）内の語を次の日本語に合うように並べかえるとき、（　　）内で3番目と5番目にくるものの組み合わせを選びなさい。<br>「あなたは、ぼくが道に迷っていたときに助けてくれたただ一人の人でした。」' + c4('5－7', '2－6', '2－7', '6－3'), 4, '並べかえ（who ～ when …）', '②',
         [('かたまりを作る', '<p>「助けてくれた人」＝ person <b>who</b>(1) <b>helped</b>(5) <b>me</b>(2)、「ぼくが道に迷っていたとき」＝ <b>when</b>(7) <b>I</b>(6) <b>was</b>(4) <b>lost</b>(3)。</p>'),
          ('3番目と5番目', '<p>who → helped → <b class="r">me（2）</b> → when → <b class="r">I（6）</b> → 2－6。</p>')], ['lost は「迷って」という形容詞のように使う（be lost）']),
        ('本文中の空欄（　㋕　）に入る最も適当なものを選びなさい。' + c4('forget', 'remember', 'catch', 'lose'), 3, '空所の動詞（never とセット）', '①',
         [('never とのつながり', '<p>I will <b>never</b> (　) that rainy evening.「あの雨の夕方を決して<b class="r">忘れない</b>」→ forget。</p>')], ['never remember だと「決して覚えていない」で反対の意味']),
        ('本文の内容と<b>一致しないもの</b>を1つ選びなさい。' + c4('Ben stopped giving bread to hungry people after he met the hotel owner.', 'Ben gave his own umbrella to the boy.', 'The boy\'s father was the owner of a large hotel.', 'The boy had no money when he stood in front of the shop.', cols=1), 3, '一致しないもの', '①',
         [('1つずつ本文と比べる', ox([('①', 'ホテルの持ち主に会ったあと、パンをあげるのをやめた', '×', 'he did not change. He still gave bread …'), ('②', '自分のかさをあげた', '○', 'his own umbrella'), ('③', '父親は大きなホテルの持ち主', '○', 'the owner of a large hotel'), ('④', '少年はお金を持っていなかった', '○', 'he had no money')]))], ['still（今も）は「続けている」の意味']),
    ])

# ============================ 大問5 ============================
P5 = [
    ('Forests are full of life on land, and coral reefs are full of life in the sea. Coral reefs cover a very small part of the ocean, but about a quarter of all sea animals live around them. Many of ' + u('them', '㋐') + ' have not been found by scientists yet. That is why people call coral reefs "the rainforests of the sea."',
     '森は陸の上の命でいっぱいで、サンゴ礁は海の中の命でいっぱいだ。サンゴ礁は海のほんの一部をおおっているだけだが、海の動物全体の約4分の1がそのまわりで暮らしている。㋐それら（海の動物）の多くは、まだ科学者に見つけられていない。そういうわけで、人々はサンゴ礁を「海の熱帯雨林」と呼ぶ。'),
    ('In the 1980s, many people began to visit beautiful beaches. People built hotels and roads near the sea, and dirty water from towns went into the sea. Also, some people broke coral to sell it to tourists.',
     '1980年代、多くの人が美しい浜辺を訪れはじめた。人々は海の近くにホテルや道路を建て、町のよごれた水が海に流れこんだ。また、観光客に売るためにサンゴを折る人もいた。'),
    ('In the 1990s, the sea became warmer. When the water is too warm, coral turns white. This is called *coral bleaching. If coral stays white for a long time, it dies. As the sea became warmer, the number of healthy coral reefs became (　㋑　).',
     '1990年代、海は温かくなった。水が温かすぎると、サンゴは白くなる。これは「サンゴの白化」と呼ばれる。サンゴが長い間白いままだと、死んでしまう。海が温かくなるにつれて、健康なサンゴ礁の数は（㋑より少なく）なった。'),
    ('Why does coral turn white? Very small plants live inside coral. They use sunlight to make food and give it to the coral. The coral gives the plants a safe home. They help each other ' + u('this way', '㋒') + '. But when the water is too warm, the plants leave the coral, and the coral loses its color and its food.',
     'なぜサンゴは白くなるのだろう。とても小さな植物がサンゴの中に住んでいる。その植物は太陽の光を使って栄養を作り、サンゴにあたえる。サンゴは植物に安全なすみかをあたえる。両者は㋒このようにして助け合っている。しかし水が温かすぎると、植物はサンゴから出て行き、サンゴは色と栄養を失う。'),
    ('If we lose coral reefs, many fish will lose their homes, and people who catch fish will lose their jobs. Using less energy and keeping the sea clean are important for coral. The land needs its forests, and the sea needs its ' + u('rainforests', '㋓') + ' too.',
     'サンゴ礁を失えば、多くの魚がすみかを失い、魚をとる人々は仕事を失う。エネルギーを使うのを減らし、海をきれいにしておくことがサンゴにとって大切だ。陸には森が必要で、海にも㋓熱帯雨林が必要なのだ。'),
]
N5 = [('coral reef', 'サンゴ礁'), ('cover', 'おおう'), ('a quarter', '4分の1'), ('rainforest', '熱帯雨林'), ('tourist', '観光客'), ('coral bleaching', 'サンゴの白化')]

D5 = mod(K, 5,
    SUB='本番 大問5（説明文：指示語・年代の正しくないもの・空所の比較級・下線部の内容（あ・い）・下線部が表すもの・内容一致・タイトル）と同じ型',
    BSUB='大問5 全7問。時間のめやす 13分',
    A=[
        ('問1', 'them・they が指すもの（直前の複数の名詞）', [
            ('There are many old temples in Kyoto. Many of <u>them</u> are very famous.<br>them は？' + c4('京都', '古い寺', '人々', '有名な場所', cols=2), 3),
            ('My uncle has three dogs. He walks <u>them</u> every morning.<br>them は？' + c4('おじ', '3びきの犬', '毎朝', '公園', cols=2), 3)],
         [('②', '<p>them は複数のもの → many old temples。Kyoto は1つ。</p>'), ('②', '<p>散歩させる（walk）のは three dogs。</p>')],
         'them・they は複数の名詞。直前から順にさかのぼって当てはめる'),
        ('問2', '年代ごとのできごと（正しくないものをさがす）', [
            ('<i>In the 2000s, people built a new station. In the 2010s, many shops opened.</i><br>正しくないものは？' + c4('2000年代に駅ができた', '2010年代に店が多く開いた', '2000年代に店が多く開いた', cols=1), 3),
            ('<i>In 1990, she moved to Tokyo. In 1995, she started a company.</i><br>正しくないものは？' + c4('1990年に東京へ引っこした', '1995年に会社を始めた', '1990年に会社を始めた', cols=1), 3)],
         [('③', '<p>店が開いたのは2010年代。年代と中身の組み合わせがずれている。</p>'), ('③', '<p>会社を始めたのは1995年。</p>')],
         '年代（In the 1980s など）に線を引き、その文の中身だけとくらべる'),
        ('問3', '空所の比較級（became more ／ fewer など）', [
            ('As more people used cars, the air became (　　).' + c4('cleaner', 'dirtier', 'colder', 'quieter', cols=2), 3),
            ('As the town grew, the number of trees became (　　).' + c4('larger', 'smaller', 'taller', 'greener', cols=2), 3)],
         [('② dirtier', '<p>車がふえる → 空気はよごれる → dirtier。</p>'), ('② smaller', '<p>町が大きくなる → 木の数は減る → the number became smaller。</p>')],
         'As ～（～するにつれて）の前半から、プラスかマイナスかを考える。the number は small・large で表す'),
        ('問4', 'this way ＝ 直前に書いた「やり方」', [
            ('I write new words on cards and read them on the train. I learn words <u>this way</u>.<br>this way は？' + c4('カードに書いて電車で読む', '先生に聞く', '辞書を買う', '歌で覚える', cols=2), 3),
            ('Bees carry pollen, and flowers give them food. They help each other <u>this way</u>.<br>this way の「あたえるもの」は？' + c4('ハチ → 花：花粉を運ぶ／花 → ハチ：食べ物', 'ハチ → 花：水／花 → ハチ：すみか', cols=1), 3)],
         [('①', '<p>this way は直前の文の「カードに書いて電車で読む」やり方。</p>'), ('①', '<p>ハチは花粉を運び、花はハチに食べ物をあたえる。</p>')],
         '「だれが・だれに・何を」をメモして、日本語の空所に当てはめる'),
        ('問5', 'タイトルは「全体」を表すもの', [
            ('本文：ゴミの量・リサイクルの方法・ゴミを減らす工夫 について書いてある。タイトルは？' + c4('How to Cook', 'Our Garbage Problem', 'My Favorite Shop', 'A Trip to the Sea', cols=2), 3),
            ('本文：パンダの食べ物・すむ場所・数が減っている理由 について書いてある。タイトルは？' + c4('Bamboo', 'Life of Pandas', 'China', 'Zoo Tickets', cols=2), 3)],
         [('②', '<p>3つの内容すべてに関係するのは「ゴミの問題」。</p>'), ('②', '<p>食べ物・すむ場所・数＝パンダの生活。Bamboo は一部だけ。</p>')],
         '1つの段落だけの話題（一部）はタイトルにならない。最初と最後の段落にくり返し出てくる言葉に注目'),
    ],
    BPRE=['<p>次の英文を読み、後の問いに答えなさい。</p>' + psg('\n\n'.join(e for e, j in P5), N5)],
    BPRE_ANS=[ptr(P5, N5)],
    B=[
        ('下線部㋐が示しているものを選びなさい。' + c4('サンゴ礁', '海', '海の動物', '科学者'), 3, '指示語 them', '③',
         [('直前の複数の名詞', '<p>about a quarter of all <b>sea animals</b> live around them. Many of <b>them</b> have not been found … → まだ見つかっていないのは<b class="r">海の動物</b>。</p>')], ['① サンゴ礁は live around them の them（まわりで暮らす場所）']),
        ('1980年代から1990年代についての記述として<b>正しくないもの</b>を1つ選びなさい。' + c4('1980年代、海の近くにホテルや道路が建てられた。', '1980年代、人々はサンゴを育てて観光客に見せた。', '1990年代、海が温かくなった。', '1990年代、健康なサンゴ礁が減った。', cols=1), 3, '年代の正しくないもの', '②',
         [('1980年代の段落', '<p>built hotels and roads（①○）、some people <b>broke</b> coral to sell it（サンゴを<b>折って売った</b>）。「育てた」は書いていない → <b class="r">②</b>。</p>')], ['broke（折った）と「育てた」は反対']),
        ('本文中の空欄（　㋑　）に入る最も適当なものを選びなさい。' + c4('bigger', 'larger', 'smaller', 'taller'), 3, '空所の比較級', '③',
         [('前の文', '<p>温かすぎるとサンゴは白くなり、長く白いと死ぬ → 健康なサンゴ礁の数は減る → the number became <b class="r">smaller</b>。</p>')], ['bigger・larger は「ふえた」で反対']),
        ('次の日本語は下線部㋒の具体的な内容を表している。（　あ　）・（　い　）に入るものの組み合わせとして最も適当なものを選びなさい。<br>「サンゴの中の小さな植物が、太陽の光を使って作った（　あ　）をサンゴにあたえ、サンゴは植物に（　い　）をあたえるやり方」' + c4('あ 栄養／い 安全なすみか', 'あ 酸素／い 栄養', 'あ 色／い 光', 'あ すみか／い 栄養', cols=2), 4, '下線部の内容', '①',
         [('直前の2つの文', '<p>They use sunlight to make <b>food</b> and give it to the coral.（あ ＝ 栄養）<br>The coral gives the plants <b>a safe home</b>.（い ＝ 安全なすみか）</p>')], ['④ はあ・い が逆']),
        ('下線部㋓が表しているものとして最も適当なものを選びなさい。' + c4('forests', 'coral reefs', 'fish', 'hotels'), 3, '下線部が表すもの', '②',
         [('第1段落とつなぐ', '<p>people call <b>coral reefs</b> "the rainforests of the sea." → 海の熱帯雨林 ＝ <b class="r">サンゴ礁</b>。</p>')], ['① forests は「陸」のほう']),
        ('本文の内容と一致するものを選びなさい。' + c4('Coral reefs cover a large part of the ocean.', 'Coral turns white when the water is too cold.', 'Very small plants inside coral make food with sunlight.', 'All sea animals around coral reefs have been found.', cols=1), 3, '内容一致', '③',
         [('1つずつ本文と比べる', ox([('①', '海の大部分をおおう', '×', 'a very small part'), ('②', '水が冷たすぎると白くなる', '×', 'too warm'), ('③', '小さな植物が光で栄養を作る', '○', 'use sunlight to make food'), ('④', '動物はすべて見つかっている', '×', 'have not been found yet')]))], ['warm ⇔ cold、small ⇔ large の入れかえに注意']),
        ('本文のタイトルとして最も適当なものを選びなさい。' + c4('Hotels Near the Sea', 'Coral Bleaching', 'The Rainforests of the Sea', 'Tourists in the 1980s', cols=2), 3, 'タイトル', '③',
         [('全体の話題', '<p>第1段落でサンゴ礁を「海の熱帯雨林」と呼び、最後の段落も the sea needs its rainforests でしめている → <b class="r">The Rainforests of the Sea</b>。</p>')], ['② Coral Bleaching は第3・4段落だけの話題']),
    ])
