import cv2,numpy as np,sys,os,subprocess
from concurrent.futures import ThreadPoolExecutor
# 国語1年 教科書：向き・指・黒いふち・ページのかげを消す
def clean(i):
    im=cv2.imread(f'/home/claude/k1/t/t-{i:03d}.jpg')
    if im.shape[1]>im.shape[0]: im=cv2.rotate(im,cv2.ROTATE_90_CLOCKWISE)
    im=cv2.resize(im,(1500,round(im.shape[0]*1500/im.shape[1])),interpolation=cv2.INTER_AREA)
    h,w=im.shape[:2]; f=im.astype(np.float32)
    s=cv2.resize(im,None,fx=.2,fy=.2,interpolation=cv2.INTER_AREA)
    bg=np.stack([cv2.GaussianBlur(cv2.morphologyEx(s[...,c],cv2.MORPH_CLOSE,np.ones((13,13),np.uint8)),(0,0),2) for c in range(3)],2)
    bg=cv2.resize(bg,(w,h)).astype(np.float32); hs=cv2.cvtColor(bg.astype(np.uint8),cv2.COLOR_BGR2HSV)
    green=(hs[...,0]>25)&(hs[...,0]<100)&(hs[...,1]>18)&(hs[...,2]>150)&(np.arange(w)[None]>w*.8)&(np.arange(h)[:,None]<h*.62)
    flat=np.clip(f/np.maximum(bg,40)*255,0,255)
    zone=np.zeros((h,w),bool); t,b,q=int(h*.045),int(h*.06),int(w*.07)
    zone[:t]=1; zone[h-b:]=1; zone[:,:q]=1; zone[:,w-q:]=1
    hv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); g=flat.min(2); ink=((g<205)).astype(np.uint8)
    # 絵・写真（はしから中まで続く大きなかたまり）はそのまま
    big=((im.min(2)<150)|(hv[...,1]>70)).astype(np.uint8); big=cv2.morphologyEx(big,cv2.MORPH_OPEN,np.ones((25,25),np.uint8)); n,lab,st,_=cv2.connectedComponentsWithStats(big); photo=np.zeros((h,w),bool)
    for j in range(1,n):
        x,y,ww,hh,ar=st[j]
        if (x+ww>w*.14 and x<w*.86) and ww>w*.09 and hh>h*.05 and hh<h*.75 and ar>ww*hh*.45 and y>h*.02: photo[max(0,y-6):y+hh+6,max(0,x-6):x+ww+6]=1
    n,lab,st,_=cv2.connectedComponentsWithStats(cv2.dilate(ink,np.ones((3,3),np.uint8))); keep=np.zeros(n,bool); brown=(hv[...,0]<22)&(hv[...,1]>60)&(hv[...,2]<235)
    br=np.bincount(lab.ravel(),brown.ravel().astype(float),n)
    for j in range(1,n):
        x,y,ww,hh,ar=st[j]
        if x>4 and y>4 and x+ww<w-4 and y+hh<h-4 and ww<95 and hh<95 and br[j]<ar*.25: keep[j]=1
        elif not zone[y:y+hh,x:x+ww].all() and (ww<300 and hh<300 and x>4 and x+ww<w-4): keep[j]=1
    K=keep[lab]; out=im.copy(); m=zone&~green&~photo; out[m]=np.where(K[m][:,None],flat[m],255)
    # 目立つ指（肌色）：はしにつながるもの
    sk=((hv[...,0]<20)&(hv[...,1]>70)).astype(np.uint8); sk=cv2.morphologyEx(sk,cv2.MORPH_OPEN,np.ones((9,9),np.uint8)); n,lab,st,_=cv2.connectedComponentsWithStats(cv2.dilate(sk,np.ones((15,15),np.uint8)))
    for j in range(1,n):
        x,y,ww,hh,ar=st[j]
        if (x<=2 or y<=2 or x+ww>=w-2 or y+hh>=h-2) and not photo[lab==j].any(): out[(lab==j)&~green]=255
    cv2.imwrite(f'c/{i:03d}.png',out)
def ocr(i): subprocess.run(['tesseract',f'c/{i:03d}.png',f'ocr/{i:03d}','-l','jpn_vert','--psm','5','-c','hocr_char_boxes=1','hocr'],capture_output=True,env={**os.environ,'OMP_THREAD_LIMIT':'1'})
L=[int(x) for x in sys.argv[2:]] or range(73)
with ThreadPoolExecutor(2) as ex: list(ex.map(clean if sys.argv[1]=='c' else ocr,L))
