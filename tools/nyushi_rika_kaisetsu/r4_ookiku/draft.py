import json, re, html
E=json.load(open('elems2.json'))
COL={'#c62828':'r','#c07000':'o','#1f4e79':'n','#2e7d32':'g','#888888':'gr'}
def span_html(sp, base):
    t=html.escape(sp['t'])
    if not t: return ''
    cls=COL.get(sp['c'])
    if sp['sz']<base*0.8 and sp['t'].strip():
        return f'@@SUP[{t}]'
    if cls and sp['b']: return f'<b class="{cls}">{t}</b>'
    if sp['b']: return f'<b>{t}</b>'
    if cls: return f'<span class="{cls}">{t}</span>'
    return t
def rows_of(lines, skip_labels=()):
    ls=sorted(lines,key=lambda l:(l['bb'][1],l['bb'][0]))
    rows=[]
    for l in ls:
        sps=[s for s in l['sp'] if s['t'].strip() not in skip_labels or s['c']!='#ffffff']
        sps=[s for s in sps if s['c']!='#ffffff']
        if not sps: continue
        if rows and abs(rows[-1]['y']-l['bb'][1])<4: rows[-1]['segs'].append((l['bb'][0],sps))
        else: rows.append({'y':l['bb'][1],'segs':[(l['bb'][0],sps)]})
    out=[]
    for r in rows:
        segs=sorted(r['segs'])
        base=max(s['sz'] for _,sps in segs for s in sps)
        out.append({'x':[round(x) for x,_ in segs],'h':[''.join(span_html(s,base) for s in sps) for _,sps in segs]})
    return out
def flat(rows):
    s=''
    for r in rows: s+='　'.join(r['h'])
    return s
Q=[];sec=None;intro=[]
for e in E:
    k=e['k']
    if k=='bar':
        t=''.join(s['t'] for l in e['lines'] for s in l['sp'])
        big=[s for l in e['lines'] for s in l['sp'] if s['sz']>=12]
        if big: sec=big[0]['t']; continue
        ws=[(l['bb'][0],''.join(s['t'] for s in l['sp'])) for l in e['lines']]
        title=[w for x,w in ws if 60<x<500][0]; pts=[w for x,w in ws if x>500][0]; dai=[w for x,w in ws if x<60][0]
        Q.append({'sec':sec,'dai':dai,'title':title,'pts':pts,'zu':[],'steps_rows':[],'page':e['page']})
        continue
    if not Q: intro.append(e); continue
    q=Q[-1]
    if k=='kik': q['kik']=flat(rows_of(e['lines'])).replace('聞かれていること','',1)
    elif k=='mon': q['mon']=rows_of(e['lines']); q['imgs']=e['imgs']; q['mon_page']=e['page']
    elif k=='zu': q['zu'].append({'page':e['page'],'r':e['r']})
    elif k=='ans': q['ans']=flat(rows_of(e['lines'])).replace('答え','',1).strip()
    elif k=='goku': q['goku']=flat(rows_of(e['lines'])).replace('関連する語句','',1)
    elif k=='machi': q['machi']=flat(rows_of(e['lines'])).replace('間違えやすい！','',1)
    elif k in('steps','free'):
        for l in e['lines']: q['steps_rows'].append((e['page'],l))
# steps: split by labels
for q in Q:
    ls=sorted(q.pop('steps_rows'),key=lambda pl:(pl[0],pl[1]['bb'][1]+(0 if pl[1]['sp'][0]['c']=='#ffffff' else 0.1),pl[1]['bb'][0]))
    toki=None; steps=[]; cur=None; math=False; pend=[]
    for pg,l in ls:
        lab=l['sp'][0]
        if lab['c']=='#ffffff' and lab['t'].startswith('解き方'):
            cur='toki'; toki=[l]; continue
        if lab['c']=='#ffffff' and lab['t'].startswith('ステップ'):
            steps.append([l]); cur='st'; continue
        x=l['bb'][0]
        near=[i for i in range(len(steps)) if abs(steps[i][0]['bb'][1]-l['bb'][1])<6] if steps else []
        if 75<x<100 or near:
            # attach to step label with nearest y (labels may come later in sort order)
            pass
        if cur=='toki' and x<30 and not near: toki.append(l); continue
        pend.append(l)
        if not (75<x<83 or x<35): math=True
    for l in pend:
        if steps:
            best=min(range(len(steps)),key=lambda i:abs(steps[i][0]['bb'][1]-l['bb'][1]) if steps[i][0]['bb'][1]-l['bb'][1]<12 else 999)
            steps[best].append(l)
    q['toki']=flat(rows_of([dict(l,sp=l['sp'][1:]) if i==0 else l for i,l in enumerate(toki)])) if toki else ''
    q['steps']=[flat(rows_of(st[1:])) for st in steps]
    q['steps_math']=math
json.dump({'intro':[flat(rows_of(e['lines'])) for e in intro],'Q':Q},open('draft.json','w'),ensure_ascii=False,indent=0)
for i,q in enumerate(Q):
    flag=[]
    for k in ('kik','ans','goku','machi','toki'):
        if '@@SUP' in q.get(k,''): flag.append(k)
    if any('@@SUP' in s for s in q['steps']): flag.append('steps')
    if any('@@SUP' in h for r in q['mon'] for h in r['h']): flag.append('mon')
    print(i,q['dai'],q['title'],q['pts'],'zu',len(q['zu']),'imgs',len(q['imgs']),'steps',len(q['steps']),'MATH' if q['steps_math'] else '',flag)
