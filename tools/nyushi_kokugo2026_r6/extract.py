import pymupdf,re,json,sys
d=pymupdf.open(sys.argv[1])
cur=None; out={}
for n,p in enumerate(d):
    items=[]
    for b in p.get_text('blocks'):
        m=re.search(r'大問(\d)（(問[^）]+)）|大問(5)｜',b[4])
        if m and b[1]>35: items.append((b[1],'H',(f"{m.group(1)}-{m.group(2)}" if m.group(1) else '5')))
    for g in p.get_drawings():
        r=g['rect']
        if g.get('fill')==(1.0,1.0,1.0) and r.x0>300 and r.width>150 and r.height>20:
            items.append((r.y0,'Q',[n,r.x0,r.y0,r.x1,r.y1]))
    for y,k,v in sorted(items,key=lambda x:x[0]):
        if k=='H': cur=v; out.setdefault(cur,[])
        elif cur: 
            if v not in out[cur]: out[cur].append(v)
json.dump(out,open('/home/claude/build/quotes.json','w'),ensure_ascii=False)
for k,v in out.items(): print(k,len(v),[round(q[4]-q[2]) for q in v])
