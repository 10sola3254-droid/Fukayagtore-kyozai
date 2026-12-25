"""地理（日本の諸地域）中2 藤沢中・川本中・江南中のワークで使う共通の部品。W(大問, ページ, 題, 範囲, 色, 問) と YL。言葉の説明は kg.py・kj.py・g2f_dic.txt"""
import re
from hk import *
import hz, kg, kj
from jl import *
hz.OPT.update(ruler=False, geo=True, world=False)
RIKA = 1; ALLT = '日本の諸地域'
pl('''
五島列島 129.0,32.85 e
霧島山 130.86,31.93 n
雲仙岳 130.3,32.76 s
水俣 130.4,32.21 w
福岡 130.4,33.59 n
淡路島 134.85,34.4 w
浜田 132.08,34.9 n
大阪湾 135.2,34.5 s
鳥取 134.24,35.5 n
和歌山 135.17,34.22 w
奈良 135.8,34.68 e
広島 132.45,34.39 s
伊勢湾 136.7,34.85 e
''')
def W(name, p, ttl, reg, col, items): CK(name, ttl, p, reg, col, items, card=False)
dic(open(__file__.replace('gh.py', 'g2f_dic.txt'), encoding='utf8').read())
_YL = YL
def YL(n, x, ys, ans, p=None):
    """図（〔…）の中の「|」では切らない"""
    ans = ans.strip().replace('\n', '\\n')
    if '〔' in ans: ans = '\n'.join(x if '〔' in x else x.replace('|', '\n') for x in re.sub(r'\|(?=[^|〔]*＝＝)|(?<=〕)\|', '\n', ans).split('\n'))
    return _YL(n, x, ys, ans, p)
