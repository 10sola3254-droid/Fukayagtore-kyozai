"""spec の各マーカーが見つかるか・どこに当たったかを出す。TSY=2025 python3 check.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'y' + os.environ['TSY']))
from spec import Q
from locate import find
from shots import span
for k, v in Q.items():
    for pc in v['pieces']:
        for m in pc:
            if m.get('rects'): print(k, m['k'], 'rects'); continue
            full = m['t'].replace('［', '').replace('］', '')
            try:
                b, e, s = find(m['p'], full, maxerr=len(full) * 0.6)
                print(f"{k} {m['k']} err={e}/{len(full)} {'!!' if e > len(full) * 0.35 else ''} OCR={s}", span(m['p'], m['t'])[:1])
            except Exception as ex: print(k, m['k'], 'NG', ex)
