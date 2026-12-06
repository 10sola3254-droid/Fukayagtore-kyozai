import os
import sys
Y = os.environ['TSY']; YD = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'y' + Y)
sys.path.insert(0, YD); os.chdir(YD)
from spec import Q
import spec as SP
from shots import piece, join
out={}
for k,v in Q.items():
    if not v['pieces']: continue
    ps=[]
    for pc in v['pieces']:
        p=pc[0]['p']
        ps.append(piece(p,pc,extra=getattr(SP,'EXTRA',{}).get(p,1)))
    im=join(ps); os.makedirs('img',exist_ok=True); fn=f"img/{k.replace(' ','_')}.png"; im.save(fn); out[k]=im.size
    print(k, im.size)
# 筆順・漢字の問題など、決まった場所を切り出す（spec.CROPS = {名前: (ページ, (x0,y0,x1,y1))}）
from PIL import Image
for name, (p, box) in getattr(SP, 'CROPS', {}).items():
    Image.open(f'rot/p{p}.png').crop(box).save(f'img/{name}.png')
