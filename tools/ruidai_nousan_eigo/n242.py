# -*- coding: utf-8 -*-
"""農三 2024年度 第2回 英語 類題プリント（大問3 適語選択／大問4 物語・木かげを売った男／大問5 説明文・大雨のときの情報サイト）"""
from nk import *   # noqa
K = '242'
Q3 = '次の文の（　　）に入る最も適当なものを選び、その番号を書きなさい。'

# ============================ 大問3 ============================
D3 = mod(K, 3,
    SUB='本番 大問3（適語選択 5問：ago と過去形・名詞 ＋ 主語 ＋ 動詞・家族の言葉・受け身の疑問文・as ～ as you can）と同じ型',
    BSUB='大問3 全5問。時間のめやす 5分',
    A=[
        ('問1', '～ ago・last ～ は過去形（現在完了は使わない）', [
            ('I (　　) this bike two years ago.' + c4('have bought', 'buy', 'bought', 'buys', cols=2), 3),
            ('She (　　) in Kobe last year.' + c4('lives', 'has lived', 'lived', 'live', cols=2), 3)],
         [('③ bought', '<p>two years ago（2年前）→ 過去形。have bought は ago といっしょに使えない。</p>'), ('③ lived', '<p>last year → 過去形 lived。</p>')],
         'ago・yesterday・last ～・in 2020 は過去形。現在完了とはいっしょに使わない'),
        ('問2', '名詞 ＋ 主語 ＋ 動詞（「～が…する名詞」）', [
            ('The book (　　) is very interesting.' + c4('I am reading', 'am reading', 'that reading', 'I am read', cols=2), 3),
            ('This is the picture (　　).' + c4('took my father', 'my father took', 'my father taken', 'taking my father', cols=2), 3)],
         [('① I am reading', '<p>The book ＋ I am reading「私が読んでいる本」。that を入れるなら that I am reading。</p>'), ('② my father took', '<p>the picture ＋ my father took「父がとった写真」。</p>')],
         '名詞のうしろに〈主語 ＋ 動詞〉を置くと「～が…する名詞」（that・which は省略できる）'),
        ('問3', '家族の言葉', [
            ('My father\'s sister is my (　　).' + c4('aunt', 'uncle', 'cousin', 'niece', cols=2), 3),
            ('My uncle\'s son is my (　　).' + c4('brother', 'nephew', 'cousin', 'aunt', cols=2), 3)],
         [('① aunt', '<p>父の姉妹 ＝ おば aunt。</p>'), ('③ cousin', '<p>おじの子ども ＝ いとこ cousin。</p>')],
         'grandmother\'s son（祖母の息子）＝ 父 か おじ（uncle）。家系図をかいて考える'),
        ('問4', '受け身の疑問文 〈疑問詞 ＋ be ＋ 主語 ＋ 過去分詞〉', [
            ('When was this temple (　　)?' + c4('build', 'built', 'building', 'to build', cols=2), 3),
            ('What language is (　　) in Brazil?' + c4('speak', 'spoke', 'spoken', 'speaking', cols=2), 3)],
         [('② built', '<p>寺は「建てられた」→ was ＋ built。</p>'), ('③ spoken', '<p>言葉は「話される」→ is ＋ spoken。</p>')],
         '主語が「される側」（かぎ・寺・言葉）なら be のあとは過去分詞'),
        ('問5', 'as ～ as you can（できるだけ～）', [
            ('Please come home as (　　) as you can.' + c4('soon', 'sooner', 'soonest', 'more soon', cols=2), 3),
            ('Speak as (　　) as possible.' + c4('clear', 'clearly', 'more clearly', 'most clearly', cols=2), 3)],
         [('① soon', '<p>as ～ as の間はもとの形 soon。</p>'), ('② clearly', '<p>speak を説明するので副詞 clearly。as ～ as の間はもとの形。</p>')],
         'as と as の間は比較級（-er・more）にしない'),
    ],
    B=[
        (Q3 + '<br>My brother (　　) to Hokkaido three days ago.' + c4('has gone', 'went', 'goes', 'go'), 3, 'ago と過去形', '②',
         [('three days ago', '<p>ago → 過去形 <b class="r">went</b>。has gone は ago といっしょに使えない。</p>')], ['現在完了と ago をいっしょにしない']),
        (Q3 + '<br>The cake (　　) was delicious.' + c4('was making', 'that made', 'my sister made', 'my sister was made', cols=2), 3, '名詞 ＋ 主語 ＋ 動詞', '③',
         [('ケーキを説明する', '<p>The cake ＋ <b class="r">my sister made</b>「姉が作ったケーキ」。本当の動詞は was。</p>')], ['② that made だと「ケーキが作った」になる']),
        (Q3 + '<br>Mary is my mother\'s sister. She is my (　　).' + c4('aunt', 'uncle', 'cousin', 'sister'), 3, '家族の言葉', '①',
         [('母の姉妹', '<p>母の姉妹（女性）＝ おば <b class="r">aunt</b>。</p>')], ['uncle は男性（おじ）']),
        (Q3 + '<br>Where was this picture (　　)?' + c4('take', 'taking', 'to take', 'taken', cols=2), 3, '受け身の疑問文', '④',
         [('写真は「とられる」', '<p>was ＋ 過去分詞 <b class="r">taken</b>「この写真はどこでとられたの？」</p>')], ['take-took-taken']),
        (Q3 + '<br>Please read this letter as (　　) as you can.' + c4('carefully', 'more carefully', 'most carefully', 'careful', cols=2), 3, 'as ～ as you can', '①',
         [('read を説明する副詞', '<p>as と as の間はもとの形。read（読む）を説明するので副詞 <b class="r">carefully</b>。</p>')], ['careful は形容詞（名詞を説明する）']),
    ])

# ============================ 大問4 ============================
P4 = [
    ('There was once a rich man named Mr. Gold who lived in a small village. In front of his house, there was a big tree. On hot summer days, people walking down the road stopped and rested in the cool shade of the tree. Mr. Gold didn\'t like this. "They enjoy my shade, and I (　㋐　) nothing," he said to himself.',
     'むかし、小さな村にゴールドさんというお金持ちが住んでいた。家の前には大きな木があった。暑い夏の日には、道を歩く人々が立ち止まって、木のすずしいかげで休んだ。ゴールドさんはこれが気に入らなかった。「みんなはわたしのかげを楽しんでいるのに、わたしは何も（㋐受け取ら）ない」と彼は心の中で言った。'),
    ('One summer afternoon, Mr. Gold saw someone under the tree. ' + u('(1 a　2 carrying　3 heavy bags　4 it　5 two　6 was　7 young farmer).', '㋑') + ' The farmer sat down, closed his eyes, and smiled. ' + u('Mr. Gold was very angry.', '㋒') + ' He ran out and shouted, "Pay me for my shade!" "But the shade is not yours," said the farmer in surprise.',
     'ある夏の午後、ゴールドさんは木の下にだれかがいるのを見た。㋑それは2つの重いふくろを運んでいる若い農夫だった。農夫はすわって目を閉じ、ほほえんだ。㋒ゴールドさんはとてもおこった。彼は走り出て、「わたしのかげの代金をはらえ！」とさけんだ。「でも、かげはあなたのものではありません」と農夫はおどろいて言った。'),
    ('They went to see the village leader. She listened to both of them and said, "I know (　㋓　) to solve this problem. Young man, buy the shade from Mr. Gold for one coin." The farmer gave Mr. Gold one coin. Mr. Gold smiled, because he thought the farmer was using the shade (　㋔　) paying before.',
     '二人は村の長に会いに行った。彼女は二人の話を聞いて言った。「この問題の（㋓解き方）がわかりました。若者よ、ゴールドさんからかげを1まいのコインで買いなさい。」農夫はゴールドさんにコインを1まいわたした。ゴールドさんはほほえんだ。農夫は今までお金を（㋔はらわずに）かげを使っていたと思っていたからだ。'),
    ('But in the evening, the sun moved, and the (　㋕　) of the tree moved into Mr. Gold\'s garden. The farmer walked into the garden and sat down. "This is my shade now," he said. Mr. Gold couldn\'t stop him. At last, Mr. Gold gave the coin back and said, "I was wrong. Nobody can own a shade." After that, he let everyone rest under the tree.',
     'しかし夕方、太陽が動き、木の（㋕かげ）がゴールドさんの庭の中へ動いた。農夫は庭に入ってすわった。「これは今はわたしのかげです」と彼は言った。ゴールドさんは彼を止められなかった。ついにゴールドさんはコインを返して言った。「わたしがまちがっていた。かげはだれのものにもできない。」それから、彼はみんなを木の下で休ませた。'),
]
N4 = [('shade', 'かげ（日かげ）'), ('farmer', '農夫'), ('village leader', '村の長'), ('own', '持つ・自分のものにする')]

D4 = mod(K, 4,
    SUB='本番 大問4（物語文：空所の動詞・並べかえ（～している名詞）・下線部の理由・疑問詞 ＋ to・前置詞・空所の名詞・内容一致）と同じ型',
    BSUB='大問4 全7問。時間のめやす 12分',
    A=[
        ('問1', '空所の動詞（give ⇔ get・receive）', [
            ('I worked hard all day, but I (　　) no money.' + c4('gave', 'got', 'lost', 'spent', cols=2), 3),
            ('He sent me a letter, and I (　　) it yesterday.' + c4('received', 'sent', 'wrote', 'gave', cols=2), 3)],
         [('② got', '<p>働いたのにお金を「もらわなかった」→ got no money。</p>'), ('① received', '<p>送ってくれた手紙を「受け取った」。</p>')],
         'だれが「もらう側」かを考える'),
        ('問2', '並べかえ（名詞 ＋ ～ing「～している名詞」）', [
            ('「それはおもしろい本を読んでいる女の子だった」<br>(1 a　2 book　3 girl　4 it　5 reading　6 was　7 an interesting).　3番目と5番目は？', 4),
            ('「ピアノをひいている男の子はケンだ」<br>(1 boy　2 playing　3 the　4 the piano　5 is) Ken.　3番目と5番目は？', 4)],
         [('3番目 1 a／5番目 5 reading', '<p>It(4) was(6) <b>a</b>(1) girl(3) <b>reading</b>(5) an interesting(7) book(2)。</p>'), ('3番目 2 playing／5番目 5 is', '<p>The(3) boy(1) <b>playing</b>(2) the piano(4) <b>is</b>(5) Ken。</p>')],
         '〈名詞 ＋ ～ing ＋ 語句〉で名詞を後ろから説明する'),
        ('問3', '〈疑問詞 ＋ to ～〉', [
            ('I don\'t know (　　) to use this machine. Please show me.' + c4('how', 'what', 'when', 'which', cols=2), 3),
            ('I can\'t decide (　　) to buy. Both are nice.' + c4('how', 'where', 'which', 'when', cols=2), 3)],
         [('① how', '<p>how to use「使い方」。show me（見せて）がヒント。</p>'), ('③ which', '<p>Both are nice（どちらもいい）→ which to buy「どちらを買うか」。</p>')],
         'how to ～ ＝ ～のしかた、what to ～ ＝ 何を～すべきか、which to ～ ＝ どちらを～すべきか'),
        ('問4', 'without ～ing「～しないで」', [
            ('He went out (　　) saying anything.' + c4('with', 'by', 'without', 'for', cols=2), 3),
            ('You can\'t take the book home (　　) asking the teacher.' + c4('without', 'by', 'to', 'through', cols=2), 3)],
         [('③ without', '<p>何も言わずに出て行った。</p>'), ('① without', '<p>先生に聞かずに持ち帰ってはいけない。</p>')],
         'without ＋ ～ing ＝ ～しないで、by ＋ ～ing ＝ ～することによって'),
        ('問5', '下線部の気持ちの理由は「前の文」', [
            ('Ken found his little brother using his new computer. Ken got angry.<br>おこった理由は？' + c4('弟が自分の新しいパソコンを使っていたから', '弟が宿題をしなかったから', cols=1), 3),
            ('Aya saw a cat sleeping on her bed. She laughed.<br>笑った理由は？' + c4('ネコが自分のベッドで寝ていたから', 'ネコがいなくなったから', cols=1), 3)],
         [('①', '<p>直前の文 his little brother using his new computer。</p>'), ('①', '<p>a cat sleeping on her bed。</p>')],
         '下線部の直前の「何を見たか」が理由になる'),
    ],
    BPRE=['<p>次の英文を読み、後の問いに答えなさい。</p>' + psg('\n\n'.join(e for e, j in P4), N4)],
    BPRE_ANS=[ptr(P4, N4)],
    B=[
        ('本文中の空欄（　㋐　）に入る最も適当なものを選びなさい。' + c4('give', 'receive', 'lose', 'find'), 3, '空所の動詞', '②',
         [('前の文とくらべる', '<p>They enjoy my shade（みんなはかげを楽しむ）, and I ( ) nothing.「わたしは何も<b class="r">受け取らない</b>」→ receive。</p>')], ['give nothing だと「何もあげない」で文句にならない']),
        ('下線部㋑の（　　）内の語（句）を次の日本語に合うように並べかえるとき、（　　）内で3番目と5番目にくるものの組み合わせを選びなさい。ただし、文頭にくるべき語（句）も小文字になっています。<br>「それは2つの重いふくろを運んでいる若い農夫だった。」' + c4('6－7', '1－7', '1－2', '7－5'), 4, '並べかえ（名詞 ＋ ～ing）', '③',
         [('英語の順に', '<p><b>It</b>(4) <b>was</b>(6) <b>a</b>(1) <b>young farmer</b>(7) <b>carrying</b>(2) <b>two</b>(5) <b>heavy bags</b>(3).</p>'),
          ('3番目と5番目', '<p>3番目 <b class="r">a（1）</b>、5番目 <b class="r">carrying（2）</b> → 1－2。</p>')], ['a young farmer のあとに carrying ～ で説明']),
        ('下線部㋒の理由として最も適当なものを選びなさい。' + c4('農夫が木の下で休んでいたから', '農夫が木の実を取ったから', '村の長がコインをくれなかったから', '農夫がかげを売ろうとしたから', cols=2), 3, '下線部の理由', '①',
         [('前の文', '<p>someone under the tree … The farmer sat down, closed his eyes …（木の下ですわって休んでいた）。第1段落の「みんながかげで休むのが気に入らない」とつながる。</p>')], ['② 木の実の話は出てこない']),
        ('本文中の空欄（　㋓　）に入る最も適当なものを選びなさい。' + c4('what', 'how', 'where', 'which'), 3, '疑問詞 ＋ to', '②',
         [('to solve とつなぐ', '<p>I know <b class="r">how</b> to solve this problem「この問題の解き方がわかる」。</p>')], ['what to solve だと「何を解くか」になり、this problem と合わない']),
        ('本文中の空欄（　㋔　）に入る最も適当なものを選びなさい。' + c4('with', 'by', 'without', 'for'), 3, 'without ～ing', '③',
         [('ゴールドさんの考え', '<p>農夫は今まで「お金を<b>はらわずに</b>」かげを使っていた → <b class="r">without</b> paying。</p>')], ['by paying だと「はらって使っていた」になる']),
        ('本文中の空欄（　㋕　）に入る最も適当なものを選びなさい。' + c4('leaf', 'sound', 'wind', 'shade'), 3, '空所の名詞', '④',
         [('前後の文', '<p>太陽が動く → 木の<b class="r">かげ（shade）</b>も動く。そのあと "This is my shade now"。</p>')], ['葉（leaf）は太陽で動かない']),
        ('本文の内容と一致するものを選びなさい。' + c4('Mr. Gold sold the tree to the farmer.', 'The farmer paid Mr. Gold ten coins.', 'The village leader was angry at the farmer.', 'At last, Mr. Gold let everyone rest under the tree.', cols=1), 3, '内容一致', '④',
         [('1つずつ本文と比べる', ox([('①', '木を売った', '×', '売ったのはかげ（shade）'), ('②', 'コイン10まい', '×', 'one coin'), ('③', '村の長がおこった', '×', '話を聞いて決めただけ'), ('④', 'みんなを木の下で休ませた', '○', 'he let everyone rest under the tree')]))], ['tree（木）と shade（かげ）をまぜない']),
    ])

# ============================ 大問5 ============================
P5 = [
    ('This is the story of Mika Sato, a woman in a city in Japan. Her work during a heavy rain has been praised by many people. Mika learned about computers when she was very young. When she was ten, she made a quiz game for her little sister. She started a small IT company at the age of 17. But at the age of 30, she left business. Three years later, she became the leader of the city\'s digital team.',
     'これは日本のある市に住む女性、佐藤ミカの話だ。大雨のときの彼女の仕事は、多くの人にほめられた。ミカはとても小さいころにコンピューターについて学んだ。10歳のとき、妹のためにクイズゲームを作った。17歳で小さなIT企業を始めた。しかし30歳でビジネスをやめた。3年後、彼女は市のデジタルチームのリーダーになった。'),
    ('Her work was based on three words: Quick, Easy, and Kind. "Quick" means acting fast when there is a problem. One summer, a heavy rain came to the city, and people had trouble finding open shelters. Some people used social media to share information about shelters. A high school student named Ryo collected ' + u('this information', '㋐') + ' and put it on a map. Mika found Ryo\'s map and worked with him to improve it. A new website was started in just two days, and ' + u('on the site, (1 able　2 shelters　3 people　4 to stay　5 were　6 to find　7 in).', '㋑'),
     '彼女の仕事は3つの言葉にもとづいていた。Quick（すばやく）、Easy（かんたんに）、Kind（やさしく）だ。「Quick」は問題があるときすばやく行動することだ。ある夏、市に大雨がふり、人々は開いている避難所を見つけるのに苦労した。SNSを使って避難所の情報を共有する人もいた。リョウという高校生が㋐この情報を集めて地図にのせた。ミカはリョウの地図を見つけ、彼といっしょにそれを改良した。新しいウェブサイトがわずか2日で始まり、㋑そのサイトで、人々は泊まるための避難所を見つけることができた。'),
    ('"Easy" means that everyone can use the service. The website used big letters and several languages. Some old people did not have smartphones, so Mika made a phone number they could call to get the same information.',
     '「Easy」は、だれでもそのサービスを使えるということだ。ウェブサイトは大きな文字といくつかの言語を使った。スマートフォンを持っていないお年寄りもいたので、ミカは同じ情報を聞くために電話できる番号を作った。'),
    ('"Kind" means sharing information in a friendly way. Mika used a cute cat character to tell people where the dangerous places were. Many children and their parents liked the cat and checked the website every day. So, (　㋒　) people went near the dangerous rivers.',
     '「Kind」は、親しみやすい方法で情報を伝えることだ。ミカはかわいいネコのキャラクターを使って、危険な場所がどこかを人々に伝えた。多くの子どもや親がそのネコを気に入り、毎日ウェブサイトを見た。そのため、危険な川の近くへ行く人は（㋒より少なく）なった。'),
    ('Mika listened to people and took action quickly. Now, other cities are learning from her work.',
     'ミカは人々の話を聞き、すばやく行動した。今、ほかの市が彼女の仕事から学んでいる。'),
]
N5 = [('praise', 'ほめる'), ('digital', 'デジタルの'), ('shelter', '避難所'), ('social media', 'SNS'), ('improve', '改良する'), ('character', 'キャラクター')]

D5 = mod(K, 5,
    SUB='本番 大問5（伝記・説明文：年れい・下線部の内容・並べかえ・「～」についての記述・fewer と less・内容一致・主題）と同じ型',
    BSUB='大問5 全7問。時間のめやす 12分',
    A=[
        ('問1', '年れいの計算（at the age of ～／～ years later）', [
            ('He started work at the age of 22. Five years later, he moved to Osaka. 何歳で引っこした？' + c4('22歳', '25歳', '27歳', '30歳'), 3),
            ('She was born in 2000. When she was 15, she went to Canada. 何年に行った？' + c4('2010年', '2015年', '2016年', '2020年'), 3)],
         [('③ 27歳', '<p>22 ＋ 5 ＝ 27。</p>'), ('② 2015年', '<p>2000 ＋ 15 ＝ 2015。</p>')],
         '年れい・年を本文から書き出して、たし算でつなぐ'),
        ('問2', 'this ＋ 名詞 の内容は「直前の文」', [
            ('Some students shared the times of the buses. Ken put <u>this information</u> on the class website.<br>this information は？' + c4('バスの時刻', 'クラスの名前', 'Ken の住所', '学校の行事', cols=2), 3),
            ('My mother told me how to make curry. I wrote <u>this recipe</u> in my notebook.<br>this recipe は？' + c4('カレーの作り方', 'ケーキの作り方', 'ノートの書き方', '母の仕事', cols=2), 3)],
         [('①', '<p>直前の the times of the buses。</p>'), ('①', '<p>直前の how to make curry。</p>')],
         'this ＋ 名詞 は直前の文の「何について」を言いかえている'),
        ('問3', '並べかえ（be able to ～ ＋ 名詞 ＋ to ～）', [
            ('「私たちは住むための家を見つけることができた」<br>We (1 able　2 a house　3 to find　4 to live　5 were) in.　3番目と5番目は？', 4),
            ('「彼は読む本を買うことができた」<br>He (1 a book　2 able　3 to buy　4 to read　5 was).　3番目と5番目は？', 4)],
         [('3番目 3 to find／5番目 4 to live', '<p>were(5) able(1) <b>to find</b>(3) a house(2) <b>to live</b>(4) in。</p>'), ('3番目 3 to buy／5番目 4 to read', '<p>was(5) able(2) <b>to buy</b>(3) a book(1) <b>to read</b>(4)。</p>')],
         'be able to ＝ can。名詞のあとの to ～ は「～するための」'),
        ('問4', 'fewer（数えられる）と less（数えられない）', [
            ('There were (　　) cars on the road on Sunday.' + c4('fewer', 'less', 'much', 'little', cols=2), 3),
            ('We should use (　　) water.' + c4('fewer', 'less', 'many', 'few', cols=2), 3)],
         [('① fewer', '<p>cars は数えられる → fewer（より少ない）。</p>'), ('② less', '<p>water は数えられない → less。</p>')],
         'people・cars → fewer、water・information → less'),
        ('問5', '主題（何についての文章か）', [
            ('本文：ある選手が子どものころ練習したこと・けがをしたこと・オリンピックで勝ったこと。主題は？' + c4('How the player became an Olympic winner', 'The history of the Olympics', cols=1), 3),
            ('本文：ある町が大雪にどう対応したか（除雪・情報・助け合い）。主題は？' + c4('How the town responded to heavy snow', 'Why it snows in winter', cols=1), 3)],
         [('①', '<p>全体はその選手の歩み。</p>'), ('①', '<p>全体は町の対応。</p>')],
         '本文の一部（1段落だけ）の話題をえらばない'),
    ],
    BPRE=['<p>次の英文を読み、後の問いに答えなさい。</p>' + psg('\n\n'.join(e for e, j in P5), N5)],
    BPRE_ANS=[ptr(P5, N5)],
    B=[
        ('ミカが市のデジタルチームのリーダーになったのは何歳のときですか。最も適当なものを選びなさい。' + c4('17歳', '30歳', '33歳', '36歳'), 3, '年れいの計算', '③',
         [('本文の数字', '<p>at the age of 30, she left business. <b>Three years later</b>, she became the leader … → 30 ＋ 3 ＝ <b class="r">33歳</b>。</p>')], ['② 30歳はビジネスをやめた年']),
        ('下線部㋐の内容として最も適当なものを選びなさい。' + c4('大雨のニュース', 'リョウの学校の情報', '開いている避難所の情報', '危険な川の情報', cols=2), 3, '下線部の内容', '③',
         [('直前の文', '<p>Some people used social media to share <b>information about shelters</b>.（避難所の情報）</p>')], ['④ 危険な場所は「Kind」の段落']),
        ('下線部㋑の（　　）内の語（句）を次の日本語に合うように並べかえるとき、（　　）内で3番目と5番目にくるものの組み合わせを選びなさい。<br>「そのサイトで、人々は泊まるための避難所を見つけることができた。」' + c4('1－2', '1－6', '5－6', '3－2'), 4, '並べかえ（be able to）', '①',
         [('英語の順に', '<p><b>people</b>(3) <b>were</b>(5) <b>able</b>(1) <b>to find</b>(6) <b>shelters</b>(2) <b>to stay</b>(4) <b>in</b>(7).</p>'),
          ('3番目と5番目', '<p>3番目 <b class="r">able（1）</b>、5番目 <b class="r">shelters（2）</b> → 1－2。</p>')], ['shelters to stay in ＝ 泊まるための避難所']),
        ('"Easy" についての記述として最も適当なものを選びなさい。' + c4('The website was made only for young people.', 'People without smartphones could call a phone number.', 'The website used only English.', 'Mika didn\'t think about old people.', cols=1), 3, '「～」についての記述', '②',
         [('"Easy" の段落', '<p>Some old people did not have smartphones, so Mika made <b>a phone number they could call</b>.</p>')], ['③ several languages（いくつかの言語）']),
        ('本文中の空欄（　㋒　）に入る最も適当なものを選びなさい。' + c4('fewer', 'less', 'more', 'much'), 3, 'fewer と less', '①',
         [('意味と名詞', '<p>ネコのキャラクターで危険な場所を知った → 川の近くへ行く人は<b>減った</b>。people は数えられる → <b class="r">fewer</b>。</p>')], ['less は数えられない名詞（water など）に使う']),
        ('本文の内容と一致するものを選びなさい。' + c4('Mika made a quiz game for her brother.', 'Ryo was a teacher at a high school.', 'The new website was started in two weeks.', 'Mika used a cat character to tell people about dangerous places.', cols=1), 3, '内容一致', '④',
         [('1つずつ本文と比べる', ox([('①', '弟のためのゲーム', '×', 'for her little sister（妹）'), ('②', 'リョウは先生', '×', 'a high school student'), ('③', '2週間で始まった', '×', 'in just two days'), ('④', 'ネコのキャラクターで危険な場所を伝えた', '○', 'a cute cat character to tell people where the dangerous places were')]))], ['days と weeks、sister と brother の入れかえに注意']),
        ('本文の主題として最も適当なものを選びなさい。' + c4('About the IT company Mika started.', 'How Mika made a quiz game.', 'How Mika responded to the heavy rain.', 'The history of the city.', cols=1), 3, '主題', '③',
         [('全体の話題', '<p>第1段落「大雨のときの仕事がほめられた」→ 第2〜4段落 Quick・Easy・Kind の対応 → 最後「ほかの市が学んでいる」→ <b class="r">大雨への対応</b>。</p>')], ['① ② は第1段落だけの話題']),
    ])
