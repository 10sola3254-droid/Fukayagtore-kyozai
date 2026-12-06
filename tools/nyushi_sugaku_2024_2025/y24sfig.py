# -*- coding: utf-8 -*-
"""2024 学校選択を図中心に（ひろの修正 2026-12-06）"""
from kit import *
from y24d import two_tri, side
import y24s as S0

YEL = '#fff59d'


# ================= ⑶ 置きかえ =================
def box_expr(parts):
    """parts: [(文字, 色 or None)] を横に並べる。色つきは枠で囲む"""
    out = ''
    for s_, c in parts:
        if c:
            out += '<span style="display:inline-block;border:2.4px solid %s;background:%s22;border-radius:4px;padding:0 1.5mm;margin:0 0.5mm">%s</span>' % (c, c, s_)
        else:
            out += '<span style="margin:0 0.5mm">%s</span>' % s_
    return '<div style="font-size:15pt;margin:1.5mm 0">%s</div>' % out


def s3(no='⑶'):
    h = head('2次方程式', U1 + no, '同じかたまりを A に置きかえる')
    h += mondai(r'2次方程式 \(5(x-1)^2+3(x-1)-1=0\) を解きなさい。（4点）') + answer(m(r'x=\dfrac{7\pm\sqrt{29}}{10}'))
    h += junban([r'同じかたまり \(x-1\) を見つけて A と置きかえる', r'\(5A^2+3A-1=0\) を解の公式で解く', r'\(x=A+1\) にもどす（1 は分母を 10 にして通分）'])
    st1 = step(1, '同じかたまりを見つけて A にする',
               box_expr([('5', None), (m('(x-1)'), ORG), (m('^2+3'), None), (m('(x-1)'), ORG), (m('-1=0'), None)])
               + '<div style="font-size:16pt;color:%s;margin-left:14mm">↓ オレンジのかたまりを A にする</div>' % ORG
               + box_expr([('5', None), ('A', ORG), (m('^2+3'), None), ('A', ORG), (m('-1=0'), None)]))
    st2 = step(2, '解の公式に a, b, c を入れる',
               box_expr([(m('5'), RED), (m('A^2+'), None), (m('3'), BLU), (m('A'), None), (m('-1'), GRN), (m('=0'), None)])
               + '<p><span style="color:%s">a＝5</span>　<span style="color:%s">b＝3</span>　<span style="color:%s">c＝−1</span></p>' % (RED, BLU, GRN) + calc([
                   (r'A=\dfrac{-{\color{%s}3}\pm\sqrt{{\color{%s}3}^2-4\times{\color{%s}5}\times({\color{%s}-1})}}{2\times{\color{%s}5}}' % (BLU, BLU, RED, GRN, RED), '公式に色ごとに入れる'),
                   (r'=\dfrac{-3\pm\sqrt{9+20}}{10}=\dfrac{-3\pm\sqrt{29}}{10}', ''),
               ]))
    st3 = step(3, 'A を x にもどす',
               box_expr([('A', ORG), ('＝', None), (m('x-1'), ORG), ('だから', None), (m('x'), None), ('＝', None), ('A', ORG), (m('+1'), None)]) + calc([
                   (r'x=\dfrac{-3\pm\sqrt{29}}{10}+\dfrac{1}{1}', '1 は分母を 1 にする'),
                   (r'=\dfrac{-3\pm\sqrt{29}}{10}+\dfrac{10}{10}', '分母を 10 に通分'),
                   (r'=\dfrac{7\pm\sqrt{29}}{10}', '−3＋10＝7'),
               ]))
    return problem([h, st1, st2, st3 + miss(['× A の答えのまま書く → ○ 最後に x にもどす', r'× \(\dfrac{-3\pm\sqrt{29}}{10}+1=\dfrac{-2\pm\sqrt{29}}{10}\) → ○ 1 は分母 10 で 10'])], nocol=True)


# ================= ⑷ 度数分布（1 人 1 マスの図） =================
CLS = [('0〜4', 2), ('4〜8', 3), ('8〜12', 4), ('12〜16', 8), ('16〜20', 3)]


def hist(mode):
    """1 人＝1 マス（番号つき）の柱。mode: 'all' 'a'（10・11番目） 'i'（8〜12） 'u'（最多） 'e'（17人）"""
    cw, sq = 52, 19
    x0, yb = 14, 190
    s = line((x0 - 6, yb), (x0 + cw * 5 + 6, yb), '#000', 1.6)
    n = 0
    for i, (lab, f) in enumerate(CLS):
        bx = x0 + i * cw + 8
        for j in range(f):
            n += 1
            y = yb - (j + 1) * sq
            fill, col = '#fff', '#555'
            if mode == 'a' and n in (10, 11):
                fill, col = '#ffcdd2', RED
            if mode == 'i' and i == 2:
                fill, col = '#bbdefb', BLU
            if mode == 'u' and i == 3:
                fill, col = YEL, ORG
            if mode == 'e' and n <= 17:
                fill, col = '#c8e6c9', GRN
            s += '<rect x="%.1f" y="%.1f" width="%d" height="%d" fill="%s" stroke="%s" stroke-width="1"/>' % (bx, y, cw - 16, sq, fill, col)
            s += text((bx + (cw - 16) / 2, y + sq / 2), str(n), 12, '#333', 'middle', 'bold')
        s += text((bx + (cw - 16) / 2, yb + 13), lab, 12, '#000', 'middle', 'bold')
        s += text((bx + (cw - 16) / 2, yb - f * sq - 9), '%d人' % f, 12, '#555', 'middle', 'bold')
    s += text((x0 + cw * 5 + 4, yb + 12), '（冊）', 10, '#666', 'start')
    if mode == 'a':
        s += text((x0 + 3 * cw + 26, 7), '10番目・11番目', 12, RED, 'middle', 'bold')
    if mode == 'u':
        bx = x0 + 3 * cw + 8 + (cw - 16) / 2
        s += line((bx, yb + 20), (bx, yb + 34), ORG, 2) + text((bx, yb + 44), '真ん中 14 ＝ 階級値', 11, ORG, 'middle', 'bold')
    if mode == 'e':
        s += text((x0 + 1 * cw, 30), '小さい方から 17 人 → 17÷20', 12, GRN, 'middle', 'bold')
    return svg(x0 + cw * 5 + 40, yb + (52 if mode == 'u' else 22), s)


def p12(no='⑷'):
    import y24z as Z
    h = head('データの活用', U1 + no, '度数分布表を読みとる')
    tb0 = ('<table class="grid" style="font-size:10.5pt"><tr><th>冊数</th><th>度数</th></tr>'
           + ''.join('<tr><td>%s</td><td>%d</td></tr>' % (k, v) for k, v in CLS) + '<tr><td>合計</td><td>20</td></tr></table>')
    h += mondai('右の表は，あるクラスの生徒20人が，2学期に借りた本の冊数を，度数分布表に表したものです。この表から読みとることができる内容として正しいものを，次のア〜エの中から一つ選び，その記号を書きなさい。（4点）<br>'
                'ア　中央値は8冊以上12冊未満の階級にある。<br>イ　8冊以上12冊未満の階級の相対度数は4である。<br>ウ　最頻値は8である。<br>エ　12冊以上16冊未満の階級の累積相対度数は0.85である。', tb0, 34) + answer('エ')
    h += kata(['1 人を 1 マスにして、冊数の少ない人から順に番号をつけた図をかく', 'ア〜エを、図の色のついたマスで 1 つずつ確かめる'])
    st1 = step(1, '1 人＝1 マスの図にする', '<p>度数の数だけマスを積み、少ない方から 1, 2, 3 … 20 と番号をつける。</p>', hist('all'), 84)
    sa = step(2, 'ア　中央値', '<p>20 人の真ん中は <b class="r">10 番目と 11 番目</b>。赤いマスは 12〜16 の柱にある。</p>' + calc([(r'\text{中央値は}\ 12\sim16\ \text{の階級}', '8〜12 ではない → ×')]), hist('a'), 80)
    si = step(3, 'イ　相対度数', '<p>8〜12 の青いマスは 4 人。相対度数は「全体 20 人のうちの割合」。</p>' + calc([(r'4\div20=0.20', '4 は度数（人数）→ ×')]), hist('i'), 80)
    su = step(4, 'ウ　最頻値', '<p>いちばん高い柱（黄色・8 人）は 12〜16。最頻値はその階級の真ん中の値。</p>' + calc([(r'\dfrac{12+16}{2}=14', '8 ではない → ×')]), hist('u'), 80)
    se = step(5, 'エ　累積相対度数', '<p>12〜16 の階級までの人（緑）を全部数えると 17 人。</p>' + calc([(r'17\div20=0.85', '○')]), hist('e'), 80)
    return problem([h, st1, sa, si, su, se + miss(['× ウ（最頻値＝8）→ ○ いちばん多い階級（12〜16）の真ん中 14', '× イ → ○ 4 は人数。相対度数は 20 人のうちの割合'])], nocol=True)


# ================= ⑹ 相似の三角形を並べる =================
def s6(no='⑹'):
    A, D = (90, 30), (290, 30)
    B, C = (30, 180), (230, 180)
    E = lerp(A, D, 0.5)
    G = inter(A, C, B, E)
    T1 = [A, G, E]
    T2 = [(2 * G[0] - C[0], 2 * G[1] - C[1]), G, (2 * G[0] - B[0], 2 * G[1] - B[1])]
    h = head('平面図形', U1 + no, '平行四辺形の中の面積の比')
    h += mondai('右の図のような平行四辺形ABCDがあり，辺AD，CDの中点をそれぞれE，Fとします。線分ACと線分BEとの交点をGとするとき，△ABG の面積は △DEF の面積の何倍になるか求めなさい。（5点）', S0.fig_s6(0), 58) + answer(m(r'\dfrac{4}{3}') + ' 倍')
    h += kata(['平行四辺形の面積を 24 とおく（3 でも 8 でもわれる数）', '△AGE∽△CGB（AE∥BC）→ AG：GC＝AE：CB＝1：2', '△ABG は △ABC の 3 分の 1、△DEF は全体の 8 分の 1'])
    st1 = step(1, '△AGE と △CGB を同じ向きに並べる', two_tri(T1, T2, 'AGE', 'CGB', '∽', marks=False) + calc([
        (r'\angle GAE=\angle GCB,\ \angle AGE=\angle CGB', '錯角（AE∥BC）・対頂角'),
        (r'AG:GC=AE:CB=1:2', 'AE は AD（＝BC）の半分'),
    ]), S0.fig_s6(1), 50)
    st2 = step(2, 'AC を 3 つに分けて △ABG', '<p>AG：GC＝1：2 なので、AC を 3 等分した 1 つ分が AG。△ABC（12）を 3 等分。</p>' + calc([
        (r'\triangle ABC=24\div2=12', '対角線で半分'),
        (r'\triangle ABG=12\times\dfrac{1}{3}=4', '高さ共通・底辺が 3 分の 1'),
    ]), S0.fig_s6(2), 50)
    st3 = step(3, '△DEF とくらべる', calc([
        (r'\triangle ACD=12,\quad \triangle DEF=12\times\dfrac{1}{4}=3', '辺を半分ずつ → 4 分の 1'),
        (r'4\div3=\dfrac{4}{3}\ (\text{倍})', ''),
    ]), S0.fig_s6(2), 50)
    return problem([h, st1, st2, st3 + miss(['× △ABG を △ABC の半分にする → ○ AG：GC＝1：2 なので 3 分の 1'])])


# ================= 大問4 コイン =================
V4 = {'A': (40, 30), 'B': (40, 130), 'C': (140, 130), 'D': (140, 30)}
ORD = 'ABCD'
CEN = (90, 80)


def opt(p, d):
    return (CEN[0] + (p[0] - CEN[0]) * d, CEN[1] + (p[1] - CEN[1]) * d)


def path_fig(seq, w=150, title=None, endmark=True):
    """seq: 進む数（2＝表○, 1＝裏×）の列。A から反時計回り。1 周目は内側、2 周目は外側"""
    s = poly([V4[k] for k in ORD], 'none', '#999', 1.4)
    for k, p in V4.items():
        s += dot(p, 3.5, '#555') + L(p, k, -11 if k in 'AB' else 11, -6 if k in 'AD' else 10, 12, '#333', 'bold')
    pos = 0
    for n, st in enumerate(seq):
        lap = pos // 4
        d = 1.0 + 0.16 * (n % 2) + 0.36 * lap
        pts = [opt(V4[ORD[(pos + i) % 4]], d) for i in range(st + 1)]
        col = BLU if st == 2 else ORG
        s += pline(pts, col, 3)
        tip = pts[-1]
        prev = pts[-2]
        ang = math.atan2(tip[1] - prev[1], tip[0] - prev[0])
        a1 = (tip[0] - 9 * math.cos(ang - 0.45), tip[1] - 9 * math.sin(ang - 0.45))
        a2 = (tip[0] - 9 * math.cos(ang + 0.45), tip[1] - 9 * math.sin(ang + 0.45))
        s += '<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="%s"/>' % (tip[0], tip[1], a1[0], a1[1], a2[0], a2[1], col)
        mid = lerp(pts[0], pts[1], 0.5) if st == 1 else pts[1]
        mo = opt(mid, 1.0)
        s += '<circle cx="%.1f" cy="%.1f" r="8" fill="#fff" stroke="%s" stroke-width="1.4"/>' % (mo[0], mo[1], col) + text(mo, '○' if st == 2 else '×', 11, col, 'middle', 'bold')
        pos += st
    if endmark and pos % 4 == 0 and pos > 0:
        s += '<circle cx="40" cy="30" r="9" fill="none" stroke="%s" stroke-width="2.4"/>' % RED
    H = 170
    if title:
        s += text((90, 162), title, 12, '#000', 'middle', 'bold')
    return '<div style="width:%dmm;display:inline-block">%s</div>' % (w // 4, svg(180, H, '<g transform="translate(0,4)">%s</g>' % s))


def leg4():
    return '<p><span style="color:%s;font-weight:bold">○＝表（2 つ進む）</span>　<span style="color:%s;font-weight:bold">×＝裏（1 つ進む）</span>　図の矢印は進み方、赤い丸は A で終了。</p>' % (BLU, ORG)


def tree_ox(max_sum, stop, rh=24, show_pos=True, wcol=58):
    """○(2)×(1) の樹形図。stop(sum) -> None（続ける） or (ラベル, ok)"""
    leaves = []

    def rec(seq):
        sm = sum(seq)
        r = stop(sm) if seq else None
        if r is not None or sm >= max_sum:
            leaves.append((seq, r))
            return
        rec(seq + [2])
        rec(seq + [1])
    rec([])
    depth = max(len(q) for q, _ in leaves)
    s = ''
    ys = {}
    for i, (q, r) in enumerate(leaves):
        ys[tuple(q)] = 16 + i * rh

    def ypos(q):
        q = tuple(q)
        if q in ys:
            return ys[q]
        ch = [ypos(list(q) + [2]), ypos(list(q) + [1])]
        ys[q] = sum(ch) / 2
        return ys[q]
    ypos([])
    for q, y in sorted(ys.items(), key=lambda t: len(t[0])):
        if not q:
            continue
        x = 20 + len(q) * wcol
        px, py = 20 + (len(q) - 1) * wcol, ys[q[:-1]]
        s += line((px + (10 if q[:-1] else 4), py), (x - 10, y), '#888', 1.2)
        col = BLU if q[-1] == 2 else ORG
        s += text((x, y), '○' if q[-1] == 2 else '×', 15, col, 'middle', 'bold')
        if show_pos:
            s += text((x + 11, y + 9), ORD[sum(q) % 4], 11, '#555', 'start', 'bold')
    s += text((14, ys[()]), 'A', 13, '#000', 'middle', 'bold')
    xr = 20 + depth * wcol + 26
    ok_n = 0
    for q, r in leaves:
        y = ys[tuple(q)]
        lab, ok = r if r else ('', False)
        ok_n += ok
        s += text((xr, y), lab, 13, RED if ok else '#666', 'start', 'bold')
    return svg(xr + 130, int(16 + len(leaves) * rh), s), ok_n


def k41(no='⑴', unit='大問4'):
    h = head('確率', unit + no, '硬貨を 2 回投げて A にもどる')
    h += mondai('正方形ABCDの頂点Aに点Pがあります。硬貨を投げ，表が出たら頂点2つ分，裏が出たら頂点1つ分，点Pを反時計回り（A→B→C→D→A）に進めます。点Pが再び頂点Aに止まったとき，操作は終了します。硬貨を2回投げたときに，操作が終了する確率を求めなさい。（5点）', S0.sq4(), 34) + answer(m(r'\dfrac{1}{4}'))
    h += kata(['表を ○（2 つ進む）、裏を ×（1 つ進む）として樹形図をかく', '止まる頂点を樹形図に書きこみ、2 回目に A に止まるものを数える', '全部で 2×2＝4 通り'])
    lab = {(2, 2): ('A に止まる → 終了 ○', True), (2, 1): ('D', False), (1, 2): ('D', False), (1, 1): ('C', False)}
    # 2 回で切る樹形図
    s = ''
    leaves = [(2, 2), (2, 1), (1, 2), (1, 1)]
    for i, q in enumerate(leaves):
        y = 20 + i * 34
        y1 = 20 + (i // 2) * 68 + 17
        if i % 2 == 0:
            s += line((26, 70), (66, y1), '#888', 1.2) + text((76, y1), '○' if q[0] == 2 else '×', 17, BLU if q[0] == 2 else ORG, 'middle', 'bold') + text((90, y1 + 9), 'C' if q[0] == 2 else 'B', 10, '#666', 'start')
        s += line((86, y1), (130, y), '#888', 1.2) + text((140, y), '○' if q[1] == 2 else '×', 17, BLU if q[1] == 2 else ORG, 'middle', 'bold')
        lb, ok = lab[q]
        s += text((160, y), lb, 13, RED if ok else '#555', 'start', 'bold')
    s += text((14, 70), 'A', 15, '#000', 'middle', 'bold') + text((76, 156), '1 回目', 11, '#666') + text((140, 156), '2 回目', 11, '#666')
    st1 = step(1, '○×の樹形図をかく', leg4() + svg(330, 164, s))
    figs = ''.join(path_fig(list(q), 150, '%s%s' % ('○' if q[0] == 2 else '×', '○' if q[1] == 2 else '×')) for q in leaves)
    st2 = step(2, '4 通りの進み方を図で見る', '<div>%s</div>' % figs + calc([(r'\dfrac{1}{4}', '4 通りのうち、A で終わる（赤い丸）のは ○○ の 1 通り')]))
    return problem([h, st1, st2 + miss(['× ○× と ×○ を同じと考えて 3 通りにする → ○ 順番がちがえば別の出方'])], nocol=True)


def k42a(no='⑵①', unit='大問4'):
    h = head('場合の数', unit + no, 'ちょうど 1 周で終わる進み方')
    h += mondai('点Pが正方形ABCDをちょうど1周したところで，操作が終了する場合の数は何通りあるか求めなさい。（6点）', S0.sq4(), 34) + answer('5 通り')
    h += kata(['○（2）と ×（1）の樹形図を、A に止まるか A をとびこすまでかく', 'ちょうど 4 進んで A に止まる枝を数える', '図で 1 つずつ確かめる'])

    def stop(sm):
        if sm == 4:
            return ('A に止まる ○', True)
        if sm == 5:
            return ('A をとびこす', False)
        return None
    tr, n = tree_ox(4, stop, rh=27)
    st1 = step(1, '○×の樹形図（右の小さい字は止まる頂点）', leg4() + tr + calc([(r'5\ (\text{通り})', 'A に止まる枝を数える')]))
    seqs = [[1, 1, 1, 1], [2, 1, 1], [1, 2, 1], [1, 1, 2], [2, 2]]
    mk = lambda q: ''.join('○' if x == 2 else '×' for x in q)
    figs = ''.join(path_fig(q, 130, mk(q)) for q in seqs)
    st2 = step(2, '5 通りの進み方を図で見る', '<div>%s</div>' % figs + why('どれも 4 つ分進んで、ちょうど A（赤い丸）で止まっている。'))
    return problem([h, st1, st2 + miss(['× ○××（2＋1＋1）を 1 通りと数える → ○ ○ の出る順番がちがえば別（3 通り）'])], nocol=True)


def k42b(no='⑵②', unit='大問4'):
    h = head('場合の数', unit + no, 'ちょうど 2 周で終わる進み方')
    h += mondai('点Pが正方形ABCDをちょうど2周したところで，操作が終了する場合の数は何通りあるか求めなさい。（6点）', S0.sq4(), 34) + answer('9 通り')
    h += kata(['1 周目で A に止まると終了してしまう → A を「とびこす」必要がある', 'A をとびこせるのは D から ○（2 つ）で B へ行くときだけ', '（A→D の進み方 3 通り）×（B→A の進み方 3 通り）'])
    st1 = step(1, 'A をとびこす方法は 1 つだけ', '<p>A に止まらずに 2 周目へ行くには、<b>D から ○（2 つ）</b>で A を通りこして B へ。C から ○ だと A に止まって終わってしまう。</p>'
               + '<div>%s%s</div>' % (path_fig([1, 1, 1, 2], 140, 'D から ○ → B（とびこす）', endmark=False), path_fig([1, 1, 2], 140, 'C から ○ → A で終了')))

    def stop3(sm):
        return ('D に着く', True) if sm == 3 else None
    tr, _ = tree_ox(3, stop3, rh=22, wcol=50)
    st2 = step(2, '前半：A から D まで（3 つ分）', '<p>○× の樹形図で 3 つ分進む方法。（4 つ目の A に止まる枝は終了なのでのぞく）</p>' + tr + calc([(r'3\ (\text{通り})', '×××、×○、○×')]))
    st3 = step(3, '後半：B から A まで（3 つ分）', '<p>B から A までも 3 つ分なので、前半と同じ 3 通り（×××、×○、○×）。</p>')
    halves = [[1, 1, 1], [1, 2], [2, 1]]
    mk = lambda q: ''.join('○' if x == 2 else '×' for x in q)
    figs = ''
    for a in halves:
        for b in halves:
            figs += path_fig(a + [2] + b, 120, mk(a) + '<tspan fill="%s">○</tspan>' % RED + mk(b))
    st4 = step(4, '前半 3 通り × 後半 3 通り ＝ 9 通り（全部の図）', '<p>まん中の赤い ○ が「D から B へのとびこし」。内側の線が 1 周目、外側の線が 2 周目。</p><div>%s</div>' % figs
               + calc([(r'3\times3=9\ (\text{通り})', '')]))
    return problem([h, st1, st2, st3, st4 + miss(['× 1 と 2 で 8 をつくる並べ方を全部数える → ○ 1 周目で A に止まるものは、そこで終了するのでのぞく'])])


# ================= 大問5⑵ 45° =================
def pts45():
    k = 17
    pts = {'E': (0, 0), 'F': (6, 0), 'B': (6, 12), 'A': (0, 12)}
    rr = math.pi / 4 - math.atan2(12, -6)

    def T(p):
        x, y = p[0] - 6, p[1]
        return (x * math.cos(rr) - y * math.sin(rr), x * math.sin(rr) + y * math.cos(rr))
    x0, y0 = 50, 270
    Sx = lambda p: (x0 + p[0] * k, y0 - p[1] * k)
    P = {n: Sx(T(p)) for n, p in pts.items()}
    P['P'] = (P['A'][0], y0)
    P['Q'] = (P['A'][0], P['B'][1])
    P['R'] = (P['B'][0], y0)
    return P


def f45(hl):
    P = pts45()
    A, B, E, F, Pp, Q, R = (P[n] for n in 'ABEFPQR')
    s = ''
    if hl in ('water', 'seg'):
        s += poly([F, B, inter(B, (B[0] - 300, B[1]), E, F)], '#90caf9', 'none', 0, 0.5)
    s += poly([A, B, F, E], 'none', '#000', 1.6) + line((10, 270), (300, 270), '#555', 1.2)
    s += line(A, Pp, '#000', 1.2) + rightmark(Pp, A, R, 8)
    if hl == 'aef':
        s += poly([A, E, F], YEL, ORG, 2, 0.8) + rightmark(E, A, F, 9, ORG)
        s += L(lerp(A, E, 0.5), '12', -12, -6, 14, ORG, 'bold') + L(lerp(E, F, 0.5), '6', -10, 6, 14, ORG, 'bold') + L(lerp(A, F, 0.5), 'AF', 14, -4, 14, ORG, 'bold')
    if hl == 'afp':
        s += poly([A, F, Pp], '#ffcdd2', RED, 2, 0.7) + angmark(F, A, Pp, 30, RED, 1.6, label='45°', lsize=12, ldist=44)
        s += L(lerp(A, F, 0.5), '6√5', -20, -4, 13, RED, 'bold') + L(lerp(A, Pp, 0.5), 'AP', 14, 0, 13, RED, 'bold') + L(lerp(F, Pp, 0.5), 'FP', 0, 12, 13, RED, 'bold')
    if hl == 'sim':
        s += poly([A, B, Q], '#ffcdd2', RED, 1.8, 0.7) + poly([F, B, R], '#c8e6c9', GRN, 1.8, 0.7)
        s += line(B, R, GRN, 1.6, '4,3') + rightmark(Q, A, B, 7, RED) + rightmark(R, B, F, 7, GRN)
        s += L(lerp(A, B, 0.5), '6', 8, -6, 13, RED, 'bold') + L(lerp(B, F, 0.5), '12', 10, 6, 13, GRN, 'bold')
    if hl == 'seg':
        s += line(A, Q, RED, 4) + line(Q, Pp, BLU, 4) + line(F, Pp, ORG, 4) + line(Pp, R, PURPLE, 4) + line(B, R, GRN, 1.6, '4,3') + line(Q, B, BLU, 1.6)
        s += L(lerp(A, Q, 0.5), 'AQ', -16, 0, 13, RED, 'bold') + L(lerp(Q, Pp, 0.5), 'h', -10, 0, 15, BLU, 'bold')
        s += L(lerp(F, Pp, 0.5), '3√10', 0, 12, 12, ORG, 'bold') + L(lerp(Pp, R, 0.5), 'h/2'.replace('h/2', '½h'), 0, 12, 12, PURPLE, 'bold')
        s += L(lerp(B, R, 0.5), 'h', 8, 0, 14, GRN, 'bold')
    for n, p, d in [('A', A, (-2, -10)), ('B', B, (12, 0)), ('E', E, (-12, 0)), ('F', F, (-4, 12)), ('P', Pp, (6, 12)), ('Q', Q, (-10, -8))]:
        s += L(p, n, d[0], d[1], 13)
    if hl in ('sim', 'seg'):
        s += L(R, 'R', 8, 12, 13, GRN)
    return svg(310, 290, s)


def s52(no='⑵', unit='大問5'):
    P = pts45()
    A, B, F, Q, R = (P[n] for n in 'ABFQR')
    h = head('空間図形', unit + no, '容器を 45° 傾けたときの水面の高さ')
    h += mondai('辺FGを床につけたまま，線分AFが床と45°になるように容器をさらに傾けて，水をこぼしました。点Aから床に垂線をひき，床との交点をP，水面と線分APとの交点をQとするとき，床から水面までの高さPQを求めなさい。（6点）', side(0, '45'), 52) + answer(m(r'\dfrac{6\sqrt{10}}{5}\ \text{cm}'))
    h += RNI + SANHEI
    h += kata(['水面は B を通る水平線 → PQ ＝ B の高さ h', 'AP を 45° の直角三角形（1：1：√2）で出す', '△ABQ∽△FBR（1：2）で AQ を h の式にして、AQ＋QP＝AP'])
    st0 = step(1, '水面は B を通る水平線', '<p>B の方が低いので、水は B からこぼれる。水面（青）は B を通る水平線で、AP と Q で交わる。PQ は B の高さと同じ → これを h とする。</p>', side(1, '45'), 52)
    st1 = step(2, 'AF：△AEF で三平方', calc([
        (r'AF^2=12^2+6^2=180', '黄色の直角三角形'),
        (r'AF=\sqrt{180}=6\sqrt5', '180＝6×6×5'),
    ]) + rladder(180), f45('aef'), 50)
    st2 = step(3, 'AP：45° の直角三角形 AFP', calc([
        (r'AP=FP=\dfrac{AF}{\sqrt2}=\dfrac{6\sqrt5}{\sqrt2}', '1：1：√2'),
        (r'=\dfrac{6\sqrt5\times\sqrt2}{\sqrt2\times\sqrt2}=\dfrac{6\sqrt{10}}{2}=3\sqrt{10}', '有理化'),
    ]), f45('afp'), 50)
    zA, zB, zQ, zF, zR = (complex(*p) for p in (A, B, Q, F, R))
    # AQ を横向き（Q→A が右向き）にそろえる回転
    rot1 = abs(zA - zQ) / (zA - zQ)
    T1 = [zQ + (w - zQ) * rot1 * 2.2 for w in (zA, zB, zQ)]
    rot2 = abs(zF - zR) / (zF - zR)
    T2 = [zR + (w - zR) * rot2 * 1.1 for w in (zF, zB, zR)]
    cr = lambda T: ((T[1] - T[2]).conjugate() * (T[0] - T[2])).imag
    if (cr(T1) > 0) != (cr(T2) > 0):
        T2 = [zR + ((w - zR) * rot2 * 1.1).conjugate() for w in (zF, zB, zR)]
    T1 = [(w.real, w.imag) for w in T1]
    T2 = [(w.real, w.imag) for w in T2]
    st3 = step(4, '△ABQ と △FBR を同じ向きに並べる', two_tri(T1, T2, 'ABQ', 'FBR', '∽', marks=False) + calc([
        (r'\angle AQB=\angle FRB=90^\circ', '水平と垂直'),
        (r'\angle ABQ=\angle FBR', 'どちらも 90°−∠QBF'),
        (r'AB:FB=6:12=1:2', '相似比 1：2'),
        (r'AQ=\dfrac{1}{2}FR,\quad BQ=\dfrac{1}{2}BR=\dfrac{1}{2}h', '辺の長さも 2 分の 1'),
    ]), f45('sim'), 46)
    st4 = step(5, '長さを h で表して式をつくる', calc([
        (r'FR=FP+PR=3\sqrt{10}+\dfrac{1}{2}h', 'オレンジ＋紫（PR＝QB）'),
        (r'AQ=AP-QP=3\sqrt{10}-h', '赤＝AP−青'),
        (r'3\sqrt{10}-h=\dfrac{1}{2}\left(3\sqrt{10}+\dfrac{1}{2}h\right)', 'AQ＝FR の 2 分の 1'),
        (r'12\sqrt{10}-4h=6\sqrt{10}+h', '両辺に 4 をかける'),
        (r'5h=6\sqrt{10},\quad h=\dfrac{6\sqrt{10}}{5}', ''),
    ]), f45('seg'), 50)
    return problem([h, st0, st1, st2, st3, st4 + miss(['× PQ を AP の半分などと見当で決める → ○ 相似で式をつくる', '× 水面を E を通る線にする → ○ B の方が低いので B からこぼれる'])])
