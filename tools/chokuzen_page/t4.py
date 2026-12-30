import threading,http.server
from playwright.sync_api import sync_playwright
H=type('H',(http.server.SimpleHTTPRequestHandler,),{'log_message':lambda *a:None,'__init__':lambda self,*a,**k:http.server.SimpleHTTPRequestHandler.__init__(self,*a,directory='site',**k)})
s=http.server.ThreadingHTTPServer(('127.0.0.1',8766),H);threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch();err=[];g=b.new_context(viewport={'width':820,'height':1180},has_touch=True).new_page()
    g.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url else r.abort()); g.on('pageerror',lambda e:err.append(str(e)[:200])); g.on('response',lambda r:r.status==404 and err.append(r.url))
    g.goto('http://127.0.0.1:8766/index.html#chokuzen',wait_until='domcontentloaded'); g.wait_for_timeout(1500); g.screenshot(path='v0.png',full_page=True)
    print([e.get_attribute('data-cvo') for e in g.locator('[data-cvo]').all()][:80])
    g.locator('[data-cvo="1,soc,0,q"]').click(); g.wait_for_selector('#cv canvas'); g.click('#cvO'); g.locator('#cvJ .cv-s',has_text='問3').nth(4).click(); g.wait_for_timeout(500); r=[g.inner_text('#cvW')]
    print([ (e.get_attribute('data-m'),e.inner_text()) for e in g.locator('#cvM [data-m]').all()])
    for m in 'tq': g.click('#cvM [data-m=%s]'%m); g.wait_for_selector('#cv canvas'); g.wait_for_timeout(900); r.append(m+g.inner_text('#cvW')); m=='t' and g.screenshot(path='v1.png')
    print(r); g.click('[data-v=close]')
    for k in ('eng,0','eng,1','math,0','math,1','sci,0','soc,0','jpn,0'):
        g.locator('[data-cvo="2,%s,q"]'%k).click(); g.wait_for_selector('#cv canvas'); M=[e.get_attribute('data-m') for e in g.locator('#cvM [data-m]').all()]
        g.click('#cvM [data-m=%s]'%M[-1]); g.wait_for_timeout(900); n=g.locator('#cvJ button, #cvR button, [data-r]').count(); print(k,M,n,g.inner_text('#cvT'),g.locator('#cv canvas').count()); k=='eng,0' and g.screenshot(path='v2.png')
        g.click('[data-v=close]')
    print('ERR',set(err)); b.close()
