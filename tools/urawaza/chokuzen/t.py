import http.server,threading,functools,json,re,sys
from playwright.sync_api import sync_playwright
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='site');H.log_message=lambda *a:None
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory='site',**k)
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',8790),Q);threading.Thread(target=sv.serve_forever,daemon=True).start()
INS=json.load(open('ins.json'));err=[]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':800},device_scale_factor=2);pg.on('pageerror',lambda e:err.append(str(e)[:200]))
    pg.goto('http://127.0.0.1:8790/index.html#chokuzen');pg.wait_for_timeout(1500)
    print(pg.evaluate("[location.hash,!!document.querySelector('.ura-card')]"))
    if not pg.query_selector('.ura-card'): pg.evaluate("document.querySelector('#view,main').innerHTML=czMat()")
    pg.screenshot(path='s0.png')
    pg.evaluate("uraSheet('math')");pg.wait_for_timeout(300);pg.screenshot(path='s1.png')
    pg.evaluate("czSheet(1,'math')");pg.wait_for_timeout(200);pg.evaluate("document.querySelector('#sheetBody .ura-ls').scrollIntoView()");pg.screenshot(path='s2.png')
    pg.evaluate("vKako()")
    ok=ng=0
    for path,I in INS.items():
        k='sci' if re.search('/(sci|rika)_',path) else 'math'
        pg.evaluate("([u])=>openPdf(u,'第1回 数学 '+(u.includes('yasa')?'やさしい解説':'解説'))",[path]);pg.wait_for_function("document.querySelectorAll('#pvBody .pv-u').length>0",timeout=20000)
        pg.click('#pvUra');
        if ok==0: pg.wait_for_timeout(700);pg.screenshot(path='s3.png')
        nb=pg.evaluate("document.querySelectorAll('#pvUraPn button').length-1");assert nb==len(I),(path,nb,len(I))
        for a,j,i in I:
            g=f'{j}-{i}';pg.evaluate("g=>pvUraGo(g)",g);pg.wait_for_timeout(60)
            r=pg.evaluate("()=>[pvCurUra(),pvCurPage(),(()=>{const e=[...document.querySelectorAll('.pv-p')],x=e.findIndex(q=>q.dataset.g===pvCurUra());let y=x-1;while(e[y]&&e[y].dataset.g)y--;return +e[y].dataset.p})()]")
            if r==[g,a,a]: ok+=1
            else: ng+=1;print('NG',path,g,a,r)
        # 裏技を見たまま、相手へ切りかえ
        n0=pg.evaluate("PV.url");pg.click('#pvSw');pg.wait_for_function("u=>PV.url!==u&&document.querySelectorAll('#pvBody .pv-u').length>0",arg=n0);pg.wait_for_timeout(250)
        r=pg.evaluate("pvCurUra()")
        if r!=g: ng+=1;print('切りかえNG',path,g,r)
        # ふつうのページの切りかえが前と同じか
        m=pg.evaluate("()=>{const e=document.querySelector('.pv-p[data-p=\"3\"]');const b=document.querySelector('#pvBody');b.scrollTop=e.offsetTop-b.offsetTop;return [pvCurPage(),CZ_JUMP[PV.url].map[2]]}")
        n0=pg.evaluate("PV.url");pg.click('#pvSw');pg.wait_for_function("u=>PV.url!==u&&document.querySelectorAll('#pvBody .pv-u').length>0",arg=n0);pg.wait_for_timeout(200)
        c=pg.evaluate("pvCurPage()");
        if m[0]!=3 or c!=m[1]: ng+=1;print('ページNG',path,m,c)
    print('OK',ok,'NG',ng)
    pg.evaluate("openPdf('chokuzen/1/math_g_kaisetsu_mihon.pdf','第1回 数学（学力検査） 解説')");pg.wait_for_function("document.querySelectorAll('#pvBody .pv-u').length>0");pg.evaluate("pvUraGo('5-0')");pg.wait_for_timeout(2500);pg.screenshot(path='s4.png');print('ボタンの行',pg.evaluate("$('#pdfv .pv-h').offsetHeight"))
    # 一覧から全部
    U=pg.evaluate("Object.fromEntries(Object.entries(CZ_URA).map(([k,v])=>[k,v.t.map(t=>t[2].map(q=>q[3]))]))")
    for k,T in U.items():
        for j,Qs in enumerate(T):
            pg.evaluate("([k,j])=>uraTrick(k,j)",[k,j]);pg.wait_for_function("u=>PV.url===u&&document.querySelectorAll('#pvBody canvas').length>0",arg=f'ura:{k}:{j}:');n=pg.evaluate("document.querySelectorAll('#pvBody .pv-p').length")
            if n!=len({p for q in Qs for p in q}): print('数NG',k,j,n)
    pg.wait_for_timeout(600);pg.screenshot(path='s5.png')
    pg.evaluate("closePdf()");pg.evaluate("openPdf('chokuzen/1/math_g_mondai.pdf','問題')");pg.wait_for_function("document.querySelectorAll('#pvBody canvas').length>0");print('問題では裏技ボタンなし',pg.evaluate("$('#pvUra').hidden"),'エラー',err)
    b.close()
