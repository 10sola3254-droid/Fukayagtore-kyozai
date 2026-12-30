import json,sys,threading,http.server,functools,os
from playwright.sync_api import sync_playwright
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='site')
class S(http.server.ThreadingHTTPServer): pass
H2=type('H',(http.server.SimpleHTTPRequestHandler,),{'log_message':lambda *a:None,'__init__':lambda self,*a,**k:http.server.SimpleHTTPRequestHandler.__init__(self,*a,directory='site',**k)})
s=S(('127.0.0.1',8765),H2);threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(); err=[]
    c=b.new_context(viewport={'width':820,'height':1180},has_touch=True); g=c.new_page(); g.on('pageerror',lambda e:err.append(str(e)[:200])); g.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.abort())
    g.goto('http://127.0.0.1:8765/index.html#chokuzen',wait_until='domcontentloaded'); g.wait_for_timeout(1200)
    g.screenshot(path='u0.png'); print('裏技カード',g.locator('.ura-card').count())
    g.locator('[data-cvo="2,math,0,q"]').click(); g.wait_for_selector('#cv canvas'); g.wait_for_timeout(300); g.click('#cvU'); g.wait_for_timeout(200); g.screenshot(path='u1.png')
    print(g.locator('#cvJ .cv-ul').all_inner_texts())
    g.locator('#cvJ .cv-ul').nth(1).click(); g.wait_for_timeout(2500); print(g.evaluate("document.querySelector('#cvM [aria-pressed=true]').textContent"),g.inner_text('#cvW')); g.screenshot(path='u2.png')
    print('描いた裏技',g.locator('.cv-up canvas').count(),'全',g.locator('.cv-up').count())
    g.click('#cvM [data-m=a]'); g.wait_for_timeout(1500); print(g.inner_text('#cvW')); g.click('#cvM [data-m=q]'); g.wait_for_timeout(1000); print(g.inner_text('#cvW'))
    g.click('#cvU'); g.click('[data-v=uall]'); g.wait_for_timeout(400); g.screenshot(path='u3.png'); print('シート',g.is_visible('#sheet'),g.evaluate("document.querySelector('#cv').hidden"))
    g.click('#sheet [data-act=closeSheet]'); 
    for o in ('4,sci,0,a','1,math,1,t','5,sci,0,t'):
        g.evaluate("o=>{const b=document.querySelector('[data-cvo]');b.dataset.cvo=o;b.click()}",o); g.wait_for_selector('#cv canvas'); print(o,g.locator('.cv-up').count(),g.locator('#cvU').is_visible()); g.click('[data-v=close]')
    print('ERR',set(err)); b.close()
