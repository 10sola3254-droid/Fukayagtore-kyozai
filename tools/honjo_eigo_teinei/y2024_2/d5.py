# -*- coding: utf-8 -*-
from nt2 import *
s = Src(5)
PH = dt(['記号', '英語', '意味'], [
    ['<b>ア</b>', "<b>Don't worry</b>", '心配しないで'], ['イ', 'Where is it', 'それはどこ'], ['<b>ウ</b>', "<b>That's impossible</b>", 'それはありえない'], ['エ', 'How do you know', 'どうして知っているの'],
    ['オ', "Let's worry", '心配しよう'], ['<b>カ</b>', '<b>What do you mean</b>', 'どういう意味'], ['<b>キ</b>', "<b>What's wrong</b>", 'どうしたの'], ['ク', "That's possible", 'それはありえる']])
HEAD = head(s, '対話文（スマートフォンがない！）', '帰ろうとしたとき、<b>マサヤ</b>のスマートフォンが見つからない。<b>セイヤ</b>といっしょに考えるが、マサヤは<b>くつ</b>をはきかえるのも忘れていた。スマートフォンは、自分の<b>ポケット</b>の中にあった。',
    [('( 1 )', '「しまった！」と聞いて', 3), ('( 2 )', '「くつのとき落とした」と言われて', 2), ('( 3 )', '「どうしたらいい？」と聞かれて', 3), ('( 4 )', 'ことわざを聞いて', 2)],
    extra=dougu('選択肢の意味を先に見る', PH) + dougu('解き方', flow('空らんの<b>前</b>を読む', '空らんの<b>あと</b>を読む', '!両方につながる返事')))
def c(i, *a, **k):
    return card(s, i, f'( {i} )', *a, half=True, q=f'空らん ( {i} ) に入るものを、ア〜クから選ぶ。', **k)
q1 = c(1, '「しまった！」と聞いて', '「しまった！」と言った友だちに、<b>声をかける</b>言葉を選ぶ。',
    ("What's wrong? ＝ どうしたの？", flow('こまっている人', "!What's wrong?") + '<p>wrong ＝ 悪い・まちがった。「何が悪いの？」→「<b>どうしたの？</b>」</p>'),
    ('空らんのあとの「何かなくしたの？」を読む。', 'まだ何があったのか知らない。だから、たずねる言葉が入る。'),
    [('前とあとを読む', wg('*Oh no!', 'しまった！', '', spk='Masaya') + wg("!What's wrong?|Did you lose|something?", 'どうしたの？|なくしたの|何か', '', spk='Seiya'))],
    ['イ Where is <b>it</b> を選ぶ。→ まだ何の話か分からないので、「それ」と言えない。'], note='どうしたの')
q2 = c(2, '「くつのとき落とした」と言われて', '「くつをはきかえたときに落としたんだよ」への返事を選ぶ。',
    ('im- は「～ない」', two('possible', '<p>ありえる・できる</p>', '<span>impossible</span>', '<p>ありえ<b>ない</b>・でき<b>ない</b></p>')),
    ('空らんのあとの「まだ上ばきをはいている」を読む。', 'くつをはきかえて<b>いない</b>。だから、そのとき落とすはずがない。'),
    [('前とあとを読む', wg('You probably dropped it|*when you changed|your shoes.', 'たぶん落とした|はきかえたときに|くつを', '', spk='Seiya') + wg("!That's impossible!|I'm still wearing|*my indoor shoes.", 'ありえない！|まだはいている|上ばきを', '', spk='Masaya'))],
    ["ク That's possible を選ぶ。→ <b>im</b> がないと「ありえる」。反対の意味。"], note='それはありえない')
q3 = c(3, '「どうしたらいい？」と聞かれて', 'こまっている友だちを<b>落ち着かせる</b>言葉を選ぶ。',
    ("Don't と Let's", two("Don't worry", '<p>心配<b>しないで</b></p>', "Let's worry", '<p>心配<b>しよう</b></p>')),
    ('空らんのあとの「教室をもう一度見よう」を読む。', '助けようとしている。だから、はげます言葉が合う。'),
    [('前とあとを読む', wg('*What should I do?', 'どうしたらいい？', '', spk='Masaya') + wg("!Don't worry.|Let's check|the classroom|again.", '心配しないで|見てみよう|教室を|もう一度', '', spk='Seiya'))],
    ["オ <b>Let's</b> worry を選ぶ。→ worry だけを見て決めない。"], note='心配しないで')
q4 = c(4, 'ことわざを聞いて', '知らない<b>英語のことわざ</b>を聞いたマサヤが、何とたずねたのかを選ぶ。',
    ('mean ＝ 意味する', flow('What do you <b>mean</b>?<small>どういう意味？</small>', '!It <b>means</b> ～<small>～という意味だよ</small>')),
    ('空らんのあとの It means（～という意味だ）を読む。', '答えに means がある。質問にも mean があるはず。'),
    [('前とあとを読む', wg("*All's well|*that ends well.", 'すべてよし|終わりがよければ', '', spk='Seiya') + wg('!What do you mean?', 'どういう意味？', '', spk='Masaya') + wg('*It means|everything is okay|in the end.', 'それは意味する|すべてうまくいく|最後には', '', spk='Seiya'))],
    ['エ How do you <b>know</b> を選ぶ。→「どうして知っているの」。答えと合わない。'], note='どういう意味')
CARDS = [HEAD, NP(q1, q2), NP(q3, q4)]
