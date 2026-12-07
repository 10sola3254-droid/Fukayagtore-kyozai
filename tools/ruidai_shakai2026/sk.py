# -*- coding: utf-8 -*-
"""社会 類題プリント 共通（A 型の確認＋B 本番と同じ形）"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'ruidai_rika2026'))
from rf import *   # noqa
import rf

GAKUSHU = '<div style="font-size:9pt;color:#666;text-align:right">（表の数値は学習用に作った例です）</div>'


def box(s):
    return '<div class="box">%s</div>' % s


def ugraph(temps, precs, title='', w=150, h=136):
    """雨温図：降水量の棒（0〜500mm）＋気温の折れ線（-20〜30℃）"""
    x0, x1, y0, y1 = 26, w - 26, h - 30, 14
    Yt = lambda t: y0 - (t + 20) / 50 * (y0 - y1)
    Yp = lambda p: y0 - p / 500 * (y0 - y1)
    s = ''
    for t in (-20, -10, 0, 10, 20, 30):
        s += line((x0, Yt(t)), (x1, Yt(t)), '#ddd', 0.6) + text((x0 - 3, Yt(t)), str(t), 8, '#c00000', 'end')
        s += text((x1 + 3, Yt(t)), str((t + 20) * 10), 8, '#1f4e79', 'start')
    bw = (x1 - x0) / 12
    for m, p in enumerate(precs):
        s += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#9cc3e6" stroke="#1f4e79" stroke-width="0.5"/>' % (x0 + m * bw + 1, Yp(p), bw - 2, y0 - Yp(p))
    s += pline([(x0 + (m + .5) * bw, Yt(t)) for m, t in enumerate(temps)], '#c00000', 2)
    for m in (0, 2, 4, 6, 8, 10):
        s += text((x0 + (m + .5) * bw, y0 + 8), str(m + 1), 8)
    s += line((x0, y0), (x1, y0), '#000', 1) + text((x0 - 2, 6), '気温（℃）', 8, '#c00000', 'start') + text((x1 + 2, 6), '降水量（mm）', 8, '#1f4e79', 'end')
    if title:
        s += text((w / 2, h - 8), title, 10, '#000', 'middle', 'bold')
    return svg(w, h, s, 230)


def build_doc(M):
    """M: モジュール（T, SUB, U, A, B を持つ）
    A: [(no, name, [(q, mm), (q, mm)], [(ans, body), (ans, body)], key)]
    B: [(q, h, ttl, ans, [(step_title, html), ...], [miss...])]"""
    o = [wrap(title(M.T, M.SUB)), sec('a', 'A　型の確認', '1つの型につき2問')]
    for no, name, cs, _, _ in M.A:
        o.append(kgroup(no, name, cs))
    o += [BRK, wrap(sec('ans', 'A の答えと解説', '○△×に印をつけよう'))]
    for no, name, cs, ans, key in M.A:
        o.append(akh(no, key or name))
        cards = []
        for i, (c_, (a, body)) in enumerate(zip(cs, ans)):
            q = c_[0]
            import re
            qs = re.split(r'<div|<table|<svg', q)[0]
            qs = re.sub(r'<[^>]+>', '', qs)
            if len(qs) > 70:
                qs = qs[:68] + '…'
            cards.append(ac('%s-%d' % (no, i + 1), qs, a, body))
        o.append(apair(*cards))
    o += [BRK, wrap(sec('b', 'B　本番と同じ形の類題', M.BSUB))]
    for pre in getattr(M, 'BPRE', []):
        o.append(wrap(pre))
    for i, b in enumerate(M.B):
        o.append(bq('問%d' % (i + 1), b[0], b[1]))
    for post in getattr(M, 'BPOST', []):
        o.append(wrap(post))
    o += [BRK, wrap(sec('ans', 'B の答えと解説'))]
    for pre in getattr(M, 'BPRE_ANS', []):
        o.append(wrap(pre))
    for i, (q, h, ttl, ans, steps, misses) in enumerate(M.B):
        parts = [rhead(M.FIELD, '%s問%d' % (M.U, i + 1), ttl), mondai(q), answer(ans)]
        for k, st in enumerate(steps):
            parts.append(step(k + 1, st[0], st[1], *st[2:]))
        if misses:
            parts.append(miss(misses))
        o.append(wrap(*parts))
    return o


def main(modname, out):
    import importlib
    sys.path.insert(0, HERE)
    M = importlib.import_module(modname)
    html = rf.build(M.T, build_doc(M)).replace('中3 数学', '中3 社会').replace('中3 理科', '中3 社会')
    html = html.replace('</style>', '.box{border:1.2px solid #777;border-radius:2mm;padding:1.5mm 3mm;margin:1.5mm 0;background:#fff}</style>', 1)
    open(out, 'w').write(html)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
