# -*- coding: utf-8 -*-
"""2022 学力検査 大問2（作図・関数）、大問3（確率）、大問4（円と接線）。学校選択と共通のものは unit を変えて使う"""
import math
from kit2 import *
from y23z import plane, curve
from y24d import two_tri, rot

YEL = '#fff59d'


# ---------- 2⑴ 中心角 90° の点 C の作図 ----------
SA, SB, SO, SR = (40, 190), (240, 190), (140, 190), 100


def fig_g21(stage):
    A, B, O = SA, SB, SO
    s = '<path d="M%.1f %.1f A%d %d 0 0 1 %.1f %.1f" fill="none" stroke="#000" stroke-width="1.6"/>' % (*A, SR, SR, *B) + line(A, B)
    C = (O[0], O[1] - SR)
    rr = 145
    X = circ_inter(A, rr, B, rr)
    X = X[0] if X[0][1] < X[1][1] else X[1]
    if stage >= 1:
        s += arc_around(A, rr, X, 14, BLU) + arc_around(B, rr, X, 14, ORG) + dot(X, 3, '#555') + L(X, '交点', 22, 0, 12, '#555', 'bold')
    if stage >= 2:
        s += line(O, (O[0], X[1] - 8), GRN, 1.8) + rightmark(O, B, C, 10, GRN)
    if stage >= 3:
        s += line(A, C, RED, 2.2) + dot(C, 5, RED) + L(C, 'C', -14, -6, 16, RED, 'bold')
        s += dim(A, O, '1', 12, BLU, 13, side=-1, away=C) + L(cen(A, C), '√2', -16, -6, 14, RED, 'bold')
    s += dot(O, 3.5) + L(A, 'A', -10, 12) + L(B, 'B', 10, 12) + L(O, 'O', 0, 16)
    return svg(280, 215, '<g transform="translate(0,-8)">%s</g>' % s)


def g21(no='⑴', unit='大問2'):
    h = head('作図', unit + no, 'AO：AC＝1：√2 → ∠AOC＝90°')
    h += mondai('下の図は，OAを半径とする中心角180°のおうぎ形です。\\(\\overset{\\frown}{AB}\\) 上に点Cをとるとき，AO：AC＝1：√2 となる点Cをコンパスと定規を使って作図しなさい。ただし，作図するためにかいた線は，消さないでおきなさい。（5点）', fig_g21(0), 60) + answer('O を通り AB に垂直な直線と弧 AB の交点が C')
    h += kata(['OA＝OC（半径）なので △AOC は二等辺三角形', '1：1：√2 は 直角二等辺三角形の辺の比 → ∠AOC＝90°', 'O で AB に垂直な直線（AB の垂直二等分線）をひき、弧との交点が C'])
    st1 = step(1, 'C はどんな点かを考える', '<p>OA：OC：AC＝1：1：√2 → <b>直角二等辺三角形</b>（直角は O）。</p><p>だから OC は AB に<b class="r">垂直</b>。O は AB の中点なので、AB の垂直二等分線をかけばよい。</p>', fig_g21(3), 60)
    st2 = step(2, 'A、B を中心に同じ半径の弧をかく', '<p>コンパスを AO より大きく開き、A（青）と B（オレンジ）を中心に弧をかいて、交点をつくる。</p>', fig_g21(1), 60)
    st3 = step(3, '交点と O を結び、弧との交点が C', '<p>交点と O を通る直線（緑）をひく。これが AB の垂直二等分線。弧 AB との交点が <b class="r">C</b>。</p>', fig_g21(3), 60)
    return problem([h, st1, st2, st3 + miss(['× 弧 AB を 2 等分する点をあてずっぽうにとる → ○ 垂直二等分線で作図する', '× 作図の線を消す → ○ 消さない'])], nocol=True)


# ---------- 2⑵ 放物線と平行四辺形 ----------
def fig_g22(stage):
    a = 2 / 9
    s, P = plane(150, 215, 18, (-6, 8.3), (-0.6, 10.5))
    s += curve(P, lambda x: a * x * x, -6.4, 6.6, 0.05)
    A, B, C, D = P(-3, 2), P(3, 2), P(6, 8), P(0, 8)
    if stage >= 2:
        s += poly([A, B, C, D], '#fff59d', '#000', 1.6, 0.6)
    else:
        s += poly([A, B, C, D])
    if stage >= 1:
        s += dim(A, B, '6', 12, BLU, 13, side=-1) + dim(D, C, '6', 12, BLU, 13)
        s += L(A, 'A(−3, 9a)', -30, 16, 11, BLU, 'bold') + L(B, 'B(3, 9a)', 34, 14, 11, BLU, 'bold')
        s += L(D, 'D(0, 8)', -32, -6, 11) + L(C, 'C(6, 8)', 16, -10, 11, RED, 'bold')
    else:
        s += L(A, 'A', -10, 4) + L(B, 'B', 10, 10) + L(C, 'C', 12, -4) + L(D, 'D', -10, -6)
    if stage >= 2:
        s += dim(D, (0 * 18 + 150, 215 - 2 * 18), '高さ 6', 12, RED, 12, side=1)
    return svg(320, 240, s)


def g22(no='⑵', unit='大問2'):
    h = head(r'関数 \(y=ax^2\)', unit + no, '平行四辺形 → AB＝DC を使う')
    h += mondai(r'右の図において，曲線は関数 \(y=ax^2\)（\(a>0\)）のグラフで，曲線上に \(x\) 座標が −3，3 である 2 点 A，B をとります。また，曲線上に \(x\) 座標が 3 より大きい点 C をとり，C と \(y\) 座標が等しい \(y\) 軸上の点を D とします。点 D の \(y\) 座標が 8 のとき，四角形 ABCD が平行四辺形になりました。このとき，\(a\) の値と平行四辺形 ABCD の面積を求めなさい。ただし，座標軸の単位の長さを 1cm とします。（5点）', fig_g22(0), 62) + answer(m(r'a=\dfrac{2}{9}') + '，面積 36 cm²')
    h += kata(['A と B は y 軸について対称 → AB＝3−(−3)＝6', '平行四辺形なので DC＝AB＝6 → C(6, 8)', 'C を式に代入して a を出し、底辺×高さで面積'])
    st1 = step(1, 'AB の長さと C の座標', calc([
        (r'AB=3-(-3)=6', 'A、B の y 座標は同じ（9a）'),
        (r'DC=AB=6', '平行四辺形の向かい合う辺は等しい'),
        (r'C(6,\ 8)', 'D は y 軸上なので C の x 座標は 0＋6'),
    ]), fig_g22(1), 66)
    st2 = step(2, 'a を求める', calc([
        (r'8=a\times6^2', 'C(6, 8) を y＝ax² に代入'),
        (r'36a=8', ''),
        (r'a=\dfrac{8}{36}=\dfrac{2}{9}', '4 で約分'),
    ]))
    st3 = step(3, '面積を求める', calc([
        (r'9a=9\times\dfrac{2}{9}=2', 'A、B の y 座標'),
        (r'\text{高さ}=8-2=6', 'D と A の y 座標の差'),
        (r'6\times6=36', '底辺 AB × 高さ'),
    ]), fig_g22(2), 66)
    return problem([h, st1, st2, st3 + miss(['× C の x 座標を 3 にする → ○ DC＝6 なので 6', '× 高さを 8 にする → ○ AB は y＝2 の高さにあるので 8−2＝6'])])


# ---------- 大問3 確率（座標とさいころ） ----------
SETTEI = ('<b>設定</b>　座標平面上に2点A(2, 1)，B(4, 5)があります。1から6までの目が出る1つのさいころを2回投げ，1回目に出た目の数を \\(s\\)，2回目に出た目の数を \\(t\\) とするとき，座標が \\((s, t)\\) である点を P とします。ただし，さいころはどの目が出ることも同様に確からしいものとし，座標軸の単位の長さを 1cm とします。'
          '<br><b>【Eさんがつくった問題】</b>　3点A，B，Pを結んでできる図形が三角形になる場合のうち，△ABPの面積が4cm²以上になる確率を求めなさい。')


def grid(hl=None, lines=(), show=()):
    k = 28
    x0, y0 = 30, 200

    def P(x, y):
        return (x0 + x * k, y0 - y * k)
    s = ''
    for i in range(1, 7):
        s += line(P(i, 0.6), P(i, 6.4), '#ddd', 1) + line(P(0.6, i), P(6.4, i), '#ddd', 1)
        s += text(P(i, -0.45), str(i), 11, '#555') + text(P(-0.4, i), str(i), 11, '#555')
    s += line(P(0, 0), P(6.8, 0), '#000', 1.2) + line(P(0, 0), P(0, 6.8), '#000', 1.2) + L(P(0, 0), 'O', -8, 12, 12)
    for (f, col, dash, lab) in lines:
        xs = [x / 10 for x in range(0, 69)]
        pts = [P(x, f(x)) for x in xs if -0.3 <= f(x) <= 6.8]
        if pts:
            s += pline(pts, col, 2, dash)
            if lab:
                s += L(pts[-1], lab, 8, 0, 11, col, 'bold')
    for (x, y), col in (hl or {}).items():
        s += dot(P(x, y), 5, col)
    for (x, y, t) in show:
        s += L(P(x, y), t, 0, 0, 11, '#000', 'bold')
    s += dot(P(2, 1), 4.5) + L(P(2, 1), 'A', 9, 12, 13, '#000', 'bold') + dot(P(4, 5), 4.5) + L(P(4, 5), 'B', 10, -8, 13, '#000', 'bold')
    return svg(240, 225, s)


def d31(no='⑴', unit='大問3'):
    h = head('1次関数', unit + no, '2 点を通る直線の式')
    h += mondai(SETTEI + '<br>下線部（点Pが直線AB上にあるとき）について，直線ABの式を求めなさい。（4点）') + answer(m('y=2x-3'))
    h += kata(['傾き＝（y の増加量）÷（x の増加量）を分数で', '1 点を代入して切片を出す'])
    st1 = step(1, '傾きと切片', calc([
        (r'\text{傾き}=\dfrac{5-1}{4-2}=\dfrac{4}{2}=2', '右へ 2 進むと上へ 4'),
        (r'1=2\times2+b', 'A(2, 1) を代入'),
        (r'b=1-4=-3', ''),
        (r'y=2x-3', ''),
    ]), grid(lines=[(lambda x: 2 * x - 3, BLU, None, 'y＝2x−3')]), 52)
    return problem([h, st1 + miss(['× 傾きを \\(\\dfrac{2}{4}\\) にする → ○ 分子が y の増加量、分母が x の増加量'])])


def d32(no='⑵', unit='大問3'):
    h = head('確率', unit + no, '三角形にならない点 P を数える')
    h += mondai('会話文の　ア　，　イ　にあてはまる数を求めなさい。<br>Kさん「点Pが直線AB上にあるときは，3点A，B，Pを結んでできる図形が三角形にならないからね。」　Rさん「この問題だと，点Pが線分ABと重なるときは，三角形にならないね。」<br>Kさん「三角形にならない点Pは　ア　個あるから，三角形になる場合は全部で　イ　通りになるね。」（4点）') + answer('ア 3，イ 33')
    h += kata(['P の候補は 6×6＝36 個の格子点', 'y＝2x−3 の上にある格子点（s、t が 1〜6）をさがす', '36 から ひく'])
    tb = ('<table class="grid" style="font-size:12pt;text-align:center"><tr><th>s</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr>'
          '<tr><th>t＝2s−3</th><td class="gr">−1 ×</td><td class="y">1 ○</td><td class="y">3 ○</td><td class="y">5 ○</td><td class="gr">7 ×</td><td class="gr">9 ×</td></tr></table>')
    st1 = step(1, '直線 AB 上の点をさがす', tb + '<p>(2, 1)＝A，(3, 3)，(4, 5)＝B の <b class="r">3 個</b>（t は 1〜6 だけ）。</p>',
               grid(hl={(2, 1): RED, (3, 3): RED, (4, 5): RED}, lines=[(lambda x: 2 * x - 3, BLU, None, '')]), 52)
    st2 = step(2, '三角形になる場合', calc([(r'36-3=33', '全部の 36 通りから ひく')]))
    return problem([h, st1, st2 + miss(['× A と B を数えない → ○ P が A や B と重なるときも三角形にならない（3 個）'])])


def area_table():
    t = '<table class="grid" style="font-size:11pt;text-align:center"><tr><th>s ＼ t</th>' + ''.join('<th>%d</th>' % y for y in range(1, 7)) + '</tr>'
    for s in range(1, 7):
        t += '<tr><th>%d</th>' % s
        for y in range(1, 7):
            v = abs(y - 2 * s + 3)
            if v >= 4:
                t += '<td class="y"><b class="r">%d ○</b></td>' % v
            elif v == 0:
                t += '<td class="gr">0（線上）</td>'
            else:
                t += '<td class="gr">%d</td>' % v
        t += '</tr>'
    return t + '</table>'


def area_fig():
    k = 28
    x0, y0 = 30, 200

    def P(x, y):
        return (x0 + x * k, y0 - y * k)
    A, B, Pp = P(2, 1), P(4, 5), P(3, 6)
    Q = P(3, 3)
    s = poly([A, B, Pp], '#fff59d', '#000', 1.6, 0.7) + line(Pp, Q, RED, 2.6)
    s += line(A, P(3, 1), BLU, 1.4, '4,3') + line(B, P(4, 3), BLU, 1.4, '4,3')
    s += dim(P(2, 0.3), P(4, 0.3), 'AとBの x の差＝2', 0, BLU, 11, ext=False)
    s += L(Pp, 'P', 0, -9, 13, RED, 'bold') + L(Q, 'Q', -12, 4, 13, '#000', 'bold') + L(cen(Pp, Q), 'PQ', 18, 0, 12, RED, 'bold')
    s += L(A, 'A', -10, 6, 13, '#000', 'bold') + L(B, 'B', 10, 0, 13, '#000', 'bold')
    s += pline([P(x / 10, 2 * x / 10 - 3) for x in range(15, 50)], '#999', 1, '3,3')
    return svg(240, 215, s)


def d33(no='⑶', unit='大問3'):
    h = head('確率', unit + no, '△ABP の面積が 4cm² 以上になる確率')
    h += mondai(SETTEI + '<br>【Eさんがつくった問題】について，△ABPの面積が4cm²以上になる確率を，途中の説明も書いて求めなさい。（6点）') + answer(m(r'\dfrac{5}{12}'))
    h += kata(['P から真上（真下）に線をおろし、直線 AB との交点を Q とする', '△ABP＝△APQ＋△BPQ ＝ \\(\\dfrac{1}{2}\\)×PQ×（A と B の x の差 2）＝PQ', 'PQ が 4 以上の点を 36 マスの表で数える'])
    st1 = step(1, '面積を PQ で表す', '<p>Q は P と同じ x 座標で、直線 y＝2x−3 の上の点。PQ を共通の底辺とすると、2 つの三角形の高さの合計は A と B の x 座標の差 4−2＝2。</p>' + calc([
        (r'\triangle ABP=\dfrac{1}{2}\times PQ\times2=PQ', ''),
        (r'PQ=t-(2s-3)\ \text{の大きさ}', 'P(s, t) と Q(s, 2s−3) の y の差'),
    ]) + '<p class="g">→ 面積 4 以上 ＝ P が直線 AB から <b>たてに 4 以上</b>はなれている。</p>', area_fig(), 56)
    st2 = step(2, '36 マスの表で面積（＝PQ）を調べる', area_table() + '<p>○は 15 マス（線上の 3 マスは三角形にならないので、もともと入らない）。</p>',
               grid(hl={(x, y): RED for x in range(1, 7) for y in range(1, 7) if abs(y - 2 * x + 3) >= 4},
                    lines=[(lambda x: 2 * x - 3, '#555', None, ''), (lambda x: 2 * x + 1, RED, '5,3', '面積4'), (lambda x: 2 * x - 7, RED, '5,3', '面積4')]), 50)
    st3 = step(3, '確率', calc([
        (r'\dfrac{15}{36}=\dfrac{5}{12}', 'さいころ 2 回の目の出方は全部で 36 通り。3 で約分'),
    ]))
    an = toan(['P(s, t) を通り y 軸に平行な直線と直線 AB の交点を Q とすると、Q(s, 2s−3)',
               r'\(\triangle ABP=\dfrac{1}{2}\times PQ\times(4-2)=PQ\) なので、PQ≧4 となる点を数える',
               'P が y＝2x＋1 の上側（線上もふくむ）：(1,3)(1,4)(1,5)(1,6)(2,5)(2,6) の 6 通り',
               'P が y＝2x−7 の下側（線上もふくむ）：(4,1)(5,1)(5,2)(5,3)(6,1)(6,2)(6,3)(6,4)(6,5) の 9 通り',
               r'あわせて 15 通り。目の出方は全部で 36 通りなので、確率は \(\dfrac{15}{36}=\dfrac{5}{12}\)'])
    return problem([h, st1, st2, st3 + an + miss(['× 分母を 33（三角形になる数）にする → ○ さいころの目の出方は全部で 36 通り', '× ちょうど 4 の点を入れない → ○ 「4cm² 以上」は 4 もふくむ'])])


# ---------- 大問4 円と接線 ----------
TO, TR4 = (230, 120), 70
TP = (40, 120)


def _tan_pts(P, O, r):
    d = math.hypot(O[0] - P[0], O[1] - P[1])
    a = math.degrees(math.asin(r / d))
    base = math.degrees(math.atan2(-(O[1] - P[1]), O[0] - P[0]))
    out = []
    for sg in (1, -1):
        t = math.sqrt(d * d - r * r)
        out.append(P2(P, t, base + sg * a))
    return out


TB, TA = _tan_pts(TP, TO, TR4)


def fig41(stage):
    O, P, A, B = TO, TP, TA, TB
    s = circle(O, TR4) + line(P, lerp(P, B, 1.25)) + line(P, lerp(P, A, 1.25))
    if stage >= 1:
        s += poly([P, A, O], '#fff59d', 'none', 0, 0.7) + poly([P, B, O], '#bbdefb', 'none', 0, 0.6)
        s += line(O, A, RED, 1.8) + line(O, B, RED, 1.8) + line(P, O, '#555', 1.4)
        s += rightmark(A, P, O, 9, RED) + rightmark(B, P, O, 9, RED)
    s += dot(O, 3.5) + L(O, 'O', 10, -6) + L(P, 'P', -6, -10) + L(A, 'A', 4, 16) + L(B, 'B', 4, -10)
    s += L(lerp(P, B, 1.25), 'ℓ', 8, 0, 13) + L(lerp(P, A, 1.25), 'm', 8, 6, 13)
    return svg(330, 240, s)


def d41(no='⑴', unit='大問4'):
    h = head('証明', unit + no, '直角三角形の合同（斜辺と他の 1 辺）')
    h += mondai('下の図のように，点Oを中心とする円Oの円周上に2点A，Bをとり，A，Bを通る円Oの接線をそれぞれℓ，mとします。直線ℓとmとが点Pで交わるとき，PA＝PB であることを証明しなさい。（6点）', fig41(0), 60) + answer('下の「証明」')
    h += koushiki('円の接線', '<p>円の接線は、接点を通る半径に<b>垂直</b>。（∠OAP＝∠OBP＝90°）</p>')
    h += kata(['O と A、O と B、O と P を結び、△APO と △BPO をつくる', '向きをそろえて並べる（どちらも直角三角形）', '斜辺 PO が共通、OA＝OB（半径）→ 斜辺と他の 1 辺がそれぞれ等しい'])
    st1 = step(1, '補助線をひいて 2 つの三角形をつくる', '<p>△APO（黄）と △BPO（青）。接線と半径は垂直なので、どちらも<b>直角三角形</b>。</p>', fig41(1), 58)
    O, P, A, B = TO, TP, TA, TB
    # △BPO を PO について折り返して △APO と同じ向きに
    st2 = step(2, '向きをそろえて並べ、印をつける', two_tri([O, A, P], [O, A, P], 'OAP', 'OBP', marks=False).replace('<div class="tri2">', '<div class="tri2">')
               + '<p><span class="r">直角</span> ∠OAP＝∠OBP＝90°　<span class="b">｜</span> OA＝OB（半径）　<span class="g">共通</span> PO＝PO（斜辺）</p>')
    pf = ('<div class="pf">△APO と △BPO において<br>'
          '円の接線は接点を通る半径に垂直だから<br>∠PAO＝∠PBO＝90°　…<span class="no">①</span><br>'
          '円 O の半径だから　AO＝BO　…<span class="no">②</span><br>'
          '共通な辺だから　PO＝PO　…<span class="no">③</span><br>'
          '①，②，③より<span class="rs">（直角三角形の斜辺と他の1辺がそれぞれ等しい）</span><br>'
          '△APO≡△BPO<br>'
          '合同な図形の対応する辺は等しいから　PA＝PB</div>')
    st3 = step(3, '証明のテンプレに入れる', pf)
    return problem([h, st1, st2, st3 + miss(['× 「2辺とその間の角」と書く → ○ 等しい角（直角）は 2 辺の間ではない。直角三角形の合同条件を使う', '× 最後の「PA＝PB」を書き忘れる → ○ 合同を示したあと、対応する辺が等しいと書く'])])


# 4⑵ 円 O（半径5）と円 R（半径3）
K4 = 13
QO = (300, 130)
QR = (QO[0] - 8 * K4, QO[1])
QP = (QO[0] - 20 * K4, QO[1])
_th = math.asin(5 / 20)


def _on_l(dist):
    return (QP[0] + dist * K4 * math.cos(_th), QP[1] - dist * K4 * math.sin(_th))


def _foot_up(C, r):
    # l（上側の接線）上の接点
    return (C[0] - r * K4 * math.sin(_th), C[1] - r * K4 * math.cos(_th))


QA, QA2 = _foot_up(QO, 5), _foot_up(QR, 3)
QQ = (QR[0] + 3 * K4, QO[1])
QC = inter(QA, QA2, QQ, (QQ[0], 0))
QX = (QO[0] - (QO[0] - QA[0]) * 2 / 5, QO[1] - (QO[1] - QA[1]) * 2 / 5)  # OA 上で O から 2 のところ…→ R から OA への垂線の足


def fig42(stage):
    O, R, P, A, A2, Q, C = QO, QR, QP, QA, QA2, QQ, QC
    X = lerp(O, A, 2 / 5)   # O から 2cm（OA＝5 のうち）
    s = circle(O, 5 * K4) + circle(R, 3 * K4)
    s += line(P, lerp(P, A, 1.15)) + line(QP, (QP[0] + 20 * K4 * math.cos(_th) * 1.15, QP[1] + 20 * K4 * math.sin(_th) * 1.15))
    s += line((Q[0], 20), (Q[0], 230), '#000', 1.2)
    if stage >= 1:
        s += line(O, A, RED, 1.8) + line(R, A2, BLU, 1.8) + line(R, O, '#555', 1.4)
        s += rightmark(A, P, O, 8, RED) + rightmark(A2, P, R, 8, BLU)
    if stage == 1:
        s += dim(R, Q, '3', 16, BLU, 12, side=-1) + dim(Q, O, '5', 16, RED, 12, side=-1)
    if stage == 2:
        s += poly([R, X, O], '#fff59d', ORG, 2, 0.8) + line(R, X, ORG, 2.4) + rightmark(X, R, O, 8, ORG)
        s += L(X, 'X', 8, 10, 13, ORG, 'bold') + L(cen(R, O), '8', 0, 14, 13, '#000', 'bold') + L(cen(X, O), '2', 10, -2, 13, ORG, 'bold')
    if stage == 3:
        s += line(C, Q, GRN, 2) + L(C, 'C', -4, -10, 14, GRN, 'bold')
        s += tick(A2, C, 1, GRN) + tick(C, Q, 1, GRN) + tick(C, A, 1, GRN)
    if stage == 4:
        s += poly([P, A, O], '#bbdefb', 'none', 0, 0.45) + line(P, A, RED, 3)
        s += L(cen(P, A), 'PA', 0, -14, 13, RED, 'bold')
    s += dot(O, 3) + dot(R, 3) + L(O, 'O', 10, -4) + L(R, 'R', -4, -10) + L(P, 'P', -8, -10) + L(A, 'A', 6, -10) + L(Q, 'Q', 9, 14)
    if stage in (2, 3, 4):
        s += L(A2, "A'", -6, -10, 13, BLU, 'bold')
    if stage != 3:
        s += L(C, 'C', -4, -10, 13)
    s += L((Q[0], 18), 'n', 8, 6, 13) + L(lerp(P, A, 1.15), 'ℓ', 6, 0, 13)
    return svg(380, 240, s)


def d42(no='⑵', unit='大問4'):
    h = head('三平方の定理', unit + no, '2 つの円に接する直線（共通接線）')
    h += mondai('下の図のように，直線ℓ，mに接し，円Oに点Qで接する円の中心をRとします。また，点Qを通る円Oと円Rの共通の接線をnとし，ℓとnとの交点をCとします。円Oの半径が5cm，円Rの半径が3cmであるとき，線分PCの長さを求めなさい。（5点）', fig42(0), 70) + answer(m(r'4\sqrt{15}') + ' cm')
    h += SANHEI
    h += kata(["ℓ と円 R の接点を A' とする。OA⊥ℓ、RA'⊥ℓ（接線と半径は垂直）", "R から OA に垂線 RX をひく → 直角三角形 RXO で三平方 → A'A", "C から円へひいた接線の長さは等しい → C は A'A の中点", '△PAO∽△RXO で PA を出し、PC＝PA−CA'])
    st1 = step(1, '半径をひいて、長さを書きこむ', "<p>OA と RA' はどちらも ℓ に垂直なので 平行。RO＝3＋5＝8（2 つの円は Q で接する）。</p>", fig42(1), 62)
    st2 = step(2, "直角三角形 RXO で A'A を求める", calc([
        (r'OX=5-3=2', "XA＝RA'＝3 だから"),
        (r'RX^2+2^2=8^2', '底辺² ＋ 高さ² ＝ 斜辺²'),
        (r'RX^2=64-4=60', ''),
    ]) + rladder(60) + calc([(r"A'A=RX=2\sqrt{15}", "四角形 A'AXR は長方形")]), fig42(2), 62)
    st3 = step(3, 'C は A\'A の中点', "<p>点 C から円 R へひいた接線 CA'、CQ は等しい。円 O へひいた接線 CQ、CA も等しい。</p>" + calc([
        (r"CA'=CQ=CA", '1 点から円へひいた 2 本の接線の長さは等しい'),
        (r"CA=\dfrac{2\sqrt{15}}{2}=\sqrt{15}", "A'A の半分"),
    ]), fig42(3), 62)
    st4 = step(4, '相似で PA を求めて、PC を出す', '<p>RX∥PA なので △OXR∽△OAP（相似比 OX：OA＝2：5）。</p>' + calc([
        (r'RX:PA=2:5', ''),
        (r'2\sqrt{15}:PA=2:5', ''),
        (r'2\times PA=2\sqrt{15}\times5', '外×外＝内×内'),
        (r'PA=5\sqrt{15}', ''),
        (r'PC=PA-CA=5\sqrt{15}-\sqrt{15}=4\sqrt{15}', ''),
    ]), fig42(4), 62)
    return problem([h, st1, st2, st3, st4 + miss(['× OX を 5＋3 にする → ○ OX＝OA−XA＝5−3＝2', '× PC＝PA とする → ○ C は A と A\' のまん中。PA から CA をひく'])])
