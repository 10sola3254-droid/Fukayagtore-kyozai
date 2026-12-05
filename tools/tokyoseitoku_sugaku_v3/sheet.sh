#!/bin/bash
# usage: sheet.sh pdf prefix dpi
cd "$(dirname "$0")/out" && rm -f ${2}-*.png ${2}s*.png && pdftoppm -r ${3:-60} -png $1 $2 && python3 -c "
from PIL import Image
import glob
fs=sorted(glob.glob('${2}-*.png'))
for k in range(0,len(fs),4):
    ims=[Image.open(f) for f in fs[k:k+4]]
    w=sum(i.width for i in ims);h=max(i.height for i in ims)
    o=Image.new('RGB',(w+10*len(ims),h),'gray');x=0
    for i in ims: o.paste(i,(x,0));x+=i.width+10
    o.save(f'${2}s{k//4}.png')
print(len(fs),'pages')"
