import fitz,sys
from PIL import Image
d=fitz.open(sys.argv[1]); pages=[int(x) for x in sys.argv[2].split(',')]; dpi=int(sys.argv[4]) if len(sys.argv)>4 else 40
ims=[]
for i in pages:
    pix=d[i-1].get_pixmap(dpi=dpi); ims.append(Image.frombytes('RGB',(pix.width,pix.height),pix.samples))
s=Image.new('RGB',(sum(i.width for i in ims)+4*len(ims),ims[0].height),(120,120,120)); x=0
for im in ims: s.paste(im,(x,0)); x+=im.width+4
s.save(sys.argv[3])
