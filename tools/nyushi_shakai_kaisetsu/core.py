# -*- coding: utf-8 -*-
"""公立入試 社会 くわしい解説（改善版）生成：WeasyPrint"""
import os, re, html, fitz
from weasyprint import HTML
HERE=os.path.dirname(os.path.abspath(__file__))
FONT='/tmp/fonts'
IMGDIR=os.path.join(HERE,'imgs')
os.makedirs(IMGDIR,exist_ok=True)
NAVY='#173B54'; TEAL='#1F6E79'

CSS=f"""
@font-face {{ font-family:'BIZ'; src:url('file://{FONT}/BIZUDPGothic-400.ttf'); font-weight:400; }}
@font-face {{ font-family:'BIZ'; src:url('file://{FONT}/BIZUDPGothic-700.ttf'); font-weight:700; }}
@page {{ size:A4; margin:0 16mm 14mm 16mm;
  @bottom-left {{ content:'学習空間　深谷上柴教室　｜　YEAR年度 埼玉県公立入試　社会 くわしい解説（改善版）'; font-family:'BIZ'; font-size:8pt; color:#666; }}
  @bottom-right {{ content: counter(page) ' / ' counter(pages); font-family:'BIZ'; font-size:8pt; color:#666; }}
  @footnote {{ border-top:0.6pt solid #b8c7cc; padding-top:1.5mm; margin-top:3mm; }} }}
html {{ font-family:'BIZ','IPAPGothic'; font-size:12pt; line-height:1.5; color:#1b1b1b; }}
body {{ margin:0; }}
.yr {{ string-set: yr content(); display:none; }}
section.q {{ break-before:page; }}
.band {{ background:{NAVY}; color:#fff; margin:0 -16mm; padding:5mm 16mm 4mm; }}
.band .s {{ font-size:9.5pt; opacity:.9; }}
.band h1 {{ font-size:20pt; margin:1mm 0 0; font-weight:700; line-height:1.3; bookmark-level:1; }}
.meta {{ font-size:9.5pt; color:#555; margin-top:2.5mm; }}
.meta .k {{ display:inline-block; border:0.7pt solid {TEAL}; color:{TEAL}; border-radius:1mm; padding:0 1.6mm; margin-left:1.5mm; font-size:9pt; }}
.goal {{ color:{TEAL}; font-weight:700; border-bottom:0.7pt solid #b8c7cc; padding:1mm 0 1.5mm; font-size:12pt; }}
h2 {{ bookmark-level:none; color:{TEAL}; font-size:13pt; margin:2.4mm 0 0.6mm; font-weight:700; break-after:avoid; }}
h2 .n {{ display:inline-block; min-width:5mm; }}
p {{ margin:0.6mm 0; }}
.orig {{ border:0.8pt solid #aab; border-radius:1.5mm; padding:1.5mm 2mm 1mm; margin:2.5mm 0 1mm; }}
.orig .cap {{ font-size:9pt; color:#555; font-weight:700; }}
.orig img {{ display:block; width:100%; margin:0.8mm 0; }}
.fig {{ text-align:center; margin:1.5mm 0; }}
.fig img {{ max-width:100%; }}
table.t {{ border-collapse:collapse; width:100%; margin:1.5mm 0; font-size:11.5pt; break-inside:avoid; }}
table.t th {{ background:#e3edf0; font-weight:700; text-align:left; }}
table.t th, table.t td {{ border:0.7pt solid #b8c7cc; padding:1.2mm 2mm; vertical-align:top; }}
table.t td.c, table.t th.c {{ text-align:center; }}
.ans {{ background:#e8f2f3; border-radius:2mm; padding:2.2mm 4mm; margin:3mm 0 1mm; break-inside:avoid; }}
.ans .c {{ font-size:9.5pt; color:{TEAL}; font-weight:700; }}
.ans .a {{ font-size:14pt; font-weight:700; color:#B00020; }}
.ans .a.long {{ font-size:12.5pt; }}
.miss {{ border-left:3pt solid #9aa9ad; padding:0.5mm 0 0.5mm 3mm; margin:2mm 0; break-inside:avoid; }}
.miss b.h {{ color:#444; }}
.fact {{ font-weight:700; }}
.tag {{ display:inline-block; font-size:9pt; border-radius:1mm; padding:0 1.4mm; margin-right:1mm; color:#fff; vertical-align:1px; }}
.tag.f {{ background:{NAVY}; }} .tag.r {{ background:#6b7a80; }}
.ok {{ font-weight:700; color:{NAVY}; }} .ng {{ font-weight:700; color:#B00020; }}
mark {{ background:#fff3a8; padding:0 0.5mm; }}
.chk {{ margin-top:3mm; break-inside:avoid; }}
.chk h2 {{ margin-top:0; }}
.ca {{ margin-top:4mm; border-top:0.6pt dashed #b8c7cc; padding-top:1.2mm; font-size:10pt; color:#444; }}
.fn {{ float:footnote; font-size:10pt; color:#333; }}
::footnote-call {{ content:''; }}
::footnote-marker {{ content:''; }}
.small {{ font-size:10pt; color:#555; }}
.flow {{ display:flex; align-items:center; gap:2mm; margin:1.5mm 0; flex-wrap:wrap; }}
.flow .b {{ border:0.8pt solid {TEAL}; border-radius:1.5mm; padding:1mm 2.5mm; font-size:11.5pt; }}
.flow .b.e {{ border-width:1.6pt; font-weight:700; }}
.flow .ar {{ color:{TEAL}; font-weight:700; }}
.cover h1 {{ font-size:22pt; }}
.toc td, .toc th {{ padding:0.5mm 2mm !important; font-size:10.5pt; }} table.toc {{ break-inside:auto; }}
ul {{ margin:0.5mm 0 0.5mm 5mm; padding:0; }} li {{ margin:0.3mm 0; }}
"""

def crop(pdf, page, y0, y1, x0=38, x1=560, dpi=220, name=None):
    d=fitz.open(pdf); p=d[page-1]
    r=fitz.Rect(x0,y0,x1,y1)
    pix=p.get_pixmap(dpi=dpi, clip=r, colorspace=fitz.csGRAY)
    name=name or f"{os.path.basename(pdf)[:-4]}-p{page}-{int(y0)}-{int(y1)}-{int(x0)}.png"
    path=os.path.join(IMGDIR,name); pix.save(path)
    return path, (x1-x0)

def md(s):
    """**太字** ==マーカー== [事]/[推] タグ、改行"""
    s=html.escape(s)
    s=re.sub(r'==(.+?)==',r'<mark>\1</mark>',s)
    s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s)
    s=s.replace('[事]','<span class="tag f">資料の事実</span>').replace('[推]','<span class="tag r">知識で考える</span>')
    s=s.replace('[○]','<span class="ok">○</span>').replace('[×]','<span class="ng">×</span>')
    s=s.replace('\n','<br>')
    return s

def table(rows, head=True, center=()):
    h='<table class="t">'
    for i,r in enumerate(rows):
        tag='th' if (head and i==0) else 'td'
        h+='<tr>'+''.join(f'<{tag}{" class=c" if j in center else ""}>{md(str(c))}</{tag}>' for j,c in enumerate(r))+'</tr>'
    return h+'</table>'

def render_body(items, pdf):
    out=[]; n=0
    for it in items:
        k=it[0]
        if k=='h':
            n+=1; out.append(f'<h2><span class="n">{n}</span>　{md(it[1])}</h2>')
        elif k=='H': out.append(f'<h2>{md(it[1])}</h2>')
        elif k=='p': out.append(f'<p>{md(it[1])}</p>')
        elif k=='ul': out.append('<ul>'+''.join(f'<li>{md(x)}</li>' for x in it[1])+'</ul>')
        elif k=='t': out.append(table(it[1], center=it[2] if len(it)>2 else ()))
        elif k=='flow':
            parts=[]
            for j,b in enumerate(it[1]):
                if j: parts.append('<span class="ar">→</span>')
                parts.append(f'<span class="b{" e" if j==len(it[1])-1 else ""}">{md(b)}</span>')
            out.append('<div class="flow">'+''.join(parts)+'</div>')
        elif k=='fig':
            p_,y0,y1,x0,x1=it[1]; w=it[2] if len(it)>2 else 120
            path,_=crop(pdf,p_,y0,y1,x0,x1)
            cap=f'<div class="small">{md(it[3])}</div>' if len(it)>3 else ''
            out.append(f'<div class="fig"><img src="file://{path}" style="width:{w}mm">{cap}</div>')
        elif k=='miss': out.append(f'<div class="miss"><b class="h">間違えやすい点</b><br>{md(it[1])}</div>')
        elif k=='html': out.append(it[1])
    return '\n'.join(out)

def render_q(q, pdf, year):
    o=[f'<section class="q"><div class="band"><div class="s">高校入試 社会　/　{year}年度 埼玉県公立入試　くわしい解説</div><h1>{md(q["title"])}</h1></div>']
    o.append(f'<div class="meta">{q["no"]}<span class="k">{q["kind"]}</span></div>')
    o.append(f'<div class="goal">今日の目標　{md(q["goal"])}</div>')
    o.append(f'<h2>問題の要点</h2><p>{md(q["point"])}</p>')
    if q.get('choices'):
        o.append('<div style="margin-top:1mm;font-size:11pt">'+'<br>'.join(md(c) for c in q['choices'])+'</div>')
    o.append(render_body(q.get('body',[]),pdf))
    lab=q.get('alab','解答')
    cls='a long' if len(q['ans'])>30 else 'a'
    o.append(f'<div class="ans"><div class="c">{md(lab)}</div><div class="{cls}">{md(q["ans"])}</div></div>')
    o.append(render_body(q.get('after',[]),pdf))
    if q.get('miss'): o.append(f'<div class="miss"><b class="h">間違えやすい点</b><br>{md(q["miss"])}</div>')
    cq,ca=q['check']
    o.append(f'<div class="chk"><h2>自力で確認</h2><p>{md(cq)}</p><div class="ca">確認の答え：{md(ca)}</div></div>')
    o.append('</section>')
    return '\n'.join(o)

def cover(year, qs, intro):
    rows=''.join(f'<tr><td>{q["no"]}</td><td>{md(q["title"])}</td><td>{q["kind"]}</td></tr>' for q in qs)
    return f'''<section class="cover"><div class="band"><div class="s">学習空間　深谷上柴教室</div><h1>{year}年度 埼玉県公立高校入試<br>社会　くわしい解説（改善版）</h1></div>
<div style="margin-top:4mm">{intro}</div>
<h2>この解説の使い方</h2><ul>
<li>1問ずつページが分かれています。<b>元の問題</b>を見て、もう一度自分で答えを考えてから読み進めましょう。</li>
<li><span class="tag f">資料の事実</span>は資料に書いてあること、<span class="tag r">知識で考える</span>は知識を使って考えたことです。</li>
<li>ページの最後の<b>自力で確認</b>を解いてから、ページ下の答えで確かめましょう。答えは最後のページにもまとめてあります。</li>
<li>記述問題の解答例は一つの例です。採点基準は公表されていないため、「この形なら必ず満点」というものではありません。</li></ul>
<h2>もくじ</h2><table class="t toc"><tr><th>問題</th><th>学習テーマ</th><th>問題のタイプ</th></tr>{rows}</table></section>'''

def answers_page(qs):
    rows=''.join(f'<tr><td>{q["no"]}</td><td>{md(q["check"][0])}</td><td>{md(q["check"][1])}</td></tr>' for q in qs)
    return f'<section class="q"><div class="band"><div class="s">確認問題の解答</div><h1>「自力で確認」の答え一覧</h1></div><table class="t" style="font-size:10.5pt;break-inside:auto">{"<tr><th>問題</th><th>確認問題</th><th>答え</th></tr>"+rows}</table></section>'

def build(year, pdf, qs, out, intro=''):
    body=f'<div class="yr">{year}年度</div>'+cover(year,qs,intro)+'\n'.join(render_q(q,pdf,year) for q in qs)+answers_page(qs)
    doc=HTML(string=f'<html lang="ja"><head><meta charset="utf-8"><style>{CSS.replace("YEAR",str(year))}</style></head><body>{body}</body></html>').render()
    # 1問のページ数を調べる
    starts=[]
    for i,pg in enumerate(doc.pages):
        for b in pg.bookmarks:
            starts.append((i,b[1]))
    doc.write_pdf(out)
    info=[]
    for j,(i,lab) in enumerate(starts):
        nxt=starts[j+1][0] if j+1<len(starts) else len(doc.pages)
        info.append((lab,nxt-i))
    return len(doc.pages), info
