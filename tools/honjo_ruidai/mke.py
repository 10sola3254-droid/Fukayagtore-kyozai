# 使い方: python3 mke.py 2026_1 [大問…] → public/materials/honjo-2026-1-eigo-ruidai-N.pdf と titles_eigo.json
import sys, os, json, importlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import he
key = sys.argv[1]; yr, k = key.split('_')
KAI = ('推薦第%s回' if int(yr) < 2025 else '第%s回') % k
N = importlib.import_module('e' + key)
tp = os.path.join(HERE, 'titles_eigo.json')
tt = json.load(open(tp)) if os.path.exists(tp) else {}
for d in [int(x) for x in sys.argv[2:]] or range(1, 7):
    M = getattr(N, 'D%d' % d)
    he.build(M, key, d, KAI, os.path.join(HERE, '../../public/materials/honjo-%s-%s-eigo-ruidai-%d.pdf' % (yr, k, d)))
    tt.setdefault(key, {})[str(d)] = M.title
json.dump(tt, open(tp, 'w'), ensure_ascii=False, indent=0, sort_keys=True)
if he.MISS: print('⚠ カタカナがない語:', ' '.join(sorted(he.MISS)))
if '-k' in os.environ.get('SHOW', ''): print(' '.join('%s=%s' % z for z in sorted(he.SEEN.items())))
