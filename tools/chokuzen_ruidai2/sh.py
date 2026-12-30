import sys,fitz
from PIL import Image
fs=sys.argv[3:];L=[]
for f in fs:
    for p in fitz.open(f): x=p.get_pixmap(dpi=int(sys.argv[2])); L.append(Image.frombytes('RGB',(x.width,x.height),x.samples))
n=min(6,len(L)) if len(L)<=12 else 7;w,h=L[0].size;S=Image.new('RGB',((w+3)*n,(h+3)*-(-len(L)//n)),'gray')
for i,m in enumerate(L): S.paste(m,((i%n)*(w+3),(i//n)*(h+3)))
S.save(sys.argv[1]);print(S.size,len(L))
