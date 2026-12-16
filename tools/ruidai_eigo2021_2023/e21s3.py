# -*- coding: utf-8 -*-
from ek import *   # noqa
U, FIELD = '大問3', '英語'
T = '2021 英語《学校選択》 類題プリント　大問3'
SUB = '本番 学校選択 大問3（水族館で見た生き物の関係：並べかえ・文の補充・動詞の形・指示語・英問英答・要約の2語）と同じ型'
BSUB = '大問3 全6問（34点）。時間のめやす 22分'

A = [
    ('問1', 'didn\'t even try to ～（～しようとさえしなかった）', [
        ('〔 even / didn\'t / try / to / talk 〕<br>He〔　　　　〕to me.', 6),
        ('〔 afraid / look / didn\'t / of / even 〕<br>The cat〔　　　　〕the big dog.', 6)],
     [('didn\'t even try to talk', '<p>didn\'t のすぐあとに even，そのあと動詞の原形。</p>'), ('didn\'t even look afraid of', '<p>look ＋ ようす（afraid）「～のように見える」。afraid of ～「～をこわがる」。</p>')],
     'didn\'t ＋ even ＋ 動詞の原形 → 残りの語'),
    ('問2', '動詞を選んで正しい形に（～ing・過去分詞）', [
        ('次の（　）の動詞を正しい形にかえなさい。<br>(1) She is good at（swim）.　(2) This bag was（make）in Italy.', 8),
        ('次の（　）の動詞を正しい形にかえなさい。<br>(1) The baby is（protect）by its mother.　(2) Thank you for（help）me.', 8)],
     [('(1) swimming　(2) made', '<p>at（前置詞）のあとは ～ing。was ＋ 過去分詞で受け身。</p>'), ('(1) protected　(2) helping', '<p>is ＋ 過去分詞（受け身）。for のあとは ～ing。</p>')],
     '前置詞のあと → ～ing ／ be 動詞 ＋「～される」→ 過去分詞'),
    ('問3', 'this ／ that が指す内容（日本語）', [
        ('<i>Some birds can\'t fly. I didn\'t know this before.</i><br>this が指す内容を日本語で書きなさい。', 8),
        ('<i>My grandmother walks for an hour every morning. I want to do that, too.</i><br>that が指す内容を日本語で書きなさい。', 8)],
     [('飛ぶことができない鳥もいること', '<p>this のすぐ前の文。</p>'), ('毎朝1時間歩くこと', '<p>do that ＝ 前の文の動作。</p>')],
     'this・that はふつう「すぐ前の文」を指す（文の終わりは「～こと」）'),
    ('問4', '要約文の空欄に2語（本文の言いかえ）', [
        ('本文：<i>Ken and Yuki worked together. Ken helped Yuki, and Yuki helped Ken.</i><br>要約：Ken and Yuki helped（　　）.（2語）', 6),
        ('本文：<i>The fish can\'t see well in the dark.</i><br>要約：The fish has bad（　　）in the dark.（1語）／ The fish can\'t（　　）well.（1語）', 6)],
     [('each other', '<p>「ケンがユキを，ユキがケンを助けた」＝ helped each other「たがいに助け合った」。</p>'), ('eyes ／ see', '<p>can\'t see well ＝ has bad eyes。</p>')],
     '要約文は本文の「言いかえ」。語数を数える'),
]

PSG = psg('''
Last Sunday, I went to an aquarium with my family. In one * tank, I found a small fish and a * shrimp living together in a hole in the sand. The fish was a * goby. I was interested in them, so I asked a staff member about them.

She said, "The shrimp is good at【 A 】holes, but it can\'t see well. So, the goby stays near the hole and watches for danger. When a big fish comes, the goby moves its tail. The shrimp always touches the goby with its * antennae, so it can feel the sign and go back into the hole quickly." ( ① )

I watched them for a while. Actually, the shrimp〔 didn\'t / even / try / to / come / out of 〕the hole without the goby. ( ② )

Then, I found another interesting tank. Some * clownfish were swimming among the * tentacles of a * sea anemone. Sea anemones can * sting other fish, but they don\'t sting clownfish. The staff member said, "Clownfish are【 B 】by sea anemones, because big fish can\'t come near them." ( ③ )

Different kinds of animals can help each other to live. <u>I learned this</u> at the aquarium. I want to learn more about animals in the sea.
''', [('tank', '水そう'), ('shrimp', 'エビ（テッポウエビ）'), ('goby', 'ハゼ'), ('antennae', '触角'), ('clownfish', 'クマノミ'), ('tentacle', '触手'), ('sea anemone', 'イソギンチャク'), ('sting', '（毒のある針で）さす')])
BPRE = ['<p>次は，中学生の Riku が英語の授業で書いた作文です。これを読んで，問1〜問6に答えなさい。（34点）</p>' + PSG]
BPRE_ANS = ['<p><b>本文（もう一度）</b></p>' + PSG]

B = [
    ('〔 didn\'t / even / try / to / come / out of 〕内のすべての語句を，本文の流れに合うように，正しい順序に並べかえて書きなさい。（3点）<br>Actually, the shrimp〔　　　　　　〕the hole without the goby.', 4, '並べかえ', 'didn\'t even try to come out of',
     [('型', flow(['the shrimp', 'didn\'t even', 'try to', 'come', 'out of', 'the hole']) + '<p>「エビはハゼなしでは穴から出ようとさえしなかった」。</p>')],
     ['× didn\'t try even → even は didn\'t のすぐあと', '× come out of to try → try to ＋ 原形']),
    ('空欄 ①〜③ にあてはまる最も適切な文を，次のア〜カの中から一つずつ選びなさい。なお，同じ記号を2度以上使うことはありません。（各3点）'
     + ch('The shrimp eats the goby when it is hungry.', 'The goby can also use the shrimp\'s hole as a safe home.', 'It needs the goby\'s eyes.', 'Sea anemones are a kind of fish.', 'The sea anemone is like a safe house for them.', 'The goby doesn\'t like the shrimp.', cols=1), 0, '文の補充', '① イ　② ウ　③ オ',
     [('空欄の前の内容とつなぐ', tbl([['空欄', '前の内容', '入る文'], ['①', 'エビは穴をほるが目が悪い → ハゼが見張る', 'イ ハゼもエビの穴を安全な家に使える（ハゼにもよいこと）'], ['②', 'エビはハゼなしでは出ようとしない', 'ウ ハゼの目が必要なのだ'], ['③', '大きな魚はイソギンチャクに近づけない', 'オ イソギンチャクは安全な家のようなもの']]))],
     ['ア・カは「助け合う」という本文の話と反対', 'エ：イソギンチャクは魚ではない']),
    ('空欄 A，B にあてはまる最も適切なものを，次の中から一つずつ選び，それぞれ正しい形にかえて書きなさい。（各3点）<br>break　dig　give　know　move　protect　see　touch', 4, '動詞の形', 'A　digging　B　protected',
     [('A：good at のあと', '<p>「エビは穴を<b>ほる</b>のが得意」→ dig。at（前置詞）のあとは ～ing → <b class="r">digging</b>（g を重ねる）。</p>'),
      ('B：are ＋ 過去分詞（受け身）', '<p>「クマノミはイソギンチャクに<b>守られている</b>」→ protect → <b class="r">protected</b>。うしろの by がヒント。</p>')],
     ['× diging → dig は g を重ねて digging', '× protecting → by ～「～によって」があるので受け身']),
    ('下線部 I learned this の this は何をさしていますか。日本語で書きなさい。（3点）', 8, '指示語（日本語）', '種類のちがう動物が，生きるためにたがいに助け合うことができること。',
     [('すぐ前の文', '<p><b class="r">Different kinds of animals can help each other to live.</b> → I learned this.</p>'), ('日本語にする', '<p>different kinds of ～「ちがう種類の～」，help each other「たがいに助け合う」。</p>')], ['文の終わりは「～こと」']),
    ('本文の内容に関する次の質問に，英語で答えなさい。（4点）<br>Why is the relationship with the goby good for the shrimp?', 10, '英問英答', 'Because the goby watches for danger for the shrimp.（Because the shrimp can\'t see well, and the goby tells it about danger. なども可）',
     [('エビにとってよいこと', '<p>エビは目がよく見えない → ハゼが <b class="r">watches for danger</b>（危険を見張る）・しっぽで合図する。</p>'), ('答えの形', '<p>Why ～? → Because ～. で答える。</p>')], ['× Because the shrimp is good at digging holes → これはハゼにとってよいこと']),
    ('次の英文は，本文の内容をまとめたものです。次の (1)〜(3) に適切な英語を，それぞれ2語で書きなさい。（各3点）'
     + box('When Riku visited the aquarium, he found two interesting relationships. One was between a goby and a shrimp. The shrimp cannot（ 1 ）, so the goby tells it about danger. The other was between clownfish and sea anemones. Big fish cannot（ 2 ）clownfish because sea anemones are there. Riku learned that different kinds of animals can help（ 3 ）to live.'), 8, '要約（2語）', '(1) see well　(2) come near　(3) each other',
     [('本文の同じ所', tbl([['空欄', '本文', '2語'], ['(1)', 'it can\'t see well', 'see well'], ['(2)', 'big fish can\'t come near them', 'come near'], ['(3)', 'can help each other to live', 'each other']]))],
     ['語数を必ず数える（2語）']),
]
