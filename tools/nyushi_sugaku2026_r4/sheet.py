import sys, fitz
from PIL import Image
d=fitz.open(sys.argv[1]); pages=[int(x)-1 for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(len(d))
dpi=int(sys.argv[4]) if len(sys.argv)>4 else 55
ims=[]
for i in pages:
  p=d[i].get_pixmap(dpi=dpi); ims.append(Image.frombytes('RGB',(p.width,p.height),p.samples))
c=Image.new('RGB',(sum(i.width for i in ims),ims[0].height),'white');x=0
for i in ims: c.paste(i,(x,0)); x+=i.width
c.save(sys.argv[2]); print(len(d))
