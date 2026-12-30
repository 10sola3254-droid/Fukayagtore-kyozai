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
    cd=c.new_cdp_session(g); bad=[]; n=0
    # 全部のマスを開き、大問の最後の番号へ→解説→やさしい解説で同じ番号か
    for o in g.eval_on_selector_all('[data-cvo]','a=>a.map(x=>x.dataset.cvo)'):
        g.evaluate("o=>document.querySelector('[data-cvo=\"'+o+'\"]').click()",o)
        m=o[-1]
        if m=='r': 
            g.wait_for_timeout(700); t=g.inner_text('#cvB')[:30]; 
            if '開けません' in t: bad.append((o,'類題は手元にない' if '404' in g.inner_text('#cvB') else t))
        else:
            g.wait_for_selector('#cv canvas',timeout=20000)
            if m=='q':
                g.click('#cvO'); L=g.locator('#cvJ .cv-s'); k=L.count(); L.nth(k*2//3).click(); g.wait_for_timeout(80); a=g.inner_text('#cvW')
                for z in 'at':
                    if g.locator('#cvM [data-m=%s]'%z).count():
                        g.click('#cvM [data-m=%s]'%z)
                        try: g.wait_for_selector('#cv canvas',timeout=9000)
                        except Exception: bad.append((o,z,g.inner_text('#cvB')[:40])); break
                        g.wait_for_timeout(120); q=g.inner_text('#cvW'); n+=1
                        if q!=a: bad.append((o,z,a,q))
        if o=='3,jpn,0,q':
            g.click('#cvM [data-m=q]'); g.wait_for_selector('#cv canvas'); g.wait_for_timeout(400); g.screenshot(path='kokugo.png')
            f=lambda t,d:cd.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':410-d,'y':600},{'x':410+d,'y':600}] if t!='touchEnd' else []})
            w0=g.evaluate("document.querySelector('.cv-st').offsetWidth"); f('touchStart',60)
            for d in (70,85,100,120): f('touchMove',d)
            f('touchEnd',0); g.wait_for_timeout(500); print('ピンチ',w0,g.evaluate("document.querySelector('.cv-st').offsetWidth"),g.inner_text('#cvW'))
        g.click('[data-v=close]')
    print('くらべた数',n,'ちがい',[x for x in bad if x[-1]!='類題は手元にない']); print('ERR',set(err)); b.close()
