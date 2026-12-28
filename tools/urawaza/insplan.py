import json,re,os,glob
P='/home/claude/fukayagtore-kyozai/public/'
RM={'Ⅰ':1,'Ⅱ':2,'Ⅲ':3,'Ⅳ':4,'Ⅴ':5,'Ⅵ':6,'Ⅶ':7}
rom={'i':1,'ii':2,'iii':3,'iv':4,'v':5,'vi':6,'vii':7,'viii':8,'ix':9,'x':10}
def num(no):
    t=no.replace('大問','').strip();d=RM.get(t[0]) or int(re.match(r'\d+',t)[0]);t=re.sub(r'^([Ⅰ-Ⅶ]|\d+)','',t).strip()
    m=re.search(r'問(\d)(.?)',t)
    if m: return d,int(m[1]),{'⑴':1,'⑵':2}.get(m[2],0)
    m=re.findall(r'\(([ivx]+)\)',t)
    if m: return d,rom[m[-1]],0
    m=re.findall(r'\((\d+)\)',t)
    if m: return d,int(m[-1]),0
    m=re.search(r'[⑴-⒇]',t)
    if m: return d,ord(m[0])-ord('⑴')+1,{'②':2}.get(t[-1],0)
    return d,0,0
INS=[]
ORD='yuurika guusuu jigu kaikei kari touben hyoumen kaiten hachimen himo mannaka seisu ensui chokusen heikou taiseki seihoukei houbutsu tasuki tenbin seisankaku kaku'.split()
for f in glob.glob('ins/*.pdf'):
    k,y,n,t=os.path.basename(f)[:-4].split('|');INS.append((k,y,n,t,f))
def key(k,y):
    Y=y[:4]
    if k in('seichi','nousan','honjo'): r=re.search(r'第(\d)回',y)[1];return [f'{k}-{Y}-{r}-sugaku']
    if k=='tokyoseitoku': return [f'{k}-{Y}-sugaku']
    if k.startswith('rika'): return [f'K{Y}-rika']
    o=[]
    if '学力' in y: o.append(f'K{Y}-sugaku')
    if '選択' in y: o.append(f'K{Y}-sugaku-sentaku')
    return o
EX={}
for i in INS:
    for e in key(i[0],i[1]):
        n_=re.search(r'学校選択は([⑴-⒇])',i[2])   # 学校選択だけ番号がちがう問題
        EX.setdefault(e,[]).append(((num(i[2])[0],ord(n_[1])-ord('⑴')+1,0) if n_ and 'sentaku' in e else num(i[2]),i))
if __name__=='__main__':
    R=json.load(open(P+'materials.json'));U=[r['URL'] for r in R if r.get('教科') in('公立入試対策','私立入試対策') and re.search('sugaku|rika',r.get('URL','')) and re.search('kaisetsu|teinei',r.get('URL','')) and 'ruidai' not in r['URL']]
    PL={}
    for e,qs in sorted(EX.items()):
        if e.startswith('K') and int(e[1:5])<2024: continue
        s=e.replace('K','nyushi-');fs=[u for u in U if re.match(r'materials/'+s+r'-(?!sentaku)',u)]
        print(e,len(qs),[os.path.basename(f) for f in fs])
        for u in fs:
            d=json.load(open(P+u.replace('.pdf','.daimon.json')));nv=d.get('nav') or d.get('marks');out=[]
            for (a,b,c),i in sorted(qs,key=lambda q:(q[0],ORD.index(q[1][3]) if q[1][3] in ORD else 0)):
                c_=[j for j,n in enumerate(nv) if n[2]==a and (n[3]==b or n[3]//10==b and n[3]>9 and b<9)]
                if not c_: out.append(f'!!{a}-{b}');continue
                if b==0: j=max(j for j,n in enumerate(nv) if n[2]==a)
                else: j=max(c_)
                nx=nv[j+1] if j+1<len(nv) else None
                out.append(f'{a}-{b}{"-"+str(c) if c else ""}@{nv[j][0]}→{nx[:2] if nx else "end"}')
            print('   ',os.path.basename(u),len(d['pages']),sorted(d),out)
