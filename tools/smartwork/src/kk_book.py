#!/usr/bin/env python3
"""教科書（国語2年）の画像に、ワークの答えの根拠を黄色マーカーで引く。 python3 src/kk_book.py k2y|k2h 整えた画像とOCRのフォルダ 出力 [単元…]
画像＝c/NNN.png（幅1500）、OCR＝ocr/NNN.hocr（tesseract jpn_vert、文字の位置つき）。根拠の文を、OCRの文字とあいまいに合わせて位置を出す。合いが悪い所は「△」と出る"""
import sys, os, re, html, json, importlib, cv2, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, '..')]
IDX = {**{148 + k: k for k in range(11)}, **{166 + k: 11 + k for k in range(6)}, **{176 + k: 17 + k for k in range(9)}, 198: 26, **{200 + k: 27 + k for k in range(6)}, **{228 + k: 33 + k for k in range(6)}, 246: 40, 247: 41,
       **{250 + k: 42 + k for k in range(17)}, **{290 + k: 59 + k for k in range(10)}, 301: 69, 302: 70, 304: 71, 305: 72, 317: 73, 318: 74, 319: 75}
BOOK = {'坊っちゃん': range(148, 159), '短歌の味わい': range(166, 172), '短歌十首': range(166, 172), '夏の葬列': range(176, 185), 'ガイアの知性': (198, *range(200, 206)), '学ぶ力': range(228, 234), '豚': range(246, 248), '走れメロス': range(250, 267), '付属語のいろいろ': (301, 302, 304, 305)}
TWO = {*range(0, 11), 69, 73, 74}          # 上下2段のページ
FULL, GR = (70, 71, 72), '2'          # FULL＝ページの下まで本文がある（脚注なし）
BASE = None
def use1():
    """国語1年の教科書に切りかえる（画像の番号・2段組み・手書きの位置）"""
    global IDX, BOOK, TWO, FULL, FIX, GR
    GR = '1'; IDX = {**{134 + k: k for k in range(6)}, **{148 + k: 6 + k for k in range(3)}, **{154 + k: 9 + k for k in range(15)}, **{178 + k: 24 + k for k in range(5)}, 208: 29, 209: 30, 210: 31, **{212 + k: 32 + k for k in range(4)}, **{218 + k: 36 + k for k in range(6)},
        242: 42, 243: 43, **{248 + k: 44 + k for k in range(13)}, 270: 57, 271: 58, 272: 59, **{274 + k: 60 + k for k in range(4)}, 278: 64, 279: 65, **{281 + k: 66 + k for k in range(5)}, 286: 71, 287: 72}
    BOOK = {'蜘蛛の糸': range(134, 140), '河童と蛙': range(148, 151), 'オツベルと象': range(154, 169), '日本語の文字': range(270, 273), '子どもの権利': range(178, 183), '言葉がつなぐ世界遺産': (208, 209, 210, 212, 213, 214, 215),
        '単語のいろいろ': (286, 287), '四季の詩': (242, 243), '少年の日の思い出': range(248, 261), '方言と共通語': range(274, 278)}
    TWO = {*range(0, 6), *range(57, 73)}; FULL = (42, 43); FIX = FIX1
def parts_of(i): return [(0, .468), (.497, .95)] if i in TWO else [(0, .742)] if i not in FULL else [(0, 1)]
def page_chars(i, H):
    t = open(f'{BASE}/ocr/{i:03d}.hocr').read(); cols = []
    for ln in re.split(r"<span class='ocr_(?:line|textfloat|caption|header)'", t)[1:]:
        c = []
        for w in re.split(r"<span class='ocrx_word'", ln)[1:]:      # たて書きは1字ずつの箱がこわれるので、語の箱を字数で割る
            x0, y0, x1, y1 = map(int, re.search(r'bbox (\d+) (\d+) (\d+) (\d+)', w).groups()); s = [html.unescape(q) for q in re.findall(r"ocrx_cinfo'[^>]*>([^<]+)<", w)]
            c += [(x0, y0 + (y1 - y0) * k / len(s), x1, y0 + (y1 - y0) * (k + 1) / len(s), q) for k, q in enumerate(s)]
        if c: cols.append(c)
    parts = parts_of(i)
    out = []
    for a, b in parts:
        for c in cols:
            L = [x for x in c if a * H <= (x[1] + x[3]) / 2 < b * H]
            while L and not JP.match(L[-1][4]): L.pop()
            while L and not JP.match(L[0][4]): L.pop(0)
            L = [x for x in L if JP.match(x[4]) or x[4] in '!?-—']; out += [(*x[:5], (len(out), len(L), k), (a * H, b * H)) for k, x in enumerate(L)]
    return out
JP = re.compile('[ぁ-んァ-ヶー一-龥々「」『』、。…！？（）]')
NORM = str.maketrans('（）！？　ー—', '()!? -─')
def align(q, S):
    """q を S の中に、いちばん少ない直しで当てはめる。返り値：(直しの割合, qの各文字→Sの番号 or None)"""
    n, m = len(q), len(S); D = np.zeros((n + 1, m + 1), int); D[:, 0] = range(n + 1); s = np.array([ord(c) for c in S])
    for i in range(1, n + 1):
        sub = D[i - 1, :-1] + (s != ord(q[i - 1])); up = D[i - 1, 1:] + 1; best = np.minimum(sub, up)
        run = D[i, 0]
        for j in range(1, m + 1): run = min(run + 1, best[j - 1]); D[i, j] = run
    j = int(D[n].argmin()); cost = D[n, j]; M = [None] * n; i = n
    while i > 0:
        if j > 0 and D[i, j] == D[i - 1, j - 1] + (S[j - 1] != q[i - 1]): M[i - 1] = j - 1; i -= 1; j -= 1
        elif D[i, j] == D[i - 1, j] + 1: i -= 1
        else: j -= 1
    return cost / n, M
@functools.lru_cache(None)
def _mf(z): return ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Medium.ttc', z, index=0)
class Grid:
    """たて1行の文字のマス目。行ごとに、字と字のすき間がいちばん白くなるずれ（位相）をさがす"""
    def __init__(s, im):
        g = np.asarray(im.convert('L')).astype(np.float32); s.ink = np.clip(200 - g, 0, None); s.memo = {}; s.P = None
    def pitch(s, C):
        xs = sorted({round((c[0] + c[2]) / 2 / 12) * 12 for c in C}); best = None
        for P in np.arange(30, 48, .25):
            v = [s._fit(x, P)[0] for x in xs[::2]]; m = float(np.median(v))
            if best is None or m < best[0]: best = (m, P)
        s.P = float(best[1])
    def _fit(s, x, P):
        col = s.ink[:, max(0, int(x) - 14):int(x) + 15].sum(1); H = len(col); tot = col.sum() + 1; n = int(H // P); best = (9, 0)
        for f in np.arange(0, P, 1.):
            i = (f + P * np.arange(n)).astype(int); i = i[(i > 1) & (i < H - 2)]; e = float((col[i] + col[i - 1] + col[i + 1]).sum()) / 3 * P / tot
            if e < best[0]: best = (e, f)
        return best
    def cells(s, x, y0, y1):
        """この行の (ずれ, いちばん上のマス, いちばん下のマス)"""
        k = (round(x), round(y0)); q = ('b', round(y0))
        if q not in s.memo:          # 本文の下のはし（行の番号やドットの印は入れない）
            r = np.convolve(s.ink[int(y0):int(y1)].sum(1), np.ones(5) / 5, 'same'); s.memo[q] = y0 + np.where(r > .09 * np.percentile(r, 75))[0][-1]
        y1 = min(y1, s.memo[q])
        if k not in s.memo:
            f = s._fit(x, s.P)[1]; col = s.ink[int(y0):int(y1), max(0, int(x) - 15):int(x) + 16].sum(1); on = np.where(col > 60)[0]
            s.memo[k] = (f, int(np.floor((on[0] + y0 - f) / s.P + .12)), int(np.floor((on[-1] + y0 - f) / s.P - .1))) if len(on) else (f, 0, 0)
        return s.memo[k]
    def match(s, x, y, t, r):
        """明朝体でかいた t を、行 x の y のまわり ±r 字の所で重ねて、いちばん合う位置をさがす"""
        P = s.P; h = int(P * len(t)) + 2; I = Image.new('L', (38, h), 0); d = ImageDraw.Draw(I)
        for i, c in enumerate(t):
            if c not in ' 　、。「」『』（）ー…―！？!?・': d.text((19, P * i + P / 2), c, 255, _mf(int(P * .93)), anchor='mm')
        T = cv2.GaussianBlur(np.asarray(I), (0, 0), 1.6).astype(np.float32)
        if T.max() < 40: return 0, y
        if not hasattr(s, 'soft'): s.soft = cv2.GaussianBlur(np.clip(s.ink * 1.6, 0, 255), (0, 0), 1.6).astype(np.float32)
        x0, y0 = int(x) - 27, int(y - r * P); B = s.soft[max(0, y0):int(y + r * P) + h, max(0, x0):int(x) + 28]
        if B.shape[0] < h or B.shape[1] < 38: return 0, y
        R = cv2.matchTemplate(B, T, cv2.TM_CCOEFF_NORMED); _, v, _, (_, my) = cv2.minMaxLoc(R)
        return (v, max(0, y0) + my) if v > .25 else (v, y)
def spans(p, text, H, C, G):
    """本文の1行（==…==つき）→ [マーカーごとの (x, 上, 下)]。字数とマス目で、1字単位にそろえる"""
    S = ''.join(x[4][0] for x in C).translate(NORM); out = []; worst = 0; on = False; cur = []; chunks = [cur]; g = 0
    for tok in re.split(r'(==|…|\s)', text):
        if tok == '==': on = not on; g += on
        elif tok == '…': cur = []; chunks.append(cur)
        elif tok == '　' and cur: cur[-1][2] += 1          # 「！　」のあとの1字あき
        else: cur += [[c, g if on else 0, 1] for c in tok.strip()]
    groups = {}
    for ch in chunks:
        if not any(x[1] for x in ch): continue
        r, M = align(''.join(x[0] for x in ch).translate(NORM), S); worst = max(worst, r); at = 0
        for (c, k, w), j in zip(ch, M):
            if k: groups.setdefault(k, []).append((j, w))
    TX = {}; CT = {}
    for ch in chunks:
        for q, (c, k, w) in enumerate(ch):
            if not k: continue
            if k not in TX: TX[k] = []; CT[k] = [''.join(z[0] for z in ch[max(0, q - 3):q]), '']
            TX[k].append((c, w)); CT[k][1] = ''.join(z[0] for z in ch[q + 1:q + 4])
    def fix(G, x, b, m, ra, rb):
        f, top, bot = G.cells(x, ra, rb); y0, y1 = C[b][1], C[b][3]; t = round(((y1 - G.P if y1 - y0 > 1.7 * G.P else y0) - .6 * G.P - f) / G.P)
        return f, (t if t - top > 2 and bot - top + 1 > m + 2 else top), bot
    for k in sorted(groups):
        T = ''.join(t + ' ' * (w - 1) for t, w in TX[k]); fx = next((v for (fp, ft), v in FIX.items() if fp == p and T.startswith(ft)), None)
        if fx: out.append(fx); CHK.append((G, fx, T)); continue
        L = groups[k]; i0 = next((i for i, (j, _) in enumerate(L) if j is not None), None)
        if i0 is None: out.append([]); continue
        j0 = L[i0][0]; x0, y0, x1, y1, _, (base, ln, kk), (ra, rb) = C[j0]
        T = ''.join(t + ' ' * (w - 1) for t, w in TX[k]); n = len(T)
        colx = lambda b, m: float(np.median([(C[b + q][0] + C[b + q][2]) / 2 for q in range(m)]))
        x = colx(base, ln); f, top, bot = fix(G, x, base, ln, ra, rb); a, b = top + kk, bot + 1 - (ln - kk); est = (y0 + (0 if y1 - y0 < 1.7 * G.P else y1 - y0 - G.P) - .85 * G.P - f) / G.P
        c = (a if a == b else min(range(top, bot + 1), key=lambda v: abs(v - est) + .25 * min(abs(v - a), abs(v - b)))) - i0; seg = []; cur = base; i = 0
        pre, post = CT[k] if n < 5 else ('', '')
        sc, y = G.match(x, f + (c - len(pre)) * G.P, pre + T[:7] + post, 3.2); y += len(pre) * G.P; low = sc
        if sc < .58:          # 合いが悪いときは、となりの行もふくめて、行ぜんぶからさがす
            st = sorted({z[5][0] for z in C}); at = st.index(base)
            for w in st[max(0, at - 3):at + 3]:
                if C[w][5][1] < 3: continue
                xx = colx(w, C[w][5][1]); ff, tt, bb = G.cells(xx, *C[w][6]); room = bb + 1 - tt
                for z in range(1, min(n, 8) + 1):
                    e = pre + T[:z] + (post if z == n else '')
                    if z < min(n, 8) and len(e) < 4: continue
                    mid = ff + (tt + room / 2 - len(e) / 2) * G.P; v, yy = G.match(xx, mid, e, room / 2 + .5)
                    if z < min(n, 8) and abs(yy + len(e) * G.P - (ff + (bb + 1) * G.P)) > .7 * G.P: continue      # 途中で切れるのは行の終わりだけ
                    if yy + len(pre) * G.P < ff + (tt - .6) * G.P: continue          # 行の上にはみ出す置き方はなし
                    if v > sc + .08: sc, y, cur, x, f, top, bot = v, yy + len(pre) * G.P, w, xx, ff, tt, bb
                nn = next((q for q in st[st.index(w) + 1:] if C[q][5][1] >= 3), None)
                if nn is None: continue
                xn = colx(nn, C[nn][5][1]); fn, tn, _ = G.cells(xn, *C[nn][6])
                for z in range(1, 4):          # はじめの1〜3字だけ行の終わりにあり、つづきが次の行の上から始まる場合
                    if n - z < 4: break
                    v = G.match(xn, fn + tn * G.P, T[z:z + 7], .6)[0]
                    if v > sc + .08: sc, y, cur, x, f, top, bot = v, ff + (bb + 1 - z) * G.P, w, xx, ff, tt, bb
            low = sc
        while i < n:
            m = min(n - i, max(1, round((f + (bot + 1) * G.P - y) / G.P))); nx = cur + C[cur][5][1]
            while nx < len(C) and C[nx][5][1] < 4: nx += C[nx][5][1]          # ルビだけの行をとばす
            if n - i > m - 2 and nx < len(C):          # 行の終わりと次の行の始まりが両方合う字数をさがす
                x2 = colx(nx, C[nx][5][1]); f2, t2, b2 = fix(G, x2, nx, C[nx][5][1], *C[nx][6]); cand = []
                for q in range(m - 2, m + 3):
                    if q < 1 or q > n - i or y + (q - .4) * G.P > f + (bot + 1) * G.P + (G.P if T[i + q - 1] in '。、」' else 0): continue
                    e = T[max(i, i + q - 6):i + q]; s1 = G.match(x, y + (q - len(e)) * G.P, e, .5)[0]
                    s2 = G.match(x2, f2 + t2 * G.P, T[i + q:i + q + 6], .6)[0] if i + q < n else s1
                    cand.append((s1 * min(len(e), 6) + s2 * (min(6, n - i - q) if i + q < n else 0) if i + q < n else s1 * 12 - (6 if q > m + 1 else 0), q))
                m = max(cand)[1] if cand else m
            e = T[max(i, i + m - 6):i + m]; se, ye = G.match(x, y + (m - len(e)) * G.P, e, .6)
            seg.append((x, y - 2, max(ye + len(e) * G.P, y + G.P) - 1)); i += m
            if i < n:
                if nx >= len(C): break
                cur, x, f, top, bot = nx, x2, f2, t2, b2; v, y = G.match(x, f + top * G.P, T[i:i + 6], .6)
                if v < .4 and n - i > 2:          # 絵や写真の下から始まる行
                    ra, rb = C[nx][6]; v2, y2 = G.match(x, (ra + rb) / 2 - 3 * G.P, T[i:i + 6], (rb - ra) / 2 / G.P - 2)
                    if v2 > max(.45, v): y = y2; low = min(low, v2)
        LOW.append((round(low, 2), T, p))
        out.append(seg); CHK.append((G, seg, T))
    return worst, out
CHK, LOW = [], []
DCOL = ['#1769AA', '#2E7D32', '#B35C00']          # 大問の色（解説の見出しと同じ順）
def crops(p, segs, C, G, I):
    """1つの根拠（V）のマーカー → その行のまわりの切り抜き [(箱, 表示の大きさ, 上下を切ったか, 段の名前, 画像)…]。右に2行・左に1行、上下5字ぶんの文脈を付ける"""
    P = G.P; cols = {}
    for c in C: cols.setdefault(c[5][0], []).append((c[0] + c[2]) / 2)
    xs = sorted(float(np.median(v)) for v in cols.values() if len(v) > 3); dif = [b - a for a, b in zip(xs, xs[1:]) if 50 < b - a < 115]; W = float(np.median(dif)) if dif else 78.
    PT = sorted({c[6] for c in C}); by = {}
    for x, y0, y1 in segs:
        m = (y0 + y1) / 2; pt = next((ab for ab in PT if ab[0] <= m < ab[1]), None) or min(PT, key=lambda ab: abs((ab[0] + ab[1]) / 2 - m)); by.setdefault(pt, []).append((x, y0, y1))
    out = []
    for pt in sorted(by):
        S = sorted(by[pt], key=lambda s: -s[0]); CL = [[S[0]]]
        for s in S[1:]: CL[-1].append(s) if CL[-1][-1][0] - s[0] <= 3.3 * W else CL.append([s])
        cc = [c for c in C if c[6] == pt]; tx0, tx1 = min(c[0] for c in cc) - 16, max(c[2] for c in cc) + 34; ty0, ty1 = max(0, min(c[1] for c in cc) - 12), min(I.height, max(c[3] for c in cc) + 14)
        tops = [min(c[1] for c in cc if c[5][0] == b) for b in {c[5][0] for c in cc if c[5][1] >= 8}]
        if len(tops) >= 6: ty0 = max(ty0, float(np.percentile(tops, 15)) - 14)          # 柱（ページの上の題名）は入れない
        for k in CL:
            x0 = max(0, tx0, min(s[0] for s in k) - 1.5 * W); x1 = min(I.width, max(tx1, max(s[0] for s in k) + 30), max(s[0] for s in k) + 2.5 * W); x0 = min(x0, min(s[0] for s in k) - 26)
            ya, yb = min(s[1] for s in k), max(s[2] for s in k); ty0_, ty1_ = min(ty0, ya - 6), max(ty1, yb + 6); wa, wb = ya - 5 * P, yb + 5 * P
            if wb - wa < 16 * P: m = (16 * P - (wb - wa)) / 2; wa -= m; wb += m
            if ty1_ - ty0_ <= 27 * P: wa, wb = ty0_, ty1_          # 2段組みの1段は短いので、切らずに全部
            if wa - ty0_ < 3 * P: wa = ty0_
            if ty1_ - wb < 3 * P: wb = ty1_
            wa, wb = max(wa, ty0_), min(wb, ty1_); box = tuple(int(v) for v in (x0, wa, x1, wb)); a = np.asarray(I.crop(box)).copy(); m = np.zeros(a.shape[:2], bool)
            for x, y0, y1 in k: m[max(0, int(y0 - box[1])):max(0, int(y1 - box[1])), max(0, int(x - 19 - box[0])):max(0, int(x + 19 - box[0]))] = 1
            a[m] = (a[m].astype(np.uint16) * np.array([255, 240, 140], np.uint16) // 255).astype(np.uint8)
            s = 13 / P; h = box[3] - box[1]; cap = 470 if h > 30 * P else 380; s = min(s, cap / h)
            out.append((box, (round((box[2] - box[0]) * s), round(h * s)), (bool(wa > ty0_ + P), bool(wb < ty1_ - P)), ('上の段', '下の段')[PT.index(pt)] if len(PT) > 1 else '', Image.fromarray(a)))
    return out
def trim(I):
    """ページ画像の白いふちを切る（本文の一覧用）"""
    g = np.asarray(I.convert('L')) < 190; ys = np.where(g.sum(1) > 3)[0]; xs = np.where(g.sum(0) > 3)[0]
    return I.crop((max(0, xs[0] - 22), max(0, ys[0] - 22), min(I.width, xs[-1] + 22), min(I.height, ys[-1] + 22))) if len(ys) and len(xs) else I
# 自動で合わない所（1500px幅の画像での x, 上, 下）
FIX = {(262, '黒い風のように'): [(1827 - 1500, 955, 1220)], (166, '五・七・五'): [(822, 1950, 2085), (780, 1820, 1905)], (166, '空の青にも海'): [(398, 458, 1295)],
       (158, '坊っちゃんいつう'): [(850, 862, 1130), (785, 199, 590)],
       (301, '接続助詞'): [(1160, 1293, 1446)], (203, '彼女は私に'): [(647, 1784, 1828), (580, 202, 1682)], (205, '自然をコントロールしよう'): [(1090, 1798, 1845), (1020, 202, 1106)],
       (233, '「学力がない人'): [(1105, 1545, 1790), (1023, 152, 240)], (167, '「だ」の音'): [(617, 1220, 1800), (548, 202, 243)], (264, '疾風のごとく'): [(735, 1575, 1768), (662, 196, 236)], (252, '孤独'): [(859, 1224, 1300)]}
FIX1 = {(158, 'オツベルときたら'): [(234, 200, 620)], (162, 'オツベルかね'): [(799, 215, 470)], (180, '私も委員'): [(1265, 1035, 1200), (1187, 170, 355)], (139, '少しもそんな'): [(1066, 762, 1165), (982, 195, 610)], (139, '極楽ももう'): [(651, 590, 1122)], (134, '三途の河や'): [(402, 2008, 2235), (322, 1262, 1522)], (154, '牛飼い'): [(738, 368, 497)], (160, '森へ行くのは'): [(157, 1328, 1730)], (162, '苦しい'): [(376, 180, 302)], (162, '赤い竜の目'): [(628, 1688, 1730), (549, 155, 382)], (164, 'グララアガア、'): [(398, 562, 1106)],
        (167, 'パチパチ顔'): [(834, 1700, 1786), (752, 1000, 1313)], (180, '条約が守られ'): [(870, 782, 1190), (792, 172, 1067)], (180, '勧告を受け入れ'): [(710, 206, 550)], (180, '選ばれた'): [(1265, 165, 902)],
        (182, '平和な社会'): [(373, 1690, 1732), (295, 165, 398)], (182, '命の尊さ'): [(460, 1690, 1732), (378, 165, 398)], (182, '違いを認め'): [(1110, 262, 535)], (182, '知っているで'): [(878, 1335, 1732), (795, 165, 205)],
        (210, '見取り図'): [(972, 1625, 1665), (888, 165, 288)], (210, '細かな技法'): [(653, 1625, 1665), (570, 165, 890)], (210, '実物の彫刻と'): [(888, 1080, 1665), (810, 165, 205)], (214, '連綿と'): [(251, 1698, 1738), (174, 786, 1519)], (214, '師弟の間'): [(419, 1692, 1738), (333, 786, 1556)],
        (242, 'てふてふ'): [(776, 239, 398)], (242, '耳は貝'): [(406, 313, 552)], (242, '海'): [(331, 239, 279)], (242, '樺太'): [(642, 1943, 2234), (594, 1915, 2114)], (243, '涙をさそ'): [(897, 315, 655)]}
EV = os.environ.get('KK_EV')          # ここに、解説と合体する用の画像（本文の一覧・根拠ごとの切り抜き）と pack.json を出す
def pack(name, u, pages, im, ch, grid, evs, marked):
    D = f'{EV}/{name}/{u[0]}'; os.makedirs(D, exist_ok=True)
    for f in os.listdir(D): os.remove(f'{D}/{f}')
    P = {'pages': pages, 'ov': [], 'th': {}, 'ev': {}, 'names': [s[0] for s in u[5]]}
    for p in pages:
        I = trim(marked(p, 29, True)); I = I.resize((1050, round(I.height * 1050 / I.width)), Image.LANCZOS); I.save(f'{D}/o{p}.jpg', quality=64, optimize=True); P['ov'].append([p, f'o{p}.jpg', I.width, I.height])
        t = im[p].resize((150, round(im[p].height * 150 / im[p].width)), Image.LANCZOS); t.save(f'{D}/t{p}.jpg', quality=55); P['th'][p] = [f't{p}.jpg', round(t.height / t.width, 4)]
    n = 0
    for key, V in evs.items():
        for bi, L in V.items():
            byp = {}
            for p, g in L: byp.setdefault(p, []).extend(g)
            o = []
            for p in sorted(byp):
                for box, (w, h), cut, dan, I in crops(p, byp[p], ch[p], grid[p], im[p]):
                    n += 1; f = f'c{n}.jpg'; z = max(.62, min(1, 2.3 * w / I.width)); I.resize((round(I.width * z), round(I.height * z)), Image.LANCZOS).save(f'{D}/{f}', quality=70, optimize=True)
                    o.append({'p': p, 'img': f, 'w': w, 'h': h, 'cut': cut, 'dan': dan, 'box': [round(box[0] / im[p].width, 4), round(box[1] / im[p].height, 4), round(box[2] / im[p].width, 4), round(box[3] / im[p].height, 4)]})
            P['ev'].setdefault(key, {})[bi] = o
    json.dump(P, open(f'{D}/pack.json', 'w'), ensure_ascii=False)
def main():
    global BASE
    name, BASE, out = sys.argv[1:4]; only = sys.argv[4:]
    if name == 'k1y': use1()
    os.environ['SMART_SET'] = name; W = importlib.import_module('wk_' + name)
    F = ImageFont.truetype(os.path.expanduser('~/.fonts/BIZUDPGothic-Bold.ttf'), 21); bad = []
    for u in W.U:
        if u[1] not in BOOK or (only and u[0] not in only): continue
        pages = list(BOOK[u[1]]); im = {p: Image.open(f'{BASE}/c/{IDX[p]:03d}.png').convert('RGB') for p in pages}; ch = {p: page_chars(IDX[p], im[p].height) for p in pages}
        grid = {}
        for p in pages: grid[p] = Grid(im[p]); grid[p].pitch(ch[p])
        rect = {p: [] for p in pages}; chips = {p: [] for p in pages}; pos = {}; evs = {}
        for d, (nm, t, _, Q) in enumerate(u[5], 1):
            for c, lb, _, _, _, B in Q:
                run = None          # つづけて並ぶ V は、解説では1つの枠（切り抜きも1つにまとめる）
                for bi, b in enumerate(B):
                    if b[0] != 'V': run = None; continue
                    run = bi if run is None else run
                    p, text = b[2:].split('|', 1); p = int(p); r, G = spans(p, text, im[p].height, ch[p], grid[p])
                    if r > .34 or not G: bad.append(f'△ {u[0]} {nm} {lb} p.{p} {r:.2f} {text[:40]}')
                    lab = ((nm + ' ' if len(u[5]) > 1 and nm != lb else '') + lb).replace('✱', '＊')
                    for g in G:
                        if not g: bad.append(f'× {u[0]} {nm} {lb} p.{p} 箱なし {text[:30]}'); continue
                        rect[p] += [(x - 19, y0, x + 19, y1) for x, y0, y1 in g]; chips[p].append([g[0][0], g[0][1], lab, d]); pos.setdefault((d, c), []).append((p, g[0][1])); evs.setdefault(f'{d}-{c}', {}).setdefault(run, []).append((p, g))
        def marked(p, fz, col):
            I = im[p]; a = np.asarray(I).copy(); m = np.zeros(a.shape[:2], bool); Fz = F if fz == 21 else ImageFont.truetype(os.path.expanduser('~/.fonts/BIZUDPGothic-Bold.ttf'), fz)
            for x0, y0, x1, y1 in rect[p]: m[max(0, int(y0)):int(y1), max(0, int(x0)):int(x1)] = 1
            a[m] = (a[m].astype(np.uint16) * np.array([255, 240, 140], np.uint16) // 255).astype(np.uint8); I = Image.fromarray(a); dr = ImageDraw.Draw(I)
            # 番号の札：マーカーの始まりの右どなり（行と行の間）に、たて書きで置く。同じ所は1つにまとめる
            M = []
            for x, y, lab, d in sorted(chips[p], key=lambda z: (-z[0], z[1])):
                e = next((k for k in M if abs(k[0] - x) < 26 and abs(k[1] - y) < 60), None)
                if e: e[2] += [lab] if lab not in e[2] else []
                else: M.append([x, y, [lab], d])
            for x, y, L, d in M:
                s = '・'.join(L); w = dr.textlength(s, Fz) + 12; t = Image.new('RGB', (int(w), fz + 4), DCOL[(d - 1) % 3] if col else '#1F4E79'); ImageDraw.Draw(t).text((6, 1), s, '#fff', Fz); t = t.rotate(-90, expand=True)
                X = int(min(I.width - fz - 6, x + 16)); Y = int(max(4, min(I.height - t.height - 4, y - 2))); I.paste(t, (X, Y))
            return I
        ims = [marked(p, 21, False) for p in pages]
        if EV: pack(name, u, pages, im, ch, grid, evs, marked)
        ims = [i.resize((1240, round(i.height * 1240 / i.width)), Image.LANCZOS) for i in ims]; f = f'{out}/{W_PRE(name)}-{u[0]}-kyokasho'
        import pymupdf, io
        doc = pymupdf.open()
        for i in ims:
            b = io.BytesIO(); i.save(b, 'JPEG', quality=62, optimize=True); g = doc.new_page(width=595, height=595 * i.height / i.width); g.insert_image(g.rect, stream=b.getvalue())
        doc.set_metadata({'title': f'国語{GR}年 教科書 {u[1]}（ワークの答えの根拠に黄色マーカー）'}); doc.save(f + '.pdf', garbage=4, deflate=True)
        # 位置：問題・解説と同じ（大問, 小問）の組。根拠が教科書にない問は、前の問の所
        marks, nav, btn, last = [], [], [], (pages[0], 60)
        for d, (nm, _, _, Q) in enumerate(u[5], 1):
            first = True
            for c, lb, *_ in Q:
                last = pos.get((d, c), [last])[0]; k = pages.index(last[0]) + 1; y = max(0, round(last[1] / im[last[0]].height - .015, 4))
                if first: marks.append([k, y, d, 0]); nav.append([k, y, d, 0, nm]); first = False
                marks.append([k, y, d, c]); nav.append([k, y, d, c, lb])
                if (d, c) in pos: btn.append([k, .02, y, d, c, lb])
        pg = []; 
        for k in range(1, len(pages) + 1): a = [m[2] for m in marks if m[0] == k]; pg.append(a[0] if a else pg[-1] if pg else 1)
        json.dump({'keep': True, 'pages': pg, 'marks': marks, 'nav': nav, 'btn': btn}, open(f + '.daimon.json', 'w'), ensure_ascii=False, separators=(',', ':'))
        print(u[0], u[1], len(pages), 'ページ', os.path.getsize(f + '.pdf') // 1024, 'KB', '根拠', sum(map(len, pos.values())))
    print('\n'.join(bad) or '注意なし')
    print('合いの低い順', sorted(LOW)[:25])
    if os.environ.get('CHKIMG'):      # 確かめ用：マーカーの最初と最後の1字を切り出して、文字とならべる
        n, cw = 44, 44; P = 30; rh = P * 9 + 40; S = Image.new('RGB', (cw * n, rh * (len(CHK) // n + 1)), 'white'); d = ImageDraw.Draw(S); F2 = ImageFont.truetype(os.path.expanduser('~/.fonts/BIZUDPGothic-Regular.ttf'), 15)
        for i, (G, seg, t) in enumerate(CHK):
            X, Y = i % n * cw, i // n * rh; p = G.P
            for x, y, h, oy, y0, y1 in ((seg[0][0], seg[0][1] - p, 4.5, 0, *seg[0][1:]), (seg[-1][0], seg[-1][2] - 3.2 * p, 4.2, P * 4.7, *seg[-1][1:])):
                a = 255 - np.clip(G.ink[max(0, int(y)):int(y + h * p), int(x) - 19:int(x) + 19] * 1.3, 0, 255).astype(np.uint8); A = np.stack([a] * 3, -1); yy = np.arange(len(a)) + max(0, int(y)); A[(yy >= y0) & (yy < y1), :, 2] //= 2
                I = Image.fromarray(A); S.paste(I.resize((36, int(I.height * P / p))), (X, int(Y + oy)))
            t = t.strip(); d.text((X, Y + P * 9), t[:2], 'red', F2); d.text((X, Y + P * 9 + 17), t[-2:], 'blue', F2)
        S.save(os.environ['CHKIMG'])
W_PRE = lambda n: 'work-' + n
if __name__ == '__main__': main()
