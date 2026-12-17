# -*- coding: utf-8 -*-
"""農三 2026年度 第1回 英語 類題プリント（大問3 適語選択／大問4 長文・塩と湖の話／大問5 長文・犬のしつけ）"""
from nk import *   # noqa
K = '261'
Q3 = '次の文の（　　）に入る最も適当なものを選び、その番号を書きなさい。'

# ============================ 大問3 ============================
D3 = mod(K, 3,
    SUB='本番 大問3（適語選択 5問：曜日の順番・visit・many＋複数形・for／since・take off）と同じ型',
    BSUB='大問3 全5問。時間のめやす 5分',
    A=[
        ('問1', '曜日・月の順番（between A and B）', [
            ('(　　) comes after Sunday and before Tuesday.' + c4('Monday', 'Saturday', 'Thursday', 'Wednesday'), 3),
            ('(　　) is between July and September.' + c4('June', 'August', 'October', 'March'), 3)],
         [('① Monday', '<p>after Sunday（日曜の後）＋ before Tuesday（火曜の前）→ 月曜日。</p>'),
          ('② August', '<p>7月と9月の間 → 8月 August。</p>')],
         '曜日・月を英語で順番に言えるようにしておく（Sunday → Monday → Tuesday → Wednesday → Thursday → Friday → Saturday）'),
        ('問2', '「～を訪れる」は visit ＋ 場所（to はいらない）', [
            ('I (　　) my grandmother last weekend.' + c4('went', 'visited', 'arrived', 'came'), 3),
            ('They (　　) to Okinawa last summer.' + c4('visited', 'went', 'arrived', 'reached'), 3)],
         [('② visited', '<p>後ろに to がなく、すぐ「人・場所」→ visit。went to／arrived at なら前置詞が必要。</p>'),
          ('② went', '<p>後ろに to Okinawa → go to ～。visit to は×。</p>')],
         '空所の後ろに前置詞（to・at）があるかを見る。なし → visit、to → go／come、at・in → arrive'),
        ('問3', 'many ＋ 数えられる名詞の複数形', [
            ('There are (　　) in the park.' + c4('much tree', 'many trees', 'a tree', 'many tree'), 3),
            ('I don\'t have (　　) money now.' + c4('many', 'much', 'a few', 'few'), 3)],
         [('② many trees', '<p>tree は数えられる → many ＋ 複数形 trees。are もヒント。</p>'),
          ('② much', '<p>money は数えられない → much。many・few・a few は数えられる名詞に使う。</p>')],
         'child の複数形は children（s をつけない）。数えられる → many・few、数えられない → much・little'),
        ('問4', '現在完了〈継続〉の for と since', [
            ('I have lived in Fukaya (　　) ten years.' + c4('since', 'for', 'from', 'in'), 3),
            ('She has been busy (　　) last Monday.' + c4('for', 'since', 'during', 'at'), 3)],
         [('② for', '<p>ten years は「期間（どのくらい）」→ for。</p>'),
          ('② since', '<p>last Monday は「始まった時（いつから）」→ since。</p>')],
         'for ＋ 期間（a week・three days）、since ＋ 始まり（2020・last year・yesterday）'),
        ('問5', '動詞＋副詞の熟語（take off など）', [
            ('Please (　　) on your coat. It\'s cold outside.' + c4('put', 'take', 'turn', 'get'), 3),
            ('Can you turn (　　) the light? I want to sleep.' + c4('on', 'off', 'up', 'in'), 3)],
         [('① put', '<p>put on ～「～を着る」。take off ～「～をぬぐ」と反対。</p>'),
          ('② off', '<p>寝たい → 明かりを消す turn off。turn on は「つける」。</p>')],
         'take off ＝ ぬぐ、put on ＝ 着る、turn on／off ＝ つける／消す。on と off はいつも反対'),
    ],
    B=[
        (Q3 + '<br>(　　) is the month between April and June.' + c4('March', 'May', 'July', 'August'), 3, '月の順番', '②',
         [('April と June の間', '<p>4月（April）→ <b class="r">5月（May）</b>→ 6月（June）。</p>')], ['March は3月、July は7月']),
        (Q3 + '<br>Many people (　　) this temple every year.' + c4('go', 'come', 'visit', 'arrive'), 3, 'visit ＋ 場所', '③',
         [('後ろに前置詞がない', '<p>this temple の前に to も at もない → 「～を訪れる」<b class="r">visit</b>。go・come・arrive は to・at が必要。</p>')], ['go this temple は×（go to this temple なら○）']),
        (Q3 + '<br>I saw (　　) in the zoo.' + c4('much animal', 'a animals', 'many animals', 'little animals'), 3, 'many ＋ 複数形', '③',
         [('animal は数えられる名詞', '<p>数えられる → <b class="r">many ＋ 複数形 animals</b>。much・little は数えられない名詞用。a は1つ（単数）にしか使わない。</p>')], ['a animals は「1つ」と「複数」がまざっていて×']),
        (Q3 + '<br>We have known each other (　　) we were children.' + c4('for', 'from', 'during', 'since'), 3, '現在完了の since', '④',
         [('後ろは「始まった時」', '<p>we were children（子どものころ）＝ 始まり → <b class="r">since</b>（～から、～以来）。後ろに文（主語＋動詞）が来るのも since。</p>')], ['from は現在完了の「～から」には使わない']),
        (Q3 + '<br>Please take (　　) your hat in the classroom.' + c4('off', 'on', 'up', 'out'), 3, 'take off', '①',
         [('教室では帽子を「ぬぐ」', '<p><b class="r">take off</b> ～「～をぬぐ」。put on ～ は「着る・かぶる」。</p>')], ['take on は「引き受ける」で別の意味']),
    ])

# ============================ 大問4 ============================
P4 = [
    ('One day, a boy named Tom came to his grandfather and said that he was not good at anything. ' + u('He (1 what　2 felt　3 to　4 sad　5 and　6 didn\'t　7 know) do.', '㋐') + ' His grandfather listened to him and smiled. He took Tom to the kitchen and gave him a small cup of hot water. "Put this black tea bag in it and wait," he said. After a few minutes, Tom tasted it. "It\'s too strong," he said. The tea was so bitter that he felt it on his (　㋑　).',
     'ある日、トムという少年が祖父のところへ来て、自分は何も得意なことがないと言った。㋐彼は悲しくなり、どうすればよいのかわからなかった。祖父は話を聞いてほほえんだ。祖父はトムを台所へ連れて行き、小さなカップのお湯をわたした。「この紅茶のティーバッグを入れて待ってごらん」と祖父は言った。数分後、トムはそれを飲んでみた。「こすぎるよ」と彼は言った。紅茶はとても苦かったので、彼は（㋑舌）にそれを感じた。'),
    ('Then his grandfather put the same kind of tea bag into a big pot of hot water. "Now (　㋒　)," he said. Tom did so. The tea was light and gentle. ' + u('It', '㋓') + ' tasted good, and Tom drank all of it.',
     'それから祖父は同じ種類のティーバッグを大きなポットのお湯に入れた。「では（㋒このポットのお茶を飲んでごらん）」と祖父は言った。トムはそうした。紅茶はうすくて、やさしい味だった。㋓それはおいしく、トムは全部飲んだ。'),
    ('His grandfather said, "The tea bag is the same. Only the water is different. Your problems are like the tea bag. If you have a small heart, they taste strong. But if you have a big heart, they don\'t taste so bad. The way ' + u('to make', '㋔') + ' your heart bigger is to try many new things and meet many people."',
     '祖父は言った。「ティーバッグは同じだ。ちがうのは水だけだ。おまえの悩みはティーバッグのようなものだ。心が小さいと、悩みはこく感じる。でも心が大きければ、そんなに悪い味はしない。心を㋔大きくする方法は、新しいことをたくさんやってみて、たくさんの人に会うことだ。」'),
    ('Tom thought about his grandfather\'s words. His problems were still there, but he felt better. ' + u('If his heart was small like the cup, the problems would feel (　A　). If his heart was big like the pot, they would feel (　B　).', '㋕'),
     'トムは祖父の言葉について考えた。悩みはまだあったが、気分はよくなった。㋕もし心がカップのように小さければ、悩みは（A強く）感じるだろう。もし心がポットのように大きければ、（Bより弱く）感じるだろう。'),
]
N4 = [('black tea', '紅茶'), ('bitter', '苦い'), ('pot', 'ポット'), ('light', '（味が）うすい'), ('gentle', 'やさしい')]

D4 = mod(K, 4,
    SUB='本番 大問4（物語文：並べかえ3番目・5番目／空所の語／it が指すもの／不定詞の用法／内容一致）と同じ型',
    BSUB='大問4 全7問。時間のめやす 12分',
    A=[
        ('問1', '並べかえ（〈so ～ that …〉〈and でつなぐ〉）', [
            ('日本語に合うように並べかえ、3番目と5番目を答えなさい。<br>「その本はとてもおもしろかったので、私は一晩で読んだ」<br>The book (1 so　2 that　3 interesting　4 was　5 I) read it in one night.', 4),
            ('日本語に合うように並べかえ、3番目と5番目を答えなさい。<br>「私は疲れていて、何も食べたくなかった」<br>I (1 tired　2 and　3 was　4 want　5 didn\'t) to eat anything.', 4)],
         [('3番目 3 interesting／5番目 5 I', '<p>The book <b>was so interesting that I</b> read …〈so ＋ 形容詞 ＋ that ＋ 主語 ＋ 動詞〉「とても～なので…」。</p>'),
          ('3番目 2 and／5番目 4 want', '<p>I <b>was tired and didn\'t want</b> to eat …。was tired と didn\'t want を and でつなぐ。</p>')],
         '先に日本語を英語の順（主語 → 動詞 → …）に直してから並べる。番号は最後に数える'),
        ('問2', '空所に入る語は「前後の場面」で決める', [
            ('I ate too much ice cream. Now I have a pain in my (　　).' + c4('stomach', 'eyes', 'ears', 'hair'), 3),
            ('The music was too loud. I had to cover my (　　).' + c4('mouth', 'ears', 'feet', 'hands'), 3)],
         [('① stomach', '<p>アイスを食べすぎた → おなか（stomach）が痛い。</p>'),
          ('② ears', '<p>音楽がうるさい → 耳（ears）をふさぐ。</p>')],
         '空所の前後にある「原因」をさがし、体のどこに関係するかを考える'),
        ('問3', 'it が指すもの（直前の名詞をさがす）', [
            ('My father gave me a watch. It was very expensive. → It は？' + c4('my father', 'a watch', 'me', 'very expensive'), 3),
            ('We went to the new library. It had many English books. → It は？' + c4('we', 'the new library', 'English books', 'many'), 3)],
         [('② a watch', '<p>「高かった」のは時計。it は単数の「もの」を指す。人（father）は he。</p>'),
          ('② the new library', '<p>「英語の本がたくさんあった」のは図書館。books は複数なので they。</p>')],
         'it を指す候補（直前の単数の名詞）を入れて、意味が通るか確かめる'),
        ('問4', '不定詞の3つの用法', [
            ('My plan is <u>to visit</u> Kyoto. と同じ用法は？' + c4('I went to the shop <u>to buy</u> milk.', 'I want something <u>to drink</u>.', 'My hobby is <u>to take</u> pictures.', 'I was glad <u>to see</u> you.', cols=1), 3),
            ('I have a lot of homework <u>to do</u>. と同じ用法は？' + c4('He got up early <u>to study</u>.', 'Give me a chair <u>to sit</u> on.', 'I like <u>to sing</u>.', 'She was sad <u>to hear</u> that.', cols=1), 3)],
         [('③', '<p>is to visit ＝「訪れること」（名詞的用法：～すること）。③ is to take「撮ること」。①目的 ②形容詞的 ④感情の原因。</p>'),
          ('②', '<p>homework to do ＝「するべき宿題」（形容詞的用法：名詞を後ろから説明）。② a chair to sit on「すわるためのいす」。</p>')],
         '名詞的＝「～すること」、形容詞的＝「～するための・～するべき（名詞のあと）」、副詞的＝「～するために／～して（感情）」'),
        ('問5', '比べる文の空所（大きい⇔小さい、強い⇔弱い）', [
            ('If you use a big bag, it is (　A　) to carry many things. If you use a small bag, it is (　B　).' + c4('A easy／B hard', 'A hard／B easy', 'A easy／B easy', 'A hard／B hard', cols=2), 3),
            ('If you run every day, you will get (　A　). If you don\'t, you will be (　B　).' + c4('A weaker／B stronger', 'A stronger／B weaker', 'A tired／B tired', 'A slower／B faster', cols=2), 3)],
         [('①', '<p>大きいかばん → たくさん運ぶのが<b>楽</b>、小さい → <b>大変</b>。A と B は反対になる。</p>'),
          ('②', '<p>毎日走る → <b>強くなる</b>、走らない → <b>弱いまま</b>。</p>')],
         'If ～. If ～. と2つの文がならぶとき、A と B は反対の言葉になることが多い'),
    ],
    BPRE=['<p>次の英文を読み、後の問いに答えなさい。</p>' + psg('\n\n'.join(e for e, j in P4), N4)],
    BPRE_ANS=[ptr(P4, N4)],
    B=[
        ('下線部㋐の（　　）内の語を次の日本語に合うように並べかえるとき、（　　）内で3番目と5番目にくるものの組み合わせとして最も適当なものを選びなさい。<br>「彼は悲しくなり、どうすればよいのかわからなかった。」' + c4('4－6', '5－7', '6－1', '2－5'), 4, '並べかえ（and でつなぐ・what to ～）', '②',
         [('日本語を英語の順に', '<p>「彼は／悲しく感じ／そして／わからなかった／何をすべきか」<br>He <b>felt</b>(2) <b>sad</b>(4) <b>and</b>(5) <b>didn\'t</b>(6) <b>know</b>(7) <b>what</b>(1) <b>to</b>(3) do.</p>'),
          ('3番目と5番目を数える', '<p>1番目 felt、2番目 sad、<b class="r">3番目 and（5）</b>、4番目 didn\'t、<b class="r">5番目 know（7）</b> → 5－7。</p>')],
         ['what to do ＝「何をすべきか」。to を what の前に置かない', '番号（1〜7）と順番（3番目・5番目）をまぜない']),
        ('本文中の空所（　㋑　）に入る最も適当なものを選びなさい。' + c4('ears', 'eyes', 'tongue', 'hair'), 3, '空所の語（体の部分）', '③',
         [('前の文を見る', '<p>The tea was so bitter（とても苦い）→ 味を感じるのは<b class="r">舌 tongue</b>。</p>')], ['bitter（苦い）は味。目・耳では感じない']),
        ('本文中の空所（　㋒　）に入る最も適当なものを選びなさい。' + c4('wash the cup', 'drink the tea from the pot', 'put more tea bags in it', 'go to bed', cols=2), 3, '空所の文（次の文とつなぐ）', '②',
         [('次の文を見る', '<p>Tom did so. The tea was light and gentle.（トムはそうした。紅茶はうすくてやさしい味だった）→ 味がわかる ＝ 飲んだ。→ <b class="r">drink the tea from the pot</b>。</p>')], ['③ ティーバッグを増やすと、こくなってしまう']),
        ('下線部㋓の It が表している内容を選びなさい。' + c4('The small cup', 'The tea in the big pot', 'The kitchen', 'Tom\'s problem', cols=2), 3, 'it が指すもの', '②',
         [('直前の文', '<p>The tea was light and gentle. <b>It</b> tasted good, and Tom drank all of it. → おいしくて全部飲んだのは<b class="r">大きなポットの紅茶</b>。</p>')], ['① 小さなカップの紅茶は「こすぎた」ほう']),
        ('下線部㋔ to make と同じ用法の不定詞を含む文を選びなさい。' + c4('I went to the library <u>to study</u>.', 'I was happy <u>to win</u> the game.', 'I need a pen <u>to write</u> with.', 'It is important <u>to read</u> books.', cols=1), 3, '不定詞の用法', '③',
         [('㋔の用法', '<p>The way <b>to make</b> your heart bigger ＝「心を大きくする（ための）方法」→ 名詞 way を後ろから説明する<b>形容詞的用法</b>。</p>'),
          ('同じ形', '<p>③ a pen <b>to write</b> with「書くためのペン」も名詞 pen を説明 → 形容詞的。①目的（副詞的）②感情の原因（副詞的）④「読むこと」（名詞的）。</p>')], ['The way to ～（～する方法）は形容詞的用法']),
        ('下線部㋕の空欄（　A　）・（　B　）に入る語（句）の組み合わせとして最も適当なものを選びなさい。' + c4('A weaker／B stronger', 'A strong／B weaker', 'A strong／B stronger', 'A weak／B weak', cols=2), 3, '比べる文の空所', '②',
         [('3段落のおじいさんの言葉', '<p>If you have a small heart, they taste <b>strong</b>. But if you have a big heart, they don\'t taste so bad.</p>'),
          ('A と B', '<p>小さいカップ（小さい心）→ A <b class="r">strong</b>、大きいポット（大きい心）→ B <b class="r">weaker</b>（そんなに悪くない）。</p>')], ['A と B は反対になる。同じ方向の③は×']),
        ('本文の内容と一致するものを1つ選びなさい。' + c4('Tom\'s grandfather said that the tea bag in the pot was different.', 'Tom drank all of the tea in the small cup.', 'Tom\'s grandfather said that trying new things makes your heart bigger.', 'Tom\'s problems disappeared after he drank the tea.', cols=1), 3, '内容一致', '③',
         [('1つずつ本文と比べる', ox([('①', 'ポットのティーバッグはちがうと言った', '×', 'The tea bag is the same.（同じ）'), ('②', '小さいカップの紅茶を全部飲んだ', '×', '全部飲んだのは大きいポットのほう'), ('③', '新しいことをやると心が大きくなると言った', '○', 'The way to make your heart bigger is to try many new things'), ('④', '悩みが消えた', '×', 'His problems were still there.（まだあった）')]))], ['④ felt better（気分がよくなった）を「悩みが消えた」と読みかえない']),
    ])

# ============================ 大問5 ============================
P5 = [
    ('Cats are popular pets in Japan, but some cats feel stressed when they live inside a house. They may *scratch the walls, sleep too much, or stop playing. Sometimes, they run away when people come close.',
     'ネコは日本で人気のペットだが、家の中で暮らしているとストレスを感じるネコもいる。ネコは壁をひっかいたり、寝すぎたり、遊ばなくなったりすることがある。ときには、人が近づくと逃げてしまう。'),
    ('But ' + u('these problems', '㋐') + ' can be stopped. Cats like to have their own space. ' + u('(1 are　2 cats　3 happy　4 have　5 they　6 when) a quiet place to rest.', '㋑') + ' So, owners should make a small, quiet corner for their cats.',
     'しかし㋐これらの問題は止めることができる。ネコは自分だけの場所を持つのが好きだ。㋑ネコは休むための静かな場所があるとき、幸せである。だから、飼い主はネコのために小さくて静かなすみを作るべきだ。'),
    ('Cats also need to play. When cats cannot play, they cannot use their energy, and they feel bored. So it is important for owners to (　㋒　) with their cats every day. Ten minutes a day is enough.',
     'ネコは遊ぶことも必要だ。遊べないと、ネコはエネルギーを使えず、退屈する。だから、飼い主が毎日ネコと（㋒遊ぶ）ことが大切だ。1日10分で十分だ。'),
    ('Another important thing is food. You should decide (　㋓　) you give food to your cat, for example, at seven in the morning and at six in the evening. Then your cat knows ' + u('it', '㋔') + ' and does not ask for food all day. Your cat is not the boss of the food (　㋕　) a member of your family who follows the rules.',
     'もう一つ大切なのはえさだ。ネコにえさをあげる（㋓時間）を決めるべきだ。たとえば朝7時と夜6時に。そうすればネコは㋔それ（えさの時間）がわかり、一日中えさをねだらない。ネコはえさのボスではなく（㋕しかし）、ルールに従う家族の一員なのだ。'),
    ('Living with a cat is not always easy. However, if you understand what your cat needs, both you and your cat can live happily together.',
     'ネコと暮らすのはいつも簡単なわけではない。しかし、ネコが何を必要としているかを理解すれば、あなたもネコも幸せにいっしょに暮らせる。'),
]
N5 = [('scratch', 'ひっかく'), ('space', '場所'), ('energy', 'エネルギー'), ('bored', '退屈した'), ('boss', 'ボス')]

D5 = mod(K, 5,
    SUB='本番 大問5（説明文：下線部の内容・並べかえ・空所の動詞・疑問詞・指示語・接続詞・内容一致）と同じ型',
    BSUB='大問5 全7問。時間のめやす 12分',
    A=[
        ('問1', 'these ＋ 名詞 は「前の文のまとめ」', [
            ('My brother gets up late, forgets his homework, and loses his pens. <u>These problems</u> make my mother angry.<br>These problems に<b>ふくまれないもの</b>は？' + c4('おそく起きる', '宿題を忘れる', 'ペンをなくす', '弟とけんかする', cols=2), 3),
            ('Some students talk in class, sleep, or use phones. <u>These things</u> are not good.<br>These things に<b>ふくまれないもの</b>は？' + c4('授業中に話す', '寝る', '電話を使う', '遅刻する', cols=2), 3)],
         [('④', '<p>these は前の文に出た3つ（late・forgets・loses）をまとめている。けんかは書いていない。</p>'),
          ('④', '<p>前の文は talk・sleep・use phones の3つ。遅刻（be late）は書いていない。</p>')],
         '「適当でないもの」は、前の文に書いていないものをさがす（本文にある3つに線を引く）'),
        ('問2', '並べかえ（文頭の語は小文字になっている）', [
            ('「私は音楽を聞くとき幸せだ」<br>(1 am　2 happy　3 I　4 I　5 listen　6 when) to music.　3番目と5番目は？', 4),
            ('「ネコは夜によく遊ぶ動物だ」<br>(1 are　2 animals　3 cats　4 play　5 that) a lot at night.　3番目と5番目は？', 4)],
         [('3番目 2 happy／5番目 4 I', '<p><b>I am happy when I listen</b> to music. 〈主語 ＋ be ＋ 形容詞 ＋ when ＋ 主語 ＋ 動詞〉。</p>'),
          ('3番目 2 animals／5番目 4 play', '<p><b>Cats are animals that play</b> a lot at night. that ＝ 関係代名詞（animals を後ろから説明）。</p>')],
         '文頭が小文字でも、主語（I・cats など）から始める'),
        ('問3', 'decide ＋ 疑問詞 ＋ 主語 ＋ 動詞（間接疑問）', [
            ('Let\'s decide (　　) we will meet. — At the station.' + c4('what', 'where', 'who', 'why'), 3),
            ('I don\'t know (　　) the movie starts. — At three.' + c4('when', 'where', 'what', 'how many'), 3)],
         [('② where', '<p>答えが「駅で」（場所）→ where。</p>'),
          ('① when', '<p>答えが「3時に」（時）→ when。</p>')],
         '空所のあとに「例（for example ～）」や答えがあれば、それが 時・場所・理由 のどれかを見る'),
        ('問4', 'not A but B「A ではなく B」', [
            ('This is not my bag (　　) my sister\'s.' + c4('and', 'but', 'so', 'or'), 3),
            ('He is not a teacher (　　) a doctor.' + c4('or', 'so', 'but', 'because'), 3)],
         [('② but', '<p>not my bag <b>but</b> my sister\'s「私のではなく姉のもの」。</p>'),
          ('③ but', '<p>not a teacher <b>but</b> a doctor「先生ではなく医者」。</p>')],
         '前に not があり、あとに「正しいもの」が来たら but'),
        ('問5', '内容一致は「言いかえ」を見ぬく', [
            ('本文：<i>Ten minutes a day is enough.</i> と同じ意味は？' + c4('You need more than one hour a day.', 'Ten minutes every day is OK.', cols=1), 3),
            ('本文：<i>Living with a dog is not always easy.</i> と同じ意味は？' + c4('It is always easy.', 'It is sometimes hard.', cols=1), 3)],
         [('②', '<p>enough（十分）＝ OK。1時間以上は言っていない。</p>'),
          ('②', '<p>not always ＝「いつも～とはかぎらない」→ ときどき大変。</p>')],
         'always・never・all・only など「言いすぎ」の語がある選択肢に注意'),
    ],
    BPRE=['<p>次の英文を読み、後の問いに答えなさい。</p>' + psg('\n\n'.join(e for e, j in P5), N5)],
    BPRE_ANS=[ptr(P5, N5)],
    B=[
        ('下線部㋐の内容として<b>適当でないもの</b>を次から選びなさい。' + c4('ネコが壁をひっかくこと', 'ネコが寝すぎること', 'ネコが食べ物を食べすぎること', '人が近づくとネコが逃げること', cols=2), 3, '下線部の内容（適当でないもの）', '③',
         [('these problems は第1段落のまとめ', '<p>scratch the walls（①）、sleep too much（②）、stop playing、run away when people come close（④）。</p>'),
          ('書いていないもの', '<p>「食べすぎる」はどこにもない → <b class="r">③</b>。</p>')], ['sleep too much（寝すぎ）と「食べすぎ」をまちがえない']),
        ('下線部㋑の（　　）内の語を次の日本語に合うように並べかえるとき、（　　）内で3番目と5番目に来るものの組み合わせを選びなさい。ただし、文頭にくるべき語も小文字になっています。<br>「ネコは休むための静かな場所があるとき幸せである」' + c4('1－6', '3－5', '3－6', '6－4'), 4, '並べかえ（when ＋ 主語 ＋ 動詞）', '②',
         [('英語の順に', '<p><b>Cats</b>(2) <b>are</b>(1) <b>happy</b>(3) <b>when</b>(6) <b>they</b>(5) <b>have</b>(4) a quiet place to rest.</p>'),
          ('3番目と5番目', '<p>3番目 <b class="r">happy（3）</b>、5番目 <b class="r">they（5）</b> → 3－5。</p>')], ['when のあとは〈主語 ＋ 動詞〉の順（they have）']),
        ('本文中の（　㋒　）に入る最も適当なものを選びなさい。' + c4('fight', 'play', 'sleep', 'eat'), 3, '空所の動詞', '②',
         [('前の文を見る', '<p>Cats also need to <b>play</b>. When cats cannot play, … feel bored.（遊べないと退屈する）→ 飼い主が毎日ネコと<b class="r">遊ぶ</b>ことが大切。</p>')], ['① fight（けんかする）は反対の内容']),
        ('本文中の（　㋓　）に入る最も適当なものを選びなさい。' + c4('what', 'where', 'when', 'why'), 3, '疑問詞（間接疑問）', '③',
         [('後ろの例を見る', '<p>for example, <b>at seven in the morning and at six in the evening</b>（朝7時と夜6時）→ 時刻 ＝ <b class="r">when</b>。</p>')], ['what だと「何をあげるか」になり、例（時刻）と合わない']),
        ('下線部㋔が指す内容として最も適当なものを選びなさい。' + c4('your family', 'the time for food', 'your cat', 'the wall'), 3, '指示語 it', '②',
         [('直前の文', '<p>You should decide when you give food … at seven … and at six … → Then your cat knows <b>it</b>（ネコはそれがわかる）→ えさの<b class="r">時間</b>。</p>'),
          ('あとの文もヒント', '<p>does not ask for food all day（一日中えさをねだらない）→ 時間を知っているから。</p>')], ['③ your cat は knows の主語なので it ではない']),
        ('本文中の（　㋕　）に入る最も適当なものを選びなさい。' + c4('and', 'or', 'but', 'so'), 3, 'not A but B', '③',
         [('前に not がある', '<p>Your cat is <b>not</b> the boss of the food <b class="r">but</b> a member of your family …「えさのボスではなく、家族の一員」。</p>')], ['and にすると「ボスで、しかも家族」になり not と合わない']),
        ('本文の内容と一致する最も適当なものを選びなさい。' + c4('Playing with your cat for ten minutes a day is enough.', 'Cats never feel stressed inside a house.', 'Cats should eat food whenever they want.', 'Living with a cat is always easy.', cols=1), 3, '内容一致', '①',
         [('1つずつ本文と比べる', ox([('①', '1日10分遊べば十分', '○', 'Ten minutes a day is enough.'), ('②', '家の中では決してストレスを感じない', '×', 'some cats feel stressed（感じるネコもいる）'), ('③', 'ほしいときにいつでも食べるべき', '×', '時間を決めるべき'), ('④', 'ネコとの生活はいつも簡単', '×', 'not always easy')]))], ['never・always が入った選択肢は本文と逆のことが多い']),
    ])
