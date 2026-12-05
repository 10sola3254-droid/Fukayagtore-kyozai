import fitz,sys,re
d=fitz.open(sys.argv[1]); titles=[l for l in sys.argv[2:]]
for i,p in enumerate(d):
    bl=[b for b in p.get_text('blocks') if b[1]<760]
    bl.sort(key=lambda b:(b[1],b[0]))
    first=bl[0][4].strip().split('\n')[0] if bl else ''
    sizes=[]
    for b in p.get_text('dict')['blocks']:
        for l in b.get('lines',[]):
            for s in l['spans']:
                if s['size']>17 and s['bbox'][1]<120: sizes.append(s['text'])
    fsz=0
    for b in sorted(p.get_text('dict')['blocks'],key=lambda b:b['bbox'][1]):
        for l in b.get('lines',[]):
            for s in l['spans']:
                if s['text'].strip(): fsz=s['size']; break
            if fsz: break
        if fsz: break
    ok = fsz>17 or first.startswith('大問')
    print(i+1, 'OK ' if ok else '★続き', first[:40])
