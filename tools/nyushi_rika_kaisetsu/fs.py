import fitz,sys,collections
d=fitz.open(sys.argv[1]); c=collections.Counter(); ex={}
for i,p in enumerate(d):
    for b in p.get_text('dict')['blocks']:
        for l in b.get('lines',[]):
            for s in l['spans']:
                if s['bbox'][1]>800: continue
                k=round(s['size'],1); c[k]+=len(s['text'])
                if k<10: ex.setdefault(k,[]).append((i+1,s['text'][:20]))
print(sorted(c.items()))
for k,v in ex.items(): print(k,v[:8])
