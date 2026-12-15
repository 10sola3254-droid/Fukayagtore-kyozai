# -*- coding: utf-8 -*-
"""数学 類題プリント（大問別）の組み立て。ひろ決定（2026-12-06）の形：
1ページ目 タイトル・○×記録・この大問の型・A 型の確認2問 → 次のページ Aの答えと解説
→ B 本番と同じ形1セット → 次のページ Bの答えと解説。C はなし。数学v5（tokyoseitoku_sugaku2026_v5）の部品を使う。"""
import sys, os, math, subprocess
H = os.path.dirname(os.path.abspath(__file__))
V5 = os.path.join(H, '..', 'tokyoseitoku_sugaku2026_v5')
sys.path.insert(0, V5)
from lib import *          # noqa
from common import *       # noqa
import build as B

CSS_ADD = r'''
.rtop { border-bottom: 3px solid #1f4e79; margin-bottom: 2mm; padding-bottom: 1mm; display:flex; justify-content:space-between; align-items:flex-end; }
.rtop .t1 { font-size: 10pt; color:#1f4e79; font-weight:bold; }
.rtop .t2 { font-size: 16pt; color:#1f4e79; font-weight:bold; }
.rec { border-collapse: collapse; font-size: 9.5pt; }
.rec td, .rec th { border: 1.2px solid #1f4e79; padding: 0.4mm 2mm; text-align:center; }
.rec th { background:#e3ecf6; } .rec td { width: 10mm; height: 6mm; }
.use { border: 1.5px solid #1f4e79; border-radius: 2mm; padding: 1.2mm 4mm; font-size: 10.5pt; margin-bottom: 2mm; }
.katabox { border: 2px solid #6a1b9a; border-radius: 2mm; padding: 1.2mm 4mm; margin-bottom: 2.5mm; font-size: 11pt; }
.katabox b.h { color:#6a1b9a; }
.lv { display:flex; align-items:center; gap:3mm; margin: 1mm 0 2mm; }
.lv .lk { color:#fff; font-weight:bold; padding:0.3mm 3mm; border-radius:1mm; font-size:12pt; }
.lv .lt { font-weight:bold; font-size:12.5pt; }
.lv .lm { color:#555; font-size:10pt; margin-left:auto; }
.lvA .lk { background:#2e7d32; } .lvA .lt { color:#2e7d32; }
.lvB .lk { background:#1f4e79; } .lvB .lt { color:#1f4e79; }
.lvX .lk { background:#c00000; } .lvX .lt { color:#c00000; }
.q { border:1px solid #bbb; border-radius:1.5mm; margin-bottom:2mm; overflow:hidden; }
.q .qt { padding:1.5mm 3.5mm; background:#f7f7f7; font-size:11pt; line-height:1.65; }
.q .qt.flex { display:flex; gap:3mm; align-items:center; } .q .qt.flex .tx { flex:1; } .q .qt.flex .fg { flex:none; }
.q .qt .fg svg { width:100%; height:auto; display:block; }
.q .qn { display:inline-block; background:#444; color:#fff; font-weight:bold; padding:0 2mm; border-radius:1mm; margin-right:1.5mm; }
.q .sub { display:flex; border-top:1px dashed #bbb; }
.q .sub .sq { flex:1; padding:1mm 3.5mm; font-size:11pt; line-height:1.6; }
.q .sub .sa { width:40mm; border-left:1px dashed #bbb; padding:1mm 2mm; font-size:9pt; color:#888; }
.q .space { height: var(--h, 30mm); }
.ak { border:1.5px solid #888; border-radius:2mm; margin-bottom:2.5mm; overflow:hidden; }
.ak .akh { background:#eee; font-weight:bold; padding:0.6mm 3mm; display:flex; gap:3mm; align-items:center; }
.ak .akh .no { background:#444; color:#fff; padding:0 2mm; border-radius:1mm; }
.ak .akh .av { color:#c00000; font-size:13pt; margin-left:auto; }
.ak .akb { padding:1.2mm 3.5mm; font-size:11pt; }
.ak .step { margin-bottom:1.5mm; }
.ak .sh { font-size:11.5pt; padding:0.5mm 3mm; }
.ak .sb { padding:1.2mm 3mm; }
.mi { color:#d9822b; font-weight:bold; }
table.grid.sm th, table.grid.sm td { padding: 0.3mm 1.8mm; line-height:1.25; }
table.grid th:first-child { white-space:nowrap; }
.choice span { display:inline-block; margin-right:5mm; }
'''


def lv(c, k, t, m=''):
    return '<div class="lv lv%s"><span class="lk">%s</span><span class="lt">%s</span><span class="lm">%s</span></div>' % (c, k, t, m)


def q(no, text, subs=None, h=30, fig='', figw=55):
    if fig:
        qt = '<div class="qt flex"><div class="tx"><span class="qn">%s</span>%s</div><div class="fg" style="width:%dmm">%s</div></div>' % (no, text, figw, fig)
    else:
        qt = '<div class="qt"><span class="qn">%s</span>%s</div>' % (no, text)
    s = '<div class="q">' + qt
    if subs:
        for sq, sh in subs:
            s += '<div class="sub"><div class="sq">%s<div class="space" style="--h:%dmm"></div></div><div class="sa">答え</div></div>' % (sq, sh)
    elif h:
        s += '<div class="sub"><div class="sq"><div class="space" style="--h:%dmm"></div></div><div class="sa">答え</div></div>' % h
    return s + '</div>'


def ak(no, ans, body):
    """答えと解説のカード。body はステップ（step/calc/miss）を並べた HTML"""
    return ('<div class="ak"><div class="akh"><span class="no">%s</span><span class="av">答え　%s</span></div><div class="akb">%s</div></div>'
            % (no, ans, body))


def mi(t):
    return '<p class="mi">まちがえやすい：%s</p>' % t


def frac_ans(n, d):
    g = math.gcd(n, d)
    return m(r'\dfrac{%d}{%d}' % (n // g, d // g))


def kakuritsu(n, d, labn='○の数', labd='全部の数'):
    g = math.gcd(n, d)
    s = m(r'\dfrac{\text{%s}}{\text{%s}}=\dfrac{%d}{%d}' % (labn, labd, n, d))
    if g > 1:
        s += m(r'=\dfrac{%d}{%d}') % (n // g, d // g) + '<span class="g" style="font-size:10pt">（分母と分子を %d でわる）</span>' % g
    return '<p style="font-size:13pt;margin:1.5mm 0">%s</p>' % s


def page_top(year, dai, title, kata, rec=('A1', 'A2', 'B')):
    rh = ''.join('<th>%s</th>' % r for r in rec)
    rd = '<td></td>' * len(rec)
    return ('<div class="rtop"><div><div class="t1">東京成徳大深谷 %s年度　数学　%s</div><div class="t2">類題プリント　%s</div></div>'
            '<table class="rec"><tr><th></th>%s</tr><tr><th>1回目</th>%s</tr><tr><th>2回目</th>%s</tr></table></div>'
            '<div class="use">過去問の%sを解き、くわしい解説を読んでから使おう。<b>A（型の確認）</b>を解いたら次のページで答え合わせ。'
            'そのあと <b>B（本番と同じ形）</b>を時間を計って解き、次のページで答え合わせ。できたら○、できなかったら×を右上の表に書こう。</div>'
            '<div class="katabox"><b class="h">この大問の型</b>　%s</div>' % (year, dai, title, rh, rd, rd, dai, kata))


def make(P):
    """P: dict(year, dai, title, kata, A, AANS, B, BANS, btime, apage_extra)
    A: [q(...) の HTML]、AANS: [ak(...)]、B: [q(...) の HTML]（1セット）、BANS: [ak(...)]"""
    top = page_top(P['year'], P['dai'], P['title'], P['kata'], P.get('rec', ('A1', 'A2', 'B')))
    probs = ['<div class="prob nocol">%s%s%s</div>' % (top, lv('A', 'A', '型の確認', P.get('atime', '目標 各3分')), ''.join(P['A']))]
    probs.append('<div class="prob nocol">%s%s</div>' % (lv('X', '答', 'A の答えと解説'), P['AANS'][0]))
    probs += ['<div class="prob nocol pack">%s</div>' % a for a in P['AANS'][1:]]
    bq = P['B']
    probs.append('<div class="prob nocol">%s%s</div>' % (lv('B', 'B', '本番と同じ形', P.get('btime', '')), bq[0]))
    probs += ['<div class="prob nocol pack">%s</div>' % b for b in bq[1:]]
    probs.append('<div class="prob nocol">%s%s</div>' % (lv('X', '答', 'B の答えと解説'), P['BANS'][0]))
    probs += ['<div class="prob nocol pack">%s</div>' % a for a in P['BANS'][1:]]
    title = '東京成徳大深谷 %s年度 数学 %s 類題プリント' % (P['year'], P['dai'])
    return B.build(title, probs, '')


def render(P, out_pdf):
    if CSS_ADD not in B.CSS:
        B.CSS += CSS_ADD
    html = make(P)
    # 図の長さは寸法線（点線で点と点を結ぶ）にする（先生の指示：2026-12-15）
    sys.path.insert(0, os.path.join(H, '..'))
    from sunpo_svg import convert_html
    html, _n, _miss = convert_html(html)
    print('寸法線', _n, ('未:' + ' '.join(_miss)) if _miss else '')
    tmp = '/tmp/mp_%s.html' % os.path.basename(out_pdf)
    open(tmp, 'w').write(html)
    js = '/home/claude/build/render_ts.js'
    if not os.path.exists(js):
        import shutil
        shutil.copy(os.path.join(V5, 'render.js'), js)
    r = subprocess.run(['node', js, tmp, os.path.abspath(out_pdf)], capture_output=True, text=True, cwd='/home/claude/build')
    bad = [l for l in r.stdout.splitlines() if ('over=' in l and 'over=0' not in l) or ('KATEX_ERR' in l and l != 'KATEX_ERR:[]') or ('WIDE' in l and l != 'WIDE:[]') or 'PAGEERR' in l]
    print(os.path.basename(out_pdf), 'pages=%d' % sum(1 for l in r.stdout.splitlines() if l.startswith('p')), 'NG:' + ' | '.join(bad) if bad else 'ok', r.stderr[-300:])
