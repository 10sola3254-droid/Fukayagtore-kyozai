"""講師アプリ（2021〜2023）の解説・やさしい解説に裏技ページを入れる。
4MBをこえる2021理科の2冊はPDFを取り出せないので、画面で間に入れる（MIX）。"""
import re,json,os,pymupdf,insplan as I,insert as X
s=open('ka2/index.html',encoding='utf8').read();m0=re.search(r'const NAV=(\{.*?\});\n',s);NAV=json.loads(m0[1]);MIX={}
os.makedirs('k4',exist_ok=True)
for e,qs in sorted(I.EX.items()):
    if not e.startswith('K') or int(e[1:5])>2023: continue
    y=e[1:5];b=e[6:].replace('sugaku-sentaku','sugaku_s')
    for f in(f'kako/{y}/{b}_kaisetsu.pdf',f'kako/{y}/teinei/{b}.pdf'):
        nv=[list(m) for m in NAV[f]];q2=[]
        for (a,q,c),i in qs:
            if (y,b,a,q,c)==('2023','sugaku_s',4,2,2): q=3   # 4⑵② は nav の3番目
            q2.append(((a,q,c),i))
        big=f.startswith('kako/2021') and 'rika' in f;o='k4/'+f;os.makedirs(os.path.dirname(o),exist_ok=True)
        if big:   # 中身は白紙のPDFで、ページのずれと nav だけを計算する
            n=len(NAV[f]) and max(m[0] for m in nv)+2;D=pymupdf.open();[D.new_page(width=595,height=842) for _ in range(n)];D.save('blank.pdf');src='blank.pdf'
        else: src='k3/'+f;n=len(pymupdf.open(src))
        pages=[];a=nv[0][2]
        for p in range(1,n+1):
            L=[m[2] for m in nv if m[0]==p];a=(a if L and min(m[1] for m in nv if m[0]==p)>.2 else L[0] if L else a);pages.append(a)
        r=X.run(src,{'nav':nv,'pages':pages},q2,o);J=json.load(open(o.replace('.pdf','.daimon.json')));os.remove(o.replace('.pdf','.daimon.json'))
        if big:
            D=pymupdf.open(o);pg=[k+1 for k in range(len(D)) if '裏技' in D[k].get_text()];g=f.replace('.pdf','_ura.pdf');E=pymupdf.open();[E.insert_pdf(D,from_page=p-1,to_page=p-1) for p in pg];E.save('k4/'+g,garbage=3,deflate=True);os.remove(o)
            MIX[f]=[g,[p-1-k for k,p in enumerate(pg)]]
        NAV[f]=[[m[0],m[1],m[2],m[3],m[4]] for m in J['nav']]
        print(f,r,[m for m in NAV[f] if m[3]>=900],MIX.get(f,''))
json.dump([NAV,MIX],open('k_nav.json','w'),ensure_ascii=False)
