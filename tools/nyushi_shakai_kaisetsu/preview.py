import sys,importlib,fitz
from PIL import Image, ImageDraw
sys.path.insert(0,'.')
m=importlib.import_module(sys.argv[1]); out=sys.argv[2]
d=fitz.open(m.PDF); ims=[]
sel=sys.argv[3].split(',') if len(sys.argv)>3 else None
for q in m.QS:
    if sel and q['no'] not in sel: continue
    for it in q.get('body',[]):
        if it[0]=='fig':
            p,y0,y1,x0,x1=it[1]
            pix=d[p-1].get_pixmap(dpi=55,clip=fitz.Rect(x0,y0,x1,y1))
            im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
            c=Image.new('RGB',(im.width,im.height+12),'white'); c.paste(im,(0,12))
            ImageDraw.Draw(c).text((2,0),f"{q['no']} p{p} {y0}-{y1}",fill=(255,0,0))
            ims.append(c)
# pack into columns
W=4; cols=[[] for _ in range(W)]; hs=[0]*W
for im in ims:
    k=hs.index(min(hs)); cols[k].append(im); hs[k]+=im.height+6
cw=max(im.width for im in ims)
s=Image.new('RGB',(cw*W+10*W,max(hs)),(200,200,200))
for k in range(W):
    y=0
    for im in cols[k]: s.paste(im,(k*(cw+10),y)); y+=im.height+6
s.save(out); print(s.size)
