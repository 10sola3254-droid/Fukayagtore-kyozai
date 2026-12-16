# -*- coding: utf-8 -*-
from ek import *   # noqa
U, FIELD = '大問5', '英語'
T = '2023 英語 類題プリント　大問5'
SUB = '本番 大問5（ALT のスピーチ：ぬき出し・できごとの順番・どちらが好きか3文以上）問1〜問3 と同じ型'
BSUB = '大問5 全3問（12点）。時間のめやす 12分'

A = [
    ('問1', '本文から1語をぬき出す（言いかえ）', [
        ('本文：<i>It was a hard time for him.</i><br>He was in a（　）situation.', 6),
        ('本文：<i>She was very happy to win the game.</i><br>She felt（　）when she won the game.', 6)],
     [('hard', '<p>a hard time → a hard situation。「つらい」の形容詞。</p>'), ('happy', '')],
     '問題の文と本文で同じ意味の所をさがし，空欄の品詞（形容詞など）に合う語を'),
    ('問2', 'できごとの順番', [
        ('次を起きた順に並べなさい。<br><i>After he got injured, he started to teach children. Before that, he was a soccer player.</i><br>ア 子どもに教え始めた　イ サッカー選手だった　ウ けがをした', 6),
        ('次を起きた順に並べなさい。<br><i>She moved to Tokyo when she was ten. Three years later, she joined a music club.</i><br>ア 音楽部に入った　イ 東京に引っ越した', 6)],
     [('イ → ウ → ア', '<p>Before that ＝「それより前」。after・before・later に印をつける。</p>'), ('イ → ア', '')],
     'after・before・later・then に印をつけて時間の線に並べる'),
    ('問3', 'どちらが好きか（I like ～ better）', [
        ('「私はスポーツをするほうが好きです。」を I like で始めて書きなさい。', 10),
        ('スポーツを見るほうが好きな理由を1文書きなさい（I can ～ の形）。', 10)],
     [('I like playing sports better.', '<p>A と B のどちらが好きか → I like ～ better.</p>'), ('（例）I can watch great players\' skills.', '<p>ほかに：I can enjoy the game with my family.</p>')],
     '1文目「どちらが好きか」→ 2文目以降「理由」'),
]

PSG = psg('''
Hello, everyone. Today, I'd like to tell you about a man I respect. His name is Mark. When he was in high school, he was a good soccer player. He practiced very hard every day and wanted to be a * professional player.

However, when he was nineteen, he got a serious * injury in a game. The doctor said that he could not play soccer * as before. It was a very hard time for him. He stayed in his room for many days.

One day, a boy from his town visited him and said, "Please teach us soccer. You are our hero." Mark was surprised, but he decided to help the children. He started to teach soccer in a park every weekend. Later, he studied * coaching at college, and now he is a coach of a famous team.

Mark says, "Playing soccer was my dream, but * supporting players is also my dream now." I think sports have many ways to enjoy. Now, I have a question for you. <u>Which do you like better, playing sports or watching sports?</u>
''', [('professional', 'プロの'), ('injury', 'けが'), ('as before', '前のように'), ('coaching', 'コーチの仕方'), ('support', '支える')])
BPRE = ['<p>次は，ALT の Ms. Green が英語の授業で行ったスピーチです。これを読んで，問1〜問3に答えなさい。（12点）</p>' + PSG]
BPRE_ANS = ['<p><b>本文（もう一度）</b></p>' + PSG]

B = [
    ('本文の内容に合うように，次の英文の（　）にあてはまる最も適切な1語を，本文中から抜き出して書きなさい。（3点）<br>After he got injured, Mark was in a（　）situation, but he found a new dream.', 6, 'ぬき出し', 'hard',
     [('「けがのあと」の所をさがす', '<p>2段落目：It was a very <b class="r">hard</b> time for him. → a hard time を a（　）situation に言いかえ。</p>')], ['× serious → 「けが」をくわしく言う語で，状況（situation）には合わない']),
    ('本文の内容と合うものを，次のア〜エの中から一つ選び，その記号を書きなさい。（3点）'
     + ch('Mark はけがをしたあと，プロのサッカー選手になった。', 'Mark は大学でコーチの勉強をしてから，子どもたちに教え始めた。', 'Mark は町の少年にたのまれて，公園でサッカーを教え始めた。', 'Mark は今もサッカー選手になる夢をあきらめていない。', cols=1), 4, '内容一致（順番）', 'ウ',
     [('できごとを時間の線に並べる', flow(['高校：サッカー選手', '19才：けが', '少年がたのむ → 公園で教える', 'Later：大学でコーチの勉強', '今：有名チームのコーチ'])),
      ('選択肢を確かめる', tbl([['', '本文', '○×'], ['ア', 'could not play soccer as before', '×'], ['イ', '教え始めた → Later 大学（順番が逆）', '×'], ['ウ', '"Please teach us soccer." → started to teach in a park', '○'], ['エ', 'supporting players is also my dream now', '×']]))], ['Later は「そのあとで」。順番に注意']),
    ('下線部について，あなたは英語の授業でスピーチをします。〔条件〕に従い，空欄 A に3文以上の英文を書いて，スピーチ原稿を完成させなさい。（6点）'
     + box('Hello, everyone. Today, I\'m going to tell you which I like better.<br>　　　<b>A</b><br>Thank you.')
     + box('〔条件〕① 1文目は，スポーツをするのと見るのとどちらが好きか，I like に続けて書きなさい。<br>② 2文目以降は，その理由が伝わるように，2文以上で書きなさい。'), 26, '条件英作文',
     '（例）I like playing sports better. I can make friends through sports. Also, playing sports is good for my health.',
     [('1文目：どちらが好きか', '<p>I like <b>playing sports</b> better. ／ I like <b>watching sports</b> better.</p>'),
      ('2文目以降：理由を2文', tbl([['するのが好き', '見るのが好き'], ['I can make friends through sports.', 'I can watch great players.'], ['It is good for my health.', 'I can enjoy it with my family.'], ['I feel happy when I win.', 'I can learn skills from them.']])),
      ('書いたら確かめる', '<p>3文以上か／主語と動詞があるか／三単現の s・つづり。</p>')], ['理由が1文だけだと条件②に合わない']),
]
