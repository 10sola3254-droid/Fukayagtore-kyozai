#!/usr/bin/env python3
"""入試・北辰の問題／解説PDFの .daimon.json に、小問の位置（marks）を書きたす。

アプリで［問題｜解説］を切りかえたとき、見ていた「問題」と同じ小問（大問1⑷ など）の
所へジャンプするために使う（先生の指示：2026-12-09）。

  python3 tools/make_shomon_map.py              # .daimon.json があるPDFすべて
  python3 tools/make_shomon_map.py xxx.pdf ...  # 指定したPDFだけ

.daimon.json に  "marks": [[ページ, 上からの位置(0〜1), 大問, 小問], ...]  を加える（"pages" はそのまま）。
  ・問題PDF：大きな字の大問番号と、左はしの ⑴ (1) （1） 問1 を読む。
  ・解説PDF：「大問1⑷」「大問2(3)」などの見出しと、左はしの ⑴ (1) 問1 を読む。
  ・小問は前の小問＋1 のときだけ採用（答えの一覧など、1行に2つ以上あるものは使わない）。
  ・縦書き（国語）は行の右から左の順で読み、位置はページの上（0）にする。
  ・文字のないPDF（スキャンの問題用紙）は marks を作らない（アプリは大問のページへジャンプ）。
"""
import json, os, re, sys, glob
import pymupdf as fitz

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public", "materials")
KAN = "〇一二三四五六七八九"
Z2H = str.maketrans("０１２３４５６７８９ＡＢＣＤＥＦＧＨ", "0123456789ABCDEFGH")
CIRC_PAREN = "⑴⑵⑶⑷⑸⑹⑺⑻⑼⑽⑾⑿⒀⒁⒂⒃⒄⒅⒆⒇"

# 小問の印：⑴ (1) （1） 問1 問一
SM = r"(?:([⑴-⒇])|[（(]\s*([0-9０-９]{1,2})\s*[)）]|問\s*([0-9０-９]{1,2}|[一二三四五六七八九十])(?![0-9０-９]))"
SM_HEAD = re.compile(r"^\s*" + SM)
SM_ALL = re.compile(SM)
DAI = re.compile(r"大問\s*([1-9１-９]|[一二三四五六七八九]|[A-HＡ-Ｈ])(?![0-9０-９〜～・、,])\s*" + r"(?:" + SM + r")?")
ROMAN = "ⅠⅡⅢⅣⅤⅥⅦⅧⅨ"


def sm_num(m, off=0):
    g = m.groups()[off:off + 3]
    if g[0]:
        return CIRC_PAREN.index(g[0]) + 1
    v = (g[1] or g[2] or "").translate(Z2H)
    if v.isdigit():
        return int(v)
    if v == "十":
        return 10
    if v and v in KAN:
        return KAN.index(v)
    return 0


def dai_num(v):
    v = v.translate(Z2H)
    if v.isdigit():
        return int(v)
    if v in KAN:
        return KAN.index(v)
    return "ABCDEFGH".index(v) + 1


def big_num(t):
    t = t.strip().translate(Z2H)
    t = re.sub(r"^[\[［〔【(（]|[\]］〕】)）]$", "", t).strip()
    if re.fullmatch(r"[1-9]", t):
        return int(t)
    if len(t) == 1 and t in KAN[1:]:
        return KAN.index(t)
    return 0


def page_lines(page):
    """(並べる順のキー, y割合, 文字, x割合(段の左はしから), 字の大きさ, 縦書きか, 行のspan)。2段組みは左の段→右の段の順。"""
    w, h = page.rect.width, page.rect.height
    raw = []
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            sp = [s for s in l["spans"] if s["text"].strip()]
            if not sp:
                continue
            t = "".join(s["text"] for s in l["spans"]).strip()
            vert = abs(l.get("dir", (1, 0))[0]) < 0.5
            raw.append((l["bbox"], t, vert, sp))
    # 縦書きと横書きの多いほうだけ使う（グラフの縦の目もりなどを除く）
    vchars = sum(len(r[1]) for r in raw if r[2])
    hchars = sum(len(r[1]) for r in raw if not r[2])
    raw = [r for r in raw if r[2] == (vchars > hchars)]
    hz = [r for r in raw if not r[2]]
    right = sum(1 for r in hz if 0.46 < r[0][0] / w < 0.6 and len(r[1]) >= 12)
    span = sum(1 for r in hz if r[0][0] / w < 0.4 and r[0][2] / w > 0.62 and len(r[1]) >= 20)
    two = right >= 4 and span <= 1
    out = []
    for (x0, y0, x1, y1), t, vert, sp in raw:
        size = max(s["size"] for s in sp)
        if vert:
            key = (0, 0, -x1, y0)
            yf, xr = 0.0, x0 / w
        else:
            col = 1 if two and x0 / w > 0.46 else 0
            key = (1, col, round(y0 / 4), x0)
            yf = max(0.0, (y0 - 6) / h)
            xr = x0 / w - (0.5 if col else 0)
        out.append((key, yf, t, xr, size, vert, sp))
    out.sort(key=lambda r: r[0])
    return out


COMBO = re.compile(r"^\s*([1-9]|[一二三四五六七八九])\s*" + SM)
HEADLINE = re.compile(r"^[\[［〔【]?([1-9１-９]|[一二三四五六七八九])[\]］〕】]?[\s　]+(?![\s　])(?=[A-ZＡ-Ｚ]?[^\x00-\x7F〈《（(［\[0-9０-９×＋−＝÷・.．,，、)）\]］])")
NO = re.compile(r"^\s*No\.?\s*([0-9]{1,2})(?![0-9])")


def build(pdf, kind, pmap=None):
    doc = fitz.open(pdf)
    text_len = sum(len(p.get_text()) for p in doc)
    if text_len < 200 * max(1, len(doc) // 4):
        return None   # スキャン
    allsizes = []
    pages = []
    for p in doc:
        ls = page_lines(p)
        pages.append(ls)
        for r in ls:
            for sp in r[6]:
                allsizes.append(sp["size"])
    allsizes.sort()
    med = allsizes[len(allsizes) // 2] if allsizes else 10
    best = None
    for infer in (False, True):
        marks = scan(pages, kind, med, infer, pmap if kind == "q" else None)
        if not infer and len(set(m[2] for m in marks)) >= 2 and sum(1 for m in marks if m[3]) >= 2:
            return marks
        if best is None or sum(1 for m in marks if m[3]) > sum(1 for m in best if m[3]):
            best = marks
    return best


def scan(pages, kind, med, infer, pmap):
    marks = []
    d, s = 0, 0
    def mark(pi, yf):
        marks.append([pi + 1, round(yf, 4), d, s])
    for pi, ls in enumerate(pages):
        if pmap and pi < len(pmap) and not pmap[pi]:
            continue   # 表紙・解答用紙
        # 1字ずつばらばらの行（縦書きを横の行として書き出したPDF）は小問を読まない
        cap = pmap[pi] if pmap and pi < len(pmap) else 99   # 問題：このページの大問（.daimon.json）をこえない
        onechar = ls and sum(len(r[2]) for r in ls) / len(ls) < 3
        for key, yf, t, xr, size, vert, sp in ls:
            if "学習空間" in t:
                continue
            left = vert or xr < 0.14
            if not infer:
                # 「1 (2)」「1 問3」：大問と小問がいっしょ
                m = COMBO.match(t) if left else None
                if m:
                    nd, ns = big_num(m.group(1)), sm_num(m, 1)
                    if nd in (d, d + 1) and ns:
                        if nd != d:
                            d, s = nd, 0
                            mark(pi, yf)
                        if ns > s:
                            s = ns
                            mark(pi, yf)
                        continue
                m = DAI.search(t)
                if m and (kind == "a" or left):
                    nd = dai_num(m.group(1))
                    ns = sm_num(m, 1) if any(m.groups()[1:4]) else 0
                    if nd != d:
                        d, s = nd, 0
                        mark(pi, yf)
                    if ns and ns > s:
                        s = ns
                        mark(pi, yf)
                    continue
                if kind == "a" and len(t) <= 3 and t[:1] in ROMAN and size >= med * 1.2:
                    if ROMAN.index(t[0]) + 1 == d + 1:
                        d, s = d + 1, 0
                        mark(pi, yf)
                    continue
                if kind == "q" and (size >= med * 1.5 or (left and not vert and size >= med * 0.95)) and len(t) <= 3:
                    if big_num(t) == d + 1 and (size < med * 1.5 or d + 1 <= cap):
                        d, s = d + 1, 0
                        mark(pi, yf)
                        continue
                m = HEADLINE.match(t) if left and not vert else None
                if m and big_num(m.group(1)) == d + 1 and size >= med * (0.95 if kind == "q" else 1.1):
                    d, s = d + 1, 0
                    mark(pi, yf)
                    continue
            # 小問
            if onechar or (not vert and xr > 0.45):
                continue
            m = SM_HEAD.match(t)
            n = sm_num(m) if m else 0
            if not m:
                m = NO.match(t)
                n = int(m.group(1)) if m else 0
            if not n:
                continue
            if len(SM_ALL.findall(t)) >= 2 and not re.match(r"^\s*[（(]\d+[)）][①-⑳]", t):
                continue   # 答えの一覧・「(1), (2) より」
            if infer:
                if n == 1 and (d == 0 or s >= 1):
                    d, s = d + 1, 0
                    mark(pi, yf)
            if not d:
                continue
            if n == s + 1:
                s = n
                mark(pi, yf)
    return marks


def kind_of(path):
    b = os.path.basename(path)
    return "q" if "mondai" in b else "a"


def group_key(path):
    b = os.path.basename(path).replace(".pdf", "")
    b = re.sub(r"-(r|v)\d+", "", b)
    b = re.sub(r"-c$", "", b)
    return re.sub(r"-?(mondai|kaisetsu|kaitou|teinei)", "", b)


def ocr_page_lines(page):
    """スキャンのページを OCR して、読む順の行 (y割合, 文字) にする"""
    import subprocess, tempfile
    zoom = 150 / 72
    pix = page.get_pixmap(matrix=fitz.Matrix(zoom, zoom), colorspace=fitz.csGRAY)
    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as f:
        f.write(pix.tobytes("png"))
        img = f.name
    try:
        tsv = subprocess.run(["tesseract", img, "-", "-l", "jpn+eng", "--psm", "3", "tsv"],
                             capture_output=True, text=True, timeout=180).stdout
    finally:
        os.remove(img)
    rows, order = {}, []
    for ln in tsv.splitlines()[1:]:
        c = ln.split("\t")
        if len(c) < 12 or not c[11].strip():
            continue
        key = (c[2], c[3], c[4])
        if key not in rows:
            rows[key] = [int(c[7]) / zoom, ""]
            order.append(key)
        rows[key][1] += c[11]
    h = page.rect.height
    return [(max(0.0, (rows[k][0] - 6) / h), rows[k][1]) for k in order]


OCR_SM = re.compile(r"^[\[［]?(?:[（(]\s*([0-9]{1,2})\s*[)）]|問\s*([0-9]{1,2})(?![0-9]))")


def ocr_scan(pdf, pmap):
    """スキャンの問題用紙：OCR で (1) 問1 を読み、(1) にもどったら次の大問（.daimon.json の大問をこえない）"""
    doc = fitz.open(pdf)
    marks, d, s = [], 0, 0
    for pi, page in enumerate(doc):
        cap = pmap[pi] if pmap and pi < len(pmap) else 99
        if not cap:
            continue
        lo = max([0] + [x for x in pmap[:pi] if x]) if pmap else 0
        if d < lo:
            d, s = lo, 0
        for yf, t in ocr_page_lines(page):
            m = OCR_SM.match(t.replace(" ", ""))
            if not m:
                continue
            n = int(m.group(1) or m.group(2))
            if n == 1 and (s >= 1 or d == 0) and d + 1 <= cap:
                d, s = d + 1, 0
                marks.append([pi + 1, round(yf, 4), d, 0])
            if d and n == s + 1:
                s = n
                marks.append([pi + 1, round(yf, 4), d, s])
    return marks


def make(pdf):
    js = re.sub(r"\.pdf$", ".daimon.json", pdf)
    data = json.load(open(js, encoding="utf-8"))
    r = build(pdf, kind_of(pdf), data.get("pages"))
    if r is None and kind_of(pdf) == "q" and data.get("pages"):
        r = ocr_scan(pdf, data["pages"])   # スキャンの問題用紙
    return r or []


def prune(q, a):
    """大問ごとに、問題と解説の小問の番号がそろっているものだけ残す（そろわない大問は大問の始まりだけ）"""
    def by(ms):
        r = {}
        for m in ms:
            if m[3]:
                r.setdefault(m[2], set()).add(m[3])
        return r
    bq, ba = by(q), by(a)
    ok = {}
    for d in bq:
        x, y = bq[d], ba.get(d, set())
        small, big = (x, y) if len(x) <= len(y) else (y, x)
        # 同じ番号の組か、片方が少し読めなかっただけ（6割以上が共通）のときだけ使う
        if small and small <= big and len(small) >= 0.6 * len(big):
            ok[d] = small
    return ok


def main():
    args = sys.argv[1:]
    allp = sorted(p.replace(".daimon.json", ".pdf") for p in glob.glob(os.path.join(ROOT, "*.daimon.json")))
    if args:
        keys = {group_key(a) for a in args}
        allp = [p for p in allp if group_key(p) in keys]
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(max_workers=os.cpu_count() or 2) as ex:
        res = dict(zip(allp, ex.map(make, allp)))
    groups = {}
    for p in allp:
        groups.setdefault(group_key(p), []).append(p)
    for g, ps in sorted(groups.items()):
        qs = [p for p in ps if kind_of(p) == "q"]
        as_ = [p for p in ps if kind_of(p) == "a"]
        q = res[qs[0]] if qs else []
        okq = {}
        for a in as_:
            if q:
                ok = prune(q, res[a])
                for d, ss in ok.items():
                    okq.setdefault(d, set()).update(ss)
                res[a] = [m for m in res[a] if not m[3] or m[3] in ok.get(m[2], ())]
            # 問題に小問の地図がない（スキャン）ときは、解説の小問の位置は使わない
            else:
                res[a] = [m for m in res[a] if not m[3]] if False else res[a]
        if qs:
            res[qs[0]] = [m for m in q if not m[3] or m[3] in okq.get(m[2], ())]
        for p in ps:
            js = re.sub(r"\.pdf$", ".daimon.json", p)
            data = json.load(open(js, encoding="utf-8"))
            mk = res[p]
            if len(mk) >= 2:
                data["marks"] = mk
            else:
                data.pop("marks", None)
            with open(js, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
            n = sum(1 for m in mk if m[3])
            print("○" if n else "－", os.path.basename(p), "大問", len({m[2] for m in mk}), "小問", n)


if __name__ == "__main__":
    main()
