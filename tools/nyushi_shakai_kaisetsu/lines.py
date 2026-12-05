import fitz,sys
d=fitz.open(sys.argv[1])
for pn in [int(x) for x in sys.argv[2].split(',')]:
    p=d[pn-1]; L=[]
    for b in p.get_text('dict')['blocks']:
        for l in b.get('lines',[]):
            t=''.join(s['text'] for s in l['spans']).strip()
            if t: L.append((round(l['bbox'][1]),round(l['bbox'][3]),round(l['bbox'][0]),t[:8]))
    L.sort()
    print(f"P{pn}: "+' '.join(f"{a}-{b}:{t}" for a,b,x,t in L if x<140))
