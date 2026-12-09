import re
"""数学Gトレ教材PDFの「図・グラフ」を見つける（ベクターの線・曲線のかたまり＋中の小さい文字）"""
import pymupdf as fitz

def rectlike(d):
    """四角・角丸の四角（枠や背景）。円や図の線は False。"""
    kinds = [it[0] for it in d["items"]]
    if all(k in ("re", "qu") for k in kinds):
        return True
    r = d["rect"]
    long = 0
    for it in d["items"]:
        if it[0] != "l":
            continue
        a, b = it[1], it[2]
        if abs(a.y - b.y) < 0.5 and abs(a.x - b.x) >= 0.5 * r.width:
            long += 1
        elif abs(a.x - b.x) < 0.5 and abs(a.y - b.y) >= 0.5 * r.height:
            long += 1
    diag = sum(1 for it in d["items"] if it[0] == "l" and abs(it[1].x - it[2].x) > 0.5 and abs(it[1].y - it[2].y) > 0.5
               and abs(it[1] - it[2]) > 5)
    if diag or len(kinds) > 40:
        return False
    if long >= 3:
        return True
    if long == 2:
        # 角の丸い長い帯（丸数字をかこむ枠など）：曲線が左右のはしにだけある
        rad = min(r.width, r.height) / 2 + 1
        cps = [q for it in d["items"] if it[0] == "c" for q in it[1:]]
        return bool(cps) and all(q.x <= r.x0 + rad or q.x >= r.x1 - rad or q.y <= r.y0 + rad or q.y >= r.y1 - rad for q in cps)
    return False


def classify(page):
    conts, strokes = [], []
    for d in page.get_drawings():
        r = d["rect"]
        if r.is_empty and r.width == 0 and r.height == 0:
            continue
        if len(d["items"]) >= 20 and r.width > 30 and r.height > 30:
            pts = [q for it in d["items"] for q in it[1:] if isinstance(q, fitz.Point)]
            near = sum(1 for q in pts if min(q.x - r.x0, r.x1 - q.x, q.y - r.y0, r.y1 - q.y) < 3)
            if pts and near / len(pts) > 0.9:
                conts.append(d)   # 点線の四角い枠（1つの形で描かれたもの）
                continue
        if rectlike(d) and (r.width >= 60 or r.height >= 40):
            conts.append(d)
        elif max(r.width, r.height) > 320:
            conts.append(d)   # 表の長い線など
        else:
            strokes.append(d)
    return conts, strokes


def text_lines(page):
    out = []
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            sp = [s for s in l["spans"] if s["text"].strip()]
            if sp:
                out.append((fitz.Rect(l["bbox"]), "".join(s["text"] for s in sp), max(s["size"] for s in sp)))
    return out


def text_cover(r, trs):
    """r（線のまわり）のうち文字にかかっている割合"""
    a = r.get_area()
    if a <= 0:
        return 0
    s = 0
    for t in trs:
        if t.intersects(r):
            s += (t & r).get_area()
    return min(1, s / a)


TABLES = []   # 直前の figures() で見つけた「小さい表」


def figures(page):
    TABLES.clear()
    conts, strokes = classify(page)
    # 文字の飾り（分数の線・約分の斜線・根号・下線）を除く：線のまわりが文字でうまっているもの
    trs = []
    for b in page.get_text("rawdict")["blocks"]:
        for l in b.get("lines", []):
            for sp in l["spans"]:
                for ch in sp["chars"]:
                    if ch["c"].strip():
                        trs.append(fitz.Rect(ch["bbox"]))
    keep = []
    for d in strokes:
        r = fitz.Rect(d["rect"])
        rr = r + (-1, -4, 1, 4) if r.height < 3 else r + (-1, -1, 1, 1)
        if text_cover(rr, trs) > 0.3:
            continue
        keep.append(d)
    strokes = keep
    rects = [fitz.Rect(d["rect"]) + (-2, -2, 2, 2) for d in strokes]   # 太さ0の線も扱えるように少し広げる
    par = list(range(len(rects)))
    def find(i):
        while par[i] != i:
            par[i] = par[par[i]]
            i = par[i]
        return i
    order = sorted(range(len(rects)), key=lambda i: rects[i].x0)
    for k, i in enumerate(order):
        for j in order[k + 1:]:
            if rects[j].x0 > rects[i].x1 + 2:
                break
            if rects[i].intersects(rects[j]):
                par[find(i)] = find(j)
    cl = {}
    for i in range(len(rects)):
        cl.setdefault(find(i), []).append(i)
    groups = []
    for idx in cl.values():
        r = fitz.Rect(rects[idx[0]])
        for i in idx[1:]:
            r |= rects[i]
        groups.append([idx, r + (2, 2, -2, -2)])
    figs = []
    for idx, r in groups:
        n = len(idx)
        curves = sum(1 for i in idx for it in strokes[i]["items"] if it[0] == "c")
        segs = sum(len(strokes[i]["items"]) for i in idx)
        if r.width < 22 or r.height < 22 or r.width > 330 or r.height > 330:
            continue
        if segs < 6 and curves < 4:
            continue
        if max(r.width, r.height) > 5 * min(r.width, r.height):
            continue   # 細長い（点線の枠・帯）
        # 点線の四角い枠：線がすべて外わくの上にある
        edge = tot = 0
        for i in idx:
            for it in strokes[i]["items"]:
                pts = [q for q in it[1:] if isinstance(q, fitz.Point)]
                if len(pts) < 2:
                    continue
                tot += 1
                a0, a1 = pts[0], pts[-1]
                if (abs(a0.x - r.x0) < 1.5 and abs(a1.x - r.x0) < 1.5) or (abs(a0.x - r.x1) < 1.5 and abs(a1.x - r.x1) < 1.5) \
                        or (abs(a0.y - r.y0) < 1.5 and abs(a1.y - r.y0) < 1.5) or (abs(a0.y - r.y1) < 1.5 and abs(a1.y - r.y1) < 1.5):
                    edge += 1
        if tot and edge / tot > 0.9 and curves < 8:
            continue
        # 形の特ちょう：ななめの線・曲線（円・弧）・長い直線
        diag = maxlen = 0
        bigcurve = False
        for i in idx:
            d = strokes[i]
            for it in d["items"]:
                pts = [q for q in it[1:] if isinstance(q, fitz.Point)]
                if it[0] == "l" and len(pts) == 2:
                    a0, a1 = pts
                    L = abs(a0 - a1)
                    maxlen = max(maxlen, L)
                    if abs(a0.x - a1.x) > 0.8 and abs(a0.y - a1.y) > 0.8:
                        diag += 1
            if any(it[0] == "c" for it in d["items"]) and max(d["rect"].width, d["rect"].height) > 26 and not rectlike(d):
                bigcurve = True
        cover = text_cover(r, trs)
        if diag == 0 and not bigcurve:
            inner = "".join(page.get_textbox(r))
            # 数字・記号だけの小さい表（x と y の表、さいころの表など。書きこむ・読みとる表）
            small_table = r.width < 200 and r.height < 150 and not re.search(r"[\u3040-\u309f\u4e00-\u9fff①-⑳]", inner)
            if small_table:
                # ます目のある表だけ：たての線3本以上・横の線3本以上（四角い枠の線は数えない）
                hs, vs = set(), set()
                for i in idx:
                    rr = strokes[i]["rect"]
                    if rr.height < 1.6 and rr.width > 8:
                        hs.add(round(rr.y0))      # 細い四角で描いた横線
                        continue
                    if rr.width < 1.6 and rr.height > 8:
                        vs.add(round(rr.x0))      # 細い四角で描いた縦線
                        continue
                    if rectlike(strokes[i]):
                        continue
                    for it in strokes[i]["items"]:
                        if it[0] == "l":
                            a0, a1 = it[1], it[2]
                            if abs(a0.y - a1.y) < 0.5 and abs(a0.x - a1.x) > 8:
                                hs.add(round(a0.y))
                            elif abs(a0.x - a1.x) < 0.5 and abs(a0.y - a1.y) > 8:
                                vs.add(round(a0.x))
                anycurve = any(it[0] == "c" and max(strokes[i]["rect"].width, strokes[i]["rect"].height) > 14 for i in idx for it in strokes[i]["items"])
                small_table = len(hs) >= 1 and len(vs) >= 3 and not anycurve
            if small_table and cover <= 0.5:
                figs.append(fitz.Rect(r)); TABLES.append(fitz.Rect(r))   # x・y の値の表など（数字とア・イだけの小さい表）も大きくする
                continue
            if cover > 0.08:
                continue   # 表（ます目に文字がつまっている）
            free = sum(1 for i in idx if not rectlike(strokes[i]) for it in strokes[i]["items"] if it[0] == "l")
            if free < 4:
                continue   # 答えの四角・丸数字などが並んでいるだけ
            inner = "".join(page.get_textbox(r))
            if re.search(r"[\u3040-\u30ff\u4e00-\u9fff①-⑳]", inner):
                continue   # 表（○×の表など）。グラフ・数直線の文字は x・y・O・数字だけ
        else:
            if maxlen < 15 and not bigcurve:
                continue   # 丸数字などの小さい飾り
            if cover > 0.2:
                continue
        figs.append(fitz.Rect(r))
    # 図のすぐそばの線（寸法線・点線・矢印など）も図に入れる
    grown = []
    for f in figs:
        g = fitz.Rect(f)
        used = set()
        changed = True
        while changed:
            changed = False
            for k, d in enumerate(strokes):
                if k in used:
                    continue
                r = fitz.Rect(d["rect"])
                big = g + (-10, -10, 10, 10)
                if big.x0 <= r.x0 and r.x1 <= big.x1 and big.y0 <= r.y0 and r.y1 <= big.y1 \
                        and max(r.width, r.height) < max(g.width, g.height) * 1.2:
                    used.add(k)
                    if not (g.x0 <= r.x0 and r.x1 <= g.x1 and g.y0 <= r.y0 and r.y1 <= g.y1):
                        g = fitz.Rect(min(g.x0, r.x0), min(g.y0, r.y0), max(g.x1, r.x1), max(g.y1, r.y1))
                        changed = True
        grown.append(g)
    figs = grown
    # 図の中・すぐそばの小さい文字（ラベル）を図に入れる
    tl = text_lines(page)
    res = []
    for f in figs:
        g = fitz.Rect(f)
        for r, t, size in tl:
            if (f + (-6, -6, 6, 6)).contains(r) or ((f + (-2, -2, 2, 2)).intersects(r) and r.width < 40) \
                    or ((f + (-12, -12, 12, 12)).contains(r) and len(t.strip()) <= 3):
                g |= r
        res.append(g)
    # 重なる図はまとめる
    res.sort(key=lambda r: (r.y0, r.x0))
    out = []
    for r in res:
        for o in out:
            if o.intersects(r):
                o |= r
                break
        else:
            out.append(fitz.Rect(r))
    return out, conts, strokes, tl
