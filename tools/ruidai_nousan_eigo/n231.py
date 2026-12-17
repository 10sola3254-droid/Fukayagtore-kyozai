# -*- coding: utf-8 -*-
"""農三 2023年度 第1回 英語 類題プリント（大問3 適語選択／大問4 エッセイ・電車の中の二人／大問5 説明文・オーストラリアのウサギ）"""
from nk import *   # noqa
K = '231'
Q3 = '次の文の（　　）に入る最も適当なものを選び、その番号を書きなさい。'

# ============================ 大問3 ============================
D3 = mod(K, 3,
    SUB='本番 大問3（適語選択 5問：be known to・yet・名詞を後ろから説明する過去分詞・but と so・間接疑問）と同じ型',
    BSUB='大問3 全5問。時間のめやす 5分',
    A=[
        ('問1', 'be known to ～（人に知られている）／ for ～（～で知られている）', [
            ('This singer is known (　　) young people.' + c4('at', 'for', 'to', 'on', cols=2), 3),
            ('Kyoto is known (　　) its old temples.' + c4('to', 'for', 'at', 'with', cols=2), 3)],
         [('③ to', '<p>後ろが「人」（young people）→ known to。</p>'), ('② for', '<p>後ろが「特ちょう」（古い寺）→ known for。</p>')],
         '後ろが 人 → to、特ちょう・理由 → for、「～として」→ as'),
        ('問2', 'yet（疑問文：もう／否定文：まだ）と already', [
            ('Have you read this book (　　)?' + c4('already', 'yet', 'since', 'ago', cols=2), 3),
            ('I have (　　) eaten lunch. I\'m full.' + c4('yet', 'already', 'ago', 'before', cols=2), 3)],
         [('② yet', '<p>現在完了の疑問文の「もう」→ yet（文の最後）。</p>'), ('② already', '<p>肯定文の「もう・すでに」→ already（have のあと）。</p>')],
         '疑問文・否定文の文末 → yet、肯定文の have のあと → already'),
        ('問3', '名詞 ＋ 過去分詞 ＋ by ～（～によって…された名詞）', [
            ('This is a letter (　　) by my grandfather.' + c4('write', 'wrote', 'written', 'writing', cols=2), 3),
            ('I like the songs (　　) by this group.' + c4('sing', 'sang', 'singing', 'sung', cols=2), 3)],
         [('③ written', '<p>a letter written by ～「～によって書かれた手紙」。</p>'), ('④ sung', '<p>the songs sung by ～「～によって歌われる歌」。sing-sang-sung。</p>')],
         'by ～ があれば「される」→ 過去分詞'),
        ('問4', 'but（反対）と so（結果）', [
            ('I went to bed early, (　　) I\'m still sleepy.' + c4('but', 'so', 'or', 'for', cols=2), 3),
            ('It was raining, (　　) we stayed home.' + c4('but', 'so', 'or', 'if', cols=2), 3)],
         [('① but', '<p>早く寝た ⇔ まだ眠い（反対）→ but。</p>'), ('② so', '<p>雨だった → だから家にいた（結果）→ so。</p>')],
         '前と後ろが「反対」→ but、「原因 → 結果」→ so'),
        ('問5', '間接疑問（疑問詞 ＋ 主語 ＋ 動詞）', [
            ('I don\'t know who (　　).' + c4('is she', 'she is', 'does she', 'she does', cols=2), 3),
            ('Tell me what (　　).' + c4('do you want', 'you want', 'did you want', 'are you want', cols=2), 3)],
         [('② she is', '<p>who she is「彼女がだれなのか」。</p>'), ('② you want', '<p>what you want「あなたが何をほしいか」。do は使わない。</p>')],
         '文の中の疑問文は〈疑問詞 ＋ 主語 ＋ 動詞〉。do・does・did は消える'),
    ],
    B=[
        (Q3 + '<br>This story is known (　　) every child in Japan.' + c4('at', 'for', 'on', 'to'), 3, 'be known to', '④',
         [('後ろは「人」', '<p>every child（すべての子ども）→ known <b class="r">to</b>「～に知られている」。</p>')], ['for は「～で（有名）」']),
        (Q3 + '<br>Has the movie started (　　)?' + c4('yet', 'already', 'since', 'ago'), 3, 'yet', '①',
         [('現在完了の疑問文', '<p>Has ～ started ( )?「もう始まった？」→ 疑問文の文末は <b class="r">yet</b>。</p>')], ['already は肯定文で使う']),
        (Q3 + '<br>That is the bridge (　　) by the people of this town.' + c4('build', 'building', 'built', 'builds', cols=2), 3, '名詞 ＋ 過去分詞', '③',
         [('by ～ がある', '<p>the bridge <b class="r">built</b> by ～「～によって建てられた橋」。</p>')], ['building だと「橋が建てている」になる']),
        (Q3 + '<br>I studied very hard, (　　) I couldn\'t get a good score.' + c4('but', 'so', 'or', 'for'), 3, 'but と so', '①',
         [('前と後ろは反対', '<p>がんばった ⇔ よい点がとれなかった → <b class="r">but</b>。</p>')], ['so だと「がんばったので、とれなかった」でおかしい']),
        (Q3 + '<br>Do you know when (　　)?' + c4('does the shop open', 'the shop opens', 'is the shop open', 'opens the shop', cols=2), 3, '間接疑問', '②',
         [('Do you know のあと', '<p>when ＋ <b class="r">the shop opens</b>（主語 ＋ 動詞）。does は使わない。</p>')], ['When does the shop open? の順のまま入れない']),
    ])

# ============================ 大問4 ============================
P4 = [
    ('I got on a train to go to my aunt\'s house. There were many people, but it was very quiet. I sat next to a young man and an old man. While I was (　㋐　) my phone, I heard the young man\'s voice. It was loud in the quiet train. "Grandpa, the next station is Kumagaya. Kumagaya! Look, the river is shining. There are many birds on the water." The old man just nodded. The young man said each word slowly and loudly. "Grandpa, ' + u('I know (1 for　2 hard　3 you　4 is　5 it　6 to　7 hear) the announcements.', '㋑') + '"',
     'わたしはおばの家へ行くために電車に乗った。人は多かったが、とても静かだった。わたしは若い男性と年をとった男性のとなりにすわった。スマートフォンを（㋐見て）いるとき、若い男性の声が聞こえた。静かな電車の中でその声は大きかった。「おじいちゃん、次の駅は熊谷だよ。熊谷！見て、川が光っているよ。水の上に鳥がたくさんいる。」おじいさんはうなずくだけだった。若い男性は一語ずつゆっくり大きな声で言った。「おじいちゃん、㋑アナウンスを聞くのはおじいちゃんにはむずかしいよね。」'),
    (u('The young man repeated everything like a teacher does in class.', '㋒') + ' Why was he talking so loudly on the train? I felt so ' + u('annoyed', '㋓') + ' that I was going to tell him to be quiet.',
     '㋒若い男性は、授業で先生がするように何でもくり返した。なぜ彼は電車の中であんなに大きな声で話しているのだろう。わたしはとても㋓いらいらしたので、静かにするように言おうとした。'),
    ('At that moment, I saw something small in the old man\'s ear. It was a hearing aid. I soon understood why the young man talked so loudly. He was his grandfather\'s ears! I also understood why the other people were so quiet. ' + u('They didn\'t want to disturb the two.', '㋔'),
     'そのとき、わたしはおじいさんの耳に何か小さなものを見た。補聴器だった。わたしはすぐに、若い男性がなぜ大きな声で話していたのかがわかった。彼はおじいさんの耳だったのだ！また、ほかの人たちがなぜあんなに静かだったのかもわかった。㋔まわりの人たちは二人のじゃまをしたくなかったのだ。'),
    ('When the train got to Kumagaya, the old man stood up. I saw his ticket on the floor. I picked it up, wrote "Your ticket!" on a piece of paper, and showed it to him with the ticket. He smiled and said, "Thank you very much." The young man smiled at me and said, "(　㋕　)"',
     '電車が熊谷に着くと、おじいさんは立ち上がった。わたしは床に彼の切符を見つけた。わたしはそれを拾い、紙に「切符ですよ！」と書いて、切符といっしょに見せた。おじいさんはほほえんで「どうもありがとう」と言った。若い男性はわたしにほほえんで言った。「（㋕あなたもおじいちゃんの耳ですね。）」'),
]
N4 = [('nod', 'うなずく'), ('announcement', 'アナウンス'), ('repeat', 'くり返す'), ('hearing aid', '補聴器'), ('disturb', 'じゃまをする')]

D4 = mod(K, 4,
    SUB='本番 大問4（エッセイ：過去進行形・並べかえ It is ～ for 人 to …・下線部の意味・語の意味・下線部の意味・会話の空所・一致しないもの）と同じ型',
    BSUB='大問4 全7問。時間のめやす 12分',
    A=[
        ('問1', 'While I was ～ing「～している間に」', [
            ('While I was (　　) TV, my phone rang.' + c4('watch', 'watching', 'watched', 'to watch', cols=2), 3),
            ('While she was (　　) about the trip, her mother came in.' + c4('think', 'thinking', 'thought', 'thinks', cols=2), 3)],
         [('② watching', '<p>was ＋ ～ing（過去進行形）。</p>'), ('② thinking', '<p>was thinking about ～「～について考えていた」。</p>')],
         'was・were のあとに動詞が来たら ～ing（していた）か 過去分詞（された）'),
        ('問2', '並べかえ（It is ～ for 人 to …）', [
            ('「英語を話すのは私には楽しい」<br>(1 fun　2 for　3 is　4 it　5 me　6 to　7 speak) English.　3番目と5番目は？', 4),
            ('「毎朝早く起きるのは彼にはむずかしい」<br>(1 difficult　2 for　3 him　4 is　5 it　6 to) get up early.　3番目と5番目は？', 4)],
         [('3番目 1 fun／5番目 5 me', '<p>It(4) is(3) <b>fun</b>(1) for(2) <b>me</b>(5) to(6) speak(7)。</p>'), ('3番目 1 difficult／5番目 3 him', '<p>It(5) is(4) <b>difficult</b>(1) for(2) <b>him</b>(3) to(6) get up …</p>')],
         '〈It is ＋ 形容詞 ＋ for ＋ 人 ＋ to ＋ 動詞〉の順'),
        ('問3', 'like ～ ＝「～のように」（好きの like ではない）', [
            ('<u>She sings like a bird.</u> の意味は？' + c4('彼女は鳥が好きだと歌う', '彼女は鳥のように歌う', cols=1), 3),
            ('<u>He talked to me like my father does.</u> の意味は？' + c4('彼は父がするように私に話した', '彼は父が好きだと私に話した', cols=1), 3)],
         [('②', '<p>動詞（sings）のあとの like は「～のように」。</p>'), ('①', '<p>like my father does ＝「父がするように」。</p>')],
         '動詞のあとの like ＋ 名詞・文 は「～のように」'),
        ('問4', '語の意味（前後の文から気持ちを考える）', [
            ('The music next door was so loud. I felt <u>upset</u>.<br>upset に近いのは？' + c4('angry', 'happy', 'sleepy', 'proud', cols=2), 3),
            ('I passed the test! I was <u>delighted</u>.<br>delighted に近いのは？' + c4('sad', 'very happy', 'tired', 'afraid', cols=2), 3)],
         [('① angry', '<p>うるさい → いらいら・腹が立つ。</p>'), ('② very happy', '<p>合格した → とてもうれしい。</p>')],
         '知らない単語は、前後の「原因」からプラスかマイナスかを決める'),
        ('問5', '下線部の意味は「主語」と「だれに」をまちがえない', [
            ('<u>The children didn\'t want to wake their mother.</u> の意味は？' + c4('子どもたちは母親を起こしたくなかった', '母親は子どもたちを起こしたくなかった', cols=1), 3),
            ('<u>The teacher wanted us to listen.</u> の意味は？' + c4('先生は私たちに聞いてほしかった', '私たちは先生に聞いてほしかった', cols=1), 3)],
         [('①', '<p>主語は The children。</p>'), ('①', '<p>主語は The teacher、聞くのは us。</p>')],
         '日本語の選択肢は「主語（だれが）」が入れかわったひっかけが多い'),
    ],
    BPRE=['<p>次の英文を読み、後の問いに答えなさい。</p>' + psg('\n\n'.join(e for e, j in P4), N4)],
    BPRE_ANS=[ptr(P4, N4)],
    B=[
        ('本文中の空欄（　㋐　）に入る最も適当なものを選びなさい。' + c4('look at', 'looking at', 'looked', 'looks at'), 3, '過去進行形', '②',
         [('was のあと', '<p>While I <b>was</b> ( ) my phone「スマートフォンを見ている間に」→ was ＋ <b class="r">looking at</b>。</p>')], ['was looked だと「見られていた」']),
        ('下線部㋑の（　　）内の語を次の日本語に合うように並べかえるとき、（　　）内で3番目と5番目にくるものの組み合わせを選びなさい。<br>「アナウンスを聞くのはおじいちゃんにはむずかしいよね。」' + c4('2－3', '2－6', '4－1', '1－6'), 4, '並べかえ（It is ～ for 人 to …）', '①',
         [('英語の順に', '<p>I know <b>it</b>(5) <b>is</b>(4) <b>hard</b>(2) <b>for</b>(1) <b>you</b>(3) <b>to</b>(6) <b>hear</b>(7) the announcements.</p>'),
          ('3番目と5番目', '<p>3番目 <b class="r">hard（2）</b>、5番目 <b class="r">you（3）</b> → 2－3。</p>')], ['I know のあとの it から数える']),
        ('下線部㋒の意味として最も適当なものを選びなさい。' + c4('若い男性は、先生が好きだと何度も言った。', '若い男性は、先生になるために授業をくり返した。', '若い男性は、授業で先生がするように何でもくり返した。', '若い男性は、好きな先生の授業について話した。', cols=1), 3, '下線部の意味', '③',
         [('like のはたらき', '<p>repeated everything <b>like a teacher does in class</b>「授業で先生がする<b>ように</b>」。like は「好き」ではない。</p>')], ['動詞のあとの like ＝ ～のように']),
        ('下線部㋓ annoyed に最も近い意味のものを選びなさい。' + c4('sad', 'glad', 'angry', 'tired'), 3, '語の意味', '③',
         [('前後の文', '<p>大きな声で話していた → 静かにするように言おうとした → いらいら ＝ <b class="r">angry</b> に近い。</p>')], ['glad（うれしい）は反対']),
        ('下線部㋔の意味として最も適当なものを選びなさい。' + c4('二人はまわりの人たちのじゃまをしたくなかった。', '二人はまわりの人たちに見られたくなかった。', 'まわりの人たちは二人に話しかけたかった。', 'まわりの人たちは二人のじゃまをしたくなかった。', cols=1), 3, '下線部の意味（主語に注意）', '④',
         [('They はだれ？', '<p>直前の文 the other people were so quiet → <b>They</b> ＝ ほかの人たち。the two ＝ 若い男性とおじいさん。→ <b class="r">④</b>。</p>')], ['① は主語と目的語が逆']),
        ('本文中の空欄（　㋕　）に入る最も適当なものを選びなさい。' + c4('You are his ears, too.', 'I am his ears, too.', 'He is your ears, too.', 'They are your ears, too.', cols=2), 3, '会話の空所', '①',
         [('だれがだれに言う？', '<p>若い男性が「わたし（筆者）」に言う。筆者は紙に書いておじいさんを助けた → 「<b class="r">あなたも</b>おじいちゃんの耳ですね」＝ You are his ears, too.</p>')], ['② I am は若い男性自身のこと（too が合わない）']),
        ('本文の内容と<b>一致しないもの</b>を1つ選びなさい。' + c4('The old man could not hear well.', 'The young man talked loudly because he wanted everyone to listen.', 'The other people on the train were quiet for the two.', 'The writer found the old man\'s ticket on the floor.', cols=1), 3, '一致しないもの', '②',
         [('1つずつ本文と比べる', ox([('①', 'おじいさんはよく聞こえなかった', '○', 'a hearing aid'), ('②', 'みんなに聞いてほしくて大声', '×', 'おじいさんの耳になるため'), ('③', 'まわりの人は二人のために静か', '○', '㋔'), ('④', '筆者が床で切符を見つけた', '○', 'I saw his ticket on the floor')]))], ['理由（なぜ大声？）を本文どおりに読む']),
    ])

# ============================ 大問5 ============================
P5 = [
    ('When people think of animals in Australia, they usually think of kangaroos or koalas. So it may be surprising to learn that rabbits have been a big problem there for a long time. In fact, ' + u('no other animal has caused as many problems for Australian farmers as the rabbit.', '㋐'),
     'オーストラリアの動物といえば、人々はふつうカンガルーやコアラを思いうかべる。だから、ウサギが長い間そこで大きな問題になってきたと知るとおどろくかもしれない。実は、㋐オーストラリアの農家にとって、ウサギほど多くの問題を起こした動物はほかにいない。'),
    ('In 1859, about 24 rabbits were brought from England to Australia. A farmer released them on his land ' + u('to hunt', '㋑') + ' them for fun. There were few animals that ate rabbits there, and rabbits can have babies several times a year. Because of this, their number grew very quickly.',
     '1859年、約24ひきのウサギがイギリスからオーストラリアに連れてこられた。ある農家が楽しみのために㋑狩りをしようと、自分の土地にウサギを放した。そこにはウサギを食べる動物がほとんどいなかったうえ、ウサギは1年に何回も子どもを産むことができる。このため、その数はとても速くふえた。'),
    ('Soon, rabbits were everywhere. They ate grass and young plants on farms, so farmers could not (　㋒　) enough vegetables. Sheep and cows also lost their food. Some experts say that ' + u('there (1 about　2 are now　3 rabbits　4 two hundred million　5 living　6 in) Australia.', '㋓'),
     'まもなく、ウサギはいたるところにいるようになった。ウサギは農場の草や若い植物を食べたので、農家は十分な野菜を（㋒育て）られなかった。ヒツジやウシもえさを失った。㋓現在オーストラリアにはおよそ2億ひきのウサギが生息していると言う専門家もいる。'),
    ('At first, when there were only a few rabbits, they did not cause (　㋔　) damage. Now, however, they damage farms and the land, and some small animals lose their homes. For these reasons, the Australian government wants to control their number. The rabbit story teaches us that bringing animals to a new place can change nature in a big way.',
     'はじめ、ウサギが少ししかいなかったころは、それほど（㋔多くの）害は起こさなかった。しかし今では、ウサギは農場や土地をあらし、すみかを失う小さな動物もいる。こうした理由で、オーストラリア政府はその数をおさえたいと考えている。ウサギの話は、動物を新しい場所に連れてくると自然が大きく変わることがあると教えてくれる。'),
]
N5 = [('farmer', '農家の人'), ('release', '放す'), ('hunt', '狩りをする'), ('expert', '専門家'), ('damage', '害（を与える）'), ('control', 'おさえる')]

D5 = mod(K, 5,
    SUB='本番 大問5（説明文：最上級の言いかえ・理由（日本語）・不定詞の用法・空所の動詞・並べかえ・much と many・理由（日本語））と同じ型',
    BSUB='大問5 全7問。時間のめやす 12分',
    A=[
        ('問1', '最上級の言いかえ（No other ～ as … as／比較級 than any other）', [
            ('<i>No other mountain in Japan is as high as Mt. Fuji.</i> に近い意味は？' + c4('Mt. Fuji is the highest mountain in Japan.', 'Mt. Fuji is not very high.', cols=1), 3),
            ('<i>Tom runs faster than any other student in his class.</i> に近い意味は？' + c4('Tom is the slowest runner in his class.', 'Tom is the fastest runner in his class.', cols=1), 3)],
         [('①', '<p>「富士山ほど高い山はない」＝ 一番高い。</p>'), ('②', '<p>「ほかのどの生徒よりも速い」＝ 一番速い。</p>')],
         'No other ～ as … as A ／ A ＋ 比較級 than any other ～ ＝ A が一番'),
        ('問2', '理由を表す Because of this・so の前を読む', [
            ('Lions eat zebras, so there are not many zebras there. ゼブラが少ない理由は？' + c4('ライオンに食べられるから', '食べ物がないから', cols=1), 3),
            ('It snowed a lot. Because of this, the trains stopped. 電車が止まった理由は？' + c4('雪がたくさんふったから', '事故があったから', cols=1), 3)],
         [('①', '<p>so の前が理由。</p>'), ('①', '<p>Because of this の this ＝ 前の文。</p>')],
         'Because of this・For these reasons の this・these は直前の文のこと'),
        ('問3', '不定詞の副詞的用法「～するために」', [
            ('She went to the library <u>to borrow</u> books. と同じ用法は？' + c4('I have nothing <u>to say</u>.', 'He came to Japan <u>to learn</u> judo.', 'It is easy <u>to swim</u>.', 'My plan is <u>to visit</u> Nara.', cols=1), 3),
            ('We got up early <u>to see</u> the sunrise. と同じ用法は？' + c4('I want <u>to see</u> it.', 'I bought a book <u>to read</u> on the train.', 'They saved money <u>to buy</u> a car.', 'To play soccer is fun.', cols=1), 3)],
         [('②', '<p>to borrow ＝「借りるために」。② to learn「学ぶために」。</p>'), ('③', '<p>to see ＝「見るために」。③ to buy「買うために」。</p>')],
         '動詞の文が終わったあとに to ～ で「～するために」'),
        ('問4', 'much（数えられない）と many（数えられる）', [
            ('There wasn\'t (　　) snow last winter.' + c4('many', 'much', 'few', 'a few', cols=2), 3),
            ('The storm didn\'t cause (　　) problems.' + c4('much', 'little', 'many', 'a little', cols=2), 3)],
         [('② much', '<p>snow は数えられない → much。</p>'), ('③ many', '<p>problems（複数）→ many。</p>')],
         'damage・water・snow・money → much、problems・cars → many'),
        ('問5', '並べかえ（there are ＋ 数 ＋ 名詞 ＋ ～ing）', [
            ('「池には約50ぴきの魚が泳いでいる」<br>There (1 about　2 are　3 fifty　4 fish　5 swimming) in the pond.　3番目と5番目は？', 4),
            ('「公園には何人かの子どもが遊んでいる」<br>There (1 are　2 children　3 in　4 playing　5 some) the park.　3番目と5番目は？', 4)],
         [('3番目 3 fifty／5番目 5 swimming', '<p>are(2) about(1) <b>fifty</b>(3) fish(4) <b>swimming</b>(5)。</p>'), ('3番目 2 children／5番目 3 in', '<p>are(1) some(5) <b>children</b>(2) playing(4) <b>in</b>(3) the park。</p>')],
         '〈There are ＋（about）数 ＋ 名詞 ＋ ～ing ＋ 場所〉'),
    ],
    BPRE=['<p>次の英文を読み、後の問いに答えなさい。</p>' + psg('\n\n'.join(e for e, j in P5), N5)],
    BPRE_ANS=[ptr(P5, N5)],
    B=[
        ('下線部㋐に最も近い意味の英文を選びなさい。' + c4('Kangaroos have caused more problems than rabbits.', 'Many animals have caused the same problems as rabbits.', 'Rabbits have caused the most problems for Australian farmers.', 'Rabbits have caused no problems for Australian farmers.', cols=1), 3, '最上級の言いかえ', '③',
         [('No other ～ as many … as A', '<p>「ウサギほど多くの問題を起こした動物はほかにいない」＝ ウサギが<b class="r">一番多くの問題</b>を起こした（the most problems）。</p>')], ['④ no problems は意味が反対']),
        ('ウサギの数がとても速くふえた理由として最も適当なものを選びなさい。' + c4('農家がウサギにえさをあげたから', 'ウサギを食べる動物がほとんどいなかったうえ、1年に何回も子どもを産むから', 'イギリスから毎年ウサギが運ばれたから', 'カンガルーがウサギを守ったから', cols=1), 3, '理由（日本語）', '②',
         [('Because of this の前', '<p>There were <b>few animals that ate rabbits</b> there, and rabbits can <b>have babies several times a year</b>. Because of this, their number grew very quickly.</p>')], ['③ 運ばれたのは1859年の1回']),
        ('下線部㋑ to hunt と同じ用法の不定詞を含む文を選びなさい。' + c4('I have a lot of work <u>to do</u> today.', 'Her dream is <u>to be</u> a vet.', 'It is important <u>to sleep</u> well.', 'Ken went to the shop <u>to buy</u> a cap.', cols=1), 3, '不定詞の用法', '④',
         [('㋑の用法', '<p>released them on his land <b>to hunt</b> them「狩りをする<b>ために</b>」→ 副詞的用法（目的）。</p>'),
          ('同じ形', '<p>④ to buy「買う<b>ために</b>」。①形容詞的 ②名詞的 ③名詞的（It is ～ to …）。</p>')], ['It is ～ to … は「～すること」']),
        ('本文中の空欄（　㋒　）に入る最も適当なものを選びなさい。' + c4('grow', 'sell', 'buy', 'eat'), 3, '空所の動詞', '①',
         [('前の文', '<p>ウサギが農場の草や若い植物を食べた → 農家は野菜を十分<b class="r">育て</b>られなかった（grow）。</p>')], ['sell・buy は「育つかどうか」と関係がない']),
        ('下線部㋓の（　　）内の語（句）を次の日本語に合うように並べかえるとき、（　　）内で3番目と5番目にくるものの組み合わせを選びなさい。<br>「現在オーストラリアにはおよそ2億ひきのウサギが生息している」' + c4('4－3', '4－5', '1－3', '3－5'), 4, '並べかえ（there are ＋ 数 ＋ 名詞 ＋ ～ing）', '②',
         [('英語の順に', '<p>there <b>are now</b>(2) <b>about</b>(1) <b>two hundred million</b>(4) <b>rabbits</b>(3) <b>living</b>(5) <b>in</b>(6) Australia.</p>'),
          ('3番目と5番目', '<p>3番目 <b class="r">two hundred million（4）</b>、5番目 <b class="r">living（5）</b> → 4－5。</p>')], ['about（およそ）は数の前']),
        ('本文中の空欄（　㋔　）に入る最も適当なものを選びなさい。' + c4('few', 'little', 'many', 'much'), 3, 'much と many', '④',
         [('後ろの名詞', '<p>damage（害）は数えられない名詞 → not … <b class="r">much</b> damage「それほど多くの害はない」。</p>')], ['many は problems など数えられる名詞']),
        ('オーストラリア政府がウサギの数をおさえたいと考えている理由として最も適当なものを選びなさい。' + c4('ウサギの肉を売りたいから', 'ウサギが農場や土地をあらし、小さな動物のすみかがなくなるから', 'カンガルーがウサギをこわがるから', 'ウサギがイギリスに帰りたがっているから', cols=1), 3, '理由（日本語）', '②',
         [('For these reasons の前', '<p>they <b>damage farms and the land</b>, and <b>some small animals lose their homes</b>. For these reasons, the Australian government wants to control their number.</p>')], ['For these reasons（こうした理由で）の前の文をまとめる']),
    ])
