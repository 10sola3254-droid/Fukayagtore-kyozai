# -*- coding: utf-8 -*-
"""公立入試 数学「とてもていねいな解説」の部品（農三のとてもていねいな解説 tools/nousan_sugaku_teinei/tl.py と同じ形）

ねらい：偏差値30・大問1⑴から間違える生徒が、目で見て1つずつ進めるようにする（ひろの依頼 2026-12-09）。
1 問 = 問題 → この問題でやること → 使う道具 → 最初の一手 → ステップ（1 つずつ・表と図） → 答え（答案の書き方） → ここで間違える
公立は記述式なので、マークのかわりに「答案の書き方」を入れる。
図は くわしい解説（tools/nyushi_sugaku2026_r4 ほか）の図をそのまま使う。
"""
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
T = os.path.join(HERE, '..')
sys.path.insert(0, os.path.join(T, 'nyushi_sugaku2026_r4'))
import lib  # noqa: E402  公立の lib（rladder・hissan・koushiki・sfrac など）を先に読む
sys.path.insert(0, os.path.join(T, 'nousan_sugaku_teinei'))
from lib import *  # noqa: F401,F403,E402
from lib import NM, KYOSHITSU, koushiki, hissan, rladder, sfrac, bigfig  # noqa: E402,F401
from tl import (MARU, daimon, head, mondai, yaru, dougu, first, step, calc, p, row, center, machigai,  # noqa: E402,F401
                problem, dotgrid, jumps, sign_card, order_card, zfig, tbl_mul, tbl, dan, d_order, d_sqrt, d_line,
                d_menseki, d_sanhei)


def kotae(ans, toan=None, note=''):
    """答え（公立は記述式）。toan: 答案の書き方（行のリスト）"""
    h = '<div class="kotae"><div class="kh">答え</div><div class="kb"><div class="kv">%s</div>' % ans
    if note:
        h += '<p class="small">%s</p>' % note
    if toan:
        h += '<div class="toan2"><div class="th2">答案の書き方（このとおり書けば点になる）</div>%s</div>' % ''.join('<p>%s</p>' % t for t in toan)
    return h + '</div></div>'


def ref(title, body):
    return '<div class="ref"><div class="rh">%s</div>%s</div>' % (title, body)


def big(s, size=15):
    return '<p style="font-size:%dpt;text-align:center;margin:1.5mm 0">%s</p>' % (size, s)


# ---------------- 図の部品（公立用に追加） ----------------
def tiles(groups, cs=30, gap=26, W=None):
    """文字のタイル。groups: [(数, 'x', 色, ラベル), '+', ...]。x が何こあるかを目で数える"""
    s = ''
    x = 6
    for g in groups:
        if isinstance(g, str):
            s += text((x + gap / 2 - 3, 30), g, 22, '#000', 'middle', 'bold')
            x += gap
            continue
        n, ch, col, lab = g
        for i in range(n):
            s += '<rect x="%.1f" y="12" width="%d" height="%d" rx="4" fill="%s" stroke="#333" stroke-width="1.3"/>' % (x, cs - 4, cs, col)
            s += text((x + (cs - 4) / 2, 32), ch, 15, '#000', 'middle', 'bold')
            x += cs
        if lab:
            lx = max(x - n * cs / 2 - 2, 6 + len(lab) * 6.5)
            s += text((lx, 62), lab, 13, NAVY, 'middle', 'bold')
        x += 4
    W = int(W or x + 6)
    return '<div style="width:%dmm;max-width:100%%">%s</div>' % (min(180, W * 0.3), svg(W, 70, s))


def sqtable(nmax=10, hl=()):
    """2 乗の表（同じ数を 2 回かけた数）"""
    return ('<table class="t2" style="font-size:12pt"><tr><th>同じ数×同じ数</th>%s</tr><tr><th>答え</th>%s</tr></table>' % (
        ''.join('<td%s>%d×%d</td>' % (' class="y"' if k in hl else '', k, k) for k in range(1, nmax + 1)),
        ''.join('<td%s>%d</td>' % (' class="y"' if k in hl else '', k * k) for k in range(1, nmax + 1))))


def ikou_fig(left, right, mv, note='＝ の橋をわたると、符号が反対になる'):
    """移項の図：mv=[(from_side, 項, 変わった項)]"""
    s = text((150, 22), '＝', 26, '#000', 'middle', 'bold')
    s += text((70, 26), left, 18, '#000', 'middle', 'bold') + text((230, 26), right, 18, '#000', 'middle', 'bold')
    for i, (side, a, b) in enumerate(mv):
        y = 52 + i * 30
        if side == 'R':
            s += text((240, y + 4), a, 16, ORG, 'middle', 'bold') + line((210, y), (95, y), ORG, 2) + '<polygon points="95,%d 105,%d 105,%d" fill="%s"/>' % (y, y - 5, y + 5, ORG)
            s += text((70, y + 4), b, 16, RED, 'middle', 'bold')
        else:
            s += text((60, y + 4), a, 16, BLU, 'middle', 'bold') + line((90, y), (205, y), BLU, 2) + '<polygon points="205,%d 195,%d 195,%d" fill="%s"/>' % (y, y - 5, y + 5, BLU)
            s += text((235, y + 4), b, 16, RED, 'middle', 'bold')
    H = 52 + len(mv) * 30
    s += text((150, H + 2), note, 12, GRN, 'middle', 'bold')
    return svg(300, H + 12, s)
