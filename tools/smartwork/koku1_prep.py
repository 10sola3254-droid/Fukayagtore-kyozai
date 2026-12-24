"""国語1年ワーク：書きこみ・指・黒いふちを消す。幅1400にそろえる"""
import cv2,numpy as np,sys
W=1400
ER={}   # ページ番号:[(x0,y0,x1,y1)…] 幅1000の座標で白くする／ KEEP＝赤い印刷を残す所
from koku1_fix import *
from PIL import Image as _I
def _f(i):
    a,b=_I.open(f'w/w-{i:03d}.jpg').size; a,b=min(a,b),max(a,b); return max(1/.996,b/a/1.62)
for _D in (BOX,ER,KEEP,NOBOX,FORCE,MAGR): 
    for _k in _D: _D[_k]=[tuple(v*_f(_k) for v in t) for t in _D[_k]]
for _k in KB: KB[_k]=(KB[_k][0]*_f(_k),[(x*_f(_k),y*_f(_k),c) for x,y,c in KB[_k][1]])
def RM(L,h,w):
    m=np.zeros((h,w),bool)
    for x0,y0,x1,y1 in L: m[int(y0*1.4):int(y1*1.4),int(x0*1.4):int(x1*1.4)]=1
    return m
def load(i):
    im=cv2.imread(f'w/w-{i:03d}.jpg')
    if im.shape[1]>im.shape[0]: im=cv2.rotate(im,cv2.ROTATE_90_CLOCKWISE)
    return cv2.resize(im,(W,round(im.shape[0]*W/im.shape[1])),interpolation=cv2.INTER_AREA)
def clean(i,dbg=False):
    im=load(i); h,w=im.shape[:2]; s=cv2.resize(im,None,fx=.2,fy=.2,interpolation=cv2.INTER_AREA)
    # --- はし
    bg=np.stack([cv2.GaussianBlur(cv2.morphologyEx(s[...,c],cv2.MORPH_CLOSE,np.ones((13,13),np.uint8)),(0,0),2) for c in range(3)],2); bg=cv2.resize(bg,(w,h)).astype(np.float32)
    flat=np.clip(im/np.maximum(bg,40)*255,0,255); hs=cv2.cvtColor(bg.astype(np.uint8),cv2.COLOR_BGR2HSV); hv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
    dn=cv2.morphologyEx((im.min(2)<205).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)); dn=cv2.morphologyEx(dn,cv2.MORPH_OPEN,np.ones((45,45),np.uint8)); n,lab,st,_=cv2.connectedComponentsWithStats(dn); photo=np.zeros((h,w),bool)
    for x,y,ww,hh,ar in st[1:]:
        if ww>110 and hh>110 and x+ww>w*.09 and x<w*.91 and y+hh>h*.06: photo[max(0,y-8):y+hh+8,max(0,x-8):x+ww+8]=1
    zone=np.zeros((h,w),bool); q=int(w*(.045 if i<29 else .02)); zone[:int(w*.022)]=1; zone[h-int(w*.03):]=1; zone[:,:q]=1; zone[:,w-q:]=1
    ink=(flat.min(2)<190).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(cv2.dilate(ink,np.ones((3,3),np.uint8))); keep=np.zeros(n,bool); brown=(hv[...,0]<22)&(hv[...,1]>60)&(hv[...,2]<240); br=np.bincount(lab.ravel(),brown.ravel().astype(float),n)
    for j in range(1,n):
        x,y,ww,hh,ar=st[j]
        if x>2 and y>2 and x+ww<w-2 and y+hh<h-2 and ww<80 and hh<80 and br[j]<ar*.25: keep[j]=1
        elif not zone[y:y+hh,x:x+ww].all() and x>4 and x+ww<w-4 and y>4 and ar<.5*ww*hh: keep[j]=1
    m=zone&~photo; K=keep[lab]; im[m]=np.where(K[m][:,None],flat[m],255)
    sk=((hv[...,0]<20)&(hv[...,1]>70)).astype(np.uint8); sk=cv2.morphologyEx(sk,cv2.MORPH_OPEN,np.ones((11,11),np.uint8)); n,lab,st,_=cv2.connectedComponentsWithStats(cv2.dilate(sk,np.ones((17,17),np.uint8)))
    for j in range(1,n):
        x,y,ww,hh,ar=st[j]
        if (x<=2 or y<=2 or x+ww>=w-2 or y+hh>=h-2) and not photo[lab==j].any(): im[lab==j]=255
    if i>=29:      # 書きこみのないページは、はしだけ
        v=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); im[(im.min(2)>226)&(v[...,1]<16)]=255
        if i not in (36,56): im[:,:int(w*.02)]=255; im[:,int(w*.982):]=255; im[:int(w*.012)]=255; im[-int(w*.012):]=255
        for x0,y0,x1,y1 in ER.get(i,[]): im[int(y0*1.4):int(y1*1.4),int(x0*1.4):int(x1*1.4)]=255
        return im
    # --- 赤ペン
    hv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); H,S,V=hv[...,0],hv[...,1],hv[...,2]
    mr=RM(MAGR.get(i,[]),h,w); mag=(H>=150)&(H<=174)&(S>40)&mr; red=((H>=np.where(mr,175,158))|(H<=6))&(S>45)&~mag; k0=None
    k=photo.copy()
    for x0,y0,x1,y1 in KEEP.get(i,[]): k[int(y0*1.4):int(y1*1.4),int(x0*1.4):int(x1*1.4)]=1
    k&=~RM(FORCE.get(i,[]),h,w); red&=~k; rd=(cv2.dilate(red.astype(np.uint8),np.ones((5,5),np.uint8))>0)&~k&~((H>85)&(H<125)&(S>90))&~((H>25)&(H<85)&(S>60))&~mag
    R=im[...,2].astype(np.float32); g=np.clip((R-60)/(138-60),0,1)*255; im[rd]=g[rd][:,None]
    # --- 青いわく・青いかっこの中
    blue=((H>92)&(H<118)&(S>70)&(V>120)).astype(np.uint8); cl=cv2.morphologyEx(blue,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); boxes=[]
    ln=cv2.morphologyEx(cl,cv2.MORPH_OPEN,np.ones((1,33),np.uint8))|cv2.morphologyEx(cl,cv2.MORPH_OPEN,np.ones((33,1),np.uint8)); ok=(cv2.dilate(ln,np.ones((3,3),np.uint8))>0)&(blue>0)
    nb=RM(NOBOX.get(i,[]),h,w); b2=(H>95)&(H<120)&(S>120)&(V>150)
    cs,hi=cv2.findContours(cl,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_SIMPLE)
    for c,x in zip(cs,hi[0] if hi is not None else []):
        if x[3]<0: continue
        a=cv2.contourArea(c); X,Y,ww,hh=cv2.boundingRect(c)
        if 500<a<60000 and a>.8*ww*hh and 22<ww<130 and hh>22:
            mk=np.zeros((h,w),np.uint8)
            if nb[Y+hh//2,X+ww//2]: continue
            cv2.drawContours(mk,[c],-1,1,-1); im[(mk>0)&~(ok&(ww>120 or hh>120))]=255; boxes.append((X,Y,ww,hh))
    n,lab,st,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(blue,cv2.MORPH_CLOSE,np.ones((3,7),np.uint8))); A=[]
    for x,y,ww,hh,ar in st[1:]:
        if 26<ww<80 and 6<hh<32 and ar<ww*hh*.6:
            j=None; A.append((x,y,ww,hh))
    U=[]; 
    for (x,y,ww,hh) in A:      # 上のかっこ＝両はしが下がる
        p=blue[y:y+hh,x:x+ww]; mid=p[:,ww//3:2*ww//3]; ed=np.hstack([p[:,:ww//5],p[:,-ww//5:]]); ym=np.where(mid)[0].mean() if mid.any() else 0; ye=np.where(ed)[0].mean() if ed.any() else 0
        U.append((x+ww/2,y,hh,ww,'u' if ym<ye else 'd'))
    pr=[]
    for a in U:
        if a[4]!='u': continue
        c=[b for b in U if b[4]=='d' and abs(b[0]-a[0])<22 and b[1]>a[1]]
        if c:
            b=min(c,key=lambda z:z[1])
            if b[1]-a[1]<900: pr.append((int(a[0]-a[3]/2-5),int(a[1]+2),int(a[0]+a[3]/2+5),int(b[1]+b[2]-2)))
    bl=cv2.dilate(blue,np.ones((3,3),np.uint8))>0
    for x0,y0,x1,y1 in pr:
        t=im[y0:y1,x0:x1]
        if y1-y0<50 or nb[(y0+y1)//2,(x0+x1)//2]: continue
        if b2[y0+30:y1-30,x0:x1].mean()>.02: print('かっこ？',i,[round(v/1.4) for v in (x0,y0,x1,y1)]); continue
        z=~bl[y0:y1,x0:x1]; z[26:-26]=1; t[z]=255
    for x0,y0,x1,y1 in BOX.get(i,[]):
        z=np.s_[int(y0*1.4):int(y1*1.4),int(x0*1.4):int(x1*1.4)]; t=im[z]; t[~ok[z]]=255
    for x0,y0,x1,y1 in ER.get(i,[]): im[int(y0*1.4):int(y1*1.4),int(x0*1.4):int(x1*1.4)]=255
    v=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); im[(im.min(2)>226)&(v[...,1]<16)]=255
    n,lab,st,_=cv2.connectedComponentsWithStats((im.min(2)<225).astype(np.uint8),connectivity=8); im[(st[:,4]<9)[lab]]=255
    if i in KB:
        from PIL import Image,ImageDraw,ImageFont
        P=Image.fromarray(im[...,::-1].copy()); d=ImageDraw.Draw(P); r,L=KB[i]; F=ImageFont.truetype('/home/claude/fonts/KleeOne-SemiBold.ttf',int(r*1.4*1.62))
        for x,y,c in L:
            # わくの線をさがして、内がわだけ白くする
            q=int(r*1.4*1.5); X,Y=int(x*1.4),int(y*1.4); b=blue[max(0,Y-q):Y+q,max(0,X-q):X+q]; xs=np.where(b.mean(0)>.45)[0]+max(0,X-q); ys=np.where(b.mean(1)>.45)[0]+max(0,Y-q)
            x0=max([v for v in xs if v<X-r*.9],default=X-int(r*1.4)); x1=min([v for v in xs if v>X+r*.9],default=X+int(r*1.4)); y0=max([v for v in ys if v<Y-r*.9],default=Y-int(r*1.4)); y1=min([v for v in ys if v>Y+r*.9],default=Y+int(r*1.4))
            d.rectangle([x0+3,y0+3,x1-3,y1-3],fill='white'); d.text(((x0+x1)/2,(y0+y1)/2),c,(178,205,228),F,anchor='mm')
        im=np.array(P)[...,::-1].copy()
    if i in ADD:
        from PIL import Image,ImageDraw,ImageFont
        P=Image.fromarray(im[...,::-1].copy()); d=ImageDraw.Draw(P); FP='/home/claude/fonts/BIZUDPGothic-Bold.ttf'
        for x,y,t,z,c,v in ADD[i]:
            F=ImageFont.truetype(FP,z); y-=(len(t)-1)*z*1.06/2
            for ch in t:
                if ch in '、。': d.text((x+z*.35,y-z*.35),ch,c,F,anchor='mm')
                else: d.text((x,y),ch,c,F,anchor='mm')
                y+=z*1.06
        im=np.array(P)[...,::-1].copy()
    if i==26:      # 赤丸が多いので、漢字の欄をかき直す
        from PIL import Image,ImageDraw,ImageFont
        P=Image.fromarray(im[...,::-1].copy()); d=ImageDraw.Draw(P); K='/home/claude/fonts/KleeOne-SemiBold.ttf'; B='/home/claude/fonts/BIZUDPGothic-Bold.ttf'
        d.rectangle([112,128,1132,628],fill='white'); d.rectangle([575,600,1132,1090],fill='white'); n=0; Y=[(35,228),(262,465),(500,700),(740,942)]
        for x,_,L in W26:
            for r,wd in enumerate(L):
                n+=1; X=x+100; y=Y[r][0]-5+120; d.ellipse([X-11,y-11,X+11,y+11],fill=(20,60,190)); d.text((X,y),str(n),'white',ImageFont.truetype(B,15),anchor='mm')
                k,_,t=wd.partition('('); v=y+38
                for c in k: d.text((X,v),c,(25,22,24),ImageFont.truetype(K,44),anchor='mm'); v+=54
                if t:
                    v-=8; im2=Image.new('L',(130,34),0); ImageDraw.Draw(im2).text((65,17),'',255); 
                    for c in '︵'+t[:-1]+'︶': d.text((X,v),c,(25,22,24),ImageFont.truetype(K if c not in '︵︶' else '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',24),anchor='mm'); v+=25
                ax=X+52; a,b=Y[r][0]+120,Y[r][1]+120
                d.arc([ax-26,a-6,ax+26,a+40],215,325,fill=(40,150,225),width=3); d.arc([ax-26,b-38,ax+26,b+8],35,145,fill=(40,150,225),width=3)
        im=np.array(P)[...,::-1].copy()
    if i in RE:
        from PIL import Image,ImageDraw,ImageFont
        P=Image.fromarray(im[...,::-1].copy()); d=ImageDraw.Draw(P)
        for b in RE[i]: d.rectangle(b,fill='white')
        for x,y,c,z in TX[i]: d.text((x,y),c,(25,22,24),ImageFont.truetype('/home/claude/fonts/KleeOne-SemiBold.ttf',z),anchor='mm')
        for x,y,c in NB.get(i,[]): d.ellipse([x-11,y-11,x+11,y+11],fill=(20,60,190)); d.text((x,y),c,'white',ImageFont.truetype('/home/claude/fonts/BIZUDPGothic-Bold.ttf',18),anchor='mm')
        if i==17: d.polygon([(250,138),(280,138),(280,172),(265,184),(250,172)],fill=(228,90,30)); d.text((265,156),'2','white',ImageFont.truetype('/home/claude/fonts/BIZUDPGothic-Bold.ttf',26),anchor='mm')
        im=np.array(P)[...,::-1].copy()
    return im
if __name__=='__main__':
    for i in map(int,sys.argv[1:]): cv2.imwrite(f'c/{i:03d}.png',clean(i))
