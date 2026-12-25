import re,math,sys
k_=open('kako.py',encoding='utf8').read()
exec(k_[:k_.index("exec(open('kdata.py'")].replace('[xypabcdt]','ax|bx|[xypqabcdt]'))
css_=re.search(r"css2=css\+'''(.*?)'''",k_,re.S)[1]
BL,GN,PU='#1F4E79','#2E7D32','#6A1B9A'
def ch(v,c=BL,sm=0): return f'<span class="ch{" sm" if sm else ""}" style="border-color:{c};color:{c}">{v}</span>'
AR_='<span class="ar">→</span>'
def ln(*x): return '<div class="ln">'+''.join(x)+'</div>'
def geo(w,h,P,items,pad=30,css=None):
    xs=[p[0] for p in P.values()];ys=[p[1] for p in P.values()]
    k=min((w-2*pad)/(max(xs)-min(xs)),(h-2*pad)/(max(ys)-min(ys)))
    ox=(w-k*(max(xs)-min(xs)))/2;oy=(h-k*(max(ys)-min(ys)))/2
    T=lambda p:(ox+(p[0]-min(xs))*k,h-oy-(p[1]-min(ys))*k)
    g=lambda a:T(P[a]) if isinstance(a,str) else T(a)
    s=[f'<svg viewBox="0 0 {w} {h}" style="width:{css or w}px;overflow:visible">']
    for i in items:
        t=i[0]
        if t=='poly':
            s.append(f'<polygon points="{" ".join("%.1f,%.1f"%g(a) for a in i[1])}" fill="{i[2]}" stroke="{i[3] if len(i)>3 else "none"}" stroke-width="2" stroke-linejoin="round"/>')
        elif t=='line':
            c=i[3] if len(i)>3 else '#222';d=' stroke-dasharray="5 4"' if len(i)>4 and i[4] else ''
            a,b=g(i[1]),g(i[2]);s.append(f'<path d="M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}" stroke="{c}" stroke-width="{i[5] if len(i)>5 else 1.7}"{d} fill="none"/>')
        elif t=='dim':  # 寸法線: 外がわに平行な点線
            a,b=g(i[1]),g(i[2]);o=i[4];L=math.dist(a,b);nx,ny=-(b[1]-a[1])/L,(b[0]-a[0])/L;c=i[5] if len(i)>5 else BL
            A=(a[0]+nx*o,a[1]+ny*o);B=(b[0]+nx*o,b[1]+ny*o)
            s.append(f'<path d="M{A[0]:.1f} {A[1]:.1f}L{B[0]:.1f} {B[1]:.1f}" stroke="{c}" stroke-dasharray="3 3" stroke-width="1.2"/>')
            for q in(A,B): s.append(f'<path d="M{q[0]-nx*4:.1f} {q[1]-ny*4:.1f}L{q[0]+nx*4:.1f} {q[1]+ny*4:.1f}" stroke="{c}" stroke-width="1.2"/>')
            s.append(f'<text x="{(A[0]+B[0])/2:.1f}" y="{(A[1]+B[1])/2+5:.1f}" font-size="14" font-weight="700" fill="{c}" text-anchor="middle" class="hl" style="stroke-width:6px">{i[3]}</text>')
        elif t=='ang':
            v,a,b=g(i[1]),g(i[2]),g(i[3]);r=i[4] if len(i)>4 else 20
            def u(q): L=math.dist(v,q);return (v[0]+(q[0]-v[0])/L*r,v[1]+(q[1]-v[1])/L*r)
            A,B=u(a),u(b);cr_=(a[0]-v[0])*(b[1]-v[1])-(a[1]-v[1])*(b[0]-v[0])
            s.append(f'<path d="M{v[0]:.1f} {v[1]:.1f}L{A[0]:.1f} {A[1]:.1f}A{r} {r} 0 0 {1 if cr_>0 else 0} {B[0]:.1f} {B[1]:.1f}Z" fill="#F5A62399" stroke="{OR}"/>')
        elif t=='right':
            v,a,b=g(i[1]),g(i[2]),g(i[3]);r=10
            def u(q): L=math.dist(v,q);return ((q[0]-v[0])/L*r,(q[1]-v[1])/L*r)
            A,B=u(a),u(b);s.append(f'<path d="M{v[0]+A[0]:.1f} {v[1]+A[1]:.1f}l{B[0]:.1f} {B[1]:.1f}l{-A[0]:.1f} {-A[1]:.1f}" fill="none" stroke="#222" stroke-width="1.2"/>')
        elif t=='lab':
            a=g(i[1]);s.append(f'<text x="{a[0]+i[2]:.1f}" y="{a[1]+i[3]:.1f}" font-size="15" font-weight="700" text-anchor="middle" class="hl">{i[4] if len(i)>4 else i[1]}</text>')
        elif t=='txt':
            a=g(i[1]);s.append(f'<text x="{a[0]:.1f}" y="{a[1]+5:.1f}" font-size="{i[4] if len(i)>4 else 15}" font-weight="700" text-anchor="middle" fill="{i[3]}">{i[2]}</text>')
        elif t=='ell':
            a=g(i[1]);rx,ry=i[2]*k,i[3]*k;fl=i[4]
            s.append(f'<path d="M{a[0]-rx:.1f} {a[1]:.1f}A{rx:.1f} {ry:.1f} 0 0 0 {a[0]+rx:.1f} {a[1]:.1f}" fill="{fl}" stroke="#222" stroke-width="1.7"/><path d="M{a[0]-rx:.1f} {a[1]:.1f}A{rx:.1f} {ry:.1f} 0 0 1 {a[0]+rx:.1f} {a[1]:.1f}" fill="{fl}" stroke="#222" stroke-width="1.3" stroke-dasharray="4 3"/>')
        elif t=='raw': s.append(i[1](T,k))
    return ''.join(s)+'</svg>'
def balance(l,m,r,dl,dr,nl,nr,tot='',xm=None,w=330):
    x0,x1=46,284;xm=xm or 120
    f_=lambda a,b,c,t:f'<path d="M{a+3} 60Q{(a+b)/2} 26 {b-3} 60" fill="none" stroke="{c}" stroke-width="2"/><text x="{(a+b)/2}" y="36" font-size="17" font-weight="700" fill="{c}" text-anchor="middle">{t}</text>'
    return f'''<svg viewBox="0 0 330 156" style="width:{w}px"><rect x="{x0-10}" y="62" width="{x1-x0+20}" height="7" rx="3" fill="#555"/><path d="M{xm} 70l-13 22h26z" fill="{RD}"/>{f_(x0,xm,BL,dl)}{f_(xm,x1,OR,dr)}
<text x="2" y="15" font-size="15" font-weight="700" fill="{BL}">{l}</text><text x="328" y="15" font-size="15" font-weight="700" fill="{OR}" text-anchor="end">{r}</text><text x="{xm}" y="127" font-size="16" font-weight="700" fill="{RD}" text-anchor="middle">{m}</text>
<rect x="{x0-34}" y="82" width="68" height="25" rx="6" fill="#DCE9F6" stroke="{BL}"/><path d="M{x0} 69v13M{x1} 69v13" stroke="#555" stroke-width="2"/><text x="{x0}" y="100" font-size="14" font-weight="700" text-anchor="middle">{nl}</text><rect x="{x1-34}" y="82" width="68" height="25" rx="6" fill="#FBE6CC" stroke="{OR}"/><text x="{x1}" y="100" font-size="14" font-weight="700" text-anchor="middle">{nr}</text><text x="165" y="149" font-size="14" text-anchor="middle">{tot}</text></svg>'''
def numline(xs,names):
    a,b=min(xs),max(xs);X=lambda v:28+(v-a)/(b-a)*204;o=sorted(range(3),key=lambda i:xs[i]);s=['<svg viewBox="0 0 260 104" style="width:250px"><path d="M10 60H250" stroke="#222" stroke-width="1.6"/>']
    for i in o: s.append(f'<circle cx="{X(xs[i])}" cy="60" r="4.5" fill="{RD}"/><text x="{X(xs[i])}" y="80" font-size="15" font-weight="700" text-anchor="middle">{n(xs[i])}</text><text x="{X(xs[i])}" y="97" font-size="13" text-anchor="middle" fill="#555">{names[i]}</text>')
    v=[xs[i] for i in o]
    for (p,q,h,c) in((v[0],v[1],38,BL),(v[1],v[2],38,OR),(v[0],v[2],8,PU)):
        s.append(f'<path d="M{X(p)} 54Q{(X(p)+X(q))/2} {2*h-54+16} {X(q)} 54" fill="none" stroke="{c}" stroke-width="2"/><text x="{(X(p)+X(q))/2}" y="{h+4}" font-size="16" font-weight="700" fill="{c}" text-anchor="middle" class="hl">{q-p}</text>')
    return ''.join(s)+'</svg>'
def step(i,t,b): return f'<div class="sp"><div class="sh"><i class="k">{i}</i><b>{t}</b></div>{b}</div>'
def Q(yr,no,t,fig,steps,a,nor,wide=False):
    return f'<div class="uq"><div class="uh"><span class="yr">{yr}</span><b>{no}</b></div><div class="re">{t}</div><div class="ub"><div class="uf">{fig}</div><div class="us">{"".join(step(i+1,*s) for i,s in enumerate(steps))}</div></div><div class="fin"><span class="chip">答え</span> <b class="ans big">{a}</b><span class="sum">ふつうの求め方：{nor}</span></div></div>'
def card(t,body,when,ca): return f'<div class="cd1"><h3>裏技　{t}</h3>{body}<div class="wc"><div><b class="gr">こんなとき使う</b><br>{when}</div><div><b style="color:{RD}">気をつけよう</b><br>{ca}</div></div></div>'
exec(open('uradata.py',encoding='utf8').read())
css3=css2_=css+css_+'''.uq{border:1.5px solid #9DB4CB;border-radius:8px;padding:6px 10px 8px;margin-top:8px}.uh{display:flex;gap:10px;align-items:center;margin-bottom:3px}.yr{background:#1F4E79;color:#fff;border-radius:4px;padding:0 9px;font-weight:700;font-size:10.5pt}.uq .re{font-size:10.5pt;margin:2px 0 6px}.ub{display:flex;gap:12px;align-items:center}.uf{flex:none;width:272px}.uf svg{margin:0 auto;max-width:272px}.us{flex:1}.sp{border:1px solid #C9D6E3;border-radius:6px;padding:3px 9px 5px;margin-bottom:5px;line-height:1.55}.sh{display:flex;gap:7px;align-items:center}.sh .k{margin:0;padding:0 7px}
.ch{display:inline-block;border:2px solid;border-radius:16px;min-width:30px;padding:0 7px;text-align:center;font-weight:700;background:#fff;line-height:1.5;margin:1px 2px}.ar{color:#C07000;font-weight:700;margin:0 5px}.ln{margin:2px 0}
.cd1{border:2.5px solid #C07000;border-radius:9px;padding:6px 12px 8px;background:#FFFBF2}.cd1 h3{margin:0 0 4px;color:#C07000;font-size:14pt}.cr{display:flex;gap:14px;align-items:center;justify-content:space-around}.wc{display:flex;gap:10px;margin-top:5px;font-size:10.5pt}.wc>div{flex:1;background:#fff;border-radius:6px;padding:3px 9px;border:1px solid #E5D5B5}.fin .chip{flex:none;white-space:nowrap}.fin .ans{white-space:nowrap}.fm{font-size:12.5pt;font-weight:700;text-align:center;background:#fff;border:1.5px dashed #C07000;border-radius:7px;padding:4px 8px;margin:3px 0;line-height:1.7}'''
from playwright.sync_api import sync_playwright
def doc(sections): return '<!doctype html><html lang=ja><meta charset=utf-8><title>過去問で使える裏技</title>'+''.join(f'<link rel=stylesheet href="node_modules/@fontsource/biz-udpgothic/{w}.css">' for w in(400,700))+f'<style>{css3}</style>'+sections
rep=[]
with sync_playwright() as p:
    b=p.chromium.launch();g_=b.new_page(viewport={'width':1000,'height':1400})
    for (sch,key,trick,ttl),qs in BOOKS2.items():
        bl=[it(CARD[trick])]+[it(x) for x in qs]
        open('ura.html','w').write(doc('<section class=pg style="height:auto;overflow:visible">'+''.join(f'<div class=bk style="flex:none">{x}</div>' for x in bl)+'</section>'))
        g_.goto('file:///home/claude/w/ura.html');g_.evaluate('document.fonts.ready')
        H=g_.evaluate('''()=>[...document.querySelectorAll('.bk')].map(e=>[e.getBoundingClientRect().height+8,[...e.querySelectorAll('.us,.uf,.cr,.cd1,.sp')].filter(x=>x.scrollWidth>x.clientWidth+2).length])''')
        pgs=[[]];used=0
        for x,(h,o) in zip(bl,H):
            if used+h>985 and pgs[-1]: pgs.append([]);used=0
            pgs[-1].append(x);used+=h
        s=''.join(f'<section class=pg>{it(head(sch+" 過去問で使える裏技",ttl))}{"".join(q)}<div class=no>{i+1}</div><div class=src>問題文は要点をまとめたものです</div></section>' for i,q in enumerate(pgs))
        open('ura.html','w').write(doc(s));g_.goto('file:///home/claude/w/ura.html');g_.evaluate('document.fonts.ready')
        fn=f'kakomon-urawaza-{key}-{trick}';g_.pdf(path='u_'+fn+'.pdf',prefer_css_page_size=True,print_background=True)
        rep.append((fn,len(qs),len(pgs),[round(h) for h,_ in H],sum(o for _,o in H)))
    b.close()
for r_ in rep: print(*r_)
