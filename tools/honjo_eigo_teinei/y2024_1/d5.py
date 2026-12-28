# -*- coding: utf-8 -*-
from nt2 import *
s = Src(5)
PH = dt(['記号', '英語', '意味'], [
    ['ア', 'Oh, back then', 'ああ、あのころは'], ['イ', 'When will you', 'いつするの'], ['<b>ウ</b>', '<b>Yes and no</b>', 'そうでもあり、そうでもない'], ['<b>エ</b>', '<b>There is still time</b>', 'まだ時間はある'],
    ['オ', "There's not time", '時間がない'], ['<b>カ</b>', '<b>Oh no, my back</b>', 'ああ、背中が'], ['<b>キ</b>', '<b>Why not</b>', 'どうして（しなかったの）'], ['ク', 'Maybe yes', 'たぶんそう']])
HEAD = head(s, '対話文（ボランティアと宿題）', '<b>コウスケ</b>はきのう、公園のそうじをして<b>背中</b>を痛めた。宿題もまだ終わっていない。先生に出すのは<b>今朝</b>。リリアンといっしょに学校へ走るが、とちゅうで背中が痛くなる。',
    [('( 1 )', '「楽しかったね」と言われて', 2), ('( 2 )', '「やらなかった」と聞いて', 2), ('( 3 )', '「今朝出すんだよ」と言われて', 3), ('( 4 )', '走っているとちゅうで', 2)],
    extra=dougu('選択肢の意味を先に見る', PH) + dougu('解き方', flow('空らんの<b>前</b>を読む', '空らんの<b>あと</b>を読む', '!両方につながる返事')))
def c(i, *a, **k):
    return card(s, i, f'( {i} )', *a, half=True, q=f'空らん ( {i} ) に入るものを、ア〜クから選ぶ。', **k)
q1 = c(1, '「楽しかったね」と言われて', '「きのうは楽しかったよね？」への返事を選ぶ。',
    ('Yes and no ＝ 半分はい、半分いいえ', two('Yes（よかった）', '<p>そうじは好きだった</p>', 'no（よくなかった）', '<p>背中が痛い</p><p>宿題が終わらない</p>')),
    ('空らんのあとの <b>but</b>（でも）を見る。', 'but の前はよいこと、うしろは悪いこと。両方あると分かる。'),
    [('前とあとを読む', wg("*It was fun|doing volunteer work|yesterday,|wasn't it?", '楽しかった|ボランティア活動をして|きのう|そうでしょ？', '', spk='Liliane') + wg('!Yes and no.|I liked|cleaning the park,|*but|my back hurt.', 'どちらとも言える|好きだった|公園のそうじは|でも|背中が痛かった', '', spk='Kosuke'))],
    ['ク Maybe yes を選ぶ。→「たぶんそう」。悪いことの話につながらない。'], note='そうでもあり、そうでもない')
q2 = c(2, '「やらなかった」と聞いて', '「宿題をやろうと思ったけど、やらなかった」に返す言葉を選ぶ。',
    ('Why not? は「～ない」の文に返す', flow("I <b>didn't</b><small>やらなかった</small>", '!Why <b>not</b>?<small>どうして？</small>')),
    ('空らんのあとの、コウスケの答えを読む。', '答えが「つかれていたから」なら、質問は「なぜ」。'),
    [('前とあとを読む', wg("I thought|I would do it,|*but I didn't.", '思った|やろうと|でもやらなかった', '', spk='Kosuke') + wg('!Why not?', 'どうして？', '', spk='Liliane') + wg('*I was too tired.', 'つかれすぎていた', '', spk='Kosuke'))],
    ['イ <b>When</b> will you を選ぶ。→「いつ」と聞いたら、答えは時になるはず。'], note='どうしてしなかったの')
q3 = c(3, '「今朝出すんだよ」と言われて', '「宿題は<b>今朝</b>出すんだよ」に返す言葉を選ぶ。',
    ('still ＝ まだ', two('There is still time', '<p><b>まだ時間はある</b></p><p>→ 今からやる</p>', "There's not time", '<p><b>時間がない</b></p><p>→ もう無理</p>')),
    ('空らんのあとの I\'ll do it（やるよ）を読む。', '「やる」と言っているので、間に合うと思っている。'),
    [('前とあとを読む', wg('Everyone|must hand in|their homework|*this morning.', '全員が|出さないといけない|宿題を|今朝', '', spk='Liliane') + wg("!There is still time.|*I'll do it|when I get to school.", 'まだ時間はある|やるよ|学校に着いたら', '', spk='Kosuke'))],
    ["オ There's <b>not</b> time を選ぶ。→ 反対の意味。"], note='まだ時間はある')
q4 = c(4, '走っているとちゅうで', 'コウスケが<b>さけんだ</b>言葉を選ぶ。リリアンは、それを<b>聞きまちがえた</b>。',
    ('back の2つの意味', two('come back', '<p><b>もどって</b>来る</p>', 'my back', '<p>ぼくの<b>背中</b></p>')),
    ('最後のコウスケの言葉（I mean ～）を読む。', 'I mean ～ は「～と言いたいんだ」。言い直しているので、もとの言葉が分かる。'),
    [('前とあとを読む', wg('!Oh no,|!my back!', 'ああ|背中が！', '', spk='Kosuke') + wg('Okay,|we can|*come back|then.', 'わかった|できる|もどって来る|あとで', '', spk='Liliane') + wg("No,|I mean|*my back hurts.", 'ちがう|言いたいのは|背中が痛い', '', spk='Kosuke'))],
    ['ア Oh, back then を選ぶ。→「ああ、あのころは」。同じ back でも意味がちがう。'], note='ああ、背中が')
CARDS = [HEAD, NP(q1, q2), NP(q3, q4)]
