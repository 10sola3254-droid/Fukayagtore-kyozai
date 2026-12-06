# -*- coding: utf-8 -*-
"""類題プリント（英語・国語）共通の部品。英語くわしい解説 r6 の core.py の上に重ねる。"""
import sys, os, subprocess
H = os.path.dirname(os.path.abspath(__file__))
ER = os.path.join(H, '..', 'tokyoseitoku_eigo_r6')
sys.path.insert(0, ER)
from core import *

ADD = r"""
@import url("file:///home/claude/build/node_modules/@fontsource/biz-udpgothic/400.css");
@import url("file:///home/claude/build/node_modules/@fontsource/biz-udpgothic/700.css");
.rtop { border-bottom:2.5pt solid #1F4E79; margin-bottom:2mm; padding-bottom:1mm; display:flex; justify-content:space-between; align-items:flex-end; }
.rtop .t1 { font-size:9.5pt; color:#1F4E79; font-weight:bold; } .rtop .t2 { font-size:16pt; color:#1F4E79; font-weight:bold; }
.rec { border-collapse:collapse; font-size:8.5pt; } .rec td, .rec th { border:1pt solid #1F4E79; padding:0.3mm 1.6mm; text-align:center; } .rec th { background:#e3ecf6; } .rec td { width:8mm; height:5.5mm; }
.use { border:1.2pt solid #1F4E79; border-radius:1.5mm; padding:1mm 3mm; font-size:9.5pt; margin-bottom:2mm; }
.kb { border:1.6pt solid #6a1b9a; border-radius:1.5mm; padding:1mm 3mm; margin-bottom:2mm; font-size:9.8pt; } .kb b.h { color:#6a1b9a; }
.lv { display:flex; align-items:center; gap:3mm; margin:2.5mm 0 1.5mm; break-after:avoid; }
.lv .lk { color:#fff; font-weight:bold; padding:0.2mm 2.6mm; border-radius:1mm; font-size:11pt; } .lv .lt { font-weight:bold; font-size:11.5pt; } .lv .lm { color:#555; font-size:9pt; margin-left:auto; }
.lvA .lk { background:#2E7D32; } .lvA .lt { color:#2E7D32; } .lvB .lk { background:#1F4E79; } .lvB .lt { color:#1F4E79; } .lvC .lk { background:#C00000; } .lvC .lt { color:#C00000; }
.qq { border:0.8pt solid #bbb; border-radius:1.2mm; padding:1.2mm 3mm; margin-bottom:1.6mm; break-inside:avoid; font-size:10.3pt; }
.qq .qn { display:inline-block; background:#444; color:#fff; font-weight:bold; padding:0 1.8mm; border-radius:1mm; margin-right:1.5mm; font-size:9.5pt; }
.qq .al { display:inline-block; border-bottom:1pt solid #333; min-width:28mm; margin-left:3mm; }
.qq .en { font-family:"BIZ UDPGothic"; }
.ex { font-family:"BIZ UDPGothic"; font-size:10.8pt; line-height:1.75; text-align:justify; border:1pt solid #888; padding:2mm 4mm; border-radius:1mm; margin-bottom:2mm; }
.ex p { margin:0 0 1mm; text-indent:1em; }
.notice { border:1.5pt solid #333; margin:1.5mm 6mm; padding:1.2mm 3mm; font-size:10pt; line-height:1.5; background:#fafafa; }
.notice .nt { text-align:center; font-weight:bold; font-size:10.5pt; }
.notice table { border-collapse:collapse; margin-top:1mm; width:100%; } .notice td, .notice th { border:0.8pt solid #555; padding:0.3mm 2mm; font-size:9.5pt; }
.chs span { display:inline-block; margin-right:5mm; }
.ansh { background:#C00000; color:#fff; font-weight:bold; font-size:13pt; padding:1.2mm 4mm; margin-bottom:2mm; border-radius:1mm; }
.ak { border:1pt solid #888; border-radius:1.5mm; margin-bottom:2mm; break-inside:avoid; }
.ak .akh { background:#eee; font-weight:bold; padding:0.5mm 3mm; display:flex; gap:3mm; } .ak .akh .av { color:#C00000; margin-left:auto; }
.ak .akb { padding:1mm 3mm; font-size:10pt; }
"""

def lv(c, k, t, m=''):
    return f'<div class="lv lv{c}"><span class="lk">{k}</span><span class="lt">{t}</span><span class="lm">{m}</span></div>'

def qq(no, body, ansline=True):
    a = '<span class="al">答え</span>' if ansline else ''
    return f'<div class="qq"><span class="qn">{no}</span>{body}{a}</div>'

def chs(*xs):
    return '<div class="chs">' + ''.join(f'<span>{x}</span>' for x in xs) + '</div>'

def ak(no, a, body):
    return f'<div class="ak"><div class="akh"><span>{no}</span><span class="av">答え　{a}</span></div><div class="akb">{mk(body)}</div></div>'



def top(t1, t2, cols, use, kata):
    rec = ''.join(f'<th>{c}</th>' for c in cols)
    emp = '<td></td>' * len(cols)
    return (f'<div class="rtop"><div><div class="t1">{t1}</div><div class="t2">{t2}</div></div>'
            f'<table class="rec"><tr><th></th>{rec}</tr><tr><th>1回目</th>{emp}</tr><tr><th>2回目</th>{emp}</tr></table></div>'
            f'<div class="use">{use}</div><div class="kb"><b class="h">この大問の型</b>　{kata}</div>')


def render(body, out, title, extra_css='', subj='中3 英語'):
    fonts = ADD.split(chr(10), 3)
    html = f'<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><style>{fonts[1]}{fonts[2]}{CSS}{ADD}{extra_css}</style></head><body>{body}</body></html>'
    tmp = '/tmp/ruidai_' + os.path.basename(out) + '.html'
    open(tmp, 'w').write(html)
    r = subprocess.run(["node", os.path.join(H, "render.js"), tmp, out, title, subj], capture_output=True, text=True)
    print(r.stdout.strip(), r.stderr[-500:])


ADD2 = r"""
.lvX .lk { background:#C00000; } .lvX .lt { color:#C00000; }
.sp { border-top:1px dashed #bbb; margin-top:1mm; }
.notice td, .notice th { text-align:left; } .notice td:first-child { white-space:nowrap; }
"""


def space(mm):
    return f'<div class="sp" style="height:{mm}mm"></div>'


def eprint(subj, year, dai, title, kata, A, AANS, B, BANS, out, btime='', atime='目標 各3分', extra_css='', rec=('A1', 'A2', 'B')):
    """ひろ決定（2026-12-06）の形：A 型の確認2問 → Aの答えと解説（ページを分ける）→ B 本番と同じ形 → Bの答えと解説（ページを分ける）"""
    sj = {'eigo': '英語', 'kokugo': '国語'}[subj]
    t = top(f'東京成徳大深谷 {year}年度　{sj}　{dai}', f'類題プリント　{title}', list(rec),
            f'過去問の{dai}を解き、くわしい解説を読んでから使おう。<b>A（型の確認）</b>を解いたら次のページで答え合わせ。'
            'そのあと <b>B（本番と同じ形）</b>を時間を計って解き、次のページで答え合わせ。できたら○、できなかったら×を右上の表に書こう。', kata)
    NP = '<div class="newpage"></div>'
    body = (t + lv('A', 'A', '型の確認', atime) + A + NP + lv('X', '答', 'A の答えと解説') + AANS + NP
            + lv('B', 'B', '本番と同じ形', btime) + B + NP + lv('X', '答', 'B の答えと解説') + BANS)
    render(body, out, f'東京成徳大深谷 {year}年度 {sj} {dai} 類題プリント', ADD2 + extra_css, '中3 ' + sj)
