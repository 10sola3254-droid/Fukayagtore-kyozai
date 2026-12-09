#!/usr/bin/env python3
"""図の辺の横に置いた長さ（6cm、x、8−x など）を、辺と平行な点線（寸法線）に置きかえる（先生の指示：2026-12-10）。

元データ（生成ツール）がない教材PDF用。PDFの線（ベクター）と文字を読み、
  ・図の線（直線）のまん中の近くに、長さだけの文字が1つ置いてある → その文字を消し、
  ・辺の外側に辺と平行な点線（両はしに短い線）を引いて、まん中に同じ文字を書く。

  python3 tools/pdf_sunpo.py in.pdf out.pdf [--pages 1,2] [--dry]

角度（°）、点の名前（大文字）、文章の中の数字、表の中の数字は変えない。結果は必ずページ画像で確認する。
"""
import math, re, sys
import pymupdf as fitz

FONT = "/root/.fonts/BIZUDPGothic-Bold.ttf"
LEN = re.compile(r"^(?:(?:縦|横|たて|よこ|高さ|底辺)\s*)?(?![−\-])(?!.*[°A-Z●▲×■△□∠])\(?[0-9a-z√.＋−+\- ]*[0-9a-z][0-9√.′]*\)?\s*(cm|m)?$")
BLUE = (0.08, 0.40, 0.75)
NOLET = False      # --noletters：x・y などの文字1つは変えない（角度の x がある教材）


def segs_of(page):
    out = []
    for d in page.get_drawings():
        col = d.get("color")
        if col is None:            # 線のないもの（ぬりつぶしだけ）
            continue
        if all(c > 0.85 for c in col):
            continue
        w = d.get("width") or 1
        if w > 3.2:
            continue
        for it in d["items"]:
            if it[0] == "l":
                p, q = it[1], it[2]
                L = math.hypot(q.x - p.x, q.y - p.y)
                ax = abs(q.x - p.x) < 0.5 or abs(q.y - p.y) < 0.5
                if L >= 12:
                    out.append(((p.x, p.y), (q.x, q.y), (tuple(col), w, d.get("dashes") if d.get("dashes") not in (None, "[] 0", "[] 0.0") else None), ax and L > 150))
    return out


def split(segs):
    """交点・ほかの線の端で切った部分も候補にする"""
    res = []
    ends = [p for s in segs for p in s[:2]]
    for p, q, dash, longax in segs:
        if longax: continue      # 長い縦横の線は枠・表（切る目印にだけ使う）
        L = math.hypot(q[0] - p[0], q[1] - p[1]); ux, uy = (q[0] - p[0]) / L, (q[1] - p[1]) / L
        cs = set()
        for r in ends:
            if abs((r[0] - p[0]) * -uy + (r[1] - p[1]) * ux) < 1.2:
                cs.add(((r[0] - p[0]) * ux + (r[1] - p[1]) * uy) / L)
        for p2, q2, *_ in segs:
            if math.hypot(q2[0] - p2[0], q2[1] - p2[1]) < 18: continue   # 等しい印などでは切らない
            dx2, dy2 = q2[0] - p2[0], q2[1] - p2[1]; den = (q[0] - p[0]) * dy2 - (q[1] - p[1]) * dx2
            if abs(den) < 1e-6: continue
            tt = ((p2[0] - p[0]) * dy2 - (p2[1] - p[1]) * dx2) / den
            vv = ((p2[0] - p[0]) * (q[1] - p[1]) - (p2[1] - p[1]) * (q[0] - p[0])) / den
            if -0.01 <= vv <= 1.01: cs.add(tt)
        cut = sorted({0.0, 1.0} | {c for c in cs if 0.04 < c < 0.96})
        res.append((p, q, dash, "split" if len(cut) > 2 else True))
        def dangling(e):
            return not any(math.hypot(e[0] - o[0], e[1] - o[1]) < 1.5 for s2 in segs if s2[:2] != (p, q) for o in s2[:2]) and \
                   not any(abs((e[0] - s2[0][0]) * (s2[1][1] - s2[0][1]) - (e[1] - s2[0][1]) * (s2[1][0] - s2[0][0])) / (math.hypot(s2[1][0] - s2[0][0], s2[1][1] - s2[0][1]) or 1) < 1.2
                           and min(s2[0][0], s2[1][0]) - 1 <= e[0] <= max(s2[0][0], s2[1][0]) + 1 and min(s2[0][1], s2[1][1]) - 1 <= e[1] <= max(s2[0][1], s2[1][1]) + 1
                           for s2 in segs if s2[:2] != (p, q))
        dp, dq = dangling(p), dangling(q)
        if len(cut) > 2:
            for a, b in zip(cut, cut[1:]):
                if (a == 0.0 and dp) or (b == 1.0 and dq): continue     # はしが宙にうく部分（直線ℓ・mのはみ出し）
                if L * (b - a) >= 10:
                    res.append(((p[0] + ux * L * a, p[1] + uy * L * a), (p[0] + ux * L * b, p[1] + uy * L * b), dash, False))
    return res


def labels(page):
    out = []
    d = page.get_text("dict")
    for b in d["blocks"]:
        for ln in b.get("lines", []):
            t = "".join(s["text"] for s in ln["spans"]).strip()
            t = "".join(chr(ord(c) - 0x1D44E + 97) if 0x1D44E <= ord(c) <= 0x1D467 else c for c in t)
            if not t or len(t) > 9 or not LEN.match(t):
                continue
            sp = ln["spans"][0]
            if any(s["size"] > 15 for s in ln["spans"]):
                continue
            r = fitz.Rect(ln["bbox"])
            if r.width > r.height * 1.6 * max(1, len(t)) + 4:
                continue
            c = sp["color"]; col = ((c >> 16 & 255) / 255, (c >> 8 & 255) / 255, (c & 255) / 255)
            if min(col) > 0.8 or sp.get("alpha", 255) < 128:      # 白い字・見えない字
                continue
            if ln.get("dir") and abs(ln["dir"][1]) > 0.1:
                continue
            out.append((t, r, sp["size"], col))
    return out


def is_frac(seg, words):
    """分数の線（上と下に字がある短い横線）か"""
    (p, q) = seg[:2]
    if abs(p[1] - q[1]) > 0.8 or abs(q[0] - p[0]) > 55: return False
    x0, x1 = min(p[0], q[0]), max(p[0], q[0]); y = p[1]
    up = dn = False
    for w in words:
        if w[2] < x0 - 1 or w[0] > x1 + 1: continue
        h = w[3] - w[1]; cy = (w[1] + w[3]) / 2
        if y - h * 1.4 <= cy < y: up = True
        if y < cy <= y + h * 1.4: dn = True
    return up and dn


def process(page, dry=False):
    words = page.get_text("words")
    allsegs = []
    for d_ in page.get_drawings():
        for it in d_["items"]:
            if it[0] == "l": allsegs.append(((it[1].x, it[1].y), (it[2].x, it[2].y)))
    all_ = segs_of(page)
    fracs = [s for s in all_ if is_frac(s, words)]
    raw = [s for s in all_ if not is_frac(s, words)]
    if not raw:
        return []
    cand = split(raw)
    done = []
    H = page.rect.height
    try:
        tabs = [fitz.Rect(t.bbox) + (-14, -4, 14, 4) for t in page.find_tables().tables]
    except Exception:
        tabs = []
    # 座標のグラフ（x 軸・y 軸）の中の数は変えない
    axes = []
    xs = [w for w in words if re.match(r"^[x𝑥](\(|（|$)", w[4])]; ys = [w for w in words if re.match(r"^[y𝑦](\(|（|$)", w[4]) or w[4] in ("(人)", "（人）", "(冊)", "（冊）")]
    for a_, b_, *_ in allsegs:
        L_ = math.hypot(b_[0] - a_[0], b_[1] - a_[1])
        if L_ < 40: continue
        if abs(a_[1] - b_[1]) < 0.6:
            xe = max(a_[0], b_[0])
            if any(abs(w[0] - xe) < 14 and abs((w[1] + w[3]) / 2 - a_[1]) < 14 for w in xs): axes.append(("h", min(a_[0], b_[0]), max(a_[0], b_[0]), a_[1]))
        elif abs(a_[0] - b_[0]) < 0.6:
            ye = min(a_[1], b_[1])
            if any(abs((w[0] + w[2]) / 2 - a_[0]) < 22 and abs(w[3] - ye) < 18 for w in ys): axes.append(("v", min(a_[1], b_[1]), max(a_[1], b_[1]), a_[0]))
    graphs = []
    for h in [a for a in axes if a[0] == "h"]:
        for v in [a for a in axes if a[0] == "v"]:
            if h[1] - 2 <= v[3] <= h[2] + 2 and v[1] - 2 <= h[3] <= v[2] + 2:
                graphs.append(fitz.Rect(h[1] - 12, v[1] - 12, h[2] + 12, v[2] + 12))
    dr = page.get_drawings()
    arcs = [d["rect"] for d in dr if any(it[0] == "c" for it in d["items"]) and d["rect"].width < 45 and d["rect"].height < 45]
    fills = [d for d in dr if d.get("fill") is not None and d["rect"].width < 400 and min(d["fill"]) < 0.97]
    glyphs = [d["rect"] for d in dr if d.get("fill") is not None and d.get("color") is None and d["rect"].width < 12 and d["rect"].height < 16]
    rings = [d["rect"] for d in page.get_drawings() if any(it[0] == "c" for it in d["items"]) and d["rect"].width < 30 and d["rect"].height < 30]
    for t, r, size, col in labels(page):
        if r.y1 > H * 0.94 or r.y0 < H * 0.05: continue      # ページ番号・見出し
        if NOLET and re.fullmatch(r"[a-z]′?", t): continue
        if t in ("m", "n", "l", "o", "p", "q") or re.fullmatch(r"\(\d+\)", t): continue      # 直線の名前・(1)
        cxy = fitz.Point((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2)
        if any(cxy in g for g in rings): continue             # ○でかこんだ番号
        if any(cxy in g for g in tabs): continue              # 表の中
        if any(cxy in g for g in graphs): continue            # 座標のグラフの中
        if t in ("cm", "m"): continue
        if any(r.x1 > min(f_[0][0], f_[1][0]) and r.x0 < max(f_[0][0], f_[1][0]) and abs(cxy.y - f_[0][1]) < r.height * 1.3 for f_ in fracs): continue   # 分数の上・下
        if any(g.intersects(r + (-size * 0.7, -1, 1, 1)) for g in glyphs): continue   # √ などが図形（線）でかかれている字
        if re.fullmatch(r"[a-z]′?", t):
            near = r + (-size * 1.6, -size * 1.6, size * 1.6, size * 1.6)
            if any(a.intersects(near) for a in arcs): continue   # 角の x（角の印の近く）
            ends = [e for s_ in raw for e in s_[:2]]
            if any(sum(1 for e2 in ends if math.hypot(e2[0] - e[0], e2[1] - e[1]) < 1.5) >= 2 and math.hypot(e[0] - cxy.x, e[1] - cxy.y) < size * 2.2 for e in ends):
                continue                                          # 角の頂点の近くの x
        col_ticks = [w for w in words if abs(w[2] - r.x1) < 2.5 and w[1] != r.y0 and re.fullmatch(r"[0-9.]+", w[4]) and abs(w[1] - r.y0) < 120]
        if len(col_ticks) >= 2 and re.fullmatch(r"[0-9.]+", t): continue     # 軸の目もり（たてにならぶ数）
        infill = [d for d in fills if cxy in d["rect"]]
        g = size * 1.1
        zone = fitz.Rect(r.x0 - g, r.y0 - g * 0.8, r.x1 + g, r.y1 + g * 0.8)
        nb = [w for w in words if fitz.Rect(w[:4]).intersects(zone) and not fitz.Rect(w[:4]).intersects(r)]
        if any(not ((len(w[4]) <= 2 and w[4][0] in "ABCDEFGHIJKLMNOPQRSTUVWXYZℓmnOl") or re.fullmatch(r"[\(（]\d+[\)）]|[（(][アイウエ][)）]", w[4])) for w in nb): continue   # 式・文の中の数（点・直線の名前はよい）
        row = [w for w in words if abs(w[3] - r.y1) < 1.5 and 0 < min(abs(w[0] - r.x1), abs(r.x0 - w[2])) < 40 and not fitz.Rect(w[:4]).intersects(r)
               and not (len(w[4]) == 1 and w[4] in "ABCDEFGHIJKLMNOPQRSTUVWXYZ")]
        if row: continue                                      # 式の行
        miss = True
        x, y = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
        best = None
        for p, q, dash, full in cand:
            pen = 0.45 if full == "split" else 0
            L = math.hypot(q[0] - p[0], q[1] - p[1]); ux, uy = (q[0] - p[0]) / L, (q[1] - p[1]) / L
            u = ((x - p[0]) * ux + (y - p[1]) * uy) / L
            if not 0.15 <= u <= 0.85: continue
            dd = (x - p[0]) * (-uy) + (y - p[1]) * ux
            lim = max(r.width, r.height) * 0.5 + size * 0.9
            if abs(dd) > lim: continue
            if abs(dd) < r.height * 0.4: continue      # 字を通る線（約分の斜線など）
            sc = abs(dd) / size + 1.6 * abs(u - 0.5) + pen
            if best is None or sc < best[0]: best = (sc, dd, p, q, ux, uy, L, dash)
        if best and best[6] < max(r.width * 1.2, size * 1.8):
            best = None                                 # いちばん近い辺が短すぎる → 変えない
        if not best:
            if dry: print("  未:", t, [round(v) for v in r])
            continue
        sc, dd, p, q, ux, uy, L, sty = best
        if infill and abs(dd) > size * 0.95 and re.fullmatch(r"[0-9]+", t):
            continue                                    # ぬった形のまん中の数（面積など）
        def capped(e):
            for a_, b_, *_ in allsegs:
                l_ = math.hypot(b_[0] - a_[0], b_[1] - a_[1])
                if l_ > 16: continue
                m_ = ((a_[0] + b_[0]) / 2, (a_[1] + b_[1]) / 2)
                if math.hypot(m_[0] - e[0], m_[1] - e[1]) < 2.5 and abs((b_[0] - a_[0]) * ux + (b_[1] - a_[1]) * uy) < l_ * 0.3:
                    return True
            return False
        if capped(p) or capped(q):
            continue                                    # もともと寸法線になっている
        nx, ny = -uy, ux
        # 図の外側へ：近くの線の端がすべて片側にあれば反対側
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        near = [e for s in raw for e in s[:2] if math.hypot(e[0] - mx, e[1] - my) < L * 1.2 + 30]
        side = [(e[0] - p[0]) * nx + (e[1] - p[1]) * ny for e in near]
        if side and all(v <= 1.2 for v in side): sg = 1
        elif side and all(v >= -1.2 for v in side): sg = -1
        else: sg = 1 if dd >= 0 else -1
        nx, ny = nx * sg, ny * sg
        off = min(max(abs(dd), size * 0.8), size * 1.15) if (dd >= 0) == (sg > 0) else size * 0.9
        done.append((t, r, size, col, p, q, (nx, ny), off, sty if abs(dd) < r.height * 2.2 else None))
    if dry or not done:
        return done
    for t, r, *_ in done:
        rr = fitz.Rect(r.x0 + 0.4, r.y0 + 0.6, r.x1 - 0.4, r.y1 - 0.6)
        page.add_redact_annot(rr, fill=False)
    page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE)
    for t, r, size, col, p, q, (nx, ny), off, sty in done:
        if sty:   # 字の白い下じきで線が切れていたら、線を引き直す
            page.draw_line(fitz.Point(*p), fitz.Point(*q), color=sty[0], width=sty[1], dashes=sty[2])
        if max(col) < 0.25: col = BLUE
        fs = size * 0.95
        tw0 = fitz.Font(fontfile=FONT).text_length(t, fontsize=fs)
        if not (abs(nx) > 0.8 and tw0 > fs * 1.3):
            off = max(off, (tw0 / 2 + 1) * abs(nx) + fs * 0.62 * abs(ny) + 1.5)
        p1 = fitz.Point(p[0] + nx * off, p[1] + ny * off); p2 = fitz.Point(q[0] + nx * off, q[1] + ny * off)
        lw = max(0.55, size * 0.07)
        page.draw_line(p1, p2, color=col, width=lw, dashes=f"[{size*0.3:.2f} {size*0.24:.2f}] 0")
        cap = size * 0.32
        for c in (p1, p2):
            page.draw_line(fitz.Point(c.x - nx * cap, c.y - ny * cap), fitz.Point(c.x + nx * cap, c.y + ny * cap), color=col, width=lw * 1.1)
        fs = size * 0.95
        font = fitz.Font(fontfile=FONT)
        tw = font.text_length(t, fontsize=fs)
        cx, cy = (p1.x + p2.x) / 2, (p1.y + p2.y) / 2
        if abs(nx) > 0.8 and tw > fs * 1.3:
            cx += nx / abs(nx) * (tw / 2 - fs * 0.45)
        box = fitz.Rect(cx - tw / 2 - 1, cy - fs * 0.62, cx + tw / 2 + 1, cy + fs * 0.62)
        page.draw_rect(box, color=None, fill=(1, 1, 1), fill_opacity=0.95)
        page.insert_text(fitz.Point(cx - tw / 2, cy + fs * 0.36), t, fontsize=fs, fontname="bizb", fontfile=FONT, color=col)
    return done


def main():
    a = sys.argv[1:]
    dry = "--dry" in a
    global NOLET
    NOLET = "--noletters" in a
    pages = None
    if "--pages" in a:
        pages = [int(v) - 1 for v in a[a.index("--pages") + 1].split(",")]
    src, dst = a[0], a[1]
    doc = fitz.open(src)
    tot = 0
    for i, pg in enumerate(doc):
        if pages is not None and i not in pages: continue
        d = process(pg, dry)
        if d:
            tot += len(d)
            print(f"p{i+1}: " + " ".join(f"{x[0]}@{round(x[1].x0)},{round(x[1].y0)}" for x in d))
    print("寸法線", tot)
    if not dry:
        doc.subset_fonts()
        doc.save(dst, garbage=3, deflate=True)


if __name__ == "__main__":
    main()
