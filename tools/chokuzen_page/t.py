import json,sys,threading,http.server,functools,os
from playwright.sync_api import sync_playwright
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='site')
class S(http.server.ThreadingHTTPServer): pass
H2=type('H',(http.server.SimpleHTTPRequestHandler,),{'log_message':lambda *a:None,'__init__':lambda self,*a,**k:http.server.SimpleHTTPRequestHandler.__init__(self,*a,directory='site',**k)})
s=S(('127.0.0.1',8765),H2);threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(); err=[]
    for name,w,h,m in (('ipadT',820,1180,1),('ipadL',1180,820,1),('sp',390,800,1)):
        c=b.new_context(viewport={'width':w,'height':h},has_touch=True,device_scale_factor=1.5); g=c.new_page(); g.on('console',lambda m:m.type=='error' and err.append(m.text[:160])); g.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.abort()); g.on('pageerror',lambda e:err.append(str(e)[:200]))
        g.goto('http://127.0.0.1:8765/index.html#chokuzen',wait_until='domcontentloaded'); g.wait_for_timeout(1500); g.screenshot(path=name+'0.png')
        print(g.evaluate('typeof czPage+typeof vSaitenCz+location.hash')); print(name,'マス',g.locator('[data-cvo]').count(),'横はみ出し',g.evaluate('document.documentElement.scrollWidth-innerWidth'))
        g.locator('[data-cvo="1,eng,0,q"]').click(); g.wait_for_selector('#cv canvas'); g.wait_for_timeout(500)
        g.click('#cvO'); g.wait_for_timeout(200); g.screenshot(path=name+'1.png')
        g.locator('#cvJ .cv-s',has_text='問4').nth(1).click(); g.wait_for_timeout(500); a=g.inner_text('#cvW')
        r=[a]
        for m_ in 'atyq':
            g.click('#cvM [data-m=%s]'%m_); g.wait_for_selector('#cv canvas'); g.wait_for_timeout(500); r.append(m_+g.inner_text('#cvW')); g.screenshot(path=name+'_%s.png'%m_)
        g.click('#cvA'); g.click('#cvL button >> nth=2'); g.wait_for_timeout(200); g.screenshot(path=name+'2.png')
        g.click('[data-v="+"]'); g.wait_for_timeout(400); r.append(g.inner_text('#cvW'))
        g.click('#cvG [data-g="1"]'); g.wait_for_timeout(900); r.append(g.inner_text('#cvT')); print(r)
        g.click('[data-v=close]')
        if name=='ipadT':
            for u in ('1/jpn_kaisetsu_mihon','3/soc_kaisetsu_mihon','5/shakai_kaisetsu_mihon'):
                o=g.evaluate('''async u=>{const l=await APP.loadPdfLib();const d=await l.getDocument({data:new Uint8Array(await APP.pdfBytes('chokuzen/'+u+'.pdf'))}).promise;return __cvAuto(d)}''',u)
                n=json.load(open('NAV.json'))[u+'.pdf']; f=lambda z:[(x[0],x[2],x[3]) for x in z]
                print('自動',u,f(o)==f(n),[z for z in zip(f(o),f(n)) if z[0]!=z[1]][:4],len(o),len(n),max(abs(x[1]-y[1]) for x,y in zip(o,n)))
    print('ERR',set(err)); b.close()
