# -*- coding: utf-8 -*-
"""2024 学力 ⒂⒃・大問4 を図中心に作り直し（ひろの修正 2026-12-06）"""
from kit import *
from y24d import two_tri, box3d, side
import y24z as Z
YEL = '#fff59d'
GRY = '#bdbdbd'


# ================= ⒂ 規則性 =================
def tri15(n, num=True, new=False, a=64):
    """n 個の正三角形。重なる小三角形＝灰色、重ならない小三角形＝黄色（番号つき）"""
    h = a * 0.866
    x0, y0 = 16, 16 + h
    s = ''
    k = 0
    smalls = []
    for j in range(n + 1):           # 下の段の上向き小三角形
        bx = x0 + j * a / 2
        T = [(bx, y0), (bx + a / 2, y0), (bx + a / 4, y0 - h / 2)]
        smalls.append((T, 1 <= j <= n - 1))
    for i in range(n):               # 各三角形の 下向き・上の小三角形
        bx = x0 + i * a / 2
        smalls.append(([(bx + a / 4, y0 - h / 2), (bx + 3 * a / 4, y0 - h / 2), (bx + a / 2, y0)], False))
        smalls.append(([(bx + a / 4, y0 - h / 2), (bx + 3 * a / 4, y0 - h / 2), (bx + a / 2, y0 - h)], False))
    for T, gray in smalls:
        s += poly(T, GRY if gray else YEL, '#888', 0.8, 0.95)
    for T, gray in smalls:
        if not gray and num:
            k += 1
            c = (sum(p[0] for p in T) / 3, sum(p[1] for p in T) / 3)
            s += L(c, str(k), 0, 1, 10, '#795548', 'bold')
    for i in range(n):
        bx = x0 + i * a / 2
        col, w = (RED, 2.6) if (new and i == n - 1) else ('#000', 1.6)
        s += poly([(bx, y0), (bx + a, y0), (bx + a / 2, y0 - h)], 'none', col, w)
    W = int(x0 * 2 + a + (n - 1) * a / 2)
    return svg(W, int(h + 32), s)


def leg15(g, y):
    return ('<p style="margin:1mm 0"><span style="background:%s;border:1px solid #888;padding:0 2mm">灰色</span> 重なる部分 <b>%s</b> つ　'
            '<span style="background:%s;border:1px solid #888;padding:0 2mm">黄色</span> 重ならない部分 <b>%s</b> つ</p>' % (GRY, g, YEL, y))


def p15(no='⒂'):
    h = head('規則性', U1 + no, '重なる部分と重ならない部分の面積の比')
    h += mondai('直線ℓ上に1辺が8cmの正三角形を，底辺が4cmずつ重なるようにかいていきます。正三角形を \\(x\\) 個かいたとき，かげをつけた重なる部分と重ならない部分の面積の比が 2：5 になりました。このとき，\\(x\\) の値を求めなさい。（4点）', Z.fig15(3, False), 54) + answer(m('x=9'))
    h += kata(['1 辺 4cm の小さい正三角形 1 つを「1」として数える（面積の比は個数の比）', '1 個・2 個・3 個…と図をかいて、灰色と黄色の数の増え方を見る', 'x 個のときを式にして、比の式で解く'])
    st1 = step(1, '1 個のとき：小さい正三角形 4 つ分', '<p>大きい正三角形（1 辺 8cm）は、小さい正三角形（1 辺 4cm）がちょうど <b>4 つ</b>。</p>' + leg15(0, 4), tri15(1), 34)
    st2 = step(2, '2 個のとき', '<p>重なる所（灰色）が 1 つできる。黄色を数えると 6 つ。</p>' + leg15(1, 6), tri15(2, new=True), 44)
    st3 = step(3, '3 個のとき', '<p>もう 1 個ふやすと、灰色が 1 つ、黄色が 2 つふえる。</p>' + leg15(2, 8), tri15(3, new=True), 54)
    tb = ('<table class="grid"><tr><th>正三角形の数</th><td>1</td><td>2</td><td>3</td><td>4</td><td>…</td><td class="y"><b>x</b></td></tr>'
          '<tr><th style="background:%s">灰色（重なる）</th><td>0</td><td>1</td><td>2</td><td>3</td><td>…</td><td class="y"><b>x−1</b></td></tr>'
          '<tr><th style="background:%s">黄色（重ならない）</th><td>4</td><td>6</td><td>8</td><td>10</td><td>…</td><td class="y"><b>2x＋2</b></td></tr></table>' % (GRY, YEL))
    st4 = step(4, '表にして、x 個のときを式にする', tb + '<p>1 個ふやすごとに 灰色 <b>＋1</b>、黄色 <b>＋2</b>（赤わくの三角形）。</p>' + calc([
        (r'\text{灰色}=x-1', '個数より 1 少ない'),
        (r'\text{黄色}=4+2(x-1)=2x+2', '1 個のとき 4、そこから ＋2 が (x−1) 回'),
    ]), tri15(4, num=False, new=True), 50)
    st5 = step(5, '比の式を解く', calc([
        (r'(x-1):(2x+2)=2:5', '灰色：黄色＝2：5'),
        (r'5(x-1)=2(2x+2)', '外側の積＝内側の積'),
        (r'5x-5=4x+4', ''),
        (r'x=9', ''),
    ]) + why('確かめ：x＝9 のとき 灰色 8、黄色 20 → 8：20＝2：5 ○'))
    return problem([h, st1, st2, st3, st4, st5 + miss(['× 黄色を 4x−(x−1) とする → ○ 灰色は 2 つの三角形のどちらにも入っている。図で数えると 2x＋2', '× 比を 灰色：全体 にする → ○ 問題は 重なる部分：重ならない部分'])])


# ================= ⒃ 箱ひげ図 =================
def X16(v):
    return 70 + v * 11


def bp(y, vals, col='#000', fill='#fff', lab=True, lcol=None):
    mn, q1, md, q3, mx = vals
    X = X16
    s = line((X(mn), y), (X(q1), y), col) + line((X(q3), y), (X(mx), y), col)
    s += line((X(mn), y - 8), (X(mn), y + 8), col) + line((X(mx), y - 8), (X(mx), y + 8), col)
    s += '<rect x="%.1f" y="%d" width="%.1f" height="24" fill="%s" stroke="%s" stroke-width="1.8"/>' % (X(q1), y - 12, X(q3) - X(q1), fill, col)
    s += line((X(md), y - 12), (X(md), y + 12), col, 1.8)
    return s


def axis16(ybot, ytop=10):
    s = ''
    for v in range(0, 33, 2):
        s += line((X16(v), ytop), (X16(v), ybot), '#e0e0e0', 0.8, '3,3') + text((X16(v), ybot + 12), str(v), 10, '#666')
    s += text((X16(32) + 8, ybot + 12), '（日後）', 10, '#666', 'start')
    return s


def fig16_parts():
    """箱ひげ図の 5 つの値と、データが 4 等分されること"""
    y = 80
    mn, q1, md, q3, mx = 13, 18, 20, 22, 30
    X = lambda v: 40 + (v - 12) * 23
    s = line((X(mn), y), (X(q1), y)) + line((X(q3), y), (X(mx), y)) + line((X(mn), y - 8), (X(mn), y + 8)) + line((X(mx), y - 8), (X(mx), y + 8))
    s += '<rect x="%.1f" y="%d" width="%.1f" height="24" fill="#fff" stroke="#000" stroke-width="1.8"/>' % (X(q1), y - 12, X(q3) - X(q1)) + line((X(md), y - 12), (X(md), y + 12), '#000', 1.8)
    names = [('最小値', 13, '#000'), ('第1四分位数', 18, GRN), ('中央値', 20, '#000'), ('第3四分位数', 22, BLU), ('最大値', 30, '#000')]
    tops = [16, 16, 40, 16, 16]
    for (nm, v, c), ty in zip(names, tops):
        s += line((X(v), ty + 8), (X(v), y - 13), c, 1.4) + text((X(v), ty), nm, 12, c, 'middle', 'bold')
    # 4 等分のかっこ
    for a, b in [(13, 18), (18, 20), (20, 22), (22, 30)]:
        s += '<path d="M%.1f,%d q0,8 6,8 L%.1f,%d q6,0 6,8 q0,-8 6,-8 L%.1f,%d q-6,0 -6,-8" fill="none" stroke="%s" stroke-width="1.2"/>' % (
            X(a) + 1, 102, (X(a) + X(b)) / 2 - 6, 110, X(b) - 7, 110, ORG)
        s += text(((X(a) + X(b)) / 2, 128), '4分の1', 11, ORG, 'middle', 'bold')
    s += text((X(13) - 6, 150), 'データを小さい順に並べて、年の数を 4 等分するさかい目', 12, ORG, 'start')
    return svg(470, 162, s)


def fig16_early():
    """何日後が小さい ＝ 早い"""
    X = X16
    s = line((X(0), 40), (X(32), 40), '#000', 1.6)
    for v in range(0, 33, 4):
        s += line((X(v), 35), (X(v), 45), '#000', 1.2) + text((X(v), 58), str(v), 10, '#333')
    s += text((X(0), 18), '3月15日（基準日）', 11, RED, 'middle', 'bold') + dot((X(0), 40), 4, RED)
    s += line((X(20), 80), (X(6), 80), GRN, 3) + '<polygon points="%.1f,80 %.1f,74 %.1f,86" fill="%s"/>' % (X(5), X(9), X(9), GRN)
    s += text((X(13), 96), '左へ ＝ 基準日に近い ＝ 開花が早い', 12, GRN, 'middle', 'bold')
    s += line((X(22), 80), (X(30), 80), '#999', 2.4) + '<polygon points="%.1f,80 %.1f,74 %.1f,86" fill="#999"/>' % (X(31), X(28), X(28))
    s += text((X(27), 96), '右へ ＝ おそい', 11, '#777', 'middle', 'bold')
    return svg(470, 108, s)


def fig16_read(which):
    """期間①・② の四分位数を目盛りまで点線でおろして読む"""
    X = X16
    data = {1: ('期間①', (13, 22, 24, 26, 30)), 2: ('期間②', (13, 18, 20, 22, 30))}
    s = ''
    ys = {1: 46, 2: 100}
    ybot = 140
    s += axis16(ybot)
    for k in (1, 2):
        nm, v = data[k]
        on = which in (k, 3, 4)
        s += text((32, ys[k]), nm, 13, '#000' if on else '#bbb', 'middle', 'bold')
        s += bp(ys[k], v, '#000' if on else '#ccc', '#fff')
        if on and which != 3 or (which == 4):
            for q, c in ((v[1], GRN), (v[3], BLU)):
                s += line((X(q), ys[k] + 12), (X(q), ybot), c, 1.6, '4,3') + (dot((X(q), ys[k] - 12), 4, c) if k == 2 or which == 1 else line((X(q), ys[k] - 20), (X(q), ys[k] - 12), c, 1.6))
                ly = ybot - 30 if (k == 2 or which == 1) else ys[k] - 38
                s += '<rect x="%.1f" y="%d" width="26" height="18" rx="3" fill="#fff" stroke="%s" stroke-width="1.6"/>' % (X(q) - 13, ly, c) + text((X(q), ly + 9), str(q), 12, c, 'middle', 'bold')
    if which == 3:
        for (a, b, c, yy) in ((22, 18, GRN, 0), (26, 22, BLU, 0)):
            s += dot((X(a), 28), 4, c) + dot((X(b), 88), 4, c)
            s += line((X(a), 28), (X(b) + 3, 84), c, 2.2) + '<polygon points="%.1f,88 %.1f,79 %.1f,81" fill="%s"/>' % (X(b), X(b) + 2, X(b) + 8, c)
        s += '<rect x="%.1f" y="112" width="%.1f" height="14" fill="%s" fill-opacity="0.25"/>' % (X(18), X(26) - X(18), GRN)
        s += text((X(32) + 6, 50), '第1四分位数', 11, GRN, 'start', 'bold') + text((X(32) + 6, 64), '22 → 18', 12, GRN, 'start', 'bold')
        s += text((X(32) + 6, 86), '第3四分位数', 11, BLU, 'start', 'bold') + text((X(32) + 6, 100), '26 → 22', 12, BLU, 'start', 'bold')
        s += line((X(24), 120), (X(14), 120), GRN, 3) + '<polygon points="%.1f,120 %.1f,114 %.1f,126" fill="%s"/>' % (X(13), X(17), X(17), GRN)
        s += text((X(10), 120), '早い', 12, GRN, 'end', 'bold')
    return svg(540, 160, s)


def p16(no='⒃'):
    h = head('データの活用', U1 + no, '箱ひげ図をくらべて説明する')
    h += mondai('桜の開花日を，3月15日を基準日としてその何日後に開花したかを，期間①（1961〜1975年）と期間②（1976〜1990年）などの15年ごとに箱ひげ図に表しました。期間①と期間②の箱ひげ図は，最も早い開花日と最も遅い開花日が同じ位置です。「期間①と期間②の箱ひげ図を比べると， Ⅰ から，期間①より期間②の方が，開花日は早くなっているといえる」の Ⅰ にあてはまる理由を，<b>第1四分位数，第3四分位数</b>という二つの語を使って説明しなさい。（5点）') + answer('（例）期間①より期間②の方が，第1四分位数，第3四分位数ともに基準日に近い')
    h += kata(['箱ひげ図の 5 つの値の場所を図でおさえる', '期間①・期間② の箱のはし（第1・第3四分位数）を目盛りまでおろして読む', '矢印でくらべる：左へ動いた ＝ 早くなった'])
    st1 = step(1, '箱ひげ図のどこが何か', fig16_parts())
    st2 = step(2, '目盛りの見方：左ほど早い', fig16_early())
    st3 = step(3, '箱のはしを目盛りまでおろして読む', fig16_read(4) + '<p>期間①：<span class="g">第1四分位数 22</span>、<span class="b">第3四分位数 26</span>　期間②：<span class="g">第1四分位数 18</span>、<span class="b">第3四分位数 22</span></p>')
    st5 = step(4, '矢印でくらべる', fig16_read(3) + '<p>箱がまるごと<b>左（基準日の方）</b>へ動いた → 第1四分位数も第3四分位数も小さい → 早くなった。</p>')
    t = toan(['期間①より期間②の方が，第1四分位数，第3四分位数ともに基準日に近い（小さい）'], '5')
    return problem([h, st1, st2, st3, st5 + miss(['× 中央値だけでくらべる → ○ 問題の指示どおり「第1四分位数」「第3四分位数」の 2 つの語を使う', '× 「箱が左にある」だけ → ○ どちらの値も小さい（基準日に近い）と書く']), t], nocol=True)


# ================= 大問4 =================
def sidev():
    """tilt='v' の点の座標（side() と同じ計算）"""
    k = 17
    pts = {'E': (0, 0), 'F': (6, 0), 'B': (6, 12), 'A': (0, 12)}
    ang_fa = math.atan2(12, -6)
    rr = math.pi / 2 - ang_fa

    def T(p):
        x, y = p[0] - 6, p[1]
        return (x * math.cos(rr) - y * math.sin(rr), x * math.sin(rr) + y * math.cos(rr))
    x0, y0 = 130, 270
    S = lambda p: (x0 + p[0] * k, y0 - p[1] * k)
    P = {n: S(T(p)) for n, p in pts.items()}
    P['J'] = S(T((0, 9)))
    P['I'] = (x0, P['B'][1])
    return P


def sfig(hl, extra=''):
    """側面の図。hl：'aef'（△AEF）、'abj'（△ABJ）、'ai'（底辺 BJ と高さ AI）、'fi'（AF＝AI＋IF）、'area'（水の面積）"""
    P = sidev()
    A, B, E, F, J, I = (P[n] for n in 'ABEFJI')
    s = ''
    if hl == 'area':
        s += poly([F, B, J, E], '#90caf9', BLU, 1.6, 0.7) + poly([A, B, J], '#ffcdd2', RED, 1.6, 0.8)
        s += L(((F[0] + B[0] + J[0] + E[0]) / 4, (F[1] + B[1] + J[1] + E[1]) / 4), '72−9', 0, 0, 14, BLU, 'bold')
        s += L(((A[0] + B[0] + J[0]) / 3, (A[1] + B[1] + J[1]) / 3), '9', 0, 0, 13, RED, 'bold')
    s += poly([A, B, F, E], 'none', '#000', 1.6)
    s += line((10, 270), (290, 270), '#555', 1.2)
    if hl == 'aef':
        s += poly([A, E, F], '#fff59d', ORG, 2, 0.8) + rightmark(E, A, F, 9, ORG)
        s += L(lerp(A, E, 0.5), '12', -14, 0, 14, ORG, 'bold') + L(lerp(E, F, 0.5), '6', -6, 12, 14, ORG, 'bold') + L(lerp(A, F, 0.5), 'AF', 16, 0, 14, ORG, 'bold')
    if hl == 'abj':
        s += poly([A, B, J], '#ffcdd2', RED, 2, 0.8) + rightmark(A, B, J, 9, RED)
        s += L(lerp(A, B, 0.5), '6', 6, -10, 14, RED, 'bold') + L(lerp(A, J, 0.5), '3', -12, -2, 14, RED, 'bold') + L(lerp(B, J, 0.5), 'BJ', 0, 14, 14, RED, 'bold')
    if hl == 'ai':
        s += poly([A, B, J], '#ffcdd2', RED, 1.6, 0.6) + line(B, J, RED, 3) + line(A, I, PURPLE, 3) + rightmark(I, A, B, 8, PURPLE)
        s += L(lerp(B, J, 0.5), 'BJ＝3√5', 0, 14, 12, RED, 'bold') + L(lerp(A, I, 0.5), 'AI', 14, -2, 13, PURPLE, 'bold')
    if hl == 'fi':
        s += line(A, I, PURPLE, 4) + line(I, F, GRN, 4)
        s += L(lerp(A, I, 0.5), 'AI', -18, 0, 14, PURPLE, 'bold') + L(lerp(I, F, 0.5), 'FI', -18, 0, 14, GRN, 'bold')
        s += L((F[0] + 40, F[1] - 30), 'AF＝6√5', 0, 0, 12, '#000', 'bold')
    if hl in ('ai', 'fi', 'abj', 'area'):
        s += line(B, J, BLU, 1.6) if hl != 'ai' else ''
    if hl in ('ai', 'fi'):
        s += dot(I, 4, PURPLE) + L(I, 'I', 10, 10, 13, PURPLE, 'bold')
    if hl != 'aef':
        s += dot(J, 3.5) + L(J, 'J', -12, 0, 13)
    s += extra
    for n, p, d in [('A', A, (-6, -10)), ('B', B, (12, 0)), ('E', E, (-12, 0)), ('F', F, (0, 14))]:
        s += L(p, n, d[0], d[1], 14)
    x1, x2 = E[0] - 28, B[0] + 28
    return svg(int(x2 - x1), 285, '<g transform="translate(%.1f,-2)">%s</g>' % (-x1, s))


def tilt_fig():
    """直方体 → 正面 ABFE だけ見る"""
    return hstack(figbox(box3d(), 24), '<div style="font-size:18pt;color:%s">→</div>' % ORG, figbox(side(0), 36), gap=3)


def vol_fig():
    """水の部分（台形 BFEJ）× 奥行き 6"""
    o, dx, dy = (40, 230), 40, -28
    P = sidev()
    # 側面を小さくして奥行きをつける
    sc = 0.62
    base = P['F']
    M = lambda p: (o[0] + 60 + (p[0] - base[0]) * sc, o[1] + (p[1] - base[1]) * sc)
    A, B, E, F, J = (M(P[n]) for n in 'ABEFJ')
    D = lambda p: (p[0] + dx, p[1] + dy)
    s = poly([D(F), D(B), D(J), D(E)], '#bbdefb', BLU, 1.2, 0.5, '4,3')
    s += poly([F, B, D(B), D(F)], '#90caf9', BLU, 1.2, 0.5) + poly([B, J, D(J), D(B)], '#e3f2fd', BLU, 1.2, 0.7)
    s += poly([F, B, J, E], '#90caf9', BLU, 1.8, 0.75)
    s += poly([A, B, J], '#ffcdd2', RED, 1.2, 0.6)
    s += L(lerp(F, D(F), 0.5), '奥行き 6', 34, 6, 12, ORG, 'bold')
    s += L(((F[0] + B[0] + J[0] + E[0]) / 4, (F[1] + B[1] + J[1] + E[1]) / 4), '63', 0, 0, 14, '#0d47a1', 'bold')
    return svg(240, 250, s)


def d41(no='⑴', unit='大問4'):
    import y24d as D
    h = head('空間図形', unit + no, '容器を傾けたときに残る水の体積')
    h += mondai('1辺6cmの正方形を底面とし，高さが12cmの透明でふたのない直方体の容器ABCD−EFGHを水で満たし，水平な床の上に置きました。辺FGを床につけたまま，線分AFが床と垂直になるように容器を傾けて，水をこぼしました。容器に残っている水の体積を求めなさい。（6点）',
                '<div style="display:flex;gap:2mm">%s%s</div>' % (figbox(box3d(), 26), figbox(side(0), 38)), 66) + answer(m(r'378\ \text{cm}^3'))
    h += kata(['正面（長方形 ABFE）だけを平面の図にして考える', '水は口の低い方 B からこぼれる → 水面は B を通る水平線。AE との交点 J', '△JAB∽△FEA で AJ → 水の面積 × 奥行き 6'])
    st0 = step(1, '立体を、正面の長方形 ABFE で見る', '<p>どの断面も同じ形なので、正面（長方形 ABFE）を見れば水の形がわかる。奥行きは 6。</p>' + tilt_fig())
    st1 = step(2, '水面は B を通る水平な線', '<p>口 AB のうち B の方が低い。水は B からこぼれるので、水面は B を通る水平線。AE との交点を J とする。</p>', side(1), 58)
    A, B, E, F, J = (sidev()[n] for n in 'ABEFJ')
    z = lambda p: complex(*p)
    zA, zJ, zB, zE, zF, zA2 = z(A), z(J), z(B), z(E), z(F), z(A)
    k1 = 1.3
    T1 = [zA, zA + (zJ - zA) * k1, zA + (zB - zA) * k1]
    r = (zJ - zA) / (zF - zE) * k1 * 2
    T2 = [zA + (w - zE) * r for w in (zE, zF, zA2)]
    if abs(T2[2] - T1[2] * 1 - (T1[2] - zA)) > abs((T2[2] - zA) - 2 * (T1[2] - zA)) + 1e-6:
        pass
    if abs((T2[2] - zA) - 2 * (T1[2] - zA)) > 1:
        rc = (zJ - zA).conjugate() and ((zJ - zA) / (zF - zE).conjugate() * k1 * 2)
        T2 = [zA + (w - zE).conjugate() * rc for w in (zE, zF, zA2)]
    T1 = [(w.real, w.imag) for w in T1]
    T2 = [(w.real, w.imag) for w in T2]
    st2 = step(3, '△JAB と △FEA を同じ向きに並べて AJ', two_tri(T1, T2, 'AJB', 'EFA', '∽', marks=False) + calc([
        (r'\angle JAB=\angle FEA=90^\circ', '長方形の角（直角どうし）'),
        (r'\angle ABJ=\angle EAF', 'どちらも 90°−∠BAF'),
        (r'AJ:AB=FE:EA', '対応する辺の比'),
        (r'AJ:6=6:12', ''),
        (r'12\times AJ=6\times6,\quad AJ=3', '外側の積＝内側の積'),
    ]), side(2), 46)
    st4 = step(4, '水の面積', calc([
        (r'\text{長方形}\ ABFE=6\times12=72', ''),
        (r'\triangle ABJ=\dfrac{1}{2}\times6\times3=9', 'こぼれた部分（赤）'),
        (r'72-9=63', '水の部分（青）'),
    ]), sfig('area'), 50)
    st5 = step(5, '奥行き 6 をかけて体積', calc([(r'63\times6=378\ (\text{cm}^3)', '底面 63 の角柱')]), vol_fig(), 46)
    return problem([h, st0, st1, st2, st4, st5 + miss(['× 水面を A を通る線にする → ○ 低い方の B から水がこぼれる', '× 奥行き 6 をかけ忘れる（63 と答える）'])])


def d42(no='⑵', unit='大問4'):
    h = head('空間図形', unit + no, '床から水面までの高さ')
    h += mondai('⑴ のとき，水面と線分AFとの交点をIとします。床から水面までの高さFIを求めなさい。（4点）', side(3), 40) + answer(m(r'\dfrac{24\sqrt5}{5}\ \text{cm}'))
    h += SANHEI
    h += kata(['FI＝AF−AI。まず AF を △AEF の三平方で', '△ABJ の面積（9）を「底辺 BJ × 高さ AI ÷ 2」でも表して AI', 'AF から AI をひく'])
    st1 = step(1, 'AF：△AEF で三平方', calc([
        (r'AF^2=12^2+6^2=144+36=180', '黄色の直角三角形'),
        (r'AF=\sqrt{180}=6\sqrt5', '180＝6×6×5'),
    ]) + rladder(180), sfig('aef'), 50)
    st2 = step(2, 'BJ：△ABJ で三平方', calc([
        (r'BJ^2=6^2+3^2=36+9=45', '赤の直角三角形（AJ＝3 は⑴）'),
        (r'BJ=\sqrt{45}=3\sqrt5', '45＝3×3×5'),
    ]) + rladder(45), sfig('abj'), 50)
    st3 = step(3, '△ABJ の面積を 2 通りで見て AI', calc([
        (r'\triangle ABJ=\dfrac{1}{2}\times6\times3=9', '底辺 AB・高さ AJ（⑴）'),
        (r'\dfrac{1}{2}\times3\sqrt5\times AI=9', '底辺 BJ・高さ AI（紫）で見ても同じ 9'),
        (r'AI=\dfrac{18}{3\sqrt5}=\dfrac{6}{\sqrt5}=\dfrac{6\sqrt5}{5}', '両辺を 2 倍して 3√5 でわる。有理化'),
    ]), sfig('ai'), 50)
    st4 = step(4, 'FI＝AF−AI', calc([
        (r'FI=6\sqrt5-\dfrac{6\sqrt5}{5}', '黒の全体 − 紫'),
        (r'=\dfrac{30\sqrt5}{5}-\dfrac{6\sqrt5}{5}=\dfrac{24\sqrt5}{5}', '6√5 は分母 5 にそろえる'),
    ]), sfig('fi'), 50)
    return problem([h, st1, st2, st3, st4 + miss(['× FI＝9（AE 上の長さ）とする → ○ FI は AF 上の長さ', '× 分母に √5 を残す → ○ 有理化する'])])
