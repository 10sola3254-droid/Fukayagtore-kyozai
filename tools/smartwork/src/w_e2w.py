"""英語の学校ワーク 中2 川本中（NEW HORIZON 2 準拠。Unit 5〜7）。中身は e2w.txt。型は ew.py（2026-12-25）"""
from ew import *
EIGO = 1; ALLT = 'Unit 5〜Unit 7'
ek.TTL.clear(); ek.TTL.update({'語句': '語句カクニン', '基本': '基本ワーク ', '発展': '発展ワーク ', '場面': '場面別！英作文', 'A1': 'Ａ 押さえよう！新出単語', 'A2': 'Ａ 使いこなそう！重要表現', 'A3': 'Ａ 使ってみよう！', 'B': 'Ｂ 文法・表現確認 ', '練習': '練習問題', 'Q': 'Ｑ', 'ス': 'シャッフルテスト ', '会話': '使える！モデル表現', '作文': 'メモを見て書こう', 'M': '問題 '})
def _kz(it):
    s = it['S'][0]; w = s['parts'][0]; k = int(not w.endswith('s'))
    return ('1つ、2つと[[数えられる]]名詞なので、s をつけて複数形にする。' if not k else '[[数えられない]]名詞なので、some・a lot of があっても s をつけない。'), '数えられる？ 数えられない？', cards([('数えられる', '複数形にする', 'games・cats'), ('数えられない', 'そのまま', 'milk・homework・money')], k)
G['kz'] = _kz
TB('tr', '電車の案内で使う言い方', [('Could you tell me how to get to ～?', '～への行き方を教えてくださいませんか', r'Could you'), ('Take the ～ Line.', '～線に乗ってください', r'Take the'), ('change trains', '電車を乗りかえる', r'change'), ('Which line should I take?', 'どの路線に乗ればよいですか', r'Which line'), ("It'll take about ～ minutes.", '約～分かかります', r"It'll"), ('It is ～ stops from here.', 'ここから～駅です', r'stops'), ('Shall I ～?', '（私が）～しましょうか', r'Shall')])
TB('shp', '買い物で使う言い方', [('May I help you?', '何かおさがしですか（店員）', r'May'), ("I'm looking for ～.", '～をさがしています', r"I'm looking"), ('How about this one?', 'これはどうですか', r'How\]? ?\[?about'), ('Do you have a smaller size?', 'もっと小さいサイズはありますか', r'do you have'), ('What color are you looking for?', '何色をおさがしですか', r'color'), ('Can I try this on?', '試着してもよいですか', r'try'), ('How much is it?', 'いくらですか', r'much')])
for _n in list(G): G[_n] = _safe(G[_n], _n)
load('2w'); done()
