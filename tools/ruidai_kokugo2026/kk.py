# -*- coding: utf-8 -*-
"""国語 類題プリント 共通（社会の sk.py の組版を使う。本文は横書き）"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'ruidai_shakai2026'))
from sk import *   # noqa
import sk, rf


def honbun(text, notes=None, size='12pt'):
    """本文（段落は空行で区切る）。＿＿①…＿＿ のように傍線は <u> で書く"""
    ps = ''.join('<p style="text-indent:1em;margin:0.5mm 0;line-height:1.85">%s</p>' % p.strip().replace('\n', '') for p in text.strip().split('\n\n'))
    n = ''
    if notes:
        n = '<div style="font-size:9.5pt;margin-top:1mm">（注）' + '　'.join('＊%s…%s' % kv for kv in notes) + '</div>'
    return '<div class="box" style="font-size:%s">%s%s</div>' % (size, ps, n)


def masu(n, cols=20):
    """字数のめやすのマス（n 字）"""
    cell = '<div style="width:6.5mm;height:6.5mm;border:0.5px solid #aaa;box-sizing:border-box"></div>'
    return '<div style="display:grid;grid-template-columns:repeat(%d,6.5mm);margin:1mm 0">%s</div>' % (cols, cell * n)


def main(modname, out):
    import importlib
    sys.path.insert(0, HERE)
    M = importlib.import_module(modname)
    html = rf.build(M.T, sk.build_doc(M)).replace('中3 数学', '中3 国語').replace('中3 理科', '中3 国語')
    html = html.replace('</style>', '.box{border:1.2px solid #777;border-radius:2mm;padding:1.5mm 3mm;margin:1.5mm 0;background:#fff}</style>', 1)
    open(out, 'w').write(html)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
