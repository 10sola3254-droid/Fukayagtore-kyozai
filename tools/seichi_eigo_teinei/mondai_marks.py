# -*- coding: utf-8 -*-
"""正智深谷 英語の問題用紙（スキャン）の .daimon.json を、小問まで作り直す（2026-12-09）。
大問の四角の文字（A〜H）と、左はしの (1) (2) …、会話文の空所の番号（13〜17 など）を tesseract で読み、
r6data にある「大問と小問の番号の並び」と順に照らして、合うものだけ marks にする。

  python3 mondai_marks.py y2026_1 ../../public/materials/seichi-2026-1-eigo-mondai.pdf

marks = [ページ, 上からの位置, 大問(A=1…), 小問(0=大問の始まり)]。pages は各ページの上の大問。"keep": true を付ける。"""
import sys, os, re, json, subprocess, tempfile, importlib
import pymupdf

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "r6data"))
import shim
sys.modules["sg"] = shim
sys.modules["core"] = shim

LET = "ABCDEFGH"


PH = {}


def words(t):
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"\x02\d+\x03", " ", t)
    return [w for w in re.sub(r"[^A-Za-z' ]", " ", t).lower().split() if len(w) > 1]


def expected(book):
    M = importlib.import_module(book)
    out = []
    for D in M.DAI:
        ns = []
        sents = []
        for pk, pa, kw in shim.pieces(D["head"]):
            if pk == "passage":
                for pk2, pa2, kw2 in shim.pieces(pa[1]):
                    if pk2 == "sl":
                        sents.append(pa2[0])
        for q in D["qs"]:
            k, a, kw = shim.REG[int(shim.MARK.fullmatch(q).group(1))]
            n = a[0]
            ns.append(n)
            ph = None
            for se in sents:
                se2 = re.sub(r"\[\[\d*:?|\]\]", "", se).replace(" / ", " ")
                mm = re.search(r"\(\s*%d\s*\)" % n, se2)
                if mm and n >= 11:
                    ph = words(se2[:mm.start()])[-2:]
            if not ph:
                P = [x for x in shim.pieces(a[2]) if x[0] == "prob"]
                if P:
                    t = re.split(r"<br>", P[0][1][0])
                    t = next((x for x in t if re.search(r"[A-Za-z]{3}", x) and not re.match(r"\s*[①-⑨]", x)), "")
                    ph = words(t)[:4]
            PH[(D["n"], n)] = ph or []
        out.append((D["n"], ns))
    return out


def ocr(pdf):
    d = pymupdf.open(pdf)
    toks = []
    for pi, p in enumerate(d):
        pix = p.get_pixmap(dpi=200)
        with tempfile.TemporaryDirectory() as td:
            img = os.path.join(td, "p.png")
            pix.save(img)
            r = subprocess.run(["tesseract", img, "-", "--psm", "4", "tsv"], capture_output=True, text=True)
        W, H = pix.width, pix.height
        for line in r.stdout.splitlines()[1:]:
            f = line.split("\t")
            if len(f) < 12 or not f[11].strip():
                continue
            x, y, w, h = map(int, f[6:10])
            toks.append((pi + 1, y / H, x / W, f[11].strip(), (int(f[2]), int(f[3]), int(f[4]))))
    return toks


def build(book, pdf):
    exp = expected(book)
    toks = ocr(pdf)
    # 行の先頭の語かどうか
    first = {}
    for t in toks:
        if t[2] < 0.01 or re.fullmatch(r"[|\\/!_.,:;'`~-]+", t[3]):
            continue
        k = (t[0], t[4])
        if k not in first or t[2] < first[k][2]:
            first[k] = t
    # ページごとの左はし（行の先頭の語の x の小さいほう 15%）
    marg = {}
    for pg in {t[0] for t in toks}:
        xs = sorted(t[2] for t in first.values() if t[0] == pg)
        marg[pg] = xs[int(len(xs) * 0.15)] if xs else 0.025
    marks = []
    di = -1          # いまの大問（exp の番号）
    want = []        # いまの大問で、まだ見つけていない小問
    for t in sorted(toks, key=lambda t: (t[0], round(t[1], 3), t[2])):
        page, y, x, s = t[0], t[1], t[2], t[3]
        s = {"(0)": "(10)", "(I0)": "(10)", "(1O)": "(10)", "(l0)": "(10)", "(IO)": "(10)"}.get(s, s)
        is_first = first.get((t[0], t[4])) is t
        # 大問の文字（読みとれなかった大問はとばしてよい）
        core = re.sub(r"[^A-Za-z]", "", s)
        m = None
        if x < marg[page] + 0.013 and is_first and core and core[0] in "ABCDEFGH" and (len(core) == 1 or (len(core) == 2 and s[0] in "[(|{（")) and len(s) <= 4:
            m = re.match(r"(.)", core)
        if m:
            L = [e[0] for e in exp]
            if m.group(1) in L[di + 1:]:
                di = L.index(m.group(1), di + 1)
                want = list(exp[di][1])
                marks.append([page, round(max(y - 0.006, 0), 4), di + 1, 0])
                continue
        # 大問の文字が読めず、次の大問の最初の小問が来たとき
        m2 = re.fullmatch(r"[(（]?(\d{1,2})[)）]", s)
        if di + 1 < len(exp) and ((m2 and x < marg[page] + 0.013 and is_first and int(m2.group(1)) == exp[di + 1][1][0] and int(m2.group(1)) not in want)
                                  or (re.fullmatch(r"[(（\[|]*(\d{2})[)）\]|]*", s) and int(re.sub(r"\D", "", s)) == exp[di + 1][1][0] >= 11 and not want)):
            di += 1
            want = list(exp[di][1])
            marks.append([page, round(max(y - 0.03, 0), 4), di + 1, 0])
        if di < 0 or not want:
            continue
        # 小問 (n)
        m = re.fullmatch(r"[(（]?(\d{1,2})[)）]", s) or re.fullmatch(r"\((\d{1,2})\)?", s)
        if m and x < marg[page] + 0.013 and is_first:
            n = int(m.group(1))
            if n in want:
                want = want[want.index(n) + 1:]
                marks.append([page, round(max(y - 0.006, 0), 4), di + 1, n])
            continue
        # 会話文の空所の番号（13 など。四角の中の数字）
        m = re.fullmatch(r"[(（\[|]*(\d{2})[)）\]|]*", s)
        if m and want and int(m.group(1)) == want[0] and want[0] >= 11:
            n = want.pop(0)
            # 空所は行の途中にあるので、その行の上に合わせる
            marks.append([page, round(max(y - 0.012, 0), 4), di + 1, n])
    # 読めなかった小問は、問題文のはじめの英語（会話文は空所の前の英語）で行をさがす
    lines = {}
    for t in toks:
        lines.setdefault((t[0], t[4]), []).append(t)
    L = []
    for k, ts in lines.items():
        ts.sort(key=lambda t: t[2])
        L.append((k[0], min(t[1] for t in ts), " ".join(t[3] for t in ts).lower()))
    L.sort()
    pos = lambda m: (m[0], m[1])
    for i, (X, ns) in enumerate(exp):
        for n in ns:
            if any(m[2] == i + 1 and m[3] == n for m in marks):
                continue
            ph = PH.get((X, n)) or []
            if len("".join(ph)) < 6:
                continue
            st = [m for m in marks if m[2] == i + 1 and m[3] == 0]
            lo = pos(st[0]) if st else (0, 0)
            prv = [m for m in marks if m[2] == i + 1 and 0 < m[3] < n]
            if prv:
                lo = max(lo, pos(max(prv, key=pos)))
            nxt = [m for m in marks if (m[2] == i + 1 and m[3] > n) or m[2] > i + 1]
            hi = min(map(pos, nxt)) if nxt else (99, 9)
            want_s = " ".join(ph)
            for pg, yy, txt in L:
                if not (lo < (pg, yy) < hi):
                    continue
                tw = re.sub(r"[^a-z]", "", txt)
                if want_s.replace(" ", "") in tw or (len(ph) >= 3 and "".join(ph[:3]) in tw):
                    marks.append([pg, round(max(yy - 0.006, 0), 4), i + 1, n])
                    break
    # まだない小問：同じページの前後の小問のあいだに、等しい間かくで入れる
    for i, (X, ns) in enumerate(exp):
        have = {m[3]: m for m in marks if m[2] == i + 1 and m[3] > 0}
        for j, n in enumerate(ns):
            if n in have:
                continue
            a = next((have[ns[k]] for k in range(j - 1, -1, -1) if ns[k] in have), None)
            b = next((have[ns[k]] for k in range(j + 1, len(ns)) if ns[k] in have), None)
            if a and b and a[0] == b[0]:
                ka, kb = ns.index(a[3]), ns.index(b[3])
                yy = a[1] + (b[1] - a[1]) * (j - ka) / (kb - ka)
                mm = [a[0], round(yy, 4), i + 1, n]
                marks.append(mm)
                have[n] = mm
    marks.sort(key=lambda m: (m[0], m[1], m[2], m[3]))
    npg = max(t[0] for t in toks)
    pages, cur = [], 0
    for p in range(1, npg + 1):
        top = [m for m in marks if m[0] == p and m[3] == 0 and m[1] < 0.5]
        if top:
            cur = top[0][2]
        pages.append(cur)
        later = [m for m in marks if m[0] == p and m[3] == 0]
        if later:
            cur = later[-1][2]
    return pages, marks, exp


if __name__ == "__main__":
    book, pdf = sys.argv[1], sys.argv[2]
    pages, marks, exp = build(book, pdf)
    got = {}
    for m in marks:
        got.setdefault(m[2], []).append(m[3])
    miss = [(LET[i], [n for n in ns if n not in got.get(i + 1, [])]) for i, (L, ns) in enumerate(exp)]
    print(os.path.basename(pdf), pages, "見つからない:", [(a, b) for a, b in miss if b or (0 not in got.get(LET.index(a) + 1, []))])
    jp = pdf[:-4] + ".daimon.json"
    json.dump({"pages": pages, "keep": True, "marks": marks}, open(jp, "w"), ensure_ascii=False)
