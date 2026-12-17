# -*- coding: utf-8 -*-
"""農三 2026年度 第2回 英語 類題プリント（大問3 適語選択／大問4 伝記・クッキーで本を届けた少女／大問5 説明文・翻訳アプリ）"""
from nk import *   # noqa
K = '262'
Q3 = '次の文の（　　）に入る最も適当なものを選び、その番号を書きなさい。'

# ============================ 大問3 ============================
D3 = mod(K, 3,
    SUB='本番 大問3（適語選択 5問：月の名前・during と while・天気の it・所有代名詞・How often）と同じ型',
    BSUB='大問3 全5問。時間のめやす 5分',
    A=[
        ('問1', '月の名前（〈序数〉 month of the year）', [
            ('(　　) is the third month of the year.' + c4('January', 'March', 'May', 'October'), 3),
            ('December is the (　　) month of the year.' + c4('tenth', 'eleventh', 'twelfth', 'second'), 3)],
         [('② March', '<p>third ＝ 3番目 → 3月 March。</p>'), ('③ twelfth', '<p>12月 ＝ 12番目 twelfth（つづりに注意：twelve → twelfth）。</p>')],
         '1月から順に：January, February, March, April, May, June, July, August, September, October, November, December'),
        ('問2', 'during ＋ 名詞 ／ while ＋ 主語 ＋ 動詞', [
            ('I fell asleep (　　) the movie.' + c4('while', 'during', 'when', 'among'), 3),
            ('My mother called me (　　) I was taking a bath.' + c4('during', 'while', 'for', 'among'), 3)],
         [('② during', '<p>後ろは the movie（名詞だけ）→ during「～の間に」。</p>'), ('② while', '<p>後ろは I was taking（主語＋動詞）→ while「～している間に」。</p>')],
         '空所の後ろに「主語＋動詞」があれば while・when、名詞だけなら during'),
        ('問3', '天気・時・寒暖の主語は it', [
            ('(　　) a lot yesterday, so the ground is white.' + c4('It snowed', 'It was snow', 'We snowed', 'Snow was'), 3),
            ('(　　) very hot in Kumagaya last summer.' + c4('It was', 'There was', 'We were', 'It did'), 3)],
         [('① It snowed', '<p>「雪が降った」＝ It snowed（snow は動詞）。It was snow は「それは雪だった」で×。</p>'), ('① It was', '<p>暑さ・寒さも it が主語：It was very hot.</p>')],
         'rain・snow は動詞として使える（It rains／It rained）。We rained は×'),
        ('問4', '所有代名詞 mine・yours・his・hers', [
            ('This pen is not yours. It\'s (　　).' + c4('I', 'me', 'my', 'mine'), 3),
            ('My bag is black, and (　　) is red.' + c4('she', 'her', 'hers', 'herself'), 3)],
         [('④ mine', '<p>mine ＝「私のもの」（my pen の代わり）。</p>'), ('③ hers', '<p>hers ＝「彼女のもの」（her bag の代わり）。後ろに名詞がないので her は×。</p>')],
         '後ろに名詞がなければ mine・yours・his・hers・ours・theirs'),
        ('問5', 'How ～ ? は答えで決める', [
            ('"How (　　) is this cap?" "It\'s 1,500 yen."' + c4('many', 'much', 'long', 'often'), 3),
            ('"How (　　) have you lived here?" "For five years."' + c4('long', 'often', 'many', 'old'), 3)],
         [('② much', '<p>値段 → How much。</p>'), ('① long', '<p>期間（For five years）→ How long。</p>')],
         '回数（once a year・twice a week）→ How often、値段 → How much、数 → How many、期間・長さ → How long'),
    ],
    B=[
        (Q3 + '<br>(　　) is the eighth month of the year.' + c4('June', 'July', 'August', 'October'), 3, '月の名前', '③',
         [('eighth ＝ 8番目', '<p>8月 ＝ <b class="r">August</b>。June 6月、July 7月、October 10月。</p>')], ['October の oct は「8」に見えるが10月']),
        (Q3 + '<br>Please don\'t talk (　　) the lesson.' + c4('during', 'while', 'when', 'among'), 3, 'during と while', '①',
         [('後ろは名詞だけ', '<p>the lesson（名詞）→ <b class="r">during</b>「授業の間は」。while・when のあとは主語＋動詞。</p>')], ['among は「（3つ以上）の間で」の場所・グループ']),
        (Q3 + '<br>(　　) very cold this morning.' + c4('We were', 'It was', 'There was', 'It did'), 3, '寒暖の it', '②',
         [('寒さの主語', '<p>「今朝はとても寒かった」→ <b class="r">It was</b> very cold。</p>')], ['There was のあとには名詞が必要']),
        (Q3 + '<br>Is this umbrella (　　)? It has your name on it.' + c4('you', 'your', 'yours', 'yourself'), 3, '所有代名詞', '③',
         [('後ろに名詞がない', '<p>「このかさは<b class="r">あなたのもの</b>？」→ yours。your なら後ろに名詞（your umbrella）が必要。</p>')], ['your と yours をまちがえない']),
        (Q3 + '<br>"How (　　) do you play tennis?" "Twice a week."' + c4('long', 'many', 'much', 'often'), 3, 'How often', '④',
         [('答えは回数', '<p>Twice a week（週に2回）→ 回数をたずねる <b class="r">How often</b>。</p>')], ['How many times でも回数をたずねられるが、選択肢は many だけでは×']),
    ])

# ============================ 大問4 ============================
P4 = [
    ('Emma Green had a dream: to give books to children in hospitals. It all started with a cookie table in front of her house.',
     'エマ・グリーンには夢があった。病院にいる子どもたちに本をあげることだ。すべては家の前のクッキーの机から始まった。'),
    ('Emma was born on May 3, 2008, in Canada. She was the oldest of three children. When she was six, she got very sick and had to stay in a hospital for a long time.',
     'エマは2008年5月3日にカナダで生まれた。彼女は3人きょうだいの一番上だった。6歳のとき、彼女は重い病気になり、長い間入院しなければならなかった。'),
    ('In the hospital, she felt lonely because there were only a few books there. (　㋐　), a nurse brought her some picture books from home. Emma read them again and again, and she began to smile.',
     '病院では本が少ししかなかったので、彼女はさびしかった。（㋐しかし）、ある看護師が家から絵本を何冊か持ってきてくれた。エマはそれを何度も読み、笑顔になりはじめた。'),
    ('Two years later, Emma left the hospital. She said to her father, ' + u('"I want to sell cookies in front of our house."', '㋑') + ' She wanted to use the money to buy books for sick children. With her father\'s help, she made her first cookie table that summer and raised $300.',
     '2年後、エマは退院した。彼女は父に言った。㋑「家の前でクッキーを売りたい」。彼女はそのお金で病気の子どもたちに本を買いたかったのだ。父の助けで、その夏、彼女は最初のクッキーの机を出し、300ドルを集めた。'),
    ('A newspaper wrote about Emma. ' + u('(1 opened　2 cookie tables　3 who　4 about Emma　5 many people　6 learned　7 their own)', '㋒') + '. Today, more than 200 hospitals have new books because of Emma\'s idea. Emma says, "Every child in a hospital should have a book to enjoy." Her family and friends still help her every summer. They also hope that every sick child can enjoy books.',
     'ある新聞がエマのことを書いた。㋒エマについて知った多くの人々が、自分たちのクッキーの机を開いた。今では、エマのアイデアのおかげで200以上の病院に新しい本がある。エマは「病院にいるすべての子どもが楽しめる本を持つべきだ」と言う。家族や友人は今も毎年夏に彼女を手伝っている。彼らも、病気のすべての子どもが本を楽しめることを願っている。'),
]
N4 = [('nurse', '看護師'), ('raise', '（お金）を集める'), ('lonely', 'さびしい')]

D4 = mod(K, 4,
    SUB='本番 大問4（伝記：つなぎの語・下線部の理由・年れいの計算・並べかえ・書き出しに続く英語・英問英答・一致しないもの）と同じ型',
    BSUB='大問4 全7問。時間のめやす 12分',
    A=[
        ('問1', 'つなぎの語（However・For example・Also）', [
            ('I studied hard. (　　), I didn\'t pass the test.' + c4('Also', 'However', 'For example', 'So'), 3),
            ('I like many sports. (　　), I play soccer and tennis.' + c4('However', 'But', 'For example', 'First'), 3)],
         [('② However', '<p>「がんばった」→「合格しなかった」＝ 反対の内容 → However（しかし）。</p>'), ('③ For example', '<p>「多くのスポーツ」→「サッカーとテニス」＝ 例 → For example。</p>')],
         '前と後ろが「反対」→ However、「例」→ For example、「付け加え」→ Also・In addition'),
        ('問2', '下線部の理由は「すぐ後ろの文」にある', [
            ('Ken said, "I want to save money." He wanted to buy a new bike for his brother.<br>Ken がお金をためたい理由は？' + c4('自分の自転車を買うため', '弟に自転車を買うため', '旅行に行くため', '貯金が好きだから', cols=2), 3),
            ('Yui started a cleaning club. She wanted to make the river clean for the fish.<br>Yui がクラブを始めた理由は？' + c4('友だちを作るため', '魚のために川をきれいにするため', '泳ぐため', '先生に言われたから', cols=2), 3)],
         [('②', '<p>He wanted to buy a new bike <b>for his brother</b>（弟のために）。</p>'), ('②', '<p>She wanted to make the river clean <b>for the fish</b>。</p>')],
         'want to ～ の文が理由になることが多い。「だれのため」までよく見る'),
        ('問3', '年れいの計算（生まれた年 → できごとの年）', [
            ('Mika was born in 2010. She started piano in 2017. 何歳で始めた？' + c4('5歳', '6歳', '7歳', '8歳'), 3),
            ('Taro was born in 2005. Ten years later, he went to Canada. 何年に行った？' + c4('2010年', '2014年', '2015年', '2016年'), 3)],
         [('③ 7歳', '<p>2017 − 2010 ＝ 7（誕生日のあとなら7歳）。</p>'), ('③ 2015年', '<p>2005 ＋ 10 ＝ 2015。</p>')],
         '「～ years later」「the next year」「when she was ～」をメモして年表にする'),
        ('問4', '並べかえ（関係代名詞 who：人 ＋ who ＋ 動詞）', [
            ('「サッカーをしている少年は私の弟だ」<br>(1 playing　2 soccer　3 the boy　4 who　5 is) is my brother.<br>3番目と5番目は？', 4),
            ('「その歌を歌った人々は幸せそうだった」<br>(1 happy　2 looked　3 people　4 sang　5 who　6 the song).<br>3番目と5番目は？', 4)],
         [('3番目 5 is／5番目 2 soccer', '<p>The boy(3) who(4) <b>is</b>(5) playing(1) <b>soccer</b>(2) is my brother.</p>'),
          ('3番目 4 sang／5番目 2 looked', '<p>People(3) who(5) <b>sang</b>(4) the song(6) <b>looked</b>(2) happy(1).</p>')],
         '長い主語は〈人 ＋ who ＋ 動詞 ～〉のかたまり。そのあとに本当の動詞（is・looked）'),
        ('問5', '「一致しないもの」は1つだけ本文とちがう', [
            ('本文：<i>Ken has two sisters. He lives in Osaka.</i><br>一致しないものは？' + c4('Ken has two sisters.', 'Ken lives in Osaka.', 'Ken has a brother.', 'Ken lives in Japan.', cols=2), 3),
            ('本文：<i>Aya made a cake with her mother.</i><br>一致しないものは？' + c4('Aya made a cake.', 'Aya\'s mother helped her.', 'Aya made a cake alone.', 'Aya cooked with her mother.', cols=2), 3)],
         [('③', '<p>兄弟（brother）は出てこない。①②は本文どおり、④大阪は日本なので正しい。</p>'), ('③', '<p>with her mother（母といっしょに）なので alone（ひとりで）は×。</p>')],
         'without any help・alone・never などは本文の with ～ と反対になりやすい'),
    ],
    BPRE=['<p>次の英文を読み、後の問いに答えなさい。</p>' + psg('\n\n'.join(e for e, j in P4), N4)],
    BPRE_ANS=[ptr(P4, N4)],
    B=[
        ('本文中の空欄（　㋐　）に入る最も適当なものを選びなさい。' + c4('Also', 'For example', 'However', 'In addition'), 3, 'つなぎの語', '③',
         [('前と後ろをくらべる', '<p>前：本が少なくてさびしかった（マイナス）→ 後：看護師が絵本を持ってきた（プラス）。反対の流れ → <b class="r">However</b>。</p>')], ['Also・In addition は「付け加え」で、同じ流れのときに使う']),
        ('下線部㋑の理由として最も適当なものを選びなさい。' + c4('自分の病気を治すお金を集めるため', '家族と旅行に行くお金を集めるため', '病気の子どもたちに本を買うため', '病院にクッキーを届けるため', cols=2), 3, '下線部の理由', '③',
         [('すぐ後ろの文', '<p>She wanted to use the money <b>to buy books for sick children</b>.（そのお金で病気の子どもたちに本を買いたかった）</p>')], ['④ クッキーを届けるのではなく、売ったお金で本を買う']),
        ('Emma が最初のクッキーの机を出したときの年れいとして最も適当なものを選びなさい。' + c4('Eight years old', 'Six years old', 'Ten years old', 'Twelve years old', cols=2), 3, '年れいの計算', '①',
         [('年表にする', '<p>6歳で入院 → Two years later（2年後）に退院 → <b>その夏</b>に最初の机。6 ＋ 2 ＝ <b class="r">8歳</b>。</p>')], ['② 6歳は入院した年れい']),
        ('下線部㋒の（　　）内の語（句）を次の日本語に合うように並べかえるとき、（　　）内で3番目と5番目にくるものの組み合わせとして最も適当なものを選びなさい。ただし、文頭にくる語（句）も小文字になっています。<br>「エマについて知った多くの人々が、自分たちのクッキーの机を開いた」' + c4('3－4', '6－1', '6－4', '4－7'), 4, '並べかえ（関係代名詞 who）', '②',
         [('主語のかたまりを作る', '<p>「エマについて知った多くの人々」＝ <b>many people</b>(5) <b>who</b>(3) <b>learned</b>(6) <b>about Emma</b>(4)</p>'),
          ('そのあとに動詞', '<p><b>opened</b>(1) <b>their own</b>(7) <b>cookie tables</b>(2)。<br>3番目 ＝ <b class="r">learned（6）</b>、5番目 ＝ <b class="r">opened（1）</b> → 6－1。</p>')],
         ['learned（知った）と opened（開いた）の2つの動詞のうち、who のすぐ後ろは learned']),
        ('以下の書き出しに続く英語として最も適当なものを選びなさい。<br>Emma\'s family and friends help her every summer because they ＿＿＿＿.' + c4('like to eat cookies', 'have to sell cookies at school', 'want to visit Canada', 'hope that every sick child can enjoy books', cols=1), 3, '書き出しに続く英語（理由）', '④',
         [('最後の段落', '<p>Her family and friends still help her every summer. They also <b>hope that every sick child can enjoy books</b>.</p>')], ['① クッキーを食べるのが好き、は本文にない']),
        ('以下の質問に対する答えとして最も適当なものを選びなさい。<br>What did a nurse do for Emma in the hospital?' + c4('She brought Emma some picture books from home.', 'She bought cookies from Emma.', 'She sold books in the hospital.', 'She wrote about Emma in a newspaper.', cols=1), 3, '英問英答', '①',
         [('nurse をさがす', '<p>第3段落：a nurse <b>brought her some picture books from home</b>.</p>')], ['④ 記事を書いたのは newspaper（新聞）']),
        ('本文の内容と<b>一致しないもの</b>を1つ選びなさい。' + c4('Emma was the oldest of three children.', 'Emma read the picture books only once.', 'Emma\'s father helped her make the first cookie table.', 'More than 200 hospitals have new books because of Emma.', cols=1), 3, '一致しないもの', '②',
         [('1つずつ本文と比べる', ox([('①', '3人の中で一番上', '○', 'the oldest of three children'), ('②', '絵本を1回だけ読んだ', '×', 'read them again and again（何度も）'), ('③', '父が最初の机を手伝った', '○', 'With her father\'s help'), ('④', '200以上の病院に新しい本', '○', 'more than 200 hospitals')]))], ['「一致しないもの」をえらぶ問題。○が3つ、×が1つになる']),
    ])

# ============================ 大問5 ============================
P5 = [
    ('Many people use translation apps on their smartphones. But ' + u('today\'s translation apps are very different from old paper dictionaries.', '㋐') + ' A dictionary only shows the meaning of one word. A translation app can learn from a lot of sentences and find patterns.',
     '多くの人がスマートフォンで翻訳アプリを使う。しかし㋐今日の翻訳アプリは昔の紙の辞書とは大きくちがう。辞書は1つの単語の意味を示すだけだ。翻訳アプリはたくさんの文から学び、パターンを見つけることができる。'),
    ('The app learns by example. For example, it reads millions of English and Japanese sentences. Then it finds out which Japanese words are often used for each English word.',
     'アプリは例から学ぶ。たとえば、何百万もの英語と日本語の文を読む。そして、それぞれの英語の単語にどの日本語がよく使われるかを見つけ出す。'),
    ('One important idea in these apps is called ' + u('"context"', '㋑') + '. It means looking at the words around a word. For example, "bank" can mean a place for money or the side of a river. The app looks at the other words in the sentence. ' + u('It', '㋒') + ' chooses the best meaning for the word.',
     'これらのアプリの大切な考え方の一つは㋑「文脈」と呼ばれる。それは、ある単語のまわりの単語を見ることだ。たとえば bank は「お金の場所（銀行）」も「川の岸」も意味しうる。アプリは文の中のほかの単語を見る。㋒それがその単語に一番よい意味を選ぶ。'),
    ('But ' + u('(1 apps　2 do　3 feelings　4 not　5 understand　6 people\'s　7 translation) well.', '㋓') + ' They do not know how the speaker feels. They are ' + u('"translating"', '㋔') + ' by using patterns, not by thinking like a person.',
     'しかし㋓翻訳アプリは人の気持ちをよく理解しない。アプリは話し手がどう感じているかを知らない。アプリは人のように考えてではなく、パターンを使って㋔「翻訳」しているのだ。'),
    ('So, how should we use translation apps? We should use them as a helper, not (　㋕　). They can help us read and write, but we must check the results and think by ourselves. In the future, these apps will become more useful, and we should learn how to use them well.',
     'では、翻訳アプリをどう使えばよいのだろう。アプリは（㋕先生）としてではなく、手伝い役として使うべきだ。読んだり書いたりするのを助けてくれるが、私たちは結果を確かめ、自分で考えなければならない。将来、これらのアプリはもっと便利になるので、上手な使い方を学ぶべきだ。'),
]
N5 = [('translation app', '翻訳アプリ'), ('dictionary', '辞書'), ('pattern', 'パターン'), ('context', '文脈'), ('result', '結果')]

D5 = mod(K, 5,
    SUB='本番 大問5（説明文：下線部とほぼ同じ意味・下線部の語の内容・It が指すもの・並べかえ・下線部について・空所・内容一致）と同じ型',
    BSUB='大問5 全7問。時間のめやす 12分',
    A=[
        ('問1', '「ほぼ同じ意味」は言いかえをさがす', [
            ('<i>My bag is very different from yours.</i> とほぼ同じ意味は？' + c4('My bag and yours are the same.', 'There are big differences between our bags.', cols=1), 3),
            ('<i>This book is not as old as that one.</i> とほぼ同じ意味は？' + c4('This book is newer than that one.', 'This book is older than that one.', cols=1), 3)],
         [('②', '<p>very different ＝ big differences（大きなちがい）。</p>'), ('①', '<p>not as old as ～「～ほど古くない」＝ ～より新しい。</p>')],
         'different ⇔ the same、not as ～ as ⇔ 比較級 の言いかえに注意'),
        ('問2', '下線部の語（＂ ＂つきの言葉）は「次の文」で説明される', [
            ('One important rule is called <u>"teamwork"</u>. It means helping each other.<br>teamwork の内容は？' + c4('一人で練習すること', 'おたがいに助け合うこと', 'たくさん勝つこと', '早く走ること', cols=2), 3),
            ('This idea is called <u>"reuse"</u>. It means using things again.<br>reuse の内容は？' + c4('物を捨てること', '物を新しく買うこと', '物をもう一度使うこと', '物を売ること', cols=2), 3)],
         [('②', '<p>It means ～（～という意味だ）の文が説明。helping each other ＝ 助け合う。</p>'), ('③', '<p>using things again ＝ 物をもう一度使う。</p>')],
         'is called ～ の次の文の It means ～ がそのまま答えになる'),
        ('問3', '並べかえ（do not ＋ 動詞 ＋ 目的語）', [
            ('「ネコは人の言葉を理解しない」<br>(1 cats　2 do　3 not　4 people\'s words　5 understand).　3番目と5番目は？', 4),
            ('「私の姉は朝ごはんを食べない」<br>(1 breakfast　2 does　3 eat　4 my sister　5 not).　3番目と5番目は？', 4)],
         [('3番目 3 not／5番目 4 people\'s words', '<p><b>Cats do not understand people\'s words.</b></p>'), ('3番目 5 not／5番目 1 breakfast', '<p><b>My sister does not eat breakfast.</b>（3単現なので does）</p>')],
         '〈主語 → do/does not → 動詞 → もの〉。people\'s ～ ＝「人の～」で1つのかたまり'),
        ('問4', 'not A（as ～）, B の空所', [
            ('Use this room as a study room, not (　　).' + c4('a desk', 'a playroom', 'a book', 'a teacher'), 3),
            ('You should think of a mistake as a chance to learn, not (　　).' + c4('a failure', 'a lesson', 'a chance', 'a teacher'), 3)],
         [('② a playroom', '<p>勉強部屋として使う ⇔ 遊び部屋としてではなく。</p>'), ('① a failure', '<p>学ぶチャンス ⇔ 失敗としてではなく。</p>')],
         'as A, not B の B は A と反対の役わりの名詞'),
        ('問5', '内容一致（未来 will の文）', [
            ('本文：<i>Robots will be more common in the future.</i> と一致するのは？' + c4('Robots are not used now.', 'We will see more robots in the future.', cols=1), 3),
            ('本文：<i>Electric cars will become cheaper.</i> と一致するのは？' + c4('Electric cars will cost less.', 'Electric cars are very expensive now and later.', cols=1), 3)],
         [('②', '<p>more common ＝ もっとよく見られる → We will see more robots。</p>'), ('①', '<p>cheaper ＝ cost less（安くなる）。</p>')],
         '本文の比較級（more ～・～er）が、選択肢でどう言いかえられているかを見る'),
    ],
    BPRE=['<p>次の英文を読み、後の問いに答えなさい。</p>' + psg('\n\n'.join(e for e, j in P5), N5)],
    BPRE_ANS=[ptr(P5, N5)],
    B=[
        ('下線部㋐とほぼ同じ意味として最も適当なものを選びなさい。' + c4('Translation apps and paper dictionaries work in the same way.', 'Today\'s translation apps are almost the same as old dictionaries.', 'There are big differences between translation apps and old dictionaries.', 'Old dictionaries can learn from many sentences.', cols=1), 3, '下線部とほぼ同じ意味', '③',
         [('very different from ＝ big differences between', '<p>「大きくちがう」→ <b class="r">big differences</b>。①②は「同じ」で反対、④学ぶのはアプリのほう。</p>')], ['①② same（同じ）は different と反対']),
        ('下線部㋑の "context" が表している内容を選びなさい。' + c4('単語の意味を1つだけ覚える仕組み', 'ある単語のまわりの単語を見ること', '話し手の気持ちを読みとること', '紙の辞書を使うこと', cols=2), 3, '下線部の語の内容', '②',
         [('次の文', '<p><b>It means looking at the words around a word.</b>（ある単語のまわりの単語を見ること）</p>')], ['③ 気持ちはわからない（第4段落）']),
        ('下線部㋒の It が表している内容を選びなさい。' + c4('The bank', 'The river', 'The app', 'The sentence'), 3, 'It が指すもの', '③',
         [('直前の文の主語', '<p>The <b>app</b> looks at the other words in the sentence. <b>It</b> chooses the best meaning → 選ぶのは<b class="r">アプリ</b>。</p>')], ['④ the sentence は「見られる側」']),
        ('下線部㋓の（　　）内の語を次の日本語に合うように並べかえるとき、（　　）内で3番目と5番目に来るものの組み合わせを選びなさい。ただし、文頭にくる語も小文字になっています。<br>「翻訳アプリは人の気持ちをよく理解しない」' + c4('4－6', '2－5', '2－4', '4－3'), 4, '並べかえ（do not ＋ 動詞）', '②',
         [('英語の順に', '<p><b>Translation</b>(7) <b>apps</b>(1) <b>do</b>(2) <b>not</b>(4) <b>understand</b>(5) <b>people\'s</b>(6) <b>feelings</b>(3) well.</p>'),
          ('3番目と5番目', '<p>1番目 translation、2番目 apps、<b class="r">3番目 do（2）</b>、4番目 not、<b class="r">5番目 understand（5）</b> → 2－5。</p>')],
         ['translation apps は2語で主語。3番目は do']),
        ('下線部㋔について本文で述べられているものとして最も適切なものを選びなさい。' + c4('アプリは人と同じように考えて訳している', 'アプリはパターンを使って訳している', 'アプリは話し手の気持ちを知って訳している', 'アプリは辞書だけを使って訳している', cols=2), 3, '下線部について', '②',
         [('同じ文の後ろ', '<p>"translating" <b>by using patterns, not by thinking like a person</b>（人のように考えてではなく、パターンを使って）。</p>')], ['① not by thinking like a person と反対']),
        ('本文中の空欄（　㋕　）に入る最も適当なものを選びなさい。' + c4('a teacher', 'a smartphone', 'a dictionary', 'a pattern'), 3, 'as A, not B の空所', '①',
         [('後ろの文', '<p>They can help us …, but we must check the results and <b>think by ourselves</b>.（自分で考える）→ 何でも教えてくれる「<b class="r">先生</b>」としてではなく、手伝い役として。</p>')], ['helper（手伝い役）と反対の役わりの名詞を選ぶ']),
        ('本文の内容と一致するものを1つ選びなさい。' + c4('Translation apps understand people\'s feelings very well.', 'Translation apps learn in the same way as paper dictionaries.', 'We should not check the results of translation apps.', 'Translation apps will become more useful in the future.', cols=1), 3, '内容一致', '④',
         [('1つずつ本文と比べる', ox([('①', '気持ちをよく理解する', '×', 'do not understand people\'s feelings well'), ('②', '辞書と同じように学ぶ', '×', 'very different from old paper dictionaries'), ('③', '結果を確かめなくてよい', '×', 'we must check the results'), ('④', '将来もっと便利になる', '○', 'these apps will become more useful')]))], ['最後の段落の In the future ～ が答えになりやすい']),
    ])
