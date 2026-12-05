import pymupdf as f, json, re
d=f.open('/tmp/v26/r4.pdf')
def hexc(c): return None if c is None else '#%02x%02x%02x'%tuple(int(v*255) for v in c)
def inside(bb,r,pad=1):
    cx=(bb[0]+bb[2])/2; cy=(bb[1]+bb[3])/2
    return r[0]-pad<=cx<=r[2]+pad and r[1]-pad<=cy<=r[3]+pad
E_=[]
for pi,p in enumerate(d):
    lines=[]
    for b in p.get_text('dict')['blocks']:
        if b['type']!=0: continue
        for l in b['lines']:
            if not (45<l['bbox'][1]<790): continue
            lines.append({'bb':[round(x,1) for x in l['bbox']],'sp':[{'t':s['text'],'c':'#%06x'%s['color'],'b':bool(s['flags']&16),'sz':round(s['size'],1),'bb':[round(x,1) for x in s['bbox']]} for s in l['spans']]})
    boxes=[]
    for g in p.get_drawings():
        r=g['rect']; fi=hexc(g.get('fill')); co=hexc(g.get('color'))
        if r.width<100 or r.height<12: continue
        k=None
        if fi=='#1f4e78' and r.width>500: k='bar'
        elif fi=='#fff7e1' and r.width>500: k='kik'
        elif fi=='#f2f2f2' and r.width>500: k='mon'
        elif fi is None and co=='#2e7d32' and r.width>500: k='zu'
        elif fi is None and co=='#c62828' and r.x0<35 and r.width>200: k='ans'
        elif fi=='#edf5ec' and r.x0>300: k='goku'
        elif fi=='#fff7ed' and r.x0>300: k='machi'
        if k: boxes.append((k,[round(x,1) for x in r]))
    used=set()
    for k,r in boxes:
        ls=[i for i,l in enumerate(lines) if inside(l['bb'],r)]
        used.update(ls)
        e={'k':k,'page':pi,'r':r,'lines':[lines[i] for i in ls]}
        if k=='mon':
            e['imgs']=[{'xref':im['xref'],'bb':[round(x,1) for x in im['bbox']]} for im in p.get_image_info(xrefs=True) if inside(im['bbox'],r)]
        E_.append(e)
    for i,l in enumerate(lines):
        if i not in used: E_.append({'k':'free','page':pi,'r':l['bb'],'lines':[l]})
E_.sort(key=lambda e:(e['page'],e['r'][1]+(0.5 if e['k']=='free' else 0),e['r'][0]))
# merge free lines following ans into steps groups
out=[]
for e in E_:
    if e['k']=='free' and out and out[-1]['k'] in('steps',) and out[-1]['page']==e['page']:
        out[-1]['lines']+=e['lines']; r=out[-1]['r']; out[-1]['r']=[min(r[0],e['r'][0]),min(r[1],e['r'][1]),max(r[2],e['r'][2]),max(r[3],e['r'][3])]
    elif e['k']=='free' and out and out[-1]['k'] in('ans','goku','machi') :
        # find last ans on same page
        e=dict(e); e['k']='steps'; out.append(e)
    else: out.append(e)
json.dump(out,open('elems2.json','w'),ensure_ascii=False)
from collections import Counter; print(Counter(e['k'] for e in out))
