"""直前講習 第2回 類題プリント（大問ごとに1冊：問題 → 答えと解説）。式は $…$（KaTeX）。使い方：sheet(key, 教科, 題, [Q…], intro)"""
import json,re,math,html
OUT={}
def Q(no,q,ans,steps,ch=None,fig='',hint='',miss='',figa='',sp=26,typ='',cols=4,pre='',prea=''):
    return dict(prea=prea,no=no,q=q,ans=ans,steps=steps,ch=ch,fig=fig,hint=hint,miss=miss,figa=figa,sp=sp,typ=typ,cols=cols,pre=pre)
def opts(ch,cols):
    return '' if not ch else '<div class="ch" style="grid-template-columns:repeat(%d,auto)">'%cols+''.join('<span><b>%s</b>　%s</span>'%('アイウエオカキク'[i],c) for i,c in enumerate(ch))+'</div>'
def sheet(key,subj,title,qs,intro='',unit='',group='',introa=None):
    h='<div class="ttl"><h1>%s</h1><p>直前講習 第2回の問題と<b>同じ型</b>の練習です。先にヒントを見ないで解き、うしろの「答えと解説」で丸つけをします。</p></div>'%title
    if intro: h+='<div class="intro main">%s</div>'%intro
    for x in qs:
        if x['pre']: h+='<div class="intro">%s</div>'%x['pre']
        h+='<section class="q"><div class="qh"><span class="no">%s</span>%s</div><div class="body">%s<div class="tx">%s%s</div></div>%s<div class="sp" style="height:%dmm"></div></section>'%(x['no'],'<span class="ty">%s</span>'%x['typ'] if x['typ'] else '','<div class="fg">%s</div>'%x['fig'] if x['fig'] else '',x['q'],opts(x['ch'],x['cols']),'<div class="hi"><b>ヒント</b>%s</div>'%x['hint'] if x['hint'] else '',x['sp'])
    h+='<div class="ans-top"><h2>答えと解説</h2></div>'
    ia=intro if introa is None else introa
    if ia: h+='<div class="%s">%s</div>'%('rq sm' if introa is None else 'intro main',ia)
    for x in qs:
        if x.get('prea'): h+='<div class="intro">%s</div>'%x['prea']
        h+='<section class="a"><div class="qh k"><span class="no">%s</span>%s</div>'%(x['no'],'<span class="ty">%s</span>'%x['typ'] if x['typ'] else '')
        h+='<div class="rq">%s%s</div>'%(x['q'],opts(x['ch'],x['cols']))
        h+='<div class="an"><b>答え</b><span>%s</span></div>'%x['ans']
        f=x['figa'] or ''
        wide=f.startswith('<div class="fl">') and f.count('<span')>2
        h+='<div class="two">%s<ol>%s</ol>%s</div>'%('<div class="fg">%s</div>'%f if f and not wide else '',''.join('<li>%s</li>'%s for s in x['steps']),f if wide else '')
        if x['miss']: h+='<div class="mi"><b>間違えやすい！</b>%s</div>'%x['miss']
        h+='</section>'
    OUT[key]=dict(subj=subj,title=title,html=h,group=group)
def save(name): json.dump(OUT,open(name+'.json','w'),ensure_ascii=False)
# ---------- 図 ----------
class F:
    def __init__(s,w,h,k=1): s.w,s.h,s.k=w,h,k; s.o=[]
    def P(s,p): return p[0]*s.k,s.h-p[1]*s.k
    def line(s,*ps,c='#222',w=1.5,d='',fill='none',close=False):
        s.o.append('<path d="M%s%s" stroke="%s" stroke-width="%s" fill="%s"%s stroke-linejoin="round"/>'%('L'.join('%.1f,%.1f'%s.P(p) for p in ps),'Z' if close else '',c,w,fill,' stroke-dasharray="%s"'%d if d else '')); return s
    def poly(s,*ps,**k): return s.line(*ps,close=True,**k)
    def circ(s,p,r,c='#222',w=1.5,fill='none'):
        x,y=s.P(p); s.o.append('<circle cx="%.1f" cy="%.1f" r="%.1f" stroke="%s" stroke-width="%s" fill="%s"/>'%(x,y,r*s.k,c,w,fill)); return s
    def dot(s,p,c='#222',r=2.6): x,y=s.P(p); s.o.append('<circle cx="%.1f" cy="%.1f" r="%s" fill="%s"/>'%(x,y,r,c)); return s
    def t(s,p,tx,dx=0,dy=0,c='#222',z=13,b=0,a='middle'):
        x,y=s.P(p); s.o.append('<text x="%.1f" y="%.1f" font-size="%s" fill="%s" text-anchor="%s"%s dominant-baseline="central" stroke="#fff" stroke-width="3" paint-order="stroke">%s</text>'%(x+dx,y+dy,z,c,a,' font-weight="700"' if b else '',html.escape(str(tx)))); return s
    def dim(s,p,q,tx,off=16,c='#C00000'):
        (x1,y1),(x2,y2)=s.P(p),s.P(q); L=math.hypot(x2-x1,y2-y1); nx,ny=(y2-y1)/L,-(x2-x1)/L; ox,oy=nx*off,ny*off
        s.o.append('<path d="M%.1f,%.1fL%.1f,%.1f" stroke="%s" stroke-width="1" stroke-dasharray="3 2.4" fill="none"/>'%(x1+ox,y1+oy,x2+ox,y2+oy,c))
        for x,y in((x1,y1),(x2,y2)): s.o.append('<path d="M%.1f,%.1fL%.1f,%.1f" stroke="%s" stroke-width="1"/>'%(x+ox-nx*4,y+oy-ny*4,x+ox+nx*4,y+oy+ny*4,c))
        s.o.append('<text x="%.1f" y="%.1f" font-size="12.5" fill="%s" text-anchor="middle" dominant-baseline="central" stroke="#fff" stroke-width="5" paint-order="stroke">%s</text>'%((x1+x2)/2+ox,(y1+y2)/2+oy,c,tx)); return s
    def arc(s,p,r,a1,a2,c='#C00000',w=1.4,fill='none',sec=False):
        x,y=s.P(p); r0=r; f=lambda a:(x+r0*math.cos(math.radians(a)),y-r0*math.sin(math.radians(a))); (u,v),(m,n)=f(a1),f(a2)
        s.o.append('<path d="%sM%.1f,%.1fA%.1f,%.1f 0 %d 0 %.1f,%.1f%s" stroke="%s" stroke-width="%s" fill="%s"/>'%('' ,u,v,r0,r0,1 if (a2-a1)%360>180 else 0,m,n,'L%.1f,%.1fZ'%(x,y) if sec else '',c,w,fill)); return s
    def raw(s,x): s.o.append(x); return s
    def svg(s,mm=None): return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" style="width:%smm" font-family="BIZ UDPGothic">%s</svg>'%(s.w,s.h,mm or round(min(s.w*.31,92),1),''.join(s.o))
def tbl(rows,hd=True,red=()):
    return '<table class="tb">'+''.join('<tr>'+''.join('<%s%s>%s</%s>'%('th' if (hd and i==0) else 'td',' class="r"' if (i,j) in red else '',c,'th' if (hd and i==0) else 'td') for j,c in enumerate(r))+'</tr>' for i,r in enumerate(rows))+'</table>'
def flow(*a): return '<div class="fl">'+'<i>→</i>'.join('<span>%s</span>'%x for x in a)+'</div>'
