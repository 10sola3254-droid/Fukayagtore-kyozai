"""python3 where.py ページ 文字列 … → その文字列の列の x 範囲（本文の範囲を決めるときに使う）"""
import sys
from shots import locate, tiers
p = int(sys.argv[1])
print('tiers', tiers(p))
for ph in sys.argv[2:]:
    try:
        pp, rs, e, s = locate([p], ph); print(ph, '→', [(int(r[0]), int(r[1]), int(r[2]), int(r[3])) for r in rs], 'err', e, s)
    except Exception as ex: print(ph, 'なし', ex)
