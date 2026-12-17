# -*- coding: utf-8 -*-
"""農三（東京農業大学第三高校）英語 類題プリント（大問別）の共通部品。
公立入試 英語 類題プリント（../ruidai_eigo2026/ek.py）と同じ形・見た目：
  A 型の確認（1つの型につき2問）→ A の答えと解説 → B 本番と同じ形の類題 → B の答えと解説
農三の答え方（①〜④をマーク）に合わせて、選択肢は ①〜④ にする。
データは n{年2桁}{回}.py（例 n261.py）の D3・D4・D5（大問3 適語選択／大問4・5 長文）。"""
import os, sys, re, types, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'ruidai_eigo2026'))
from ek import *   # noqa
import ek, sk, rf

M4 = '①②③④⑤⑥⑦'


def c4(*opts, cols=4):
    """選択肢 ①〜④（本番と同じ番号）"""
    cells = ''.join('<div>%s %s</div>' % (M4[i], o) for i, o in enumerate(opts))
    return '<div style="display:grid;grid-template-columns:repeat(%d,1fr);gap:0.5mm 4mm;margin:1mm 0 0 3mm">%s</div>' % (cols, cells)


def ox(rows):
    """選択肢の○×表 rows=[(番号, 選択肢・意味, ○/×, 理由)]"""
    return tbl([['', '選択肢（意味）', '○×', '理由・本文のどこ']] + [list(r) for r in rows])


def ptr(paras, notes=None, title='本文と訳（もう一度）'):
    """B の答え：本文を段落ごとに英語→訳（グレー）で"""
    o = '<p><b>%s</b></p><div class="box" style="font-size:11pt">' % title
    for en, ja in paras:
        o += ('<p style="text-indent:1.2em;margin:0.8mm 0 0;line-height:1.65">%s</p>'
              '<p style="margin:0 0 1.2mm 1.2em;color:#555;font-size:9.6pt;line-height:1.5">訳：%s</p>' % (en, ja))
    if notes:
        o += '<div style="font-size:9.5pt">〔注〕' + '　'.join('%s %s' % kv for kv in notes) + '</div>'
    return o + '</div>'


def u(s, mark=''):
    """下線部（㋐ など）"""
    return '%s<u>%s</u>' % (mark, s)


def mod(key, dai, **kw):
    """モジュールの形（sk.build_doc が読む）にする"""
    y, k = '20' + key[:2], key[2]
    # A は半分の幅のマスなので、選択肢は2列にする
    for a in kw.get('A', []):
        a[2][:] = [(c[0].replace('repeat(4,1fr)', 'repeat(2,1fr)'),) + tuple(c[1:]) for c in a[2]]
    M = types.SimpleNamespace(**kw)
    M.U, M.FIELD = '大問%d' % dai, '英語'
    M.T = '農三 %s年度 第%s回 英語 類題プリント　大問%d' % (y, k, dai)
    return M


def check(M, name):
    """B の答えが ①〜④ の1つになっているか・同じ番号ばかりでないか"""
    ans = [b[3] for b in M.B]
    for i, a in enumerate(ans, 1):
        assert re.fullmatch(r'[①②③④]', a), (name, i, a)
    for no, nm, cs, an, key in M.A:
        assert len(cs) == 2 and len(an) == 2, (name, no)
    print(name, 'B の答え:', ''.join(ans))


def build(key, dai, out):
    sys.path.insert(0, HERE)
    import importlib
    N = importlib.import_module('n' + key)
    M = getattr(N, 'D%d' % dai)
    check(M, 'n%s 大問%d' % (key, dai))
    html = rf.build(M.T, sk.build_doc(M)).replace('中3 数学', '中3 英語').replace('中3 理科', '中3 英語').replace('中3 社会', '中3 英語')
    html = html.replace('</style>', '.box{border:1.2px solid #777;border-radius:2mm;padding:1.5mm 3mm;margin:1.5mm 0;background:#fff}</style>', 1)
    hp = '/tmp/nousan_ruidai_%s_%d.html' % (key, dai)
    open(hp, 'w').write(html)
    r = subprocess.run(['node', 'render.js', hp, os.path.abspath(out)], cwd='/home/claude/build', capture_output=True, text=True)
    rep = r.stdout + r.stderr
    bad = [l for l in rep.splitlines() if re.match(r'p\d+: over=([3-9]|\d\d)', l) or ('WIDE' in l and l.strip() != 'WIDE:[]') or 'PAGEERR' in l]
    print(out, 'ページ:', len(re.findall(r'^p\d+:', rep, re.M)), ('⚠ ' + ' / '.join(bad)) if bad else 'OK')
