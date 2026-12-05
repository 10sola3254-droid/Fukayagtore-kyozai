# -*- coding: utf-8 -*-
"""公立入試 社会 くわしい解説（図に書きこむ版）：理科r8の見た目に合わせる。WeasyPrint。
問題の画像（問題PDFから切り出し）の上に、マーカー・囲み・吹き出し・計算を重ねる。座標はすべて問題PDFのpt。"""
import os, re, html, fitz
from weasyprint import HTML
HERE=os.path.dirname(os.path.abspath(__file__))
FONT='/tmp/fonts'
IMGDIR=os.path.join(HERE,'imgs2'); os.makedirs(IMGDIR,exist_ok=True)
NAVY='#173B54'; RED='#C62828'; BLUE='#1565C0'; GREEN='#2E7D32'
MM=0.3528

CSS=f"""
@font-face {{ font-family:'BIZ'; src:url('file://{FONT}/BIZUDPGothic-400.ttf'); font-weight:400; }}
@font-face {{ font-family:'BIZ'; src:url('file://{FONT}/BIZUDPGothic-700.ttf'); font-weight:700; }}
@page {{ size:A4; margin:12mm 14mm 13mm 14mm;
  @bottom-left {{ content:'中3 社会　YEAR入試 くわしい解説　　学習空間　深谷上柴教室'; font-family:'BIZ'; font-size:8pt; color:#666; }}
  @bottom-right {{ content: counter(page) ' / ' counter(pages); font-family:'BIZ'; font-size:8pt; color:#666; }} }}
html {{ font-family:'BIZ','IPAPGothic'; font-size:11.5pt; line-height:1.5; color:#1b2533; }}
body {{ margin:0; }}
section.q {{ break-before:page; }}
section.q.first {{ break-before:auto; }}
.title {{ font-size:19pt; font-weight:700; margin:0 0 3mm; color:{NAVY}; }}
.hd {{ background:{NAVY}; color:#fff; font-weight:700; font-size:13pt; padding:1.6mm 3mm; border-radius:1mm; bookmark-level:1; }}
.hd .tg {{ background:#fff; color:{NAVY}; font-size:9.5pt; padding:0 1.5mm; border-radius:.8mm; margin-right:2mm; }}
.hd .pt {{ float:right; font-size:10pt; font-weight:400; }}
.prob {{ border:0.8pt solid #b8c2c8; background:#f6f8f9; border-radius:1.5mm; padding:1.5mm 2mm; margin:2mm 0; }}
.prob .lab {{ display:inline-block; background:#7d8a92; color:#fff; font-size:8.5pt; padding:0 1.5mm; border-radius:.8mm; }}
.cv {{ position:relative; margin:1.2mm auto 0.5mm; background:#fff; }}
.cv img {{ position:absolute; left:0; top:0; }}
.cv svg {{ position:absolute; left:0; top:0; }}
.co {{ position:absolute; background:#fff; border:1.1pt solid {RED}; border-radius:1.2mm; padding:0.6mm 1.4mm; font-size:10pt; line-height:1.35; color:#1b2533; }}
.co.b {{ border-color:{BLUE}; }} .co.g {{ border-color:{GREEN}; }}
.co b {{ color:{RED}; }} .co.b b {{ color:{BLUE}; }} .co.g b {{ color:{GREEN}; }}
.co .calc {{ font-size:10.5pt; font-weight:700; }}
.am {{ position:absolute; color:{RED}; font-weight:700; font-size:13pt; }}
.ask {{ border-left:3pt solid #E0A100; background:#fff8e1; padding:1.2mm 3mm; margin:2mm 0; font-size:11.5pt; }}
.ask b.l {{ color:#B26A00; margin-right:2mm; }}
.row {{ display:flex; gap:4mm; align-items:flex-start; margin-top:1mm; }}
.row > .l {{ flex:1.25; }} .row > .r {{ flex:1; }}
.ans {{ border:1.3pt solid {RED}; border-radius:1.2mm; padding:1.2mm 3mm; font-size:13.5pt; font-weight:700; color:{RED}; margin-bottom:1.5mm; }}
.ans .t {{ background:{RED}; color:#fff; font-size:9pt; padding:0.2mm 1.5mm; border-radius:.8mm; margin-right:2mm; vertical-align:2px; }}
.ans.long {{ font-size:12pt; }}
.st {{ margin:0.8mm 0; font-size:11pt; }}
.st .t {{ background:{NAVY}; color:#fff; font-size:8.5pt; padding:0.2mm 1.5mm; border-radius:.8mm; margin-right:1.5mm; vertical-align:1px; }}
.kw {{ border:0.8pt solid #8fbf96; background:#f1f8f2; border-radius:1.2mm; padding:1.2mm 2.5mm; font-size:10.5pt; margin-bottom:1.5mm; }}
.kw .c {{ color:{GREEN}; font-weight:700; font-size:10pt; }}
.ms {{ border:0.8pt solid #e2c56a; background:#fffbea; border-radius:1.2mm; padding:1.2mm 2.5mm; font-size:10.5pt; }}
.ms .c {{ color:#B26A00; font-weight:700; font-size:10pt; }}
.red {{ color:{RED}; font-weight:700; }}
mark {{ background:#fff3a8; padding:0 .4mm; }}
.fr {{ display:inline-block; vertical-align:middle; text-align:center; margin:0 .6mm; line-height:1.15; }}
.fr .n {{ display:block; border-bottom:0.7pt solid currentColor; padding:0 .5mm; }}
.fr .d {{ display:block; padding:0 .5mm; }}
"""

def md(s):
    s=html.escape(s)
    s=re.sub(r'==(.+?)==',r'<mark>\1</mark>',s)
    s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s)
    s=re.sub(r'\[\[(.+?)\]\]',r'<span class="red">\1</span>',s)
    s=re.sub(r'\{\{(.+?)/(.+?)\}\}',r'<span class="fr"><span class="n">\1</span><span class="d">\2</span></span>',s)
    return s.replace('\n','<br>')

_docs={}
def doc(pdf):
    if pdf not in _docs: _docs[pdf]=fitz.open(pdf)
    return _docs[pdf]

def find(pdf,page,text,idx=0,within=None):
    p=doc(pdf)[page-1]
    rs=p.search_for(text)
    if not rs and 'nyushi-2024-shakai' in pdf:
        from ocrfind import ofind
        rs=[fitz.Rect(*r) for r in ofind(page,text)]
    if within: rs=[r for r in rs if r.y0>=within[0]-2 and r.y1<=within[1]+2]
    if not rs: raise ValueError(f'not found p{page}: {text}')
    return rs[idx] if idx!='all' else rs

def panel(pdf, spec, year):
    """spec: dict(p=page, y=(y0,y1), x=(x0,x1), w=mm, pad=(right_pt,bottom_pt), a=[annotations])"""
    page=spec['p']; y0,y1=spec['y']; x0,x1=spec.get('x',(40,560)); w=spec.get('w',178)
    padr,padb=spec.get('pad',(0,0))
    pg=doc(pdf)[page-1]
    pix=pg.get_pixmap(dpi=200,clip=fitz.Rect(x0,y0,x1,y1),colorspace=fitz.csGRAY)
    name=f'{year}-p{page}-{int(y0)}-{int(y1)}-{int(x0)}-{int(x1)}.png'
    path=os.path.join(IMGDIR,name); pix.save(path)
    W=(x1-x0)+padr; Hh=(y1-y0)+padb
    s=w/(W*MM)          # 表示倍率
    def X(v): return (v-x0)*s*MM
    def Y(v): return (v-y0)*s*MM
    svg=[]; divs=[]
    for a in spec.get('a',[]):
        k=a[0]
        if k in ('hl','ok','ng','bx'):
            if isinstance(a[1],str):
                idx=a[2] if len(a)>2 else 0
                try: rs=find(pdf,page,a[1],idx,(y0,y1))
                except ValueError as e:
                    print('WARN',e); continue
                rs=rs if isinstance(rs,list) else [rs]
            else:
                rs=[fitz.Rect(*a[1])]
            for r in rs:
                if k=='hl':
                    svg.append(f'<rect x="{X(r.x0)-.3:.2f}" y="{Y(r.y0)-.2:.2f}" width="{(r.x1-r.x0)*s*MM+.6:.2f}" height="{(r.y1-r.y0)*s*MM+.4:.2f}" fill="#ffe94d" fill-opacity="0.45"/>')
                elif k=='bx':
                    col=a[3] if len(a)>3 else RED
                    svg.append(f'<rect x="{X(r.x0)-.8:.2f}" y="{Y(r.y0)-.8:.2f}" width="{(r.x1-r.x0)*s*MM+1.6:.2f}" height="{(r.y1-r.y0)*s*MM+1.6:.2f}" fill="none" stroke="{col}" stroke-width="0.5" rx="0.8"/>')
                elif k=='ok':
                    cx=X((r.x0+r.x1)/2); cy=Y((r.y0+r.y1)/2); rx=(r.x1-r.x0)*s*MM/2+1.6; ry=(r.y1-r.y0)*s*MM/2+1.2
                    svg.append(f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="{rx:.2f}" ry="{ry:.2f}" fill="none" stroke="{RED}" stroke-width="0.55"/>')
                elif k=='ng':
                    yy=Y((r.y0+r.y1)/2)
                    svg.append(f'<line x1="{X(r.x0):.2f}" y1="{yy:.2f}" x2="{X(r.x1):.2f}" y2="{yy:.2f}" stroke="{BLUE}" stroke-width="0.45"/>')
        elif k=='circ':
            _,cx,cy,rr=a[:4]; col=a[4] if len(a)>4 else RED
            svg.append(f'<circle cx="{X(cx):.2f}" cy="{Y(cy):.2f}" r="{rr*s*MM:.2f}" fill="none" stroke="{col}" stroke-width="0.55"/>')
        elif k=='rect':
            _,rx0,ry0,rx1,ry1=a[:5]; col=a[5] if len(a)>5 else RED
            fill='#ffe94d' if col=='y' else 'none'; op='0.4' if col=='y' else '1'
            stc='none' if col=='y' else col
            svg.append(f'<rect x="{X(rx0):.2f}" y="{Y(ry0):.2f}" width="{(rx1-rx0)*s*MM:.2f}" height="{(ry1-ry0)*s*MM:.2f}" fill="{fill}" fill-opacity="{op}" stroke="{stc}" stroke-width="0.55" rx="0.8"/>')
        elif k=='line':
            _,lx0,ly0,lx1,ly1=a[:5]; col=a[5] if len(a)>5 else RED
            svg.append(f'<line x1="{X(lx0):.2f}" y1="{Y(ly0):.2f}" x2="{X(lx1):.2f}" y2="{Y(ly1):.2f}" stroke="{col}" stroke-width="0.5" stroke-dasharray="1.2,0.8"/>')
        elif k=='call':
            # ('call', x, y, w, text, [ax, ay], [color])  x,y=吹き出し左上（pt）, w=幅（pt）
            _,cx,cy,cw,txt=a[:5]; tgt=a[5] if len(a)>5 and a[5] else None; col=a[6] if len(a)>6 else ''
            if isinstance(tgt,str): col,tgt=tgt,None
            if tgt:
                # 線は吹き出しの左上付近から（矢印）
                tx,ty=X(tgt[0]),Y(tgt[1])
                L=X(cx); R=X(cx)+cw*s*MM
                sx=min(max(tx,L+2),R-2)
                sy=Y(cy) if ty<Y(cy) else Y(cy)+5   # 上の対象には上辺から
                if tx<L-3 and abs(ty-Y(cy))<12: sx,sy=L,min(max(ty,Y(cy)+1),Y(cy)+5)
                if tx>R+3 and abs(ty-Y(cy))<12: sx,sy=R,min(max(ty,Y(cy)+1),Y(cy)+5)
                c={'b':BLUE,'g':GREEN}.get(col,RED)
                svg.append(f'<line x1="{sx:.2f}" y1="{sy:.2f}" x2="{tx:.2f}" y2="{ty:.2f}" stroke="{c}" stroke-width="0.45"/><circle cx="{tx:.2f}" cy="{ty:.2f}" r="0.7" fill="{c}"/>')
            divs.append(f'<div class="co {col}" style="left:{X(cx):.2f}mm;top:{Y(cy):.2f}mm;width:{cw*s*MM:.2f}mm">{md(txt)}</div>')
        elif k=='am':
            _,ax,ay,txt=a[:4]
            divs.append(f'<div class="am" style="left:{X(ax):.2f}mm;top:{Y(ay):.2f}mm">{md(txt)}</div>')
    if os.environ.get('GRID'):
        for gx in range(int(x0)//25*25+25,int(x1+padr),25):
            svg.append(f'<line x1="{X(gx):.2f}" y1="0" x2="{X(gx):.2f}" y2="{Hh*s*MM:.2f}" stroke="#39f" stroke-width="{0.25 if gx%50==0 else 0.1}"/><text x="{X(gx)+.3:.2f}" y="2" font-size="1.8" fill="#00f">{gx}</text>')
        for gy in range(int(y0)//25*25+25,int(y1+padb),25):
            svg.append(f'<line x1="0" y1="{Y(gy):.2f}" x2="{W*s*MM:.2f}" y2="{Y(gy):.2f}" stroke="#f55" stroke-width="{0.25 if gy%50==0 else 0.1}"/><text x=".3" y="{Y(gy)-.3:.2f}" font-size="1.8" fill="#d00">{gy}</text>')
    Wmm=W*s*MM; Hmm=Hh*s*MM
    iw=(x1-x0)*s*MM; ih=(y1-y0)*s*MM
    return (f'<div class="cv" style="width:{Wmm:.2f}mm;height:{Hmm:.2f}mm">'
            f'<img src="file://{path}" style="width:{iw:.2f}mm;height:{ih:.2f}mm">'
            f'<svg width="{Wmm:.2f}mm" height="{Hmm:.2f}mm" viewBox="0 0 {Wmm:.2f} {Hmm:.2f}">{"".join(svg)}</svg>'
            + ''.join(divs) + '</div>')

def render_q(q, pdf, year, first=False):
    o=[f'<section class="q{" first" if first else ""}">']
    o.append(f'<div class="hd"><span class="tg">{q["dai"]}</span>{q["mon"]}　{md(q["title"])}<span class="pt">{q["pts"]}点</span></div>')
    o.append('<div class="prob"><span class="lab">問題</span>')
    for sp in q['panels']: o.append(panel(pdf,sp,year))
    o.append('</div>')
    o.append(f'<div class="ask"><b class="l">聞かれていること</b>{md(q["ask"])}</div>')
    cls='ans long' if len(q['ans'])>28 else 'ans'
    left=[f'<div class="{cls}"><span class="t">{q.get("alab","答え")}</span>{md(q["ans"])}</div>']
    for i,s_ in enumerate(q.get('steps',[])):
        lab='解き方' if i==0 and q.get('how') is None else f'ステップ{i+1}'
        left.append(f'<div class="st"><span class="t">{lab}</span>{md(s_)}</div>')
    right=[]
    if q.get('kw'): right.append(f'<div class="kw"><div class="c">関連する語句</div>{md(q["kw"])}</div>')
    if q.get('miss'): right.append(f'<div class="ms"><div class="c">間違えやすい！</div>{md(q["miss"])}</div>')
    o.append(f'<div class="row"><div class="l">{"".join(left)}</div><div class="r">{"".join(right)}</div></div>')
    o.append('</section>')
    return '\n'.join(o)

def build(year, pdf, qs, out):
    body=f'<div class="title">{year}入試 社会 くわしい解説（大問1〜6）</div>'
    body+='\n'.join(render_q(q,pdf,year,first=(i==0)) for i,q in enumerate(qs))
    d=HTML(string=f'<html lang="ja"><head><meta charset="utf-8"><style>{CSS.replace("YEAR",str(year))}</style></head><body>{body}</body></html>').render()
    starts=[]
    for i,pg in enumerate(d.pages):
        for b in pg.bookmarks: starts.append((i,b[1]))
    d.write_pdf(out)
    info=[]
    for j,(i,lab) in enumerate(starts):
        nxt=starts[j+1][0] if j+1<len(starts) else len(d.pages)
        info.append((lab,nxt-i))
    return len(d.pages),info
