"""地理 学校ワーク 中2 川本中（p.42〜45・48〜69・74〜80）。藤沢中と同じワークなので、中身は w_g2f.py を使い、位置だけ川本中のスキャンに合わせる"""
import w_g2f as _f, rk, remap
from w_g2f import *
_T = {**{i: ('chubu-kanto', i) for i in range(1, 11)}, **{i: ('tohoku-hokkaido', i - 10) for i in range(11, 27)}, **{i: ('yougo', i - 26) for i in range(27, 34)}}
remap.remap({(_f.FB, a): (f'shakai-chiri-work-kawa2-{n}.pdf', b) for a, (n, b) in _T.items()}, 'g2w')
