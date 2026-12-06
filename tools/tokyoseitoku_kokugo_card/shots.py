"""問題用紙（スキャン・90度回転ずみ）にマーカーを引いて切り出す。"""
import re, os
from PIL import Image, ImageDraw, ImageFont, ImageChops
from locate import find, columns, chars, align, segs2, bands, NORM

ROT = os.path.join(os.path.dirname(os.path.abspath(__file__)),'y'+os.environ['TSY'],'rot','p%d.png')
FONT = os.path.expanduser('~/.fonts/BIZUDPGothic-Bold.ttf')
YEL = (255, 232, 70)
QCOL = {1: (150, 195, 255), 2: (140, 225, 160), 3: (255, 190, 120), 4: (205, 170, 255),
        5: (130, 220, 220), 6: (255, 160, 190), 7: (210, 210, 120), 8: (180, 180, 180)}
QTAG = {1: (37, 99, 235), 2: (22, 163, 74), 3: (234, 88, 12), 4: (124, 58, 237),
        5: (14, 154, 167), 6: (219, 39, 119), 7: (133, 120, 20), 8: (90, 90, 90)}
RED = (185, 28, 28)


def span(p, spec):
    """spec: 文脈つき文字列。［ ］で囲んだ部分のマス（列ごとの長方形）を返す。"""
    m = re.search(r'［(.+?)］', spec)
    full = spec.replace('［', '').replace('］', '')
    from locate import cells2
    cl = cells2(p, full)
    if m:
        pre = len(spec[:m.start()].translate(NORM)); n = len(m.group(1).translate(NORM))
        cl = cl[pre:pre + n]
    res = {}
    for a_, c_, y0, y1, k in cl:
        r = res.setdefault(k, [a_, c_, y0, y1]); r[2] = min(r[2], y0); r[3] = max(r[3], y1)
    return [(v[0], v[2], v[1], v[3]) for k, v in sorted(res.items())]


def col_centers(p, y0=None, y1=None):
    xs = sorted((c[1] + c[3]) / 2 for c in chars(p))
    cols = []
    for x in xs:
        if cols and x - cols[-1][-1] < 30:
            cols[-1].append(x)
        else:
            cols.append([x])
    return [sum(c) / len(c) for c in cols if len(c) >= 3]


def marked(p, marks, mode='card'):
    """marks: list of dict(t=spec, k='ev'|'bou', tag=str, q=int)。画像と使った列の範囲を返す。"""
    im = Image.open(ROT % p).convert('RGB')
    ov = Image.new('RGB', im.size, 'white'); d = ImageDraw.Draw(ov)
    top = Image.new('RGBA', im.size, (0, 0, 0, 0)); t = ImageDraw.Draw(top)
    f = ImageFont.truetype(FONT, 30)
    xs = []
    for mk in marks:
        cols = mk['rects'] if mk.get('rects') else span(p, mk['t'])
        for i, (x0, y0, x1, y1) in enumerate(cols):
            xs += [x0, x1]
            if mk['k'] == 'bou':
                t.rectangle((x0 - 6, y0 - 6, x1 + 6, y1 + 6), outline=RED + (255,), width=4)
            else:
                col = QCOL[mk.get('q', 1)] if mode == 'list' else YEL
                d.rectangle((x0 - 5, y0 - 8, x1 + 5, y1 + 8), fill=col)
        if mk.get('tag') and cols:
            x0, y0, x1, y1 = cols[0]
            col = QTAG[mk.get('q', 1)] if mode == 'list' else RED
            f2 = ImageFont.truetype(FONT, 21)
            chs = list(mk['tag'].replace('問', '問\n').replace('\n', ''))
            if mk['tag'].startswith('問'):
                tg = mk['tag'][1:].replace('（2）', '②').replace('（1）', '①')
                chs = ['問'] + (list(tg) if '②' in tg or '①' in tg else [tg])
            hgt = 24 * len(chs) + 8
            bx = (x1 + 3, y0, x1 + 29, y0 + hgt)
            t.rounded_rectangle(bx, 5, fill=col + (255,))
            for i, ch in enumerate(chs):
                tw = t.textlength(ch, font=f2)
                t.text((bx[0] + (26 - tw) / 2, bx[1] + 3 + 24 * i), ch, font=f2, fill='white')
            xs += [bx[2]]
    out = ImageChops.multiply(im, ov)
    out.paste(top, (0, 0), top)
    return out, xs


def text_bounds(p, xa, xb):
    B = [r for r in bands(p) if r[0] >= xa - 2 and r[1] <= xb + 2]
    return min(r[2] for r in B), max(r[3] for r in B)


def piece(p, marks, extra=1, xr=None, yr=None, mode='card'):
    im, xs = marked(p, marks, mode)
    B = sorted(bands(p), key=lambda r: r[0])  # 左→右
    if xr is None:
        lo, hi = min(xs), max(xs)
        inside = [i for i, r in enumerate(B) if r[1] >= lo - 5 and r[0] <= hi + 5]
        i0 = max(0, min(inside) - extra); i1 = min(len(B) - 1, max(inside) + extra)
        xa = (B[i0 - 1][1] + B[i0][0]) / 2 if i0 > 0 else B[i0][0] - 20
        xb = (B[i1][1] + B[i1 + 1][0]) / 2 if i1 < len(B) - 1 else B[i1][1] + 20
        xb = max(xb, hi + 6)
    else:
        xa, xb = xr
    if yr is None:
        ya, yb = text_bounds(p, xa, xb)
        ya -= 20; yb += 20
    else:
        ya, yb = yr
    return im.crop((int(xa), int(max(0, ya)), int(xb), int(min(im.height, yb))))


def join(pieces, gap=24):
    """右から左へ読む順に並べる（pieces[0] がいちばん右）。"""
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
