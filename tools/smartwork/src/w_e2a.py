"""英語の学校ワーク 中2 明戸中（NEW HORIZON 2 準拠・めきめき English 2。Unit 6-4〜Let's Read 3）。中身は e2a.txt。型は ew.py（2026-12-25）"""
from ew import *
EIGO = 1; ALLT = "Unit 6〜Let's Read 3"
ek.TTL.clear(); ek.TTL.update({'ふり返り': 'ふり返り', '確認': '教科書の確認', 'S': 'Step ', '作': '表現しよう', '単1': '単語・連語の練習 1', '単2': '単語・連語の練習 2', 'M': 'まとめ ', '読解': '長文', '案内': 'メニューを読もう'})
ek.ttl = lambda n: next((b + n[len(a):] for a, b in ek.TTL.items() if n.startswith(a)), n)
def _isa(it):
    pl = _pl(it); m = re.search(r"(\S+(?: songs)?) (is|are|am) ", pl.split('Kai. ')[-1]); sj, b = m[1], m[2]
    return f'「～です」は be動詞。主語に合わせて am・are・is をえらぶ。', 'be動詞をえらぶ', stack(form((sj, '主語'), (b, 'be動詞', 1)), cards([('I', 'am'), ('you・2人（2つ）以上', 'are'), ('1人・1つ', 'is')], ('am', 'are', 'is').index(b)))
G['isa'] = _isa
for _n in list(G): G[_n] = _safe(G[_n], _n)
load('2a'); done()
