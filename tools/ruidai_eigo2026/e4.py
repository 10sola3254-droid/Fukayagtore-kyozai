# -*- coding: utf-8 -*-
from ek import *   # noqa
U, FIELD = '大問4', '英語'
T = '2026 英語 類題プリント　大問4'
SUB = '本番 大問4（会話文 1〜4：指示語・内容・空欄・並べかえ・内容一致・会話の英作文）問1〜問7 と同じ型'
BSUB = '大問4 全7問（25点）。時間のめやす 15分'

A = [
    ('問1', '指示語（this・it）が指すもの', [
        ('A: I made a cake for my mother. B: Did she like <u>it</u>? — it が指すものを英語2語で書きなさい。', 8),
        ('A: You can borrow books online and get them at the station. Have you used <u>this service</u>? — this service の内容を日本語で書きなさい。', 10)],
     [('a cake', '<p>it は直前に出てきた「もの」。</p>'), ('インターネットで本を借りて駅で受け取れるサービス', '<p>this は直前の文の内容全体を指すことが多い。</p>')],
     '指示語は「直前の文」から探す'),
    ('問2', '「同じ質問・同じこと」の内容を日本語で', [
        ('A: Why is this shop so popular? B: I had <u>the same question</u>. — 内容を日本語で書きなさい。', 10),
        ('A: How do bees make honey? B: I wondered about <u>the same thing</u>. — 内容を日本語で書きなさい。', 10)],
     [('この店はなぜそんなに人気があるのか（という質問）', '<p>相手の直前の疑問文を日本語にする。</p>'), ('ミツバチはどのようにはちみつを作るのか', '')],
     '直前の「疑問文」を日本語にする（〜か。で終える）'),
    ('問3', '内容に合う英文を完成', [
        ('本文：<i>Some people like this park because they can see many birds there.</i><br>This park is popular because（　）.' + ch('it is near the station', 'people can see many birds there', cols=1), 4),
        ('本文：<i>Many tourists come to the town to try making paper.</i><br>Tourists visit the town because（　）.' + ch('they can try making paper', 'they want to buy paper', cols=1), 4)],
     [('イ', '<p>because の後ろの理由をそのまま言いかえ。</p>'), ('ア', '')],
     'because のあとの「理由」を本文で探す'),
    ('問4', '会話の空欄に入る返事', [
        ('A: This soup is delicious. B: （　） I made it with vegetables from my garden.' + ch('Thank you.', 'I\'m sorry.', 'No, I don\'t.', 'See you.'), 4),
        ('A: We should bring water when we go hiking. B: （　） It will be hot tomorrow.' + ch('You\'re right.', 'You\'re welcome.', 'Here you are.', 'Me, neither.'), 4)],
     [('ア', '<p>ほめられた → お礼。</p>'), ('ア', '<p>あとの文が賛成の理由 → You\'re right.</p>')],
     '空欄の「あとの文」が賛成か反対かを見る'),
    ('問5', '並べかえ（make ＋ 人・もの ＋ 形容詞）', [
        ('The news 〔 me / made / happy 〕.', 8),
        ('The new library 〔 has / studying / made / easier 〕.', 8)],
     [('made me happy', '<p>make ＋ 人 ＋ 形容詞「人を〜にする」。</p>'), ('has made studying easier', '<p>has made（現在完了）＋ studying（もの）＋ easier（形容詞）。</p>')],
     'make A B「A を B にする」。現在完了は has ＋ 過去分詞'),
    ('問6', '内容一致（最後の場面）', [
        ('本文：<i>Some volunteers clean the river every month.</i> 合うものを選びなさい。' + ch('The river is never cleaned.', 'Volunteers clean the river regularly.', cols=1), 4),
        ('本文：<i>The company gives points to people who bring their own bags.</i> 合うものを選びなさい。' + ch('People get points when they bring their own bags.', 'People must buy bags to get points.', cols=1), 4)],
     [('イ', '<p>every month ＝ regularly（定期的に）。</p>'), ('ア', '')],
     '「だれが・何をする」を本文と1つずつ照らす'),
    ('問7', '会話の英作文（3語以上）', [
        ('A: I made cookies yesterday. B: Wow!（　　　）me how to make them? A: Sure.', 8),
        ('A: I\'m going to the museum on Saturday. B: Sounds fun!（　　　）with you? A: Of course.', 8)],
     [('Can you teach（Could you show）', '<p>あとの A: Sure.「いいよ」→ お願いの文。</p>'), ('Can I go', '<p>「いっしょに行ってもいい？」→ Can I go / May I come。</p>')],
     '空欄のあとの「返事」からお願い・許可の文を考える'),
]

N1 = [('port', '貸し出し・返却の場所（ポート）'), ('automatically', '自動的に')]
N2 = [('environment', '環境'), ('produce ～', '～を出す')]
N3 = [('lane', '専用レーン（通行帯）'), ('separately', '別々に')]
N4 = [('get in the way of ～', '～のじゃまになる'), ('point', 'ポイント')]
P1 = talk([('Aoi', 'I used a shared bicycle in Kawagoe with my sister last Sunday.'), ('Sota', 'A shared bicycle? What is that?'), ('Aoi', 'It is a bicycle which many people can use together. You can rent it at one * port and return it at another port. Have you ever used ①<u>this service</u>?'), ('Sota', 'No, I haven\'t. How do you rent a bicycle?'), ('Aoi', 'First, you need an app on your smartphone. Then you choose a port near you and pay with the app. The lock opens * automatically.'), ('Emma', 'That sounds easy. Where did you go?'), ('Aoi', 'We visited some old streets and a famous temple. We also ate sweet potato ice cream.')], N1)
P2 = talk([('Emma', 'In my country, shared bicycles are popular, too. I heard that they are becoming popular in Japan. But why?'), ('Aoi', 'I wondered about ②<u>the same thing</u>. A website says that shared bicycles are good for the * environment because they don\'t * produce CO<sub>2</sub>. Also, people don\'t need to buy their own bicycles.'), ('Emma', 'I see. So, they are good for both people and the earth.'), ('Sota', 'Are they also useful for tourists?'), ('Aoi', 'Yes. Tourists can visit many places without waiting for buses. My sister said it was faster than taking a bus.')], N2)
P3 = talk([('Emma', 'I want to try one. But is it safe to ride a bicycle in a city?'), ('Sota', 'Some streets have bicycle * lanes. They are painted blue, so cars and bicycles can go * separately.'), ('Aoi', '<b>　A　</b> My town made more bicycle lanes last year. Many people say that the lanes〔 easier / made / have / riding / bicycles 〕.'), ('Emma', 'Bicycles are not just for getting around. They are good for our health, too.'), ('Sota', 'That\'s true.')], N3)
P4 = talk([('Sota', 'Shared bicycles sound great. Are there any problems?'), ('Aoi', 'Yes. Some people leave the bicycles in places that are not ports. Then the bicycles * get in the way of people walking on the street. Also, in the evening, there are too many bicycles at some ports and no bicycles at other ports.'), ('Emma', 'How do the companies solve these problems?'), ('Aoi', 'Staff members move bicycles by truck to the ports that need them. Some companies also give * points to people who return bicycles to ports with few bicycles. People can use the points to ride for free next time.'), ('Emma', 'We should follow the rules when we use them. Then more people can enjoy shared bicycles.')], N4)
HD = lambda n, s: '<p style="margin:2mm 0 0"><b>%s</b>%s</p>' % (n, '　〈%s〉' % s if s else '')
BPRE = ['<p>次の 1〜4 は，中学生の Aoi，Sota と留学生の Emma の shared bicycle（シェアサイクル）についての会話です。これらを読んで，問1〜問7に答えなさい。（25点）</p>' + HD(1, 'One day, Aoi, Sota, and Emma are talking in the classroom.') + P1,
        HD(2, 'The students continue talking.') + P2, HD(3, 'Aoi talks about her town.') + P3, HD(4, 'The students talk about the problems of shared bicycles.') + P4]
BPRE_ANS = ['<p><b>本文（もう一度）</b></p>' + HD(1, '') + P1, HD(2, '') + P2, HD(3, '') + P3, HD(4, '') + P4]

B = [
    ('（本文 1）下線部①<u>this service</u> のさすものとして最も適切なものを，次のア〜エの中から一つ選び，その記号を書きなさい。（3点）'
     + ch('こわれた自転車を修理してくれるサービス', '自分の自転車を駅の駐輪場にとめるサービス', '多くの人が使える自転車を，ある場所で借りて別の場所で返すサービス', 'スマートフォンを貸してくれるサービス', cols=1), 4, '指示語', 'ウ',
     [('this service の直前の文を見る', '<p>You can rent it at one port and return it at another port.「ある場所で借りて，別の場所で返せる」→ ウ。</p>')], []),
    ('（本文 2）下線部②<u>the same thing</u> のさす内容を，日本語で書きなさい。（4点）', 12, '同じこと', '（例）シェアサイクルが日本で人気になっているのはなぜか（ということ）。',
     [('直前の Emma の疑問文', '<p>I heard that they are becoming popular in Japan. But <b>why</b>? → 「なぜ日本で人気になっているのか」。</p>')], ['「シェアサイクルが人気」だけでは×。「なぜ〜か」と疑問の形で書く']),
    ('（本文 2）本文の内容と合うように，次の英語に続く最も適切なものを，ア〜エの中から一つ選び，その記号を書きなさい。（4点）<br>Some people like shared bicycles because'
     + ch('they are cheaper than buses.', 'they don\'t produce CO<sub>2</sub> and people don\'t need to buy their own bicycles.', 'Aoi\'s sister works at a port.', 'tourists can use them only on weekends.', cols=1), 4, '内容に合う英文', 'イ',
     [('理由が書いてある文をさがす', '<p>A website says that … <b>because they don\'t produce CO<sub>2</sub></b>. Also, <b>people don\'t need to buy their own bicycles</b>.</p>')], ['ア：「バスより安い」とは言っていない（速いと言っている）']),
    ('（本文 3）空欄 A にあてはまる最も適切なものを，次のア〜エの中から一つ選び，その記号を書きなさい。（3点）' + ch('That\'s right.', 'I don\'t think so.', 'You\'re welcome.', 'It\'s too far.'), 4, '会話の空欄', 'ア',
     [('A のあとの文を見る', '<p>Sota「青くぬったレーンがある」→ Aoi「私の町も去年レーンを増やした」→ 賛成している → That\'s right.</p>')], []),
    ('（本文 3）〔　　〕内のすべての語を，本文の流れに合うように，正しい順序に並べかえて書きなさい。（4点）', 8, '並べかえ', 'have made riding bicycles easier',
     [('主語 the lanes のあとは動詞：have made（現在完了）', ''), ('make ＋ もの ＋ 形容詞', '<p>made ＋ <b>riding bicycles</b>（自転車に乗ること）＋ <b>easier</b>（より簡単に）。</p>')], ['× have made easier riding bicycles → ○ 形容詞 easier は最後']),
    ('（本文 4）本文 4 の内容と合うものを，次のア〜エの中から一つ選び，その記号を書きなさい。（4点）'
     + ch('Shared bicycles don\'t have any problems.', 'Aoi explains how companies try to solve problems with shared bicycles.', 'People can get points when they leave bicycles on the street.', 'Staff members ride all the bicycles back to the ports.', cols=1), 4, '内容一致', 'イ',
     [('1つずつ本文と比べる', tbl([['', '本文', '○×'], ['ア', 'Are there any problems? — Yes.', '×'], ['イ', 'Staff members move bicycles … / give points …', '○'], ['ウ', 'ポイントは少ない所に返した人', '×'], ['エ', 'by truck（トラックで運ぶ）', '×']]))], []),
    ('次は，後日の Emma と Sota の会話です。自然な会話になるように，（　　）に適切な3語以上の英語を書きなさい。（4点）'
     + talk([('Emma', 'I rode a shared bicycle to the station yesterday. It was easy and fun.'), ('Sota', 'Great!（　　　　　　　）me how to use the app?'), ('Emma', 'Sure. Let\'s do it after school.')]), 8, '会話の英作文', '（例）Can you show / Could you teach',
     [('あとの返事 Sure. → お願いの文', '<p>Can you ＋ 動詞 ＋ me how to 〜?「〜のしかたを教えてくれる？」</p>')], ['me が空欄のあとにあるので show / teach / tell など「人に教える」動詞を使う']),
]
