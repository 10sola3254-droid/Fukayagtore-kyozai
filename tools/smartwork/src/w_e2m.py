"""英語の学校ワーク 中2 三尻中（Here We Go! 2 準拠。Unit 5-3〜Daily Life 6）。中身は e2m.txt。型は ew.py（2026-12-25）"""
from ew import *
EIGO = 1; ALLT = 'Unit 5〜Daily Life 6'
ek.TTL.update({'文法': '文法 '})
def _it(it):
    pl = _pl(it); m = re.search(r"\b(?:It is|It's|Is it) (\w+)(?: for (\w+))? to (\w+)", pl); a, p, v = m.groups(); q = 'Is it' in pl
    B = ([('Is it', '～ですか', 1)] if q else [('It is', '形だけの主語', 1)]) + [(a, '様子')] + ([(f'for {p}', '（人）にとって', 1)] if p else []) + [(f'to {v}', '…すること', 1)]
    return f'「…するのは～です」は [[It is ＋ 様子 ＋ {"for 人 ＋ " if p else ""}to ＋ 動詞のもとの形]]。It は「それは」と訳さず、「～すること」（to {v} …）からあとに訳す。', 'It is ～ to … の形', stack(form(*B), *([cards([('私に', 'for me'), ('彼に', 'for him'), ('彼女に', 'for her'), ('私たちに', 'for us'), ('彼らに', 'for them')], ['me', 'him', 'her', 'us', 'them'].index(p))] if p else []))
G['it'] = _safe(_it, 'it')
@g('itx')
def _(it): return '自分で文を作る問題なので、答えは1つではない（上の答えは例）。', '文の形にあてはめて書く', _safe(_it, 'itx')(it)[2]
TB('jd', '助動詞の意味をくらべる', JD := [('must ～', '～しなければならない', r'\bmust (?!not)'), ('must not ～', '～してはいけない（禁止）', r"must not|mustn't"), ('have to ～ ／ has to ～', '～する必要がある・～しなければならない', r"^(?!.*n't).*\b(have|has) to"), ("don't have to ～ ／ doesn't have to ～", '～する必要はない・しなくてよい', r"n't have to"), ('can ～', '～することができる', r'\bcan\b'), ('May I ～?', '～してもよいですか', r'\bMay I')])
@g('jdx')
def _(it): w, t, f = G['jd'](it); return '自分で文を作る問題。' + w, t, f
TB('ph2', '2語でひとまとまりの動詞', [('go into ～', '～に入る', r'(?i)go into'), ('stay away from ～', '～から離れている', r'away from')])
TB('tr', '電車の案内で使う言い方', [('Could you tell me the way to ～?', '～への行き方を教えていただけますか', r'Could you'), ('Do you know how to ～?', '～する方法を知っていますか', r'how to'), ('Take ～ and get off at ….', '～に乗って、…で降りてください', r'(?i)get off'), ('Change to ～.', '～に乗り換えてください', r'Change'), ('Follow me, please.', '私についてきてください', r'Follow')])
TB('ta', '体調をきく・助言する言い方', [('You look ～.', '～のようですね（look ＋ 様子）', r'You look'), ('I think you should ～.', '～したほうがよいと思います', r'should'), ('Are you OK?', '大丈夫ですか', r'OK'), ('I feel ～.', '～と感じます（体調を言う）', r'feel'), ('Do you want ～?', '～がほしいですか', r'want'), ("I'll take 人 to 場所.", '人を場所へ連れて行きましょう', r'take')])
load('2m'); done()
