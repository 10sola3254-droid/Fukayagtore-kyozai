import pymupdf,re,os
EX=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../')+'public/materials/nyushi-2025-kokugo-mondai-c2.pdf'
ex=pymupdf.open(EX)
_idx={}
def idx(pi):
    if pi in _idx: return _idx[pi]
    p=ex[pi]; m=p.rotation_matrix; ch=[]
    for b in p.get_text('rawdict')['blocks']:
        for l in b.get('lines',[]):
            for s in l['spans']:
                if s['size']>=8:
                    for c in s['chars']:
                        if c['c'].strip() and ord(c['c'][0])>=32: ch.append((c['c'],pymupdf.Rect(c['bbox'])*m))
    _idx[pi]=(''.join(c for c,_ in ch),[r for _,r in ch]); return _idx[pi]
def norm(s): return re.sub(r'\s','',s)
def find(pages,phrase,nth=0):
    ph=norm(phrase); hits=[]
    for pi in pages:
        s,rs=idx(pi); st=0
        while True:
            k=s.find(ph,st)
            if k<0: break
            hits.append((pi,rs[k:k+len(ph)])); st=k+1
    if len(hits)<=nth: return None
    pi,rs=hits[nth]
    # merge into column rects
    out=[]
    for r in rs:
        if out and abs(r.x0-out[-1].x0)<3 and r.y0-out[-1].y1<6: out[-1]|=r
        else: out.append(pymupdf.Rect(r))
    return pi,out,len(hits)
def tiers(pi):
    s,rs=idx(pi)
    ys=sorted((r.y0,r.y1) for r in rs)
    # cluster by gaps in y coverage
    segs=[]
    for a,b in ys:
        if segs and a<=segs[-1][1]+12: segs[-1][1]=max(segs[-1][1],b)
        else: segs.append([a,b])
    return [s for s in segs if s[1]-s[0]>60]
