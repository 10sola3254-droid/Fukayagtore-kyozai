import pymupdf as f, json, re, sys, html, os
SRC,OUT=sys.argv[1],sys.argv[2]
d=f.open(SRC)
def hx(c): return None if c is None else '#%02x%02x%02x'%tuple(int(v*255) for v in c)
COL={'#c62828':'r','#c07000':'o','#1f3a5f':'n','#1f4e79':'n','#2e7d32':'g'}
def sp_html(s,base):
    t=html.escape(s['text'])
    if not t.strip(): return t
    c='#%06x'%s['color']; b=bool(s['flags']&16); cls=COL.get(c)
    if s['size']<base*0.8: return f'@@SUP[{t}]'
    if c=='#c62828': return f'<b class="r">{t}</b>'
    if s.get('_hl'): return f'<b>{t}</b>'
    if cls=='n' and b: return f'<b>{t}</b>'
    if b: return f'<b>{t}</b>'
    return t
def lh(spans):
    if not spans: return ''
    base=max(s['size'] for s in spans)
    return ''.join(sp_html(s,base) for s in spans)
L=[]; BOX={}; IMG={}
for pi,p in enumerate(d):
    bx=[]
    for g in p.get_drawings():
        r=g['rect']
        if r.width>300 and r.height>14 and (g.get('color') is not None): bx.append(tuple(r))
    BOX[pi]=bx
    IMG[pi]=[(tuple(im['bbox'])) for im in p.get_image_info()]
    for b in p.get_text('dict')['blocks']:
        if b['type']!=0: continue
        for l in b['lines']:
            if l['bbox'][1]>800 or not ''.join(s['text'] for s in l['spans']).strip(): continue
            L.append({'p':pi,'bb':l['bbox'],'sp':l['spans']})
L.sort(key=lambda l:(l['p'],round(l['bb'][1]),l['bb'][0]))
def white(s): return '#%06x'%s['color']=='#ffffff'
def box_of(l, minh=0):
    x=(l['bb'][0]+l['bb'][2])/2; y=(l['bb'][1]+l['bb'][3])/2
    c=[r for r in BOX[l['p']] if r[0]-1<=x<=r[2]+1 and r[1]-1<=y<=r[3]+1 and r[3]-r[1]>=minh]
    return min(c,key=lambda r:(r[2]-r[0])*(r[3]-r[1])) if c else None
def inb(l,r,p): 
    return l['p']==p and r[0]-1<=(l['bb'][0]+l['bb'][2])/2<=r[2]+1 and r[1]-1<=(l['bb'][1]+l['bb'][3])/2<=r[3]+1
Q=[]; sec=None; used=set(); state=None; unm=[]
HDR={}
for i,l in enumerate(L):
    sp=l['sp']
    if white(sp[0]) and re.fullmatch(r'問\d+(\(\d\))?',sp[0]['text'].strip()) and sp[0]['size']>=10:
        js=[j for j,m in enumerate(L) if j!=i and m['p']==l['p'] and abs(m['bb'][1]-l['bb'][1])<6 and m['bb'][0]>55]
        HDR[i]=js
for i,js in HDR.items(): used.update(js)
ZT={}
for i,l in enumerate(L):
    sp=l['sp']
    if white(sp[0]) and sp[0]['text'].strip()=='図で見る':
        js=[j for j,m in enumerate(L) if j!=i and m['p']==l['p'] and abs(m['bb'][1]-l['bb'][1])<6 and m['bb'][0]>55]
        ZT[i]=js; used.update(js)
pend_scene=None
STEP={}
for i,l in enumerate(L):
    sp=l['sp']
    if white(sp[0]) and re.fullmatch(r'\d',sp[0]['text'].strip()) and l['bb'][0]<45 and sp[0]['size']<14:
        js=[j for j,m in enumerate(L) if j!=i and m['p']==l['p'] and abs(m['bb'][1]-l['bb'][1])<5 and 40<m['bb'][0]<320 and not white(m['sp'][0])]
        STEP[i]=js; used.update(js)
MCH={}
for i,l in enumerate(L):
    sp=l['sp']
    if white(sp[0]) and sp[0]['text'].strip().startswith('間違えやすい'):
        js=[j for j,m in enumerate(L) if j!=i and m['p']==l['p'] and abs(m['bb'][1]-l['bb'][1])<8 and m['bb'][0]>l['bb'][0] and not white(m['sp'][0])]
        MCH[i]=js; used.update(js)
def follow(i,xmax,maxgap=23):
    out=[]; last=L[i]['bb'][1]
    for j in range(i+1,len(L)):
        m=L[j]
        if m['p']!=L[i]['p']: break
        if j in used: continue
        if m['bb'][0]<xmax and 0<m['bb'][1]-last<maxgap and not white(m['sp'][0]):
            out.append(j); last=m['bb'][1]
        elif m['bb'][0]<xmax and m['bb'][1]-last>=maxgap: break
    return out
for i,l in enumerate(L):
    if i in used: continue
    sp=l['sp']; t0=sp[0]['text'].strip(); full=''.join(s['text'] for s in sp)
    # section
    if re.match(r'^(解説)?\s*大問\d',full.strip()) and max(s['size'] for s in sp)>=11.5 and not white(sp[-1]):
        sec=full.replace('解説','').strip(); state=None; continue
    if white(sp[0]) and sp[0]['size']>=18 and re.fullmatch(r'\d',t0): continue
    if (white(sp[0]) and 34<l['bb'][0]<45 and re.match(r'(場面|観察|実験|ノート|会話|資料|調べ|生物|カード|表|図)',t0) and t0!='図で見る'):
        same=[j for j,m in enumerate(L) if j!=i and m['p']==l['p'] and abs(m['bb'][1]-l['bb'][1])<5 and m['bb'][0]>55 and j not in used]
        r=box_of(l)
        if r: same+= [j for j,m in enumerate(L) if j>i and j not in used and j not in same and inb(m,r,l['p'])]
        used.update(same)
        pend_scene=f'<b>{html.escape(t0)}</b>　'+html.escape(''.join(s['text'] for s in sp[1:])+''.join(''.join(s['text'] for s in L[j]['sp']) for j in same)); continue
    if white(sp[0]) and re.fullmatch(r'問\d+(\(\d\))?',t0) and sp[0]['size']>=10:
        rest=[s for s in sp[1:] if s['text'].strip()]
        title=''.join(s['text'] for s in rest).strip()
        same=HDR[i]
        pts=''
        for j in same:
            tt=''.join(s['text'] for s in L[j]['sp']).strip()
            if re.fullmatch(r'\d+点',tt): pts=tt
            else: title+=tt
            used.add(j)
        m=re.search(r'大問(\d)',sec or ''); dai=f'大問{m.group(1)}' if m else ''
        Q.append({'scene':pend_scene,'sec':sec,'dai':dai,'title':f'{t0} {title}','pts':pts,'zu':[],'zt':[],'steps':[],'imgs':[],'mon':[],'goku':'','machi':'','toki':'','kik':'','ans':''})
        state='q'; pend_scene=None; continue
    if not Q: continue
    q=Q[-1]
    if white(sp[0]) and t0.startswith('聞かれていること'):
        r=box_of(l)
        ls=[j for j,m in enumerate(L) if j>=i and r and inb(m,r,l['p'])] or [i]
        used.update(ls)
        q['kik']=''.join(lh([s for s in L[j]['sp'] if not white(s)]) for j in ls); continue
    if white(sp[0]) and t0=='本番の問題':
        r=box_of(l,30); ls=[j for j,m in enumerate(L) if j>i and inb(m,r,l['p'])]
        used.update(ls)
        rows=[]
        for j in ls:
            m=L[j]; h=lh(m['sp'])
            if rows and abs(rows[-1]['y']-m['bb'][1])<4: rows[-1]['x'].append(round(m['bb'][0])); rows[-1]['h'].append(h)
            else: rows.append({'y':m['bb'][1],'x':[round(m['bb'][0])],'h':[h]})
        q['mon']=rows; q['mon_page']=l['p']; q['mon_box']=r
        q['imgs']=[{'bb':list(b)} for b in IMG[l['p']] if r[0]-2<=b[0] and b[2]<=r[2]+2 and r[1]-2<=b[1] and b[3]<=r[3]+2]
        # drawings inside (tables)?
        dr=[g for g in d[l['p']].get_drawings() if g['type']=='s' and r[0]<g['rect'].x0 and g['rect'].x1<r[2] and r[1]<g['rect'].y0 and g['rect'].y1<r[3] and g['rect'].width>100]
        q['mon_table']=len(dr)>0
        continue
    if white(sp[0]) and t0=='図で見る':
        r=box_of(l,30)
        ls=[j for j,m in enumerate(L) if j>=i and inb(m,r,l['p'])]; used.update(ls)
        title=''.join(s['text'] for s in sp[1:]).strip()
        same=ZT.get(i,[])
        for j in same: title+=''.join(s['text'] for s in L[j]['sp']).strip()
        top=max(L[j]['bb'][3] for j in [i]+same)+1
        q['zu'].append({'page':l['p'],'r':[r[0],top,r[2],r[3]]}); q['zt'].append(title); continue
    if white(sp[0]) and t0=='答え':
        fj=follow(i,36); used.update(fj)
        q['ans']=lh([s for s in sp[1:] if s['text'].strip()])+''.join(lh(L[j]['sp']) for j in fj); state='ans'; continue
    if white(sp[0]) and t0.startswith('間違えやすい'):
        r=box_of(l) 
        ls=[j for j,m in enumerate(L) if j>=i and r and inb(m,r,l['p'])] or [i]
        used.update(ls)
        ls=sorted(set(ls)|set(MCH.get(i,[])),key=lambda j:(L[j]['bb'][1]//6,L[j]['bb'][0]))
        fj=[j for j in follow(max(ls),60) if j not in ls]; used.update(fj)
        q['machi']=''.join(lh([s for s in L[j]['sp'] if not white(s)]) for j in ls+fj); state='q'; continue
    if t0.startswith('関連する語句'): q['_gstart']=1; continue
    if state in('ans','goku','q') and white(sp[0]) and re.fullmatch(r'\d',t0) and l['bb'][0]<45:
        q['steps'].append((lh([s for s in sp[1:] if s['text'].strip()])+''.join(lh(L[j]['sp']) for j in STEP.get(i,[]))).strip()); q['_sy']=l['bb'][1]; continue
    if state in('ans','goku','q') and l['bb'][0]<320 and q['steps'] and '_gstart' in q and l['bb'][0]>40:
        q['steps'][-1]+=lh(sp); continue
    if state in('ans','goku') and l['bb'][0]>=320 and '_gstart' in q:
        q.setdefault('_gl',[]).append(l); continue
    unm.append((l['p']+1,round(l['bb'][0]),round(l['bb'][1]),full[:50]))
for q in Q:
    gl=q.get('_gl',[])
    terms=sorted([l for l in gl if '#%06x'%l['sp'][0]['color']=='#c62828' and l['bb'][0]<365],key=lambda l:(l['p'],l['bb'][1]))
    rows=[]
    for t in terms: rows.append({'t':t,'d':[]})
    for l in gl:
        if any(l is r['t'] for r in rows): continue
        # assign to term whose y is closest at or above (y-8)
        cand=[r for r in rows if r['t']['p']==l['p'] and r['t']['bb'][1]-9<=l['bb'][1]]
        if cand: max(cand,key=lambda r:r['t']['bb'][1])['d'].append(l)
    out=[]
    for r in rows:
        t=r['t']; term=html.escape(t['sp'][0]['text']); rest=lh(t['sp'][1:])
        ds=sorted(r['d'],key=lambda l:(l['bb'][1],l['bb'][0]))
        out.append(f'<b class="r">{term}</b>…'+rest+''.join(lh(l['sp']) for l in ds))
    if out: q['goku']='　'.join(out)
    for k in list(q):
        if k.startswith('_'): del q[k]
FORCE=[int(x) for x in os.environ.get('FORCE_TBL','').split(',') if x]
for k in FORCE: Q[k]['mon_table']=True
json.dump({'intro':[],'Q':Q},open(OUT,'w'),ensure_ascii=False)
print(len(Q),'questions'); 
for u in unm: print('UNM',u)
