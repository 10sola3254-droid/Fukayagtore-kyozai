import fitz,sys
from PIL import Image, ImageDraw
pdf=sys.argv[1]; pages=[int(x) for x in sys.argv[2].split(',')]; out=sys.argv[3]
d=fitz.open(pdf); ims=[]
for pn in pages:
    p=d[pn-1]; z=0.75
    pix=p.get_pixmap(matrix=fitz.Matrix(z,z))
    im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
    dr=ImageDraw.Draw(im)
    for y in range(50,850,50):
        dr.line([(0,y*z),(14,y*z)],fill=(255,0,0)); dr.text((0,y*z+1),str(y),fill=(255,0,0))
    for x in range(100,600,100):
        dr.line([(x*z,0),(x*z,10)],fill=(0,0,255)); dr.text((x*z+1,0),str(x),fill=(0,0,255))
    dr.text((pix.width-40,5),f'P{pn}',fill=(0,128,0))
    ims.append(im)
W=sum(i.width for i in ims); H=max(i.height for i in ims)
s=Image.new('RGB',(W,H),'white'); x=0
for i in ims: s.paste(i,(x,0)); x+=i.width
s.save(out)
