import re, math, itertools, html
C=dict(r='#C00000',b='#1769AA',g='#2E7D32',o='#C07000',k='#222',n='#1F4E79',p='#7B2D8E')
FL=dict(y='#FFE9A0',b='#CBE3F7',g='#D5EDD5',o='#FBD9B5',p='#EBD9F3',w='#F6F6F6')
def fr(a,b): return f'<span class="fr"><span>{a}</span><span>{b}</span></span>'
def T(s):
    s=re.sub(r'\{\{y:([^|]+)\|([^|]+)\|([^|]+)\|([^}]+)\}\}',lambda m:'<span class="fr yk"><span><s>%s</s><sup>%s</sup></span><span><s>%s</s><sub>%s</sub></span></span>'%(m[1],m[3],m[2],m[4]),s)
    s=re.sub(r'\{\{([^|{}]+)\|([^{}]+)\}\}',lambda m:fr(m[1],m[2]),s)
    s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s)
    s=re.sub(r'\[\[(.+?)\]\]',r'<b class="r">\1</b>',s)
    s=re.sub(r'<<(.+?)>>(?!>)',r'<span class="g">\1</span>',s,flags=re.S)
    s=re.sub(r'\[(\d)\]',r'<span class="cd">\1</span>',s)
    return s.replace('\n','<br>')
def prob_frac(hit,tot):
    g=math.gcd(hit,tot)
    return fr(hit,tot) if g==1 else T('{{y:%d|%d|%d|%d}}＝{{%d|%d}}'%(hit,tot,hit//g,tot//g,hit//g,tot//g))
def pts(s):
    d={}
    for t in s.split(';'):
        n,c=t.split(); x,y=c.split(','); d[n]=(float(x),float(y))
    return d
def tw(s): return sum(13.5 if ord(c)>0x2fff or c in '①②③④⑤⑥' else 8.2 for c in s)
def fig(P,polys=(),segs=(),dash=(),fill={},tick={},ang={},rt=(),len_={},call={},par=(),hl={},lab={},w=170,h=None,txt=(),dots=(),circ=None,fs=14,nolab=(),ren={},badge=()):
    if isinstance(P,str): P=pts(P)
    xs=[p[0] for p in P.values()]; ys=[p[1] for p in P.values()]
    if circ: xs+=[circ[0]-circ[2],circ[0]+circ[2]]; ys+=[circ[1]-circ[2],circ[1]+circ[2]]
    k=(w-36)/(max(xs)-min(xs))
    if h: k=min(k,(h-36)/max(1e-6,(max(ys)-min(ys))))
    X0,Y1=min(xs),max(ys)
    Q={n:((x-X0)*k,(Y1-y)*k) for n,(x,y) in P.items()}
    o=[];top=[];bb=[0,0,(max(xs)-X0)*k,(Y1-min(ys))*k]
    def ext(x0,y0,x1,y1):
        bb[0]=min(bb[0],x0);bb[1]=min(bb[1],y0);bb[2]=max(bb[2],x1);bb[3]=max(bb[3],y1)
    S=[]
    for p in polys: S+= [(p[i],p[(i+1)%len(p)]) for i in range(len(p))]
    S+=[(s[0],s[1]) for s in segs]
    for f,c in fill.items():
        for ff in f.split('+'):
            o.append('<polygon points="%s" fill="%s"/>'%(' '.join('%.1f,%.1f'%Q[n] for n in ff),FL[c]))
    def un(a,b):
        d=math.hypot(b[0]-a[0],b[1]-a[1]) or 1; return (b[0]-a[0])/d,(b[1]-a[1])/d
    if circ:
        o.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="#222" stroke-width="1.3"/>'%((circ[0]-X0)*k,(Y1-circ[1])*k,circ[2]*k))
    for a,v in ang.items():
        n=int(v[0]);c=C[v[1]];r=15+ (4 if n>1 else 0)
        V,A,B=Q[a[1]],Q[a[0]],Q[a[2]]
        u1,u2=un(V,A),un(V,B)
        sw=1 if u1[0]*u2[1]-u1[1]*u2[0]>0 else 0
        for i in range(n):
            rr=r-i*4
            p1=(V[0]+u1[0]*rr,V[1]+u1[1]*rr);p2=(V[0]+u2[0]*rr,V[1]+u2[1]*rr)
            if i==0: o.append('<path d="M%.1f,%.1f L%.1f,%.1f A%d,%d 0 0 %d %.1f,%.1f Z" fill="%s" fill-opacity=".22"/>'%(*V,*p1,rr,rr,sw,*p2,c))
            o.append('<path d="M%.1f,%.1f A%d,%d 0 0 %d %.1f,%.1f" fill="none" stroke="%s" stroke-width="1.6"/>'%(*p1,rr,rr,sw,*p2,c))
    for a in rt:
        V,A,B=Q[a[1]],Q[a[0]],Q[a[2]];u1,u2=un(V,A),un(V,B);r=9
        o.append('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f" fill="none" stroke="#C00000" stroke-width="1.4"/>'%(V[0]+u1[0]*r,V[1]+u1[1]*r,V[0]+(u1[0]+u2[0])*r,V[1]+(u1[1]+u2[1])*r,V[0]+u2[0]*r,V[1]+u2[1]*r))
    for a,b in S: o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#222" stroke-width="1.4" stroke-linecap="round"/>'%(*Q[a],*Q[b]))
    for s in dash: o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1.6" stroke-dasharray="5 3"/>'%(*Q[s[0]],*Q[s[1]],C[s[2]] if len(s)>2 else '#222'))
    for s,c in hl.items():
        o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="3.4" stroke-linecap="round"/>'%(*Q[s[0]],*Q[s[1]],C[c]))
    for s,v in tick.items():
        v=str(v);n=int(v[0]);c=C[v[1]] if len(v)>1 else C['r']
        a,b=Q[s[0]],Q[s[1]];u=un(a,b);m=((a[0]+b[0])/2,(a[1]+b[1])/2)
        if n==9: # circle mark
            o.append('<circle cx="%.1f" cy="%.1f" r="4.5" fill="#fff" stroke="%s" stroke-width="1.8"/>'%(*m,c)); continue
        for i in range(n):
            t=(i-(n-1)/2)*4.5; x,y=m[0]+u[0]*t,m[1]+u[1]*t
            o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2"/>'%(x-u[1]*6,y+u[0]*6,x+u[1]*6,y-u[0]*6,c))
    for s in par:
        a,b=Q[s[0]],Q[s[1]];u=un(a,b);f=.64 if (s[:2] in tick or s[1::-1] in tick) else .5
        m=(a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f)
        o.append('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f" fill="none" stroke="#1769AA" stroke-width="2"/>'%(m[0]-u[0]*6-u[1]*5,m[1]-u[1]*6+u[0]*5,m[0]+u[0]*2,m[1]+u[1]*2,m[0]-u[0]*6+u[1]*5,m[1]-u[1]*6-u[0]*5))
    for n in dots: o.append('<circle cx="%.1f" cy="%.1f" r="3.2" fill="#C00000"/>'%Q[n])
    boxes=[]
    cx=sum(q[0] for q in Q.values())/len(Q);cy=sum(q[1] for q in Q.values())/len(Q)
    def halo(x,y,s,c='#222',b=False,f=fs): 
        return '<text x="%.1f" y="%.1f" font-size="%g" text-anchor="middle" dominant-baseline="central" fill="%s" stroke="#fff" stroke-width="3" paint-order="stroke"%s>%s</text>'%(x,y,f,c,' font-weight="bold"' if b else '',s)
    L=[(Q[a],Q[b]) for a,b in S]+[(Q[s[0]],Q[s[1]]) for s in dash]
    def seghit(x0,y0,x1,y1,a,b):
        for i in range(25):
            t=i/24;x=a[0]+(b[0]-a[0])*t;y=a[1]+(b[1]-a[1])*t
            if x0<x<x1 and y0<y<y1:return True
        return False
    def ov(p,q): return not(p[2]<q[0] or q[2]<p[0] or p[3]<q[1] or q[3]<p[1])
    for n,q in Q.items():
        if n in nolab: continue
        if n in lab: dx,dy=lab[n]
        else:
            u=un((cx,cy),q);dx,dy=u[0]*12,u[1]*12
            best=None
            for i in range(16):
                t=i*math.pi/8;ux,uy=math.cos(t),math.sin(t);x,y=q[0]+ux*12,q[1]+uy*12
                cost=sum(6 for a,b in L if seghit(x-6,y-7,x+6,y+7,a,b))-2*(ux*u[0]+uy*u[1])+sum(20 for bx in boxes if ov(bx,(x-6,y-7,x+6,y+7)))
                if best is None or cost<best[0]: best=(cost,ux*12,uy*12)
            dx,dy=best[1:]
        x,y=q[0]+dx,q[1]+dy;top.append(halo(x,y,ren.get(n,n)));ext(x-7,y-8,x+7,y+8);boxes.append((x-6,y-7,x+6,y+7))
    for s,v in len_.items():
        c='#222';flip=1;off=14
        m=re.match(r'^([rbgok]):',v)
        if m:c=C[m[1]];v=v[2:]
        if '^' in v:off=30;v=v.replace('^','')
        on=v[0]=='='
        if on:v=v[1:]
        if v[0]=='-':flip=-1;v=v[1:]
        a,b=Q[s[0]],Q[s[1]];u=un(a,b);nx,ny=-u[1],u[0];mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2
        pg=[p for p in polys if s[0] in p and s[1] in p]
        gx,gy=(sum(Q[z][0] for z in pg[0])/len(pg[0]),sum(Q[z][1] for z in pg[0])/len(pg[0])) if pg else (cx,cy)
        if (mx-gx)*nx+(my-gy)*ny<0:nx,ny=-nx,-ny
        nx*=flip;ny*=flip
        W=tw(v)/2
        if on:
            top.append('<rect x="%.1f" y="%.1f" width="%.1f" height="16" rx="4" fill="#fff" stroke="%s" stroke-width=".8"/>'%(mx-W-2,my-8,2*W+4,c)+halo(mx,my+.5,v,c,c!='#222',12.5));boxes.append((mx-W-2,my-8,mx+W+2,my+8));continue
        o.append('<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f" fill="none" stroke="%s" stroke-width="1" stroke-dasharray="3 2.5"/>'%(a[0]+nx*3,a[1]+ny*3,mx+nx*off*2,my+ny*off*2,b[0]+nx*3,b[1]+ny*3,c))
        x,y=mx+nx*(off+3+W*abs(nx)*.5),my+ny*(off+3)
        top.append('<rect x="%.1f" y="%.1f" width="%.1f" height="15" fill="#fff" fill-opacity=".88"/>'%(x-W,y-7.5,2*W)+halo(x,y,v,c,c!='#222',13));ext(x-W-2,y-9,x+W+2,y+9);boxes.append((x-W,y-8,x+W,y+8))
    for a,v in call.items():
        c=C['k'];fix=None
        for _i in (0,1):
            m=re.match(r'^([rbgok]):',v)
            if m:c=C[m[1]];v=v[2:]
            m=re.match(r'^@(-?\d+),(-?\d+):',v)
            if m:fix=(int(m[1]),int(m[2]));v=v[m.end():]
        V,A,B=Q[a[1]],Q[a[0]],Q[a[2]];u1,u2=un(V,A),un(V,B);bx,by=u1[0]+u2[0],u1[1]+u2[1];d=math.hypot(bx,by) or 1
        tip=(V[0]+bx/d*12,V[1]+by/d*12);W=tw(v)/2+5
        cand=[(math.cos(t*math.pi/12)*r,math.sin(t*math.pi/12)*r) for t in range(24) for r in (34,44,56,68)] if not fix else [fix]
        best=None
        for dx,dy in cand:
            x,y=tip[0]+dx,tip[1]+dy;bxx=(x-W,y-10,x+W,y+10)
            cost=sum(9 for p,q in L if seghit(bxx[0]-2,bxx[1]-2,bxx[2]+2,bxx[3]+2,p,q))+sum(40 for z in boxes if ov(z,bxx))+math.hypot(dx,dy)*.06
            cost+=sum(12 for z in boxes if seghit(*z,tip,(x,y)))
            cost+=2.0*sum(1 for p,q in L if _x(p,q,tip,(x,y)))
            cost+=.04*(max(0,bb[0]-bxx[0])+max(0,bxx[2]-bb[2])+max(0,bb[1]-bxx[1])+max(0,bxx[3]-bb[3]))
            if best is None or cost<best[0]:best=(cost,x,y)
        _,x,y=best;u=un((x,y),tip)
        # start leader at box edge
        t=min((W/abs(u[0]) if abs(u[0])>1e-6 else 1e9),(10/abs(u[1]) if abs(u[1])>1e-6 else 1e9))
        sx,sy=x+u[0]*t,y+u[1]*t
        top.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1.3"/><polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="%s"/>'%(sx,sy,*tip,c,*tip,tip[0]-u[0]*7-u[1]*3,tip[1]-u[1]*7+u[0]*3,tip[0]-u[0]*7+u[1]*3,tip[1]-u[1]*7-u[0]*3,c))
        top.append('<rect x="%.1f" y="%.1f" width="%.1f" height="20" rx="4" fill="#fff" stroke="%s" stroke-width="1.3"/><text x="%.1f" y="%.1f" font-size="13.5" font-weight="bold" text-anchor="middle" dominant-baseline="central" fill="%s">%s</text>'%(x-W,y-10,2*W,c,x,y+.5,c,v))
        boxes.append((x-W,y-10,x+W,y+10));ext(x-W-2,y-12,x+W+2,y+12)
    for kind,key,num,c in badge:
        if kind=='s':
            a,b=Q[key[0]],Q[key[1]];u=un(a,b);m0=((a[0]+b[0])/2,(a[1]+b[1])/2);cand=[(m0[0]+u[0]*t+sg*-u[1]*r,m0[1]+u[1]*t+sg*u[0]*r) for t in (0,-12,12,-20,20) for sg in (1,-1) for r in (15,20)]
        else:
            V,A,B=Q[key[1]],Q[key[0]],Q[key[2]];u1,u2=un(V,A),un(V,B);bx,by=u1[0]+u2[0],u1[1]+u2[1];d=math.hypot(bx,by) or 1
            cand=[(V[0]+bx/d*r,V[1]+by/d*r) for r in (27,31,36,42)]+[(V[0]+math.cos(t*math.pi/8)*r,V[1]+math.sin(t*math.pi/8)*r) for t in range(16) for r in (25,31)]
        best=None
        for i,(x,y) in enumerate(cand):
            bx=(x-8,y-8,x+8,y+8);cost=i*.35+sum(8 for p,q in L if seghit(*bx,p,q))+sum(30 for z in boxes if ov(z,bx))
            if best is None or cost<best[0]:best=(cost,x,y)
        _,x,y=best;boxes.append((x-8,y-8,x+8,y+8));ext(x-10,y-10,x+10,y+10)
        top.append('<circle cx="%.1f" cy="%.1f" r="8" fill="%s" stroke="#fff" stroke-width="1.2"/><text x="%.1f" y="%.1f" font-size="11.5" font-weight="bold" text-anchor="middle" dominant-baseline="central" fill="#fff">%s</text>'%(x,y,C[c],x,y+.5,num))
    for x,y,s,c in txt:
        x,y=(x-X0)*k,(Y1-y)*k;W=tw(re.sub('<.*?>','',s))/2;top.append(halo(x,y,s,C[c],True,13));ext(x-W,y-9,x+W,y+9)
    x0,y0,x1,y1=bb[0]-4,bb[1]-4,bb[2]+4,bb[3]+4
    return '<svg class="fig" width="%.0f" height="%.0f" viewBox="%.1f %.1f %.1f %.1f">%s</svg>'%(x1-x0,y1-y0,x0,y0,x1-x0,y1-y0,''.join(o+top))
def _x(a,b,c,d):
    f=lambda p,q,r:(q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])
    return f(a,b,c)*f(a,b,d)<0 and f(c,d,a)*f(c,d,b)<0
def pair(sh,n1,n2,tick={},ang={},rt='',len_={},call={},w=118,h=94,c=('y','b'),sym='≡',len2=None,call2=None,par={},badge=((),())):
    co=sh.split();mp=dict(zip(n1,n2));R=[]
    for i,(nn,cc) in enumerate(zip((n1,n2),c)):
        g=(lambda s:s) if i==0 else (lambda s:''.join(mp[x] for x in s))
        P=';'.join(f'{a} {b}' for a,b in zip(nn,co));ring=lambda v:nn[(nn.index(v)-1)%len(nn)]+v+nn[(nn.index(v)+1)%len(nn)]
        R.append(fig(P,[nn],fill={nn:cc},tick={g(s):v for s,v in tick.items()},ang={ring(g(s)):v for s,v in ang.items()},rt=[ring(g(s)) for s in rt],
          len_=(len2 if i and len2 is not None else {g(s):v for s,v in len_.items()}),call=({ring(s):v for s,v in call2.items()} if i and call2 is not None else {ring(g(s)):v for s,v in call.items()}),w=w,h=h,
          badge=[(k,x if k=='s' else ring(x[1] if len(x)==3 else x),n,cc2) for k,x,n,cc2 in badge[i]]))
    return f'<div class="pair">{R[0]}<span class="eq">{sym}</span>{R[1]}</div>'
def corr(n1,n2): return '<div class="corr">対応：'+'　'.join(f'{a}↔{b}' for a,b in zip(n1,n2))+'</div>'
# ---- blocks
CUR={'d':1}
DN={1:'STEP1',2:'STEP2',3:'Brush Up',4:'Study',5:'Check'}
def codes(no):
    out=[]
    m=re.match(r'\((\d)\)〜\((\d)\)$',no)
    if m: return [k*10 for k in range(int(m[1]),int(m[2])+1)]
    for a,b in re.findall(r"\((\d+)\)([①-⑧]*)",no): out+=[int(a)*10+'①②③④⑤⑥⑦⑧'.index(c)+1 for c in b] or [int(a)*10]
    return out or [0]
def mk(no): return f'<a class="mk" href="https://m.k/{CUR["d"]}/{"-".join(map(str,codes(no)))}">'
MODE={'ez':False}
def E(a,b=''): return a if MODE['ez'] else b      # やさしい解説だけに入れるもの（くわしい解説では b）
def step(n,t,b,f=''): 
    if MODE['ez']: return __import__('ez').step(n,t,b,f)
    return f'<div class="st"><div class="sh"><i>ステップ{n}</i>{T(t)}</div><div class="sb"><div class="tx">{T(b)}</div>{f}</div></div>'
def miss(b): return f'<div class="ms"><b>間違えやすい！</b><br>{T(b)}</div>'
def why(b): return f'<div class="wy"><b>最初の一手の理由：</b>{T(b)}</div>'
def formula(t,b,f=''): return f'<div class="fm"><div class="fh">覚えよう（公式）　{T(t)}</div><div class="sb"><div class="tx">{T(b)}</div>{f}</div></div>'
def use(b,t='この問題で使う型'): return f'<div class="us"><b>{t}</b><br>{T(b)}</div>'
def two(*a,g='1fr 1fr'):
    if MODE['ez']: return ''.join(a)
    return f'<div class="two{" hq" if len(a)>1 and all(x.startswith('<div class="q') for x in a) else ""}" style="grid-template-columns:{g}">'+''.join(f'<div>{x}</div>' for x in a)+'</div>'
def three(*a): return two(*a,g=' '.join(['1fr']*len(a)))
def q(no,text,ans,*bl,f='',wide=False):
    if MODE['ez']: return __import__('ez').q(no,text,ans,bl,f,wide)
    body="".join(bl);nm=no or DN[CUR['d']]
    if len(re.findall('<i>ステップ',body))==1: body=body.replace('<i>ステップ1</i>','<i>解き方</i>').replace('<i>ステップ2</i>','<i>解き方</i>')
    else: body=re.sub('<i>(ステップ.)</i>',lambda m:f'<i><em>{nm}</em> {m[1]}</i>',body) if len(nm)<9 else body
    a=T(ans)
    if re.search(r'\(1\).*　+\(2\)',ans) and len(re.sub('<.*?>','',a))>26: a=re.sub(r'　+(\(\d\))',r'<br>\1',a)
    small=f'<small>{DN[CUR["d"]]}</small>' if no else ''
    return (f'<div class="q d{CUR.get("col") or CUR["d"]}" data-d="{CUR["d"]}" data-c="{",".join(map(str,codes(no)))}" data-n="{nm}"><div class="pb{" wide" if wide else ""}"><div class="tx">{mk(no)}<i class="no">{small}{nm}</i></a>{T(text)}</div>{f}</div>'
            f'<div class="an"><i>{no if len(no)<9 else ""}{"の" if no and len(no)<9 else ""}答え</i><span>{a}</span></div>{body}</div>')
def WORKLEAD(): return bool(CUR.get('lead') and CUR['lead'][1])     # 共通の問題文に図がある → 問題の図を2回出さない
def lead(t,f=''):
    CUR['lead']=(t,f)
    if MODE['ez']: return ''
    return f'<div class="pb ld"><div class="tx">{T(t)}</div>{f}</div>'
def big(d,name,title,tip=None,kg=None,col=None):
    """学校ワークの大問の見出し。d＝大問の順番（marks と同じ）、name＝A1・B2・問3 など"""
    CUR['d']=d;CUR['col']=col or {'A':1,'B':2,'C':3}.get(name[0],(d-1)%3+1);CUR['lead']=None;DN[d]=name;CUR['tip']=tip;CUR['kg']=kg
    return f'<div class="bw d{CUR["col"]}" data-d="{d}">{name}　{T(title)}</div>'
def brow(n):
    CUR['d']={'STEP1':1,'STEP2':2,'Brush Up':3,'Study':4,'Check':5}[n];CUR['lead']=None;return f'<div class="bw d{CUR["d"]}" data-d="{CUR["d"]}">{n}</div>'
N='①②③④⑤⑥'
def lcol(w): return 'r' if w.startswith(('仮定','(1)より')) else 'g'
def blank(a,b): return f'<b class="r bk"><small>{a}</small> {b}</b>'
def tmpl(a,b,lines,end,tag=''):
    r='';i=0;box='イ ' in end or '<small>イ' in end
    for l in lines:
        e,_,w=l.partition('|')
        num=''
        if e[0]=='*': e=e[1:]
        else: num=f'…<b class="nb {lcol(w)}">{i+1}</b>';i+=1
        ew=tw(re.sub('<.*?>','',T(e)))*1.08;ww=tw(re.sub('<.*?>','',T(w)))+30
        if not w and not num: r+=f'<tr><td class="e" colspan="3">{T(e)}</td></tr>';continue
        if ew+ww>470: r+=f'<tr><td class="e" colspan="2">{T(e)}</td><td>{num}</td></tr><tr><td colspan="3" class="w">　（{T(w)}）</td></tr>';continue
        r+=f'<tr><td class="e">{T(e)}</td><td class="w">{("（"+T(w)+"）") if w else ""}</td><td>{num}</td></tr>'
    end=re.sub(r'<b class="r">イ (.*?)</b>',lambda m:blank('イ',m[1]),end)
    hd=f'△{a} と △{b} において、' if b else T(a)
    tb=f'<table>{r}</table>'
    if box: tb=f'<div class="abox"><b>ア</b>{tb}</div>'
    return f'<div class="pf"><b class="r">【証明】</b>{hd}{tb}{T(end)}</div>'
def badges(lines,n1,n2):
    """番号つきの行 → 図の①②③（1つ目の三角形用、2つ目の三角形用）"""
    A=[];B=[];i=0
    for l in lines:
        e,_,w=l.partition('|')
        if e[0]=='*': continue
        i+=1;e=re.sub('<.*?>','',e);e=re.sub('[アイウ] ?','',e).replace(' ','');c=lcol(w)
        m=re.match(r'([A-Z]{2})＝([A-Z]{2})',e)
        if m: A.append(('s',m[1],i,c));B.append(('s',m[2],i,c));continue
        m=re.match(r'∠([A-Z]{1,3})＝∠([A-Z]{1,3})',e)
        if m:
            f=lambda x,n:x if len(x)==3 else n[n.index(x)-1]+x+n[(n.index(x)+1)%len(n)]
            A.append(('a',f(m[1],n1),i,c));B.append(('a',f(m[2],n2),i,c))
    return A,B
def proof(no,text,ans,base,mark,pr,wy,lines,end,ms,n1='',n2='',t1='図に印をつける',tail='',s2t='向きをそろえて並べる'):
    if MODE['ez']: return __import__('ez').proof(no,text,ans,base,mark,pr,wy,lines,end,ms,n1,n2,tail)
    b=dict(base); m=dict(base);m.update(mark);b['h']=min(b.get('h') or 999,92);m['h']=min(m.get('h') or 999,134);m['w']=min(m.get('w',170)*1.1,200)
    A,B=badges(lines,n1,n2);seen=set();bs=[]
    com={int(x[2]) for x in A if any('共通' in l for l in [[l for l in lines if l[0]!='*'][x[2]-1]]) and x[0]=='a'}
    for x in A+[y for y in B if not(y[0]=='a' and y[2] in com)]:
        k=(x[0],frozenset((x[1][0],x[1][-1])),x[1][1] if x[0]=='a' else '')
        if k not in seen: seen.add(k);bs.append(x)
    m['badge']=bs
    s1=step(1,t1,'',fig(**m)+f'<div class="nt">{T(wy)}</div>')
    if callable(pr): pr=pr((A,B))
    s2=step(2,s2t,'',pr+corr(n1,n2)+('<div class="nt">図の ① ② ③ ＝ 証明の ① ② ③（<b class="r">赤</b>：問題文からわかる　緑：自分で見つける）</div>'))
    s3=step(3,'証明のテンプレに入れる',tmpl(n1,n2,lines,end))
    return q(no,text,ans,two(s1,s2,g='1fr 1.15fr'),s3,(miss(ms)+tail) if ms else tail,f='' if WORKLEAD() else fig(**b))
PPB=lambda *a,**k:(lambda bd:pair(*a,badge=bd,**{**k,'w':k.get('w',118)*1.18,'h':k.get('h',94)*1.15}))
# ---- tree
SYM={'○':'#C00000','×':'#1769AA','☆':'#C07000','●':'#1769AA'}
def lbl(x,y,s):
    s=str(s)
    if s.startswith('['):
        t=s[1:-1];return f'<rect x="{x-8}" y="{y-8.5}" width="16" height="17" rx="2" fill="#fff" stroke="#222"/><text x="{x}" y="{y+.5}" class="t">{t}</text>'
    if s.startswith('<'): return f'<rect x="{x-12}" y="{y-9}" width="24" height="18" rx="3" fill="#fff" stroke="#C00000" stroke-width="1.3"/><text x="{x}" y="{y+.5}" class="t" fill="#C00000" font-weight="bold" style="font-size:12.5px">{s[1:-1]}</text>'
    c=SYM.get(s[0],'#222')
    return f'<text x="{x}" y="{y}" class="t" fill="{c}" {"font-weight=\"bold\"" if c!="#222" else ""}>{s}</text>'
lw=lambda s:16 if str(s).startswith('[') else tw(str(s))*1.04
def tree(roots,cw=48,lh=21,heads=None,nw=None,gap=6):
    out=[]
    for R in roots:
        o=[];y=[(18 if heads else 0)+lh/2]
        mx=[0]
        def go(nd,d):
            lab,ch,note,hit=nd
            x=14+d*cw
            if not ch:
                yy=y[0];y[0]+=lh
                if note is not None:
                    s=str(note);W=tw(s)*1.12;xx=x+max(20,lw(lab)/2+10)+W/2+8
                    o.append(f'<line x1="{x+max(13,lw(lab)/2+4)}" y1="{yy}" x2="{x+max(22,lw(lab)/2+11)}" y2="{yy}" stroke="#999" stroke-dasharray="2 2"/><text x="{xx}" y="{yy+.5}" class="t" fill="#222">{s}</text>')
                    if hit:o.append(f'<ellipse cx="{xx}" cy="{yy}" rx="{W/2+5}" ry="{lh/2-1.2}" fill="none" stroke="#C00000" stroke-width="1.8"/>')
                    mx[0]=max(mx[0],xx+W/2+7)
                elif hit: o.append(f'<ellipse cx="{x}" cy="{yy}" rx="{max(11,lw(lab)/2+5):.1f}" ry="{lh/2-1}" fill="none" stroke="#C00000" stroke-width="1.8"/>')
                mx[0]=max(mx[0],x+13)
            else:
                ys=[go(c,d+1) for c in ch];yy=(ys[0]+ys[-1])/2
                for z in ys:o.insert(0,f'<line x1="{x+max(11,lw(lab)/2+3)}" y1="{yy}" x2="{x+cw-max([12]+[lw(c[0])/2+3 for c in ch])}" y2="{z}" stroke="#555" stroke-width="1.2"/>')
            o.append(lbl(x,yy,lab));return yy
        go(R,0)
        if heads:
            for i,hh in enumerate(heads):
                o.append(f'<text x="{14+i*cw}" y="8" class="t" font-size="11" fill="#1F4E79" style="font-size:11px">{hh}</text>');mx[0]=max(mx[0],14+i*cw+tw(hh)/2)
        x0=min(-4,14-lw(R[0])/2-3) if not heads else min(0,14-tw(heads[0])/2,14-lw(R[0])/2-3)
        out.append(f'<svg class="tr" width="{mx[0]-x0+2:.0f}" height="{y[0]+2:.0f}" viewBox="{x0:.1f} 0 {mx[0]-x0+2:.0f} {y[0]+2:.0f}">{"".join(o)}</svg>')
    return f'<div class="trs" style="gap:{gap}px 16px">'+''.join(out)+'</div>'
def gen(items,depth,mode='perm',note=None,hit=None,lab=str,roots=None):
    """mode perm/rep/comb  items may repeat (dedup siblings if mode=='dd')"""
    def rec(pre,rest,d):
        ch=[];seen=set()
        for i,it in enumerate(rest):
            if mode=='dd' and it in seen: continue
            seen.add(it)
            r=rest if mode=='rep' else (rest[i+1:] if mode=='comb' else rest[:i]+rest[i+1:])
            p=pre+(it,)
            if d>1:
                c=rec(p,r,d-1)
                if c: ch.append((lab(it),c,None,False))
            else: ch.append((lab(it),[],note(p) if note else None,bool(hit and hit(p))))
        return ch
    return rec((),tuple(items),depth)
def cnt(roots):
    def leaves(n): return [n] if not n[1] else [l for c in n[1] for l in leaves(c)]
    L=[l for r in roots for l in leaves(r)];return sum(1 for l in L if l[3]),len(L)
card=lambda x:f'[{x}]'
num=lambda p:''.join(map(str,p))
# ---- dice
def dice(val,hit,cap='',s=24,names=('A','B'),show=2,ex=None):
    o=[];c=0;pr_=',' in str(val(1,1))
    if pr_: s=30
    for a in range(0,7):
        for b in range(0,7):
            x,y=b*s+1,a*s+1
            hd=a==0 or b==0
            o.append(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{"#E3EAF5" if hd else "#fff"}" stroke="#444"/>')
            if a==0 and b==0: o.append(f'<line x1="{x}" y1="{y}" x2="{x+s}" y2="{y+s}" stroke="#444"/><text x="{x+s*.72}" y="{y+s*.3}" class="t" style="font-size:9px">{names[1]}</text><text x="{x+s*.28}" y="{y+s*.75}" class="t" style="font-size:9px">{names[0]}</text>')
            elif hd: o.append(f'<text x="{x+s/2}" y="{y+s/2+.5}" class="t" font-weight="bold" style="font-size:12px">{a or b}</text>')
            elif show==0: pass
            else:
                h=hit(a,b);c+=h
                if show==1:
                    h=0
                    if ex==(a,b): o.append(f'<rect x="{x+1}" y="{y+1}" width="{s-2}" height="{s-2}" fill="#FFE766"/>')
                o.append(f'<text x="{x+s/2}" y="{y+s/2+.5}" class="t" style="font-size:{12.5 if len(str(val(a,b)))<3 else 11}px" fill="{"#000" if h or show==1 else "#999"}" {"font-weight='bold'" if h else ""}>{str(val(a,b)).replace('-','−')}</text>')
                if h:o.append(f'<rect x="{x+1.6}" y="{y+1.6}" width="{s-3.2}" height="{s-3.2}" rx="{s/2-2}" fill="none" stroke="#C00000" stroke-width="2"/>')
    return f'<div class="dc"><svg width="{7*s+2}" height="{7*s+2}">{"".join(o)}</svg><div>{T(cap)}</div></div>',c
# ---- data
def fmt(v): return str(int(v)) if v==int(v) else f'{v:g}'
def quart(data):
    D=sorted(data);n=len(D);m=n//2;lo=D[:m];hi=D[-m:]
    med=lambda a:a[len(a)//2] if len(a)%2 else (a[len(a)//2-1]+a[len(a)//2])/2
    return dict(D=D,n=n,m=m,min=D[0],q1=med(lo),q2=med(D),q3=med(hi),max=D[-1])
def qfig(data,s=33,show=('q1','q2','q3'),box=None):
    R=quart(data);D,n,m=R['D'],R['n'],R['m'];o=[];W=n*s;y=62
    med_i=lambda a,b:[(a+b)//2] if (b-a)%2==0 else [(a+b)//2,(a+b)//2+1]
    g={'q1':med_i(0,m-1),'q3':med_i(n-m,n-1),'q2':med_i(0,n-1)}
    col={'q1':C['g'],'q2':C['r'],'q3':C['b']};nm={'q1':'第1四分位数','q2':'中央値（第2四分位数）','q3':'第3四分位数'}
    cx=lambda i:i*s+s/2
    for i,v in enumerate(D):
        f='#fff';part='#DDF0DD' if i<m else ('#D3E7F8' if i>=n-m else '#FBE0E0')
        o.append(f'<rect x="{i*s}" y="{y}" width="{s}" height="26" fill="{part}" stroke="#444"/><text x="{cx(i)}" y="{y+13.5}" class="t" font-weight="bold">{v}</text><text x="{cx(i)}" y="{y+35}" class="t" fill="#777" style="font-size:10px">{i+1}</text>')
    for k in show:
        ii=g[k];c=col[k]
        for i in ii:
            o.append(f'<circle cx="{cx(i)}" cy="{y+13}" r="13.5" fill="none" stroke="{c}" stroke-width="2.2"/>')
    if 'q2' in show:
        x=sum(map(cx,g['q2']))/len(g['q2']);o.append(f'<line x1="{x}" y1="{y-4}" x2="{x}" y2="38" stroke="{C["r"]}" stroke-width="1.6"/><text x="{x}" y="10" class="t" font-weight="bold" fill="{C["r"]}" style="font-size:12.5px">{nm["q2"]}</text><text x="{x}" y="27" class="t" font-weight="bold" fill="{C["r"]}" style="font-size:14px">{fmt(R["q2"])}</text>')
    yy=y+48
    for a,b,k,t in ((0,m-1,'q1',f'前半 {m}個'),(n-m,n-1,'q3',f'後半 {m}個')):
        c=col[k];x0,x1=a*s+2,(b+1)*s-2;x=sum(map(cx,g[k]))/len(g[k])
        o.append(f'<path d="M{x0},{yy-4} V{yy+4} H{x1} V{yy-4}" fill="none" stroke="{c}" stroke-width="1.6"/><rect x="{(x0+x1)/2-36}" y="{yy-4}" width="72" height="16" fill="#fff"/><text x="{(x0+x1)/2}" y="{yy+4.5}" class="t" fill="{c}" font-weight="bold" style="font-size:12.5px">{t}</text>')
        if k in show:
            o.append(f'<line x1="{x}" y1="{yy+14}" x2="{x}" y2="{yy+24}" stroke="{c}" stroke-width="1.6"/><text x="{x}" y="{yy+33}" class="t" font-weight="bold" fill="{c}" style="font-size:12.5px">{nm[k]}</text><text x="{x}" y="{yy+50}" class="t" font-weight="bold" fill="{c}" style="font-size:14px">{fmt(R[k])}</text>')
    H=yy+(62 if 'q1' in show else 16)
    return f'<svg class="qf" width="{W+20}" height="{H}" viewBox="-10 0 {W+20} {H}">{"".join(o)}</svg>'
def bplot(rows,lo,hi,stp,w=420,vals=False,unit='',rh=34,good=None,iqr=None):
    X=lambda v:34+(v-lo)/(hi-lo)*(w-60);o=[];H=len(rows)*rh+(16 if vals else 4)
    for v in range(lo,hi+1,stp):
        o.append(f'<line x1="{X(v)}" y1="0" x2="{X(v)}" y2="{H}" stroke="#ccc"/><text x="{X(v)}" y="{H+9}" class="t" style="font-size:11px">{v}</text>')
    if unit:o.append(f'<text x="{w-9}" y="{H+9}" class="t" style="font-size:10px">{unit}</text>')
    for i,(n,f) in enumerate(rows):
        y=i*rh+rh/2+(14 if vals else 2);a,b,c_,d,e=f;bh=8;g=good==n
        o.append(f'<text x="10" y="{y}" class="t" font-weight="bold" fill="{"#C00000" if g else "#222"}">{n}</text><line x1="{X(a)}" y1="{y}" x2="{X(b)}" y2="{y}" stroke="#222" stroke-width="1.6"/><line x1="{X(d)}" y1="{y}" x2="{X(e)}" y2="{y}" stroke="#222" stroke-width="1.6"/>')
        for v in (a,e):o.append(f'<line x1="{X(v)}" y1="{y-6}" x2="{X(v)}" y2="{y+6}" stroke="#222" stroke-width="1.8"/>')
        o.append(f'<rect x="{X(b)}" y="{y-bh}" width="{X(d)-X(b)}" height="{2*bh}" fill="{"#FFE9A0" if (g or vals) else "#fff"}" stroke="#222" stroke-width="1.6"/><line x1="{X(c_)}" y1="{y-bh}" x2="{X(c_)}" y2="{y+bh}" stroke="#C00000" stroke-width="2.2"/>')
        if g:o.append(f'<circle cx="10" cy="{y}" r="10" fill="none" stroke="#C00000" stroke-width="2"/>')
        if vals:
            for j,(v,cc) in enumerate(zip(f,('#222',C['g'],C['r'],C['b'],'#222'))):
                dx=0
                if j in (1,3) and abs(X(v)-X(f[2]))<38: dx=(-1 if j==1 else 1)*(38-abs(X(v)-X(f[2])))
                o.append(f'<text x="{X(v)+dx}" y="{y-16}" class="t" font-weight="bold" fill="{cc}" style="font-size:12px">{fmt(v)}</text>')
    return f'<svg class="bp" width="{w}" height="{H+18}">{"".join(o)}</svg>'
CSS='''
@page{size:A4;margin:0}@page land{size:A4 landscape;margin:0}.page.land{width:1122px;height:794px;page:land}.page.land .in{zoom:1!important;width:1062px!important}
*{box-sizing:border-box}body{font-family:"BIZ UDPGothic";font-size:14.6px;line-height:1.46;color:#222;margin:0;-webkit-print-color-adjust:exact}
i{font-style:normal}.r{color:#C00000}.g{color:#2E7D32}
h1{font-size:20px;margin:0 0 7px;display:flex;align-items:center;gap:10px;color:#1F4E79;border-bottom:2.5px solid #1F4E79;padding-bottom:4px}
h1 b{background:#1F4E79;color:#fff;padding:2px 10px;font-size:15.5px}h1 small{margin-left:auto;font-size:13px;font-weight:normal}
.bw{font-weight:bold;color:#1F4E79;border-left:6px solid #1F4E79;padding-left:7px;margin:7px 0 5px;break-after:avoid;font-size:15.5px}
.q{margin:0 0 9px;break-inside:avoid}
.pb{background:#F3F3F3;border:1px solid #ccc;border-radius:4px;padding:5px 9px;display:flex;align-items:center;gap:8px;font-size:13px;line-height:1.5;margin-bottom:5px;break-inside:avoid}
.pb.ld{break-after:avoid}
.pb .tx{flex:1;min-width:0}.pb i{background:#555;color:#fff;border-radius:3px;padding:1px 7px;margin-right:7px;font-weight:bold;font-size:12.5px;white-space:nowrap}
.an{display:flex;align-items:center;gap:9px;color:#C00000;font-weight:bold;font-size:16px;margin:0 0 5px;line-height:1.4}.an i{background:#C00000;color:#fff;padding:1px 9px;font-size:13.5px;white-space:nowrap}
.st,.fm,.us,.ms,.wy{break-inside:avoid;margin-bottom:5px;border-radius:5px}
.st{border:1.3px solid #1F4E79}.sh{background:#E3EAF5;color:#1F4E79;font-weight:bold;padding:2px 7px;font-size:14px}.sh i{background:#1F4E79;color:#fff;border-radius:3px;padding:1px 7px;margin-right:7px;font-size:12.5px}
.sb{padding:3px 9px;display:flex;align-items:center;gap:2px 10px;flex-wrap:wrap;justify-content:center}.sb>.tx{flex:1 1 130px;min-width:0}.sb>.tx:empty{display:none}
.fm{border:1.6px solid #7B2D8E}.fh{background:#F2E4F6;color:#7B2D8E;font-weight:bold;padding:2px 9px}
.us{border:1.6px solid #1F4E79;padding:4px 10px}.ms{border:1.4px solid #C07000;padding:4px 10px;font-size:13.6px}.wy{background:#FFF8EC;border-left:5px solid #C07000;padding:4px 10px}
.two{display:grid;gap:0 8px;align-items:stretch;break-inside:avoid}.two>div{min-width:0}.two>div>.st:only-child{height:calc(100% - 5px)}
.hq{grid-template-rows:repeat(5,auto)}.hq>div{display:grid;grid-row:span 5;grid-template-rows:subgrid}.hq .q{display:grid;grid-row:span 5;grid-template-rows:subgrid}.two .st .sb>.tx{flex:1 1 max-content}.hq .st{height:auto!important}
.nt{font-size:13px;color:#2E7D32;flex:1 1 100%;text-align:center;line-height:1.45}
.pair{display:flex;align-items:center;justify-content:center;gap:2px}.eq{font-size:22px;font-weight:bold;color:#C00000}.corr{font-size:13.5px;font-weight:bold;color:#1F4E79;flex:1 1 100%;text-align:center}
.pf{line-height:1.5}.pf table{border-collapse:collapse;margin-left:14px}.pf td{padding:0 6px 0 0;vertical-align:middle}.pf .w{color:#1769AA}.pf .e,.pf td:last-child{white-space:nowrap}.pf .w{min-width:88px;font-size:13.6px;text-indent:-.5em;padding-left:.2em!important}
.fr{display:inline-flex;flex-direction:column;vertical-align:middle;text-align:center;line-height:1.2;margin:1px 3px}.fr>span:first-child{border-bottom:1.4px solid currentColor;padding:0 3px}.fr>span{padding:0 3px;white-space:nowrap}
.yk s{text-decoration:none;background:linear-gradient(to top right,transparent 47.5%,#C00000 47.5%,#C00000 52.5%,transparent 52.5%)}.yk sup,.yk sub{font-size:.72em;color:#C00000;font-weight:bold;margin-left:2px}
.cd{display:inline-block;border:1.2px solid currentColor;border-radius:2px;line-height:1.15;padding:0 4px;margin:0 1px}
svg{flex:none;overflow:visible;font-family:"BIZ UDPGothic"}svg .t{font-size:14px;text-anchor:middle;dominant-baseline:central}
.trs{display:flex;flex-wrap:wrap;align-items:center;justify-content:center}
.dc{display:inline-flex;flex-direction:column;align-items:center;font-size:13.5px;text-align:center;gap:2px}
table.tb{border-collapse:collapse;margin:2px auto}table.tb td,table.tb th{border:1px solid #444;padding:1px 9px;text-align:center}table.tb th{background:#E3EAF5}

.page{position:relative;width:794px;height:1122px;padding:26px 30px 0;overflow:hidden;break-after:page}
.in{zoom:1.13;width:649px;height:auto}.in>*:last-child{margin-bottom:0}
.loc{display:flex;align-items:stretch;gap:0;border:2px solid #1F4E79;border-radius:8px;overflow:hidden;margin-bottom:8px;font-size:15px;height:44px}
.loc .t{background:#1F4E79;color:#fff;font-weight:bold;padding:0 11px;display:flex;align-items:center;white-space:nowrap;font-size:16px}
.loc .g{display:flex;align-items:center;gap:3px;padding:0 7px;border-left:1.5px solid #cfd6e2;white-space:nowrap;color:#9aa3b2;font-size:12.5px}
.loc .g b{font-size:13.5px;margin-right:2px}.loc .g span{border:1.2px solid #d5dae3;border-radius:5px;padding:0 3px;min-width:21px;text-align:center}
.loc.tight .g{padding:0 3px;gap:1px;font-size:11px}.loc.tight .g b{font-size:12px;margin-right:1px}.loc.tight .g span{min-width:14px;padding:0}.loc.tight .t{padding:0 7px}.loc.tight .p{padding:0 5px;font-size:12px}
.loc .g span.done{background:#eef1f5;color:#8b94a3}
.loc .g.on{color:#222;background:#fff}.loc .g.on.d1 b{color:#1769AA}.loc .g.on.d2 b{color:#2E7D32}.loc .g.on.d3 b{color:#B35C00}.loc .g.on.d4 b{color:#7B2D8E}.loc .g.on.d5 b{color:#00798C}.loc .d4 span.now{background:#7B2D8E;border-color:#7B2D8E;color:#fff}.loc .d5 span.now{background:#00798C;border-color:#00798C;color:#fff}
.loc .d1 span.now{background:#1769AA;border-color:#1769AA;color:#fff;font-weight:bold}.loc .d2 span.now{background:#2E7D32;border-color:#2E7D32;color:#fff;font-weight:bold}.loc .d3 span.now{background:#B35C00;border-color:#B35C00;color:#fff;font-weight:bold}
.loc .p{margin-left:auto;display:flex;align-items:center;padding:0 9px;color:#1F4E79;font-weight:bold;font-size:13px;white-space:nowrap}
.ft{position:absolute;left:30px;right:30px;bottom:13px;display:flex;justify-content:space-between;align-items:center;font-size:10.5px;color:#555}
.ft .nx{font-size:14px;font-weight:bold;color:#1F4E79}.ft .pn{font-size:13px}
.q{border:2px solid var(--k);border-left-width:9px;border-radius:8px;padding:7px 8px 4px;margin:0 0 9px;break-inside:auto}
.d1{--k:#1769AA;--kb:#EAF3FB}.d2{--k:#2E7D32;--kb:#EBF5EB}.d3{--k:#B35C00;--kb:#FDF2E4}.d4{--k:#7B2D8E;--kb:#F7EEFA}.d5{--k:#00798C;--kb:#E6F4F6}
.bw{background:var(--k);color:#fff;border:0;border-radius:6px;padding:2px 12px;font-size:16px;margin:2px 0 6px}
.pb .no{background:var(--k);color:#fff;font-size:21px;line-height:1.25;border-radius:6px;padding:1px 9px;margin-right:8px;display:inline-flex;align-items:center;gap:6px;vertical-align:middle}
.q>.pb .mk .no{margin-right:134px}.pair{max-width:100%;min-width:0}.pair svg[viewBox]{flex:0 1 auto;min-width:0}.no small{font-size:11.5px;font-weight:bold}.mk{text-decoration:none;color:inherit}
.q .pb{background:var(--kb);border-color:transparent;font-size:13.6px}.pb.wide{flex-direction:column;align-items:stretch}.pb.wide svg{align-self:center}.pb.ld{font-size:13.6px}
.sh i em{font-style:normal;background:#fff;color:#1F4E79;border-radius:3px;padding:0 4px;margin-right:3px}
.again{border-style:dashed!important;background:#fff!important;border-color:#777!important}.again .tx:before{content:"問題（もう一度）";background:#777;color:#fff;border-radius:3px;padding:1px 7px;margin-right:7px;font-weight:bold;font-size:12px}
.end{font-size:12px;color:var(--k);font-weight:bold;text-align:right;line-height:1.2;margin:0 2px 1px}
.two>div{min-width:0}.in svg[viewBox]{max-width:100%;height:auto}.hq .pb,.hq .sb{flex-wrap:wrap;justify-content:center}.hq .pb .tx{flex:1 1 100%}.hq .pb{align-content:space-between}.hq .pb.wide{flex-wrap:nowrap}.hq .pb.wide .tx{flex:0 0 auto}.two>.tx,.two .tx{max-width:100%}.hq{margin-bottom:9px}.hq .q{margin:0}
.nb{display:inline-block;min-width:19px;height:19px;line-height:19px;border-radius:50%;text-align:center;color:#fff!important;font-size:13px}.nb.r{background:#C00000}.nb.g{background:#2E7D32}
.abox{position:relative;border:1.6px solid #C00000;border-radius:6px;margin:3px 0 3px 4px;padding:2px 4px 2px 22px}.abox>b{position:absolute;left:5px;top:4px;color:#C00000}
.bk{border:1.4px solid #C00000;border-radius:3px;padding:0 6px}
.hl3 td:nth-child(3),.hl3 th:nth-child(3){background:#FFF6B3}
.two>div>.ms:only-child{height:calc(100% - 5px)}
.q.d4>.pb .mk .no,.q.d5>.pb .mk .no{margin-right:9px!important}
.ana{border:2px solid #C00000;border-radius:8px;background:#fff;padding:4px 9px 5px;margin:2px 0 7px;font-size:14px;line-height:1.5;break-inside:avoid}.ana>b{background:#C00000;color:#fff;border-radius:4px;padding:1px 9px;font-size:13px;margin-right:6px;white-space:nowrap}
.ana>span{display:inline-block;border:1.2px solid #bbb;border-radius:5px;padding:0 7px;margin:2px 5px 2px 0;color:#C00000;font-weight:bold;background:#FFFDF5}.ana>span i{color:#222;margin-right:5px}
'''
SECS=[]
def sec(no,title,page,*b):
    b=''.join(b)
    if MODE['ez']: b=__import__('ez').sec(no,b)
    SECS.append((no,title,page,b))
