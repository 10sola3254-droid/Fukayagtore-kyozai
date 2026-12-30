"""直前講習（第1〜5回）の裏技ページを作る。python3 ura_cz.py [rika]
1つの PDF（cz/ura_math.pdf・cz/ura_sci.pdf）に全部入れて、どの問題が何ページ目かを cz/ura_*.json に書く"""
import sys
R='rika' in sys.argv
src=open('ura.py',encoding='utf8').read()
sys.argv=['ura.py']+(['rika'] if R else [])
exec(src[:src.index('from playwright.sync_api')])
import crops_cz,json
exec(open('czsci.py' if R else 'czmath.py',encoding='utf8').read())
from playwright.sync_api import sync_playwright
OF={t:l for l,x in LVC.items() for t in x.split()}
order=[t for l in LVC for t in LVC[l].split()]
assert set(order)==set(TC)=={k for _,k in B2},(set(order)^set(TC),set(TC)^{k for _,k in B2})
HD=lambda t:head('直前講習で使える裏技',t)
doc=lambda s:'<!doctype html><html lang=ja><meta charset=utf-8><title>直前講習の裏技</title>'+''.join(f'<link rel=stylesheet href="node_modules/@fontsource/biz-udpgothic/{w}.css">' for w in(400,700))+f'<style>{css3}</style>'+s
FO=lambda n_:f'<div class=no>裏技 {n_}</div><div class=src>問題：直前講習の問題より</div>'
S_=[];IX=[]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1000,'height':1400})
    def load(h): open('ura.html','w').write(h);g.goto('file:///home/claude/w/ura.html');g.evaluate('document.fonts.ready')
    for t in order:
        c_=it(CARD[t]);qs=[it(x) for x in B2[(CZ,t)]]
        load(doc('<section class=pg style="height:auto;overflow:visible">'+''.join(f'<div class=bk style="flex:none">{x}</div>' for x in [c_]+qs)+'</section>'))
        H=g.evaluate('''()=>[...document.querySelectorAll('.bk')].map(e=>[e.getBoundingClientRect().height+8,[...e.querySelectorAll('.us,.uf,.cr,.cd1,.sp,.fin,.pw')].filter(x=>x.scrollWidth>x.clientWidth+2).map(x=>x.className)])''')
        for i,(h,o) in enumerate(H):
            if o: print('はみ出し',t,i,o)
        cp=0;sep=[H[0][0]+h>1120 for h,_ in H[1:]]
        if any(sep): S_.append((t,c_,1));cp=len(S_)
        for (h,_),x,sp in zip(H[1:],qs,sep):
            m=re.search(r'<span class="yr">(.*?)</span><b>(.*?)</b>',B2[(CZ,t)][qs.index(x)])
            if sp: z=min(1,975/h);S_.append((t,x,z))
            else: z=min(1,975/(H[0][0]+h));S_.append((t,c_+x,z))
            if z<.78: print('小さい',t,m[1],m[2],round(z,2))
            IX.append([t,m[1],m[2],([cp] if sp else [])+[len(S_)]])
        print(t,[round(h) for h,_ in H],sep)
    N=len(S_)
    load(doc(''.join(f'<section class=pg>{it(HD(TC[t]))}<div style="zoom:{z:.3f}">{x}</div>{FO(f"{i+1} / {N}")}</section>' for i,(t,x,z) in enumerate(S_))))
    ov=g.evaluate("()=>[...document.querySelectorAll('.pg')].map((e,i)=>[i+1,e.scrollHeight-e.clientHeight]).filter(x=>x[1]>2)");print('ページのはみ出し',ov)
    f='cz/ura_sci' if R else 'cz/ura_math';g.pdf(path=f+'.pdf',prefer_css_page_size=True,print_background=True);b.close()
json.dump({'order':order,'title':TC,'level':OF,'ix':IX},open(f+'.json','w'),ensure_ascii=False)
import os;print(N,len(IX),os.path.getsize(f+'.pdf'));print('未使用',[k for k in crops_cz.CZK if k not in USED and ('理科' in k[0])==R])
