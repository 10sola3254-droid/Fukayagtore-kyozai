#!/usr/bin/env python3
"""公立入試対策・私立入試対策の 問題／解説／やさしい解説 PDF の .daimon.json に、
「大問・番号へジャンプ」用の位置（nav）を書く（先生の指示：2026-12-10）。

  python3 tools/make_nav_map.py                 # materials.json の公立・私立の問題・解説すべて
  python3 tools/make_nav_map.py xxx.pdf ...     # その試験（問題・解説・やさしい解説の組）だけ
  python3 tools/make_nav_map.py --dry ...       # 書かずに結果だけ見る

.daimon.json に  "nav": [[ページ, 上からの位置(0〜1), 大問, 小問, ボタンの字], ...]  を加える。
  ・小問 0 は大問の始まり（字は「大問Ⅰ」のように付けたいときだけ。空なら「大問1」）。
  ・"pages"・"marks"・"keep" はそのまま（問題⇔解説の切りかえ用）。nav は そのPDFの中のジャンプ用。

作り方
  1) 解説・やさしい解説（文字のあるPDF）：見出し「大問1⑷」「問3」などを読む（make_shomon_map の読み方）。
     正智の数学は「大問Ⅰ(ix)」「大問Ⅱ 問題2」。公立 英語のやさしい解説は marks（daimon_eigo.py）をそのまま使う。
  2) その試験の「大問ごとの小問の数」を解説から決める。
  3) 問題：左はしの ⑴ (1) 問1 No.1 を上から順に読み、2) の数に合わせて当てはめる。
     スキャンの問題用紙は OCR（tesseract。縦書きの国語は jpn_vert でページだけ合わせる）。
     読めなかった番号は、1つ前の番号の所にする（少し上に出る）。
  4) どうしても読めない所は tools/nav_fix.json に手で書く（{"xxx.pdf": {"3": [[ページ, 位置, 小問, "字"], ...]}}。
     その大問だけ置きかえる。"all" なら全部）。
出力の「△」は手で確かめたほうがよい所。ページ画像に線を引いて確かめる： python3 tools/make_nav_map.py --check xxx.pdf out.png
"""
import json, os, re, sys, subprocess, collections

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_shomon_map as M
import pymupdf as fitz

PUB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public")
MAT = os.path.join(PUB, "materials")
FIX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "nav_fix.json")
OCR_DIR = os.environ.get("NAV_OCR_DIR", "/tmp/gtore-nav-ocr")
Z2H = str.maketrans("０１２３４５６７８９", "0123456789")
KAN = "〇一二三四五六七八九十"
BIGROM = "ⅠⅡⅢⅣⅤⅥⅦⅧⅨ"
ROM = ["i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x", "xi", "xii", "xiii", "xiv", "xv", "xvi"]
CIRC = M.CIRC_PAREN

# 小問の印：⑴ / (1) / 問1 / 問一 / No.1
TOK = re.compile(r"([⑴-⒇])|[（(]\s*([0-9０-９]{1,2})\s*[)）]|(?<![大各全設質])問\s*([0-9０-９]{1,2})(?![0-9０-９])|(?<![大各全設質])問\s*([一二三四五六七八九十])(?![一二三四五六七八九十])|No\.?\s*([0-9]{1,2})(?![0-9])")


def tok(m):
    """(番号, 形, ボタンの字)。形 p=(1) q=問1 n=No.1"""
    g = m.groups()
    if g[0]:
        n = CIRC.index(g[0]) + 1
        return n, "p", "(%d)" % n
    if g[1]:
        n = int(g[1].translate(Z2H))
        return n, "p", "(%d)" % n
    if g[2]:
        n = int(g[2].translate(Z2H))
        return n, "q", "問%d" % n
    if g[3]:
        n = KAN.index(g[3])
        return n, "q", "問%d" % n
    n = int(g[4])
    return n, "n", "No.%d" % n


def kind_of(b):
    return "q" if "mondai" in b else "e" if "teinei" in b else "a"


def targets():
    d = json.load(open(os.path.join(PUB, "materials.json"), encoding="utf-8"))
    out = set()
    for x in d:
        u = x.get("URL") or ""
        t = x.get("細かい単元", "")
        if x["教科"] not in ("公立入試対策", "私立入試対策") or not u.endswith(".pdf"):
            continue
        if "類題" in x.get("フォルダ", "") or "類題" in x["単元"] or "解き直し" in t:
            continue
        if "解説" in t or "問題" in t:
            out.add(os.path.join(MAT, os.path.basename(u)))
    return sorted(out)


def is_scan(doc):
    return sum(len(p.get_text()) for p in doc) < 200 * max(1, len(doc) // 4)


def load_json(pdf):
    js = pdf[:-4] + ".daimon.json"
    return json.load(open(js, encoding="utf-8")) if os.path.exists(js) else {}


# ---------------------------------------------------------------- 解説（文字のあるPDF）

def seichi_sugaku(doc):
    """正智 数学 くわしい解説・とてもていねいな解説：見出し「大問Ⅰ(ix)」「大問Ⅱ 問題2」「大問Ⅲ」"""
    nav, d, s, seen = [], 0, 0, set()
    R = re.compile(r"大問\s*([" + BIGROM + r"])\s*(?:[（(]\s*([ivx]+)\s*[)）]|(問題\s*[0-9０-９]))?")
    for pi, p in enumerate(doc):
        h = p.rect.height
        ls = []
        for b in p.get_text("dict")["blocks"]:
            for l in b.get("lines", []):
                t = "".join(sp["text"] for sp in l["spans"]).strip()
                if t and max(sp["size"] for sp in l["spans"]) >= 13:
                    ls.append((l["bbox"][1], t))
        for y, t in sorted(ls):
            m = R.search(t)
            if not m:
                continue
            nd = BIGROM.index(m.group(1)) + 1
            yf = round(max(0, (y - 14) / h), 4)
            if yf < 0.12:
                yf = 0.0
            if nd != d:
                d, s = nd, 0
                nav.append([pi + 1, yf, d, 0, "大問" + m.group(1)])
            labs = [("(" + m.group(2) + ")")] if m.group(2) else [m.group(3).replace(" ", "").translate(Z2H)] if m.group(3) else []
            if not labs:
                # 「大問Ⅱ (1)〜(3)」「大問Ⅱ (4)(5)」：算用数字の小問をまとめた見出し
                m2 = re.match(r"\s*((?:[（(]\s*[0-9]\s*[)）]\s*[〜～・]?\s*)+)", t[m.end():].translate(Z2H))
                if m2:
                    ns = [int(x) for x in re.findall(r"[0-9]", m2.group(1))]
                    if re.search(r"[〜～]", m2.group(1)) and len(ns) == 2:
                        ns = list(range(ns[0], ns[1] + 1))
                    labs = ["(%d)" % n for n in ns]
            for lab in labs:
                if (d, lab) not in seen:
                    seen.add((d, lab))
                    s += 1
                    nav.append([pi + 1, yf, d, s, lab])
    return nav


def kokugo_kaisetsu(doc):
    """公立 国語 くわしい解説：ページの上の見出し「大問2　漢字…」「問2⑴　文節の関係」を読む"""
    nav, d, s, seen = [], 0, 0, set()
    for pi, p in enumerate(doc):
        for key, yf, t, xr, size, vert, sp in M.page_lines(p):
            if vert or xr > 0.14 or yf > 0.2:
                continue
            m = re.match(r"^大問\s*([1-9])(?![0-9〜～])", t)
            if m and size >= 12.5:
                if int(m.group(1)) != d:
                    d, s = int(m.group(1)), 0
                    nav.append([pi + 1, round(yf, 4), d, 0, ""])
                continue
            m = re.match(r"^問\s*([0-9]{1,2})\s*([⑴-⒇])?", t.translate(Z2H))
            if m and d and yf < 0.09:
                lab = "問" + m.group(1) + ("(%d)" % (CIRC.index(m.group(2)) + 1) if m.group(2) else "")
                if (d, lab) not in seen:
                    seen.add((d, lab))
                    s += 1
                    nav.append([pi + 1, round(yf, 4), d, s, lab])
    return nav


def add_labels(doc, marks):
    """marks [[ページ, 位置, 大問, 小問]] に、その行に書いてある印（(1)・問1・No.1）から字を付ける"""
    cache = {}
    out = []
    for m in marks:
        if len(m) >= 5:
            out.append(list(m))
            continue
        lab = ""
        if m[3]:
            pi = m[0] - 1
            if pi not in cache:
                cache[pi] = M.page_lines(doc[pi])
            ls = cache[pi]
            near = [r for r in ls if abs(round(r[1], 4) - m[1]) < 0.003] or ls
            for r in near:
                hit = [tok(x) for x in TOK.finditer(r[2])]
                hit = [h for h in hit if h[0] == m[3]]
                if hit:
                    lab = hit[0][2]
                    # 「大問3(1)(2)」のように2つまとめた見出し
                    k = r[2].find(hit[0][2][1:-1]) if hit[0][1] == "p" else -1
                    mm = re.search(r"(?:[⑴-⒇]|[（(]\s*%d\s*[)）])\s*[・,、]?\s*(?:([⑴-⒇])|[（(]\s*([0-9]{1,2})\s*[)）])" % m[3], r[2].translate(Z2H))
                    if mm and hit[0][1] == "p":
                        n2 = CIRC.index(mm.group(1)) + 1 if mm.group(1) else int(mm.group(2))
                        if n2 == m[3] + 1:
                            lab = "(%d)(%d)" % (m[3], n2)
                    break
        out.append([m[0], m[1], m[2], m[3], lab])
    return out


def text_nav(pdf, doc, kind, cur):
    b = os.path.basename(pdf)
    if "seichi" in b and "sugaku" in b:
        r = seichi_sugaku(doc)
        if r:
            return r
    if b.startswith("nyushi") and "kokugo" in b and kind == "a":
        r = kokugo_kaisetsu(doc)
        if len({m[2] for m in r}) >= 3:
            return r
    if "eigo" in b and kind == "e" and cur.get("marks"):
        return add_labels(doc, cur["marks"])       # daimon_eigo.py の地図
    raw = M.build(pdf, "a", cur.get("pages")) or []
    # 大問の順がおかしい（本文の「大問2」を拾った など）ときは、今ある marks を使う
    ds = [m[2] for m in raw if not m[3]]
    if (not raw or ds != sorted(ds)) and cur.get("marks"):
        raw = cur["marks"]
    seen, out = set(), []
    for m in raw:                                   # 同じ番号が2回出たら、はじめの所だけ
        if (m[2], m[3]) not in seen:
            seen.add((m[2], m[3]))
            out.append(m)
    return add_labels(doc, out)


# ---------------------------------------------------------------- OCR

def ocr_lines(pdf, doc, pi, vert):
    """スキャンのページの行 [(x割合, y割合, 文字)]。結果は NAV_OCR_DIR に残して使い回す"""
    os.makedirs(OCR_DIR, exist_ok=True)
    base = os.path.join(OCR_DIR, "%s-%02d" % (os.path.basename(pdf)[:-4], pi + 1))
    zoom = 200 / 72
    if not os.path.exists(base + ".tsv"):
        png = base + ".png"
        doc[pi].get_pixmap(matrix=fitz.Matrix(zoom, zoom), colorspace=fitz.csGRAY).save(png)
        a = ["-l", "jpn_vert", "--psm", "5"] if vert else ["-l", "jpn+eng", "--psm", "3"]
        subprocess.run(["tesseract", png, base] + a + ["tsv"], capture_output=True, timeout=600)
        os.remove(png)
    w, h = doc[pi].rect.width, doc[pi].rect.height
    rows, order = {}, []
    for ln in open(base + ".tsv", encoding="utf-8", errors="ignore").read().splitlines()[1:]:
        c = ln.split("\t")
        if len(c) < 12 or not c[11].strip():
            continue
        k = (c[2], c[3], c[4])
        if k not in rows:
            rows[k] = [int(c[6]) / zoom / w, int(c[7]) / zoom / h, ""]
            order.append(k)
        rows[k][2] += c[11]
    return [tuple(rows[k]) for k in order]


def strip_tokens(pdf, doc, pi, roman):
    """スキャンの問題用紙：番号のならぶ左はしの列だけを切り出して OCR する（全体を読むより番号が正しく読める）。
    [(ページ, 位置, 番号(読めないとき0), 形, 字, 読んだ文字)]"""
    os.makedirs(OCR_DIR, exist_ok=True)
    cj = os.path.join(OCR_DIR, "%s-%02d.strip%s.json" % (os.path.basename(pdf)[:-4], pi + 1, "r" if roman else ""))
    if os.path.exists(cj):
        return [tuple(x) for x in json.load(open(cj))]
    page = doc[pi]
    W, H = page.rect.width, page.rect.height
    ls = ocr_lines(pdf, doc, pi, False)
    xs = sorted(x for x, y, t in ls if len(t) >= 8)
    out = []
    if xs:
        left = xs[len(xs) // 20]
        z = 300 / 72
        png = cj[:-5] + ".png"
        page.get_pixmap(matrix=fitz.Matrix(z, z), clip=fitz.Rect(max(0, left - 0.03) * W, 0, (left + 0.085) * W, H),
                        colorspace=fitz.csGRAY).save(png)
        jobs = [("r", "eng", "()ivx")] if roman else [("p", "eng", "()0123456789"), ("q", "jpn", "問0123456789")]
        for st, lang, wl in jobs:
            got = []
            for psm in ("6", "11"):
                tsv = subprocess.run(["tesseract", png, "-", "-l", lang, "--psm", psm, "-c", "tessedit_char_whitelist=" + wl, "tsv"],
                                     capture_output=True, text=True, timeout=300).stdout
                words = []
                for ln in tsv.splitlines()[1:]:
                    c = ln.split("\t")
                    if len(c) >= 12 and c[11].strip():
                        words.append((int(c[7]) / z / H, int(c[6]), c[11].strip()))
                for k, (y, x, t) in enumerate(words):
                    n, ok = 0, False
                    if st == "p":
                        m = re.match(r"^\(?(\d{0,2})\)", t) or re.match(r"^\((\d{1,2})$", t)
                        if m and (t[0] == "(" or m.group(1)):
                            ok = True
                            n = int(m.group(1)) if m.group(1) and int(m.group(1)) <= 20 and t[0] == "(" else 0
                    elif st == "r":
                        m = re.match(r"^\(([ivx]{1,5})\)?", t) or re.match(r"^([ivx]{1,5})\)$", t)
                        if m:
                            ok = True
                            n = ROM.index(m.group(1)) + 1 if m.group(1) in ROM else 0
                    else:
                        if t.startswith("問"):
                            ok = True
                            d = re.sub(r"\D", "", t) or "".join(w[2] for w in words if abs(w[0] - y) < 0.006 and w[2].isdigit() and w[1] > x)
                            n = int(d) if d and int(d) <= 15 else 0
                    if ok:
                        # その高さに、左はしから始まる行があること（わくの線などを番号と読んだものを除く）
                        near = [(lx, lt) for lx, ly, lt in ls if abs(ly - y) <= 0.012 and lx <= left + 0.085]
                        if not near:
                            continue
                        head = re.sub(r"^[\[\]|｜_\s]+", "", min(near)[1].translate(Z2H))
                        if st == "p" and not re.match(r"^[(（]|^[0-9]{1,2}[)）]", head):
                            continue                 # その行が ( で始まっていない（大問の番号・注 など）
                        if st == "q" and not re.search(r"[問間門閏]", head[:3]):
                            continue
                        got.append([y, n])
            got.sort()
            keep = []
            for y, n in got:                         # 2通りの読み方をまとめる（同じ行は番号の読めたほう）
                if keep and y - keep[-1][0] < 0.006:
                    if n and not keep[-1][1]:
                        keep[-1][1] = n
                    continue
                keep.append([y, n])
            for y, n in keep:
                lab = ("(%d)" % n if st == "p" else "問%d" % n if st == "q" else "(%s)" % ROM[n - 1]) if n else ""
                out.append((pi + 1, round(max(0.0, y - 0.008), 4), n, st, lab, ""))
        os.remove(png)
    out.sort()
    json.dump(out, open(cj, "w"))
    return out


# ---------------------------------------------------------------- 問題：印を上から順にひろう

HEAD_OCR = re.compile(r"^[\[［【〔(（]?\s*([1-9]|[一二三四五六七八九]|[" + BIGROM + r"]|[A-H]|[IV]{1,3})\s*[\]］】〕)）]")


def q_tokens(pdf, doc, scan):
    """[(ページ, 位置, 番号, 形, 字, 行の文字)] を読む順に。縦書き・国語のスキャンは位置 0（ページの上）"""
    b = os.path.basename(pdf)
    roman = "seichi" in b and "sugaku" in b
    out = []
    for pi, page in enumerate(doc):
        if scan:
            vert = "kokugo" in b
            ls = ocr_lines(pdf, doc, pi, vert)
            if vert:
                for x, y, t in ls:
                    for m in TOK.finditer(t.translate(Z2H)):
                        n, st, lab = tok(m)
                        if st == "q":
                            out.append((pi + 1, 0.0, n, st, lab, t[:30]))
                continue
            got = list(strip_tokens(pdf, doc, pi, roman))
            if not roman:
                # ページ全体の OCR の行の先頭もゆるく読む：「(①メグが」「2)文中の」「問3 下線部」
                xs = sorted(x for x, y, t in ls if len(t) >= 8)
                left = xs[len(xs) // 20] if xs else 0
                for x, y, t in ls:
                    if x > left + 0.12:
                        continue
                    t2 = re.sub(r"^[\[\]|｜_\s]+", "", t.translate(Z2H))
                    yy = round(max(0.0, y - 0.008), 4)
                    m = re.match(r"^[(（]\s*([0-9]{1,2}|[①-⑳])", t2) or re.match(r"^([0-9]{1,2})[)）]", t2)
                    if m:
                        v = m.group(1)
                        n = int(v) if v.isascii() else "①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳".index(v) + 1
                        if n <= 20:
                            got.append((pi + 1, yy, n, "p", "(%d)" % n, t[:30]))
                        continue
                    m = re.match(r"^[問間門]\s*([0-9]{1,2})(?![0-9])", t2)
                    if m and int(m.group(1)) <= 15:
                        got.append((pi + 1, yy, int(m.group(1)), "q", "問%s" % m.group(1), t[:30]))
                got.sort(key=lambda r: (r[1], -r[2]))
                keep = []
                for r in got:                       # 同じ行は1つに（番号の読めたほう）
                    k = next((i for i, q in enumerate(keep) if q[3] == r[3] and abs(q[1] - r[1]) < 0.012), None)
                    if k is None:
                        keep.append(r)
                    elif r[2] and not keep[k][2]:
                        keep[k] = r
                got = sorted(keep, key=lambda r: r[1])
            out += got
        else:
            for key, yf, t, xr, size, vert, sp in M.page_lines(page):
                if "学習空間" in t or not (vert or xr < 0.2):
                    continue
                m = TOK.match(re.sub(r"^[【〔\[]\s*", "", t.strip()).replace("No. ", "No."))
                if m:
                    n, st, lab = tok(m)
                    if len(TOK.findall(t)) >= 2 and st == "p" and not vert and len(t) < 14:
                        continue
                    out.append((pi + 1, 0.0 if vert else round(yf, 4), n, st, lab, t[:30]))
    return out


def align(tokens, S, pmap):
    """問題の印の列を、解説から決めた「大問ごとの小問」S = [(大問, [(小問, 字, 形)])] に当てはめる"""
    order = [d for d, items in S if items]
    info = {d: items for d, items in S}
    res = {}                       # (大問, 小問) -> (ページ, 位置)
    di, s = -1, 0
    i = 0
    while i < len(tokens):
        p, y, n, st, lab, t = tokens[i]
        i += 1
        cap = pmap[p - 1] if pmap and p - 1 < len(pmap) and pmap[p - 1] else 99
        cur = order[di] if di >= 0 else None
        want_st = info[cur][0][2] if cur is not None else None
        nmax = len(info[cur]) if cur is not None else 0
        if cur is not None and st == want_st and n and s < n <= min(nmax, s + 3):
            # 次の番号（2つまで読めなくても進む）。ただし先にもっと自然な続きがあるときは見送る
            if n > s + 1 and any(tk[3] == want_st and tk[2] == s + 1 for tk in tokens[i:i + 6]):
                continue
            s = n
            res[(cur, s)] = (p, y)
            continue
        if cur is not None and st == want_st and n == 0 and s < nmax and not any(
                tk[3] == want_st and tk[2] == s + 1 for tk in tokens[i:i + 3]):
            s += 1                 # 番号が読めなかった ( ) は次の番号とみなす
            res[(cur, s)] = (p, y)
            continue
        # 次の大問の 1
        if di + 1 < len(order) and n == 1:
            nd = order[di + 1]
            if st == info[nd][0][2] and nd <= cap and (cur is None or s >= max(1, nmax - 2)):
                di, s = di + 1, 1
                res[(nd, 1)] = (p, y)
    return res


def lcs_align(tokens, S, pmap, strict=False):
    """スキャン用：読めた印の列と、解説の小問の列のいちばん長い共通部分で当てはめる。
    pmap（各ページでいちばん後ろの大問）があれば、そのページにない大問には当てない"""
    F = [(d, s) for d, items in S for s, lab, st in items]
    lo_cap = {}
    if pmap:
        hi = 0
        for i, c in enumerate(pmap):
            lo_cap[i + 1] = (hi, c) if c else None
            if c:
                hi = max(hi, c)
    sty = {d: (items[0][2] if items else "") for d, items in S}
    def w(t, f):
        p, y, n, st, lab, txt = t
        if strict and st != "r" and sty.get(f[0]) in ("p", "q") and st != sty[f[0]]:
            return 0                   # 解説と同じ形の印（(1) か 問1 か）だけ
        if pmap:
            r = lo_cap.get(p)
            if r is None or not (max(1, r[0]) <= f[0] <= r[1]):
                return 0
        if n == f[1]:
            return 10
        # 番号の読めなかった印・ローマ数字（読みまちがいが多い）は、順番で当てはめる
        return 7 if (n == 0 or st == "r") else 0
    n, m = len(tokens), len(F)
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        for j in range(m - 1, -1, -1):
            v = max(dp[i + 1][j], dp[i][j + 1])
            ww = w(tokens[i], F[j])
            if ww:
                v = max(v, dp[i + 1][j + 1] + ww)
            dp[i][j] = v
    res, i, j = {}, 0, 0
    while i < n and j < m:
        ww = w(tokens[i], F[j])
        if ww and dp[i][j] == dp[i + 1][j + 1] + ww:
            res[F[j]] = (tokens[i][0], tokens[i][1], tokens[i][3])
            i, j = i + 1, j + 1
        elif dp[i][j] == dp[i][j + 1]:
            j += 1
        else:
            i += 1
    # 1つの大問の中では同じ形の印（(1) か 問1 か）だけを使う
    for d, items in S:
        sts = [res[(d, x[0])][2] for x in items if (d, x[0]) in res]
        if not sts:
            continue
        main = max(set(sts), key=sts.count)
        for x in items:
            k = (d, x[0])
            if k in res:
                if res[k][2] != main:
                    del res[k]
                else:
                    lab = "(%d)" % x[0] if main == "p" else "問%d" % x[0] if main == "q" else ""
                    res[k] = (res[k][0], res[k][1], lab)
    return res


def find_head(pdf, doc, d, lo, hi):
    """スキャンの問題用紙：大問 d の見出し（[3]・[C]・Ⅲ・3 次の… など）を lo〜hi の間でさがす"""
    want = {str(d), "ABCDEFGH"[d - 1] if d <= 8 else "", BIGROM[d - 1] if d <= 9 else "", "I" * d if d <= 3 else "IV" if d == 4 else "V" if d == 5 else ""}
    want.discard("")
    for pn in range(lo[0], hi[0] + 1):
        if pn < 1 or pn > len(doc):
            continue
        ls = ocr_lines(pdf, doc, pn - 1, False)
        xs = sorted(x for x, y, t in ls if len(t) >= 8)
        left = xs[len(xs) // 10] if xs else 0
        for x, y, t in ls:
            pos = (pn, round(max(0.0, y - 0.01), 4))
            if pos <= lo or pos >= hi or x > left + 0.05:
                continue
            t2 = t.translate(Z2H).strip()
            m = re.match(r"^[\[［【〔|]\s*([0-9A-HIVⅠ-Ⅸ]{1,3})\s*[\]］】〕|]", t2) or re.match(r"^([0-9Ⅰ-Ⅸ])\s*[.．]?\s*(?=次の|以下の|つぎの|下の|右の)", t2)
            if m and m.group(1) in want:
                return pos
    return None


def q_nav(pdf, doc, scan, S, cur):
    b = os.path.basename(pdf)
    pmap = cur.get("pages")
    toks = q_tokens(pdf, doc, scan)
    vert = "kokugo" in b
    total = sum(len(items) for d, items in S)
    if not scan:
        res = {k: (v[0], v[1], "") for k, v in align(toks, S, pmap).items()}
        if total and len(res) < 0.6 * total:
            scan = True                      # 文字はあるが番号が読めない → OCR で読む
            toks = q_tokens(pdf, doc, True)
    if scan:
        # 解説と同じ形の印だけで当てはめ、半分も読めない大問だけ、形を問わない当てはめを使う
        # （解説は「問1」、問題用紙は「(1)」の学校がある）
        ra, rb = lcs_align(toks, S, pmap, True), lcs_align(toks, S, pmap)
        res = {}
        for d, items in S:
            a = {k: v for k, v in ra.items() if k[0] == d}
            bb = {k: v for k, v in rb.items() if k[0] == d}
            res.update(a if len(a) >= len(bb) or len(a) >= 0.5 * len(items) else bb)
    # 大問の始まり：今ある marks（小問0）・pages から。前後の小問とくいちがうときは直す
    start = {}
    for m in cur.get("marks") or []:
        if not m[3] and m[2] not in start:
            start[m[2]] = (m[0], 0.0 if vert else m[1])
    if not scan and not vert:
        for m in M.build(pdf, "q", pmap) or []:
            if not m[3] and m[2] not in start:
                start[m[2]] = (m[0], m[1])
    if pmap:
        for i, d in enumerate(pmap):
            if d and d not in start:
                lo = max([0] + [x for x in pmap[:i] if x])
                for dd in range(lo + 1, d + 1):
                    start.setdefault(dd, (i + 1, 0.0))
    nav, warn = [], []
    prev_end = (1, 0.0)
    firsts = {}
    for d, items in S:
        got = [res[(d, s)][:2] for s, lab, st in items if (d, s) in res]
        if got:
            firsts[d] = got[0]
    for d, items in S:
        first = firsts.get(d)
        nxt = min([firsts[x] for x in firsts if x > d] or [(len(doc) + 1, 0.0)])
        st0 = start.get(d)
        if st0 and (st0 < prev_end or (first and st0 > first) or st0 >= nxt):
            st0 = None if (scan and not vert) or st0[0] != prev_end[0] else prev_end
        if not st0 and scan and not vert:
            st0 = find_head(pdf, doc, d, prev_end, first or nxt)
        if not st0 and scan and not vert and pmap:
            # 見出しが読めない：pages から大問の始まるページを決める
            pg0 = next((i + 1 for i, c in enumerate(pmap) if c and c >= d), 0)
            if pg0 and (not first or pg0 < first[0]):
                st0 = (pg0, 0.0) if pg0 > prev_end[0] else prev_end
                if pg0 == prev_end[0]:
                    warn.append("大問%d の始まりは前の番号の所" % d)
        if not st0:
            pg = start.get(d, (0,))[0]
            if first and first[0] > prev_end[0]:
                st0 = (first[0], 0.0)              # 前の大問より後のページ → そのページの上
            elif first and items and items[0][2] in ("p", "r") and not vert:
                st0 = first                        # 数学など：大問の文のすぐ下に (1)
            elif pg > prev_end[0] and (not first or pg <= first[0]):
                st0 = (pg, 0.0)
            else:
                st0 = prev_end                     # 前の大問の最後の番号の所（少し上に出る）
                warn.append("大問%d の始まりは前の番号の所" % d)
        nav.append([st0[0], st0[1], d, 0, ""])
        last = None
        miss = []
        for k, (s, lab, st) in enumerate(items):
            if (d, s) in res:
                last = res[(d, s)][:2]
                lab = res[(d, s)][2] or lab
            else:
                miss.append(lab)
            at = last
            if at is None:
                # まだ1つも読めていない：縦書きは次に読めた番号のページ、横書きは大問の始まり
                later = [res[(d, s2)][:2] for s2, l2, st2 in items[k + 1:] if (d, s2) in res]
                at = later[0] if (vert and later) else st0
            nav.append([at[0], at[1], d, s, lab])
        if miss:
            warn.append("大問%d %s は近くの番号の所" % (d, "".join(miss)))
        prev_end = max([prev_end, st0] + ([last] if last else []))
    # 解説のない大問（国語の作文など）：pages にあれば大問のボタンだけ足す
    have = {m[2] for m in nav}
    for i, d in enumerate(pmap or []):
        if d and d not in have and d > max(have or [0]):
            have.add(d)
            nav.append([i + 1, 0.0, d, 0, ""])
    return nav, warn


# ---------------------------------------------------------------- まとめ

def structure(navs):
    """解説・やさしい解説の nav から、大問ごとの小問 [(大問, [(小問, 字, 形)])]。小問のいちばん多い解説を使う"""
    best = {}
    for nav in navs:
        by = collections.OrderedDict()
        for m in nav:
            by.setdefault(m[2], [])
            if m[3]:
                lab = m[4] or "(%d)" % m[3]
                st = "q" if lab.startswith("問") and not lab.startswith("問題") else "n" if lab.startswith("No") else "p"
                by[m[2]].append((m[3], lab, st))
        for d, items in list(by.items()):
            if items and all(re.match(r"^(\(\d+\))+$|^問\d+$|^No\.\d+$", x[1]) for x in items):
                have = {x[0] for x in items}
                st = items[0][2]
                for n in range(1 if min(have) <= 3 else min(have), max(have) + 1):   # 通し番号（(13)〜(17)）は途中だけ
                    if n not in have:
                        items.append((n, "(%d)" % n if st == "p" else "問%d" % n if st == "q" else "No.%d" % n, st))
                items = sorted((x[0], re.sub(r"^(\(\d+\))\(\d+\)$", r"\1", x[1]), x[2]) for x in items)
                by[d] = items
        for d, items in by.items():
            if len(items) == 1:
                items = []                 # 小問が1つだけの大問（英作文など）は大問のボタンだけ
            if d not in best or len(items) > len(best[d]):
                best[d] = items
    return [(d, best[d]) for d in sorted(best)]


def check(nav):
    """順番のおかしい所を知らせる"""
    w = []
    pos = [(m[0], m[1]) for m in nav]
    if pos != sorted(pos):
        w.append("位置の順がおかしい")
    ds = [m[2] for m in nav if not m[3]]
    if ds != sorted(ds):
        w.append("大問の順がおかしい")
    by = collections.OrderedDict()
    for m in nav:
        by.setdefault(m[2], [])
        if m[3]:
            by[m[2]].append(m[3])
    for d, ss in by.items():
        if ss and ss != list(range(1, len(ss) + 1)) and not all(b > a for a, b in zip(ss, ss[1:])):
            w.append("大問%d の番号 %s" % (d, ss))
    return w


def apply_fix(b, nav, fix):
    f = fix.get(b)
    if not f:
        return nav
    if "all" in f:
        return [list(x) for x in f["all"]]
    for d, rows in f.items():
        d = int(d)
        rest = [m for m in nav if m[2] != d]
        new = [[r[0], r[1], d, r[2], r[3] if len(r) > 3 else ""] for r in rows]
        nav = sorted(rest + new, key=lambda m: (m[2], m[3] > 0, m[3]))
    return nav


def summ(nav):
    by = collections.OrderedDict()
    for m in nav:
        by.setdefault(m[2], 0)
        if m[3]:
            by[m[2]] += 1
    return " ".join("%d:%d" % (d, n) for d, n in by.items())


def draw_check(pdf, out):
    """ページ画像に nav の線を引いた一覧（目で確かめる用）"""
    from PIL import Image, ImageDraw
    nav = load_json(pdf).get("nav") or []
    doc = fitz.open(pdf)
    pages = sorted({m[0] for m in nav})
    ims = []
    for pn in pages:
        p = doc[pn - 1]
        z = 520 / p.rect.width
        pix = p.get_pixmap(matrix=fitz.Matrix(z, z))
        im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
        dr = ImageDraw.Draw(im)
        for m in nav:
            if m[0] != pn:
                continue
            y = int(m[1] * im.height)
            col = (220, 0, 0) if m[3] else (0, 90, 220)
            dr.line([(0, y), (im.width, y)], fill=col, width=2)
            dr.rectangle([im.width - 120, y, im.width, y + 16], fill=col)
            dr.text((im.width - 116, y + 2), "D%d-%s %s" % (m[2], m[3], (m[4] or "").encode("ascii", "replace").decode()), fill=(255, 255, 255))
        dr.text((4, 4), "p%d" % pn, fill=(0, 0, 0))
        ims.append(im)
    if not ims:
        print("nav なし")
        return
    cols = min(4, len(ims))
    w = max(i.width for i in ims)
    h = max(i.height for i in ims)
    sheet = Image.new("RGB", (w * cols, h * -(-len(ims) // cols)), "white")
    for i, im in enumerate(ims):
        sheet.paste(im, ((i % cols) * w, (i // cols) * h))
    sheet.save(out)
    print(out, len(ims), "ページ")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    dry = "--dry" in sys.argv
    if "--check" in sys.argv:
        draw_check(os.path.join(MAT, os.path.basename(args[0])), args[1])
        return
    allp = targets()
    if args:
        keys = {M.group_key(a) for a in args}
        allp = [p for p in allp if M.group_key(p) in keys]
    fix = json.load(open(FIX, encoding="utf-8")) if os.path.exists(FIX) else {}
    groups = collections.OrderedDict()
    for p in allp:
        groups.setdefault(M.group_key(p), []).append(p)
    for g, ps in groups.items():
        navs, docs, curs, scans = {}, {}, {}, {}
        for p in ps:
            docs[p] = fitz.open(p)
            curs[p] = load_json(p)
            scans[p] = is_scan(docs[p])
            if kind_of(os.path.basename(p)) == "q":
                # 問題：文字が下の1行だけのスキャン、縦書きの国語（1字ずつの文字）は OCR で読む
                scans[p] = sum(len(x.get_text()) for x in docs[p]) < 150 * len(docs[p]) or "kokugo" in os.path.basename(p)
        for p in ps:                                   # 解説・やさしい解説
            b = os.path.basename(p)
            if kind_of(b) != "q" and (not scans[p] or "all" in fix.get(b, {})):
                navs[p] = apply_fix(b, [] if scans[p] else text_nav(p, docs[p], kind_of(b), curs[p]), fix)
        for p in navs:                                 # 見出しの読めなかった大問は、pages からページの上に足す
            have = {m[2] for m in navs[p]}
            rom = any(m[4].startswith("大問") for m in navs[p] if not m[3])
            for i, d in enumerate(curs[p].get("pages") or []):
                if d and d not in have and have and "all" not in fix.get(os.path.basename(p), {}):
                    have.add(d)
                    navs[p].append([i + 1, 0.0, d, 0, "大問" + BIGROM[d - 1] if rom and d <= 9 else ""])
            navs[p].sort(key=lambda m: (m[0], m[1], m[2], m[3]))
        S = structure([navs[p] for p in navs])
        warns = {}
        for p in ps:
            b = os.path.basename(p)
            if p in navs:
                continue
            if kind_of(b) == "q" and S:
                navs[p], warns[p] = q_nav(p, docs[p], scans[p], S, curs[p])
            else:
                # 文字のない解説（原本の解答・解説など）：大問だけ（pages から）
                navs[p] = []
                seen = set()
                for i, d in enumerate(curs[p].get("pages") or []):
                    if d and d not in seen:
                        seen.add(d)
                        navs[p].append([i + 1, 0.0, d, 0, ""])
                for m in curs[p].get("marks") or []:
                    if not m[3] and m[2] not in seen:
                        seen.add(m[2])
                        navs[p].append([m[0], m[1], m[2], 0, ""])
                navs[p].sort(key=lambda m: (m[0], m[1]))
            navs[p] = apply_fix(b, navs[p], fix)
        for p in ps:
            b = os.path.basename(p)
            nav = navs[p]
            labs = [m[4] for m in nav if m[3] and m[4]]
            toi = sum(1 for x in labs if x.startswith("問")) > len(labs) / 2
            for m in nav:                              # 字の読めなかった番号は、そのPDFで多い形にそろえる
                if m[3] and not m[4]:
                    m[4] = ("問%d" if toi else "(%d)") % m[3]
            w = (warns.get(p) or []) + check(nav)
            if kind_of(b) != "q" and S and not scans[p]:
                mine = dict(structure([nav]))
                for d, items in S:
                    if len(mine.get(d, [])) != len(items):
                        w.append("大問%d の小問 %d（ほかの解説は %d）" % (d, len(mine.get(d, [])), len(items)))
            if b in fix:
                w = [x for x in w if "all" not in fix[b] and not any(("大問%s " % d) in x or ("大問%s の" % d) in x for d in fix[b])]
            print("△" if w else "○", kind_of(b), "S" if scans[p] else "T", b.ljust(46), summ(nav), ("  ← " + "／".join(w)) if w else "")
            if dry:
                continue
            js = p[:-4] + ".daimon.json"
            data = curs[p]
            if len(nav) >= 2:
                data["nav"] = nav
            else:
                data.pop("nav", None)
            if data:
                with open(js, "w", encoding="utf-8") as f:
                    json.dump(data, f, ensure_ascii=False, separators=(",", ":"))


if __name__ == "__main__":
    main()
