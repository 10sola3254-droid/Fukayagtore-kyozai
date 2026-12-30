"""スキャンの JPEG（白黒の写真・問題の切り抜き）を、白地をきれいにして灰色1色の JPEG に入れなおす（ページの形・文字は変えない）"""
import pymupdf,sys,os,io,subprocess,numpy as np
from PIL import Image
def run(src,out,q,maxw=9999,wp=232,colmax=6):
    d=pymupdf.open(src);n=0
    for x in range(1,d.xref_length()):
        if d.xref_get_key(x,'Subtype')[1]!='/Image' or 'DCT' not in d.xref_get_key(x,'Filter')[1]: continue
        raw=d.xref_stream_raw(x); im=Image.open(io.BytesIO(raw)).convert('RGB'); a=np.asarray(im).astype(int)
        if (a.max(2)-a.min(2)).mean()>colmax: print('色つき',x,im.size,round((a.max(2)-a.min(2)).mean(),1)); continue
        g=im.convert('L').point([min(255,int(i*255/wp)) for i in range(256)])
        if g.width>maxw: g=g.resize((maxw,round(g.height*maxw/g.width)),Image.LANCZOS)
        b=io.BytesIO(); g.save(b,'JPEG',quality=q,optimize=True,progressive=False)
        if b.tell()>len(raw)*.95: continue
        d.update_stream(x,b.getvalue(),new=False,compress=False)
        for k,v in (('Filter','/DCTDecode'),('ColorSpace','/DeviceGray'),('BitsPerComponent','8'),('Width',str(g.width)),('Height',str(g.height)),('DecodeParms','null'),('Decode','null')): d.xref_set_key(x,k,v)
        n+=1
    t=out+'.t'; d.save(t,garbage=3); subprocess.run(['qpdf','--object-streams=generate','--compress-streams=y',t,out]); os.remove(t)
    a,b=pymupdf.open(src),pymupdf.open(out); assert len(a)==len(b) and all(p.get_text()==r.get_text() and p.rect==r.rect for p,r in zip(a,b))
    print(src,n,os.path.getsize(src)//1024,'→',os.path.getsize(out)//1024)
if __name__=='__main__': run(sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]) if len(sys.argv)>4 else 9999)
