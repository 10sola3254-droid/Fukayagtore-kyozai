# -*- coding: utf-8 -*-
"""使い方: python3 bk.py out.html g2026   （g2026 = 2026 学力検査、s2026 = 学校選択 …）"""
import sys
import os
import importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tk  # noqa: F401  パスの準備
import importlib.util as _iu
_sp = _iu.spec_from_file_location('teinei_build', os.path.join(tk.T, 'nousan_sugaku_teinei', 'build.py'))
NB = _iu.module_from_spec(_sp)
_sp.loader.exec_module(NB)  # nousan_sugaku_teinei/build.py（CSS・ページ分けの JS）
from lib import NM, KYOSHITSU

EXTRA = r'''
.kotae .kv { font-size: 17pt; }
.toan2 { border: 1.5px dashed #c00000; border-radius: 2mm; padding: 1mm 3mm; margin: 1.5mm 0 0.5mm; background: #fff; }
.toan2 .th2 { color: #c00000; font-weight: bold; font-size: 11pt; }
.toan2 p { margin: 0.3mm 0; font-size: 12pt; line-height: 1.7; }
.sflex { display: flex; gap: 4mm; align-items: center; }
.stx { flex: 1; min-width: 0; }
.sfig { flex: none; }
.sfig svg, .mf svg { width: 100%; height: auto; display: block; }
table.hs { border-collapse: collapse; margin: 1.5mm 0 1.5mm 2mm; font-size: 13pt; }
table.hs td { padding: 0.8mm 1.6mm; text-align: right; white-space: nowrap; }
table.hs td.t .katex { font-size: 1.35em; }
table.hs td.lab { text-align: left; color: #1f6fb5; font-size: 11pt; font-weight: bold; padding-right: 3mm; }
table.hs td.op { color: #c00000; font-weight: bold; }
table.hs tr.ln td.t, table.hs tr.ln td.op { border-top: 2.2px solid #000; }
table.hs tr.mul td { color: #1f6fb5; padding-top: 0; padding-bottom: 0; }
table.hs tr.mul td.t .katex { font-size: 0.95em; color: #1f6fb5; }
table.hs td.nt { text-align: left; color: #2e7d32; font-size: 11pt; padding-left: 4mm; white-space: normal; }
.kos { border: 2.5px solid #6a1b9a; border-radius: 3mm; margin-bottom: 3mm; overflow: hidden; }
.kos .ksh { background: #f3e5f5; color: #6a1b9a; font-weight: bold; padding: 0.8mm 3mm; font-size: 13pt; }
.kos .ksb { padding: 2mm 4mm; }
.kos .ksb p { margin: 0.6mm 0; }
.pf { border: 1.5px solid #444; padding: 2mm 4mm; line-height: 1.9; font-size: 12.5pt; }
.pf .rs { color: #1f6fb5; }
.pf .no { color: #c00000; font-weight: bold; }
.tri2 { display: flex; gap: 6mm; justify-content: center; align-items: flex-end; }
table.grid td.gr { color: #999; }
.why { color: #2e7d32; }
.hl { background: #fff59d; }
.yb .katex { font-size: 1.05em; }
.big2 { font-size: 15pt; }
.box2 { display:inline-block; border:2.5px solid #1f6fb5; border-radius:2mm; padding:0.5mm 3mm; margin:0 1mm; font-weight:bold; }
'''


def build(title, probs):
    tpl = ('<template id="tpl"><div class="page"><div class="body"></div><div class="foot"><span>© 2026 %s　無断転載・複製・配布を禁じます</span>'
           '<span class="pn"></span><span>%s</span></div></div></template>' % (KYOSHITSU, title))
    flow = ''.join(probs)
    html = NB.build(title, [], '')
    # NB.build の flow と tpl を差しかえる
    i = html.index('<template id="tpl">')
    j = html.index('</template>', i) + len('</template>')
    html = html[:i] + tpl + html[j:]
    k = html.index('<div id="flow" class="page"><div class="body" style="height:auto"></div>')
    k2 = k + len('<div id="flow" class="page"><div class="body" style="height:auto"></div>')
    html = html[:k2] + flow + html[k2:]
    html = html.replace('</style>', EXTRA + '</style>', 1)
    return html


if __name__ == '__main__':
    out = sys.argv[1]
    G = importlib.import_module(sys.argv[2])
    open(out, 'w').write(build(G.TITLE, G.PROBS))
