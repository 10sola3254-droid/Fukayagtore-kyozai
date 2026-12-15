import pymupdf,re,html,difflib,os
EX=os.path.join(os.path.dirname(os.path.abspath(__file__)),'src22','kokugo22_rot.pdf')
OCR=os.path.join(os.path.dirname(os.path.abspath(__file__)),'ocr22')
ex=pymupdf.open(EX)
_idx={}
S=72/300
def idx(pi):
    if pi in _idx: return _idx[pi]
    fn=f'{OCR}/p{pi}.hocr'
    if not os.path.exists(fn): _idx[pi]=('',[]); return _idx[pi]
    from html.parser import HTMLParser
    words=[]
    class P(HTMLParser):
        def __init__(s):
            super().__init__(); s.cur=None; s.inc=False
        def handle_starttag(s,tag,a):
            a=dict(a); c=a.get('class','')
            if c=='ocrx_word':
                m=re.search(r'bbox (\d+) (\d+) (\d+) (\d+)',a.get('title','')); s.cur=[tuple(map(int,m.groups())),[]]; words.append(s.cur); s.inc=True
            elif c=='ocrx_cinfo': s.inc=True
        def handle_endtag(s,tag): s.inc=False
        def handle_data(s,d):
            if s.inc and s.cur is not None and d.strip(): s.cur[1].append(d.strip())
    P().feed(open(fn).read()); chars=[]
    for (x0,y0,x1,y1),cs in words:
        cs=[c for c in ''.join(cs)]
        n=len(cs)
        if not n: continue
        vert=(y1-y0)>=(x1-x0)*0.9
        for i,c in enumerate(cs):
            if vert: r=pymupdf.Rect(x0,y0+(y1-y0)*i/n,x1,y0+(y1-y0)*(i+1)/n)
            else: r=pymupdf.Rect(x0+(x1-x0)*i/n,y0,x0+(x1-x0)*(i+1)/n,y1)
            chars.append((c,r*S))
    _idx[pi]=(''.join(c for c,_ in chars),[r for _,r in chars]); return _idx[pi]
def norm(s): return re.sub(r'\s','',s)
def _merge(rs):
    out=[]
    for r in rs:
        if out and abs(r.x0-out[-1].x0)<4 and r.y0-out[-1].y1<8: out[-1]|=r
        else: out.append(pymupdf.Rect(r))
    return out
MANUAL={'倫理の存在論というものが、論じるに足る重要な問題であるとまじめに考える人たち':(9,[pymupdf.Rect(302,96,315,376)]),'俺は開いたままの本の上につっぷした':(1,[pymupdf.Rect(358,93,370,242)])}
def find(pages,phrase,nth=0,minr=0.6):
    if phrase in MANUAL and MANUAL[phrase][0] in pages: return MANUAL[phrase][0],MANUAL[phrase][1],1
    ph=norm(phrase); hits=[]
    for pi in pages:
        s,rs=idx(pi); st=0
        while True:
            k=s.find(ph,st)
            if k<0: break
            hits.append((1.0,pi,k,len(ph))); st=k+1
    if len(hits)>nth:
        _,pi,k,n=hits[nth]; return pi,_merge(idx(pi)[1][k:k+n]),len(hits)
    best=None
    for pi in pages:
        s,rs=idx(pi); n=len(ph)
        for k in range(0,max(1,len(s)-n+1)):
            for dn in (0,-1,1,-2,2):
                w=s[k:k+n+dn]
                if not w: continue
                r=difflib.SequenceMatcher(None,ph,w,autojunk=False).ratio()
                if best is None or r>best[0]: best=(r,pi,k,n+dn)
    if best and best[0]>=minr:
        r,pi,k,n=best; return pi,_merge(idx(pi)[1][k:k+n]),-round(r,2)
    return None
def tiers(pi):
    s,rs=idx(pi)
    return [[min(r.y0 for r in rs),max(r.y1 for r in rs)]]
