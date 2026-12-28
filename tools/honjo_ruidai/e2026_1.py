# -*- coding: utf-8 -*-
"""本庄東 2026年度 第1回 英語 類題（大問1 長文・朝市／2 説明文・エッフェル塔／3 書きかえ／4 並べかえ／5 対話文／6 英作文）"""
from he import *   # noqa

# ============================ 大問1 ============================
P1 = [
    ('Many people say that they like spring or summer the best. I like cold winter mornings. They '
     '( A ) come for about three months, ' + 'but ' + '{q2}they are very special to me.{/}' + ' <u>(1) I didn\'t always think this way.</u> Like many other students, {q2}I hated getting up early on cold days.{/} Staying in bed was much better. But my idea changed when I went to a port town with my grandfather.',
     '春か夏がいちばん好きだと言う人が多い。私は寒い冬の朝が好きだ。それは3か月ほど（A しか）来ないが、私にとってはとても特別だ。(1) 私はいつもこのように考えていたわけではない。ほかの多くの生徒と同じように、寒い日に早く起きるのが大きらいだった。ふとんの中にいるほうがずっとよかった。でも、祖父と港町に行ったとき、私の考えは変わった。'),
    ('My winter homework was 〔　　〕. {q4}There was no basketball practice that Saturday, and my grandfather wasn\'t working.{/} <u>(2) Thanks to this situation,</u> we decided to visit the morning market in the port town. "I hope it isn\'t windy tomorrow," I said to him the night before.',
     '冬の宿題は〔終わって〕いた。その土曜日はバスケットボールの練習がなく、祖父も仕事がなかった。(2) この状況のおかげで、私たちは港町の朝市に行くことに決めた。「明日、風が強くないといいな」と、前の晩に私は祖父に言った。'),
    ('My grandfather is a cheerful man, and he was looking forward to walking around the market with me. ( B ) I entered junior high school, I have been busy with club activities. That Saturday was a typical January morning. White birds were flying 〔　　〕 the river. {q6}Walking from our house to the station usually takes 15 minutes, but my grandfather walks slowly, so it took us 20 that day. We waited for our train for eight minutes. The ride to the port town usually takes one hour and 25 minutes.{/} I promised my grandfather that I would not listen to music on the train. {q9}We talked about his school days, and I enjoyed it very much.{/}',
     '祖父は明るい人で、私と市場を歩くのを楽しみにしていた。中学校に入って（B 以来）、私は部活動でいそがしい。その土曜日は、よくある1月の朝だった。白い鳥が川の〔上を〕飛んでいた。家から駅まで歩くのはふつう15分かかるが、祖父はゆっくり歩くので、その日は20分かかった。私たちは電車を8分待った。港町までの電車はふつう1時間25分かかる。私は電車の中で音楽を聞かないと祖父に約束した。祖父の学校時代の話をして、とても楽しかった。'),
    ('A tall man with a large bag was sitting near us. {q5}He was very quiet.{/} An old woman got on the train, and he gave her his seat. {q5}He only said, "Please," in a small voice, and he didn\'t smile.{/} I thought that he was a shy person. ( C ) thirty minutes, he fell asleep.',
     '大きなかばんを持った背の高い男性が、私たちの近くにすわっていた。彼はとても静かだった。おばあさんが電車に乗ってくると、彼は席をゆずった。小さな声で「どうぞ」とだけ言って、笑わなかった。私は、彼は内気な人だと思った。30分（C 後）、彼はねむってしまった。'),
    ('"We\'re here. {q6}It\'s 9:35 now,"{/} my grandfather said. <u>(4) {q6}Our train left on time, but it arrived four minutes late.{/}</u> We got ( D ) the train and walked to the market.',
     '「着いたよ。今、9時35分だ」と祖父が言った。(4) 電車は時間どおりに出たが、4分おくれて着いた。私たちは電車を（D 降りて）、市場まで歩いた。'),
    ('"Good morning! Fresh fish! Come and look!" someone shouted. {q9}It was the man from the train!{/} {q5}His voice was loud, and he was laughing with his customers.{/} <u>(3) He was like a different person.</u> "People can change when they are doing the work they love," my grandfather said. I thought that was true of me, too. I am quiet in class, but I talk a lot when I play basketball.',
     '「おはよう！　新鮮な魚だよ！　見ていって！」とだれかがさけんだ。それは電車のあの男性だった！　声は大きく、お客さんたちと笑っていた。(3) 彼は別人のようだった。「好きな仕事をしているとき、人は変われるんだよ」と祖父が言った。それは私にも言えることだと思った。私は授業中は静かだが、バスケットボールをするときはたくさん話す。'),
    ('After that, we walked 〔　　〕 an old bridge and found a small restaurant by the sea. We ordered rice with fish on it. "<u>(5) ( I ／ fish ／ never ／ such ／ eaten ／ have ／ fresh ),</u>" I said. There was no wind, and the sea was very quiet. {q8}It looked like a big mirror.{/} I felt like I could 〔 (6) 〕.',
     'その後、私たちは古い橋を〔わたって〕歩き、海のそばの小さなレストランを見つけた。魚がのったご飯を注文した。「(5) こんなに新鮮な魚は食べたことがない」と私は言った。風がなく、海はとても静かだった。それは大きな鏡のように見えた。私は〔(6) そこに自分の顔を見る〕ことができそうな気がした。'),
    ('"I\'m glad we got up early," I said. My grandfather smiled and answered, "Good things are waiting for people who open the door." His words made me want to try new things. That cold morning became one of my best memories.',
     '「早起きしてよかった」と私は言った。祖父はほほえんで、「いいことは、ドアを開ける人を待っているんだよ」と答えた。祖父の言葉で、私は新しいことをやってみたくなった。あの寒い朝は、いちばんの思い出の1つになった。'),
]
strip = lambda s: re.sub(r'\{[^}]*\}', '', s)
mark = lambda s: re.sub(r'\{q\d?\}', '<span style="background:#FFF6B3">', s).replace('{/}', '</span>')
N1 = [('port town', '港町'), ('shout', 'さけぶ'), ('customer', '客')]

D1 = SHEET('本番 大問1（長文読解 9問）と同じ型', '大問1 全9問。時間のめやす 18分',
    title='長文読解（祖父と朝市へ）　語の組み合わせ・指すもの・共通の1語・時刻の計算・並べかえ・内容一致',
    A=[
        TY('空所の語（つなぐ語・前置詞）', '後ろの形と意味で決める。since ～ ＝ ～して以来、get off ＝ 降りる',
           X('(　　) I joined the tennis club, I have been busy every day.', opts=['Since', 'Until', 'Unless', 'Before'],
             body='<p>後ろに have been busy（ずっといそがしい）→「～して<b>以来</b>」＝ Since。</p>', en='Since I joined the tennis club, I have been busy every day.', ja='テニス部に入って以来、私は毎日いそがしい。'),
           X('We got (　　) the bus and walked to the museum.', opts=['off', 'at', 'by', 'for'],
             body='<p>そのあと歩いた → バスを<b>降りた</b>＝ got off。（乗る＝ get on）</p>', en='We got off the bus and walked to the museum.', ja='私たちはバスを降りて、博物館まで歩いた。')),
        TY('this ～ が指すもの（すぐ前の文）', 'this way・this situation ＝ すぐ前の文の内容。まず前の1〜2文を読む',
           X('<i>Now I think math is fun. But I didn\'t always think <u>this way</u>.</i><br>この文からわかることは？', opts=['前は、数学を楽しいと思っていなかった。', '前から、数学がずっと好きだった。', '今は、数学がきらいだ。', '数学のテストで満点をとった。'], cols=1,
             body='<p>this way ＝「数学は楽しい」という考え。didn\'t always ＝ いつもそうだったわけではない → <b>前はちがった</b>。</p>'),
           X('<i>It was raining, and our baseball game was stopped. In <u>this situation</u>, we played cards in the classroom.</i><br>this situation の内容は？', opts=['雨で野球の試合が止まったこと', '教室でトランプをしたこと', '野球の試合に勝ったこと', '教室がせまかったこと'], cols=1,
             body='<p>すぐ前の文 It was raining, and our baseball game was stopped. がそのまま答え。</p>')),
        TY('3つの文に共通して入る1語', '前置詞・副詞は「もとのイメージ」で考える。1つの文だけで決めず、3つとも入れて確かめる',
           X('What time do you get (　　)?<br>Please look (　　) the word in a dictionary.<br>Stand (　　), everyone.', 'up',
             '<p>up ＝「上へ」。get up 起きる／look up（辞書で）調べる／stand up 立ち上がる。</p>'),
           X('She is good (　　) math.<br>Look (　　) this picture.<br>I got home (　　) six.', 'at',
             '<p>at ＝「1つの点」。be good at ～ ～が得意／look at ～ ～を見る／at six 6時に。</p>')),
        TY('時刻の計算（着いた時刻からもどす）', '使う数字に線を引く。「ふだん（usually）」の時間は使わない',
           X('<i>I walked to the library. It usually takes 10 minutes, but it took 15 today. I got there at 10:05.</i><br>家を出た時刻は？', opts=['9時50分', '9時55分', '10時15分', '10時20分'],
             body='<p>今日かかったのは <b>15分</b>。10時05分 − 15分 ＝ <b class="r">9時50分</b>。10分はふだんの時間なので使わない。</p>'),
           X('<i>We waited for the bus for 6 minutes. The bus ride was 30 minutes, and we arrived at 8:40.</i><br>バス停に着いた時刻は？', opts=['8時04分', '8時10分', '8時16分', '8時34分'],
             body='<p>8時40分 − 30分（バス）＝ 8時10分、8時10分 − 6分（待つ）＝ <b class="r">8時04分</b>。</p>')),
        TY('並べかえ：have never ＋ 過去分詞 ／ such ＋ 形容詞 ＋ 名詞', '〈have never ＋ 過去分詞〉→〈such ＋（a）＋ 形容詞 ＋ 名詞〉の順',
           RO('「こんなにおもしろい本は読んだことがない」', 'I|have|never|read~レッド|such|an|interesting', 'book.', '「一度も読んだことがない」＝ have never read。そのあとに such an interesting book。', nth=5),
           RO('「こんなに大きい犬は見たことがない」', 'I|have|never|seen|such a|big|dog', '.', 'such a ＋ big ＋ dog（こんなに大きい犬）。', nth=5)),
        TY('内容と合うものをえらぶ（人・時・反対に注意）', '「だれが」「いつ」「～ない」を本文と1つずつくらべる',
           X('<i>Emi said to her father, "You should rest today."</i><br>合うものは？', opts=['Emi told her father to take a rest.', 'Emi\'s father told her to take a rest.'], cols=1,
             body='<p>言ったのは <b>Emi</b>。もう1つは「言った人」が反対。</p>'),
           X('<i>I promised my mother that I would not buy a new game.</i><br>合うものは？', opts=['The writer said, "I won\'t buy a new game."', 'The writer said, "I will buy a new game."'], cols=1,
             body='<p>would <b>not</b> buy ＝ 買わないと約束した。not を見落とさない。</p>')),
    ],
    pre=['<p>次の英文を読んで、あとの問いに答えなさい。</p>'] + PS([(strip(e), j) for e, j in P1], N1, per=5),
    pre_ans=PA([(mark(e), j) for e, j in P1]),
    B=[
        X('文中（ A ）〜（ D ）に入る語の組み合わせとして最も適切なものを1つ選びなさい。', ttl='語の組み合わせ', cols=2, opts=[
            ('A. only　B. Since　C. After　D. off', 'only ／ Since ／ After ／ off', '4つとも合う'),
            ('A. always　B. Until　C. Later　D. out', 'always ／ Until ／ Later ／ out', 'Later は thirty minutes の前に置けない（thirty minutes later の形）'),
            ('A. never　B. Since　C. Before　D. from', 'never ／ Since ／ Before ／ from', 'never come ＝ 決して来ない（反対の意味）'),
            ('A. just　B. Until　C. About　D. to', 'just ／ Until ／ About ／ to', 'got to the train ＝ 電車に着いた。このあと市場へ歩くので「降りた」が正しい')],
          steps=[('決めやすい（ D ）から', '<p>電車を<b>降りて</b>市場へ歩いた → got <b class="r">off</b> the train。これで1つに決まる。</p>'),
                 ('ほかの3つを確かめる', '<p>（ B ）have been busy →「入って<b>以来</b>」Since ／（ C ）「30分<b>後</b>」After ／（ A ）「3か月<b>しか</b>」only。</p>')],
          miss=['4つを順番に全部考えなくてよい。わかる所から選択肢を消す']),
        X('下線部(1)の表す意味として最も適切なものを1つ選びなさい。', ttl='下線部の意味（this way）', opts=[
            ('筆者は、寒い冬の朝を特別だと思っていなかった。', '冬の朝を特別だと思っていなかった', 'すぐ後ろの I hated getting up early on cold days と合う'),
            ('筆者は、冬は短すぎると思っていた。', '冬は短すぎると思っていた', '本文にない'),
            ('筆者は、春と夏がきらいだった。', '春と夏がきらいだった', '本文にない'),
            ('筆者は、祖父が早起きする理由がわからなかった。', '祖父の早起きのわけがわからなかった', '本文にない')],
          steps=[('this way ＝ すぐ前の文', '<p>「寒い冬の朝は特別だ」という考え。</p>'), ('didn\'t always ＝ いつもそうだったわけではない', '<p>→ 前は「特別だ」と思っていなかった。</p>')],
          miss=['didn\'t always を「いつも～ない」と訳さない']),
        X('文中3か所の〔　　〕に共通して入る1語を、小文字で書きなさい。', 'over', ttl='共通して入る1語',
          body=tbl([['本文', 'over の意味'], ['My homework was 〔over〕.', '終わって'], ['Birds were flying 〔over〕 the river.', '～の上を'], ['We walked 〔over〕 an old bridge.', '～をわたって（こえて）']]),
          miss=['across は「橋をわたる」には使えるが、was across では「終わった」にならない']),
        X('下線部(2)について、次の質問の答えとして最も適切なものを1つ選びなさい。<br>What situation are the writer and the grandfather thankful for?', ttl='this situation の内容', opts=[
            ('Both of them were free on Saturday.', '2人とも土曜日にひまだった', 'no basketball practice ／ wasn\'t working'),
            ('Their house was close to the port town.', '家が港町に近かった', '電車で1時間25分かかる'),
            ('The writer didn\'t have any homework that winter.', 'その冬は宿題がなかった', '宿題はあった（もう終わった）'),
            ('The writer\'s basketball team won a game.', 'バスケットボールのチームが勝った', '本文にない')],
          steps=[('すぐ前の文を読む', '<p>「私は練習がない」＋「祖父は仕事がない」＝ <b>2人とも時間がある</b>。</p>')]),
        X('下線部(3)の表す意味として最も適切なものを1つ選びなさい。', ttl='like a different person の意味', opts=[
            ('その男性は、電車の中と市場でようすがちがっていた。', '電車の中と市場でようすがちがった', '静か・小さい声 → 大きい声・笑っている'),
            ('市場の男性は、電車の男性の兄弟だった。', '兄弟だった', 'It was the man from the train!（同じ人）'),
            ('その男性は、市場でも静かだった。', '市場でも静かだった', 'His voice was loud（反対）'),
            ('その男性は、筆者の祖父によく似ていた。', '祖父に似ていた', '本文にない')],
          steps=[('前と後をくらべる', tbl([['', 'ようす'], ['電車の中', 'quiet ／ in a small voice ／ didn\'t smile'], ['市場', 'loud ／ laughing with his customers']]))]),
        X('下線部(4)について、筆者と祖父が家を出たのは何時何分ですか。', ttl='時刻の計算', opts=['7時38分', '7時42分', '7時43分', '7時46分'],
          steps=[('使う数字をひろう', '<p>着いた 9時35分 ／ おくれ 4分 ／ 電車 1時間25分 ／ 待つ 8分 ／ 歩く <b>20分</b>（この日）</p>'),
                 ('着いた時刻からもどす', '<p>9時35分 − 4分 ＝ 9時31分（着く予定の時刻）<br>9時31分 − 1時間25分 ＝ 8時06分（電車が出た）<br>8時06分 − 8分 ＝ 7時58分（駅に着いた）<br>7時58分 − 20分 ＝ <b class="r">7時38分</b>（家を出た）</p>')],
          miss=['15分は「ふだん」の時間 → 7時43分になってしまう', '4分のおくれを忘れると 7時42分']),
        X('下線部(5)の（　）内の語を並べかえて「こんなに新鮮な魚は食べたことがない」という文を作り、<b>4番目</b>にくる語を書きなさい。', 'eaten', ttl='並べかえ（have never ／ such）',
          steps=[('have never ＋ 過去分詞', '<p>「一度も食べたことがない」＝ have never eaten。</p>'), ('such ＋ 形容詞 ＋ 名詞', '<p>「こんなに新鮮な魚」＝ such fresh fish。</p>')],
          en='I(1) have(2) never(3) <b class="r">eaten</b>(4) such(5) fresh(6) fish(7).', miss=['全部並べてから番号を数える。ここでは I が1番目']),
        X('文中〔 (6) 〕に入る最も適切なものを1つ選びなさい。', ttl='空所に入る内容', opts=[
            ('see my face in it', 'そこに自分の顔を見る', 'It looked like a big mirror.（大きな鏡のよう）'),
            ('eat it for lunch', '昼食にそれを食べる', '鏡とつながらない'),
            ('hear its loud voice', 'その大きな声を聞く', '海はとても静かだった'),
            ('carry it to my house', 'それを家に運ぶ', '本文にない')],
          steps=[('すぐ前の文とつなぐ', '<p>海が<b>鏡</b>のように見えた → 鏡でできることは「自分の顔を見る」。</p>')]),
        X('本文の内容と一致するものを<b>2つ</b>選びなさい。', ttl='内容一致（2つ）', k=2, cols=1, opts=[
            ('The writer enjoyed talking with the grandfather on the train.', '電車で祖父と話すのを楽しんだ', 'We talked about his school days, and I enjoyed it'),
            ('The quiet man on the train was selling fish at the market.', '電車の静かな男性は市場で魚を売っていた', '"Fresh fish!" … It was the man from the train!'),
            ('The writer has liked winter mornings since childhood.', '小さいころから冬の朝が好きだ', 'I hated getting up early on cold days'),
            ('The writer promised to listen to music with the grandfather.', '祖父と音楽を聞くと約束した', 'would <b>not</b> listen to music'),
            ('It was very windy by the sea, so they couldn\'t eat outside.', '海のそばは風が強かった', 'There was no wind'),
            ('The writer talks a lot in class but is quiet during basketball.', '授業中はよく話し、バスケでは静かだ', '反対（授業中は静か）'),
            ('The writer said that good things wait for people who open the door.', '筆者が「いいことはドアを開ける人を待つ」と言った', '言ったのは祖父')],
          miss=['「ドアを開ける人」の言葉は本文にあるが、言った人がちがう']),
    ])

# ============================ 大問2 ============================
P2 = [
    ('The Eiffel Tower is a symbol of Paris, and {q}people all over the world know it.{/} {q}It stands near a river called the Seine.{/} {q}Many visitors go up the tower{/} to see the beautiful city from above.',
     'エッフェル塔はパリのシンボルで、世界中の人が知っている。それはセーヌ川という川の近くに立っている。多くの観光客が塔にのぼって、上から美しい街を見る。'),
    ('The tower was built for a big event in 1889. {q}It took about two years to build it.{/} At first, {q}many artists in Paris didn\'t like it{/} because they thought it was not beautiful. {q}The tower was going to stand there for only 20 years.{/} However, it became useful for sending radio signals, so people decided to keep it.',
     'その塔は1889年の大きなイベントのために建てられた。建てるのに約2年かかった。はじめ、パリの多くの芸術家はそれを美しくないと思い、好きではなかった。塔はそこに20年だけ立っている予定だった。しかし、電波を送るのに役立つようになったので、人々は残すことに決めた。'),
    ('The height of the tower changes for an interesting reason. {q}It is made of iron,{/} and iron gets bigger when it is hot. So, {q}the tower can be about 15 centimeters taller in summer than in winter.{/} The tower is 330 meters tall today. {q}That is almost the same as Tokyo Tower.{/}',
     '塔の高さは、おもしろい理由で変わる。塔は鉄でできていて、鉄は熱くなると大きくなる。だから、塔は冬より夏のほうが15センチメートルほど高くなることがある。今、塔の高さは330メートルだ。それは東京タワーとほとんど同じだ。'),
    ('{q}The tower is painted about every seven years.{/} Workers use 60 tons of paint, and {q}they paint it by hand.{/} {q}More than six million people visit the tower every year.{/} There are elevators, but {q}you can also walk up the stairs to the second floor. You need a ticket for both.{/}',
     '塔は約7年ごとにぬりかえられる。作業員は60トンのペンキを使い、手でぬる。毎年600万人より多くの人が塔を訪れる。エレベーターがあるが、2階まで階段で上がることもできる。どちらもチケットが必要だ。'),
]
D2 = SHEET('本番 大問2（説明文を読んで、文の続きをえらぶ 4問）と同じ型', '大問2 全4問。時間のめやす 8分',
    title='長文読解（エッフェル塔）　文の続きをえらぶ・書かれていないもの・くらべる文・数字',
    A=[
        TY('本文の言葉 → 選択肢の言葉（言いかえ）', '同じ内容が、ちがう言葉で書かれているものが答え。all・only が入った文はうたがう',
           X('<i>The museum is next to the station.</i><br>The museum …', opts=['is close to the station.', 'is far from the station.', 'is the only museum in the city.', 'is used as a station.'], cols=1,
             body='<p>next to ～（～のとなり）＝ close to ～（～に近い）。only（ただ1つ）は書いていない。</p>', en='The museum is close~クロウス to the station.', ja='その博物館は駅に近い。'),
           X('<i>This song is loved not only in Japan but also in other countries.</i><br>This song …', opts=['is popular in many countries.', 'is loved only in Japan.', 'is not popular in Japan.', 'was made in other countries.'], cols=1,
             body='<p>not only A but also B ＝ AだけでなくBも → 多くの国で人気。</p>', en='This song is popular in many countries.', ja='この歌は多くの国で人気がある。')),
        TY('本文に書かれて「いない」もの（NOT）', 'NOT に○をつける。書いてあるものを消して、残ったものが答え',
           X('<i>Ken was born in Osaka in 2010. He has a sister.</i><br>The story did NOT say', opts=['Ken lives in Osaka now.', 'Ken has a sister.', 'Ken was born in 2010.'], cols=1,
             body='<p>大阪で<b>生まれた</b>とは書いてあるが、「今、住んでいる」とは書いていない。</p>'),
           X('<i>This bridge was made of wood in 1950. It is 40 meters long.</i><br>The story did NOT say', opts=['Many cars use the bridge every day.', 'The bridge was made in 1950.', 'The bridge is 40 meters long.'], cols=1,
             body='<p>車のことはどこにも書いていない。年と長さは本文どおり。</p>')),
        TY('くらべる文（the same as ／ taller than）', 'the same as ＝ 同じ、～er than ＝ より～、as … as ＝ 同じくらい',
           X('<i>My brother is as tall as our father.</i><br>合うものは？', opts=['My brother and our father are the same height.', 'My brother is much taller than our father.'], cols=1,
             body='<p>as tall as ＝ 同じ高さ。</p>'),
           X('<i>This bag is heavier than that one.</i><br>合うものは？', opts=['That bag is lighter than this one.', 'That bag is as heavy as this one.'], cols=1,
             body='<p>「これはあれより重い」＝「あれはこれより<b>軽い</b>（lighter）」。</p>')),
        TY('数字の読み取り（million・every ～）', 'million ＝ 100万（1,000,000）。every five years ＝ 5年ごとに',
           X('<i>About two million people live in this city.</i><br>この市の人口は？', opts=['約200万人', '約20万人', '約2,000万人', '約2万人'],
             body='<p>1 million ＝ 100万 → two million ＝ <b class="r">200万</b>。</p>'),
           X('<i>The festival is held every four years.</i><br>祭りが開かれるのは？', opts=['4年に1回', '1年に4回', '4年間ずっと', '4月に1回'],
             body='<p>every four years ＝ 4年ごとに。1年に4回なら four times a year。</p>')),
    ],
    pre=['<p>次の英文を読み、(1)〜(4)の英文に続く最も適切なものを、それぞれ1つ選びなさい。</p>'] + PS([(strip(e), j) for e, j in P2], [('Eiffel Tower', 'エッフェル塔'), ('signal', '信号・電波'), ('iron', '鉄'), ('ton', 'トン')]),
    pre_ans=PA([(mark(e), j) for e, j in P2]), lab='(%d)',
    B=[
        X('The Eiffel Tower', ttl='どこにあるか', cols=1, opts=[
            ('stands near a river in Paris.', 'パリの川の近くに立っている', 'It stands near a river called the Seine.'),
            ('is known only to people in France.', 'フランスの人だけに知られている', 'people all over the world know it（反対）'),
            ('is too old for visitors to go up.', '古すぎて観光客はのぼれない', 'Many visitors go up the tower（反対）'),
            ('was built in the river in Paris.', '川の中に建てられた', '川の<b>近く</b>（near）')], miss=['only・too … to ～ のような強い言葉は、本文とくらべて確かめる']),
        X('The story did NOT say', ttl='書かれていないもの', cols=1, NOT=True, opts=[
            ('artists in Paris built the tower for the event.', 'パリの芸術家たちが塔を建てた', '<b>書いていない</b>。芸術家は「好きではなかった」人たち'),
            ('about two years were needed to build the tower.', '建てるのに約2年必要だった', 'It took about two years'),
            ('some people did not like the tower at first.', 'はじめ、塔が好きではない人がいた', 'many artists … didn\'t like it'),
            ('there was a plan to use the tower for 20 years.', '20年使う予定だった', 'was going to stand there for only 20 years')], miss=['「合うもの」をえらぶ問題だと思いこまない。NOT に○']),
        X('The tower', ttl='高さと材料', cols=1, opts=[
            ('is a little taller in summer than in winter.', '冬より夏のほうが少し高い', 'about 15 centimeters taller in summer'),
            ('gets bigger when the weather is cold.', '寒いと大きくなる', 'iron gets bigger when it is <b>hot</b>（反対）'),
            ('is made of both iron and wood.', '鉄と木でできている', 'made of iron（木は書いていない）'),
            ('is much taller than Tokyo Tower.', '東京タワーよりずっと高い', 'almost the same（ほとんど同じ）')]),
        X('According to the passage,', ttl='数字・きまり', cols=1, opts=[
            ('people who use the stairs need a ticket.', '階段を使う人もチケットが必要だ', 'You need a ticket for both.（エレベーターも階段も）'),
            ('about 600,000 people visit the tower every year.', '毎年約60万人が訪れる', 'six million ＝ <b>600万</b>'),
            ('the tower is painted seven times a year.', '1年に7回ぬられる', 'every seven years ＝ 7年ごと'),
            ('machines are used to paint the tower.', '機械でぬる', 'by hand（手で）')], miss=['every seven years（7年ごと）と seven times a year（1年に7回）をとりちがえない']),
    ])

# ============================ 大問3 ============================
def W(a, b, ans, body, en, ja, ttl='', **k):
    return X('%s<br>%s' % (a, b), ans, body, en=en, ja=ja, ttl=ttl, h=2, **k)


D3 = SHEET('本番 大問3（ほぼ同じ意味の文にする 4問）と同じ型', '大問3 全4問。時間のめやす 4分',
    title='書きかえ（nothing to ～・動詞→人を表す名詞・疑問詞の文→名詞・数える）',
    A=[
        TY('nothing to ～（～するものが何もない）', 'don\'t have any ～ ＝ have nothing to ＋ 動詞の原形',
           W('He didn\'t have any food.', 'He had nothing to (　　　).', 'eat', '<p>食べ物がなかった ＝「<b>食べる</b>ものが何もなかった」。</p>', 'He had nothing to eat.', '彼は食べるものが何もなかった。'),
           W('I don\'t have any plans today.', 'I have nothing to (　　　) today.', 'do', '<p>予定がない ＝「<b>する</b>ことが何もない」。</p>', 'I have nothing to do today.', '今日はすることが何もない。')),
        TY('動詞 → 人を表す名詞（～er・～ist）', 'a・our・a good などの後ろは名詞。teach → teacher、play the piano → pianist',
           W('My uncle drives a bus.', 'My uncle is a bus (　　　).', 'driver', '<p>drive（運転する）→ driv<b>er</b>（運転手）。</p>', 'My uncle is a bus driver.', '私のおじはバスの運転手だ。'),
           W('Ms. Sato plays the piano very well.', 'Ms. Sato is a very good (　　　).', 'pianist', '<p>「ピアノをとても上手にひく」＝「とても上手な<b>ピアニスト</b>」。</p>', 'Ms. Sato is a very good pianist.', '佐藤さんはとても上手なピアニストだ。')),
        TY('疑問詞の文 → 名詞1語', '住んでいる所 → address、よび名 → name、生まれた日 → birthday',
           W('Do you know where Ken lives?', 'Do you know Ken\'s (　　　)?', 'address', '<p>「どこに住んでいるか」＝ <b>住所</b>。つづりは d が2つ、s が2つ。</p>', "Do you know Ken's address?", 'ケンの住所を知っていますか。'),
           W('I don\'t know what that girl is called.', 'I don\'t know that girl\'s (　　　).', 'name', '<p>「何とよばれているか」＝ <b>名前</b>。</p>', "I don't know that girl's name.", '私はあの女の子の名前を知らない。')),
        TY('数えて1語にまとめる', '並んでいるものを数える。まとめる名詞（複数形）が問われることもある',
           W('She visited Kyoto, Nara and Osaka.', 'She visited (　　　) cities.', 'three', '<p>京都・奈良・大阪 → <b>3つ</b>の市。</p>', 'She visited three cities.', '彼女は3つの市を訪れた。'),
           W('I like red, blue and green.', 'I like three (　　　).', 'colors', '<p>赤・青・緑をまとめると「<b>色</b>」。three の後ろなので複数形 colors。</p>', 'I like three colors.', '私は3つの色が好きだ。')),
    ],
    pre=['<p>次の各組の英文がほぼ同じ意味になるように、（　）に入る最も適切な1語を書きなさい。</p>'], lab='(%d)',
    B=[
        W('I don\'t have any water or juice.', 'I have nothing to (　　　).', 'drink', '', 'I have nothing to drink.', '飲むものが何もない。', 'nothing to ～',
          steps=[('同じ所を見つける', '<p>don\'t have any ～ ＝ have nothing（何も持っていない）。</p>'), ('何をするためのもの？', '<p>水・ジュースは<b>飲む</b>もの → to ＋ 動詞の原形 <b class="r">drink</b>。</p>')], miss=['drinking・drinks にしない（to の後ろは原形）']),
        W('Mr. Brown wrote this famous book.', 'Mr. Brown is the (　　　) of this famous book.', 'writer（author でも正解）', '', 'Mr. Brown is the writer of this famous book.', 'ブラウンさんは、この有名な本の作者だ。', '動詞 → 人を表す名詞',
          steps=[('the ～ of … の間は名詞', '<p>write（書く）→ 書く<b>人</b> ＝ <b class="r">writer</b>。</p>')], miss=['× writter（t は1つ）']),
        W('Do you know when the school festival will be held?', 'Do you know the (　　　) of the school festival?', 'date', '', 'Do you know the date of the school festival?', '文化祭の日づけを知っていますか。', '疑問詞の文 → 名詞',
          steps=[('when ～ を名詞にする', '<p>「いつ開かれるか」＝ <b>日づけ</b> → <b class="r">date</b>。</p>')], miss=['birthday は「生まれた日」。ここでは使えない']),
        W('My brother plays soccer, tennis and basketball.', 'My brother plays three (　　　).', 'sports', '', 'My brother plays three sports.', '兄は3つのスポーツをする。', '数えてまとめる',
          steps=[('3つをまとめる言葉', '<p>サッカー・テニス・バスケットボール ＝ <b>スポーツ</b>。three の後ろなので複数形 <b class="r">sports</b>。</p>')], miss=['× sport（s を忘れない）']),
    ])

# ============================ 大問4 ============================
D4 = SHEET('本番 大問4（並べかえ 4問・4番目の記号を答える）と同じ型', '大問4 全4問。時間のめやす 6分',
    title='並べかえ（Tell me who ～・may・What a ～!・名詞＋主語＋動詞）',
    A=[
        TY('who ＋ 動詞 ～（だれが～したのか）', '「だれが～したか」は who のすぐ後ろに動詞。Who did … にしない',
           RO('「誰がこの窓を割ったのか私に教えて」', 'Tell|me|who|broke|this', 'window.', 'お願い（命令文）→ Tell me から。「誰が割ったか」＝ who broke。', nth=3),
           RO('「誰がこの手紙を書いたか知っていますか」', 'Do you|know|who|wrote|this', 'letter?', 'Do you know のあとに who wrote ～（だれが書いたか）。', nth=4)),
        TY('may ＋ 動詞の原形（～してもよい）', '「～してもいいです」＝ 主語 ＋ may ＋ 動詞の原形',
           RO('「あなたはもう家に帰ってもいいです」', 'You|may|go|home', 'now.', '主語 You → may → go（原形）。home に to はつけない。', nth=3),
           RO('「あなたはこの箱を開けてもいいです」', 'You|may|open|this|box', '.', 'may open（開けてもよい）→ this box。', nth=4)),
        TY('What a ＋ 形容詞 ＋ 名詞 ＋ 主語 ＋ 動詞!', '「なんて～な…でしょう」。最後は〈主語 ＋ 動詞〉の順（疑問文にしない）',
           RO('「これはなんて高い木なんでしょう」', 'What|a|tall|tree|this|is', '!', 'What a tall tree までが「なんて高い木」。そのあと this is。', nth=5),
           RO('「あれはなんておもしろい映画なんでしょう」', 'What|an|interesting|movie|that|is', '!', 'interesting は母音で始まるので an。', nth=4)),
        TY('名詞 ＋ 主語 ＋ 動詞（後ろから説明）', '「〇〇が～した△△」＝ △△ ＋ 〇〇 ＋ ～した。文の中心（is・was）は最後のほう',
           RO('「彼女がきのう作ったケーキはおいしかった」', 'The cake|she|made|yesterday|was', 'delicious.', '中心は「ケーキは おいしかった」。「彼女がきのう作った」を the cake の後ろに置く。', nth=4),
           RO('「私が駅で会った男性は親切だった」', 'The man|I|met|at the station|was', 'kind.', 'The man ← I met at the station（私が駅で会った）。', nth=5)),
    ],
    pre=['<p>次の日本文に合うように（　）内の語句を並べかえ、<b>4番目</b>にくる語句の記号を書きなさい。ただし、文頭にくる語も小文字になっています。</p>'], lab='(%d)',
    B=[
        RO('誰がこのケーキを作ったのか私に教えて。', 'Tell|me|who|made|this', 'cake.', ttl='Tell me who ～', seed=2, steps=[('お願いの文は動詞から', '<p>「私に教えて」＝ Tell me。</p>'), ('「誰が作ったのか」', '<p>who ＋ 動詞 → who <b class="r">made</b> → this cake。</p>')], miss=['Who made this cake を先に置かない（日本語の順のまま並べない）']),
        RO('あなたたちはこれらのクッキーを食べてもいいです。', 'You|may|eat|these|cookies', '.', ttl='may ＋ 動詞の原形', steps=[('主語 ＋ may ＋ 原形', '<p>You may eat（食べてもよい）。</p>'), ('何を？', '<p>これらのクッキー ＝ <b class="r">these</b> cookies。</p>')], miss=['May you ～? は疑問文の形。最後が「.」なので You may ～']),
        RO('あれはなんてかわいいネコなんでしょう。', 'What|a|cute|cat|that|is', '!', ttl='What a ～!', steps=[('What a ＋ 形容詞 ＋ 名詞', '<p>What a cute <b class="r">cat</b>（なんてかわいいネコ）。</p>'), ('最後に 主語 ＋ 動詞', '<p>that is（あれは～です）。</p>')], miss=['is that の順にしない']),
        RO('彼が京都でとった写真はとても美しい。', 'The pictures|he|took|in Kyoto|are|very beautiful', '.', ttl='名詞 ＋ 主語 ＋ 動詞', steps=[('文の中心を決める', '<p>「写真は とても美しい」＝ The pictures … are very beautiful。</p>'), ('「彼が京都でとった」を後ろに', '<p>The pictures ← he took <b class="r">in Kyoto</b>（which・that が省略）。</p>')], miss=['He took the pictures … と始めると are が余る']),
    ])

# ============================ 大問5 ============================
G5 = ['Not at all', 'That\'s too bad', 'I\'m sorry, I can\'t', 'Of course', 'It can\'t be helped', 'You\'re welcome', 'I\'d be happy to', 'Long time no see']
J5 = ['まったく～ない', 'それは大変だね（お気の毒に）', 'ごめん、できない', 'もちろん', 'しかたがない', 'どういたしまして', 'よろこんで（するよ）', '久しぶり']
L5 = [
    ('Emi', 'Hi, Ken. Why are you carrying two big bags?', 'こんにちは、ケン。なぜ大きなかばんを2つ運んでいるの？'),
    ('Ken', 'Our class will sing at the music festival tomorrow. Our shirts are in these bags. Kana was going to carry them with me, but she has a bad cold.', '明日、ぼくたちのクラスは音楽祭で歌うんだ。このかばんの中にぼくたちのシャツが入っている。カナがいっしょに運ぶはずだったけど、ひどいかぜをひいているんだ。'),
    ('Emi', '( 1 ). I hope she will get well soon.', '（それは大変だね）。早くよくなるといいね。'),
    ('Ken', 'Me, too. These bags are really heavy. Will you help me?', 'ぼくもそう思う。このかばんは本当に重いんだ。手伝ってくれる？'),
    ('Emi', '( 2 ). Which bag should I take?', '（よろこんで）。どちらのかばんを持てばいい？'),
    ('Ken', 'The blue one, please. Thank you so much. I want to get to the hall by five. Do you think we can do that?', '青いほうをお願い。本当にありがとう。5時までにホールに着きたいんだ。できると思う？'),
    ('Emi', '( 3 ). It\'s only four now, and the hall is just ten minutes from here.', '（もちろん）。まだ4時だし、ホールはここからたった10分だよ。'),
    ('Ken', 'Good. Oh, no! It has started to rain, and I don\'t have an umbrella.', 'よかった。あっ、しまった！　雨が降り出したのに、かさがない。'),
    ('Emi', 'I don\'t have one, either. ( 4 ). Let\'s wait in that store until it stops.', '私も持っていない。（しかたがない）。やむまであの店で待とう。'),
    ('Ken', 'All right. I\'ll buy you some hot chocolate there!', 'わかった。そこでホットチョコレートをおごるよ！'),
]


def S5(n, right, ttl, steps, miss=()):
    return PICK(L5, G5, J5, n, right, ttl, steps, miss)


D5 = SHEET('本番 大問5（対話文の空所に、8つの表現から4つをえらぶ）と同じ型', '大問5 全4問。時間のめやす 6分',
    title='対話文（よくない知らせ・お願いへの返事・あとの文で決める返事・しかたがない）',
    A=[
        TY('よくない知らせを聞いたとき', 'よくない話 → That\'s too bad.／I\'m sorry to hear that.',
           X('A: I lost my new watch yesterday.<br>B: (　　)', opts=["That's too bad.", 'Congratulations!', "You're welcome.", 'Here you are.'], body='<p>時計をなくした ＝ よくない知らせ → 「それは大変だね」。</p>', en="That's too bad.", ja='それは大変だね。'),
           X('A: My grandmother is in the hospital.<br>B: (　　)', opts=["I'm sorry to hear that.", 'I agree with you.', 'That sounds fun.', 'Nice to meet you.'], cols=1, body='<p>入院している ＝ よくない知らせ → 「それはお気の毒に」。</p>', en="I'm sorry to hear that.", ja='それはお気の毒に。')),
        TY('お願い（Will you ～?・Can you ～?）への返事', '引き受ける → Sure.／I\'d be happy to.、ことわる → I\'m sorry, I can\'t.。後ろの文で決める',
           X('A: Will you carry this box?<br>B: (　　) Where should I put it?', opts=["I'd be happy to.", "I'm sorry, I can't.", "You're welcome.", "No, I haven't."], cols=1, body='<p>後ろで「どこに置けばいい？」と聞いている → <b>引き受けた</b>。</p>', en="I'd be happy to.", ja='よろこんで。'),
           X('A: Can you go shopping with me today?<br>B: (　　) I have a lot of homework.', opts=["I'm sorry, I can't.", 'Sure, I can.', "I'd love to.", 'Yes, please.'], cols=1, body='<p>後ろで「宿題がたくさんある」→ <b>ことわった</b>。</p>', en="I'm sorry, I can't.", ja='ごめん、できない。')),
        TY('Yes か No かは「すぐ後ろの文」で決める', 'Of course.（もちろん）⇔ Not at all.（まったく～ない）',
           X('A: Do you think this bag is too big?<br>B: (　　) It\'s just the right size.', opts=['Not at all.', 'Of course.', 'Yes, I do.', 'Me, too.'], body='<p>後ろ：「ちょうどいい大きさ」→ 大きすぎるとは<b>思わない</b>。</p>', en='Not at all.', ja='まったくそう思わない。'),
           X('A: Will Yuki come to the party?<br>B: (　　) She loves parties.', opts=['Of course.', 'Not at all.', "No, she won't.", "I don't think so."], cols=1, body='<p>後ろ：「パーティーが大好き」→ <b>来る</b>。</p>', en='Of course.', ja='もちろん。')),
        TY('どうにもならないとき', '天気・電車のおくれなど、自分では変えられないこと → It can\'t be helped.',
           X('A: The train is late because of the snow.<br>B: (　　) Let\'s wait here.', opts=["It can't be helped.", 'Well done.', 'Help yourself.', "That's right."], cols=1, body='<p>雪のせいでどうにもならない → 「しかたがない」→ 待とう。Help yourself. は「自由に取って食べて」。</p>', en="It can't be helped.", ja='しかたがない。'),
           X('A: The zoo is closed today.<br>B: (　　) Let\'s go to the park.', opts=["It can't be helped.", 'Take care.', "You're welcome.", 'See you again.'], cols=1, body='<p>休みなのは変えられない → 「しかたがない」→ 公園に行こう。</p>', en="It can't be helped.", ja='しかたがない。')),
    ],
    pre=['<p>次の対話を読み、文中（ 1 ）〜（ 4 ）にあてはまる最も適切なものを、ア〜クの中から1つずつ選びなさい。同じものを2回使うことはできません。</p>'] + TK(L5) + GBOX(G5),
    pre_ans=TK(L5, True) + GTAB(G5, J5), lab='( %d )',
    B=[
        S5(1, "That's too bad", 'よくない知らせ', [('前の文', '<p>カナはひどいかぜ（a bad cold）→ よくない知らせ。後ろの「早くよくなるといいね」とも合う。</p>')]),
        S5(2, "I'd be happy to", 'お願いへの返事', [('前の文', '<p>Will you help me?（手伝ってくれる？）＝ お願い。</p>'), ('後ろの文', '<p>「どちらのかばんを持てばいい？」→ 引き受けた。</p>')], ['Of course も意味は合うが、( 3 ) で使う。( 3 ) に I\'d be happy to は入らない']),
        S5(3, 'Of course', 'Do you think ～? への返事', [('後ろの文で決める', '<p>「まだ4時。ホールまで10分」→ 5時までに<b>着ける</b> → もちろん。</p>')], ['Not at all は「まったく着けない」になり、後ろと合わない']),
        S5(4, "It can't be helped", 'どうしようもないとき', [('前と後ろ', '<p>2人ともかさがない → どうにもならない → 「しかたがない。やむまで待とう」。</p>')]),
    ])

# ============================ 大問6 ============================
E6 = ['Yes, I do.', 'I think it is important to read books.', 'I have two reasons.', 'First, we can learn many things from books.', 'For example, I learned about space from a book.',
      'Second, reading books is fun.', 'When I read an exciting story, I forget the time.', 'I read a book for twenty minutes every night.', 'So, I think everyone should read books.']
J6 = ['はい、思います。', '本を読むことは大切だと思います。', '理由は2つあります。', '1つ目に、本から多くのことを学べます。', 'たとえば、私は本で宇宙について学びました。',
      '2つ目に、本を読むのは楽しいです。', 'わくわくする話を読むと、時間を忘れます。', '私は毎晩20分、本を読みます。', 'だから、みんなが本を読むべきだと思います。']
D6 = SHEET('本番 大問6（自分の意見を8〜10文で書く）と同じ型', '大問6 全1問。時間のめやす 12分',
    title='英作文（Do you think it is important to ～? に8〜10文で答える）',
    A=[
        TY('意見の文：I think it is important to ～', 'it is important to ＋ 動詞の原形（～することは大切だ）。it is をぬかさない',
           X('「早く寝ることは大切だと思います」を英語で書きなさい。（go to bed early を使う）', 'I think it is important to go to bed early.', '<p>I think ＋ <b>it is</b> important to ＋ go（原形）。</p>', en='I think it is important to go to bed early.', h=9),
           X('「友だちを助けることは大切だと思います」を英語で書きなさい。', 'I think it is important to help my friends.', '<p>help の後ろに「だれを」。our friends でもよい。</p>', en='I think it is important to help my friends.', h=9)),
        TY('理由の文：First, ～. ／ Second, ～.', 'まず I have two reasons.。短く、正しく書ける文だけを使う',
           X('Is it important to exercise?（運動は大切か）の理由を1つ、First, で始めて書きなさい。', 'First, exercise is good for our health.（例）', '<p>be good for ～ ＝ ～によい。</p>', en='First, exercise is good for our health.', ja='1つ目に、運動は健康によい。', h=9),
           X('上の続きで、もう1つの理由を Second, で始めて書きなさい。', 'Second, I can make friends through sports.（例）', '<p>make friends ＝ 友だちをつくる。</p>', en='Second, I can make friends through sports.', ja='2つ目に、スポーツを通して友だちができる。', h=9)),
        TY('くわしくする文：When ～, ／ If ～,', '理由のあとに「～するとき」「もし～なら」の文を足すと、文の数がふえて8文に届く',
           X('「走るとき、私は幸せを感じます」を英語で書きなさい。', 'When I run, I feel happy.', '<p>feel ＋ 形容詞。When のかたまりの後ろに「,」。</p>', en='When I run, I feel happy.', h=9),
           X('「もし運動しなければ、よく眠れません」を英語で書きなさい。', "If I don't exercise, I can't sleep well.", '<p>If の中は現在の文（will は使わない）。</p>', en="If I don't exercise, I can't sleep well.", h=9)),
        TY('減点されるミスをなおす', '出す前に：動詞があるか・複数の s・文の最後のピリオド・文の数（8〜10文）',
           X('まちがいをなおしなさい。<br>I think important to study English.', 'I think it is important to study English.', '<p>it is がない。</p>', en='I think it is important to study English.', h=7),
           X('まちがいをなおしなさい。<br>I will tired tomorrow.', 'I will be tired tomorrow.', '<p>tired は形容詞。will の後ろに動詞 <b>be</b> がいる。</p>', en='I will be tired tomorrow.', h=7)),
    ],
    lab='英作文%.0s',
    B=[X('次の英語の質問に対するあなた自身の考えや意見を、<b>8文から10文</b>の英語で書きなさい。1文ごとに改行する必要はありません。<br><b>Do you think it is important to read books?</b>' + '<div class="ln"></div>' * 10,
         '下の例（9文）', ttl='意見 → 理由2つ → 自分の例 → まとめ', h=0,
         steps=[('まず Yes か No を決める', '<p>理由を2つ書きやすいほうにする。むずかしい単語は使わない。</p>'),
                ('型にあてはめる', ess(E6, J6, [('①', '意見', [0, 1]), ('②', '理由の数', [2]), ('③', '理由1＋例', [3, 4]), ('④', '理由2＋くわしく', [5, 6]), ('⑤', '自分のこと', [7]), ('⑥', 'まとめ', [8])], 0)),
                ('No で書くとき', '<p>書き出し：No, I don\'t. ／ 理由の例：We can learn many things on the Internet.（インターネットで多くのことを学べる）／ Books are heavy to carry.（本は持ち運ぶのに重い）</p>')],
         miss=['× I think important to read → ○ I think <b>it is</b> important to read', '× I read a books → ○ I read <b>a book</b> ／ I read <b>books</b>', '7文で終わらない。書いたら文の数を数える'])])
