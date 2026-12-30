import sys,re,json,glob,os,shutil,concurrent.futures as cf
os.environ['NAV_OCR_DIR']='/home/claude/cz/pg/ocr'
sys.path.insert(0,'/home/claude/fukayagtore-kyozai/tools')
import make_nav_map as N, fitz
fitz.TOOLS.mupdf_display_errors(False)
Z=N.Z2H; MARU='⑴⑵⑶⑷⑸⑹⑺⑻⑼⑽⑾⑿⒀⒁⒂⒃'
E=[]   # (回,教科,g/s,問題,解説,やさしい)
D={1:('eng_g eng_s','math_g math_s','sci','soc','jpn'),2:('eng_gakuryoku eng_sentaku','math_gakuryoku math_sentaku','sci','soc','jpn'),3:('eng_g eng_s','math_g math_s','sci','soc','jpn'),4:('eigo_g eigo_s','suugaku_g suugaku_s','rika','shakai','kokugo'),5:('eigo_g eigo_s','suugaku_g suugaku_s','rika','shakai','kokugo')}
for n in D:
    for k,v in zip(('eigo','sugaku','rika','shakai','kokugo'),D[n]):
        for i,b in enumerate(v.split()): E.append((n,k,'gs'[i],'chokuzen/%d/%s'%(n,b)))
def lines(pg):
    H=pg.rect.height
    for b in pg.get_text('dict')['blocks']:
        for l in b.get('lines',[]):
            t=''.join(s['text'] for s in l['spans']).replace('\xa0',' ').strip().translate(Z)
            for i,c in enumerate(MARU): t=t.replace(c,'(%d)'%(i+1))
            yield l['bbox'][0],l['bbox'][1]/H,max(s['size'] for s in l['spans']),t
def lab(r):
    r=r.strip()
    m=re.match(r'^問\s*(\d+)',r)
    if m: return int(m[1]),'問'+m[1],'q'
    m=re.match(r'^No\.?\s*(\d+)',r)
    if m: return int(m[1]),'No.'+m[1],'n'
    m=re.match(r'^\((\d+)\)',r)
    if m: return int(m[1]),'(%s)'%m[1],'p'
def clean(o):
    o.sort(key=lambda m:(m[0],m[1])); out=[];seen=set()
    for p,y,d,s,l in o:
        if (d,0) not in seen: seen.add((d,0)); out.append([p,max(0,round(y-.008,3)),d,0,''])
        if s and (d,s) not in seen: seen.add((d,s)); out.append([p,max(0,round(y-.008,3)),d,s,l])
    return out
def yasa(path):
    o=[]
    for i,pg in enumerate(fitz.open(path)):
        for x,y,z,t in lines(pg):
            m=re.match(r'^大問\s*(\d)\s*(.*)$',t)
            if m and 10.5<=z<13:
                a=lab(m[2]); o.append((i+1,y,int(m[1]),a[0] if a else 0,a[1] if a else ''))
    return clean(o)
def kai(path,k):
    o=[];cur=0
    for i,pg in enumerate(fitz.open(path)):
        L=sorted(lines(pg),key=lambda r:(round(r[1],2),r[0]))
        if k=='sugaku':
            hd=[t for x,y,z,t in L if y<.06 and '大問' in t]
            if not hd: continue
            m=re.search(r'大問\s*(\d)((?:\s*\(\d+\)[〜~・]?)*)',hd[0]); cur=int(m[1]); ns=[int(v) for v in re.findall(r'\((\d+)\)',m[2])]
            if '〜' in m[2]: ns=list(range(ns[0],ns[-1]+1))
            for j,n in enumerate(ns or [0]):
                y=next((y for x,y,z,t in L if x<60 and 10<z<11.2 and t.startswith('(%d)'%n)),None) if j or len(ns)>1 else 0
                o.append((i+1,0 if j==0 else (y if y is not None else 0),cur,n,'(%d)'%n if n else ''))
        else:
            for x,y,z,t in L:
                if k=='kokugo' and .8<y: continue
                m=re.match(r'^大問\s*(\d)',t)
                if m and x<100 and (z>=8.8):
                    cur=int(m[1]); o.append((i+1,y,cur,0,'')); continue
                a=lab(t)
                if a and cur and x<110 and a[2]!='p' and (z>=(10.5 if k in('rika','shakai','kokugo') else 8.9)): o.append((i+1,y,cur,a[0],a[1]))
    return clean(o)
def yomi(path):
    o=[]
    for i,pg in enumerate(fitz.open(path)):
        for x,y,z,t in lines(pg):
            m=re.match(r'^読み方マップ\s*大問\s*(\d)',t)
            if m: o.append((i+1,0,int(m[1]),0,''))
    return clean(o)
def struct(nav):
    S={}
    for p,y,d,s,l in nav:
        S.setdefault(d,[])
        if s: S[d].append((s,l,{'問':'q','N':'n','(':'p'}[l[0]]))
    return [(d,sorted(v)) for d,v in sorted(S.items())]
