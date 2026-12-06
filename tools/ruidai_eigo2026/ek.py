# -*- coding: utf-8 -*-
"""英語 類題プリント 共通（社会の sk.py の組版を使う）"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'ruidai_shakai2026'))
from sk import *   # noqa
import sk, rf


def psg(body, notes=None):
    """英文の本文（段落は \n\n）＋〔注〕"""
    ps = ''.join('<p style="text-indent:1.2em;margin:0.6mm 0;line-height:1.75">%s</p>' % p.strip() for p in body.strip().split('\n\n'))
    n = ''
    if notes:
        n = '<div style="font-size:9.5pt;margin-top:1mm;display:grid;grid-template-columns:1fr 1fr;gap:0 4mm"><div style="grid-column:1/-1">〔注〕</div>' + ''.join('<div>%s　%s</div>' % kv for kv in notes) + '</div>'
    return '<div class="box" style="font-size:12pt">%s%s</div>' % (ps, n)


def talk(lines, notes=None):
    """会話文 [(話者, 発言)]"""
    rows = ''.join('<div style="display:grid;grid-template-columns:17mm 1fr;margin:0.4mm 0;line-height:1.7"><b>%s：</b><span>%s</span></div>' % l for l in lines)
    n = ''
    if notes:
        n = '<div style="font-size:9.5pt;margin-top:1mm;display:grid;grid-template-columns:1fr 1fr;gap:0 4mm"><div style="grid-column:1/-1">〔注〕</div>' + ''.join('<div>%s　%s</div>' % kv for kv in notes) + '</div>'
    return '<div class="box" style="font-size:12pt">%s%s</div>' % (rows, n)


def blank(s='　　　　　　'):
    return '（<span style="display:inline-block;min-width:24mm">%s</span>）' % s


def main(modname, out):
    import importlib
    sys.path.insert(0, HERE)
    M = importlib.import_module(modname)
    html = rf.build(M.T, sk.build_doc(M)).replace('中3 数学', '中3 英語').replace('中3 理科', '中3 英語')
    html = html.replace('</style>', '.box{border:1.2px solid #777;border-radius:2mm;padding:1.5mm 3mm;margin:1.5mm 0;background:#fff}</style>', 1)
    open(out, 'w').write(html)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
