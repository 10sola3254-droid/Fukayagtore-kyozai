import sys, fitz
from PIL import Image
d=fitz.open(sys.argv[1]);n=len(d);print(n)
a=int(sys.argv[3]) if len(sys.argv)>3 else 0; b=int(sys.argv[4]) if len(sys.argv)>4 else n
ims=[]
for i in range(a,b):
  d[i].get_pixmap(dpi=int(sys.argv[5]) if len(sys.argv)>5 else 50).save('/tmp/x.png'); ims.append(Image.open('/tmp/x.png').copy())
w,h=ims[0].size;cols=min(6,len(ims));rows=(len(ims)+cols-1)//cols
s=Image.new('RGB',(w*cols,h*rows),'white')
for i,im in enumerate(ims): s.paste(im,((i%cols)*w,(i//cols)*h))
s.save(sys.argv[2])
