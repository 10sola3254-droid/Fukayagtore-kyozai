import sys;sys.path.insert(0,'.')
from nav import *
import numpy as np, cv2
DPI=110
def page(b,i):
    pg=fitz.open('all/%s_mondai.pdf'%b)[i-1]; pm=pg.get_pixmap(dpi=DPI,colorspace=fitz.csGRAY); return np.frombuffer(pm.samples,np.uint8).reshape(pm.height,pm.stride)[:,:pm.width]
def crop(b,i,sx,sy,off,w,h,lab):   # sheet座標(62dpi)
    a=page(b,i); f=DPI/62; x=int((sx-off)*f); y=int(sy*f); c=a[max(0,y-int(h*f/2)):y+int(h*f/2),max(0,x):x+int(w*f)]
    ys,xs=np.where(c<150); c=c[max(0,ys.min()-1):ys.max()+2,max(0,xs.min()-1):xs.max()+2]; return c
g='chokuzen/1/eng_g'; m='chokuzen/1/math_g'
T={}
for n,(p,off,x,y) in {1:(5,660,742,345),2:(5,660,742,436),3:(5,660,742,489),4:(5,660,742,541),5:(5,660,742,594),6:(9,1541,1612,376),7:(9,1541,1612,496)}.items(): T['q%d'%n]=crop(g,p,x,y,off,22,13,n)
for n,(p,off,x,y) in {1:(2,0,71,118),2:(2,0,71,195),3:(2,0,71,272),4:(2,0,71,349),5:(2,0,71,426),6:(2,0,71,503),7:(3,220,296,72),8:(3,220,296,226),9:(3,220,296,371),10:(3,220,296,516),11:(4,440,516,66),12:(4,440,514,280),13:(4,440,514,460),14:(5,660,734,69),15:(5,660,734,317),16:(6,880,952,67)}.items(): T['p%d'%n]=crop(m,p,x,y,off,13,12,n)
for n,(p,off,x,y) in {1:(2,0,70,178),2:(2,0,70,301),3:(2,0,70,524),4:(3,220,294,99),5:(3,220,294,157)}.items(): T['n%d'%n]=crop(g,p,x,y,off,24,12,n)
for n,(p,off,x,y) in {6:(3,220,287,217),7:(3,220,287,469)}.items(): T['n%d'%n]=crop(g,p,x,y,off,37,14,n)
for n,(p,off,x,y) in {1:(2,0,64,65),2:(4,440,502,65),3:(5,660,733,68),4:(6,880,945,65)}.items(): T['h%d'%n]=crop(g,p,x,y,off,12,14,n)
def raw(b,i,x,y,w,h):
    c=page(b,i)[y:y+h,x:x+w]; ys,xs=np.where(c<150); return c[max(0,ys.min()-1):ys.max()+2,max(0,xs.min()-1):xs.max()+2]
T['h5']=raw('chokuzen/2/soc',12,98,104,23,40); T['h6']=raw('chokuzen/2/soc',16,104,104,24,40); T['q8']=raw('chokuzen/2/eng_sentaku',7,141,936,30,24)
def cands(b,i,ks,x1=.27,th=.62):
    a=page(b,i); H,W=a.shape; s=a[:,:int(W*x1)]; o=[]
    for k in ks:
        t=T[k]; r=cv2.matchTemplate(s,t,cv2.TM_CCOEFF_NORMED)
        for _ in range(20):
            _,v,_,(x,y)=cv2.minMaxLoc(r)
            if v<th: break
            tw=t.shape[1]; gap=a[y+2:y+t.shape[0]-2,x+tw+1:x+tw+8]
            if k[0]=='q' and gap.size and (gap<200).sum()>=3: r[max(0,y-1):y+2,max(0,x-1):x+2]=0; continue
            o.append((i,round(y/H,4),k,float(v),x/W)); r[max(0,y-8):y+9,:]=0
    return o
if __name__=='__main__':
    H=70; row=np.full((H*4,1500),255,np.uint8); x=5;r=0
    for k,t in T.items():
        if x+t.shape[1]*2>1480: x=5;r+=1
        t2=cv2.resize(t,None,fx=2,fy=2); row[r*H+18:r*H+18+min(50,t2.shape[0]),x:x+t2.shape[1]]=t2[:50]; cv2.putText(row,k,(x,r*H+12),0,.4,0); x+=t2.shape[1]+22
    cv2.imwrite('tm.png',row[:(r+1)*H])
