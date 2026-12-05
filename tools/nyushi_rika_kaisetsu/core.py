# 理科 入試くわしい解説 生成コア（HTML → Chrome PDF → フッター押印）
import os, subprocess, base64, html as H
HERE = os.path.dirname(os.path.abspath(__file__))

CSS = r"""
@import url('font/400.css');
@import url('font/700.css');
@page{size:A4;margin:14mm 16mm 16mm 16mm}
*{box-sizing:border-box}
body{font-family:'BIZ UDPGothic','IPAPGothic','IPAGothic',sans-serif;color:#1b2533;font-size:12pt;line-height:1.55;margin:0}
.q{break-inside:avoid;page-break-inside:avoid;padding-top:2mm;margin-bottom:7mm}
.q.np{break-before:page}
.split{break-inside:auto;page-break-inside:auto}
.run{font-size:10.5pt;color:#5a6570;margin:0}
h1{font-size:21pt;margin:0 0 1mm;font-weight:700}
h2{font-size:18pt;margin:0;font-weight:700;line-height:1.3}
.meta{font-size:10pt;color:#5a6570;margin:1mm 0 2mm;padding-bottom:2mm;border-bottom:1.2pt solid #c9d3d8}
h3{font-size:14pt;color:#1d6b63;margin:3.5mm 0 1mm;font-weight:700}
p{margin:0 0 1.2mm}
.f{font-size:17pt;margin:1.5mm 0 1.5mm 4mm;line-height:1.5}
.f small{font-size:11pt;color:#5a6570}
.ans{background:#e9f1f0;border-radius:2mm;padding:2.2mm 4mm;font-size:14pt;margin:3mm 0 2mm;font-weight:700}
.ans .lab{font-weight:400;margin-right:4mm}
.note{color:#a3372a;margin:2mm 0 1mm}
.note b{margin-right:2mm}
.mk{background:#fff4b0;padding:0 .5mm}
.kk{border-top:1pt dashed #9aa6ad;margin-top:3mm;padding-top:1.5mm}
.kk .qq{font-weight:700}
.kk .aa{font-size:10pt;color:#5a6570;margin-top:4mm}
.mem{border-left:2.5pt solid #1d6b63;padding:.5mm 0 .5mm 3mm;margin:2mm 0}
table.t{border-collapse:collapse;margin:1.5mm 0 2mm;font-size:11.5pt}
table.t th,table.t td{border:.8pt solid #7d8a92;padding:1mm 2.5mm;text-align:center}
table.tl td{text-align:left}
table.t th{background:#f1f4f5;font-weight:700}
.fig{text-align:center;margin:2mm 0}
.fig img{max-width:100%}
.fig .cap{font-size:10pt;color:#5a6570}
.row{display:flex;gap:6mm;align-items:flex-start}
.row>div{flex:1}
ol.st{margin:0;padding-left:6mm} ol.st li{margin-bottom:.8mm}
.src{font-size:10pt;color:#5a6570}
.ch{font-size:11.5pt;margin:1mm 0 1mm 2mm}
.mk2{}
.cover h1{font-size:22pt}
.cover .box{border:1pt solid #c9d3d8;border-radius:2mm;padding:3mm 5mm;margin:4mm 0}
.big{font-size:13pt}
.red{color:#a3372a;font-weight:700}
svg text{font-family:'BIZ UDPGothic','IPAPGothic','IPAGothic',sans-serif}
.dai{font-size:13pt;font-weight:700;color:#1d6b63;margin:0 0 1mm}
"""

def esc(s): return H.escape(s)

def img(path, w='80%', cap=''):
    with open(path,'rb') as f: b=base64.b64encode(f.read()).decode()
    ext = 'png' if path.endswith('png') else 'jpeg'
    c = f'<div class="cap">{cap}</div>' if cap else ''
    return f'<div class="fig"><img style="width:{w}" src="data:image/{ext};base64,{b}">{c}</div>'

def Q(dai, mon, pts, title, body, np=False, run=''):
    cls = 'q np' if np else 'q'
    r = f'<p class="run">{run}</p>' if run else ''
    return f'<section class="{cls}">{r}<h2>{title}</h2><div class="meta">大問{dai}　{mon}（{pts}点）</div>{body}</section>'

def h3(t): return f'<h3>{t}</h3>'
def ans(t, lab='答え'): return f'<div class="ans"><span class="lab">{lab}</span>{t}</div>'
def note(t, lab='注意'): return f'<p class="note"><b>{lab}</b>{t}</p>'
def mem(t): return f'<div class="mem">{t}</div>'
def kk(q, a): return f'<div class="kk"><span class="qq">確認問題</span>　{q}<div class="aa">確認問題の答え：{a}</div></div>'
def f(t): return f'<div class="f">{t}</div>'

def build(name, title, parts, outdir, footer_left):
    htmlp = os.path.join(HERE, name + '.html')
    doc = f'<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><title>{esc(title)}</title><style>{CSS}</style></head><body>' + '\n'.join(parts) + '</body></html>'
    open(htmlp, 'w').write(doc)
    raw = os.path.join(HERE, name + '_raw.pdf')
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer',
                    '--run-all-compositor-stages-before-draw','--virtual-time-budget=20000',
                    f'--print-to-pdf={raw}', 'file://' + htmlp], check=True, capture_output=True)
    import fitz
    d = fitz.open(raw); n = len(d)
    font = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
    for i, p in enumerate(d):
        W, Hh = p.rect.width, p.rect.height
        p.draw_line((45, Hh-34), (W-45, Hh-34), color=(.79,.83,.85), width=.8)
        p.insert_text((45, Hh-21), footer_left, fontsize=8, fontfile=font, fontname='ipag', color=(.35,.4,.44))
        s = '学習空間　深谷上柴教室'
        p.insert_text((W/2-45, Hh-21), s, fontsize=8.5, fontfile=font, fontname='ipag', color=(.2,.25,.3))
        ps = f'{i+1} / {n}'
        p.insert_text((W-45-len(ps)*4.4, Hh-21), ps, fontsize=8.5, fontfile=font, fontname='ipag', color=(.35,.4,.44))
    out = os.path.join(outdir, name + '.pdf')
    d.subset_fonts()
    d.save(out, garbage=3, deflate=True)
    return out, n
