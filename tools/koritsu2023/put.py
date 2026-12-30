import json,re,os,shutil,sys,pymupdf
G='/home/claude/fukayagtore-kyozai/public/';I='/home/claude/mv/in/';O='/home/claude/mv/gen/out/';W='/home/claude/w/'
sys.path.insert(0,W);os.chdir(W)
import insert as X, insplan as IP
N=json.load(open('/home/claude/mv/nav23.json'))
def daimon(nv,n,keep=None):
    nv=[list(m) for m in nv];pages=[];a=0
    for p in range(1,n+1):
        L=[m for m in nv if m[0]==p and m[3]<900]
        if L: a=L[0][2] if (min(m[1] for m in L)<=.2 or not a) else a
        pages.append(a);a=L[-1][2] if L else a
    return {'keep':True,'pages':pages,'marks':[m[:4] for m in nv if m[3]<900],'nav':nv}
def save(name,js): json.dump(js,open(G+'materials/'+name[:-4]+'.daimon.json','w'),ensure_ascii=False,separators=(',',':'))
SUB=[('sugaku','sugaku'),('sugaku_s','sugaku-sentaku'),('eigo','eigo'),('eigo_s','eigo-sentaku'),('kokugo','kokugo'),('rika','rika'),('shakai','shakai')]
nm=lambda b,k:f'nyushi-2023-{b}-{k}.pdf'
npage=lambda p:len(pymupdf.open(p))
for a,b in SUB:
    for k,src in(('mondai',f'kako/2023/{a}_mondai.pdf'),('kaisetsu',f'kako/2023/{a}_kaisetsu.pdf'),('teinei',f'kako/2023/teinei/{a}.pdf'),('yomikata',f'kako/2023/yomikata/{a}.pdf')):
        if not os.path.exists(I+src): continue
        shutil.copy(I+src,G+'materials/'+nm(b,k));save(nm(b,k),daimon(N[src],npage(I+src)))
# 社会 くわしい解説（作り直し。位置は同じ）
shutil.copy(O+'shakai_kaisetsu.pdf',G+'materials/'+nm('shakai','kaisetsu'));save(nm('shakai','kaisetsu'),daimon(N['kako/2023/shakai_kaisetsu.pdf'],npage(O+'shakai_kaisetsu.pdf')))
# 国語：見出しを読んで位置を付けなおす
d=pymupdf.open(O+'kokugo_kaisetsu.pdf');H=[]
for i,p in enumerate(d):
    for b in p.get_text('dict')['blocks']:
        for l in b.get('lines',[]):
            t=''.join(s['text'] for s in l['spans']).strip();y=l['bbox'][1]/p.rect.height
            m=re.match(r'大問(\d)　',t)
            if m and max(s['size'] for s in l['spans'])>13 and '1文ずつ' not in t: H.append((i+1,y,'大問'+m[1]))
            m=re.match(r'(問\d[⑴⑵⑶]?)　',t)
            if m and y<.12: H.append((i+1,y,m[1]))
nv=[];j=0
old=N['kako/2023/kokugo_kaisetsu.pdf']
for r in old:
    w='大問%d'%r[2] if r[3]==0 else r[4]
    while H[j][2]!=w: print('とばし',H[j]);j+=1
    nv.append([H[j][0],r[1]]+r[2:]);j+=1
print('国語 残り',H[j:]);print([(a[0],b[0]) for a,b in zip(old,nv)])
shutil.copy(O+'kokugo_kaisetsu.pdf',G+'materials/'+nm('kokugo','kaisetsu'));save(nm('kokugo','kaisetsu'),daimon(nv,len(d)))
# 理科 やさしい解説：裏技ページをはさむ
js=json.load(open(O+'rika_teinei.daimon.json'))
S=N['kako/2023/teinei/rika.pdf'];lab=[r for r in S if r[3]<900]
assert [r[2:4] for r in lab]==[r[2:4] for r in js['nav']],[r[2:4] for r in js['nav']]
js['nav']=[a[:4]+[b[4]] for a,b in zip(js['nav'],lab)]
U=[('大問1 問4','hanbun',(1,4,0)),('大問1 問7','tani',(1,7,0)),('大問4 問4⑴','hiku',(4,4,1)),('大問4 問4⑵','hi',(4,4,2)),('大問5 問3','kimari',(5,3,0))]
ORDn=[]
for no,t,k in U:
    q=k[1]
    ORDn.append((k,('rika','2023年度 理科',no,t,W+f'ins/rika|2023年度 理科|{no}|{t}.pdf')))
X.I.ORD=['hanbun','tani','hiku','hi','kimari']
X.run(O+'rika_teinei.pdf',js,ORDn,G+'materials/'+nm('rika','teinei'))
J=json.load(open(G+'materials/'+nm('rika','teinei')[:-4]+'.daimon.json'))
T={r[4]:r[5:7] for r in S if r[3]>=900}
for r in J['nav']:
    if r[3]>=900: r[:]=r[:5]+T[r[4]]
save(nm('rika','teinei'),J);print([r for r in J['nav'] if r[2]==4 or r[3]>=900],npage(G+'materials/'+nm('rika','teinei')))
# 類題
R={}
for f in sorted(os.listdir(I+'kako/2023/ruidai')):
    a,k=f[:-4].rsplit('_',1);b=dict(SUB)[a];shutil.copy(I+'kako/2023/ruidai/'+f,G+'materials/'+nm(b,'ruidai-'+k))
    t=re.sub(r'\s+','',pymupdf.open(I+'kako/2023/ruidai/'+f)[0].get_text());m=re.search(r'本番(?:学校選択)?大問\d(（.*?）+)',t);R[(b,int(k))]=m[1] if m else t[:80]
for k,v in R.items(): print(k,v)
# アプリ・リスニング
for s in('g','s'):
    shutil.copy(I+f'2023{s}.js',G+f'drill/data/2023{s}.js')
os.makedirs(G+'drill/img/2023g',exist_ok=True)
for i in(1,2,3): shutil.copy(I+f'drill/img/2023g/y23g-no{i}.jpg',G+'drill/img/2023g/')
for f in os.listdir(I+'listen/audio'): shutil.copy(I+'listen/audio/'+f,G+'listen/audio/')
shutil.copy(I+'lg.html',G+'listen/nyushi-2023-eigo.html');shutil.copy(I+'ls.html',G+'listen/nyushi-2023-sentaku-listening.html')
