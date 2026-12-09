# -*- coding: utf-8 -*-
"""東京成徳深谷 数学「とてもていねいな解説」の部品と組版（くわしい解説 tools/tokyoseitoku_sugaku2026_v5 の部品も使う。もとは tools/nousan_sugaku_teinei/tl.py）

ねらい：解き方を知らない生徒（偏差値30・大問1(1)から間違える）が、目で見て1つずつ進めるようにする。
 1 問 = 新しいページから。字は大きく、1 行に 1 つの作業。
 形：問題 → この問題でやること → 使う道具（公式・きまり） → 最初の一手 → 1 つずつ（ステップ） → 答え（解答群に赤○・マークのしかた） → ここで間違える
"""
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'tokyoseitoku_sugaku2026_v5'))
from lib import *          # noqa: F401,F403  m(), svg(), line() など
from lib import NM, KYOSHITSU

MARU = '①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳㉑㉒㉓㉔㉕㉖㉗㉘㉙㉚㉛㉜㉝㉞㉟㊱'


# ---------------- 文章の部品 ----------------
def daimon(t):
    return '<div class="daimon">%s</div>' % t


def head(no, title):
    return '<div class="hd"><span class="hno">%s</span><span class="ht">%s</span></div>' % (no, title)


def mondai(q, fig='', figw=60, cho=None):
    if cho:
        q += '<div class="cho">%s</div>' % ''.join('<span>%s %s</span>' % (MARU[i], m(s)) for i, s in enumerate(cho)).replace('\\frac', '\\dfrac')
    if fig:
        return '<div class="mondai flex"><div class="mt"><span class="mlab">問題</span>%s</div><div class="mf" style="width:%dmm">%s</div></div>' % (q, figw, fig)
    return '<div class="mondai"><span class="mlab">問題</span>%s</div>' % q


def yaru(s, fig='', figw=60):
    """この問題でやること（ひとことで）"""
    body = '<div class="row"><div class="grow">%s</div><div style="width:%dmm">%s</div></div>' % (s, figw, fig) if fig else s
    return '<div class="yaru"><div class="yh">この問題でやること</div><div class="yb">%s</div></div>' % body


def dougu(title, body, fig='', figw=50):
    """使う道具（公式・きまり）。冒頭にまとめて置く。"""
    if fig:
        body = '<div class="row"><div class="grow">%s</div><div style="width:%dmm">%s</div></div>' % (body, figw, fig)
    return '<div class="dougu"><div class="dh"><span class="dtag">使う道具</span>%s</div><div class="db">%s</div></div>' % (title, body)


def first(reason, act):
    return ('<div class="first"><div class="fh">最初の一手</div><div class="fb"><p><b>やること：</b>%s</p>'
            '<p><b>なぜ？：</b>%s</p></div></div>') % (act, reason)


def step(n, title, body, fig='', figw=60):
    if fig:
        body = '<div class="row"><div class="grow">%s</div><div style="width:%dmm;flex:none">%s</div></div>' % (body, figw, fig)
    return ('<div class="st"><div class="sth"><span class="sno">%s</span><span class="stt">%s</span></div><div class="stb">%s</div></div>'
            % (n, title, body))


def calc(rows, big=False):
    """rows: (式, 理由)。式は KaTeX。\\hl{…} で「いま変わったところ」を黄色に。"""
    h = ['<table class="calc%s">' % (' big' if big else '')]
    for r in rows:
        f = r[0]
        n = r[1] if len(r) > 1 else ''
        h.append('<tr><td class="f">%s</td><td class="n">%s</td></tr>' % (m(f) if f else '', ('← ' + n) if n else ''))
    h.append('</table>')
    return ''.join(h)


def p(s, cls=''):
    return '<p class="%s">%s</p>' % (cls, s) if cls else '<p>%s</p>' % s


def row(*cols, gap=5):
    return '<div class="row" style="gap:%dmm">%s</div>' % (gap, ''.join('<div>%s</div>' % c for c in cols))


def center(s, w=None):
    st = 'width:%dmm;' % w if w else ''
    return '<div style="%smargin:1.5mm auto;text-align:center">%s</div>' % (st, s)


def kotae(ans, cho=None, ok=None, marks=None):
    """答え。cho（解答群）があれば正解に赤○。marks=[(番号, 数字), …] でマークのしかた。"""
    h = '<div class="kotae"><div class="kh">答え</div><div class="kb"><div class="kv">%s</div>' % ans
    if cho:
        h += '<div class="kcho">%s</div>' % ''.join(
            '<span class="%s">%s %s</span>' % ('ok' if i == ok else '', MARU[i], m(s.replace('\\frac', '\\dfrac'))) for i, s in enumerate(cho))
        h += '<p class="small">解答群の中から、同じ形のものをさがして選ぶ → <b class="r">%s</b></p>' % MARU[ok]
    if marks:
        h += '<table class="mark"><tr>%s</tr><tr>%s</tr></table>' % (
            ''.join('<td class="mn">%s</td>' % a for a, b in marks), ''.join('<td class="md">%s</td>' % b for a, b in marks))
        h += '<p class="small">マークのしかた：上の番号の欄に、下の数字をぬる</p>'
    return h + '</div></div>'


def machigai(items):
    """items: (まちがい, 正しい)"""
    h = '<div class="miss"><div class="mh">ここで間違える！</div>'
    for x, o in items:
        h += '<div class="mx"><span class="bx">×</span>%s</div><div class="mo"><span class="bo">○</span>%s</div>' % (x, o)
    return h + '</div>'


def problem(parts):
    return '<div class="prob">%s</div>' % ''.join('<div class="chunk">%s</div>' % x for x in parts)


def cover(title, sub):
    leg = [
        ('<span class="hlx">黄色</span>', 'いま変わったところ（前の行からここが変わった）'),
        ('<span class="g">← 緑の字</span>', 'その行で何をしたか・なぜそうしたか'),
        ('<span class="r">赤</span>', '答え・大事なところ'),
        ('<span class="dtag">使う道具</span>', 'この問題で使う公式・きまり（先に読んでおく）'),
        ('<span class="sno">1</span>', '1 つずつ進む順番。番号の順に、自分の手でも書いてみる'),
    ]
    h = '<div class="cover"><h1>%s</h1><p class="sub">%s</p>' % (title, sub)
    h += '<div class="howto"><div class="hh">この解説の読み方</div>%s</div>' % ''.join(
        '<div class="lg"><div class="lk">%s</div><div>%s</div></div>' % a for a in leg)
    h += ('<div class="howto"><div class="hh">進め方</div>'
          '<p>① まず「問題」を読む　② 「この問題でやること」で、何をきかれているかをつかむ</p>'
          '<p>③ 「使う道具」を読む　④ ステップの番号の順に、ノートに<b>同じ式を自分で書き写しながら</b>進む</p>'
          '<p>⑤ 最後に、何も見ないでもう一度とく（できなければ、止まったステップにもどる）</p></div>')
    return h + '</div>'


# ---------------- 図の部品 ----------------
def dotgrid(n, color=BLU, cs=11, lab=True):
    """n×n の点（2 乗＝同じ数を 2 回かける を目で見る）"""
    s = ''
    for i in range(n):
        for j in range(n):
            s += '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (22 + j * cs, 10 + i * cs, cs * 0.36, color)
    W = 22 + n * cs + 4
    H = 10 + n * cs + 14
    if lab:
        s += text((22 + (n - 1) * cs / 2, H - 6), '%d こ' % n, 12, NAVY, 'middle', 'bold')
        s += text((8, 10 + (n - 1) * cs / 2), '%d' % n, 12, NAVY, 'middle', 'bold')
    return svg(int(W), int(H), s)


def jumps(start, steps, lo, hi, W=470, unit=None, col=RED):
    """数直線で、start から steps（−36 など）ずつ動く"""
    pad = 22
    k = (W - 2 * pad) / (hi - lo)
    X = lambda v: pad + (v - lo) * k
    y = 92
    s = line((X(lo) - 6, y), (X(hi) + 6, y), '#000', 2)
    tick = unit or 10
    v = lo
    while v <= hi:
        s += line((X(v), y - 5), (X(v), y + 5), '#000', 1.4) + text((X(v), y + 17), str(v), 11, '#555')
        v += tick
    cur = start
    marks = [start]
    for i, d in enumerate(steps):
        nx = cur + d
        x1, x2 = X(cur), X(nx)
        h = 32 + i * 10
        s += '<path d="M %.1f %d Q %.1f %d %.1f %d" fill="none" stroke="%s" stroke-width="2.4"/>' % (x1, y - 3, (x1 + x2) / 2, y - 3 - h * 2, x2, y - 3, col)
        s += '<polygon points="%.1f,%d %.1f,%d %.1f,%d" fill="%s"/>' % (x2, y - 3, x2 + (8 if d < 0 else -8), y - 14, x2 + (12 if d < 0 else -12), y - 4, col)
        s += text(((x1 + x2) / 2, y - 3 - h - 8), ('%d' % d) if d < 0 else ('+%d' % d), 14, col, 'middle', 'bold')
        cur = nx
        marks.append(cur)
    for i, v in enumerate(marks):
        s += dot((X(v), y), 5, BLU if i == 0 else (RED if i == len(marks) - 1 else '#000'))
        s += text((X(v), y + 34), str(v), 16, BLU if i == 0 else (RED if i == len(marks) - 1 else '#000'), 'middle', 'bold')
    return svg(W, 136, s)


def sign_card():
    return ('<table class="grid sg"><tr><th>かけ算・わり算の符号</th><th>答えの符号</th></tr>'
            '<tr><td>（＋）×（＋）</td><td class="r">＋</td></tr>'
            '<tr><td>（－）×（－）</td><td class="r">＋　← マイナスが 2 つで プラス</td></tr>'
            '<tr><td>（＋）×（－）、（－）×（＋）</td><td class="b">－</td></tr></table>')


def order_card(hl=()):
    items = ['（　）の中', '2 乗（小さい 2）', '×　÷', '＋　－']
    return '<div class="order">%s</div>' % ''.join(
        '<div class="ob%s"><span>%s</span>%s</div>' % (' on' if i in hl else '', '①②③④'[i], t) for i, t in enumerate(items))


def zfig():
    """平行線の錯角（Z の形）"""
    s = line((10, 30), (200, 30), '#000', 2) + line((10, 110), (200, 110), '#000', 2)
    P, Q = (150, 30), (60, 110)
    s += line((175, 5), (35, 135), '#000', 1.6)
    s += pline([(20, 30), P, Q, (190, 110)], RED, 3.4)
    s += angmark(P, (20, 30), Q, 20, ORG, 1.8, fill='#ffcc80') + angmark(Q, (190, 110), P, 20, ORG, 1.8, fill='#ffcc80')
    s += text((205, 30), '', 1) + text((100, 70), 'Z', 22, RED, 'middle', 'bold')
    s += text((116, 44), '●', 11, ORG) + text((92, 98), '●', 11, ORG)
    s += text((200, 18), '∥', 15, '#000')
    return svg(215, 140, s)


def tbl_mul(heads_r, heads_c, cells, fs=13):
    """かけ算の表（展開を目で見る）。cells[i][j] は KaTeX"""
    h = '<table class="t2" style="font-size:%spt"><tr><th>×</th>%s</tr>' % (fs, ''.join('<th>%s</th>' % m(c) for c in heads_c))
    for i, r in enumerate(heads_r):
        h += '<tr><th>%s</th>%s</tr>' % (m(r), ''.join('<td class="y">%s</td>' % m(c) for c in cells[i]))
    return h + '</table>'


def tbl(head, rows, fs=12.5, hl=()):
    """ふつうの表。head: 見出しのリスト、rows: 行のリスト（HTML）。hl: 黄色にする行番号"""
    h = '<table class="t2" style="font-size:%spt"><tr>%s</tr>' % (fs, ''.join('<th>%s</th>' % x for x in head))
    for i, r in enumerate(rows):
        h += '<tr>%s</tr>' % ''.join('<td%s>%s</td>' % (' class="y"' if i in hl else '', x) for x in r)
    return h + '</table>'


def dan(nums, upto):
    """通分のための「段」の表。nums の段を upto まで書き、共通の数を黄色に"""
    sets = [set(range(n, upto + 1, n)) for n in nums]
    common = set.intersection(*sets)
    h = '<table class="t2" style="font-size:12pt">'
    for n in nums:
        h += '<tr><th>%d の段</th>%s</tr>' % (n, ''.join('<td%s>%d</td>' % (' class="y"' if v in common else '', v) for v in range(n, upto + 1, n)))
    return h + '</table>'


def hikaku(a, b, la, lb, lc='同じ形の三角形'):
    """2 つの比を上下に（言葉と数）"""
    return ('<table class="t2" style="font-size:13pt"><tr><th>%s</th><td>%s</td><td>：</td><td>%s</td></tr>'
            '<tr><th>%s</th><td>%s</td><td>：</td><td>%s</td></tr></table>') % (la, a[0], a[1], lb, b[0], b[1])


ORDER_SIGN = None  # 予約


def d_order(hl=(1, 2, 3)):
    return dougu('計算の順番と、マイナスのかけ算', p('計算は、いつも<b>この順番</b>でする。') + order_card(hl) + sign_card())


def d_sqrt():
    return dougu('√ の 3 つのきまり',
                 p(r'<b>A</b>　同じ √ を 2 回かけると √ がとれる：\(\sqrt3\times\sqrt3=3\)')
                 + p(r'<b>B</b>　√ の中に同じ数が 2 つあれば、1 つにして外へ出す：\(\sqrt{2\times2\times3}=2\sqrt3\)')
                 + p(r'<b>C</b>　分母に √ があるときは、分母と分子に同じ √ をかけて消す：\(\dfrac{\square}{\sqrt3}=\dfrac{\square\times\sqrt3}{\sqrt3\times\sqrt3}\)'))


def d_line():
    return dougu('直線の式　\\(y=ax+b\\)', p(r'<b class="r">a（傾き）</b>：右へ 1 進むと、上へいくつ進むか（下がるときは −）。\(a=\dfrac{\text{上へ進む数}}{\text{右へ進む数}}\)')
                  + p(r'<b class="b">b（切片）</b>：直線が y 軸とぶつかるところの y の値'))


def d_menseki():
    return dougu('三角形の面積', calc([(r'\text{面積}=\dfrac{\text{底辺}\times\text{高さ}}{2}', '')], big=True))


def d_sanhei(fig=''):
    return dougu('三平方の定理', p('直角三角形では、直角をはさむ 2 辺をそれぞれ 2 乗してたすと、<b>いちばん長い辺（斜辺）の 2 乗</b>になる。')
                 + '<p style="font-size:14pt;text-align:center;font-weight:bold;margin:4px 0">底辺 × 底辺 ＋ 高さ × 高さ ＝ 斜辺 × 斜辺</p>' + '<p style="text-align:center;color:#2e7d32;font-size:10.5pt;margin:0">斜辺は直角の向かい側（いちばん長い辺）</p>', fig, 40)
