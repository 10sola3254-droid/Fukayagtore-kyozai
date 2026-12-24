"""教科書：指・ふちを消したときに一緒に消えた本文を、元の写真からもどす（明るさをそろえて貼る）"""
import cv2,numpy as np
B={0:[(1385,240,1455,470)],3:[(1385,1180,1422,2290)],13:[(40,60,112,1760)],26:[(40,120,112,1760)],31:[(45,1800,112,2260)],41:[(1385,120,1452,1200)],42:[(62,1880,112,2280)],43:[(14,40,110,112),(70,1980,135,2330)],51:[(3,40,110,112)],62:[(48,1180,112,2380)],63:[(1370,1200,1450,2260)],66:[(1400,170,1480,560)],58:[(20,45,110,105)],70:[(20,45,110,105)],24:[]}
if __name__=='__main__':
  for i,L in B.items():
    im=cv2.imread(f'/home/claude/k1/t/t-{i:03d}.jpg')
    if im.shape[1]>im.shape[0]: im=cv2.rotate(im,cv2.ROTATE_90_CLOCKWISE)
    im=cv2.resize(im,(1500,round(im.shape[0]*1500/im.shape[1])),interpolation=cv2.INTER_AREA); c=cv2.imread(f'c/{i:03d}.png')
    bg=np.stack([cv2.GaussianBlur(cv2.morphologyEx(im[...,k],cv2.MORPH_CLOSE,np.ones((41,41),np.uint8)),(0,0),8) for k in range(3)],2).astype(np.float32)
    f=np.clip(im/np.maximum(bg,40)*262,0,255).astype(np.uint8)
    for x0,y0,x1,y1 in L: c[y0:y1,x0:x1]=im[y0:y1,x0:x1] if i==0 else f[y0:y1,x0:x1]
    cv2.imwrite(f'c/{i:03d}.png',c)
