import sys;sys.path.insert(0,'.')
from tm import *
A=json.load(open('text_nav.json'));J='chokuzen/1/jpn';V={}
for n,(p,x,y) in {1:(5,1172,120),2:(5,864,120),3:(5,570,120),4:(6,1172,130),5:(6,862,130),6:(6,552,130)}.items(): V[n]=raw(J,p,x,y,20,38)
OUT={};S0=[]
for n,k,g,b in E:
    if k!='kokugo': continue
    S=struct(A[b][1]); pc=fitz.open('all/%s_mondai.pdf'%b).page_count
    pages=json.load(open('/home/claude/cz/src/j%d_mondai.daimon.json'%n))['pages']
    C=[];row=[]
    for i in range(1,pc+1):
        d=pages[i-1]
        if not d: continue
        a=page(b,i);s=a[int(a.shape[0]*.07):int(a.shape[0]*.24)]; hit=[]
        for q in dict((dd,len(v)) for dd,v in S) and range(1,7):
            r=cv2.matchTemplate(s,V[q],cv2.TM_CCOEFF_NORMED)
            for _ in range(6):
                _,v,_,(x,y)=cv2.minMaxLoc(r)
                if v<.76: break
                hit.append((v,x,q,y)); r[:,max(0,x-9):x+10]=0
        hit.sort(reverse=True);keep=[]
        for h in hit:
            if all(abs(h[1]-z[1])>12 for z in keep): keep.append(h)
        for h in sorted(keep,key=lambda h:-h[1]): C.append((i,d,h[2],round(float(h[0]),2)))
    nav=[];seen={};cnt=dict((d,len(v)) for d,v in S)
    for i,d in enumerate(pages):
        if d and d not in seen: seen[d]=0; nav.append([i+1,0,d,0,''])
        for c in C:
            if c[0]==i+1: seen[d]+=1; nav.append([i+1,0,d,seen[d],'問%d'%seen[d]])
    OUT[b]=nav; print(n,seen==cnt,seen)
json.dump(OUT,open('kk.json','w'))
