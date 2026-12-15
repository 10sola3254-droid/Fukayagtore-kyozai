# -*- coding: utf-8 -*-
"""公立入試 2021〜2023 くわしい解説（理科・社会）共通部品。
1問1ページ：大問の帯 → 問題（右に図） → 聞かれていること → 図で見る → 答え・解き方・ステップ（左）／関連する語句・間違えやすい（右）
2026 Gトレ理科（ひろ手直し版）の見た目に合わせる。"""
import os, subprocess, json, html as H
import pymupdf
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
NAVY = '#1F3A5F'; RED = '#C00000'; GREEN = '#2E7D32'; ORANGE = '#E08A00'

CSS = r'''
@page { size: A4; margin: 12mm 11mm 14mm 11mm; }
* { box-sizing: border-box; }
body { font-family: 'BIZ UDPGothic', sans-serif; font-size: 12.5pt; line-height: 1.6; color: #222; margin: 0; }
.q { page-break-after: always; break-after: page; }
.q:last-child { page-break-after: auto; }
.band { background: #1F3A5F; color: #fff; border-radius: 1.6mm; padding: 1.6mm 3mm; display: flex; align-items: center; font-weight: bold; font-size: 14pt; }
.band .dai { background: #fff; color: #1F3A5F; border-radius: 1mm; padding: 0 1.6mm; font-size: 10.5pt; margin-right: 2.5mm; }
.band .pt { margin-left: auto; font-size: 11pt; font-weight: normal; }
.mon { background: #F1F1F1; border: 1px solid #CFCFCF; border-radius: 1.5mm; padding: 2mm 3mm; margin-top: 3mm; display: flex; gap: 3mm; align-items: flex-start; }
.mon .tx { flex: 1; font-size: 11.5pt; line-height: 1.65; }
.mon .fg { flex: 0 0 auto; text-align: center; }
.tag { display: inline-block; background: #7F7F7F; color: #fff; font-size: 8.5pt; padding: 0 1.4mm; border-radius: 0.8mm; margin-bottom: 0.8mm; }
.kik { margin-top: 3mm; background: #FFF8E1; border-left: 2mm solid #E08A00; padding: 1.8mm 3mm; font-size: 12.5pt; }
.kik b.l { color: #C06000; margin-right: 3mm; }
.zu { margin-top: 3mm; border: 1.6px solid #2E7D32; border-radius: 1.6mm; padding: 1.6mm 3mm 2.4mm; }
.zu .l { color: #2E7D32; font-weight: bold; font-size: 11pt; }
.zu .c { text-align: center; }
.bot { display: flex; gap: 3mm; margin-top: 3mm; align-items: flex-start; }
.bot .L { flex: 1.25; } .bot .R { flex: 1; }
.ans { border: 1.8px solid #C00000; border-radius: 1.4mm; padding: 1.6mm 2.5mm; font-size: 15.5pt; font-weight: bold; color: #C00000; }
.ans .t { background: #C00000; color: #fff; font-size: 9.5pt; padding: 0.2mm 1.6mm; border-radius: 0.8mm; margin-right: 2.5mm; vertical-align: middle; }
.ans .s { font-size: 11.5pt; color: #333; font-weight: normal; display: block; margin-top: 0.6mm; }
.st { margin-top: 2mm; font-size: 12pt; display: flex; gap: 2mm; align-items: baseline; }
.st .t { flex: 0 0 auto; background: #1F3A5F; color: #fff; font-size: 8.5pt; padding: 0.2mm 1.6mm; border-radius: 0.8mm; }
.st .t.k { background: #2F5D8A; }
.go { border: 1.4px solid #2E7D32; background: #F3FAF3; border-radius: 1.4mm; padding: 1.6mm 2.5mm; font-size: 11pt; }
.go .h { color: #2E7D32; font-weight: bold; display: block; }
.mi { border: 1.4px solid #E08A00; background: #FFF6E8; border-radius: 1.4mm; padding: 1.6mm 2.5mm; font-size: 11pt; margin-top: 2.5mm; }
.mi .h { color: #C06000; font-weight: bold; display: block; }
.r { color: #C00000; font-weight: bold; } .g { color: #2E7D32; font-weight: bold; } .b { color: #1F5FA0; font-weight: bold; }
.mk { background: linear-gradient(transparent 45%, #FFF2A3 45%); }
table.t { border-collapse: collapse; margin: 1mm auto; font-size: 11.5pt; }
table.t th, table.t td { border: 1px solid #9AA7B4; padding: 0.8mm 2.2mm; text-align: center; }
table.t th { background: #E8EEF5; }
table.t td.hl, table.t th.hl { background: #FDE2E2; }
.f { font-size: 12.5pt; margin: 1mm 0 1mm 4mm; }
.cap { font-size: 8.5pt; color: #555; }
.fr { display: inline-flex; flex-direction: column; vertical-align: middle; text-align: center; margin: 0 0.6mm; line-height: 1.15; }
.fr > span:first-child { border-bottom: 1px solid currentColor; padding: 0 0.6mm; }
.row { display: flex; gap: 4mm; align-items: center; justify-content: center; }
.small { font-size: 10.5pt; }
.pm { margin: 1mm 0; }
.row2 { display: flex; gap: 3mm; align-items: flex-start; justify-content: center; }
.row2 > .fg { flex: 0 0 auto; }
'''

def esc(s): return H.escape(s)

FIGDIR = None
def setfig(d):
    global FIGDIR; FIGDIR = d; os.makedirs(d, exist_ok=True)

_docs = {}
def crop(pdf, page, rect, name, dpi=250, ext='png'):
    """pdf の page（1始まり）の rect（pt：x0,y0,x1,y1）を切り出して PNG（または JPEG）に。"""
    out = os.path.join(FIGDIR, name + '.' + ext)
    if not os.path.exists(out):
        if pdf not in _docs: _docs[pdf] = pymupdf.open(pdf)
        p = _docs[pdf][page - 1]
        pix = p.get_pixmap(dpi=dpi, clip=pymupdf.Rect(*rect))
        if ext == 'jpg': pix.save(out, jpg_quality=82)
        else: pix.save(out)
    return out

def img(path, w):
    return f'<img src="file://{path}" style="width:{w};display:block;margin:0 auto">'

def fig(path, w, cap=''):
    return f'<div class="fg">{img(path, w)}' + (f'<div class="cap">{cap}</div>' if cap else '') + '</div>'

def ann(path, w, marks, cap=''):
    """画像に印を重ねる。座標は画像の幅を1000とした値。
    marks: ('ar',x1,y1,x2,y2,色) 矢印 / ('tx',x,y,'文字',色,大きさ[,'s'=白ふち]) / ('bx',x,y,w,h,色) 枠 / ('ci',cx,cy,r,色) 丸 / ('ln',x1,y1,x2,y2,色[,点線])"""
    im = Image.open(path); W, Hh = im.size; vh = 1000 * Hh / W
    s = [f'<svg viewBox="0 0 1000 {vh:.0f}" style="width:{w};display:block;margin:0 auto" xmlns="http://www.w3.org/2000/svg">',
         '<defs>' + ''.join(f'<marker id="a{c[1:]}" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="{c}"/></marker>' for c in ('#C00000', '#1F5FA0', '#2E7D32', '#E08A00', '#7030A0')) + '</defs>',
         f'<image href="file://{path}" x="0" y="0" width="1000" height="{vh:.0f}"/>']
    for m in marks:
        k = m[0]
        if k == 'ar':
            _, x1, y1, x2, y2, c = m[:6]; sw = m[6] if len(m) > 6 else 7
            s.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}" marker-end="url(#a{c[1:]})"/>')
        elif k == 'ln':
            _, x1, y1, x2, y2, c = m[:6]; da = ' stroke-dasharray="14 9"' if len(m) > 6 and m[6] else ''
            s.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="6"{da}/>')
        elif k == 'tx':
            _, x, y, t, c, fs = m[:6]; anc = m[6] if len(m) > 6 else 'middle'
            for i, line in enumerate(t.split('\n')):
                yy = y + i * fs * 1.2
                s.append(f'<text x="{x}" y="{yy}" font-size="{fs}" font-weight="bold" fill="{c}" text-anchor="{anc}" stroke="#fff" stroke-width="{fs/5:.1f}" paint-order="stroke" font-family="BIZ UDPGothic">{esc(line)}</text>')
        elif k == 'bx':
            _, x, y, ww, hh, c = m[:6]
            s.append(f'<rect x="{x}" y="{y}" width="{ww}" height="{hh}" rx="10" fill="none" stroke="{c}" stroke-width="7"/>')
        elif k == 'ci':
            _, cx, cy, r, c = m[:5]
            s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{c}" stroke-width="7"/>')
        elif k == 'fill':
            _, x, y, ww, hh, c = m[:6]
            s.append(f'<rect x="{x}" y="{y}" width="{ww}" height="{hh}" fill="{c}" fill-opacity="0.28"/>')
    s.append('</svg>')
    return '<div class="fg">' + ''.join(s) + (f'<div class="cap">{cap}</div>' if cap else '') + '</div>'

def fr(a, b): return f'<span class="fr"><span>{a}</span><span>{b}</span></span>'

def Q(dai, toi, pt, title, mon, kik, zu, ans, steps, how='', goku='', miss='', monfig='', ans_sub=''):
    """1問1ページ。steps: [文字列]、how: 解き方の1行。"""
    o = [f'<section class="q"><div class="band"><span class="dai">大問{dai}</span>{toi}　{title}<span class="pt">{pt}</span></div>']
    o.append(f'<div class="mon"><div class="tx"><span class="tag">問題</span><br>{mon}</div>{monfig}</div>')
    o.append(f'<div class="kik"><b class="l">聞かれていること</b>{kik}</div>')
    if zu: o.append(f'<div class="zu"><div class="l">図で見る</div><div class="c">{zu}</div></div>')
    L = f'<div class="ans"><span class="t">答え</span>{ans}' + (f'<span class="s">{ans_sub}</span>' if ans_sub else '') + '</div>'
    if how: L += f'<div class="st"><span class="t k">解き方</span><span>{how}</span></div>'
    for i, s in enumerate(steps):
        L += f'<div class="st"><span class="t">ステップ{i+1}</span><span>{s}</span></div>'
    R = ''
    if goku: R += f'<div class="go"><span class="h">関連する語句</span>{goku}</div>'
    if miss: R += f'<div class="mi"><span class="h">間違えやすい！</span>{miss}</div>'
    o.append(f'<div class="bot"><div class="L">{L}</div><div class="R">{R}</div></div></section>')
    return ''.join(o)

RENDER_JS = r'''
const { chromium } = require('/opt/node-tools/node_modules/playwright');
(async () => {
  const [inp, out, title, subj] = process.argv.slice(2);
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox', '--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 711, height: 1000 } });
  await p.emulateMedia({ media: 'print' });
  await p.goto('file://' + inp, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  const over = await p.evaluate(() => { const lim = (297 - 26) * 96 / 25.4; return [...document.querySelectorAll('.q')].map((q, i) => [i + 1, Math.round(q.scrollHeight), q.querySelector('.band').innerText.slice(0, 30)]).filter(x => x[1] > lim); });
  console.log('OVER', JSON.stringify(over));
  const ftr = `<div style="font-family:'BIZ UDPGothic';font-size:7.5pt;width:100%;margin:0 11mm;color:#555;"><div style="display:flex;justify-content:space-between;border-top:0.8pt solid #1F3A5F;padding-top:0.8mm"><span>中3 ${subj}　${title}</span><b style="color:#1F3A5F">学習空間　深谷上柴教室</b><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div><div style="font-size:6.5pt;color:#888">© 2026 学習空間　深谷上柴教室　無断転載・複製・配布を禁じます　入試問題の著作権は出題者・原著作者にあります。</div></div>`;
  await p.pdf({ path: out, format: 'A4', printBackground: true, displayHeaderFooter: true, headerTemplate: '<div></div>', footerTemplate: ftr, margin: { top: '11mm', bottom: '15mm', left: '11mm', right: '11mm' } });
  await b.close();
})();
'''

def build(qs, out, title, subj):
    html = f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>' + ''.join(qs) + '</body></html>'
    hp = '/tmp/kq_' + os.path.basename(out) + '.html'
    open(hp, 'w').write(html)
    js = '/tmp/kq_render.js'; open(js, 'w').write(RENDER_JS)
    r = subprocess.run(['node', js, hp, out, title, subj], capture_output=True, text=True)
    print(r.stdout.strip(), r.stderr[-1500:])
    print('pages', len(pymupdf.open(out)), 'questions', len(qs))


# ---- 社会用：問題の画像に直接書きこむ（座標はページの pt） ----
def _wrap_len(s):
    return sum(1 if ord(ch) < 0x2000 else 2 for ch in s) / 2  # 全角=1

MINFS = 9.0
def annp(pdf, page, rect, name, w, marks, pad=(0, 0, 0, 0), dpi=200):
    """pdf の page（1始まり）の rect（pt）を切り出し、ページの pt 座標で印を重ねる。
    pad=(左,上,右,下) の pt ぶん、画像の外に白い余白（吹き出し用）をつくる。
    marks:
      ('ar',x1,y1,x2,y2,色[,太さ])  ('ln',x1,y1,x2,y2,色[,点線])  ('bx',x,y,w,h,色)  ('ci',cx,cy,r,色)
      ('hl',x,y,w,h)  黄色マーカー  ('fill',x,y,w,h,色)
      ('tx',x,y,'文字',色,大きさpt[,anchor])
      ('nb',x,y,w,'文字\\n2行目',色,大きさpt[,(tx,ty)])  吹き出し（白い箱＋色の枠。tx,ty へ線）
      ('ok',x,y[,r]) 赤い○   ('ng',x,y[,r]) 青い×"""
    path = crop(pdf, page, rect, name, dpi, 'jpg')
    x0, y0, x1, y1 = rect
    pl, pt_, pr, pb = pad
    for _ in range(3):  # 吹き出しが右にはみ出すときは、右の余白を広げる
        kd0 = (float(w[:-2]) / 0.3528) / (x1 - x0 + pl + pr) if str(w).endswith('mm') else 1
        need = x1 + pr
        for m in marks:
            if m[0] == 'nb':
                fs0 = max(m[6] * kd0, MINFS) / kd0
                ww0 = max(m[3], max(_wrap_len(l.lstrip('!')) for l in m[4].split('\n')) * fs0 * 1.02 + fs0 * 0.9)
                need = max(need, m[1] + ww0 + 3)
            if m[0] == 'tx' and (len(m) < 7 or m[6] == 'start'):
                fs0 = max(m[5] * kd0, MINFS) / kd0
                need = max(need, m[1] + max(_wrap_len(l.lstrip('!')) for l in m[3].split('\n')) * fs0 * 1.02 + 3)
        pr = need - x1
    k = 1000 / (x1 - x0 + pl + pr)
    X = lambda x: (x - x0 + pl) * k
    Y = lambda y: (y - y0 + pt_) * k
    VW = 1000; VH = (y1 - y0 + pt_ + pb) * k
    cols = ('#C00000', '#1F5FA0', '#2E7D32', '#E08A00', '#7030A0')
    s = [f'<svg viewBox="0 0 {VW} {VH:.0f}" style="width:{w};display:block;margin:0 auto" xmlns="http://www.w3.org/2000/svg">',
         '<defs>' + ''.join(f'<marker id="p{c[1:]}" markerWidth="6" markerHeight="6" refX="4.5" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 z" fill="{c}"/></marker>' for c in cols) + '</defs>',
         f'<rect x="0" y="0" width="{VW}" height="{VH:.0f}" fill="#fff"/>',
         f'<image href="file://{path}" x="{X(x0):.1f}" y="{Y(y0):.1f}" width="{(x1-x0)*k:.1f}" height="{(y1-y0)*k:.1f}"/>']
    sw = 2.0 * k  # 線の太さ（pt 2.0 相当）
    # 文字の大きさ：表示したときに MINFS pt 以上になるようにする（kd＝ページ1pt が表示で何 pt か）
    kd = (float(w[:-2]) / 0.3528) / (x1 - x0 + pl + pr) if str(w).endswith('mm') else 1
    F = lambda fs: max(fs * kd, MINFS) / kd
    later = []
    for m in marks:
        t = m[0]
        if t == 'hl':
            _, x, y, ww, hh = m[:5]
            s.append(f'<rect x="{X(x):.1f}" y="{Y(y):.1f}" width="{ww*k:.1f}" height="{hh*k:.1f}" fill="#FFE94D" fill-opacity="0.45"/>')
        elif t == 'fill':
            _, x, y, ww, hh, c = m[:6]
            s.append(f'<rect x="{X(x):.1f}" y="{Y(y):.1f}" width="{ww*k:.1f}" height="{hh*k:.1f}" fill="{c}" fill-opacity="0.22"/>')
        elif t == 'ar':
            _, a, b, c2, d, c = m[:6]; w2 = (m[6] if len(m) > 6 else 1.8) * k
            s.append(f'<line x1="{X(a):.1f}" y1="{Y(b):.1f}" x2="{X(c2):.1f}" y2="{Y(d):.1f}" stroke="{c}" stroke-width="{w2:.1f}" marker-end="url(#p{c[1:]})"/>')
        elif t == 'ln':
            _, a, b, c2, d, c = m[:6]; da = f' stroke-dasharray="{4*k:.0f} {3*k:.0f}"' if len(m) > 6 and m[6] else ''
            s.append(f'<line x1="{X(a):.1f}" y1="{Y(b):.1f}" x2="{X(c2):.1f}" y2="{Y(d):.1f}" stroke="{c}" stroke-width="{sw*0.9:.1f}"{da}/>')
        elif t == 'bx':
            _, x, y, ww, hh, c = m[:6]
            s.append(f'<rect x="{X(x):.1f}" y="{Y(y):.1f}" width="{ww*k:.1f}" height="{hh*k:.1f}" rx="{2*k:.1f}" fill="none" stroke="{c}" stroke-width="{sw:.1f}"/>')
        elif t == 'ci':
            _, cx, cy, r, c = m[:5]
            s.append(f'<circle cx="{X(cx):.1f}" cy="{Y(cy):.1f}" r="{r*k:.1f}" fill="none" stroke="{c}" stroke-width="{sw:.1f}"/>')
        elif t == 'ok':
            _, x, y = m[:3]; r = (m[3] if len(m) > 3 else 7) * k
            later.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="{r:.1f}" fill="none" stroke="#C00000" stroke-width="{sw*1.2:.1f}"/>')
        elif t == 'ng':
            _, x, y = m[:3]; r = (m[3] if len(m) > 3 else 6) * k
            later.append(f'<path d="M{X(x)-r:.1f},{Y(y)-r:.1f} L{X(x)+r:.1f},{Y(y)+r:.1f} M{X(x)+r:.1f},{Y(y)-r:.1f} L{X(x)-r:.1f},{Y(y)+r:.1f}" stroke="#1F5FA0" stroke-width="{sw*1.2:.1f}"/>')
        elif t == 'tx':
            _, x, y, tt, c, fs = m[:6]; anc = m[6] if len(m) > 6 else 'start'; fs = F(fs)
            for i, line in enumerate(tt.split('\n')):
                c2 = c
                if line.startswith('!'): line = line[1:]; c2 = '#C00000'
                later.append(f'<text x="{X(x):.1f}" y="{Y(y + i*fs*1.25):.1f}" font-size="{fs*k:.1f}" font-weight="bold" fill="{c2}" text-anchor="{anc}" stroke="#fff" stroke-width="{fs*k/4:.1f}" paint-order="stroke" font-family="BIZ UDPGothic">{esc(line)}</text>')
        elif t == 'nb':
            _, x, y, ww, tt, c, fs = m[:7]; tgt = m[7] if len(m) > 7 else None
            fs = F(fs); lines = tt.split('\n'); lh = fs * 1.32
            ww = max(ww, max(_wrap_len(l.lstrip('!')) for l in lines) * fs * 1.02 + fs * 0.9)
            hh = len(lines) * lh + fs * 0.7
            if tgt:
                tx_, ty_ = tgt
                cx = min(max(tx_, x), x + ww); cy = min(max(ty_, y), y + hh)
                later.append(f'<line x1="{X(cx):.1f}" y1="{Y(cy):.1f}" x2="{X(tx_):.1f}" y2="{Y(ty_):.1f}" stroke="{c}" stroke-width="{sw*0.8:.1f}"/>'
                             f'<circle cx="{X(tx_):.1f}" cy="{Y(ty_):.1f}" r="{2.2*k:.1f}" fill="{c}"/>')
            later.append(f'<rect x="{X(x):.1f}" y="{Y(y):.1f}" width="{ww*k:.1f}" height="{hh*k:.1f}" rx="{2.5*k:.1f}" fill="#fff" fill-opacity="0.96" stroke="{c}" stroke-width="{sw*0.9:.1f}"/>')
            for i, line in enumerate(lines):
                col = c
                if line.startswith('!'): line = line[1:]; col = '#C00000'
                later.append(f'<text x="{X(x + fs*0.45):.1f}" y="{Y(y + fs*0.35 + lh*(i+0.78)):.1f}" font-size="{fs*k:.1f}" font-weight="bold" fill="{col}" font-family="BIZ UDPGothic">{esc(line)}</text>')
    s += later
    s.append('</svg>')
    return '<div class="fg pm">' + ''.join(s) + '</div>'

def QS(dai, toi, pt, title, mon, kik, ans, steps, how='', goku='', miss='', ans_sub=''):
    """社会：問題の画像（書きこみつき）を大きく → 聞かれていること → 答え・解き方（左）／語句・間違えやすい（右）"""
    return Q(dai, toi, pt, title, mon, kik, '', ans, steps, how, goku, miss, '', ans_sub).replace('<span class="tag">問題</span><br>', '<span class="tag">問題（赤・青の書きこみ＝解説）</span>')
