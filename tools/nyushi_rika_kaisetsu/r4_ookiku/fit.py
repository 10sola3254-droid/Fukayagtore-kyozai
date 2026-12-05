import json, subprocess, os, sys, pymupdf as f, re
y=sys.argv[1]; ovp=f'ov{y[2:]}.json'
D=json.load(open(f'd{y[2:]}.json'))
titles=[q['title'] for q in D['Q']]
env=dict(os.environ,NOINTRO='1',SRC=f'/tmp/v{y[2:]}/a.pdf',DRAFT=f'd{y[2:]}.json',YEAR=y,OVR=ovp,OUTN=f'nyushi-{y}-rika-kaisetsu-new')
for it in range(8):
    subprocess.run(['python3','build.py'],env=env,capture_output=True)
    d=f.open(f'nyushi-{y}-rika-kaisetsu-new.pdf')
    bad=[]
    for i,p in enumerate(d):
        t=sorted([l for b in p.get_text('dict')['blocks'] if b['type']==0 for l in b['lines'] if l['bbox'][1]<780],key=lambda l:l['bbox'][1])
        first=''.join(s['text'] for s in t[0]['spans']) if t else ''
        if not (first.startswith('大問') or first.startswith('中3') or first.startswith('問')):
            # find question title on previous page
            prev=d[i-1].get_text()
            qi=[k for k,tt in enumerate(titles) if tt in prev]
            bad.append(qi[-1] if qi else None)
    print(y,'iter',it,'pages',len(d),'bad',bad)
    if not bad: break
    ov=json.load(open(ovp)) if os.path.exists(ovp) else {}
    for k in bad:
        if k is None: continue
        o=ov.setdefault(str(k),{})
        o['_zscale']=round(max(0.7,float(o.get('_zscale',1.3))-0.15),2)
        o['_mscale']=round(max(0.6,float(o.get('_mscale',1))-0.1),2)
    json.dump(ov,open(ovp,'w'),ensure_ascii=False)
