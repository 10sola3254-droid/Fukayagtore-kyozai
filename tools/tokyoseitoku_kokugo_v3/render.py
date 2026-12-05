# -*- coding: utf-8 -*-
"""国語くわしい解説 v3 レンダラー: content/YEAR.txt (DSL) -> HTML -> PDF (WeasyPrint)"""
import re, sys, os, html
from weasyprint import HTML

BASE = os.path.dirname(os.path.abspath(__file__))
NAVY = '#1F3A5F'   # 濃紺（見出し・枠）
RED  = '#B91C1C'   # 赤（根拠・正解・注意）

CSS = f"""
@page {{ size: A4; margin: 15mm 16mm 15mm 16mm;
  @top-left {{ content: "RUNHEAD"; font-size: 9pt; color: #666; }}
  @bottom-left {{ content: "© 2026 学習空間　深谷上柴教室　無断転載・複製・配布を禁じます"; font-size: 8pt; color: #888; }}
  @bottom-right {{ content: counter(page); font-size: 10pt; color: #333; font-weight: bold; }} }}
html {{ font-family: 'BIZ UDPGothic'; color: #1a1a1a; font-size: 12.5pt; line-height: 1.55; }}
h1 {{ font-size: 20pt; color: {NAVY}; margin: 0 0 3mm; line-height: 1.35; }}
.cover-sub {{ font-size: 13pt; color:#444; margin-bottom: 4mm; }}
.sec {{ break-before: page; }}
.sec-h {{ font-size: 19pt; color: {NAVY}; font-weight: bold; border-bottom: 1.5pt solid {NAVY}; padding-bottom: 1.5mm; margin: 0 0 3mm; line-height: 1.35; }}
.lead {{ margin: 0 0 3mm; }}
.q {{ margin: 0 0 6mm; padding-top: 1mm; break-inside: avoid; }}
.q.keep {{ break-inside: avoid; }}
.q.newpage {{ break-before: page; }}
.qhead {{ break-after: avoid; border-bottom: 0.8pt solid #999; padding-bottom: 1mm; margin-bottom: 2mm; }}
.qno {{ display:inline-block; background:{NAVY}; color:#fff; font-size: 12pt; font-weight:bold; padding: 0.3mm 2.5mm; border-radius: 1mm; margin-right: 2.5mm; vertical-align: 1mm; }}
.qtheme {{ font-size: 15.5pt; color: {NAVY}; font-weight: bold; }}
.qtag {{ float:right; font-size: 10pt; color:#444; border:0.7pt solid #888; border-radius:1mm; padding:0 2mm; margin-top: 1.5mm; }}
.prob {{ background: #F2F2F2; border-radius: 1.5mm; padding: 2mm 4mm; margin: 0 0 2mm; break-inside: avoid; }}
.prob p {{ margin: 0.5mm 0; }}
.opt {{ margin: 0.6mm 0 0.6mm 1em; text-indent: -1em; }}
.fill {{ border: 0.8pt solid #888; background:#fff; padding: 1mm 3mm; margin: 1.5mm 0; border-radius: 1mm; }}
.step {{ margin: 2.4mm 0 0; }}
.step-h {{ font-size: 14pt; font-weight: bold; color: {NAVY}; break-after: avoid; }}
.num {{ display: inline-block; width: 6.5mm; height: 6.5mm; border-radius: 50%; background: {NAVY}; color: #fff; text-align: center; font-size: 11pt; line-height: 6.5mm; margin-right: 2mm; vertical-align: 0.4mm; }}
.step-b {{ margin: 0.8mm 0 0 8.5mm; }}
.step-b p {{ margin: 0.6mm 0; }}
.quote {{ border-left: 1.8mm solid #9AA5B1; background:#F5F5F5; padding: 1.2mm 3.5mm; margin: 1.5mm 0; break-inside: avoid; }}
.quote .src {{ font-size: 10.5pt; color:#555; font-weight:bold; }}
.acc {{ color: {RED}; font-weight: bold; }}
u {{ text-decoration-thickness: 1pt; text-underline-offset: 1mm; }}
.ans {{ border: 1.5pt solid {RED}; border-radius: 2mm; padding: 1.2mm 4mm; margin: 2.5mm 0 1mm; break-inside: avoid; }}
.ans-h {{ font-size: 16pt; font-weight: bold; color: {RED}; }}
.ans-h .mark {{ display:inline-block; background:{RED}; color:#fff; font-size:11.5pt; padding:0 2.5mm; border-radius:1mm; margin-right:3mm; vertical-align: 1mm; }}
.ans-b {{ margin-top: 0.5mm; }}
.rule {{ break-inside: avoid; margin: 2.5mm 0 0; padding: 1.5mm 4mm; border: 1pt solid {NAVY}; border-left: 2.5mm solid {NAVY}; border-radius: 1mm; }}
.rule-h {{ font-weight: bold; color: {NAVY}; font-size: 13pt; }}
.miss {{ break-inside: avoid; margin: 2mm 0 0; padding: 1mm 4mm; border-left: 2.5mm solid {RED}; }}
.miss-h {{ font-weight: bold; color: {RED}; font-size: 13pt; }}
.chk {{ margin: 3mm 0 0; border: 1pt dashed #666; border-radius: 2mm; padding: 2mm 4mm; break-inside: avoid; }}
.chk-h {{ font-weight: bold; font-size: 13pt; }}
.chk-h .tag {{ display:inline-block; border:1pt solid #333; font-size: 10pt; padding: 0 2mm; border-radius: 1mm; margin-right: 2mm; vertical-align: 0.8mm; }}
.chk-line {{ margin-top: 1.2mm; }}
.blank {{ display:inline-block; border-bottom: 1pt solid #333; width: 50mm; }}
table.t {{ border-collapse: collapse; margin: 1.5mm 0; width: 100%; font-size: 12pt; line-height: 1.5; break-inside: avoid; }}
table.t td, table.t th {{ border: 0.7pt solid #999; padding: 0.8mm 2.2mm; vertical-align: top; }}
table.t th {{ background: #E8ECF1; font-weight: bold; text-align: left; }}
table.t tr.hit td {{ font-weight: bold; color: {RED}; }}
table.t td.c {{ text-align:center; white-space: nowrap; }}
.flow {{ margin: 2mm 0; break-inside: avoid; line-height: 2.1; }}
.fb {{ display: inline-block; white-space: normal; vertical-align: middle; line-height: 1.45; border: 1pt solid #555; border-radius: 1.5mm; padding: 1mm 2.5mm; background:#fff; max-width: 74mm; margin: 0.6mm 0; }}
.fb.hl {{ border: 1.8pt solid {RED}; }}
.fa {{ display:inline-block; vertical-align: middle; font-size: 15pt; color: #444; margin: 0 1.2mm; }}
.vs {{ display: flex; gap: 2mm; margin: 2mm 0; break-inside: avoid; align-items: stretch; }}
.vs .col {{ flex: 1; border: 1pt solid #555; border-radius: 1.5mm; padding: 1.2mm 3mm; }}
.vs .col .h {{ font-weight: bold; color: {NAVY}; border-bottom: 0.6pt solid #aaa; margin-bottom: 0.8mm; }}
.vs .mid {{ align-self: center; font-size: 15pt; font-weight:bold; color:#444; }}
.masu {{ display: flex; flex-wrap: wrap; margin: 2mm 0 1mm; break-inside: avoid; }}
.masu .m {{ width: 8.2mm; text-align: center; }}
.masu .m .c {{ width: 8mm; height: 8mm; border: 0.8pt solid #444; font-size: 13.5pt; line-height: 8mm; margin-left:-0.8pt; }}
.masu .m .n {{ font-size: 8.5pt; color: #555; height: 4mm; line-height: 4mm; }}
.masu .m.five .n {{ color: {RED}; font-weight: bold; }}
.masu .m.out .c {{ color:#aaa; border-style: dashed; }}
.rep {{ margin: 1.5mm 0; padding: 1.2mm 3.5mm; border: 1pt solid #888; border-radius: 1.5mm; break-inside: avoid; }}
.rep .h {{ font-size: 10.5pt; color:#555; font-weight: bold; }}
.kobun {{ width: 100%; border-collapse: collapse; margin: 2mm 0; }}
.kobun td {{ vertical-align: top; padding: 1.2mm 2mm; border-bottom: 0.5pt solid #ccc; font-size: 12.5pt; line-height: 1.55; }}
.kobun td.ko {{ width: 50%; font-weight: bold; }}
.kobun td.ya {{ width: 50%; color: #333; }}
.kobun th {{ text-align:left; font-size: 11pt; color:#444; border-bottom: 1pt solid #666; padding: 0.5mm 2mm; }}
.kobun tr {{ break-inside: avoid; }}
p.para {{ margin: 0 0 1.6mm; text-indent: 1em; }}
p.para.noind {{ text-indent: 0; }}
.pn {{ display:inline-block; text-indent:0; background:#333; color:#fff; font-size:10pt; min-width:6mm; padding: 0 0.8mm; height:5.2mm; line-height:5.2mm; text-align:center; border-radius:1mm; margin-right:1.5mm; vertical-align: 0.6mm; }}
.sum {{ font-size: 11pt; color: #333; margin: -0.5mm 0 2.5mm 6mm; }}
.sum::before {{ content: "→ "; color: {NAVY}; font-weight:bold; }}
.gloss {{ font-size: 11pt; color:#333; border-top: 0.6pt solid #bbb; padding-top: 1mm; margin-top: 2mm; }}
.note {{ font-size: 10.5pt; color: #444; }}
.ansl {{ break-inside: avoid; margin: 0 0 2.2mm; }}
.ansl .n {{ font-weight: bold; color: {NAVY}; }}
ul.howto {{ margin: 1mm 0 3mm; padding-left: 6mm; }}
ul.howto li {{ margin: 0.8mm 0; }}
.stroke {{ display:flex; flex-wrap: wrap; gap: 3mm; margin: 2mm 0; align-items: flex-end; break-inside: avoid; }}
.stroke .f {{ text-align:center; font-size: 10.5pt; }}
.stroke .f.big {{ font-weight: bold; color: {RED}; }}
.big-en {{ font-size: 15pt; }}
"""

KVG = BASE + '/kvg'

def kvg_paths(ch):
    os.makedirs(KVG, exist_ok=True)
    fn = f'{KVG}/{ord(ch):05x}.svg'
    if not os.path.exists(fn):
        import urllib.request
        url = f'https://raw.githubusercontent.com/KanjiVG/kanjivg/master/kanji/{ord(ch):05x}.svg'
        urllib.request.urlretrieve(url, fn)
    s = open(fn, encoding='utf-8').read()
    return re.findall(r'<path id="kvg:[0-9a-f]+-s(\d+)"[^>]*\sd="([^"]+)"', s)

def stroke_svg(ch, upto, target, size=26):
    ps = kvg_paths(ch)
    o = [f'<svg width="{size}mm" height="{size}mm" viewBox="0 0 109 109"><rect x="1" y="1" width="107" height="107" fill="#fff" stroke="#999" stroke-width="1"/>'
         '<line x1="54.5" y1="2" x2="54.5" y2="107" stroke="#ddd" stroke-dasharray="3,3"/><line x1="2" y1="54.5" x2="107" y2="54.5" stroke="#ddd" stroke-dasharray="3,3"/>']
    for n, d in ps:
        n = int(n)
        if n > upto: col, w = '#D0D0D0', 3
        elif n == target: col, w = RED, 6
        elif n == upto: col, w = '#111', 4.5
        else: col, w = '#111', 3.5
        o.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')
    o.append('</svg>')
    return ''.join(o), len(ps)

def inl(s):
    s = html.escape(s.replace('，', '、'), quote=False)
    s = re.sub(r'\[\[(.+?)\]\]', r'<span class="acc">\1</span>', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'__(.+?)__', r'<u>\1</u>', s)
    return s

def table(rows):
    o = ['<table class="t">']
    for r in rows:
        hdr = r.startswith('!'); hit = r.startswith('>')
        r = r.lstrip('!>').strip()
        cells = [c.strip() for c in r.split('|')]
        tag = 'th' if hdr else 'td'
        cl = lambda c: ' class="c"' if (not hdr and c in ('○', '×', '△', 'A', 'B')) else (' style="white-space:nowrap"' if len(re.sub(r'[\[\]*_]', '', c)) <= 5 else '')
        o.append(f'<tr{" class=\"hit\"" if hit else ""}>' + ''.join(f'<{tag}{cl(c)}>{inl(c)}</{tag}>' for c in cells) + '</tr>')
    o.append('</table>'); return ''.join(o)

def masu(spec):
    # "text" or "text ;; 15"  (max chars: show dashed boxes after limit)
    if ';;' in spec: t, mx = [x.strip() for x in spec.split(';;')]; mx = int(mx)
    else: t, mx = spec.strip(), 0
    o = ['<div class="masu">']
    for i, ch in enumerate(t, 1):
        five = (i % 5 == 0)
        o.append(f'<div class="m{" five" if five else ""}"><div class="c">{html.escape(ch)}</div><div class="n">{i if (five or i==len(t) or i==1) else ""}</div></div>')
    o.append('</div>'); return ''.join(o)

def flow(spec):
    items = [x.strip() for x in spec.split('→')]
    o = ['<div class="flow">']
    for i, it in enumerate(items):
        hl = it.startswith('*'); it = it.lstrip('*')
        box = f'<span class="fb{" hl" if hl else ""}">{inl(it)}</span>'
        o.append(f'<span style="white-space:nowrap"><span class="fa">→</span>{box}</span>' if i else box)
    o.append('</div>'); return ''.join(o)

def vs(spec):
    # "見出しA: 内容 || 見出しB: 内容 ;; mid"
    mid = '⇔'
    if ';;' in spec: spec, mid = [x.strip() for x in spec.rsplit(';;', 1)]
    a, b = [x.strip() for x in spec.split('||')]
    def col(x):
        h, _, c = x.partition('::')
        return f'<div class="col"><div class="h">{inl(h.strip())}</div>' + ''.join(f'<div>{inl(y.strip())}</div>' for y in c.split(' / ')) + '</div>'
    return f'<div class="vs">{col(a)}<div class="mid">{inl(mid)}</div>{col(b)}</div>'

def build(year, outname):
    src = []
    for l in open(f'{BASE}/content/{year}.txt', encoding='utf-8').read().split('\n'):
        if l.startswith('INCLUDE '): src += open(f'{BASE}/content/' + l[8:].strip(), encoding='utf-8').read().split('\n')
        else: src.append(l)
    body = []; checks = []; kvg_used = False
    title = f'東京成徳大深谷 {year}年度　国語 くわしい解説'
    cur = None; stepopen = False; tbl = []; ansopen = False; probopen = False; kob = []; stepn = 0; qno = ''
    def flush():
        nonlocal tbl, kob
        if tbl: cur.append(table(tbl)); tbl = []
        if kob:
            cur.append('<table class="kobun"><tr><th>古文</th><th>現代語訳</th></tr>' + ''.join(f'<tr><td class="ko">{inl(a)}</td><td class="ya">{inl(b)}</td></tr>' for a, b in kob) + '</table>'); kob = []
    def close_prob():
        nonlocal probopen
        flush()
        if probopen: cur.append('</div>'); probopen = False
    def close_step():
        nonlocal stepopen, ansopen
        close_prob()
        if stepopen: cur.append('</div></div>'); stepopen = False
        if ansopen: cur.append('</div>'); ansopen = False
    def close_q():
        nonlocal cur
        if cur is None: return
        close_step(); cur.append('</div>'); body.append(''.join(cur)); cur = None
    i = 0
    while i < len(src):
        line = src[i].rstrip(); i += 1
        if not line.strip() or line.startswith('//'): continue
        if line.startswith('@cover'):
            close_q(); cur = ['<div class="cover">']; continue
        if line.startswith('== '):
            close_q(); cur = [f'<div class="sec"><div class="sec-h">{inl(line[3:])}</div>']; continue
        if line.startswith('@q'):
            close_q(); stepn = 0
            spec = line[2:]; flags = ''
            while spec[0] in '!~': flags += spec[0]; spec = spec[1:]
            spec = spec.strip()
            parts = [x.strip() for x in spec.split('|')]
            qno, theme = parts[0], parts[1]; tag = parts[2] if len(parts) > 2 else ''
            cls = 'q' + (' newpage' if '!' in flags else '') + (' keep' if '~' in flags else '')
            cur = [f'<div class="{cls}"><div class="qhead">' + (f'<span class="qtag">{inl(tag)}</span>' if tag else '') + f'<span class="qno">{inl(qno)}</span><span class="qtheme">{inl(theme)}</span></div>']
            continue
        if cur is None: continue
        tag, _, rest = line.partition(' ')
        if tag == 'T': tbl.append(rest); continue
        if tag == 'KO':
            a, b = [x.strip() for x in rest.split('//')]; kob.append((a, b)); continue
        flush()
        if tag == 'H1': cur.append(f'<h1>{inl(rest)}</h1>')
        elif tag == 'SUB': cur.append(f'<div class="cover-sub">{inl(rest)}</div>')
        elif tag == 'LEAD': cur.append(f'<div class="lead">{inl(rest)}</div>')
        elif tag == 'LI': cur.append(f'<ul class="howto"><li>{inl(rest)}</li></ul>')
        elif tag == 'LAB': close_step(); cur.append(f'<div class="step-h" style="margin-top:3mm">{inl(rest)}</div>')
        elif tag == 'P#':
            n, _, t = rest.partition(' ')
            cur.append(f'<p class="para"><span class="pn">{n}</span>{inl(t)}</p>')
        elif tag == 'P': cur.append(f'<p class="para">{inl(rest)}</p>')
        elif tag == 'P0': cur.append(f'<p class="para noind">{inl(rest)}</p>')
        elif tag == 'SUM': cur.append(f'<div class="sum">{inl(rest)}</div>')
        elif tag == 'GL': cur.append(f'<div class="gloss">{inl(rest)}</div>')
        elif tag in ('問', '選', '空'):
            if not probopen: cur.append('<div class="prob">'); probopen = True
            if tag == '問': cur.append(f'<p>{inl(rest)}</p>')
            elif tag == '選': cur.append(f'<p class="opt">{inl(rest)}</p>')
            else: cur.append(f'<div class="fill">{inl(rest)}</div>')
        elif tag == '>>':
            close_step(); stepn += 1
            cur.append(f'<div class="step"><div class="step-h"><span class="num">{stepn}</span>{inl(rest)}</div><div class="step-b">'); stepopen = True
        elif tag == 'Q':
            h, sep, t = rest.partition('::')
            if sep: cur.append(f'<div class="quote"><span class="src">{inl(h.strip())}</span>　{inl(t.strip())}</div>')
            else: cur.append(f'<div class="quote">{inl(rest)}</div>')
        elif tag == 'FLOW': cur.append(flow(rest))
        elif tag == 'VS': cur.append(vs(rest))
        elif tag == 'MASU': cur.append(masu(rest))
        elif tag == 'REP':
            h, _, t = rest.partition('::')
            cur.append(f'<div class="rep"><div class="h">{inl(h.strip())}</div>{inl(t.strip())}</div>')
        elif tag == 'STROKE':
            # STROKE 俳 3
            ch, tg = rest.split()[0], int(rest.split()[1]); kvg_used = True
            frames = []
            for k in range(1, tg + 1):
                svg, total = stroke_svg(ch, k, tg, 22)
                frames.append(f'<div class="f">{svg}<br>{k}画目</div>')
            svg, total = stroke_svg(ch, 99, tg, 30)
            frames.append(f'<div class="f big">{svg}<br>完成（全{total}画）・赤＝{tg}画目</div>')
            cur.append('<div class="stroke">' + ''.join(frames) + '</div>')
        elif tag == 'N': cur.append(f'<div class="note">{inl(rest)}</div>')
        elif tag == '正解':
            close_step(); cur.append(f'<div class="ans"><div class="ans-h"><span class="mark">正解</span>{inl(rest)}</div>'); ansopen = True
        elif tag == '根拠': cur.append(f'<div class="ans-b">{inl(rest)}</div>')
        elif tag == '覚':
            close_step()
            items = rest.split(' ;; ')
            cur.append('<div class="rule" style="border-color:#777;border-left-color:#777"><div class="rule-h" style="color:#333">覚えよう</div>' + ''.join(f'<div>{inl(x)}</div>' for x in items) + '</div>')
        elif tag == '型':
            close_step()
            items = rest.split(' ;; ')
            cur.append('<div class="rule"><div class="rule-h">次の問題でも使える解き方</div>' + ''.join(f'<div>{inl(x)}</div>' for x in items) + '</div>')
        elif tag == '誤':
            close_step()
            cur.append(f'<div class="miss"><div class="miss-h">まちがえた人へ</div><div>{inl(rest)}</div></div>')
        elif tag == '確':
            close_step()
            q, a = [x.strip() for x in rest.split('||', 1)]
            checks.append((a, qno)); n = len(checks)
            qs = q.split(' ;; ')
            cur.append(f'<div class="chk"><div class="chk-h"><span class="tag">確認問題 {n}</span>同じ考え方で解いてみよう</div>' +
                       ''.join(f'<div class="chk-line">{inl(x)}</div>' for x in qs) +
                       '<div class="chk-line" style="text-align:right">答え <span class="blank"></span>　<span class="note">（答えは最後のページ）</span></div></div>')
        else:
            cur.append(f'<p>{inl(line)}</p>' if stepopen else f'<p style="margin:0.8mm 0">{inl(line)}</p>')
    close_q()
    if checks:
        o = ['<div class="sec"><div class="sec-h">確認問題の答え</div><div class="lead">自分で答えを書いてから見よう。まちがえたら、その問題の解説にもどって読み直そう。</div>']
        for n, (a, no) in enumerate(checks, 1):
            o.append(f'<div class="ansl"><span class="n">確認問題 {n}</span>（{inl(no)}）　{inl(a)}</div>')
        if kvg_used:
            o.append('<div class="note" style="margin-top:6mm">筆順の図は KanjiVG（Ulrich Apel, CC BY-SA 3.0, http://kanjivg.tagaini.net）のデータをもとに作成しました。</div>')
        o.append('</div>'); body.append(''.join(o))
    css = CSS.replace('RUNHEAD', '中3 国語 ¦ ' + title)
    doc = f'<html lang="ja"><head><meta charset="utf-8"><title>{title}</title><style>{css}</style></head><body>' + '\n'.join(body) + '</body></html>'
    os.makedirs(f'{BASE}/out', exist_ok=True)
    open(f'{BASE}/out/{year}.html', 'w', encoding='utf-8').write(doc)
    HTML(string=doc, base_url=BASE).write_pdf(f'{BASE}/out/{outname}')
    print(year, 'checks', len(checks))

if __name__ == '__main__':
    for y in sys.argv[1:]:
        build(y, f'tokyoseitoku-{y}-kokugo-kaisetsu-v3.pdf')
