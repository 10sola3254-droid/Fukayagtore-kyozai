# -*- coding: utf-8 -*-
from nt2 import *
s = Src(4)
HEAD = head(s, '並べかえ（問題ごとに「何番目」がちがう）', '日本文に合うように語を並べる。(1)は<b>4番目</b>、(2)は<b>6番目</b>、(3)と(4)は<b>5番目</b>の記号を書く。',
    [('(1)', '～でいっぱい（filled with）', 3), ('(2)', '～より面白い（more ～ than）', 2), ('(3)', '彼女が買った車', 2), ('(4)', '～のしかたを教える', 1)],
    extra=dougu('並べかえの順番', flow('日本文を<b>かたまり</b>に分ける', '型を思い出す', '全部並べる', '!<b>何番目</b>かを数える')))
A = dict(half=True)
q1 = card(s, 1, '(1)', '若者たちでいっぱいでした', '「その映画館は」＋「～でいっぱいだった」＋「若者たち」の順に並べる。',
    ('be filled with ～ ＝ ～でいっぱいだ', tiles([('The movie theater', 'その映画館は', 2, '何が'), ('was filled with', '～でいっぱいだった', 4, '3語でセット'), ('young people', '若者たち', 1)])),
    ('The movie theater を先に置く。', '「何が」が最初。the のうしろに置けるのは movie theater。'),
    [('並べて数える', boxes([('The', 'ウ', 'a'), ('movie theater', 'オ', 'a'), ('was', 'カ', 'a'), ('filled', 'イ', 'a'), ('with', 'エ', 'a'), ('young people', 'ア', 'a')]) + '<p>4番目 ＝ <span class="r">filled（イ）</span>。</p>')],
    ['movie theater を2つと数える。→ 記号は<b>1つ</b>（オ）。'], toan=['The movie theater was filled with young people.'], **A)
q2 = card(s, 2, '(2)', 'あのゲームのほうが面白い', '「あのゲームは」＋「もっと面白い」＋「このゲームより」の順に並べる。答えは<b>6番目</b>。',
    ('長い言葉は more をつける', dt(['短い言葉', '長い言葉'], [['tall → tall<b>er</b>', 'interesting → <b>more</b> interesting']]) + '<p>this one ＝ この<b>ゲーム</b>。one は game の代わり。</p>'),
    ('That game を最初に置く。', '日本文の「<b>あの</b>ゲームは」が、話の中心だから。'),
    [('並べて数える', boxes([('That game', 'オ', 'a'), ('is', 'キ', 'a'), ('more', 'イ', 'a'), ('interesting', 'エ', 'a'), ('than', 'ア', 'a'), ('this', 'カ', 'a'), ('one', 'ウ', 'a')]) + '<p><b>6番目</b> ＝ <span class="r">this（カ）</span>。</p>')],
    ['this one から始める。→「<b>この</b>ゲームのほうが面白い」になり、逆。'], toan=['That game is more interesting than this one.'], **A)
q3 = card(s, 3, '(3)', '彼女が買った車', '「これは車です」を作り、あとから「<b>彼女が買った</b>」をつける。答えは<b>5番目</b>。',
    ('説明はうしろにつける', tiles([('This is the car', 'これは車です', 1, '中心'), ('she bought', '彼女が買った', 4, '説明')]) + '<p>日本語は「<b>彼女が買った</b>車」。英語は「車 ＋ <b>彼女が買った</b>」。</p>'),
    ('This is the car を先に作る。', '文の中心を先に決めると、残りは she と bought だけ。'),
    [('並べて数える', boxes([('This', 'イ', 'a'), ('is', 'カ', 'a'), ('the', 'エ', 'a'), ('car', 'ア', 'a'), ('she', 'オ', 'a'), ('bought', 'ウ', 'a'), ('yesterday.', '', 'fix')]) + '<p><b>5番目</b> ＝ <span class="r">she（オ）</span>。</p>')],
    ['日本語の順で she bought the car と並べる。→ This is の置き場がなくなる。'], toan=['This is the car she bought yesterday.'], **A)
q4 = card(s, 4, '(4)', '勉強方法がわかります', '「この本は<b>あなたに教える</b>」＋「数学の<b>勉強のしかた</b>を」と言いかえて並べる。答えは<b>5番目</b>。',
    ('tell ＋ 人 ＋ how to ～', tiles([('tells', '教える', 4), ('you', 'あなたに', 1, '人'), ('how to study', '勉強のしかた', 3, 'how to'), ('math', '数学の', 2)])),
    ('This book のあとに tells を置く。', '本が「教える」と考える。英語では、物も「だれが」の所に置ける。'),
    [('並べて数える', boxes([('This book', 'この本は', 'fix'), ('tells', 'エ', 'a'), ('you', 'ア', 'a'), ('how', 'ウ', 'a'), ('to', 'イ', 'a'), ('study', 'カ', 'a'), ('math', 'オ', 'a')]) + '<p><b>5番目</b> ＝ <span class="r">study（カ）</span>。</p>')],
    ['tells how to you と並べる。→ tell のすぐあとは<b>人</b>（you）。'], toan=['This book tells you how to study math.'], **A)
CARDS = [HEAD, NP(q1, q2), NP(q3, q4)]
