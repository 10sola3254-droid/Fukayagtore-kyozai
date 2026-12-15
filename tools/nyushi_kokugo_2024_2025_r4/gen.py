import sys,os,re,html,importlib,pymupdf
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
data=importlib.import_module(sys.argv[1]); exam=importlib.import_module(sys.argv[2]); OUT=sys.argv[3]
FD=os.environ.get('FONTDIR','/home/claude/build/fullfont')
FONT=FD+'/BIZUDPGothic-Regular.ttf'; FONTB=FD+'/BIZUDPGothic-Bold.ttf'; FNT=pymupdf.Font(fontfile=FONT)
ARCH=pymupdf.Archive(FD)
W,H=595.2756,841.8898; L,R=31.18,564.09; TOP=46; BOT=806
NAVY=(0.1216,0.3059,0.4745); GREEN=(0.18,0.49,0.2); RED=(0.85,0.1,0.1); YEL=(1,0.86,0.1)
QC={1:(0.15,0.42,0.85),2:(0.1,0.6,0.25),3:(0.95,0.5,0.05),4:(0.6,0.25,0.8),5:(0.05,0.6,0.62)}
CSS='''@font-face{font-family:bz;src:url(BIZUDPGothic-Regular.ttf);} @font-face{font-family:bz;font-weight:bold;src:url(BIZUDPGothic-Bold.ttf);}
*{font-family:bz;} body{font-size:10pt;line-height:1.5;}
.bar{background-color:#1f4e79;color:#fff;font-weight:bold;font-size:12pt;padding:3pt 7pt;}
.bar span.pt{font-size:9.5pt;font-weight:normal;}
.mon{background-color:#f1f1f1;border:0.6pt solid #bbb;padding:4pt 7pt;font-size:9.5pt;line-height:1.55;}
.lab{background-color:#555;color:#fff;font-weight:bold;font-size:8.5pt;padding:0 3pt;}
.kiku{background-color:#fff6dd;border-left:3pt solid #d98a00;padding:3pt 7pt;font-size:11pt;}
.kiku b{color:#c06000;}
.tag{border:0.6pt solid #d98a00;color:#c06000;font-size:8.5pt;padding:0 2pt;}
.ans{border:1.4pt solid #c62020;padding:4pt 7pt;font-size:12.5pt;font-weight:bold;color:#c62020;}
.alab{background-color:#c62020;color:#fff;font-size:9.5pt;padding:0 4pt;}
.toki{color:#1f4e79;font-size:10pt;}
.tl{background-color:#1f4e79;color:#fff;font-size:8.5pt;font-weight:bold;padding:0 3pt;}
table.st{border-collapse:collapse;width:100%;}
table.st td{padding:2pt 3pt;vertical-align:top;font-size:10.5pt;}
td.sl{width:44pt;} .kl{background-color:#ffe680;color:#5a4500;font-size:8.5pt;font-weight:bold;padding:0 3pt;border:0.5pt solid #c9a400;}
.res{color:#1f4e79;}
.box{border:1pt solid #2e7d32;padding:3pt 6pt;}
.bt{color:#2e7d32;font-weight:bold;font-size:9.5pt;}
table.hj{border-collapse:collapse;width:100%;}
table.hj td{font-size:9.5pt;padding:2pt 4pt;border:0.5pt solid #ccc;}
td.k{width:14pt;font-weight:bold;text-align:center;background-color:#eef3f8;}
td.ok{background-color:#e7f4e8;} td.ng{background-color:#fdeaea;}
td.m{width:16pt;text-align:center;font-weight:bold;font-size:11pt;}
td.mo{color:#2e7d32;} td.mx{color:#c62020;}
table.two{border-collapse:separate;width:100%;}
table.two td{vertical-align:top;font-size:9.5pt;padding:3pt 6pt;}
td.g{border:1pt solid #2e7d32;background-color:#f2f8f2;width:50%;} td.mc{border:1pt solid #d98a00;background-color:#fff8ee;}
.gbox{border:1pt solid #2e7d32;background-color:#f2f8f2;padding:3pt 6pt;font-size:9.5pt;} .mbox{border:1pt solid #d98a00;background-color:#fff8ee;padding:3pt 6pt;font-size:9.5pt;}
.gt{color:#2e7d32;font-weight:bold;} .mt{color:#c06000;font-weight:bold;}
.kumi{border:0.8pt solid #2e7d32;padding:2pt 5pt;font-size:10.5pt;}
.cnt{color:#c62020;font-weight:bold;}
.dai{background-color:#1f4e79;color:#fff;font-size:14pt;font-weight:bold;padding:4pt 8pt;}
.lead{font-size:9.5pt;}
'''
E2=lambda s: html.escape(s).replace('\n','<br/>')
out=pymupdf.open(); scratch=pymupdf.open(); sp=scratch.new_page(width=W,height=4000)
state={'pg':None,'y':BOT}
def setup(pg): pg.insert_font(fontname='bz',fontfile=FONT); pg.insert_font(fontname='bzb',fontfile=FONTB)
def newpage():
    pg=out.new_page(width=W,height=H); setup(pg); state['pg']=pg; state['y']=TOP; return pg
def ensure(h):
    if state['pg'] is None or state['y']+h>BOT: newpage()
    return state['pg']
def measure(h_):
    r=pymupdf.Rect(L,0,R,3900); sp.clean_contents()
    spare,scale=sp.insert_htmlbox(r,h_,css=CSS,archive=ARCH)
    return 3900-spare
def put_html(h_,gap=5):
    hh=measure(h_)+2
    pg=ensure(hh); y=state['y']
    pg.insert_htmlbox(pymupdf.Rect(L,y,R,y+hh+2),h_,css=CSS,archive=ARCH)
    state['y']=y+hh+gap
# ---- crops / markers (same as 2026)
def marker_rects(pages,ms):
    res=[]
    for m in ms:
        f=exam.find(pages,m[2],m[3] if len(m)>3 else 0)
        if f: res.append((m[0],m[1],f[0],f[1]))
        else: print('NOT FOUND',m)
    return res
def tag(pg,x,ytop,text,fill,tc=(1,1,1),fs=7.2):
    n=len(text); h=n*(fs+0.6)+3; w=fs+3.5
    pg.draw_rect(pymupdf.Rect(x-w/2,ytop,x+w/2,ytop+h),color=None,fill=fill,radius=0.25)
    for i,c in enumerate(text):
        tw=FNT.text_length(c,fontsize=fs)
        pg.insert_text((x-tw/2,ytop+1.5+fs*0.88+i*(fs+0.6)),c,fontname='bzb',fontsize=fs,color=tc)
def draw_markers(pg,items,off,clip,colorfn,tagfn,tagtop):
    used=[]
    for kind,label,pi,rs in items:
        col,fill=colorfn(kind,label)
        for r in rs:
            rr=pymupdf.Rect(r.x0-1.2,r.y0-0.8,r.x1+1.2,r.y1+0.8)
            if not rr.intersects(clip): continue
            d=(rr&clip)+(off.x,off.y,off.x,off.y)
            if kind=='bs': pg.draw_rect(d,color=col,width=1.3)
            else: pg.draw_rect(d,color=None,fill=fill,fill_opacity=0.38)
        r0=rs[0]
        if not r0.intersects(clip): continue
        x=(r0.x0+r0.x1)/2+off.x
        for _ in range(8):
            if any(abs(x-u)<11 for u in used): x-=12
            else: break
        used.append(x); t=tagfn(kind,label)
        tag(pg,x,tagtop,t,col)
        pg.draw_line((x,tagtop+len(t)*7.8+3),(x,r0.y0+off.y-1),color=col,width=0.6)
def q_color(kind,label): return (RED,None) if kind=='bs' else ((0.55,0.42,0.0),YEL)
def q_tag(kind,label): return label
TXT={}
def text_area(pi):
    if pi not in TXT:
        s,allr=exam.idx(pi)
        TXT[pi]=pymupdf.Rect(min(r.x0 for r in allr)-6,min(r.y0 for r in allr),max(r.x1 for r in allr)+6,max(r.y1 for r in allr))
    return TXT[pi]
def crops_for(items):
    bypage={}
    for it in items: bypage.setdefault(it[2],[]).append(it)
    crops=[]
    for pi in sorted(bypage):
        its=bypage[pi]; ta=text_area(pi)
        allm=sorted([r for it in its for r in it[3]],key=lambda r:-r.x1); cl=[]
        for r in allm:
            if cl and cl[-1][0]-r.x0<=R-L-24: cl[-1][1]=min(cl[-1][1],r.x0)
            else: cl.append([r.x1,r.x0])
        for x1,x0 in cl:
            cw=R-L; cx=(x0+x1)/2
            a=max(ta.x0,min(cx+cw/2,ta.x1)-cw); b=min(ta.x1,a+cw)
            crops.append((pi,pymupdf.Rect(a,ta.y0-36,b,ta.y1+5),its))
    return crops
def put_crops(items,title='図で見る（本文の根拠）　入試問題と同じ文字の大きさ'):
    cs=crops_for(items)
    for i,(pi,clip,its) in enumerate(cs):
        h=clip.height+32; trimmed=False
        if state['pg'] is not None and state['y']+h>BOT and BOT-state['y']-32>=330:
            avail=BOT-state['y']-32
            ys=[r.y0 for it in its for r in it[3] if r.intersects(clip)]+[r.y1 for it in its for r in it[3] if r.intersects(clip)]
            mid=(min(ys)+max(ys))/2; a=max(clip.y0+36,mid-(avail-36)/2); a=min(a,clip.y1-(avail-36))
            clip=pymupdf.Rect(clip.x0,a-36,clip.x1,a-36+avail); trimmed=True; h=clip.height+32
        pg=ensure(h); y=state['y']
        pg.draw_rect(pymupdf.Rect(L,y,L+300,y+15),color=None,fill=GREEN,radius=0.2)
        pg.insert_text((L+6,y+11),title+('' if len(cs)==1 else f'（{i+1}/{len(cs)}）'),fontname='bzb',fontsize=9,color=(1,1,1))
        y+=17; dest=pymupdf.Rect(L,y,L+clip.width,y+clip.height)
        pg.insert_image(dest,pixmap=exam.ex[pi].get_pixmap(dpi=200,clip=clip,colorspace=pymupdf.csGRAY))
        pg.draw_rect(dest,color=GREEN,width=0.8)
        draw_markers(pg,its,pymupdf.Point(dest.x0-clip.x0,dest.y0-clip.y0),clip,q_color,q_tag,dest.y0+2)
        cap=f'問題用紙 {PL(pi)}'+('（上下を少し省略）' if trimmed else '')
        pg.insert_text((dest.x1-FNT.text_length(cap,fontsize=8),dest.y1+10),cap,fontname='bz',fontsize=8,color=(0.35,0.35,0.35))
        state['y']=dest.y1+16
def map_pages(dai,pages):
    allq=[q for q in data.Q if q['dai']==dai and q['marks']]
    for pi in pages:
        src=exam.ex[pi]; pg=out.new_page(width=src.rect.width,height=src.rect.height); setup(pg)
        pg.insert_image(pg.rect,pixmap=src.get_pixmap(dpi=200,colorspace=pymupdf.csGRAY))
        for q in allq:
            qn=int(re.search(r'問(\d)',q['key']).group(1)); sub=q['key'].split('問')[1]
            items=[it for it in marker_rects(qpages(q),q['marks']) if it[2]==pi]
            col=QC.get(qn,(0.3,0.3,0.3))
            def cf(kind,label,col=col): return (col,col)
            def tf(kind,label,sub=sub):
                if label.startswith('根拠'): return '問'+sub+label[-1]
                if label.startswith('傍線'): return '問'+sub+'傍'
                return '問'+sub+label
            draw_markers(pg,items,pymupdf.Point(0,0),pg.rect,cf,tf,4)
        t=f'{data.DAI[dai][0]}　本文の全体（問題用紙{PL(pi)}・入試と同じ文字の大きさ）　色＝問題の番号　問1＝青　問2＝緑　問3＝オレンジ　問4＝むらさき　問5＝水色'
        pg.draw_rect(pymupdf.Rect(0,pg.rect.height-16,pg.rect.width,pg.rect.height),color=None,fill=(1,1,1))
        pg.insert_text((24,pg.rect.height-5),t,fontname='bzb',fontsize=8,color=NAVY)
        state['pg']=None
def PL(pi): return getattr(data,'PLABEL',lambda p:f'{p}ページ')(pi)
def qpages(q): return getattr(data,'QPAGES',{}).get(q['key'], data.DAI[q['dai']][1] if q['dai']!=2 else data.DAI[2][1]+[data.DAI[2][1][-1]+1])
# ---- question card
def question(q):
    newpage()
    put_html(f'<div class="bar">{E2(q["key"].split("-")[1])}　{E2(q["title"])}　<span class="pt">{E2(q["pts"])}</span></div>',3)
    put_html(f'<div class="mon"><span class="lab">問題</span> {E2(q["mondai"])}</div>',5)
    tags=' '.join(f'<span class="tag">型{k} {E2(data.KATA[k].split("：")[0])}</span>' for k in q['kata'])
    put_html(f'<div class="kiku"><b>聞かれていること</b>　{E2(q["kiku"])}　{tags}</div>',6)
    if q['marks']: put_crops(marker_rects(qpages(q),q['marks']))
    put_html(f'<div class="ans"><span class="alab">答え</span>　{E2(q["kotae"])}</div>',4)
    kx='<br/>'.join(f'<span class="tl">型{k}</span> {E2(data.KATA[k])}' for k in q['kata'])
    put_html(f'<div class="toki"><span class="tl">解き方</span> {E2(q["toki"])}</div><div style="font-size:8.5pt;color:#555;">{kx}</div>',4)
    rows=''.join(f'<tr><td class="sl"><span class="tl">ステップ{i+1}</span></td><td>{("<span class=kl>"+E2(a)+"</span> ") if a.startswith("根拠") or len(a)<=3 else "<b>"+E2(a)+"</b><br/>"}{E2(b)}<br/><span class="res">{E2(c)}</span></td></tr>' for i,(a,b,c) in enumerate(q['steps']))
    put_html(f'<table class="st">{rows}</table>',5)
    if q.get('kumitate'):
        parts=' ＋ '.join(f'<span class="kumi">{E2(a)}</span>' for a,_ in q['kumitate'])
        put_html(f'<div class="box"><span class="bt">図で見る（答えの組み立て）</span><br/>{parts}　⇒ <span class="cnt">{E2(q["kumitate_n"])}</span></div>',5)
    if q.get('hantei'):
        rr=''.join(f'<tr><td class="k">{E2(k)}</td><td class="{"ok" if m=="○" else "ng"}">{E2(a)}</td><td>{E2(b)}</td><td class="m {"mo" if m=="○" else "mx"}">{E2(m)}</td></tr>' for k,a,b,m in q['hantei'])
        put_html(f'<div class="box"><span class="bt">図で見る（選択肢の判定）</span><table class="hj"><tr><td class="k"></td><td><b>選択肢の言葉</b></td><td><b>本文では？</b></td><td class="m"></td></tr>{rr}</table></div>',5)
    put_html(f'<div class="gbox"><span class="gt">関連する語句</span>　{E2(q["goku"])}</div>',4)
    put_html(f'<div class="mbox"><span class="mt">間違えやすい！</span>　{E2(q["machigai"])}</div>',5)
def kobun_section():
    css2='td{vertical-align:top;padding:2pt 3pt;} table.s{border-collapse:collapse;width:100%;} td.no{width:16pt;color:#fff;background-color:#1f4e79;font-weight:bold;text-align:center;} td.lb{width:22pt;font-size:8.5pt;font-weight:bold;color:#555;} td.gen{font-size:12.5pt;font-weight:bold;line-height:1.55;background-color:#fdf6dc;} td.yaku{font-size:11pt;line-height:1.55;color:#1f4e79;background-color:#eef4fb;} span.sl{color:#d02020;font-weight:bold;} table.w{border-collapse:collapse;width:100%;} table.w td{font-size:9pt;padding:1pt 4pt;border-bottom:0.5pt solid #ccc;} td.wk{width:130pt;font-weight:bold;color:#2e7d32;}'
    global CSS
    old=CSS; CSS=CSS+css2
    ch=lambda s:' <span class="sl">／</span> '.join(html.escape(c) for c in s.split('／'))
    newpage()
    put_html(f'<div class="dai">{E2(data.DAI[4][0].split("（")[0])}　古文を1文ずつ読もう（原文 ／ 現代語訳）</div><div class="lead">赤い <b>／</b> で区切った所が、原文と現代語訳で同じ場所です。黄色＝原文、青＝現代語訳。緑の表は「覚えたい古文単語」です。まず全部読んでから問題に進もう。{E2(data.KOBUN_INTRO)}</div>',6)
    for i,(g,y,ws) in enumerate(data.KOBUN,1):
        put_html(f'<table class="s"><tr><td class="no" rowspan="2">{i}</td><td class="lb">原文</td><td class="gen">{ch(g)}</td></tr><tr><td class="lb">訳</td><td class="yaku">{ch(y)}</td></tr></table><table class="w"><tr><td class="wk" colspan="2">覚えたい古文単語</td></tr>'+''.join(f'<tr><td class="wk">{html.escape(a)}</td><td>{html.escape(b)}</td></tr>' for a,b in ws)+'</table>',8)
    CSS=old
def dai_intro(dai,first=False):
    newpage()
    if first:
        put_html(f'<div style="font-size:16pt;font-weight:bold;color:#1f4e79;">{data.YEAR}入試 国語　くわしい解説（大問1〜4）</div><div class="lead">1問ずつ「問題 → 聞かれていること → 本文（入試問題と同じ文字の大きさ） → 答え → ステップ」の順にのっています。<br/><span style="background-color:#ffe680;">黄色＝答えの根拠</span>　<span style="color:#c62020;font-weight:bold;">赤い枠＝傍線部</span>　<span class="kl">根拠①</span>＝ステップの番号と同じ。大問のはじめに、本文の全体（全部の問題の根拠を色分け）があります。</div>',8)
    put_html(f'<div class="dai">{E2(data.DAI[dai][0])}</div>',6)
    put_html('<div class="lead">次のページから、この大問の本文の全体（入試問題と同じ文字の大きさ）です。色の札＝どの問題の根拠か（例：問1①＝問1の根拠①、問1傍＝問1の傍線）。</div>',6)
# ---- assemble
for dai in [1,2,3,4]:
    dai_intro(dai,dai==1); map_pages(dai,data.DAI[dai][1])
    if dai==4: kobun_section()
    for q in data.Q:
        if q['dai']==dai: question(q)
for i,pg in enumerate(out):
    if pg.rect.width>pg.rect.height: continue
    pg.draw_rect(pymupdf.Rect(L,12,L+44,28),color=None,fill=NAVY)
    pg.insert_text((L+5,24),'中3 国語',fontname='bzb',fontsize=9,color=(1,1,1))
    pg.insert_text((L+52,24.5),f'{data.YEAR}入試 国語　くわしい解説（大問1〜4）',fontname='bzb',fontsize=11,color=NAVY)
    t='解説（図解つき）'; pg.insert_text((R-FNT.text_length(t,fontsize=8),24),t,fontname='bz',fontsize=8,color=(0.4,0.4,0.4))
    pg.draw_line((L,31),(R,31),color=NAVY,width=0.8)
    pg.insert_text((L,826.5),'© 2026 学習空間　深谷上柴教室　無断転載・複製・配布を禁じます',fontname='bz',fontsize=7,color=(0.35,0.35,0.35))
    t=f'- {i+1} -'; pg.insert_text((W/2-FNT.text_length(t,fontsize=8)/2,826.5),t,fontname='bz',fontsize=8,color=(0.35,0.35,0.35))
out.subset_fonts(); out.save(OUT,garbage=4,deflate=True,deflate_images=True,deflate_fonts=True)
print('pages',len(out))
