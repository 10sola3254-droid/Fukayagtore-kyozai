#!/usr/bin/env python3
"""入試・北辰の「問題」PDFと「くわしい解説」PDFに、各ページが何番の大問かを書いた .daimon.json を作る。

アプリで［問題｜解説］を切りかえたとき、見ていた問題のページと同じ大問のページへジャンプするために使う
（先生の指示：2026-12-08）。

  python3 tools/make_daimon_map.py            # materials.json の公立・私立・北辰の問題／解説をすべて
  python3 tools/make_daimon_map.py xxx.pdf    # 1つだけ（問題か解説かはファイル名から判断）

出力： public/materials/xxx.daimon.json  {"pages": [0, 1, 1, 2, ...]}
       （ページ順。0 は表紙など大問のないページ。読みとれないPDFは作らない）
"""
import json, os, re, subprocess, sys, tempfile
import pymupdf as fitz

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public")
KAN = "〇一二三四五六七八九"
Z2H = str.maketrans("０１２３４５６７８９", "0123456789")


def num(t):
    t = t.strip().translate(Z2H)
    t = re.sub(r"^[\[［〔【(（]|[\]］〕】)）]$", "", t).strip()
    if re.fullmatch(r"[1-9]", t):
        return int(t)
    if len(t) == 1 and t in KAN[1:]:
        return KAN.index(t)
    return 0


def spans(page):
    out = []
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            for s in l["spans"]:
                if s["text"].strip():
                    out.append(s)
    return out


def lines_of(page, ocr=True):
    """ページの行（文字, x0, y0, 字の大きさ）。文字のないページ（画像）は OCR で読む。"""
    out = []
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            t = "".join(s["text"] for s in l["spans"]).strip()
            if t:
                out.append((t, l["bbox"][0], l["bbox"][1], max(s["size"] for s in l["spans"])))
    if sum(len(x[0]) for x in out) >= 40 or not ocr:
        return out, False
    return ocr_lines(page), True


def ocr_lines(page):
    zoom = 150 / 72
    pix = page.get_pixmap(matrix=fitz.Matrix(zoom, zoom), colorspace=fitz.csGRAY)
    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as f:
        f.write(pix.tobytes("png"))
        img = f.name
    try:
        tsv = subprocess.run(["tesseract", img, "-", "-l", "jpn+eng", "--psm", "3", "tsv"],
                             capture_output=True, text=True, timeout=120).stdout
    finally:
        os.remove(img)
    rows = {}
    for ln in tsv.splitlines()[1:]:
        c = ln.split("\t")
        if len(c) < 12 or not c[11].strip():
            continue
        key = (c[2], c[3], c[4])
        x, y, h = int(c[6]) / zoom, int(c[7]) / zoom, int(c[9]) / zoom
        r = rows.setdefault(key, [x, y, h, ""])
        r[3] += c[11]
        r[0] = min(r[0], x); r[1] = min(r[1], y); r[2] = max(r[2], h)
    return [(r[3], r[0], r[1], r[2]) for r in sorted(rows.values(), key=lambda r: (r[1], r[0]))]


HEAD = re.compile(r"^[\[［〔【]?([1-9１-９]|[一二三四五六七八九])[\]］〕】]?(?:\s+|(?=[^0-9０-９.．,，、)）\]］]))(?!\s*[0-9０-９])")


def heads_by_line(lines, w, h):
    """左はしにある「1 次の…」「２ 放送を…」のような大問の見出し"""
    out = []
    for t, x, y, size in lines:
        if x > w * 0.2:
            continue
        m = HEAD.match(t)
        if not m:
            continue
        rest = t[m.end():].strip()
        if rest and re.match(r"^[0-9０-９]", rest):
            continue
        out.append((y, num(m.group(1))))
    return out


def map_mondai(doc):
    """問題PDF：大問番号（1・2・… または 一・二・…）を、前の大問＋1 のときだけ採用する。
    まず大きな字の番号だけで読み、読めないときだけ左はしの「1 次の…」の行で読む。"""
    big = []
    for page in doc:
        ss = spans(page)
        heads, sheet = [], False
        if ss:
            sizes = sorted(s["size"] for s in ss)
            med = sizes[len(sizes) // 2]
            heads = [(s["bbox"][1], num(s["text"])) for s in ss if s["size"] >= med * 1.5 and num(s["text"])]
            sheet = len(set(n for _, n in heads)) >= 2   # 解答用紙（1〜5 の欄が並ぶ）や図の番号
        big.append((page, heads, sheet))
    res = follow([(h if not sh else None) for _, h, sh in big])
    if res:
        return res
    # 問題の写真（スキャン）は四角囲みの番号が読めないので OCR しない
    return follow([heads_by_line(lines_of(p, ocr=False)[0], p.rect.width, p.rect.height) for p, _, _ in big])


def follow(per_page):
    """ページごとの見出し候補から、前の大問＋1 だけを採用（1ページで進むのは1つだけ）。None は大問なし(0)のページ。"""
    res, cur, found = [], 0, 0
    for heads in per_page:
        if heads is None:
            res.append(0)
            continue
        for _, n in sorted(heads):
            if n == cur + 1:
                cur = n
                found += 1
                break
        res.append(cur)
    return res if found >= 2 else None


def map_kaisetsu(doc):
    """解説PDF：ページ上のほうにある「大問N」（N の後ろが 〜・～・, でないもの）を読む。
    「大問N」がないPDFだけ、左はしの「4 会話文の読解」のような見出しを、前の大問＋1 のときだけ採用する。"""
    pat = re.compile(r"大問\s*([1-9１-９]|[一二三四五六七八九]|[A-HＡ-Ｈ])(?![0-9０-９〜～・、,])")
    # 正智深谷の数学のように、ページ上の大問がローマ数字（Ⅰ・Ⅱ…）だけで書かれた解説（2026-12-09）
    roman = re.compile(r"(?<![A-Za-zⅠ-Ⅹ])([Ⅰ-Ⅸ])(?![A-Za-zⅠ-Ⅹ])")
    pages = []
    res, cur, found = [], 0, 0
    rres, rcur, rfound = [], 0, 0
    for page in doc:
        w, h = page.rect.width, page.rect.height
        lines, _ = lines_of(page)
        pages.append((lines, w, h))
        best = rbest = None
        for t, x, y, size in lines:
            if y > h * 0.35:
                continue
            r = roman.search(t)
            if r and (rbest is None or y < rbest[0]):
                rbest = (y, "ⅠⅡⅢⅣⅤⅥⅦⅧⅨ".index(r.group(1)) + 1)
            m = pat.search(t)
            if m:
                v = m.group(1).translate(Z2H)
                if v.isdigit():
                    n = int(v)
                elif v in KAN:
                    n = KAN.index(v)
                else:
                    n = "ABCDEFGH".index(v.translate(str.maketrans("ＡＢＣＤＥＦＧＨ", "ABCDEFGH"))) + 1
                if best is None or y < best[0]:
                    best = (y, n)
        if best:
            if best[1] != cur:
                found += 1
            cur = best[1]
        res.append(cur)
        if rbest:
            if rbest[1] != rcur:
                rfound += 1
            rcur = rbest[1]
        rres.append(rcur)
    if found < 2 and rfound >= 2:
        return rres
    if found >= 2:
        return res
    return follow([heads_by_line([l for l in ls if l[2] < h * 0.5], w, h) for ls, w, h in pages])


def kind_of(title, url):
    """アプリの qaKind と同じ考え方：問題 ⇔ くわしい解説 のペアになる教材だけ"""
    t = (title or "").strip()
    if "くわしい解説" in t:
        if "問題" in t and t.find("問題") < t.find("解説"):
            return None   # 問題＋くわしい解説 の1冊もの
        return "a"
    if re.search(r"問題\s*$|問題\s*[（(]|問題用紙", t) and "解説" not in t:
        return "q"
    return None


def run(pdf, kind):
    out0 = re.sub(r"\.pdf$", ".daimon.json", pdf)
    if os.path.exists(out0):
        try:
            if json.load(open(out0, encoding="utf-8")).get("keep"):
                print("-", os.path.basename(pdf), "（keep：スキャンの問題用紙などで別に作った地図。作り直さない）")
                return True
        except Exception:
            pass
    doc = fitz.open(pdf)
    pages = map_mondai(doc) if kind == "q" else map_kaisetsu(doc)
    out = re.sub(r"\.pdf$", ".daimon.json", pdf)
    if not pages:
        if os.path.exists(out):
            os.remove(out)
        print("×", os.path.basename(pdf), "（大問が読みとれない）")
        return False
    with open(out, "w", encoding="utf-8") as f:
        json.dump({"pages": pages}, f, ensure_ascii=False)
    print("○", os.path.basename(pdf), "".join(str(p) if p < 10 else "+" for p in pages))
    return True


def main():
    if len(sys.argv) > 1:
        for p in sys.argv[1:]:
            k = "a" if re.search(r"kaisetsu", p) else "q"
            run(p, k)
        return
    items = json.load(open(os.path.join(ROOT, "materials.json"), encoding="utf-8"))
    jobs = []
    for x in items:
        if x.get("教科") not in ("公立入試対策", "私立入試対策", "北辰対策"):
            continue
        u = x.get("URL") or ""
        if not u.endswith(".pdf"):
            continue
        k = kind_of(x.get("細かい単元"), u)
        if not k:
            continue
        p = os.path.join(ROOT, u)
        if not os.path.exists(p):
            continue
        jobs.append((p, k))
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(max_workers=os.cpu_count() or 2) as ex:
        rs = list(ex.map(run, [j[0] for j in jobs], [j[1] for j in jobs]))
    print("できた", sum(rs), "／読みとれない", len(rs) - sum(rs))


if __name__ == "__main__":
    main()
