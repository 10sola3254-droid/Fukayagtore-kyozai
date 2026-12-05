import csv,os
_c={}
def chars(page):
    if page in _c: return _c[page]
    f=f'/tmp/ocr24/p{page}.tsv'; lines={}
    with open(f) as fh:
        for r in csv.DictReader(fh,delimiter='\t',quoting=csv.QUOTE_NONE):
            if r['level']!='5' or not r['text'].strip(): continue
            t=r['text'].strip(); k=(r['block_num'],r['par_num'],r['line_num'])
            l,tp,w,h=[int(r[x]) for x in ('left','top','width','height')]
            n=len(t)
            for i,ch in enumerate(t):
                lines.setdefault(k,[]).append((ch,l+w*i/n,tp,l+w*(i+1)/n,tp+h))
    out=[]
    for k,cs in lines.items():
        s=''.join(c[0] for c in cs); out.append((s,cs))
    _c[page]=out; return out
def norm(s): return s.replace(' ','').replace('，',',').replace('．','.')
def ofind(page,text,within=None):
    K=72/300; res=[]
    t=norm(text)
    for s,cs in chars(page):
        cs2=[c for c in cs if c[0]!=' ']; s2=''.join(c[0] for c in cs2)
        i=s2.find(t)
        while i>=0:
            sub=cs2[i:i+len(t)]
            r=(min(c[1] for c in sub)*K,min(c[2] for c in sub)*K,max(c[3] for c in sub)*K,max(c[4] for c in sub)*K)
            if not within or (r[1]>=within[0]-2 and r[3]<=within[1]+2): res.append(r)
            i=s2.find(t,i+1)
    return res
if __name__=='__main__':
    import sys
    for s,cs in chars(int(sys.argv[1])):
        print(round(cs[0][2]*72/300),round(cs[0][1]*72/300),s)
