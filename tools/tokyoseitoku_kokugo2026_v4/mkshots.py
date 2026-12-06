import os
import sys
from spec import Q
from shots import piece, join
out={}
for k,v in Q.items():
    if not v['pieces']: continue
    ps=[]
    for pc in v['pieces']:
        p=pc[0]['p']
        ps.append(piece(p,pc,extra=2 if p==19 else 1))
    im=join(ps); os.makedirs('img',exist_ok=True); fn=f"img/{k.replace(' ','_')}.png"; im.save(fn); out[k]=im.size
    print(k, im.size)
# 筆順（俳）と漢字の問題は位置を決めて切り出す
from PIL import Image
im = Image.open('rot/p20.png')
im.crop((1420, 220, 1740, 500)).save('img/hai.png')
im.crop((790, 90, 1430, 900)).save('img/kanji1.png')
im.crop((330, 90, 800, 900)).save('img/kanji2.png')
