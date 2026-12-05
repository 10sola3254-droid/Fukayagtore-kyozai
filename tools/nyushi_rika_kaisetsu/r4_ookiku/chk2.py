import pymupdf as f, sys
d=f.open(sys.argv[1])
for i,p in enumerate(d):
    t=[l for b in p.get_text('dict')['blocks'] if b['type']==0 for l in b['lines'] if l['bbox'][1]<780]
    t.sort(key=lambda l:l['bbox'][1])
    first=''.join(s['text'] for s in t[0]['spans']) if t else ''
    if not (first.startswith('大問') or first.startswith('中3') or first.startswith('問')): print('★',i+1,first[:40])
