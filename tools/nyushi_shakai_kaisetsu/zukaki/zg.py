import fitz,sys
from PIL import Image, ImageDraw
# zg.py page x0 y0 x1 y1 out [step]
import os
pdf=os.environ.get('PDF','/home/claude/repo/public/materials/nyushi-2026-shakai-mondai-c.pdf')
p,x0,y0,x1,y1=map(int,sys.argv[1:6]); out=sys.argv[6]; st=int(sys.argv[7]) if len(sys.argv)>7 else 10
z=min(2.5,float(os.environ.get('W','1100'))/(x1-x0))
pix=fitz.open(pdf)[p-1].get_pixmap(matrix=fitz.Matrix(z,z),clip=fitz.Rect(x0,y0,x1,y1))
im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples);dr=ImageDraw.Draw(im)
for x in range((x0//st+1)*st,x1,st):
    X=(x-x0)*z;c=(80,140,255) if x%50==0 else (200,220,255);dr.line([(X,0),(X,im.height)],fill=c)
    if x%(st*2)==0: dr.text((X+1,1),str(x),fill=(0,0,255))
for y in range((y0//st+1)*st,y1,st):
    Y=(y-y0)*z;c=(255,100,100) if y%50==0 else (255,215,215);dr.line([(0,Y),(im.width,Y)],fill=c)
    if y%(st*2)==0: dr.text((1,Y+1),str(y),fill=(220,0,0))
im.save(out)
