import sys,os,re,pymupdf
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import exam,spec
K4,OUT=sys.argv[1],sys.argv[2]
KOBUN=sys.argv[3] if len(sys.argv)>3 else None
FD=os.environ.get('FONTDIR','/home/claude/build/fullfont')
FONT=FD+'/BIZUDPGothic-Regular.ttf'; FONTB=FD+'/BIZUDPGothic-Bold.ttf'; FNT=pymupdf.Font(fontfile=FONT)
W,H=595.2756,841.8898; L,R=31.18,564.09; TOP=44; BOT=806
NAVY=(0.1216,0.3059,0.4745); GREEN=(0.18,0.49,0.2); RED=(0.85,0.1,0.1); YEL=(1,0.86,0.1)
QC={1:(0.15,0.42,0.85),2:(0.1,0.6,0.25),3:(0.95,0.5,0.05),4:(0.6,0.25,0.8),5:(0.05,0.6,0.62)}
CIRC='①②③④⑤⑥⑦⑧⑨'
# ---- v4 working copy: 大問1〜5 → 大問1〜4
v4=pymupdf.open(K4)
for p in v4:
    for r in p.search_for('（大問1〜5）'):
        sz=None
        for b in p.get_text('dict',clip=r)['blocks']:
            for l in b.get('lines',[]):
                for s in l['spans']:
                    if '大問' in s['text']: sz=s['size']; col=s['color']; bold='Bold' in s['font'] or 'W6' in s['font']
        p.add_redact_annot(r); p.apply_redactions(images=0,graphics=0)
        p.insert_font(fontname='bzb',fontfile=FONTB)
        p.insert_text((r.x0,r.y1-(r.height-sz)/2-sz*0.12),'（大問1〜4）',fontname='bzb',fontsize=sz,color=tuple(((col>>16)&255)/255 for _ in [0]) and (((col>>16)&255)/255,((col>>8)&255)/255,(col&255)/255))
out=pymupdf.open()
def setup(pg):
    pg.insert_font(fontname='bz',fontfile=FONT); pg.insert_font(fontname='bzb',fontfile=FONTB)
state={'pg':None,'y':BOT}
def newpage():
    pg=out.new_page(width=W,height=H); setup(pg); state['pg']=pg; state['y']=TOP; return pg
def ensure(h):
    if state['pg'] is None or state['y']+h>BOT: newpage()
    return state['pg']
def content_rect(p,r):
    rs=[pymupdf.Rect(b[:4]) for b in p.get_text('blocks') if pymupdf.Rect(b[:4]).intersects(r)]
    rs+=[g['rect'] for g in p.get_drawings() if g['rect'].intersects(r) and g['rect'].width<W-10]
    u=pymupdf.Rect()
    for x in rs: u|=(x&r)
    return u
def put_clip(pi,r,dx=0,gap=6):
    pg=ensure(r.height+gap); y=state['y']
    pg.show_pdf_page(pymupdf.Rect(r.x0+dx,y,r.x1+dx,y+r.height),v4,pi,clip=r)
    state['y']=y+r.height+gap
def bands(p,y0,y1):
    rs=[pymupdf.Rect(b[:4]) for b in p.get_text('blocks') if b[1]>=y0-1 and b[3]<=y1+1 and b[1]>36 and b[1]<812]
    rs+=[g['rect'] for g in p.get_drawings() if g['rect'].y0>=y0-1 and g['rect'].y1<=y1+1 and g['rect'].y0>36 and g['rect'].y1<812 and g['rect'].height<700]
    rs.sort(key=lambda r:r.y0); bs=[]
    for r in rs:
        if bs and r.y0<=bs[-1].y1+1.5: bs[-1]|=r
        else: bs.append(pymupdf.Rect(r))
    return [pymupdf.Rect(L-1,b.y0-1.5,R+1,b.y1+1.5) for b in bs]
def btext(p,b): return p.get_textbox(b)
# ---- crops from exam
def marker_rects(pages,ms):
    res=[]
    for m in ms:
        f=exam.find(pages,m[2],m[3] if len(m)>3 else 0)
        res.append((m[0],m[1],f[0],f[1]))
    return res
def tag(pg,x,ytop,text,fill,tc=(1,1,1),fs=7.2):
    n=len(text); h=n*(fs+0.6)+3; w=fs+3.5
    r=pymupdf.Rect(x-w/2,ytop,x+w/2,ytop+h)
    pg.draw_rect(r,color=None,fill=fill,radius=0.25)
    for i,c in enumerate(text):
        tw=pymupdf.get_text_length(c,fontsize=fs) if ord(c)<128 else fs
        pg.insert_text((x-tw/2,ytop+1.5+fs*0.88+i*(fs+0.6)),c,fontname='bzb',fontsize=fs,color=tc)
    return r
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
        t=tagfn(kind,label)
        # avoid collision
        for _ in range(8):
            if any(abs(x-u)<11 for u in used): x-=12
            else: break
        used.append(x)
        tag(pg,x,tagtop,t,col)
        pg.draw_line((x,tagtop+len(t)*7.8+3),(x,r0.y0+off.y-1),color=col,width=0.6)
def q_color(kind,label):
    return (RED,None) if kind=='bs' else ((0.55,0.42,0.0),YEL)
def q_tag(kind,label): return label
def crops_for(pages,ms):
    items=marker_rects(pages,ms); bypage={}
    for it in items: bypage.setdefault(it[2],[]).append(it)
    crops=[]
    for pi in sorted(bypage):
        its=bypage[pi]; s,allr=exam.idx(pi)
        tx0=min(r.x0 for r in allr)-6; tx1=max(r.x1 for r in allr)+6
        ty0,ty1=exam.tiers(pi)[0] if pi in (1,2,3,6,8,9,12) else (min(r.y0 for r in allr),max(r.y1 for r in allr))
        allm=sorted([r for it in its for r in it[3]],key=lambda r:-r.x1)
        cl=[]
        for r in allm:
            if cl and cl[-1][0]-r.x0<=R-L-24: cl[-1][1]=min(cl[-1][1],r.x0)
            else: cl.append([r.x1,r.x0])
        for x1,x0 in cl:
            cw=R-L; cx=(x0+x1)/2
            a=max(tx0,min(cx+cw/2,tx1)-cw); b=min(tx1,a+cw)
            crops.append((pi,pymupdf.Rect(a,ty0-36,b,ty1+5),its))
    return crops
def put_crops(pages,ms,title='図で見る（本文の根拠）　入試問題と同じ文字の大きさ'):
    cs=crops_for(pages,ms)
    for i,(pi,clip,its) in enumerate(cs):
        h=clip.height+18+14; trimmed=False
        if state['pg'] is not None and state['y']+h>BOT and BOT-state['y']-32>=330:
            avail=BOT-state['y']-32
            ys=[r.y0 for it in its for r in it[3] if r.intersects(clip)]+[r.y1 for it in its for r in it[3] if r.intersects(clip)]
            mid=(min(ys)+max(ys))/2; a=max(clip.y0+36,mid-(avail-36)/2); a=min(a,clip.y1-(avail-36)); 
            clip=pymupdf.Rect(clip.x0,a-36,clip.x1,a-36+avail); trimmed=True; h=clip.height+32
        pg=ensure(h); y=state['y']
        pg.draw_rect(pymupdf.Rect(L,y,L+pymupdf.get_text_length(title,fontname='china-s',fontsize=9)*0+300,y+15),color=None,fill=GREEN,radius=0.2)
        pg.insert_text((L+6,y+11),title+('' if len(cs)==1 else f'（{i+1}/{len(cs)}）'),fontname='bzb',fontsize=9,color=(1,1,1))
        y+=17
        dest=pymupdf.Rect(L,y,L+clip.width,y+clip.height)
        pix=exam.ex[pi].get_pixmap(dpi=200,clip=clip,colorspace=pymupdf.csGRAY)
        pg.insert_image(dest,pixmap=pix)
        pg.draw_rect(dest,color=GREEN,width=0.8)
        off=pymupdf.Point(dest.x0-clip.x0,dest.y0-clip.y0)
        draw_markers(pg,its,off,clip,q_color,q_tag,dest.y0+2)
        cap=f'問題用紙 {pi}ページ'+('（上下を少し省略）' if trimmed else '')
        pg.insert_text((dest.x1-FNT.text_length(cap,fontsize=8),dest.y1+10),cap,fontname='bz',fontsize=8,color=(0.35,0.35,0.35))
        state['y']=dest.y1+16
# ---- full-size map pages
def map_pages(dai,pages):
    allq=[q for q in spec.Q if q[0].startswith(f'{dai}-') and q[3]]
    for pi in pages:
        pg=out.new_page(width=H,height=W); setup(pg)
        clip=exam.ex[pi].rect
        pg.insert_image(pg.rect,pixmap=exam.ex[pi].get_pixmap(dpi=200,colorspace=pymupdf.csGRAY))
        for q in allq:
            qn=int(re.search(r'問(\d)',q[0]).group(1)); sub=q[0].split('問')[1]
            items=[it for it in marker_rects(q[2],q[3]) if it[2]==pi]
            col=QC.get(qn,(0.3,0.3,0.3))
            def cf(kind,label,col=col): return (col,col)
            def tf(kind,label,sub=sub):
                if label.startswith('根拠'): return '問'+sub+label[-1]
                if label.startswith('傍線'): return '問'+sub+'傍'
                return '問'+sub+label
            draw_markers(pg,items,pymupdf.Point(0,0),clip,cf,tf,4)
        t=f'大問{dai}　本文の全体（問題用紙{pi}ページ・入試と同じ文字の大きさ）　色＝問題の番号　問1＝青　問2＝緑　問3＝オレンジ　問4＝むらさき　問5＝水色'
        pg.draw_rect(pymupdf.Rect(0,W-16,H,W),color=None,fill=(1,1,1))
        pg.insert_text((24,W-5),t,fontname='bzb',fontsize=8,color=NAVY)
        state['pg']=None
# ---- question composer
def question(qkey):
    q=[x for x in spec.Q if x[0]==qkey][0]; pn=q[1]; pi=pn-1; p=v4[pi]
    y0,y1=36,812
    if pn==7: y0=440
    bs=bands(p,y0,y1)
    if pn==23: pass
    kind=[]
    for b in bs:
        t=btext(p,b).strip()
        if t.startswith('聞かれていること'): kind.append('K')
        elif t.startswith('問題') and b.height<200: kind.append('P')
        elif '図で見る（本文の根拠）' in t: kind.append('M')
        else: kind.append('X')
    # title = first band(s) before K
    newpage()
    ki=kind.index('K'); pi_=kind.index('P') if 'P' in kind else None
    for b in bs[:ki]: put_clip(pi,b)
    if pi_ is not None: put_clip(pi,bs[pi_])
    put_clip(pi,bs[ki])
    rest=[(k,b) for i,(k,b) in enumerate(zip(kind,bs)) if i>ki and i!=pi_]
    if q[3] or qkey=='2-問2⑸': 
        if qkey=='2-問2⑸': put_fig()
        else: put_crops(q[2],q[3])
    for k,b in rest:
        if k=='M':
            E=[g['rect'] for g in p.get_drawings() if abs(g['rect'].y0-b.y0-1.5)<3 and g['rect'].x0<35 and g['rect'].width<260]
            ex1=max(e.x1 for e in E) if E else 216
            rr=content_rect(p,pymupdf.Rect(ex1+1,b.y0,R+1,b.y1))
            rr=pymupdf.Rect(rr.x0-2,rr.y0-2,rr.x1+2,rr.y1+2)
            put_clip(pi,rr,dx=L-rr.x0)
            below=content_rect(p,pymupdf.Rect(L-1,max(e.y1 for e in E)+1 if E else b.y1,ex1,b.y1))
            if not below.is_empty and below.height>8: put_clip(pi,pymupdf.Rect(L-1,below.y0-2,R+1,below.y1+2))
        else: put_clip(pi,b)
    if pn==23:
        for b in bands(v4[23],36,812): put_clip(23,b)
def put_fig():
    pi=7; clip=pymupdf.Rect(126,78,364,574)
    pg=ensure(clip.height+40); y=state['y']
    pg.draw_rect(pymupdf.Rect(L,y,L+300,y+15),color=None,fill=GREEN,radius=0.2)
    pg.insert_text((L+6,y+11),'図で見る　入試問題の【虫よけ剤の取扱説明書】（同じ大きさ）',fontname='bzb',fontsize=9,color=(1,1,1))
    y+=17; dest=pymupdf.Rect(L,y,L+clip.width,y+clip.height)
    pg.insert_image(dest,pixmap=exam.ex[pi].get_pixmap(dpi=200,clip=clip,colorspace=pymupdf.csGRAY)); pg.draw_rect(dest,color=GREEN,width=0.8)
    state['y']=dest.y1+14
def intro(pn,stop=None):
    pi=pn-1; p=v4[pi]; newpage()
    for b in bands(p,36,stop or 812):
        t=btext(p,b)
        if '本文の地図' in t or '問題用紙の地図' in t: continue
        put_clip(pi,b)
# ---- assemble
intro(1); map_pages(1,[1,2,3])
for k in ['1-問1','1-問2','1-問3','1-問4','1-問5']: question(k)
intro(7,440); map_pages(2,[6])
for k in ['2-問1','2-問2⑴','2-問2⑵','2-問2⑶','2-問2⑷','2-問2⑸']: question(k)
intro(13); map_pages(3,[8,9])
for k in ['3-問1','3-問2','3-問3','3-問4','3-問5']: question(k)
intro(19); map_pages(4,[12])
if KOBUN:
    kb=pymupdf.open(KOBUN); out.insert_pdf(kb); [setup(out[i]) for i in range(len(out)-len(kb),len(out))]
for k in ['4-問1','4-問2','4-問3','4-問4']: question(k)
# ---- header/footer
N=len(out)
for i,pg in enumerate(out):
    if pg.rect.width>pg.rect.height:
        t=f'- {i+1} -'; pg.insert_text((H/2-10,W-5),'',fontname='bz',fontsize=8); continue
    pg.show_pdf_page(pymupdf.Rect(0,0,W,37),v4,1,clip=pymupdf.Rect(0,0,W,37))
    pg.insert_text((L,826.5),'© 2026 学習空間　深谷上柴教室　無断転載・複製・配布を禁じます',fontname='bz',fontsize=7,color=(0.35,0.35,0.35))
    t=f'- {i+1} -'; pg.insert_text((W/2-pymupdf.get_text_length(t,fontsize=8)/2,826.5),t,fontname='bz',fontsize=8,color=(0.35,0.35,0.35))
out.subset_fonts(); out.save(OUT,garbage=4,deflate=True,deflate_images=True,deflate_fonts=True)
print('pages',N)
