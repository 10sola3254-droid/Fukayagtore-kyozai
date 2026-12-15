# -*- coding: utf-8 -*-
"""2023 学力検査 大問1 ⑽〜⒃"""
from kit2 import *

YEL = '#fff59d'


# ---------- 座標平面 ----------
def plane(x0, y0, k, xr, yr, ky=None):
    ky = ky or k

    def P(x, y):
        return (x0 + x * k, y0 - y * ky)
    s = line(P(xr[0], 0), P(xr[1], 0), '#000', 1.2) + line(P(0, yr[0]), P(0, yr[1]), '#000', 1.2)
    s += L(P(xr[1], 0), 'x', 0, -9, 13) + L(P(0, yr[1]), 'y', 10, 2, 13) + L(P(0, 0), 'O', -9, 12, 13)
    return s, P


def curve(P, f, a, b, st=0.05, color='#000', w=1.8):
    pts = []
    x = a
    while x <= b + 1e-9:
        pts.append(P(x, f(x)))
        x += st
    return pline(pts, color, w)


# ---------- ⑽ 反比例と直線 ----------
def fig10(stage):
    s, P = plane(150, 120, 17, (-7.6, 6.5), (-6, 6.3))
    s += curve(P, lambda x: 6 / x, 0.96, 6.3) + curve(P, lambda x: 6 / x, -6.3, -0.96)
    A, B = P(-6, -1), P(2, 3)
    if stage == 0 or stage >= 3:
        s += line(P(-7.5, -1.75), P(6.3, 5.15), BLU if stage >= 3 else '#000', 2 if stage >= 3 else 1.5)
    if stage == 1:
        for (x, y), q in (((-6, -1), A), ((2, 3), B)):
            s += line(q, P(x, 0), '#888', 1, '3,3') + line(q, P(0, y), '#888', 1, '3,3')
        s += L(P(-6, 0), '−6', 0, -8, 12) + L(P(0, -1), '−1', 12, 4, 13, RED, 'bold')
        s += L(P(2, 0), '2', 0, 12, 12) + L(P(0, 3), '3', -10, 0, 13, RED, 'bold')
    if stage == 2:
        C = P(2, -1)
        s += pline([A, C, B], ORG, 2.4, '5,3') + L(cen(A, C), '右へ 8', 0, 13, 13, ORG, 'bold') + L(cen(C, B), '上へ 4', 26, 0, 13, ORG, 'bold')
    if stage >= 3:
        s += dot(P(0, 2), 4.5, RED) + L(P(0, 2), '切片 2', -26, -8, 12, RED, 'bold')
    s += dot(A, 4) + dot(B, 4) + L(A, 'A', -4, 14) + L(B, 'B', 12, 8)
    return svg(270, 230, s)


def p10(no='⑽'):
    h = head('関数', U1 + no, '反比例のグラフと直線の式')
    h += mondai(r'右の図において，曲線は関数 \(y=\dfrac{6}{x}\) のグラフで，曲線上の2点A，Bの \(x\) 座標はそれぞれ \(-6\)，2です。2点A，Bを通る直線の式を求めなさい。（4点）', fig10(0), 58) + answer(m(r'y=\dfrac{1}{2}x+2'))
    h += kata(['x 座標を反比例の式に代入して、A、B の y 座標を出す', '傾き＝（y の増加量）÷（x の増加量）', '1 点を代入して切片を出す'])
    st1 = step(1, 'A、B の座標を求める', calc([
        (r'A:\ y=\dfrac{6}{-6}=-1', 'A(−6, −1)'),
        (r'B:\ y=\dfrac{6}{2}=3', 'B(2, 3)'),
    ]), fig10(1), 58)
    st2 = step(2, '傾きと切片を求める', calc([
        (r'\text{傾き}=\dfrac{3-(-1)}{2-(-6)}=\dfrac{4}{8}=\dfrac{1}{2}', '右へ 8 進むと上へ 4'),
        (r'3=\dfrac{1}{2}\times2+b', 'B(2, 3) を代入'),
        (r'3=1+b,\quad b=2', ''),
        (r'y=\dfrac{1}{2}x+2', ''),
    ]), fig10(2) + fig10(3), 52)
    return problem([h, st1, st2 + miss([r'× x の増加量を \(2-6=-4\) にする → ○ \(2-(-6)=8\)', r'× A の y 座標を \(-6\div6\) で 1 にする → ○ 6÷(−6)＝−1'])])


# ---------- ⑾ 変域 ----------
def fig11(stage):
    s, P = plane(130, 200, 26, (-4.6, 4), (-0.8, 19.6), 9.5)
    s += curve(P, lambda x: 2 * x * x, -3.1, 3.1, 0.05, '#000', 1.6)
    if stage >= 1:
        for y in (2, 18):
            s += line(P(-4.4, y), P(0, y), '#bbb', 1, '3,3')
        s += L(P(0, 18), '18', 14, -2, 12, RED, 'bold') + L(P(0, 2), '2', 10, -4, 12)
        for x, y in ((1, 2), (-3, 18), (3, 18)):
            s += line(P(x, y), P(x, 0), '#888', 1, '3,3') + dot(P(x, y), 4, RED if x == -3 else ('#999' if x == 3 else BLU))
        s += L(P(1, 0), '1', 0, 13, 12, BLU, 'bold') + L(P(-3, 0), '−3', 0, 13, 13, RED, 'bold') + L(P(3, 0), '3', 0, 13, 12, '#999')
    if stage >= 2:
        s += line(P(-3, 0), P(1, 0), RED, 5) + L(P(-1, 0), 'x の変域', 0, 26, 12, RED, 'bold')
        s += line(P(0, 0), P(0, 18), ORG, 4)
    return svg(250, 230, s)


def p11(no='⑾'):
    h = head(r'関数 \(y=ax^2\)', U1 + no, 'y の変域から x の変域を決める')
    h += mondai(r'関数 \(y=2x^2\) について，\(x\) の変域が \(a\leqq x\leqq1\) のとき，\(y\) の変域は \(0\leqq y\leqq18\) となりました。このとき，\(a\) の値を求めなさい。（4点）') + answer(m('a=-3'))
    h += kata(['y＝18 になる x を求める（x＝3 と x＝−3）', 'y の最小値が 0 → x の変域に 0 が入っている → a は負の数', 'x＝1 のときは y＝2 なので、18 は左側（x＝−3）でとる'])
    st1 = step(1, 'y＝18 になる x を求める', calc([
        (r'18=2x^2', 'y に 18 を代入'),
        (r'x^2=9', '両辺を 2 でわる'),
        (r'x=\pm3', '2 乗して 9 になる数は 3 と −3'),
    ]), fig11(1), 52)
    st2 = step(2, 'グラフで a を決める', '<p>① y の最小値が <b>0</b> → x＝0 が変域に入る → <b>a は負</b>。</p>'
               '<p>② 右はしの x＝1 では y＝2×1²＝2（18 にならない）。</p>'
               '<p>③ だから y＝18 は左はしでとる → <b class="r">a＝−3</b>。</p>', fig11(2), 52)
    return problem([h, st1, st2 + miss(['× a＝3 → ○ a≦x≦1 の左はしなので、1 より小さい −3', '× 変域の y を 2〜18 にする → ○ 0 をまたぐので最小値は 0'])])


# ---------- ⑿ 台形と中点連結定理 ----------
TA, TD, TB, TC = (95, 25), (190, 25), (40, 165), (265, 165)
TE, TF = lerp(TA, TB, 0.5), lerp(TD, TC, 0.5)
TG = lerp(TA, TC, 0.5)


def fig12(stage):
    A, B, C, D, E, F, G = TA, TB, TC, TD, TE, TF, TG
    s = ''
    if stage == 2:
        s += poly([A, B, C], '#bbdefb', 'none', 0, 0.7)
    if stage == 3:
        s += poly([C, D, A], '#ffe0b2', 'none', 0, 0.8)
    s += poly([A, B, C, D]) + line(E, F)
    if stage >= 1:
        s += line(A, C, '#666', 1.4, '5,3') + dot(G, 3.5) + L(G, 'G', 2, -11, 13)
        s += tick(A, E, 1, RED) + tick(E, B, 1, RED)
    if stage >= 2:
        s += line(E, G, BLU, 3.4) + dim(B, C, '8cm', 16, BLU, 14, away=A)
    if stage == 2:
        s += L(cen(E, G), '4', 0, -10, 15, BLU, 'bold')
    if stage >= 3:
        s += line(G, F, ORG, 3.4) + dim(A, D, '5cm', 14, ORG, 14, away=C) + tick(A, G, 2, GRN) + tick(G, C, 2, GRN)
        s += L(cen(E, G), '4', 0, -10, 15, BLU, 'bold') + L(cen(G, F), '2.5', 0, -10, 15, ORG, 'bold')
    if stage == 0:
        s += ''
    s += L(A, 'A', -6, -9) + L(D, 'D', 6, -9) + L(B, 'B', -10, 8) + L(C, 'C', 10, 8) + L(E, 'E', -11, 0) + L(F, 'F', 11, 0)
    return svg(300, 195, s)


def p12(no='⑿'):
    h = head('平面図形', U1 + no, '台形と中点連結定理')
    h += mondai('右の図のような，AD＝5cm，BC＝8cm，AD∥BC である台形ABCDがあります。辺ABの中点をEとし，Eから辺BCに平行な直線をひき，辺CDとの交点をFとするとき，線分EFの長さを求めなさい。（4点）', fig12(0), 54) + answer(m(r'\dfrac{13}{2}') + ' cm（6.5cm）')
    h += CHUTEN
    h += kata(['対角線 AC をひき、EF との交点を G とする', '△ABC で中点連結定理 → EG＝BC の半分', '△CDA で中点連結定理 → GF＝AD の半分。EF＝EG＋GF'])
    st1 = step(1, '対角線 AC をひく', '<p>E は AB の中点で EG∥BC なので、G は AC の中点になる（AG＝GC）。</p>'
               '<p class="g">→ 三角形が 2 つできて、どちらにも中点連結定理が使える。</p>', fig12(1), 62)
    st2 = step(2, '△ABC で EG を求める', calc([(r'EG=\dfrac{1}{2}BC=\dfrac{1}{2}\times8=4', 'E・G は AB・AC の中点')]), fig12(2), 62)
    st3 = step(3, '△CDA で GF を求めて、たす', calc([
        (r'GF=\dfrac{1}{2}AD=\dfrac{1}{2}\times5=\dfrac{5}{2}', 'G・F は CA・CD の中点'),
        (r'EF=4+\dfrac{5}{2}=\dfrac{8}{2}+\dfrac{5}{2}=\dfrac{13}{2}', '4 を分母 2 の分数にしてたす'),
    ]), fig12(3), 62)
    return problem([h, st1, st2, st3 + miss(['× EF＝BC の半分＝4 → ○ 台形では AD の半分もたす', r'× \(\dfrac{8-5}{2}\) → ○ 上底と下底は たして 2 でわる（\(\dfrac{5+8}{2}\)）'])])


# ---------- ⒀ 硬貨 3 枚 ----------
def coin(p, v, r=13):
    col = '#c9a227' if v == 100 else '#b0b0b0'
    return circle(p, r, '#555', 1.4, col) + text(p, str(v), 11 if v == 100 else 12, '#000', 'middle', 'bold')


def tree13():
    rh, X = 26, [40, 120, 200]
    s = coin((X[0], 12), 100) + coin((X[1], 12), 50) + coin((X[2], 12), 50)
    s += text((288, 12), '合計', 13, '#333', 'middle', 'bold') + text((350, 12), '100円以上', 12, '#333', 'middle', 'bold')
    leaves = []
    for a in (1, 0):
        for b in (1, 0):
            for c in (1, 0):
                leaves.append((a, b, c))
    y0 = 44
    ys3 = [y0 + i * rh for i in range(8)]
    ys2 = [(ys3[2 * i] + ys3[2 * i + 1]) / 2 for i in range(4)]
    ys1 = [(ys2[2 * i] + ys2[2 * i + 1]) / 2 for i in range(2)]

    def mark(p, v):
        return text(p, '○' if v else '×', 17, BLU if v else ORG, 'middle', 'bold')
    ok = 0
    for i, a in enumerate((1, 0)):
        s += mark((X[0], ys1[i]), a)
        for j, b in enumerate((1, 0)):
            y2 = ys2[2 * i + j]
            s += line((X[0] + 12, ys1[i]), (X[1] - 12, y2), '#999', 1.2) + mark((X[1], y2), b)
            for k, c in enumerate((1, 0)):
                y3 = ys3[4 * i + 2 * j + k]
                s += line((X[1] + 12, y2), (X[2] - 12, y3), '#999', 1.2) + mark((X[2], y3), c)
                tot = 100 * a + 50 * b + 50 * c
                good = tot >= 100
                ok += good
                if good:
                    s += '<rect x="270" y="%.1f" width="105" height="22" rx="4" fill="#ffebee"/>' % (y3 - 11)
                s += text((288, y3), '%d円' % tot, 13, RED if good else '#666', 'middle', 'bold')
                s += text((350, y3), '○' if good else '×', 15, RED if good else '#999', 'middle', 'bold')
    return svg(385, int(ys3[-1] + 18), s)


def p13(no='⒀'):
    h = head('確率', U1 + no, '硬貨 3 枚：樹形図を全部かく')
    h += mondai('100円硬貨1枚と，50円硬貨2枚を同時に投げるとき，表が出た硬貨の合計金額が100円以上になる確率を求めなさい。ただし，硬貨の表と裏の出かたは，同様に確からしいものとします。（4点）') + answer(m(r'\dfrac{5}{8}'))
    h += kata(['50 円硬貨 2 枚は「1 枚目」「2 枚目」と区別する', '○＝表、×＝裏 で樹形図を全部かく（2×2×2＝8 通り）', '表の硬貨の金額をたして、100 円以上に○'])
    st1 = step(1, '樹形図をかいて、合計金額を出す', '<p><span style="color:%s;font-weight:bold">○＝表</span>　<span style="color:%s;font-weight:bold">×＝裏</span>　表の硬貨の金額だけをたす。</p>' % (BLU, ORG)
               + tree13())
    st2 = step(2, '確率を求める', calc([
        (r'\text{全部}=8\ \text{通り},\quad 100\text{円以上}=5\ \text{通り}', '樹形図の赤い○を数える'),
        (r'\dfrac{5}{8}', '（100円以上の数）÷（全部の数）を分数で'),
    ]))
    return problem([h, st1, st2 + miss(['× 50 円硬貨 2 枚を区別せず、全部を 6 通りにする → ○ 1 枚目・2 枚目を区別して 8 通り', '× 「100円より大きい」と読んで 100 円ちょうどを数えない → ○ 「以上」は 100 円もふくむ'])], nocol=True)


# ---------- ⒁ 球の切り口 ----------
def fig14(stage):
    O = (150, 150)
    R = 100
    s = circle(O, R, '#000', 1.6)
    y = O[1] - 4 / 7 * R
    xh = (R * R - (O[1] - y) ** 2) ** 0.5
    H, Pt = (O[0], y), (O[0] + xh, y)
    s += line((O[0] - xh - 40, y), (O[0] + xh + 40, y), '#555', 1.4)
    s += '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="12" fill="#e3f2fd" stroke="%s" stroke-width="1.6"/>' % (O[0], y, xh, BLU)
    s += dot(O, 3.5) + L(O, 'O', -12, 4)
    if stage >= 1:
        s += poly([O, H, Pt], '#fff59d', 'none', 0, 0.85)
        s += line(O, H, RED, 2.6) + line(O, Pt, GRN, 2.6) + line(H, Pt, ORG, 3) + rightmark(H, O, Pt, 9)
        s += dot(H, 3.5) + L(H, 'H', -12, -8) + dot(Pt, 3.5) + L(Pt, 'P', 10, -8)
        s += dim(O, H, '4', 14, RED, 14, away=Pt) + L(cen(O, Pt), '7', 12, 8, 15, GRN, 'bold')
        s += L(cen(H, Pt), 'r', 0, -14, 15, ORG, 'bold')
    return svg(300, 260, s)


def p14(no='⒁'):
    h = head('空間図形', U1 + no, '球の切り口の円の面積')
    h += mondai('半径7cmの球を，中心から4cmの距離にある平面で切ったとき，切り口の円の面積を求めなさい。（4点）', fig14(0), 50) + answer(m(r'33\pi\ \text{cm}^2'))
    h += SANHEI
    h += kata(['球を真横から見た図（円）にする', '中心 O・切り口の中心 H・切り口のはし P で直角三角形 OHP', '三平方の定理で 切り口の半径の 2 乗（r²）を出し、π をかける'])
    st1 = step(1, '真横から見た図で、直角三角形を見つける', '<p>OH＝4（中心から平面までの距離）<br>OP＝7（球の半径）<br>HP＝r（切り口の円の半径）</p>', fig14(1), 60)
    st2 = step(2, '三平方の定理で r² を出す', calc([
        (r'HP^2+OH^2=OP^2', '底辺²＋高さ²＝斜辺²'),
        (r'r^2+4^2=7^2', ''),
        (r'r^2+16=49', ''),
        (r'r^2=33', ''),
    ]) + '<p class="g">面積は π×r² なので、r を √33 にしなくてもそのまま使える。</p>')
    st3 = step(3, '面積を求める', calc([(r'\pi\times r^2=\pi\times33=33\pi\ (\text{cm}^2)', '円の面積＝π×半径×半径')]))
    return problem([h, st1, st2, st3 + miss(['× 半径を 7−4＝3 として 9π → ○ 直角三角形で三平方の定理', '× 斜辺を 4 にする → ○ 斜辺（直角の向かい）は球の半径 7'])])


# ---------- ⒂ グラフの符号 ----------
def mini15(a_up, b_pos, c_pos, label, hl=False):
    s, P = plane(70, 70, 15, (-4.2, 4.3), (-4.3, 4.3))
    k = 1.2 if a_up else -1.2
    s += curve(P, lambda x: k * x * x, -1.8, 1.8, 0.05, GRN, 2)
    b = 1 if b_pos else -1
    c = 1 if c_pos else -1
    s += line(P(-4, b * -4 + c), P(4, b * 4 + c), BLU, 2) + dot(P(0, c), 4, RED)
    s += L((70, 12), label, -50, 0, 17, '#000', 'bold')
    if hl:
        s = '<rect x="2" y="2" width="136" height="136" rx="6" fill="#ffebee" stroke="%s" stroke-width="2.5"/>' % RED + s
    return svg(140, 140, s)


def p15(no='⒂'):
    h = head('関数', U1 + no, 'グラフから a, b, c の符号を読む')
    figs = '<div style="display:flex;gap:2mm">%s</div>' % ''.join('<div style="width:24mm">%s</div>' % mini15(*t) for t in [
        (1, 1, 0, 'ア'), (1, 0, 1, 'イ'), (0, 1, 1, 'ウ'), (0, 0, 0, 'エ')])
    h += mondai(r'次のア〜エは，関数 \(y=ax^2\) のグラフと，一次関数 \(y=bx+c\) のグラフをコンピュータソフトを用いて表示したものです。ア〜エのうち，\(a\)，\(b\)，\(c\) がすべて同符号であるものを一つ選び，その記号を書きなさい。（4点）' + figs) + answer('エ')
    h += koushiki('グラフと符号', '<p><b style="color:%s">a</b>：放物線が上に開く → ＋、下に開く → −</p>'
                  '<p><b style="color:%s">b</b>（傾き）：右上がり → ＋、右下がり → −</p>'
                  '<p><b style="color:%s">c</b>（切片）：直線が y 軸と交わる点が O より上 → ＋、下 → −</p>' % (GRN, BLU, RED))
    tb = ('<table class="grid" style="font-size:11.5pt"><tr><th></th><th style="color:%s">a（放物線）</th><th style="color:%s">b（傾き）</th><th style="color:%s">c（切片）</th><th>判定</th></tr>' % (GRN, BLU, RED)
          + '<tr><td>ア</td><td>上に開く ＋</td><td>右上がり ＋</td><td>O より下 −</td><td>×</td></tr>'
          + '<tr><td>イ</td><td>上に開く ＋</td><td>右下がり −</td><td>O より上 ＋</td><td>×</td></tr>'
          + '<tr><td>ウ</td><td>下に開く −</td><td>右上がり ＋</td><td>O より上 ＋</td><td>×</td></tr>'
          + '<tr><td class="y">エ</td><td class="y">下に開く −</td><td class="y">右下がり −</td><td class="y">O より下 −</td><td class="y"><b class="r">全部 − ○</b></td></tr></table>')
    st1 = step(1, '1 つずつ a, b, c の符号を読む', '<div style="display:flex;gap:2mm;margin-bottom:1mm">%s</div>' % ''.join(
        '<div style="width:30mm">%s</div>' % mini15(*t) for t in [(1, 1, 0, 'ア'), (1, 0, 1, 'イ'), (0, 1, 1, 'ウ'), (0, 0, 0, 'エ', True)]) + tb)
    return problem([h, st1 + miss(['× c を「放物線と y 軸の交わる点」で見る → ○ c は直線 y＝bx＋c の切片（赤い点）', '× 「すべて ＋」だけをさがす → ○ 同符号は「全部 −」でもよい'])], nocol=True)


# ---------- ⒃ ヒストグラムと箱ひげ図 ----------
HIST = [(10, 2), (20, 3), (30, 4), (40, 6), (50, 2), (60, 1)]
BOX = {'ア': (13, 17, 34, 47, 65), 'イ': (13, 24, 36, 53, 65), 'ウ': (13, 26, 37, 45, 65)}


def hist16(mode):
    """1 人＝1 マス（番号つき）。mode 0: 番号だけ、1: 四分位の位置に色"""
    cw, sq = 46, 17
    x0, yb = 18, 150
    s = line((x0 - 4, yb), (x0 + cw * 6 + 6, yb), '#000', 1.6)
    n = 0
    col = {5: (GRN, '#c8e6c9'), 9: (RED, '#ffcdd2'), 10: (RED, '#ffcdd2'), 14: (BLU, '#bbdefb')}
    for i, (lo, f) in enumerate(HIST):
        bx = x0 + i * cw + 5
        for j in range(f):
            n += 1
            y = yb - (j + 1) * sq
            fill, c = '#eee', '#666'
            if mode and n in col:
                c, fill = col[n]
            s += '<rect x="%.1f" y="%.1f" width="%d" height="%d" fill="%s" stroke="%s" stroke-width="1.1"/>' % (bx, y, cw - 10, sq, fill, c)
            s += text((bx + (cw - 10) / 2, y + sq / 2), str(n), 11, '#222', 'middle', 'bold')
        s += text((x0 + i * cw, yb + 13), str(lo), 11, '#000')
    s += text((x0 + 6 * cw, yb + 13), '70', 11, '#000') + text((x0 + 6 * cw + 20, yb + 13), '（分）', 9, '#666')
    if mode:
        s += text((x0 + 1.5 * cw, 30), '第1四分位数＝5番目', 12, GRN, 'middle', 'bold')
        s += text((x0 + 3.5 * cw, 14), '中央値＝9・10番目の平均', 12, RED, 'middle', 'bold')
        s += text((x0 + 4.6 * cw, 30), '第3四分位数＝14番目', 12, BLU, 'middle', 'bold')
    return svg(x0 + cw * 6 + 44, yb + 20, s)


def boxes16(hl=None):
    W0, k = 40, 4.2
    X = lambda v: W0 + v * k
    s = ''
    if hl:
        s += '<rect x="%.1f" y="6" width="%.1f" height="140" fill="#e3f2fd"/>' % (X(40), 10 * k)
        s += '<rect x="%.1f" y="6" width="%.1f" height="140" fill="#fff3e0"/>' % (X(50), 10 * k)
        s += text((X(45), 162), '40〜50', 10, BLU, 'middle', 'bold')
    for v in range(0, 71, 10):
        s += line((X(v), 8), (X(v), 140), '#ddd', 0.8, '3,3') + text((X(v), 152), str(v), 10, '#666')
    for idx, nm in enumerate(['ア', 'イ', 'ウ']):
        mn, q1, md, q3, mx = BOX[nm]
        y = 30 + idx * 42
        s += text((14, y), nm, 15, '#000', 'middle', 'bold')
        s += line((X(mn), y), (X(q1), y)) + line((X(q3), y), (X(mx), y))
        s += line((X(mn), y - 8), (X(mn), y + 8)) + line((X(mx), y - 8), (X(mx), y + 8))
        s += '<rect x="%.1f" y="%d" width="%.1f" height="22" fill="#fff" stroke="#000" stroke-width="1.6"/>' % (X(q1), y - 11, X(q3) - X(q1))
        s += line((X(md), y - 11), (X(md), y + 11))
        if hl:
            ok = 40 <= q3 < 50
            s += dot((X(q3), y - 14), 5, BLU if ok else RED)
            s += text((X(q3) + 26, y - 15), ('○' if ok else '× %d台' % (q3 // 10 * 10)), 12, BLU if ok else RED, 'middle', 'bold')
    s += text((X(70) + 6, 152), '（分）', 9, '#666', 'start')
    return svg(X(70) + 40, 165, s)


def p16(no='⒃'):
    h = head('データの活用', U1 + no, 'ヒストグラムと箱ひげ図をくらべて説明する')
    h += mondai('右の図は，18人の生徒の通学時間をヒストグラムに表したものです。ア〜ウの箱ひげ図の中から，このヒストグラムに対応するものを選ぶ問題で，<br>'
                'Aさん「ヒストグラムから読みとることができる第1四分位数は，20分以上30分未満の階級に含まれているけれど，アの第1四分位数は10分以上20分未満で，異なっているから，アは対応していないね。」<br>'
                'Bさん「同じように， Ⅰ から，イも対応していないよ。」<br>Aさん「ということは，ヒストグラムに対応しているものはウだね。」<br>'
                '会話中の Ⅰ にあてはまる，イが対応していない理由を，ヒストグラムの階級にふれながら説明しなさい。（5点）', hist16(0) + boxes16(), 66)
    h += answer('（例）ヒストグラムから読みとることができる第3四分位数は，40分以上50分未満の階級に含まれているけれど，イの第3四分位数は50分以上60分未満で，異なっている')
    h += koushiki('四分位数の求め方（データが 18 個＝偶数のとき）',
                  '<p>① 小さい順に並べ、真ん中の 9 番目と 10 番目の平均が<b class="r">中央値</b>。前半 9 個・後半 9 個に分ける。</p>'
                  '<p>② 前半 9 個の真ん中（<b>5 番目</b>）が<b style="color:%s">第1四分位数</b>、後半 9 個の真ん中（<b>14 番目</b>）が<b style="color:%s">第3四分位数</b>。</p>' % (GRN, BLU))
    h += kata(['1 人＝1 マスにして、通学時間の短い人から 1〜18 の番号をつける', '第1四分位数（5番目）・中央値（9・10番目）・第3四分位数（14番目）がどの階級か見る', 'アと同じように、イの「ちがうところ」を階級でいう'])
    st1 = step(1, '1 人＝1 マスにして番号をつける', '<p>短い方から 1, 2, 3 … 18。四分位数の場所に色をつける。</p>' + qfig_n(list(range(1, 19)), box=False), '', 0) if False else \
        step(1, '1 人＝1 マスにして、四分位数の場所に色', '<p>短い方から 1, 2, 3 … 18 と番号をつける。</p>'
             '<p><b style="color:%s">5 番目</b>は 20〜30 の柱、<b style="color:%s">9・10 番目</b>は 30〜40 と 40〜50、<b style="color:%s">14 番目</b>は 40〜50 の柱にある。</p>' % (GRN, RED, BLU), hist16(1), 92)
    st2 = step(2, '箱ひげ図の第3四分位数（箱の右はし）をくらべる', '<p>ヒストグラムの第3四分位数は <b style="color:%s">40 分以上 50 分未満</b>。</p>'
               '<p>イの箱の右はしは 50 分以上 60 分未満 → <b class="r">ちがう</b>。ウは 40〜50 → 同じ。</p>' % BLU, boxes16(True), 92)
    t = toan(['ヒストグラムから読みとることができる第3四分位数は，40分以上50分未満の階級に含まれているけれど，イの第3四分位数は50分以上60分未満で，異なっている'], '5')
    return problem([h, st1, st2 + miss(['× 「イは箱が右にある」だけ → ○ 第3四分位数が「どの階級か」を、ヒストグラムとイの両方について書く', '× 中央値でくらべる → ○ 中央値はイもヒストグラムも 30〜50 の間で、ちがいが言えない']), t], nocol=True)
