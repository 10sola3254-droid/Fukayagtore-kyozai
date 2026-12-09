#!/usr/bin/env python3
"""数学Gトレ教材の図・グラフを大きくして組み直す（先生の指示：2026-12-09）

2in1 で印刷しても、グラフの目もり・図の文字が読め、生徒が書きこめる大きさにする。
元のPDFのページを横に切り分け、図のある帯だけを高くして図を拡大し、あふれたぶんは次のページへ送る。
文字・解説の中身は変えない（ベクターのまま写す）。ページ番号は付けなおす。

  python3 tools/enlarge_figs/relayout.py 元.pdf 出力.pdf
"""
import re, sys, os
import pymupdf as fitz

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import detect

FONT_B = os.environ.get("BIZ_BOLD", "/home/claude/fonts/BIZUDPGothic-Bold.ttf")
FONT_R = os.environ.get("BIZ_REG", "/home/claude/fonts/BIZUDPGothic-Regular.ttf")

TARGET_W = 190      # 拡大した図の幅の上限（pt）。A4で約8.8cm、2in1で約6.2cm
TARGET_H = 200      # 高さの上限
MAX_SCALE = 3.0
MIN_SCALE = 1.3     # これより大きくできない図はそのまま
PAD = 8             # 枠の内側の余白


NUMPAT = re.compile(r"(p\.\s*)?\d+(\s*/\s*\d+)?|[－\-–—]\s*\d+\s*[－\-–—]")


def number_text(old, i, total):
    t = re.sub(r"\d+\s*/\s*\d+", f"{i} / {total}", old, count=1) if "/" in old else re.sub(r"\d+", str(i), old, count=1)
    return t


def overlaps_y(r, y0, y1):
    return r.y1 > y0 + 0.3 and r.y0 < y1 - 0.3


def page_parts(page):
    """ページの要素：図・枠・線・文字行"""
    figs, conts, strokes, tl = detect.figures(page)
    W, H = page.rect.width, page.rect.height
    # 上の帯（タイトル）と下の帯（ページ番号）
    head_bottom = 0
    for d in conts:
        r = d["rect"]
        if r.y0 < 45 and r.height < 60 and r.width > W * 0.6 and d.get("fill"):
            head_bottom = max(head_bottom, r.y1)
    foot_top = H
    for d in conts + strokes:
        r = d["rect"]
        if r.y0 > H - 60 and r.width > W * 0.6 and r.height < 2:
            foot_top = min(foot_top, r.y0)
    # ページ番号（「p. 2 / 9」「p. 2」「2 / 9」「－ 2 －」）と、下の帯の文字
    footnum = None
    for bl in page.get_text("dict")["blocks"]:
        for l in bl.get("lines", []):
            sp = [x for x in l["spans"] if x["text"].strip()]
            if not sp or l["bbox"][1] < H - 50:
                continue
            t = "".join(x["text"] for x in sp).strip()
            if NUMPAT.fullmatch(t):
                footnum = dict(rect=fitz.Rect(l["bbox"]), text=t, size=sp[0]["size"], color=sp[0]["color"],
                               bold="Bold" in sp[0]["font"])
            if l["bbox"][1] > H - 36 or footnum and footnum["rect"] == fitz.Rect(l["bbox"]):
                foot_top = min(foot_top, l["bbox"][1] - 4)
    return dict(footnum=footnum, figs=figs, conts=conts, strokes=strokes, tl=tl, W=W, H=H,
                head_bottom=head_bottom, foot_top=foot_top)


def in_any(r, figs):
    for f in figs:
        if (f + (-1, -1, 1, 1)).contains(r):
            return True
    return False


def container_of(fig, conts):
    """図の中心をふくむいちばん小さい枠"""
    best = None
    c = fitz.Point((fig.x0 + fig.x1) / 2, (fig.y0 + fig.y1) / 2)
    for d in conts:
        r = d["rect"]
        if r.contains(c) and r.height < 700 and r.width > fig.width * 0.8:
            if best is None or r.get_area() < best.get_area():
                best = fitz.Rect(r)
    return best


def plan_page(page):
    P = page_parts(page)
    W = P["W"]
    # 図に重なる文字・線（はみ出したラベル・寸法線）は図に入れる（小さく残ると図が二重になる）
    grown = []
    for f in P["figs"]:
        g = fitz.Rect(f)
        cand = [fitz.Rect(r) for r, t, z in P["tl"] if max(r.width, r.height) < 90] + \
               [fitz.Rect(d["rect"]) for d in P["strokes"] if max(d["rect"].width, d["rect"].height) < 160]
        used = set()
        changed = True
        while changed:
            changed = False
            for k, r in enumerate(cand):
                if k in used:
                    continue
                rr = r + (-0.5, -0.5, 0.5, 0.5)
                if rr.x1 > g.x0 and rr.x0 < g.x1 and rr.y1 > g.y0 and rr.y0 < g.y1:
                    used.add(k)
                    n = fitz.Rect(min(g.x0, r.x0), min(g.y0, r.y0), max(g.x1, r.x1), max(g.y1, r.y1))
                    if n != g:
                        g = n
                        changed = True
        grown.append(g)
    # 大きくなって重なった図はまとめる
    merged = []
    for g in sorted(grown, key=lambda r: (r.y0, r.x0)):
        for m in merged:
            if m.intersects(g):
                m |= g
                break
        else:
            merged.append(fitz.Rect(g))
    figs = []
    for f in merged:
        if f.y0 < P["head_bottom"] or f.y1 > P["foot_top"] or f.width > P["W"] * 0.9:
            continue
        c = container_of(f, P["conts"]) or fitz.Rect(32, 0, W - 32, P["H"])
        innerW = c.width - 2 * PAD
        s = min(min(innerW, TARGET_W) / f.width, TARGET_H / f.height, MAX_SCALE)
        if s < MIN_SCALE:
            continue
        figs.append(dict(r=f, c=c, s=s, table=any(t.intersects(f) for t in detect.TABLES)))
    # 図以外の要素
    items = []   # (rect, kind)  kind: text / stroke / cont
    allfigs = [f["r"] for f in figs]
    for r, t, size in P["tl"]:
        if not in_any(r, allfigs):
            items.append((fitz.Rect(r), "text", None))
    for d in P["strokes"]:
        r = fitz.Rect(d["rect"])
        if not in_any(r, allfigs):
            items.append((r, "stroke", d))
    for d in P["conts"]:
        items.append((fitz.Rect(d["rect"]), "cont", d))

    # 帯（図のある高さ）をつくる
    bands = []
    for f in sorted(figs, key=lambda f: f["r"].y0):
        y0, y1 = f["r"].y0 - 2, f["r"].y1 + 2
        if bands and y0 <= bands[-1]["y1"]:
            bands[-1]["y1"] = max(bands[-1]["y1"], y1)
            bands[-1]["figs"].append(f)
        else:
            bands.append(dict(y0=y0, y1=y1, figs=[f]))
    # 帯の上下をまたぐ「部品」（文字・小さい図形・帯の中で始まって終わらない枠）があれば帯を広げる
    changed = True
    while changed:
        changed = False
        for b in bands:
            for r, k, d in items:
                if not overlaps_y(r, b["y0"], b["y1"]):
                    continue
                spans = r.y0 < b["y0"] - 0.3 and r.y1 > b["y1"] + 0.3
                if spans and k in ("cont", "stroke"):
                    continue   # 帯を上下につらぬく枠・線 → 帯の中では縦の辺だけ描く
                if r.y0 < b["y0"] - 0.3:
                    b["y0"] = r.y0 - 0.5; changed = True
                if r.y1 > b["y1"] + 0.3:
                    b["y1"] = r.y1 + 0.5; changed = True
        # 重なった帯はまとめる
        bands.sort(key=lambda b: b["y0"])
        out = []
        for b in bands:
            if out and b["y0"] <= out[-1]["y1"]:
                out[-1]["y1"] = max(out[-1]["y1"], b["y1"]); out[-1]["figs"] += b["figs"]; changed = True
            else:
                out.append(b)
        bands = out
    bands = [b for b in bands if b["y1"] - b["y0"] < 420 and b["y0"] >= P["head_bottom"] and b["y1"] <= P["foot_top"]]

    # 帯の中の配置
    for b in bands:
        y0 = b["y0"]
        inside, span = [], []
        for r, k, d in items:
            if not overlaps_y(r, b["y0"], b["y1"]):
                continue
            if r.y0 < b["y0"] - 0.3 and r.y1 > b["y1"] + 0.3:
                span.append((r, k, d))
            else:
                inside.append([r, k, d, r.y0 - y0])   # 帯の上からの位置
        place = []
        for f in b["figs"]:
            fr, c = f["r"], f["c"]
            # 図の横の空き：同じ高さにある、図以外の部品・ほかの図をよける
            lo, hi = c.x0 + PAD, c.x1 - PAD
            others = [it[0] for it in inside] + [g["r"] for g in b["figs"] if g is not f]
            for r in others:
                if r.y1 <= fr.y0 + 1 or r.y0 >= fr.y1 - 1:
                    continue
                if r.x1 <= fr.x0 + 2:
                    lo = max(lo, r.x1 + 6)
                elif r.x0 >= fr.x1 - 2:
                    hi = min(hi, r.x0 - 6)
            # ほかの図とは、あいだで分ける
            for g in b["figs"]:
                if g is f or g["r"].y1 <= fr.y0 or g["r"].y0 >= fr.y1:
                    continue
                if g["r"].x0 >= fr.x1 - 2:
                    hi = min(hi, (fr.x1 + g["r"].x0) / 2 + (hi - fr.x1) * 0 - 3)
                elif g["r"].x1 <= fr.x0 + 2:
                    lo = max(lo, (g["r"].x1 + fr.x0) / 2 + 3)
            lo, hi = min(lo, fr.x0), max(hi, fr.x1)
            mx = 2.0 if f.get("table") else MAX_SCALE   # 小さい表は2倍まで
            s = min(min(hi - lo, TARGET_W) / fr.width, TARGET_H / fr.height, mx)
            top = fr.y0 - y0
            # 横に文字があって広げられないときは、図を文字の下に出して大きくする（広い枠のとき）
            s_full = min(min(c.width - 2 * PAD, TARGET_W) / fr.width, TARGET_H / fr.height, mx)
            alone = len([g for g in b["figs"] if g["c"] == c and not (g["r"].y1 <= fr.y0 or g["r"].y0 >= fr.y1)]) == 1
            if s < 1.8 and s_full >= max(1.8, s * 1.3) and alone and c.width >= 200:
                side = [it for it in inside if c.x0 - 1 <= it[0].x0 and it[0].x1 <= c.x1 + 1
                        and it[0].y1 > fr.y0 + 1 and it[0].y0 < fr.y1 - 1]
                if side:
                    # 横の文字の列（下に続く行もふくむ）
                    xs0, xs1 = min(it[0].x0 for it in side), max(it[0].x1 for it in side)
                    grow = True
                    while grow:
                        grow = False
                        bot = max(it[0].y1 for it in side)
                        for it in inside:
                            r = it[0]
                            if it in side or not (c.x0 - 1 <= r.x0 and r.x1 <= c.x1 + 1):
                                continue
                            right = r.x0 > fr.x0 + fr.width * 0.6 and r.x0 >= min(xs0, fr.x1) - 25
                            left = r.x1 < fr.x1 - fr.width * 0.6 and r.x1 <= max(xs1, fr.x0) + 25
                            if r.y0 >= fr.y0 - 2 and r.y0 <= bot + 14 and (right or left):
                                side.append(it); grow = True
                    s = s_full
                    lo, hi = c.x0 + PAD, c.x1 - PAD
                    # 図を上に大きく出し、横にあった文字の列はその下へ（並びはそのまま）
                    h_new = fr.height * s
                    o_min = min(it[3] for it in side)
                    for it in side:
                        it[3] = top + h_new + 6 + (it[3] - o_min)
                        it.append("side")
                    f["stack_from"] = max(it[0].y1 for it in side)
            if s < MIN_SCALE:
                s = 1.0
            f["s"] = s
            w, h = fr.width * s, fr.height * s
            cx = (fr.x0 + fr.x1) / 2 if "stack_from" not in f else (lo + hi) / 2
            x0 = max(lo, min(cx - w / 2, hi - w))
            place.append(dict(f=f, x0=x0, top=top, w=w, h=h))
        # 図と同じ枠（列）で図より下にあるものは、拡大した図の下へずらす
        for it in inside:
            r = it[0]
            if len(it) > 4:
                continue   # 図の横の文字の列（そのまま）
            for pl in place:
                fr, c = pl["f"]["r"], pl["f"]["c"]
                if "stack_from" in pl["f"]:
                    # 文字の下に出した図：枠の中で図より下のものは、図の下へ
                    if c.x0 - 1 <= r.x0 and r.x1 <= c.x1 + 1 and r.y0 >= fr.y1 - 1:
                        it[3] = max(it[3], pl["top"] + pl["h"] + 6 + (r.y0 - fr.y0))
                    continue
                wide = c.x0 - 1 <= r.x0 and r.x1 <= c.x1 + 1 and r.width > 0.6 * c.width
                if not wide and (r.x1 <= pl["x0"] or r.x0 >= pl["x0"] + pl["w"]):
                    continue
                if r.y0 >= fr.y1 - 1:
                    it[3] = max(it[3], pl["top"] + pl["h"] + (r.y0 - fr.y1) + 2)
        # ずらした部品と同じ行（同じ高さ・同じ枠）にある小さい部品も、いっしょにずらす（ヒントの帯の左の印など）
        moved = [it for it in inside if abs(it[3] - (it[0].y0 - y0)) > 0.5]
        for it in inside:
            if it in moved or len(it) > 4:
                continue
            r = it[0]
            for m in moved:
                mr = m[0]
                if mr.y0 - 1 <= r.y0 and r.y1 <= mr.y1 + 1 and (abs(r.x1 - mr.x0) < 12 or abs(r.x0 - mr.x1) < 12 or mr.contains(r)):
                    it[3] = m[3] + (r.y0 - mr.y0)
                    break
        hgt = b["y1"] - y0
        for pl in place:
            hgt = max(hgt, pl["top"] + pl["h"] + (b["y1"] - pl["f"]["r"].y1))
        for it in inside:
            hgt = max(hgt, it[3] + it[0].height + 0.5)
        b.update(inside=inside, span=span, place=place, h=hgt)
    return P, bands, items


def safe_cuts(P, items, bands):
    """そこで切っても何も割れない高さ（元のページの座標）"""
    iv = [(r.y0, r.y1) for r, k, d in items if r.height < P["H"] * 0.9]
    iv += [(b["y0"], b["y1"]) for b in bands]
    iv.sort()
    cuts = []
    y = P["head_bottom"] + 2
    cur = y
    for a, z in iv:
        if a > cur + 1.5:
            cuts.append((cur + a) / 2)
        cur = max(cur, z)
    return [c for c in cuts if P["head_bottom"] < c < P["foot_top"]]


def color(c):
    return tuple(c) if c else None


def relayout(src, dst):
    doc = fitz.open(src)
    out = fitz.open()
    plans = []
    for pno, page in enumerate(doc):
        P, bands, items = plan_page(page)
        plans.append((P, bands, items))
    # 1) ページごとに「ユニット」（切れない区切り）を作る
    pages_units = []
    changed_any = False
    for pno, (P, bands, items) in enumerate(plans):
        cuts = safe_cuts(P, items, bands)
        top = P["head_bottom"] + (2 if P["head_bottom"] else 0)
        bottom = P["foot_top"] - 2
        # セグメント：('o', y0, y1) 元のまま ／ ('b', band)
        segs = []
        y = top
        for b in bands:
            if b["y0"] > y:
                segs.append(("o", y, b["y0"]))
            segs.append(("b", b))
            y = b["y1"]
        # 下の余白（中身がない所）は入れない
        last = max([r.y1 for r, k, d in items if r.y1 <= P["foot_top"] and r.height < P["H"] * 0.9] + [y])
        if last + 2 > y:
            segs.append(("o", y, min(bottom, last + 2)))
        if bands:
            changed_any = True
        # 安全な切れ目で区切る
        units, cur, curh = [], [], 0
        def flush():
            nonlocal cur, curh
            if cur:
                full = any(sg[0] == "b" or any(overlaps_y(r, sg[1], sg[2]) for r, k, d in items if r.height < P["H"] * 0.9)
                           for sg in cur)
                units.append((cur, curh, full))
            cur, curh = [], 0
        for sg in segs:
            if sg[0] == "b":
                cur.append(sg); curh += sg[1]["h"]
                continue
            a, z = sg[1], sg[2]
            cs = [c for c in cuts if a < c < z]
            pts = [a] + cs + [z]
            for i in range(len(pts) - 1):
                cur.append(("o", pts[i], pts[i + 1])); curh += pts[i + 1] - pts[i]
                if i < len(pts) - 2:
                    flush()
            if z in cuts:
                flush()
        flush()
        # 余白だけのユニットのあとの空きはつめない（元の見た目どおり）
        pages_units.append(units)

    # 2) 新しいページに流しこむ（元の1ページ → 1ページ以上。ページをまたいで混ぜない）
    newpages = []   # (src pno, [segments with dest y])
    for pno, units in enumerate(pages_units):
        P = plans[pno][0]
        top0 = P["head_bottom"] + (2 if P["head_bottom"] else 0)
        bottom = P["foot_top"] - 4
        cur, y = [], top0
        for segs, h, full in units:
            if not full and (not cur or y + h > bottom):
                continue   # ページの頭・あふれる所の空白は捨てる
            if y + h > bottom and cur:
                newpages.append((pno, cur)); cur, y = [], top0 + 6
            for sg in segs:
                cur.append((sg, y))
                y += sg[1]["h"] if sg[0] == "b" else sg[2] - sg[1]
        if cur:
            newpages.append((pno, cur))
    total = len(newpages)
    # 位置の対応表（○×チェック用 .json の座標を移すため）：[元のページ, 元のy0, 元のy1, 新しいページ, 新しいy, 新しい高さ]
    lay = []
    for i, (pno, segs) in enumerate(newpages):
        for sg, y in segs:
            if sg[0] == "o":
                lay.append([pno + 1, sg[1], sg[2], i + 1, y, sg[2] - sg[1]])
            else:
                lay.append([pno + 1, sg[1]["y0"], sg[1]["y1"], i + 1, y, sg[1]["h"]])
    LAYOUT[:] = lay
    font_b = fitz.Font(fontfile=FONT_B) if os.path.exists(FONT_B) else fitz.Font("cjk")
    font_r = fitz.Font(fontfile=FONT_R) if os.path.exists(FONT_R) else fitz.Font("cjk")
    doc = fix_refs(doc, plans, newpages)

    # 3) 描く
    for i, (pno, segs) in enumerate(newpages):
        P = plans[pno][0]
        src = doc[pno]
        W, H = P["W"], P["H"]
        np_ = out.new_page(width=W, height=H)
        # タイトルの帯
        if P["head_bottom"]:
            np_.show_pdf_page(fitz.Rect(0, 0, W, P["head_bottom"] + 2), doc, pno, clip=fitz.Rect(0, 0, W, P["head_bottom"] + 2))
        for sg, y in segs:
            if sg[0] == "o":
                a, z = sg[1], sg[2]
                if z - a < 0.5:
                    continue
                np_.show_pdf_page(fitz.Rect(0, y - 0.2, W, y + (z - a) + 0.2), doc, pno, clip=fitz.Rect(0, a - 0.2, W, z + 0.2))
            else:
                draw_band(np_, doc, pno, sg[1], y, W)
        # 下の帯（そのまま写す）＋ページ番号を書きかえる
        ft = P["foot_top"]
        fn = P["footnum"]
        if ft < H:
            # 元のページ番号の所だけよけて写す（見えない文字を残さない）
            parts = [(0, W)] if not fn else [(0, fn["rect"].x0 - 1), (fn["rect"].x1 + 1, W)]
            for x0, x1 in parts:
                if x1 - x0 > 1:
                    np_.show_pdf_page(fitz.Rect(x0, ft - 2, x1, H), doc, pno, clip=fitz.Rect(x0, ft - 2, x1, H))
        if fn:
            r = fn["rect"]
            txt = number_text(fn["text"], i + 1, total)
            font = font_b if fn["bold"] else font_r
            tw = font.text_length(txt, fontsize=fn["size"])
            cx = (r.x0 + r.x1) / 2
            if r.x1 > W * 0.8:
                x = r.x1 - tw            # 右よせ
            elif abs(cx - W / 2) < W * 0.12 or r.x0 > W * 0.4:
                x = cx - tw / 2          # まん中
            else:
                x = r.x0
            c = fn["color"]
            tw_ = fitz.TextWriter(np_.rect)
            tw_.append((x, r.y1 - fn["size"] * 0.22), txt, font=font, fontsize=fn["size"])
            tw_.write_text(np_, color=((c >> 16 & 255) / 255, (c >> 8 & 255) / 255, (c & 255) / 255))
    try:
        out.subset_fonts()
    except Exception:
        pass
    out.save(dst, garbage=4, deflate=True)
    return len(doc), total, changed_any


LAYOUT = []
REF = re.compile(r"p\.\s*(\d+)(?:\s*[〜～~\-]\s*(\d+))?")


def fix_refs(doc, plans, newpages):
    """本文の「p.1（4章-8）を読み直す」などのページ番号を、組み直したあとの番号に直す"""
    first, last, texts = {}, {}, []
    for i, (pno, segs) in enumerate(newpages):
        first.setdefault(pno, i + 1)
        last[pno] = i + 1
        P = plans[pno][0]
        rng = [(sg[1], sg[2]) if sg[0] == "o" else (sg[1]["y0"], sg[1]["y1"]) for sg, y in segs]
        texts.append((pno, "".join(t for r, t, z in P["tl"] if any(a - 0.5 <= r.y0 < z for a, z in rng))))
    def target(n, label, end=False):
        pno = n - 1
        if pno not in first:
            return n
        if end:
            return last[pno]
        if label:
            for i in range(first[pno], last[pno] + 1):
                if texts[i - 1][0] == pno and label in texts[i - 1][1]:
                    return i
        return first[pno]
    changes = []
    for pno, page in enumerate(doc):
        H = page.rect.height
        for b in page.get_text("rawdict")["blocks"]:
            for l in b.get("lines", []):
                for sp in l["spans"]:
                    chars = sp["chars"]
                    txt = "".join(c["c"] for c in chars)
                    if sp["bbox"][1] > H - 45:
                        continue
                    for m in REF.finditer(txt):
                        lab = re.match(r"\s*[（(]([^）)]+)[）)]", txt[m.end():])
                        label = lab.group(1) if lab else ""
                        for g, end in ((1, False), (2, True)):
                            if not m.group(g):
                                continue
                            n = int(m.group(g))
                            t = target(n, label, end)
                            if t != n:
                                cs = chars[m.start(g):m.end(g)]
                                changes.append((pno, cs, str(t), sp))
    if not changes:
        return doc
    d2 = fitz.open()
    d2.insert_pdf(doc)
    fonts = {}
    for pno in sorted({c[0] for c in changes}):
        page = d2[pno]
        mine = [c for c in changes if c[0] == pno]
        for _, cs, t, sp in mine:
            r = fitz.Rect(cs[0]["bbox"]) | fitz.Rect(cs[-1]["bbox"])
            page.add_redact_annot(r + (0, 0.5, 0, -0.5), fill=False)
        page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE)
        for _, cs, t, sp in mine:
            fp = FONT_B if "Bold" in sp["font"] else FONT_R
            f = fonts.setdefault(fp, fitz.Font(fontfile=fp))
            size = sp["size"]
            w0 = fitz.Rect(cs[0]["bbox"]).x0
            wd = (fitz.Rect(cs[-1]["bbox"]).x1 - w0)
            if f.text_length(t, fontsize=size) > wd * 1.25:
                size *= wd * 1.25 / f.text_length(t, fontsize=size)
            tw = fitz.TextWriter(page.rect)
            tw.append((w0, cs[0]["origin"][1]), t, font=f, fontsize=size)
            c = sp["color"]
            tw.write_text(page, color=((c >> 16 & 255) / 255, (c >> 8 & 255) / 255, (c & 255) / 255))
    return d2


def draw_band(np_, doc, pno, b, y, W):
    h = b["h"]
    # 帯をつらぬく枠：背景色と左右の縦線をのばす
    for r, k, d in b["span"]:
        fill = d.get("fill") if d else None
        if fill and k == "cont":
            np_.draw_rect(fitz.Rect(r.x0, y - 0.3, r.x1, y + h + 0.3), color=None, fill=color(fill), width=0, fill_opacity=d.get("fill_opacity") or 1)
    for r, k, d in b["span"]:
        col = d.get("color") if d else None
        wd = (d.get("width") or 1) if d else 1
        if col and k == "cont":
            for x in (r.x0 + wd / 2, r.x1 - wd / 2):
                np_.draw_line((x, y - 0.3), (x, y + h + 0.3), color=color(col), width=wd)
        elif col and k == "stroke" and r.width < 1.5:
            x = (r.x0 + r.x1) / 2
            np_.draw_line((x, y - 0.3), (x, y + h + 0.3), color=color(col), width=wd)
    # 帯の中の文字・小さい図形（元の大きさ）
    for it in b["inside"]:
        r, k, d, off = it[:4]
        if k == "cont" and r.height > 2 and False:
            continue
        cl = r + (-0.6, -0.6, 0.6, 0.6)
        if cl.width < 0.8 or cl.height < 0.8:
            cl = r + (-1, -1, 1, 1)
        dy = y + off - (r.y0 - 0.6)
        np_.show_pdf_page(fitz.Rect(cl.x0, cl.y0 - r.y0 + y + off, cl.x1, cl.y1 - r.y0 + y + off), doc, pno, clip=cl)
    # 拡大した図
    for pl in b["place"]:
        fr = pl["f"]["r"] + (-1, -1, 1, 1)
        s = pl["f"]["s"]
        dest = fitz.Rect(pl["x0"] - s, y + pl["top"] - s, pl["x0"] + pl["w"] + s, y + pl["top"] + pl["h"] + s)
        np_.show_pdf_page(dest, doc, pno, clip=fr, keep_proportion=True)


if __name__ == "__main__":
    n0, n1, ch = relayout(sys.argv[1], sys.argv[2])
    import json
    with open(re.sub(r"\.pdf$", ".layout.json", sys.argv[2]), "w") as f:
        json.dump(LAYOUT, f)
    print(f"{os.path.basename(sys.argv[1])}: {n0} → {n1} ページ" + ("" if ch else "（図の拡大なし）"))
