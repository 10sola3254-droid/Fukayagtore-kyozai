# -*- coding: utf-8 -*-
from nt2 import *
s = Src(4)
HEAD = head(s, '並べかえ（4番目の記号を書く）', '日本文に合うように語を並べて、<b>4番目</b>の記号だけを書く。どれも<b>決まった型</b>にあてはめれば並べられる。',
    [('(1)', '～か教えて（Tell me who ～）', 2), ('(2)', '～してもいい（may）', 3), ('(3)', 'なんて～な…でしょう（What a ～）', 2), ('(4)', '私が買った本', 1)],
    extra=dougu('並べかえの順番', flow('日本文を<b>かたまり</b>に分ける', '型を思い出す', '全部並べる', '!<b>4番目</b>を数える')))
A = dict(half=True)
q1 = card(s, 1, '(1)', 'だれがとったのか教えて', '「<b>私に教えて</b>」＋「<b>だれがとったのか</b>」の2つをつなぐ。',
    ('Tell me ＋ who ＋ 動き', tiles([('Tell me', '私に教えて', 1, '①'), ('who', 'だれが', 2, '②'), ('took', 'とった', 4, '③'), ('these pictures', 'これらの写真を', 0, '④')])),
    ('Tell me（教えて）から始める。', '「～して」とたのむ文は、<b>動きの言葉</b>で始める。'),
    [('並べて数える', boxes([('Tell', 'オ', 'a'), ('me', 'ア', 'a'), ('who', 'エ', 'a'), ('took', 'ウ', 'a'), ('these', 'イ', 'a'), ('pictures.', '写真', 'fix')]) + '<p>4番目 ＝ <span class="r">took（ウ）</span>。</p>')],
    ['日本語の順で who から始める。→ 英語は「教えて」が<b>先</b>。'], toan=['Tell me who took these pictures.'], **A)
q2 = card(s, 2, '(2)', 'この部屋を使ってもいい', '「あなたたちは」＋「使ってもいい」＋「この部屋を」の順に並べる。',
    ('may ＋ 動き ＝ ～してもいい', tiles([('You', 'あなたたちは', 1, 'だれが'), ('may use', '使ってもいい', 4, 'どうする'), ('this room', 'この部屋を', 2, '何を')])),
    ('「だれが」＝ You を最初に置く。', '英語は「だれが → どうする → 何を」の順。'),
    [('並べて数える', boxes([('You', 'イ', 'a'), ('may', 'ウ', 'a'), ('use', 'オ', 'a'), ('this', 'ア', 'a'), ('room', 'エ', 'a')]) + '<p>4番目 ＝ <span class="r">this（ア）</span>。</p>')],
    ['May you と始める。→ それは質問の形。最後が「。」なので You may。'], toan=['You may use this room.'], **A)
q3 = card(s, 3, '(3)', 'なんて美しい山なんでしょう', '「<b>なんて美しい山</b>」＋「<b>これは</b>（です）」の順に並べる。',
    ('What a ＋ ようす ＋ 名前 ＋ this is !', tiles([('What a', 'なんて', 3, '①'), ('beautiful', '美しい', 2, '②'), ('mountain', '山', 1, '③'), ('this is', 'これは～だ', 4, '④')])),
    ('What a を最初に置く。', '「なんて～でしょう！」とおどろく文は、What で始まる。'),
    [('並べて数える', boxes([('What', 'オ', 'a'), ('a', 'ア', 'a'), ('beautiful', 'エ', 'a'), ('mountain', 'イ', 'a'), ('this', 'カ', 'a'), ('is', 'ウ', 'a')]) + '<p>4番目 ＝ <span class="r">mountain（イ）</span>。</p>')],
    ['最後を is this にする。→ 質問ではないので <b>this is</b>。'], toan=['What a beautiful mountain this is!'], **A)
q4 = card(s, 4, '(4)', '私が先月買った本', '「<b>本は</b>とても面白い」を先に作り、「私が先月買った」を本の<b>うしろ</b>につける。',
    ('説明は名前のうしろ', two('日本語', '<p>［私が先月買った］<b>本</b></p>', '英語', '<p><b>the book</b> [I bought last month]</p>') + '<p>日本語と<b>逆</b>になる。</p>'),
    ('「何が、どうだ」を見つける。', '文の中心は「本は → 面白い」。買った話は、本の説明。'),
    [('中心を作る', tiles([('The book', '本は', 1), ('is', '～だ', 4), ('very funny', 'とても面白い', 2)])),
     ('説明を入れて数える', boxes([('The book', 'ウ', 'a'), ('I', 'ア', 'a'), ('bought', 'イ', 'a'), ('last month', 'カ', 'a'), ('is', 'エ', 'a'), ('very funny', 'オ', 'a')]) + '<p>4番目 ＝ <span class="r">last month（カ）</span>。</p>')],
    ['I bought the book から始める。→「本は面白い」の is が入れられなくなる。', 'last month を2つと数える。→ 記号は<b>1つ</b>。'], toan=['The book I bought last month is very funny.'], **A)
CARDS = [HEAD, NP(q1, q2), NP(q3, q4)]
