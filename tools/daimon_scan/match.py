# 問題(スキャン)PDFの各ページを、くわしい解説(文字あり)の大問ごとの文章と照らして大問番号を決める
import sys,json,re,os,subprocess,tempfile,collections,math
import pymupdf as fitz
def norm(t):
    t=t.lower()
    return re.sub(r"[^0-9a-z぀-ヿ一-鿿]","",t)
def grams(t,n=3):
    t=norm(t); return {t[i:i+n] for i in range(len(t)-n+1)}
def ocr_blocks(page,vert=False):
    z=200/72; pix=page.get_pixmap(matrix=fitz.Matrix(z,z),colorspace=fitz.csGRAY)
    f=tempfile.mktemp(suffix='.png'); pix.save(f)
    lang='jpn_vert+jpn' if vert else 'jpn+eng'; psm='5' if vert else '3'
    tsv=subprocess.run(['tesseract',f,'-','-l',lang,'--psm',psm,'tsv'],capture_output=True,text=True).stdout
    os.remove(f)
    bl=collections.OrderedDict()
    for ln in tsv.splitlines()[1:]:
        c=ln.split('\t')
        if len(c)<12 or not c[11].strip(): continue
        k=(c[2],c[3],c[4])  # block,par,line
        b=bl.setdefault(k,[int(c[6]),int(c[7]),''])
        b[2]+=c[11]
    W,H=pix.width,pix.height
    # 読む順：横書きは上→下（2段組は左段→右段）、縦書きは右→左
    items=[(b[0]/W,b[1]/H,b[2]) for b in bl.values()]
    return items
def main(q,a,out=None,vert=None):
    ad=fitz.open(a); amap=json.load(open(a[:-4]+'.daimon.json'))['pages']
    corp=collections.defaultdict(str)
    for i,p in enumerate(ad):
        if amap[i]: corp[amap[i]]+=p.get_text()
    G={d:grams(t) for d,t in corp.items()}
    df=collections.Counter(g for s in G.values() for g in s)
    qd=fitz.open(q)
    if vert is None: vert='kokugo' in q
    res=[];detail=[]
    for i,p in enumerate(qd):
        items=ocr_blocks(p,vert)
        if vert: items.sort(key=lambda r:(-r[0],r[1]))
        else: items.sort(key=lambda r:(r[0]>0.5 and 0 or 0, r[1]))
        # 塊（10行ずつ）ごとに判定
        lab=[]
        txt=[t for _,_,t in items]
        for k in range(0,len(txt),8):
            g=grams(''.join(txt[k:k+8]))
            if len(g)<15: continue
            sc={d:sum(1/df[x] for x in g if x in G[d]) for d in G}
            best=sorted(sc.items(),key=lambda x:-x[1])
            if best[0][1]>=3 and (len(best)<2 or best[0][1]>=1.6*best[1][1]): lab.append(best[0][0])
        detail.append(lab); res.append(max(lab) if lab else 0)
    # 前のページより小さくならない（大問は進むだけ）
    cur=0;fin=[]
    for r in res:
        cur=max(cur,r); fin.append(cur)
    print(os.path.basename(q),''.join(map(str,fin)),' detail:',['%s'%''.join(map(str,l)) for l in detail])
    if out: json.dump({"pages":fin},open(out,'w'))
if __name__=='__main__': main(sys.argv[1],sys.argv[2],sys.argv[3] if len(sys.argv)>3 else None)
