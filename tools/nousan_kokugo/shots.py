"""問題用紙（スキャン・指を消したもの clean/pNN.png）の文字位置（OCR）から、
マーカー（黄＝根拠・赤枠＝傍線部・札）を引いて切り出す。"""
import os, re, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageChops
from locate import find, columns

HERE = os.path.dirname(os.path.abspath(__file__))
CLEAN = os.path.join(HERE, 'clean', 'p%d.png')
FONT = '/usr/share/fonts/truetype/bizud-gothic/BIZUDPGothic-Bold.ttf'
YEL = (255, 226, 60)
QCOL = {1: (150, 195, 255), 2: (140, 225, 160), 3: (255, 190, 120), 4: (205, 170, 255),
        5: (130, 220, 220), 6: (255, 160, 190), 7: (215, 205, 110), 8: (185, 185, 185), 9: (160, 210, 120), 10: (240, 170, 140), 11: (130, 200, 240), 12: (240, 140, 160)}
QTAG = {1: (37, 99, 235), 2: (22, 163, 74), 3: (234, 88, 12), 4: (124, 58, 237),
        5: (14, 154, 167), 6: (219, 39, 119), 7: (133, 120, 20), 8: (90, 90, 90), 9: (77, 124, 15), 10: (180, 83, 9), 11: (2, 132, 199), 12: (190, 18, 60)}
RED = (200, 30, 30)
TAGFILL = (255, 236, 140); TAGTEXT = (120, 80, 0)


@functools.lru_cache(None)
def gray(p):
    return np.array(Image.open(CLEAN % p).convert('L'))


@functools.lru_cache(None)
def tiers(p):
    """農三は1ページ1段。本文の上端（上の点線の下）〜フッター（柱）の上。"""
    a = gray(p) < 128; H, W = a.shape
    prof = a.sum(1) / W
    lines = [y for y in range(H) if prof[y] > 0.25]
    top = max([y for y in lines if y < 400], default=60) + 8
    rows = np.nonzero(a[:, int(W * .1):int(W * .9)].sum(1) > 3)[0]
    rows = rows[rows > H - 400]
    foot = H - 140
    if len(rows):
        r = rows[::-1]; s = r[0]
        for y in r[1:]:
            if s - y > 25: break
            s = y
        foot = s - 10
    return [(top, foot)]


def tier_of(p, y):
    return 0


@functools.lru_cache(None)
def bands(p, t):
    """その段の列（x0, x1）。右→左の順。"""
    y0, y1 = tiers(p)[t]
    a = gray(p)[y0:y1] < 128
    prof = a.sum(0)
    out = []; inb = False
    for x, v in enumerate(prof):
        if v > 6 and not inb: inb = True; s = x
        elif v <= 6 and inb:
            inb = False
            if x - s >= 10: out.append((s, x))
    if inb: out.append((s, len(prof)))
    # 近い帯（ルビなど）をまとめる
    m = []
    for b in out:
        if m and b[0] - m[-1][1] < 6: m[-1] = (m[-1][0], b[1])
        else: m.append(b)
    return sorted(m, key=lambda b: -b[0])


from locate import chars


def chars_in(p, ts, xr=None):
    T = tiers(p); x0, x1 = xr or (0, 99999)
    return [c for c in chars(p) if c[1] or c[3]
            if any(T[t][0] - 10 <= (c[2] + c[4]) / 2 <= T[t][1] + 10 for t in ts) and x0 <= (c[1] + c[3]) / 2 <= x1]


def locate(pages, phrase, nth=0, tol=None):
    """pages（ページ番号、または (ページ, 段の組) ）の中から phrase をさがす → (page, [rect...])"""
    best = None
    for pp in pages:
        p, ts, xr = (tuple(pp) + (None,) * 3)[:3] if isinstance(pp, tuple) else (pp, (0,), None)
        try:
            b, e, s = find(p, phrase, cs=chars_in(p, ts, xr), maxerr=(len(phrase) * tol if tol else None))
        except ValueError:
            continue
        if best is None or e < best[0]: best = (e, p, b, s)
    if best is None: raise ValueError(f'見つからない: {phrase} in {pages}')
    e, p, b, s = best
    rs = columns(b)
    # 列の幅を本文の文字の幅にそろえる
    out = []
    for (x0, y0, x1, y1) in rs:
        cx = (x0 + x1) / 2
        out.append((cx - 27, y0 - 2, cx + 27, y1 + 2))
    return p, out, e, s


def resolve(marks, pages):
    """marks: dict(k='ev'|'bou', t=phrase, tag=, rects=, p=) → 位置を決める。"""
    out = []
    for m in marks:
        m = dict(m)
        if m.get('rects'):
            m.setdefault('p', pages[0])
        else:
            try:
                p, rs, e, s = locate([m['p']] if m.get('p') else pages, m['t'], tol=m.get('tol'))
            except ValueError as ex:
                print('  !! マーカーが見つからない:', m['t']); continue
            m['p'] = p; m['rects'] = rs; m['err'] = e; m['ocr'] = s
        out.append(m)
    return out


def draw(p, marks, mode='card', qcolor=None):
    """ページ全体にマーカーを引いた画像（RGB）。mode='card'：黄＋赤枠 / 'list'：問題ごとの色"""
    im = Image.fromarray(gray(p)).convert('RGB')
    ov = Image.new('RGB', im.size, 'white'); d = ImageDraw.Draw(ov)
    top = Image.new('RGBA', im.size, (0, 0, 0, 0)); t = ImageDraw.Draw(top)
    for mk in marks:
        if mk['p'] != p: continue
        for (x0, y0, x1, y1) in mk['rects']:
            if mk['k'] == 'bou':
                t.rectangle((x0 - 4, y0 - 5, x1 + 4, y1 + 5), outline=RED + (255,), width=5)
            else:
                col = QCOL[mk.get('q', 1)] if mode == 'list' else YEL
                d.rectangle((x0 - 2, y0 - 4, x1 + 2, y1 + 4), fill=col)
    out = ImageChops.multiply(im, ov)
    out.paste(top, (0, 0), top)
    return out


def vtag(text, col, fg=(255, 255, 255), size=24):
    """縦書きの札（画像）。"""
    f = ImageFont.truetype(FONT, size)
    chs = re.findall(r'[①-⑳]|[0-9]+|.', text)
    w = size + 10; h = (size + 3) * len(chs) + 10
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 6, fill=col + (255,))
    for i, ch in enumerate(chs):
        tw = d.textlength(ch, font=f)
        d.text(((w - tw) / 2, 5 + (size + 3) * i), ch, font=f, fill=fg)
    return im


VCROP = True; VMIN = 1100


def piece(p, t, marks, extra=1, mode='card', minpx=520):
    """ページ p の段 t から、marks を含む列の範囲を切り出し、上に札の帯をつける。"""
    im = draw(p, marks, mode)
    y0, y1 = tiers(p)[t]
    B = bands(p, t)
    xs = []
    for mk in marks:
        if mk['p'] != p: continue
        for r in mk['rects']:
            if tier_of(p, (r[1] + r[3]) / 2) == t: xs += [r[0], r[2]]
    lo, hi = min(xs), max(xs)
    inside = [i for i, b in enumerate(B) if b[1] >= lo + 5 and b[0] <= hi - 5]
    if not inside: inside = [min(range(len(B)), key=lambda i: abs((B[i][0] + B[i][1]) / 2 - (lo + hi) / 2))]
    i0, i1 = min(inside), max(inside)       # i0 が右
    i0 = max(0, i0 - extra); i1 = min(len(B) - 1, i1 + extra)
    while B[i0][1] - B[i1][0] < minpx and (i0 > 0 or i1 < len(B) - 1):
        if i0 > 0: i0 -= 1
        if B[i0][1] - B[i1][0] < minpx and i1 < len(B) - 1: i1 += 1
    xb = (B[i0][1] + B[i0 - 1][0]) / 2 if i0 > 0 else B[i0][1] + 18
    xa = (B[i1][0] + B[i1 + 1][1]) / 2 if i1 < len(B) - 1 else B[i1][0] - 18
    # 上下：根拠のある高さのまわりだけ（文字を大きく見せるため）。短すぎるときは広げる。
    ys = [v for mk in marks if mk['p'] == p for r in mk['rects'] for v in (r[1], r[3])]
    cut = False
    if ys and VCROP:
        a0, a1 = max(y0, min(ys) - 230), min(y1, max(ys) + 230)
        while a1 - a0 < VMIN and (a0 > y0 or a1 < y1):
            a0 = max(y0, a0 - 40); a1 = min(y1, a1 + 40)
        cut = a0 > y0 + 60 or a1 < y1 - 60
        y0, y1 = a0, a1
    crop = im.crop((int(xa), int(y0), int(xb), int(y1)))
    piece.cut = getattr(piece, 'cut', False) or cut
    # 札の帯
    tags = [mk for mk in marks if mk['p'] == p and mk.get('tag') and mk['rects']
            and tier_of(p, (mk['rects'][0][1] + mk['rects'][0][3]) / 2) == t]
    TH = 0
    imgs = []
    for mk in tags:
        if mode == 'list':
            col = QTAG[mk.get('q', 1)]; tg = vtag(mk['tag'], col)
        elif mk['k'] == 'bou':
            tg = vtag(mk['tag'], RED)
        else:
            tg = vtag(mk['tag'], TAGFILL, TAGTEXT)
        r = mk['rects'][0]
        imgs.append(((r[0] + r[2]) / 2 - xa, tg))
        TH = max(TH, tg.height)
    if TH:
        TH += 14
        out = Image.new('RGB', (crop.width, crop.height + TH), 'white')
        out.paste(crop, (0, TH))
        dd = ImageDraw.Draw(out)
        used = []
        for cx, tg in sorted(imgs, key=lambda z: -z[0]):
            x = int(cx - tg.width / 2)
            while any(abs(x - u) < tg.width + 2 for u in used): x -= tg.width + 2
            used.append(x)
            out.paste(tg, (x, 4), tg)
            dd.line((cx, 4 + tg.height, cx, TH + 2), fill=(150, 150, 150), width=2)
        crop = out
    return crop


def join(pieces, gap=26):
    """右から左へ読む順に並べる（pieces[0] がいちばん右）。上をそろえる。"""
    h = max(p.height for p in pieces)
    w = sum(p.width for p in pieces) + gap * (len(pieces) - 1)
    out = Image.new('RGB', (w, h), 'white'); d = ImageDraw.Draw(out)
    x = w
    for i, p in enumerate(pieces):
        x -= p.width
        out.paste(p, (x, 0))
        if i < len(pieces) - 1:
            gx = x - gap // 2
            for y in range(10, h - 10, 22):
                d.line((gx, y, gx, y + 10), fill=(120, 120, 120), width=3)
            x -= gap
    return out


def shot(marks, mode='card'):
    """marks（位置が決まったもの）を、読む順（ページ順・上段→下段）に切り出してつなぐ。"""
    keys = []
    for mk in marks:
        for r in mk['rects']:
            k = (mk['p'], tier_of(mk['p'], (r[1] + r[3]) / 2))
            if k not in keys: keys.append(k)
    order = getattr(shot, 'order', None)
    keys.sort(key=lambda k: ((order.index(k[0]) if order and k[0] in order else -k[0]), k[1]))
    piece.cut = False
    ps = [piece(p, t, marks, mode=mode) for p, t in keys]
    shot.cut = piece.cut
    if len(ps) <= 3: return join(ps), keys
    # 3枚以上は2枚ずつの段にする（上の段から読む。段の中は右→左）
    rows = [join(ps[i:i + 2]) for i in range(0, len(ps), 2)]
    W = max(r.width for r in rows); gap = 30
    out = Image.new('RGB', (W, sum(r.height for r in rows) + gap * (len(rows) - 1)), 'white'); d = ImageDraw.Draw(out)
    y = 0
    for i, r in enumerate(rows):
        out.paste(r, (W - r.width, y)); y += r.height
        if i < len(rows) - 1:
            for x in range(10, W - 10, 22): d.line((x, y + gap // 2, x + 10, y + gap // 2), fill=(120, 120, 120), width=3)
            y += gap
    return out, keys
