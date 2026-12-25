"""解説・やさしい解説のPDFに、その問題の「裏技のページ」（ins/*.pdf）を、問題のすぐ後ろへはさむ。
次の問題がページの途中から始まるときは、そのページを2つに分けて間にはさむ。
.daimon.json のページ番号をずらし、「大問・番号へジャンプ」に ⚡裏技 のボタンを足す（小問番号 900+N）。"""
import sys,json,re,os
import pymupdf,numpy as np
import insplan as I
P=I.P
def newname(b):
    m=re.search(r'-r(\d+)$',b) 
    return re.sub(r'-r\d+$',f'-r{int(m[1])+1}',b) if m else b+'-r2'
def snap(pg,y):
    z=100/72;x=pg.get_pixmap(matrix=pymupdf.Matrix(z,z),colorspace=pymupdf.csGRAY);a=np.frombuffer(x.samples,np.uint8).reshape(x.height,x.stride)[:,:x.width]
    ink=(a<235).sum(1)<=2;c=int(y*x.height);best=None;i=max(0,c-int(.03*x.height));e=min(x.height,c+int(.012*x.height))
    while i<e:
        if ink[i]:
            j=i
            while j<e and ink[j]: j+=1
            if best is None or j-i>=best[0]-2 and j-i>=4: best=(j-i,(i+j)//2) if best is None or j-i>best[0] or abs((i+j)//2-c)<abs(best[1]-c) else best
            i=j
        else: i+=1
    return (best[1]/x.height if best else y), best
def lab(no,n):
    s=re.sub('（.*?）','',no.replace('大問',''));m=re.search(r'(問\d+[⑴⑵]?|[⑴-⒇][①②]?|\([ivx\d]+\)(\(\d\))?)$',s);return '⚡'+(m[1] if m else '')+'の裏技' if m else '⚡裏技'
def run(src,js,qs,out):
    d=js if isinstance(js,dict) else json.load(open(js));nv=d.get('nav') or d.get('marks');S=pymupdf.open(src);n=len(S);cut={}
    for (a,b,c),i in sorted(qs,key=lambda q:(q[0],I.ORD.index(q[1][3]) if q[1][3] in I.ORD else 0)):
        L=[j for j,m in enumerate(nv) if m[2]==a and m[3]==b] if b else [j for j,m in enumerate(nv) if m[2]==a]
        assert L,(src,a,b);j=max(L);nx=nv[j+1] if j+1<len(nv) else None
        k=(n+1,0) if not nx else (nx[0],0) if nx[1]<.14 else (nx[0],nx[1])
        cut.setdefault(k,[]).append(((a,b,c),i))
    O=pymupdf.open();pm=[];rep=[];pos={}   # pos[旧ページ]=[(新ページ, y0, ずれ)]
    G=[];sub={}
    def put_ins(q):
        for (a,b,c),i in q:
            Q=pymupdf.open(i[4]);st=len(O);O.insert_pdf(Q)
            for p in range(st,len(O)): sub[last]=sub.get(last,1)+1;pg=O[p];t=f'{last}-{sub[last]}';w=pymupdf.get_text_length(t,fontsize=9);pg.insert_text(((pg.rect.width-w)/2,pg.rect.height-22),t,fontsize=9);pm.append(a)
            G.append([st+1,0.0,a,900+len(G),lab(i[2],i[3]),b])
    last=0
    for p in range(1,n+1):
        if (p,0) in cut: put_ins(cut[(p,0)])
        ys=sorted(y for (q,y) in cut if q==p and y>0);last=p
        if not ys: O.insert_pdf(S,from_page=p-1,to_page=p-1);pos[p]=[(len(O),0,0)];pm.append(d['pages'][p-1]);continue
        R=S[p-1].rect;cs=[];
        for y in ys: v,bst=snap(S[p-1],y);cs.append(v);rep.append((p,round(y,3),round(v,3),bst))
        O.insert_pdf(S,from_page=p-1,to_page=p-1);pg=O[-1];pg.draw_rect(pymupdf.Rect(0,cs[0]*R.height,R.width,.955*R.height),color=(1,1,1),fill=(1,1,1),overlay=True)
        pos[p]=[(len(O),0,0)];pm.append(next(m[2] for m in reversed([m for m in nv if (m[0],m[1])<(p,ys[0]-.001)])))
        for z,y in enumerate(ys):
            put_ins(cut[(p,y)]);y0=cs[z];y1=cs[z+1] if z+1<len(cs) else .955
            q=O.new_page(width=R.width,height=R.height);dy=.035-y0
            q.show_pdf_page(pymupdf.Rect(0,.035*R.height,R.width,(.035+y1-y0)*R.height),S,p-1,clip=pymupdf.Rect(0,y0*R.height,R.width,y1*R.height))
            sub[p]=sub.get(p,1)+1;t=f'{p}-{sub[p]}';w=pymupdf.get_text_length(t,fontsize=9);q.insert_text(((R.width-w)/2,R.height-22),t,fontsize=9)
            pos[p].append((len(O),y0,dy));pm.append(next(m[2] for m in nv if m[0]==p and abs(m[1]-y)<1e-6))
    last=n
    if (n+1,0) in cut: put_ins(cut[(n+1,0)])
    def mv(m):
        t=[x for x in pos[m[0]] if x[1]<=m[1]+.002][-1];return [t[0],round(max(0,m[1]+t[2]),4)]+list(m[2:])
    r=dict(d);r['pages']=pm;r['keep']=True
    for k in('marks','nav','btn'):
        if d.get(k): r[k]=[mv(m) for m in d[k]]
    N=r.get('nav') or [m+[''] if len(m)==4 else m for m in r['marks']]
    for g in G:   # その問題の番号のすぐ後ろ
        L=[j for j,m in enumerate(N) if m[2]==g[2] and (m[3]==g[5] or not g[5] or m[3]>=900)];N.insert(max(L)+1,g[:5])
    r['nav']=N;assert len(pm)==len(O)
    O.set_toc([]);O.save(out,garbage=3,deflate=True);json.dump(r,open(out.replace('.pdf','.daimon.json'),'w'),ensure_ascii=False,separators=(',',':'))
    return n,len(O),rep
if __name__=='__main__':
    M=P+'materials.json';s=open(M,encoding='utf8').read();U=re.findall(r'"URL": "(materials/[^"]*(?:sugaku|rika)[^"]*(?:kaisetsu|teinei)[^"]*\.pdf)"',s);old=[];done=[]
    for e,qs in sorted(I.EX.items()):
        if e.startswith('K') and int(e[1:5])<2024: continue
        for u in sorted(set(U)):
            if not re.match('materials/'+e.replace('K','nyushi-')+r'-(?!sentaku)',u): continue
            b=u[:-4];nb='materials/'+newname(os.path.basename(b));r=run(P+u,P+b+'.daimon.json',qs,P+nb+'.pdf');s=s.replace(f'"{u}"',f'"{nb}.pdf"');old+=[u,b+'.daimon.json'];done.append(nb+'.pdf');print(os.path.basename(nb),r)
    open(M,'w',encoding='utf8').write(s)
    json.dump([old,done],open('/home/claude/w/insert_done.json','w'))
