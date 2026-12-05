import json, re, html, os, base64, subprocess
import pymupdf as fitz
ZS=float(os.environ.get('ZS','1.3'))
HERE=os.path.dirname(os.path.abspath(__file__))
SRC=os.environ.get('SRC','/tmp/v26/r4.pdf')
src=fitz.open(SRC)
D=json.load(open(os.path.join(HERE,os.environ.get('DRAFT','draft.json'))))
YEAR=os.environ.get('YEAR','2026'); OUTN=os.environ.get('OUTN','nyushi-2026-rika-kaisetsu-r7')
OVP=os.path.join(HERE,os.environ.get('OVR','overrides.json'))
OV=json.load(open(OVP)) if os.path.exists(OVP) else {}
CROP=os.path.join(HERE,'crop'+YEAR); os.makedirs(CROP,exist_ok=True)
from PIL import Image
def crop(pno, r, name, dpi=300):
    pix=src[pno].get_pixmap(dpi=dpi, clip=fitz.Rect(r))
    im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
    if '_m' in name:
        path=os.path.join(CROP,name+'.jpg'); im.save(path,quality=85,optimize=True)
    else:
        path=os.path.join(CROP,name+'.png'); im.quantize(colors=128,method=Image.Quantize.MEDIANCUT).save(path,optimize=True)
    return path
def b64(path):
    mt='image/jpeg' if path.endswith('.jpg') else 'image/png'
    return f'data:{mt};base64,'+base64.b64encode(open(path,'rb').read()).decode()
def zu_content_rect(pno, box):
    p=src[pno]; B=fitz.Rect(box); U=None
    def add(r):
        nonlocal U
        r=fitz.Rect(r)&B
        if r.is_empty: return
        U=r if U is None else U|r
    for g in p.get_drawings():
        r=g['rect']
        if abs(r.x0-B.x0)<2 and abs(r.x1-B.x1)<2 and abs(r.y0-B.y0)<2: continue
        if r.width>B.width-4 and r.height>B.height-4: continue
        if B.contains(r): add(r)
    for b in p.get_text('dict')['blocks']:
        if b['type']==1:
            if B.intersects(fitz.Rect(b['bbox'])): add(b['bbox'])
            continue
        for l in b['lines']:
            t=''.join(s['text'] for s in l['spans']).strip()
            if t=='図で見る': continue
            if B.contains(fitz.Rect(l['bbox'])): add(l['bbox'])
    for im in p.get_image_info():
        if B.intersects(fitz.Rect(im['bbox'])): add(im['bbox'])
    return U+(-4,-4,4,4) & B if U else B
def sup(s):
    def rep(m):
        t=m.group(1)
        if re.fullmatch(r'[0-9]+',t) and t not in('110',): return f'<sub>{t}</sub>'
        return f'<sup>{t}</sup>'
    s=re.sub(r'@@SUP\[([^\]]*)\]',rep,s)
    s=s.replace('<b class="o"></b>','').replace('<b class="g"></b>','')
    for c in ('r','o','n','g'):
        s=s.replace(f'</b><b class="{c}">','')
    s=s.replace('</b><b>','')
    return s
CH=re.compile(r'^[アイウエオ]　')
def mon_html(rows):
    paras=[]; choices=[]
    for r in rows:
        segs=[sup(h) for h in r['h']]
        if len(segs)>1 or CH.match(re.sub('<[^>]+>','',segs[0])):
            for sg in segs:
                parts=re.split(r'　(?=[イウエオ]　)',sg)
                choices+=parts
            continue
        t=segs[0]
        if choices:  # text after choices continues last choice (wrapped)
            choices[-1]+=t; continue
        if t.startswith('問　') or not paras: paras.append(t)
        else: paras[-1]+=t
    h=''.join(f'<p>{p}</p>' for p in paras)
    if choices:
        short=max(len(re.sub('<[^>]+>','',c)) for c in choices)<=20
        h+=f'<div class="chs {"two" if short else "one"}">'+''.join(f'<div>{c}</div>' for c in choices)+'</div>'
    return h
CSS=open(os.path.join(HERE,'style.css')).read()
parts=[]
intro=[sup(x) for x in D['intro']]
if os.environ.get('NOINTRO'):
    parts.append(f'<div class="cover nointro"><div class="tag">中3 理科</div><h1>{YEAR}入試 理科 くわしい解説（大問1〜5）</h1></div>')
else:
    parts.append(f'''<div class="cover"><div class="tag">中3 理科</div><h1>{YEAR}入試 理科 くわしい解説（大問1〜5）</h1>
<p>このプリントだけで勉強できるように、<b>入試の問題をそのままのせて</b>あります。<br>① 問題を読む → ② 「聞かれていること」で何を答えるかをつかみ、自分で解く → ③ 「図で見る」で考え方を目で確かめる → ④ 答え・ステップ・関連する語句を赤シートでかくして言えるようにする。</p>
<p class="leg"><b class="r">赤字</b>＝答え・大事な語（赤シートでかくす）　<span class="mk">黄色</span>＝注目するところ　<b class="g">緑のわく</b>＝図で見る</p></div>''')
cursec=None
for i,q in enumerate(D['Q']):
    o=OV.get(str(i),{})
    q={**q,**{k:v for k,v in o.items() if not k.startswith('_')}}
    if q['sec']!=cursec:
        cursec=q['sec']
        sech=f'<h2 class="sec">{html.escape(cursec)}</h2>'
        newsec=True
    else: newsec=False
    imgs=''
    big=''
    if q.get('mon_table'):
        mb=q['mon_box']; p=crop(q['mon_page'],[mb[0]+2,mb[1]+16,mb[2]-2,mb[3]-2],f'q{i}_mb',dpi=220)
        big=f'<img class="bigfig" src="{b64(p)}" style="max-height:{300*float(o.get("_mscale",1)):.0f}pt">'
        mon=''
    else:
      for j,im in enumerate(q['imgs']):
        bb=im['bb']; w=bb[2]-bb[0]
        p=crop(q['mon_page'],bb,f'q{i}_m{j}',dpi=250)
        if w>300:
            big+=f'<img class="bigfig" src="{b64(p)}" style="width:{min(w*1.12,505)*float(o.get("_mscale",1)):.0f}pt;max-height:{300*float(o.get("_mscale",1)):.0f}pt">'; continue
        dw=max(110,min(200,w*1.9)) if len(q["imgs"])==1 else max(100,min(230,w*1.5))
        imgs+=f'<img src="{b64(p)}" style="width:{dw:.0f}pt">'
      mon=q.get('mon_html') or mon_html(q['mon'])
    sc=f'<p class="scene">{q["scene"]}</p>' if q.get('scene') else ''
    monbox=f'<div class="mon"><span class="chip gray">問題</span>{sc}{"<div class=figs>"+imgs+"</div>" if imgs else ""}{mon}{big}</div>'
    zus=''
    for j,z in enumerate(q['zu']):
        r=zu_content_rect(z['page'],z['r'])
        p=crop(z['page'],r,f'q{i}_z{j}',dpi=200)
        w=r.width*float(o.get('_zscale',ZS)); w=min(w,505)
        zt=(q.get('zt') or [''])[j] if j < len(q.get('zt') or []) else ''
        zus+=f'<div class="zu"><div class="zl">図で見る<span class="ztt">{html.escape(zt)}</span></div><img src="{b64(p)}" style="width:{w:.0f}pt"></div>'
    steps=''.join(f'<div class="st"><span class="chip navy">ステップ{k+1}</span><div>{sup(s)}</div></div>' for k,s in enumerate([s for s in q['steps'] if s.strip()]))
    if '_steps_html' in o: steps=o['_steps_html']
    toki=f'<div class="toki"><span class="chip navy">解き方</span>{sup(q["toki"])}</div>' if q['toki'] else ''
    row=f'''<div class="arow"><div class="al"><div class="ans"><span class="chip red">答え</span><span class="at">{sup(q["ans"])}</span></div>{toki}{steps}</div>
<div class="ar"><div class="goku"><div class="gl">関連する語句</div>{sup(q["goku"])}</div><div class="machi"><div class="ml">間違えやすい！</div>{sup(q["machi"])}</div></div></div>'''
    head=f'<div class="bar"><span class="dai">{q["dai"]}</span><span class="tt">{html.escape(q["title"])}</span><span class="pt">{q["pts"]}</span></div>'
    kik=f'<div class="kik"><b class="kl">聞かれていること</b>{sup(q["kik"])}</div>'
    brk=' np' if (o.get('_np') or (newsec and i>0)) else ''
    parts.append(f'<div class="q{brk}">{sech if newsec else ""}{head}{monbox}{kik}{zus}{row}</div>')
title=f'{YEAR}入試 理科 くわしい解説（大問1〜5）'
doc=f'<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><title>{title}</title><style>{CSS}</style></head><body>'+'\n'.join(parts)+'</body></html>'
hp=os.path.join(HERE,f'r4l{YEAR}.html'); open(hp,'w').write(doc)
raw=os.path.join(HERE,f'r4l{YEAR}_raw.pdf')
subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer','--run-all-compositor-stages-before-draw','--virtual-time-budget=20000',f'--print-to-pdf={raw}','file://'+hp],check=True,capture_output=True)
d=fitz.open(raw); n=len(d)
font='/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
for k,p in enumerate(d):
    W,Hh=p.rect.width,p.rect.height
    p.draw_line((40,Hh-38),(W-40,Hh-38),color=(.79,.83,.85),width=.8)
    p.insert_text((40,Hh-26),f'中3 理科　{YEAR}入試 くわしい解説',fontsize=8,fontfile=font,fontname='ipag',color=(.35,.4,.44))
    s='学習空間　深谷上柴教室'; p.insert_text((W/2-46,Hh-26),s,fontsize=9,fontfile=font,fontname='ipag',color=(.12,.3,.47))
    ps=f'{k+1} / {n}'; p.insert_text((W-40-len(ps)*4.5,Hh-26),ps,fontsize=9,fontfile=font,fontname='ipag',color=(.35,.4,.44))
    p.insert_text((40,Hh-14),'© 2026 学習空間　深谷上柴教室　無断転載・複製・配布を禁じます　※入試問題の著作権は出題者・原著作者にあります。',fontsize=6.5,fontfile=font,fontname='ipag',color=(.45,.45,.45))
d.subset_fonts(); out=os.path.join(HERE,OUTN+'.pdf'); d.save(out,garbage=3,deflate=True)
print(out,n)
