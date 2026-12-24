"""学校ワークのページに、幅860pxの目盛りを付けた画像を作る（w_*.py の座標を読む用）。 python3 grid.py 元.pdf 出力の頭 1,2,3"""
import sys,pymupdf
from PIL import Image,ImageDraw,ImageFont
pdf,out=sys.argv[1:3]; ps=[int(x) for x in sys.argv[3].split(',')]
d=pymupdf.open(pdf); F=ImageFont.truetype('/home/claude/fonts/BIZUDPGothic-Regular.ttf',11)
Z=1.75
for p in ps:
    g=d[p-1]; g.remove_rotation(); z=860*Z/g.rect.width; m=g.get_pixmap(matrix=pymupdf.Matrix(z,z)); im=Image.frombytes('RGB',(m.width,m.height),m.samples); dr=ImageDraw.Draw(im,'RGBA')
    F=ImageFont.truetype('/home/claude/fonts/BIZUDPGothic-Regular.ttf',18)
    for v in range(0,860,20):
        dr.line([v*Z,0,v*Z,im.height],fill=(255,0,0,90 if v%100==0 else 28),width=1)
        if v%100==0:
            for yy in range(0,1217,200): dr.text((v*Z+2,yy*Z+2),str(v),fill=(255,0,0),font=F)
    for v in range(0,1217,20):
        dr.line([0,v*Z,im.width,v*Z],fill=(0,0,255,110 if v%100==0 else 30),width=1)
        if v%40==0: dr.text((1,v*Z-9),str(v),fill=(0,0,255),font=F); dr.text((im.width-42,v*Z-9),str(v),fill=(0,0,255),font=F)
    im.save(f'{out}{p}.jpg',quality=85)
    print(im.size)
