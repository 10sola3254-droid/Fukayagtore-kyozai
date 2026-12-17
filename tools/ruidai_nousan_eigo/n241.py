# -*- coding: utf-8 -*-
"""農三 2024年度 第1回 英語 類題プリント（大問3 適語選択／大問4 物語・かしこいサル／大問5 説明文・空の色で天気を読む）"""
from nk import *   # noqa
K = '241'
Q3 = '次の文の（　　）に入る最も適当なものを選び、その番号を書きなさい。'

# ============================ 大問3 ============================
D3 = mod(K, 3,
    SUB='本番 大問3（適語選択 5問：名詞を後ろから説明する過去分詞・Will you ～?・過去進行形・too ～ to・give 人 もの）と同じ型',
    BSUB='大問3 全5問。時間のめやす 5分',
    A=[
        ('問1', '名詞を後ろから説明する過去分詞（～された・～と呼ばれる）', [
            ('I have a dog (　　) Pochi.' + c4('named', 'naming', 'to name', 'was named', cols=2), 3),
            ('This is a car (　　) in Germany.' + c4('make', 'made', 'making', 'was made', cols=2), 3)],
         [('① named', '<p>a dog named Pochi「ポチと名づけられた犬」。</p>'), ('② made', '<p>a car made in Germany「ドイツで作られた車」。</p>')],
         '名詞のあとに「～された・～と呼ばれる」→ 過去分詞（called・named・made・written）'),
        ('問2', 'たのむ表現 Will you ～?／Can you ～?', [
            ('(　　) you open the door for me?' + c4('Shall', 'Will', 'May', 'Why', cols=2), 3),
            ('(　　) you help me with my homework?' + c4('Can', 'May', 'Shall', 'Must', cols=2), 3)],
         [('② Will', '<p>Will you ～?「～してくれますか」（依頼）。</p>'), ('① Can', '<p>Can you ～?「～してくれる？」（依頼）。</p>')],
         'Will you ～? ／ Can you ～? ＝ 相手にたのむ、Shall I ～? ＝ 私が～しましょうか、May I ～? ＝ ～してもいいですか'),
        ('問3', '過去進行形 was／were ＋ ～ing「～していた」', [
            ('I (　　) a bath when you called me.' + c4('take', 'am taking', 'was taking', 'have taken', cols=2), 3),
            ('They (　　) soccer at three yesterday.' + c4('play', 'were playing', 'are playing', 'will play', cols=2), 3)],
         [('③ was taking', '<p>電話があった「とき」にしていた最中 → 過去進行形。</p>'), ('② were playing', '<p>at three yesterday（きのうの3時に）していた → were playing。</p>')],
         'when ＋ 過去の文、at ～ yesterday があれば「～していた」'),
        ('問4', 'too ～ to …「～すぎて…できない」', [
            ('This box is (　　) heavy to carry.' + c4('very', 'so', 'too', 'much', cols=2), 3),
            ('It was (　　) cold to swim in the sea.' + c4('too', 'very', 'so', 'such', cols=2), 3)],
         [('③ too', '<p>heavy のあとに to carry → too ～ to …。</p>'), ('① too', '<p>cold のあとに to swim → too。</p>')],
         '形容詞のあとに to ＋ 動詞 があれば too。so は so ～ that … とセット'),
        ('問5', 'give・show・tell ＋ 人 ＋ もの', [
            ('My aunt gave (　　).' + c4('me a book', 'a book me', 'me to a book', 'a book with me', cols=2), 3),
            ('Please show (　　).' + c4('your notebook me', 'me your notebook', 'me to your notebook', 'your notebook for me', cols=2), 3)],
         [('① me a book', '<p>give ＋ 人 ＋ もの。もの が先なら give a book <b>to</b> me。</p>'), ('② me your notebook', '<p>show ＋ 人 ＋ もの。</p>')],
         '〈動詞 ＋ 人 ＋ もの〉か〈動詞 ＋ もの ＋ to 人〉。give a camera for you は×'),
    ],
    B=[
        (Q3 + '<br>The boy (　　) Ken is my cousin.' + c4('calls', 'called', 'to call', 'was called', cols=2), 3, '後ろから説明する過去分詞', '②',
         [('本当の動詞は is', '<p>The boy <b class="r">called</b> Ken「ケンと呼ばれる少年」が主語。is がもうあるので was called は×。</p>')], ['動詞が2つにならないようにする']),
        (Q3 + '<br>(　　) you carry this bag for me? It\'s too heavy.' + c4('Shall', 'May', 'Will', 'Must'), 3, 'Will you ～?（依頼）', '③',
         [('相手にたのむ', '<p>「このかばんを運んでくれますか」→ <b class="r">Will</b> you ～?</p>')], ['Shall you ～? という言い方はしない']),
        (Q3 + '<br>We (　　) dinner when the phone rang.' + c4('are eating', 'were eating', 'have eaten', 'will eat', cols=2), 3, '過去進行形', '②',
         [('when ＋ 過去', '<p>電話が鳴った（rang）とき → していた最中 → <b class="r">were eating</b>。</p>')], ['rang は ring の過去形']),
        (Q3 + '<br>He was (　　) sleepy to finish his homework.' + c4('so', 'very', 'much', 'too'), 3, 'too ～ to …', '④',
         [('to finish がある', '<p>sleepy のあとに to finish → <b class="r">too</b> ～ to …「眠すぎて宿題を終えられなかった」。</p>')], ['very では「とても眠くて終えた」になってしまう']),
        (Q3 + '<br>My grandfather told (　　).' + c4('us an old story', 'an old story us', 'us to an old story', 'an old story with us', cols=2), 3, 'tell ＋ 人 ＋ もの', '①',
         [('tell ＋ 人 ＋ もの', '<p>told <b class="r">us an old story</b>「私たちに昔話をしてくれた」。</p>')], ['もの を先にするなら told an old story to us']),
    ])

# ============================ 大問4 ============================
P4 = [
    ('Once upon a time, there lived a monkey in a big forest. He was very clever. One day, while he was looking (　㋐　) something to eat, he found a big coconut. He wanted to drink the sweet juice inside, but he couldn\'t break the hard shell. So, he waited for someone to come.',
     'むかし、大きな森に1ぴきのサルが住んでいた。彼はとてもかしこかった。ある日、何か食べるものを（㋐さがして）いるとき、大きなココナッツを見つけた。中のあまいジュースを飲みたかったが、かたいからをわれなかった。そこで、だれかが来るのを待った。'),
    ('After a while, a bear came. The monkey said, "Please try this coconut. I kept it for you." "I only eat honey," said the bear, and he went away. ' + u('The monkey was glad.', '㋑') + ' He still had the whole coconut.',
     'しばらくして、クマが来た。サルは言った。「このココナッツをどうぞ。あなたのためにとっておいたんです。」「わたしはハチミツしか食べない」とクマは言って、去っていった。㋑サルは喜んだ。ココナッツはまだまるごと残っていたからだ。'),
    ('Next, an elephant came. The monkey felt (　㋒　). He thought the elephant might take the coconut. So, he said, "This coconut is bad. If you eat it, you will get sick." The elephant believed him and left.',
     '次に、ゾウが来た。サルは（㋒こわく）なった。ゾウがココナッツを取っていくかもしれないと思ったのだ。そこで彼は言った。「このココナッツはくさっています。食べたら病気になりますよ。」ゾウは彼を信じて去った。'),
    ('Then, two parrots came and sat on the coconut. ' + u('The monkey (1 wanted　2 go　3 them　4 away　5 to　6 quickly).', '㋓') + ' So he said, "A hunter is coming. He likes to catch birds." The parrots flew away. But the monkey still needed an animal (　㋔　) could break the hard shell.',
     'それから、2羽のオウムが来てココナッツの上にとまった。㋓サルは彼らにすぐに立ち去ってほしかった。そこで彼は言った。「かりゅうどが来るよ。鳥をつかまえるのが好きなんだ。」オウムは飛んでいった。しかしサルには、まだかたいからをわれる動物が必要だった。'),
    ('At last, a gorilla came. The monkey knew that the gorilla had strong arms. He said, "Friend, please break this coconut and drink some. A tiger left it here. He went to get his friends. When I see them coming, I\'ll tell you about ' + u('that', '㋕') + ' so you can run away."',
     'ついに、ゴリラが来た。サルはゴリラがじょうぶなうでを持っていることを知っていた。彼は言った。「友よ、このココナッツをわって少し飲んでください。トラがここに置いていったのです。トラは友だちを連れに行きました。彼らが来るのが見えたら、㋕そのことを教えますから、にげられますよ。」'),
    ('The gorilla broke the shell. Then the monkey shouted, "Here comes the tiger!" The gorilla quickly ran away, and the monkey happily drank the sweet juice.',
     'ゴリラはからをわった。するとサルは「トラが来たぞ！」とさけんだ。ゴリラはすぐににげていき、サルは喜んであまいジュースを飲んだ。'),
]
N4 = [('coconut', 'ココナッツ'), ('shell', 'から'), ('parrot', 'オウム'), ('hunter', 'かりゅうど'), ('gorilla', 'ゴリラ')]

D4 = mod(K, 4,
    SUB='本番 大問4（物語文：前置詞・下線部の理由・気持ちの語・並べかえ want 人 to・関係代名詞・that の内容・内容一致）と同じ型',
    BSUB='大問4 全7問。時間のめやす 12分',
    A=[
        ('問1', '動詞 ＋ 前置詞のセット（look for など）', [
            ('I\'m looking (　　) my key. I can\'t find it.' + c4('at', 'for', 'after', 'over', cols=2), 3),
            ('Please look (　　) the board.' + c4('at', 'for', 'into', 'like', cols=2), 3)],
         [('② for', '<p>見つからない → look for「さがす」。</p>'), ('① at', '<p>黒板を「見る」→ look at。</p>')],
         'look for ＝ さがす、look at ＝ 見る、look after ＝ 世話をする、wait for ＝ 待つ'),
        ('問2', '気持ちの語は「理由の文」で決める', [
            ('Tom felt (　　). He thought he might lose his money.' + c4('happy', 'worried', 'excited', 'proud', cols=2), 3),
            ('Yuki was (　　) because she won the race.' + c4('sad', 'angry', 'glad', 'afraid', cols=2), 3)],
         [('② worried', '<p>お金をなくすかもしれない → 心配 worried。</p>'), ('③ glad', '<p>レースに勝った → うれしい glad。</p>')],
         '空所の前後にある「どうしてそう感じたか」の文を読む'),
        ('問3', '並べかえ（want ＋ 人 ＋ to ～「人に～してほしい」）', [
            ('「母は私に部屋をそうじしてほしい」<br>My mother (1 clean　2 me　3 my room　4 to　5 wants).　3番目と5番目は？', 4),
            ('「私は彼にそこへ行ってほしくなかった」<br>I (1 didn\'t　2 go　3 him　4 there　5 to　6 want).　3番目と5番目は？', 4)],
         [('3番目 4 to／5番目 3 my room', '<p>wants(5) me(2) <b>to</b>(4) clean(1) <b>my room</b>(3)。</p>'), ('3番目 3 him／5番目 2 go', '<p>didn\'t(1) want(6) <b>him</b>(3) to(5) <b>go</b>(2) there(4)。</p>')],
         '〈want ＋ 人 ＋ to ＋ 動詞の原形〉。「人に」が want のすぐあと'),
        ('問4', '関係代名詞 which・who（後ろに動詞が続く）', [
            ('I need a bike (　　) can go fast.' + c4('who', 'which', 'whose', 'what', cols=2), 3),
            ('I know a girl (　　) can speak French.' + c4('which', 'who', 'what', 'whose', cols=2), 3)],
         [('② which', '<p>a bike（もの）＋ which ＋ can go …。</p>'), ('② who', '<p>a girl（人）＋ who ＋ can speak …。</p>')],
         '前の名詞が 人 → who、もの・動物 → which（どちらも that でもよい）'),
        ('問5', 'that が指す内容（直前の文）', [
            ('"The bus is late today." "I didn\'t know <u>that</u>."<br>that は？' + c4('バスが今日はおくれていること', 'バスが早く来たこと', cols=1), 3),
            ('He said, "My sister will come home soon. I\'ll tell you about <u>that</u>."<br>that は？' + c4('姉がもうすぐ帰ってくること', '姉が出かけたこと', cols=1), 3)],
         [('①', '<p>that ＝ 直前の文 The bus is late today。</p>'), ('①', '<p>that ＝ my sister will come home soon。</p>')],
         'that は直前の文の内容。「だれが・どうする」まで選択肢と合わせる'),
    ],
    BPRE=['<p>次の英文を読み、後の問いに答えなさい。</p>' + psg('\n\n'.join(e for e, j in P4), N4)],
    BPRE_ANS=[ptr(P4, N4)],
    B=[
        ('本文中の空欄（　㋐　）に入る最も適当なものを選びなさい。' + c4('at', 'after', 'for', 'into'), 3, 'look for', '③',
         [('意味を考える', '<p>何か食べるものを<b>さがして</b>いる → look <b class="r">for</b>。</p>')], ['look at は「見る」']),
        ('下線部㋑の理由として最も適当なものを選びなさい。' + c4('クマがココナッツをわってくれたから', 'クマにおそわれなかったから', 'クマがハチミツをくれたから', 'クマがココナッツを食べずに去ったから', cols=2), 3, '下線部の理由', '④',
         [('前後の文', '<p>"I only eat honey," … he went away.（クマは去った）／He still had the whole coconut.（ココナッツはまるごと残っていた）→ <b class="r">④</b>。</p>')], ['③ ハチミツはクマの好きなもので、くれていない']),
        ('本文中の空欄（　㋒　）に入る最も適当なものを選びなさい。' + c4('happy', 'afraid', 'excited', 'angry'), 3, '気持ちの語', '②',
         [('次の文が理由', '<p>He thought the elephant might take the coconut.（ゾウが取っていくかもしれない）→ <b class="r">afraid</b>（こわい・心配）。</p>')], ['① happy はクマのとき']),
        ('下線部㋓の（　　）内の語を次の日本語に合うように並べかえるとき、（　　）内で3番目と5番目にくるものの組み合わせを選びなさい。<br>「サルは彼らにすぐに立ち去ってほしかった」' + c4('3－2', '5－4', '5－2', '3－4'), 4, '並べかえ（want 人 to）', '②',
         [('英語の順に', '<p>The monkey <b>wanted</b>(1) <b>them</b>(3) <b>to</b>(5) <b>go</b>(2) <b>away</b>(4) <b>quickly</b>(6).</p>'),
          ('3番目と5番目', '<p>3番目 <b class="r">to（5）</b>、5番目 <b class="r">away（4）</b> → 5－4。</p>')], ['go away ＝ 立ち去る']),
        ('本文中の空欄（　㋔　）に入る最も適当なものを選びなさい。' + c4('whose', 'what', 'which', 'whom'), 3, '関係代名詞', '③',
         [('前の名詞と後ろの形', '<p>an animal（動物）＋ ( ) <b>could break</b>（動詞）→ 主語の働きをする <b class="r">which</b>。</p>')], ['what は前に名詞がないときに使う']),
        ('下線部㋕ that が表している内容として最も適当なものを選びなさい。' + c4('トラが友だちを連れてもどってくること', 'ココナッツを飲んでよいこと', 'ゴリラのうでが強いこと', 'サルがにげること', cols=2), 3, 'that の内容', '①',
         [('直前の文', '<p>He went to get his friends. When I see <b>them coming</b> … → トラと友だちが<b class="r">もどってくること</b>。</p>')], ['② はたのんでいる内容で、「教える」内容ではない']),
        ('本文の内容と一致するものを選びなさい。' + c4('The bear broke the coconut for the monkey.', 'The elephant took the coconut away.', 'The monkey told the elephant that the coconut was bad.', 'The gorilla drank all of the coconut juice.', cols=1), 3, '内容一致', '③',
         [('1つずつ本文と比べる', ox([('①', 'クマがわった', '×', 'クマは去った'), ('②', 'ゾウが持っていった', '×', 'believed him and left'), ('③', 'くさっているとゾウに言った', '○', 'This coconut is bad.'), ('④', 'ゴリラが全部飲んだ', '×', 'サルが飲んだ')]))], ['だれがしたか（主語）をまちがえない']),
    ])

# ============================ 大問5 ============================
P5 = [
    ('There are some ways of understanding the weather. Looking at the color of the sky is one of them. No two sunsets are exactly the (　㋐　), but people have used the color of the sky to guess the next day\'s weather for a long time.',
     '天気を知る方法はいくつかある。空の色を見ることはその一つだ。まったく（㋐同じ）夕焼けは二つとないが、人々は長い間、空の色を使って次の日の天気を予想してきた。'),
    ('As a rule, when the evening sky is red, the next day will be sunny, but when the morning sky is red, the weather will become (　㋑　). To guess the weather, you should know three things: the color of the sky, the wind, and the moon.',
     '一般に、夕方の空が赤いと次の日は晴れるが、朝の空が赤いと天気は（㋑悪く）なる。天気を予想するには、3つのことを知っておくとよい。空の色、風、そして月だ。'),
    ('In Japan, the weather usually moves from west to east. ' + u('A red evening sky (1 is　2 that　3 clear　4 means　5 the sky　6 in　7 the west).', '㋒') + ' So, the clear weather will come to you the next day. Also, if you see a white ring around the moon, rain may be on the way.',
     '日本では、天気はふつう西から東へ動く。㋒夕方の赤い空は、西の空が晴れていることを意味する。だから、晴れた天気が次の日にやってくる。また、月のまわりに白い輪が見えたら、雨が近づいているかもしれない。'),
    ('The sky is not only a sign of rain. It may also be a sign of (　㋓　). For example, when the wind is weak and the stars are bright at night, it will be nice the next morning. A clear blue sky in the morning is another sign of (　㋓　).',
     '空は雨のしるしだけではない。（㋓よい天気）のしるしでもある。たとえば、夜に風が弱く星が明るいと、次の朝は晴れる。朝の晴れた青空も（㋓よい天気）のもう一つのしるしだ。'),
    ('If you know a little more about ' + u('these signs', '㋔') + ', you will be able to make better plans for outdoor activities such as a school trip or a picnic. So, the next time you go outside, take a moment to look up at the sky.',
     '㋔これらのしるしについてもう少し知っていれば、修学旅行やピクニックのような外での活動の計画をうまく立てられるようになる。だから、次に外へ出たら、少し時間をとって空を見上げてみよう。'),
]
N5 = [('sunset', '夕焼け'), ('guess', '予想する'), ('ring', '輪'), ('sign', 'しるし'), ('outdoor', '屋外の')]

D5 = mod(K, 5,
    SUB='本番 大問5（説明文：反対の語・比較級・3つの特ちょう・並べかえ・共通して入る語・指すもの・内容一致）と同じ型',
    BSUB='大問5 全7問。時間のめやす 12分',
    A=[
        ('問1', 'No two ～ are the same「同じ～は2つとない」', [
            ('No two people have the (　　) fingerprints.' + c4('different', 'same', 'other', 'many', cols=2), 3),
            ('Each snowflake is (　　) from the others.' + c4('same', 'different', 'like', 'together', cols=2), 3)],
         [('② same', '<p>No two ～ the same「同じものは2つとない」。</p>'), ('② different', '<p>be different from ～「～とちがう」。</p>')],
         'the same（同じ）⇔ different（ちがう）。the のあとは same、from の前は different'),
        ('問2', '比較級の空所（better ⇔ worse）', [
            ('If you sleep well, you will feel better. If you don\'t, you will feel (　　).' + c4('better', 'worse', 'more', 'less', cols=2), 3),
            ('Higher prices are bad for shoppers, but lower prices are (　　) for them.' + c4('worse', 'better', 'bigger', 'less', cols=2), 3)],
         [('② worse', '<p>but の前後で反対：better ⇔ worse。</p>'), ('② better', '<p>bad ⇔ good（比較級 better）。</p>')],
         'good・well の比較級は better、bad の比較級は worse'),
        ('問3', '並べかえ（means that ＋ 主語 ＋ 動詞）', [
            ('「この赤いランプは、機械が動いていることを意味する」<br>This red lamp (1 means　2 that　3 is　4 the machine　5 working).　3番目と5番目は？', 4),
            ('「黒い雲は雨が来ることを意味する」<br>Dark clouds (1 coming　2 mean　3 rain　4 that　5 is).　3番目と5番目は？', 4)],
         [('3番目 4 the machine／5番目 5 working', '<p>means(1) that(2) <b>the machine</b>(4) is(3) <b>working</b>(5)。</p>'), ('3番目 3 rain／5番目 1 coming', '<p>mean(2) that(4) <b>rain</b>(3) is(5) <b>coming</b>(1)。</p>')],
         '〈主語 ＋ mean(s) ＋ that ＋ 主語 ＋ 動詞〉'),
        ('問4', '2か所に共通して入る語', [
            ('A rainbow is a sign of (　　). A smile is also a sign of (　　).' + c4('bad luck', 'good luck', 'rain', 'danger', cols=2), 3),
            ('Coughing is a sign of (　　). A fever is another sign of (　　).' + c4('a cold', 'a game', 'a party', 'a holiday', cols=2), 3)],
         [('② good luck', '<p>にじ・笑顔 → よいことのしるし。</p>'), ('① a cold', '<p>せき・熱 → かぜのしるし。</p>')],
         '1つ目と2つ目の両方の文に入れて意味が通るか確かめる'),
        ('問5', 'these ＋ 名詞 が指すもの', [
            ('Wash your hands and wear a mask. <u>These things</u> keep you healthy.<br>These things は？' + c4('手をあらう・マスクをする', '病院に行く', cols=1), 3),
            ('Red, blue, and yellow are basic colors. <u>These colors</u> make many other colors.<br>These colors は？' + c4('赤・青・黄', '白・黒', cols=1), 3)],
         [('①', '<p>直前の2つの行動。</p>'), ('①', '<p>直前の3つの色。</p>')],
         'these は直前の「いくつかのもの」をまとめる'),
    ],
    BPRE=['<p>次の英文を読み、後の問いに答えなさい。</p>' + psg('\n\n'.join(e for e, j in P5), N5)],
    BPRE_ANS=[ptr(P5, N5)],
    B=[
        ('本文中の空欄（　㋐　）に入る最も適当なものを選びなさい。' + c4('different', 'same', 'together', 'wrong'), 3, 'No two ～ the same', '②',
         [('the のあと', '<p>No two sunsets are exactly the <b class="r">same</b>「まったく同じ夕焼けは二つとない」。</p>')], ['different の前に the はつかない']),
        ('本文中の空欄（　㋑　）に入る最も適当なものを選びなさい。' + c4('better', 'less', 'more', 'worse'), 3, '比較級', '④',
         [('but の前後は反対', '<p>夕方の赤い空 → 晴れ、<b>but</b> 朝の赤い空 → 天気は<b class="r">worse</b>（悪く）なる。</p>')], ['① better だと but の前と同じ方向']),
        ('天気を予想するために知っておくとよい3つのことの組み合わせとして最も適当なものを選びなさい。' + c4('空の色・雲の形・月', '空の色・風・月', '空の色・風・星', '風・月・気温', cols=2), 3, '3つのことをさがす', '②',
         [('three things のあと', '<p>you should know three things: <b>the color of the sky, the wind, and the moon</b>.</p>')], ['星（stars）は第4段落の例で、3つには入らない']),
        ('下線部㋒の（　　）内の語（句）を次の日本語に合うように並べかえるとき、（　　）内で3番目と5番目に来るものの組み合わせを選びなさい。<br>「夕方の赤い空は、西の空が晴れていることを意味する」' + c4('2－6', '5－1', '5－7', '6－1'), 4, '並べかえ（means that ～）', '③',
         [('英語の順に', '<p>A red evening sky <b>means</b>(4) <b>that</b>(2) <b>the sky</b>(5) <b>in</b>(6) <b>the west</b>(7) <b>is</b>(1) <b>clear</b>(3).</p>'),
          ('3番目と5番目', '<p>3番目 <b class="r">the sky（5）</b>、5番目 <b class="r">the west（7）</b> → 5－7。</p>')], ['「西の空」＝ the sky in the west が that のあとの主語']),
        ('本文中の空欄（　㋓　）に共通して入る最も適当なものを選びなさい。' + c4('a storm', 'heavy rain', 'bad weather', 'good weather', cols=2), 3, '共通して入る語', '④',
         [('not only ～ の文と例', '<p>The sky is <b>not only a sign of rain</b>.（雨だけのしるしではない）→ 例「次の朝は晴れる」「朝の青空」→ <b class="r">good weather</b>。</p>')], ['①②③ はどれも「雨・あらし」のなかま']),
        ('下線部㋔が指す内容として最も適当なものを選びなさい。' + c4('天気を知るための空や月や風のしるし', '修学旅行の計画', '夕焼けの写真', '外で遊ぶ時間', cols=1), 3, '指すもの', '①',
         [('these signs', '<p>本文で出てきた「しるし（sign）」＝ 赤い空・月の輪・弱い風と明るい星・青空 → <b class="r">①</b>。</p>')], ['② 計画は「しるしを知るとできること」']),
        ('本文の内容と一致するものを1つ選びなさい。' + c4('Looking at the sky is the only way to understand the weather.', 'A red morning sky means the weather will be good.', 'A white ring around the moon may mean rain is coming.', 'In Japan, the weather usually moves from east to west.', cols=1), 3, '内容一致', '③',
         [('1つずつ本文と比べる', ox([('①', '空を見るのが唯一の方法', '×', 'one of them（その一つ）'), ('②', '朝の赤い空は晴れ', '×', 'weather will become worse'), ('③', '月の白い輪は雨のしるし', '○', 'rain may be on the way'), ('④', '天気は東から西へ', '×', 'from west to east')]))], ['the only way（唯一）は言いすぎ']),
    ])
