#!/usr/bin/env python3
"""HTML の中の図（インライン SVG）で、辺の横に置いた長さの文字（6、8cm、2√3、8−x など）を
寸法線（辺と平行な点線＋両はしの短い線＋まん中に長さ）に置きかえる（先生の指示：2026-12-15
「どこからどこまでの長さかわかるように、点線で点と点を結ぶ」）。

PDF にする前の HTML にかけるので、図の座標がそのまま使えて pdf_sunpo.py より正確。
  from sunpo_svg import convert_html
  html, n, miss = convert_html(html)
類題プリントの mk.py（公立・農三・東京成徳・正智）から呼ぶ。

すでに寸法線のもの（白い四角の上の文字）、角度（°）、点の名前（大文字）、座標グラフ（薄い格子のある図）の
目もりは変えない。
"""
import math
import re

LEN = re.compile(r"^(?:(?:縦|横|たて|よこ|高さ|底辺|半径|直径)\s*)?\(?[0-9a-z√.＋−+\-ー() ]*[0-9a-z][0-9√.′]*\)?\s*(cm|m)?$")
NUM = lambda v: float(v)
ATTR = lambda tag, k: (re.search(r'\b%s="([^"]*)"' % k, tag) or [None, None])[1]
LIGHT = re.compile(r"#(?:c|d|e|f|b)[0-9a-f](?:[0-9a-f]{4})?$|#(?:ccc|ddd|eee|bbb|aaa)$", re.I)


def _line(p, q, color, w, dash=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ''
    return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"%s stroke-linecap="round"/>' % (
        p[0], p[1], q[0], q[1], color, w, d)


def dim(p, q, label, toward, color='#333', size=14, weight='bold', off=13, avoid=()):
    dx0, dy0 = q[0] - p[0], q[1] - p[1]
    L0 = math.hypot(dx0, dy0) or 1
    nx0, ny0 = dy0 / L0, -dx0 / L0
    if toward[0] * nx0 + toward[1] * ny0 < 0:
        nx0, ny0 = -nx0, -ny0
    for _ in range(2):      # 点の名前に重なるときは少し外へ
        hit = False
        for a in avoid:
            P0 = (p[0] + nx0 * off, p[1] + ny0 * off)
            t = ((a[0] - P0[0]) * dx0 + (a[1] - P0[1]) * dy0) / (L0 * L0)
            if -0.08 < t < 1.08 and abs((a[0] - P0[0]) * -dy0 / L0 + (a[1] - P0[1]) * dx0 / L0) < 8:
                hit = True
        if not hit:
            break
        off += 9
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy) or 1
    ux, uy = dx / L, dy / L
    nx, ny = uy, -ux
    if toward[0] * nx + toward[1] * ny < 0:
        nx, ny = -nx, -ny
    P = (p[0] + nx * off, p[1] + ny * off)
    Q = (q[0] + nx * off, q[1] + ny * off)
    s = _line((p[0] + nx * 3, p[1] + ny * 3), (P[0] + nx * 4, P[1] + ny * 4), color, 0.9)
    s += _line((q[0] + nx * 3, q[1] + ny * 3), (Q[0] + nx * 4, Q[1] + ny * 4), color, 0.9)
    s += _line(P, Q, color, 1.3, '4,3')
    for E in (P, Q):
        s += _line((E[0] - nx * 5, E[1] - ny * 5), (E[0] + nx * 5, E[1] + ny * 5), color, 1.4)
    M = ((P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2)
    plain = re.sub(r'<[^>]+>', '', label)
    w = len(plain) * size * 0.62 + 6
    if abs(ux) > 0.05 and abs(uy) > 0.05:      # ななめの辺：文字は点線の外側
        lo = abs(nx) * w / 2 + abs(ny) * (size / 2 + 2) + 2
        M = (M[0] + nx * lo, M[1] + ny * lo)
    h = size + 4
    s += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="3" fill="#fff" fill-opacity="0.92"/>' % (M[0] - w / 2, M[1] - h / 2, w, h)
    s += '<text x="%.1f" y="%.1f" font-size="%s" fill="%s" text-anchor="middle" font-weight="%s" dominant-baseline="central">%s</text>' % (
        M[0], M[1], size, color, weight, label)
    return s


def _pts(s):
    v = [float(x) for x in re.split(r'[ ,]+', s.strip()) if x]
    return list(zip(v[0::2], v[1::2]))


def _segments(body):
    segs, pts = [], []
    for m in re.finditer(r'<line\b[^>]*>', body):
        t = m.group(0)
        col = ATTR(t, 'stroke') or '#000'
        w = float(ATTR(t, 'stroke-width') or 1)
        p = (NUM(ATTR(t, 'x1')), NUM(ATTR(t, 'y1')))
        q = (NUM(ATTR(t, 'x2')), NUM(ATTR(t, 'y2')))
        pts += [p, q]
        if col == 'none' or LIGHT.match(col) or w > 3.5:
            continue
        segs.append((p, q))
    for m in re.finditer(r'<(polygon|polyline)\b[^>]*>', body):
        t = m.group(0)
        col = ATTR(t, 'stroke') or 'none'
        P = _pts(ATTR(t, 'points') or '')
        pts += P
        if col == 'none' or LIGHT.match(col) or len(P) < 2:
            continue
        E = list(zip(P, P[1:])) + ([(P[-1], P[0])] if m.group(1) == 'polygon' else [])
        segs += E
    for m in re.finditer(r'<circle\b[^>]*>', body):
        t = m.group(0)
        if float(ATTR(t, 'r') or 99) <= 5:
            pts.append((NUM(ATTR(t, 'cx')), NUM(ATTR(t, 'cy'))))
    return segs, pts


def _inter(segs):
    """線どうしの交点（点の名前がなくても、そこで区切れるように）"""
    res = []
    for i, (p, q) in enumerate(segs):
        for p2, q2 in segs[i + 1:]:
            dx, dy = q[0] - p[0], q[1] - p[1]
            ex, ey = q2[0] - p2[0], q2[1] - p2[1]
            den = dx * ey - dy * ex
            if abs(den) < 1e-6:
                continue
            t = ((p2[0] - p[0]) * ey - (p2[1] - p[1]) * ex) / den
            u = ((p2[0] - p[0]) * dy - (p2[1] - p[1]) * dx) / den
            if -0.01 <= t <= 1.01 and -0.01 <= u <= 1.01:
                res.append((p[0] + dx * t, p[1] + dy * t))
    return res


def _strip(p, q, cx, cy, segs):
    """文字が、平行な2本の線のあいだ（表のマス・すごろくのマス）にあるか"""
    L = math.hypot(q[0] - p[0], q[1] - p[1])
    ux, uy = (q[0] - p[0]) / L, (q[1] - p[1]) / L
    sd = (cx - p[0]) * -uy + (cy - p[1]) * ux
    for a, b in segs:
        L2 = math.hypot(b[0] - a[0], b[1] - a[1])
        if L2 < 10 or abs((b[0] - a[0]) / L2 * -uy + (b[1] - a[1]) / L2 * ux) > 0.08:
            continue
        d2 = (cx - a[0]) * -uy + (cy - a[1]) * ux
        if d2 * sd < 0 and abs(d2) < 26:
            t1 = ((a[0] - cx) * ux + (a[1] - cy) * uy)
            t2 = ((b[0] - cx) * ux + (b[1] - cy) * uy)
            if min(t1, t2) < 6 and max(t1, t2) > -6:
                return True
    return False


def _cands(segs, pts):
    pts = pts + _inter(segs)
    out = []
    for p, q in segs:
        L = math.hypot(q[0] - p[0], q[1] - p[1])
        if L < 18:
            continue
        ux, uy = (q[0] - p[0]) / L, (q[1] - p[1]) / L
        ts = {0.0, L}
        for r in pts:
            if abs((r[0] - p[0]) * -uy + (r[1] - p[1]) * ux) < 1.5:
                t = (r[0] - p[0]) * ux + (r[1] - p[1]) * uy
                if 4 < t < L - 4:
                    ts.add(t)
        ts = sorted(ts)
        for i in range(len(ts)):
            for j in range(i + 1, len(ts)):
                a, b = ts[i], ts[j]
                if b - a >= 18:
                    out.append(((p[0] + ux * a, p[1] + uy * a), (p[0] + ux * b, p[1] + uy * b)))
    return out


def _convert_svg(svg, ctx=''):
    head = re.match(r'<svg\b[^>]*>', svg).group(0)
    body = svg[len(head):-len('</svg>')]
    if 'data-sunpo' in head:
        return svg, 0, []
    # 座標グラフ（薄い格子）は目もりがあるので変えない
    grid = sum(1 for m in re.finditer(r'<line\b[^>]*>', body) if LIGHT.match(ATTR(m.group(0), 'stroke') or '#000'))
    if grid >= 4 or '<ellipse' in body:      # 素因数分解のはしご（だ円の囲み）も変えない
        return svg, 0, []
    plains = [re.sub(r'<[^>]+>', '', t).strip() for t in re.findall(r'<text\b[^>]*>(.*?)</text>', body, re.S)]
    if 'O' in plains and ('x' in plains or 'y' in plains):     # 座標平面（グラフ）は変えない
        return svg, 0, []
    segs, pts = _segments(body)
    # 点の名前（大文字）の近くに頂点がないとき（接点など）は、名前から一番近い線の上に点を置く
    labs = []
    for m in re.finditer(r'<text\b([^>]*)>([A-Z]′?)</text>', body):
        x, y = float(ATTR('<' + m.group(1), 'x')), float(ATTR('<' + m.group(1), 'y'))
        labs.append((x, y))
        allp = pts + _inter(segs)
        if any(math.hypot(v[0] - x, v[1] - y) < 18 for v in allp):
            continue
        best = None
        for a, b in segs:
            L = math.hypot(b[0] - a[0], b[1] - a[1])
            if L < 1:
                continue
            ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L
            t = (x - a[0]) * ux + (y - a[1]) * uy
            d = abs((x - a[0]) * -uy + (y - a[1]) * ux)
            if 6 < t < L - 6 and d < 20 and (best is None or d < best[0]):
                best = (d, (a[0] + ux * t, a[1] + uy * t))
        if best:
            pts.append(best[1])
    cands = _cands(segs, pts)
    # 素因数分解のはしご・表など、同じ x に数が3つ以上ならぶものは変えない
    xs = {}
    for m in re.finditer(r'<text\b([^>]*)>(.*?)</text>', body, re.S):
        if re.fullmatch(r'[0-9.]+', re.sub(r'<[^>]+>', '', m.group(2)).strip()):
            k = round(float(ATTR('<' + m.group(1), 'x') or 0) / 3)
            xs[k] = xs.get(k, 0) + 1
    stack = {k for k, v in xs.items() if v >= 3}
    n, miss, used = 0, [], []
    out = []
    pos = 0
    for m in re.finditer(r'(<rect\b[^>]*>\s*)?<text\b([^>]*)>(.*?)</text>', body, re.S):
        if m.group(1) and '#fff' in m.group(1):        # すでに寸法線
            continue
        attrs, inner = m.group(2), m.group(3)
        plain = re.sub(r'<[^>]+>', '', inner).strip()
        if not plain or not LEN.match(plain) or '°' in plain or re.search(r'[A-Z]', plain):
            continue
        if re.fullmatch(r'[a-z]', plain) and plain not in ('x', 'a', 'r'):
            continue
        size = float(ATTR('<' + attrs, 'font-size') or 14)
        if round(float(ATTR('<' + attrs, 'x') or 0) / 3) in stack:
            continue
        x, y = float(ATTR('<' + attrs, 'x')), float(ATTR('<' + attrs, 'y'))
        anc = ATTR('<' + attrs, 'text-anchor') or 'start'
        w = len(plain) * size * 0.6
        cx = x + (w / 2 if anc == 'start' else -w / 2 if anc == 'end' else 0)
        cy = y if 'central' in attrs else y - size * 0.35
        best = None
        for p, q in cands:
            L = math.hypot(q[0] - p[0], q[1] - p[1])
            ux, uy = (q[0] - p[0]) / L, (q[1] - p[1]) / L
            t = ((cx - p[0]) * ux + (cy - p[1]) * uy) / L
            d = abs((cx - p[0]) * -uy + (cy - p[1]) * ux)
            if not (0.25 <= t <= 0.75) or d > max(22, size * 1.7) or d < 2:
                continue
            mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
            sc = math.hypot(cx - mx, cy - my)
            if best is None or sc < best[0]:
                best = (sc, p, q, d)
        if not best:
            miss.append(plain)
            continue
        sc0, p, q, dd = best
        if re.fullmatch(r'[a-z]', plain):      # 辺のまん中より頂点に近い x は角の x
            if any(math.hypot(cx - v[0], cy - v[1]) <= sc0 + 2 for v in pts + _inter(segs)):
                continue
        if _strip(p, q, cx, cy, segs) or w + 10 > math.hypot(q[0] - p[0], q[1] - p[1]):
            continue
        key = tuple(sorted([(round(p[0]), round(p[1])), (round(q[0]), round(q[1]))]))
        if key in used:
            miss.append(plain)
            continue
        used.append(key)
        L = math.hypot(q[0] - p[0], q[1] - p[1])
        ux, uy = (q[0] - p[0]) / L, (q[1] - p[1]) / L
        t = (cx - p[0]) * ux + (cy - p[1]) * uy
        tow = (cx - (p[0] + ux * t), cy - (p[1] + uy * t))
        col = ATTR('<' + attrs, 'fill') or '#333'
        wt = ATTR('<' + attrs, 'font-weight') or 'bold'
        start = m.start() + (len(m.group(1)) if m.group(1) else 0)
        out.append(body[pos:start])
        out.append(dim(p, q, inner, tow, col, size, 'bold' if wt in ('normal', 'bold') else wt, off=max(10, min(dd, 18)), avoid=labs))
        pos = m.end()
        n += 1
    out.append(body[pos:])
    # 問題文・解説の「AB＝6cm」から、文字のない辺にも寸法線を足す（点と点を点線で結ぶ）
    add = _from_text(body, ctx, segs, pts, cands, used, labs)
    if add:
        out.append(add[0])
        n += add[1]
    if n == 0:
        return svg, 0, miss
    head2 = head[:-1] + ' data-sunpo="1" overflow="visible">'
    return head2 + ''.join(out) + '</svg>', n, miss


VAL = r'(\d+(?:\.\d+)?√\d+|√\d+|\d+(?:\.\d+)?)\s*(?:cm|m)?(?![\d.√×÷+\-−/^＋（(\\:：°])(?!\s*[＝=])'


def _plain_ctx(t):
    t = re.sub(r'\\sqrt\{?(\d+)\}?', r'√\1', t)
    t = re.sub(r'\\text\{([^}]*)\}', r'\1', t)
    t = t.replace('\\ ', '').replace('\\,', '').replace('\\quad', ' ')
    t = re.sub(r'<[^>]+>', ' ', t)
    return re.sub(r'\s+', ' ', t)


def _facts(ctx):
    f = {}
    for m in re.finditer(r'((?:[A-Z]′?[A-Z]′?\s*[＝=]\s*)+)' + VAL, ctx):
        names = re.findall(r'([A-Z]′?[A-Z]′?)\s*[＝=]', m.group(1))
        for nm in names:
            k = ''.join(sorted(re.findall(r'[A-Z]′?', nm)))
            v = m.group(2)
            f.setdefault(k, set()).add(v)
    return {k: v.pop() for k, v in f.items() if len(v) == 1}


def _overlap(k1, k2):
    """2つの区間が同じ直線上で重なるか（寸法線が重ならないように）"""
    (a, b), (c, d) = k1, k2
    L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
    ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L
    for r in (c, d):
        if abs((r[0] - a[0]) * -uy + (r[1] - a[1]) * ux) > 2:
            return False
    t1 = (c[0] - a[0]) * ux + (c[1] - a[1]) * uy
    t2 = (d[0] - a[0]) * ux + (d[1] - a[1]) * uy
    return max(t1, t2) > 2 and min(t1, t2) < L - 2


def _from_text(body, ctx, segs, pts, cands, used, labs=()):
    facts = _facts(ctx)
    if not facts:
        return None
    names = {}
    for m in re.finditer(r'<text\b([^>]*)>([A-Z]′?)</text>', body):
        x, y = float(ATTR('<' + m.group(1), 'x')), float(ATTR('<' + m.group(1), 'y'))
        vs = [v for v in pts if math.hypot(v[0] - x, v[1] - y) < 24]
        if vs:
            names.setdefault(m.group(2), min(vs, key=lambda v: math.hypot(v[0] - x, v[1] - y)))
    shown = {re.sub(r'(cm|m)$', '', re.sub(r'<[^>]+>', '', t).strip()) for t in re.findall(r'<text\b[^>]*>(.*?)</text>', body, re.S)}
    if not pts:
        return None
    gx = sum(v[0] for v in pts) / len(pts)
    gy = sum(v[1] for v in pts) / len(pts)
    s, n = '', 0
    for k, v in facts.items():
        a, b = re.findall(r'[A-Z]′?', k)
        if a not in names or b not in names or v in shown:
            continue
        P, Q = names[a], names[b]
        ok = any(math.hypot(p[0] - P[0], p[1] - P[1]) < 2 and math.hypot(q[0] - Q[0], q[1] - Q[1]) < 2 or
                 math.hypot(p[0] - Q[0], p[1] - Q[1]) < 2 and math.hypot(q[0] - P[0], q[1] - P[1]) < 2 for p, q in cands)
        if not ok or math.hypot(Q[0] - P[0], Q[1] - P[1]) < 24:
            continue
        key = tuple(sorted([(round(P[0]), round(P[1])), (round(Q[0]), round(Q[1]))]))
        if key in used or any(_overlap(key, u) for u in used):
            continue
        used.append(key)
        mx, my = (P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2
        s += dim(P, Q, v, (mx - gx, my - gy), '#1565c0', 12, 'bold', off=12, avoid=labs)
        shown.add(v)
        n += 1
    return s, n


def convert_html(html):
    tot, misses = 0, []
    parts, pos = [], 0
    ms = list(re.finditer(r'<svg\b.*?</svg>', html, re.S))
    for i, m in enumerate(ms):
        a = ms[i - 1].end() if i else 0
        b = ms[i + 1].start() if i + 1 < len(ms) else len(html)
        ctx = _plain_ctx(html[max(a, m.start() - 4000):m.start()])[-260:] + ' ' + _plain_ctx(html[m.end():min(b, m.end() + 4000)])[:220]
        s, n, miss = _convert_svg(m.group(0), ctx)
        parts += [html[pos:m.start()], s]
        pos = m.end()
        tot += n
        misses += miss
    parts.append(html[pos:])
    return ''.join(parts), tot, misses


if __name__ == '__main__':
    import sys
    h = open(sys.argv[1], encoding='utf-8').read()
    h2, n, miss = convert_html(h)
    open(sys.argv[2], 'w', encoding='utf-8').write(h2)
    print('寸法線', n, '未', miss)
