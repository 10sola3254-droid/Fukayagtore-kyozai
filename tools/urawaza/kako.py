import re,math,sys,json
src=open('build.py',encoding='utf8').read()
head_src=src[:src.index('def prob(')]
head_src=head_src.replace("    if curve:\n        pts=[]","    for curve in (curve if isinstance(curve,(list,tuple)) else [curve] if curve else []):\n        pts=[]")
exec(head_src)
css=re.search(r"css='''(.*?)'''",src,re.S)[1]
TECH=it(pages[0])
def it0(t): return ''.join(q if q.startswith('<') else re.sub(r'(?<![A-Za-z&])([xypabcdt])(?![A-Za-z;])',r'<i>\1</i>',q).replace('√','<span class=rt>√</span>') for q in re.split(r'(<[^>]*>)',t))
a_=src.index('def halfsvg');exec(src[a_:src.index('def yasa(')])
def wd(h): return len(re.sub('<[^>]+>','',h))-1.2*h.count('class="fr"')-.5*h.count('<sup>')
def f(v):
    if isinstance(v,F): return ('−' if v<0 else '')+fr(abs(v.numerator),v.denominator) if v.denominator>1 else n(v.numerator)
    return n(v)
def pv(v): return '('+f(v)+')' if (isinstance(v,(int,F)) and v<0) or str(v)[0] in '-−' else f(v)
def fo(x,y,w,h,html,size,color='#111',al='center',b=0):
    j={'center':'center','right':'flex-end','left':'flex-start'}[al]
    return f'<foreignObject x="{x}" y="{y}" width="{w}" height="{h}"><div xmlns="http://www.w3.org/1999/xhtml" style="height:{h}px;display:flex;align-items:center;justify-content:{j};white-space:nowrap;line-height:1;font-size:{size}px;color:{color};{"font-weight:700" if b else ""}"><span>{it0(html)}</span></div></foreignObject>'
def cr(k,mode,w):
    P=k['P'];Q=P+[P[0]];m=len(Q);H=52;y0=28;yb=y0+H*(m-1)+22;h=yb+(32 if mode!='b' else -4)
    vx,vw={'r':(62,300),'l':(-92,298),'b':(28,214)}[mode]
    C,BG=(NV,'#DCE9F6') if mode=='r' else (OR,'#FBE6CC')
    s=[f'<svg viewBox="{vx} 0 {vw} {h}" style="width:{w*vw/300:.0f}px"><defs><marker id="z{mode}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L8 4L0 8z" fill="{C}"/></marker></defs><rect x="68" y="{y0+H*(m-1)-19}" width="136" height="32" rx="6" fill="#FFF6B3"/>']
    for i,q in enumerate(Q):
        y=y0+H*i
        for cx,u in {'r':[(105,i<m-1),(167,i>0)],'l':[(167,i<m-1),(105,i>0)],'b':[]}[mode]:
            if u: s.append(f'<rect x="{cx-21}" y="{y-17}" width="42" height="28" rx="9" fill="{BG}" stroke="{C}" stroke-width="1.5"/>')
        for x,v in((105,q[0]),(167,q[1])):
            z=f(v); s.append(fo(x-30,y-20,60,34,z,16 if 'class="fr"' in z else 21))
        s.append(f'<g font-size="21" text-anchor="middle"><text x="76" y="{y+4}">(</text><text x="136" y="{y+4}">,</text><text x="197" y="{y+4}">)</text></g>')
        if mode=='b': s.append(f'<text x="48" y="{y+4}" font-size="20" font-weight="700" fill="{RD}" text-anchor="middle">{k["N"][i%len(P)]}</text>')
    if mode!='b':
        ex,tot=k[mode]
        for i in range(m-1):
            a,b=y0+H*i+13,y0+H*(i+1)-20;x1,x2=(116,154) if mode=='r' else (154,116)
            s.append(f'<path d="M{x1} {a}L{x2} {b}" stroke="{C}" stroke-width="2.6" marker-end="url(#z{mode})"/>')
            L=wd(ex[i]);sz=min(19,195/L)
            s.append(fo(212 if mode=='r' else -92,y0+H*i+7,150,38,ex[i],round(sz,1),C,'left' if mode=='r' else 'right',1))
        s.append(f'<path d="M{212 if mode=="r" else -80} {yb-6}h138" stroke="{C}" stroke-width="2"/>')
        s.append(fo(212 if mode=='r' else -92,yb-3,150,34,'合計 '+tot,round(min(19,180/(wd(tot)+3)),1),C,'left' if mode=='r' else 'right',1))
    return ''.join(s)+'</svg>'
def auto(k):
    P=k['P'];Q=P+[P[0]];m=len(P)
    if 'r' in k: return
    R=[Q[i][0]*Q[i+1][1] for i in range(m)];L=[Q[i][1]*Q[i+1][0] for i in range(m)]
    k['r']=([f'{pv(Q[i][0])}×{pv(Q[i+1][1])}={f(R[i])}' for i in range(m)],f(sum(R)))
    k['l']=([f'{pv(Q[i][1])}×{pv(Q[i+1][0])}={f(L[i])}' for i in range(m)],f(sum(L)))
    a,b=max(sum(R),sum(L)),min(sum(R),sum(L));d=a-b;ca,cb=(NV,OR) if sum(R)>=sum(L) else (OR,NV)
    k['S']=F(d)/2
    o=['(大きい) − (小さい)',f'<b style="color:{ca}">{f(a)}</b> − <b style="color:{cb}">{pv(b)}</b>'+(f' = {f(a)} + {f(-b)}' if b<0 else '')+f' = {f(d)}']
    if d==int(d) and int(d)%2==0: o.append(half(int(d)))
    elif isinstance(d,F) and d.denominator>1: o.append(f'{fr(1,"<s>2</s><sup class=r>1</sup>")} × {fr(f"<s>{d.numerator}</s><sup class=r>{d.numerator//2}</sup>",d.denominator)} = <b class=ans>{f(d/2)}</b>')
    else: o.append(f'{fr(1,2)} × {f(d)} = <b class=ans>{f(F(d)/2)}</b>')
    k['c']=o
    if d==int(d) and int(d)%2==0: k['fig']='<div class=hf>'+halfsvg(dict(P=[tuple(map(int,z)) for z in P]))+'</div>'
def box(c,t,b): return f'<div><h4 style="background:{c}">{t}</h4>{b}</div>'
def panels(k,w,row=False):
    m='4つ' if len(k['P'])==4 else '3つ'
    names=' → '.join(list(k['N'])+[k['N'][0]])
    return f'<div class="{"rw" if row else "big4"}">'+('' if row else box(GR,'1　座標を縦に書く',cr(k,'b',w)+f'<p>{names}<br><mark>最後に {k["N"][0]} をもう一度</mark></p>'))+box(NV,('1　' if row else '2　')+'↘ にかけて、たす',cr(k,'r',w)+f'<p>左上の数 × 右下の数を{m}</p>')+box(OR,('2　' if row else '3　')+'↙ にかけて、たす',cr(k,'l',w)+f'<p>右上の数 × 左下の数を{m}</p>')+box(RD,('3　' if row else '4　')+k.get('h4','ひいて、半分にする'),'<div class="last">'+'<br>'.join(k['c'])+'</div>'+('' if row else k.get('fig','')))+'</div>'
import crops
MEMO={('2023年度 第2回','大問Ⅴ(iii)'):'(ii) の答え：△OAB = 12','2x':0,('2024年度 第1回','大問Ⅴ(ii)'):'※ 右はしが切れている所：「このとき、次の問いに答えなさい。」',('2026年度 第2回','大問3(3)'):'(2) の答え：△OAB = 6'}
def page(sch,k,w):
    parts=k.get('parts') or [k]
    for q in parts: auto(q)
    g=graph(k['gp'],k['gn'],k['off'],k['xr'],k['yr'],300,225,k.get('curve'),k.get('lines',()),False,False,k.get('order',True),'O' not in k['gn'] or not k.get('order',True),k.get('cl'),330)
    for q in k.get('extra',[]): g=g.replace('</svg>',graph_poly(q,k)+'</svg>')
    quad='<br><b class=gr>四角形は、まわりを1周する順に書く。</b>' if len(parts[0]['P'])==4 else ''
    body=''
    if len(parts)==1: body=panels(parts[0],w)
    else:
        for i,q in enumerate(parts): body+=f'<div class="pt"><b>{q["ttl"]}</b>　縦に書く順番：{" → ".join(list(q["N"])+[q["N"][0]])}</div>'+panels(q,w*.86,True)
    af=f'<div class="box gb">{k["after"]}</div>' if 'after' in k else ''
    key=(k['yr2'],k['no']);m=MEMO.get(key)
    A=f'''<div class="qh"><span>{k['yr2']}</span><b>{k["no"]}</b></div><div class="pw"><span class="pl">問題</span>{crops.tag(key)}{f'<div class="me">{m}</div>' if m else ''}</div>
<div class="kr"><div>{g}</div><div><b class="gr">まず、座標を出そう</b>{quad}<div class="pre2">{"<br>".join(k["pre"])}</div></div></div>'''
    B=f'''{body}{af}
<div class="fin"><span class="chip">答え</span> <b class="ans big">{k["a"]}</b><span class="sum">ふつうの求め方：{k["nor"]}</span></div>'''
    return it(A),it(B),it(f'<div class="qh"><span>{k["yr2"]}</span><b>{k["no"]}</b><em>（つづき）</em></div>')
def graph_poly(pts,k):
    (x0,x1),(y0,y1)=k['xr'],k['yr'];W,H=300,225
    X=lambda x:20+(x-x0)/(x1-x0)*(W-40); Y=lambda y:H-14-(y-y0)/(y1-y0)*(H-32)
    return f'<polygon points="{" ".join(f"{X(a):.1f},{Y(b):.1f}" for a,b in pts)}" fill="#1F4E7918" stroke="{NV}" stroke-width="2.2"/>'
yx=lambda s:re.sub(r'([xy])',r'<tspan class="it">\1</tspan>',s)
t2='t'+sq; T34=fr(3,4)+t2
h2=fr(1,2);q4=fr(1,4);h3=fr(1,3)
c43=F(4,3)
exec(open('kdata.py',encoding='utf8').read())
css2=css+'''.rt{margin-right:-.22em}.fin{gap:8px}.fin .chip,.fin .ans{white-space:nowrap;flex:none}.fin .sum{flex:0 1 auto}.qh{display:flex;gap:10px;align-items:center;margin:4px 0}.qh span{background:#1F4E79;color:#fff;border-radius:4px;padding:0 9px;font-weight:700;font-size:10.5pt}.qh em{font-style:normal;color:#555}.pw{border:1px solid #BBB;border-radius:6px;padding:6px 8px 5px;margin:3px 0 6px}.pl{display:block;width:max-content;background:#555;color:#fff;border-radius:3px;padding:0 8px;font-size:9.5pt;font-weight:700;margin-bottom:4px}.pq{display:block;max-width:100%}.me{color:#2E7D32;font-weight:700;font-size:10pt;margin-top:4px}.kr{display:flex;gap:14px;align-items:center;margin:2px 0 6px}.kr>div:last-child{flex:1}.pre2{background:#F1F8F1;border-radius:6px;padding:5px 10px;line-height:1.6;margin-top:3px}.gb{border-color:#2E7D32;line-height:1.7;margin-top:6px}.big4 .last,.rw .last{line-height:1.95;padding:4px 4px 6px}.rw .last{font-size:11.5pt;line-height:2}.hf svg{width:190px!important;margin:4px auto}.rw{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:5px}.rw>div{border:1.5px solid #9DB4CB;border-radius:7px;overflow:hidden;text-align:center}.rw h4{margin:0;color:#fff;font-size:11pt;padding:2px}.rw svg{margin:4px auto 0}.rw p{font-size:10pt;margin:2px}.pt{margin:5px 0 3px;color:#1F4E79}.src{position:absolute;bottom:5mm;right:11mm;font-size:8pt;color:#666}.fin .sum{font-size:10.5pt;font-weight:400}.big4 p{font-size:10.5pt}'''
from playwright.sync_api import sync_playwright
def ok(k):
    P=k.get('num')
    ps=k.get('parts') or [k]
    for q in ps:
        if 'S' in q:
            A=q['P'];S=sum(heron(A[0],A[j],A[j+1]) for j in range(1,len(A)-1)); assert abs(S-float(q['S']))<1e-6,(k['no'],S,q['S'])
def heron(a,b,c):
    d=lambda p,q:math.dist([float(v) for v in p],[float(v) for v in q]);x,y,z=d(a,b),d(b,c),d(c,a);t=(x+y+z)/2;return math.sqrt(max(0,t*(t-x)*(t-y)*(t-z)))
def htm(sch,secs): return '<!doctype html><html lang=ja><meta charset=utf-8><title>'+sch+' 過去問を裏技で解く（座標の三角形の面積）</title>'+''.join(f'<link rel=stylesheet href="node_modules/@fontsource/biz-udpgothic/{w}.css">' for w in(400,700))+f'<style>{css2}</style>'+secs
with sync_playwright() as p:
    b=p.chromium.launch();g_=b.new_page()
    def load(h): open('kako.html','w').write(h);g_.goto('file:///home/claude/w/kako.html');g_.evaluate('document.fonts.ready')
    for sch,fn,Q in BOOKS:
        def meas(bl):
            load(htm(sch,'<section class=pg style="height:auto;overflow:visible">'+''.join(f'<div class=bk style="flex:none;display:flow-root">{x}</div>' for x in bl)+'</section>'))
            return g_.evaluate("()=>[...document.querySelectorAll('.bk')].map(e=>[e.getBoundingClientRect().height,[...e.querySelectorAll('.big4>div,.rw>div,.kr>div,.fin,.pw')].filter(x=>x.scrollWidth>x.clientWidth+2).length])")
        hd=it(head(sch.replace(' 2021〜2023','')+' 過去問を裏技で解く','座標の三角形の面積'));LIM=985
        pages=[TECH];ov=0;SP=[]
        for i,k in enumerate(Q):
            n0=len(pages)
            for W in (250,232,214):
                q=dict(k);A,B,C=page(sch,q,W);(ha,o1),(hb,o2)=meas([A,B])
                if ha+hb<=LIM: break
            z=1
            while ha+hb>LIM and z>.84:   # 1問1ページに入るように、少しだけ縮小する
                z=round(z-.02,2);(ha,o1),(hb,o2)=meas([f'<div style="zoom:{z}">{x}</div>' for x in(A,B)])
            W=z
            if ha+hb<=LIM: pages.append(hd+f'<div style="zoom:{z}">{A}{B}</div>')
            else:
                A,B,C=page(sch,dict(k),250);(ha,o1),(hb,o2)=meas([A,B]);pages+=[hd+A,hd+C+B]
            ov+=o1+o2;ok(k if 'S' in k else q);print(' ',k['yr2'],k['no'],round(ha),round(hb),W)
            SP.append((k['yr2'],k['no'],[x.replace(hd,it(head('この問題の裏技　座標の三角形の面積',k['yr2']+' '+k['no'])),1) for x in pages[n0:]]))
        load(htm(sch,''.join(f'<section class=pg>{x}<div class=no>{i+1}</div>'+('<div class=src>問題：入試問題より</div>' if i else '')+'</section>' for i,x in enumerate(pages))))
        g_.pdf(path=fn+'.pdf',prefer_css_page_size=True,print_background=True);print(sch,len(Q),'問',len(pages),'ページ はみ出し',ov)
        for y_,n_,ps in SP:   # 解説にはさむ「裏技のページ」
            load(htm(sch,''.join(f'<section class=pg>{x}<div class=src>問題：入試問題より</div></section>' for x in ps)));g_.pdf(path=f'ins/{fn}|{y_}|{n_}|tasuki.pdf',prefer_css_page_size=True,print_background=True)
    b.close()
