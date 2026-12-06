# -*- coding: utf-8 -*-
from ek import *   # noqa
U, FIELD = '大問3', '英語'
T = '2026 英語《学校選択》 類題プリント　大問3'
SUB = '本番 学校選択 大問3（長文：語形変化・文の補充・並べかえ・英文完成・英問英答・内容一致）問1〜問6 と同じ型'
BSUB = '大問3 全6問（30点）。時間のめやす 20分'

A = [
    ('問1', '語を選んで正しい形にかえる', [
        ('語群から選び，正しい形で書きなさい。【 go / eat / write 】<br>This letter was（　）by my grandfather fifty years ago.', 8),
        ('語群から選び，正しい形で書きなさい。【 rise / make / buy 】<br>If the sea level（　）by one meter, many islands will be lost.', 8)],
     [('written', '<p>was ＋ 過去分詞（受け身）。write → wrote → <b>written</b>。</p>'), ('rises', '<p>if の文の中は未来でも現在形。主語 the sea level（3人称単数）→ rise<b>s</b>。</p>')],
     '空欄の前後で「時制・受け身・主語」を見て形を決める'),
    ('問2', '文の補充（空欄に合う文）', [
        ('Many people use plastic bags. So, （　） I started to use my own bag.' + ch('what can I do to reduce them?', 'they are very cheap.', cols=1), 4),
        ('Trees are important because （　） They also give us clean air.' + ch('they take in carbon dioxide.', 'we cut many trees.', cols=1), 4)],
     [('ア', '<p>So（だから）→ 問いかけ → 次の文がその答え（自分のバッグを使い始めた）。</p>'), ('ア', '<p>because のあとは「大切な理由」。also があるので，前にも良い点がある。</p>')],
     '空欄の「前の文」と「次の文」の両方につながるか'),
    ('問3', '並べかえ（受け身・語句のかたまり）', [
        ('This machine 〔 the / used / first / was / for / time 〕 in 2010.', 8),
        ('The book 〔 into / was / many / translated / languages 〕.', 8)],
     [('was used for the first time', '<p>受け身 was used ＋ for the first time「初めて」。</p>'), ('was translated into many languages', '<p>be translated into 〜「〜に翻訳される」。</p>')],
     'まず「be ＋ 過去分詞」を作り，残りをかたまり（for the first time など）で'),
    ('問4', '英文完成（本文の言いかえ）', [
        ('本文：<i>We should use buses and trains, not cars.</i><br>We should use buses and trains（　　　）cars.', 8),
        ('本文：<i>The town stopped using plastic straws. Now it uses paper ones.</i><br>The town uses paper straws（　　　）plastic ones.', 8)],
     [('instead of', '<p>A, not B ＝ A instead of B「B の代わりに A」。</p>'), ('instead of', '')],
     '「〜の代わりに」＝ instead of'),
    ('問5', '英問英答（理由を答える）', [
        ('本文：<i>It is hard to build the machines due to high cost.</i><br>Q: Why is it hard to build the machines?', 10),
        ('本文：<i>The river became clean thanks to the volunteers.</i><br>Q: Why did the river become clean?', 10)],
     [('Because it costs a lot（of money）.', '<p>due to high cost「高い費用のために」→ Because ＋ 文。</p>'), ('Because the volunteers cleaned it.', '<p>thanks to 〜「〜のおかげで」を文にする。</p>')],
     'due to / thanks to / because of のあとを「Because ＋ 主語 ＋ 動詞」の文にする'),
    ('問6', '内容一致（2つの組み合わせ）', [
        ('(a)〜(c) のうち本文「Carbon dioxide is one of the greenhouse gases.」と合うものを選びなさい。<br>(a) Carbon dioxide is the only greenhouse gas.<br>(b) There are other greenhouse gases.<br>(c) Carbon dioxide is not a greenhouse gas.', 4),
        ('組み合わせ問題で，正しい文が (a)(c) のとき，選ぶ記号は？' + ch('(a)(b)', '(a)(c)', '(b)(c)', cols=3), 4)],
     [('(b)', '<p>one of 〜「〜のうちの1つ」→ ほかにもある。only はまちがい。</p>'), ('イ', '<p>(a)〜(d) を1つずつ○×してから組み合わせを選ぶ。</p>')],
     'only・never・all など言い切りの語に注意'),
]

PSG_ALL = '''
Have you ever thought about where the plastic you use goes? Every year, about 8 million tons of plastic * waste goes into the oceans. Some scientists say that by 2050, there will be more plastic than fish in the oceans * by weight. People were shocked when this * report was published.

Plastic is useful because it is light, strong, and cheap. That is why we use it for bottles, bags, and food * containers. However, plastic does not easily * break down in nature. A plastic bottle can stay in the ocean for about 400 years.

Plastic in the ocean breaks into very small pieces. They are called * microplastics. They are smaller than 5 mm, so it is difficult to collect them. Fish and sea birds eat them by mistake. If the amount of microplastics in the sea（ A ）, it may become a problem for people who eat fish, too.

Many countries are trying to * reduce plastic waste. For example, some countries have stopped giving free plastic bags at stores. So, ① Here are two main ways.

The first way is to use other * materials instead of plastic. Some companies have started to make straws and cups from paper or plants. These materials break down in nature more easily.

However, it is not easy to change all plastic products. Plastic is used in many products, such as clothes and toys. ② So, we also need to * recycle the plastic we use.

The second way is to collect plastic from the ocean. A young * inventor from the Netherlands started a project to clean the ocean. This project〔 the / was / time / for / started / first 〕in 2013. Long * floating machines collect plastic on the * surface of the sea. The project has already collected a lot of plastic. However, cleaning the whole ocean takes a lot of time and money. One researcher says, "It is important to stop plastic from going into the ocean. Collecting it after it gets there is much harder."

How do young people feel about this problem? A * survey（ B ）to junior high school students in my city showed that 82% of them use plastic bottles every day. But only 35% of them said ③ I think we should learn more about where our plastic goes.

There are new ways to reduce plastic waste, but the problem has not been solved yet. Each of us can start with small actions.
'''
NOTES = [('waste', 'ごみ'), ('by weight', '重さで比べると'), ('report', '報告'), ('container', '容器'), ('break down', '分解される'), ('microplastics', 'マイクロプラスチック'), ('reduce ～', '～を減らす'), ('material', '素材'), ('recycle ～', '～をリサイクルする'), ('inventor', '発明家'), ('floating', '浮かんでいる'), ('surface', '表面'), ('survey', '調査')]
_ps = PSG_ALL.strip().split('\n\n')
PSG1 = psg('\n\n'.join(_ps[:5]))
PSG2 = psg('\n\n'.join(_ps[5:]), NOTES)
BPRE = ['<p>次は，中学生の Haruto が海のプラスチックごみについて調べ，書いた英文です。これを読んで，問1〜問6に答えなさい。（30点）</p>' + PSG1, PSG2]
BPRE_ANS = ['<p><b>本文（もう一度）</b></p>' + PSG1, PSG2]

B = [
    ('空欄 A ，B にあてはまる最も適切なものを，次の中から一つずつ選び，必要に応じて，それぞれ正しい形にかえて書きなさい。（各3点）<br>【 increase　give　spend　take　be　know 】', 8, '語形変化', 'A　increases　B　given',
     [('A：if の文 → 現在形，主語は the amount（単数）', '<p>If the amount of microplastics … <b class="r">increases</b>「増えたら」。</p>'), ('B：A survey（　）to students → 「生徒に行われた調査」', '<p>名詞を後ろから説明する過去分詞：A survey <b class="r">given</b> to junior high school students。</p>')], ['A：increase（s がない）は×。B：gave（過去形）は×']),
    ('空欄 ① 〜 ③ にあてはまる最も適切な文を，次のア〜カの中から一つずつ選び，その記号を書きなさい。なお，同じ記号を2度以上使うことはありません。（各3点）'
     + ch('what can we do to reduce plastic waste?', 'plastic is not useful at all.', 'it is too difficult to use other materials for everything.', 'they try not to use plastic bottles.', 'fish like to eat plastic.', 'many companies have stopped making paper cups.', cols=1), 4, '文の補充', '①　ア　②　ウ　③　エ',
     [('① So, ＿ Here are two main ways.', '<p>あとに「2つの方法」→ 問いかけ「何ができるか」＝<b>ア</b>。</p>'), ('② 前：すべては変えられない／後：So, リサイクルも必要', '<p>「全部をほかの素材にするのは難しい」＝<b>ウ</b>。</p>'), ('③ 82％が毎日使う。But 35％だけが ＿', '<p>But（しかし）→ 使わないようにしている，という逆の内容＝<b>エ</b>。</p>')], []),
    ('〔　　〕内のすべての語を，本文の流れに合うように，正しい順序に並べかえて書きなさい。（4点）', 8, '並べかえ', 'was started for the first time',
     [('This project ＋ 受け身 was started', ''), ('for the first time「初めて」', '<p>This project <b>was started for the first time</b> in 2013.</p>')], []),
    ('本文の内容に合うように，次の英文の（　　）にあてはまる適切な英語を，本文中から2語で抜き出して書きなさい。（3点）<br>Some companies have started to make straws and cups from paper or plants（　　　　）plastic.', 6, '英文完成', 'instead of',
     [('本文：use other materials instead of plastic', '<p>「プラスチックの代わりに」＝ <b class="r">instead of</b> plastic。</p>')], []),
    ('本文の内容に関する次の質問に，英語で答えなさい。（4点）<br>Why is it difficult to collect microplastics?', 10, '英問英答', 'Because they are smaller than 5 mm.',
     [('本文：They are smaller than 5 mm, so it is difficult to collect them.', '<p>A, so B「A だから B」→ 理由は A。Because ＋ A で答える。</p>')], ['主語は they（microplastics）。It is smaller は×']),
    ('次の (a)〜(d) のうち，本文の内容と合う文の組み合わせとして正しいものを，下のア〜カの中から一つ選び，その記号を書きなさい。（4点）<br>(a) A plastic bottle can stay in the ocean for a very long time.<br>(b) The project from the Netherlands has already cleaned the whole ocean.<br>(c) The researcher thinks stopping plastic from going into the ocean is important.<br>(d) Haruto says that plastic should never be used.'
     + ch('(a)(b)', '(a)(c)', '(a)(d)', '(b)(c)', '(b)(d)', '(c)(d)', cols=3), 4, '内容一致', 'イ',
     [('1つずつ○×', tbl([['文', '本文', '○×'], ['(a)', 'about 400 years', '○'], ['(b)', 'takes a lot of time and money（まだ）', '×'], ['(c)', 'It is important to stop plastic …', '○'], ['(d)', 'small actions から始めよう（使うなとは言っていない）', '×']]))], []),
]
