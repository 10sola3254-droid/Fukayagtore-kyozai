"""教科書の仕上げ：右上の緑の見出しの欠けをうめる・はしに残ったうすいよごれを消す"""
import cv2,numpy as np
for i in range(73):
    im=cv2.imread(f'c/{i:03d}.png'); h,w=im.shape[:2]; tab=i in (0,9,24,29,42,44)
    g=im.min(2); m=(g<235).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(cv2.dilate(m,np.ones((3,3),np.uint8))); mn=np.full(n,255); np.minimum.at(mn,lab.ravel(),g.ravel())
    K=np.zeros(n,bool)
    for j in range(1,n):
        x,y,a,b,ar=st[j]; cx,cy=x+a/2,y+b/2
        if tab and x+a>1330 and y<h*.62: continue
        edge=cx<w*.045 or cx>w*.93 or cy<h*.03 or cy>h*.975
        if edge and mn[j]>95 and a<90 and b<260: K[j]=1
        if mn[j]>150 and ar<90 and (cx<w*.1 or cx>w*.9): K[j]=1
    for j in range(1,n):      # はしに接した小さな黒いかけら
        x,y,a,b,ar=st[j]
        if i not in (30,51) and (x<8 or y<8 or x+a>w-8 or y+b>h-8) and a<220 and b<220 and not (tab and x+a>1330 and y<h*.62): K[j]=1
    im[K[lab]]=255
    if i in {*range(1,19),20,21,23,25,26,27}-{9}: im[:88,460:]=255
    if i==17: im[55:118,:70]=255
    if tab:
        r=im[:,1400:1480]; ok=(r.min(2)<225)&(r[...,1].astype(int)-r[...,0]>8); rows=np.where(ok.mean(1)>.35)[0]; y1=rows[rows<h*.66].max()
        x0=next(x for x in range(1340,1450) if ((im[60:300,x].min(1)<235).mean()>.6)); ic=(y1>0)
        z=np.zeros((h,w),np.uint8); z[4:y1-30,x0+3:]=1; z[:,:x0+3]=0
        white=(im.min(2)>236)&(z>0); 
        q=im[60:330,x0:]; white[70:300,x0+10:x0+115]=0
        if i==0: white[60:640]=0          # 本のしるし・❷ はそのまま
        im=cv2.inpaint(im,cv2.dilate(white.astype(np.uint8),np.ones((9,9)))*z,5,cv2.INPAINT_TELEA)
    cv2.imwrite(f'c/{i:03d}.png',im)
