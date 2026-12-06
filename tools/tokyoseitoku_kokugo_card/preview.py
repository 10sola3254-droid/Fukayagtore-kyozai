"""本文ページにマーカーを引いた画像を /tmp/pv_年度_ページ.png に出す（確認用）。"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'y' + os.environ['TSY']))
from spec import Q, LIST
from shots import marked
Y = os.environ['TSY']
only = [int(a) for a in sys.argv[1:]]
for dai, pages in LIST.items():
    for p, xr in pages:
        if only and p not in only: continue
        marks = []
        for k, v in Q.items():
            if not k.startswith(dai): continue
            for pc in v['pieces']:
                for m in pc:
                    if m['p'] == p: mm = dict(m); mm['q'] = v['qn']; mm['tag'] = k.split()[1]; marks.append(mm)
        im, _ = marked(p, marks, mode='list')
        if xr: im = im.crop((xr[0], 0, xr[1], im.height))
        im.resize((im.width * 2 // 3, im.height * 2 // 3)).save(f'/tmp/pv_{Y}_{p}.png')
        print(f'/tmp/pv_{Y}_{p}.png')
