"""講師アプリに裏技を足す（2回目から）：裏技の入っていない元のPDF（k3/）と、元の NAV（ka2/index.html）から作り直し、今の index.html（ka3_index.html）に入れる。"""
import re,json,os,shutil,pymupdf,insplan as I,insert as X
from reg2 import NAME,from_
s=open('ka3_index.html',encoding='utf8').read();NAV=json.loads(re.search(r'const NAV=(\{.*?\});\n',s)[1]);O=json.loads(re.search(r'const NAV=(\{.*?\});\n',open('ka2/index.html',encoding='utf8').read())[1])
for e in('K2021-sugaku','K2021-sugaku-sentaku','K2022-sugaku','K2023-sugaku'):
    y=e[1:5];b=e[6:].replace('sugaku-sentaku','sugaku_s')
    for f in(f'kako/{y}/{b}_kaisetsu.pdf',f'kako/{y}/teinei/{b}.pdf'):
        nv=[list(m) for m in O[f]];D=pymupdf.open('k3/'+f);n=len(D);pages=[];a=nv[0][2]
        for p in range(1,n+1):
            L=[m[2] for m in nv if m[0]==p]
            if L and min(m[1] for m in nv if m[0]==p)<=.2: a=L[0]
            pages.append(a)
            if L: a=L[-1]
        o='k5/'+f;os.makedirs(os.path.dirname(o),exist_ok=True);r=X.run('k3/'+f,{'nav':nv,'pages':pages},I.EX[e],o);j=o.replace('.pdf','.daimon.json');NAV[f]=[m[:5] for m in json.load(open(j))['nav']];os.remove(j);print(f,r,[m[4] for m in NAV[f] if m[3]>=900])
D_=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
s=re.sub(r'const NAV=\{.*?\};\n',lambda m:'const NAV='+D_(NAV)+';\n',s,count=1)
SH={'yuurika':'分母のルート','jigu':'ジグザグの角','kaiten':'三角形の回転体','himo':'まわりのひも'};E={}
for t in SH:
    fr=from_('kako',t);E[t]=D_([SH[t],NAME[t],sum(len(q) for _,q in fr),t,fr]);shutil.copy(f'u_kakomon-urawaza-kako-{t}.pdf',f'k5/kako/urawaza/{t}.pdf')
def ins(before,x):
    global s
    assert s.count(before)==1,before;s=s.replace(before,x+','+before)
ins("['円すいの中心角'",E['yuurika']+','+E['jigu']);ins("['かけて、たした数でわる'",E['kaiten']+','+E['himo'])
open('k5/index.html','w',encoding='utf8').write(s)
