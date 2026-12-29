# -*- coding: utf-8 -*-
"""私立（スキャンの問題用紙）の英語 読み方マップ。
  python3 shi.py nousan 2026-1 out.pdf      # 学校のデータ＝sh_<学校>.py
- 問題用紙は画像だけ → ocr_pages.py で OCR（jpn+eng）した語の位置を使う（WSrc）。
- 本文の1文ずつ（くわしい解説のデータの sl(…)）を、OCR の語の列とあいまい一致でてらし合わせる。
- 根拠 [[問:…]] がある文 → 黄色。段落のはじめの文 → ふつうの字。ほか → うすい字。"""
import ast
import difflib
import importlib
import json
import os
import re
import sys

import pymupdf

from ym import Src, Sheet, write_daimon
import eigo
import eigo_auto as EA
from ocr_pages import ocr_page

HERE = os.path.dirname(os.path.abspath(__file__))
CJK = re.compile(r"[\u3040-\u30ff\u4e00-\u9fff]")


class WSrc(Src):
    """OCR した語の位置（ocr/<PDF名>/p<ページ>.json）から文字の位置を作る。下のはしの帯（学校名・ページ）は入れない。"""
    image_only = True

    def __init__(self, path, lang="jpn+eng", psm="6", ymax=0.928, ymin=0.035):
        self.path, self.lang, self.psm, self.ymax, self.ymin = path, lang, psm, ymax, ymin
        self.doc = pymupdf.open(path)
        self._c, self.words = {}, {}

    def chars(self, pi):
        if pi in self._c:
            return self._c[pi]
        d = json.load(open(ocr_page(self.path, pi, self.lang, self.psm, mode=getattr(self, "mode", {}).get(pi, "b")), encoding="utf-8"))
        H = d["h"]
        st, rs, ws = [], [], []
        low = [w for w in d["words"] if w[1] > H * 0.87]
        foot = H * self.ymax
        if low:                                                   # 下の帯「2026○○高校(第1回)(5)」の行から下は入れない
            low.sort(key=lambda w: (w[1] + w[3]) / 2)
            lines = []
            for w in low:
                if lines and (w[1] + w[3]) / 2 - (lines[-1][-1][1] + lines[-1][-1][3]) / 2 < 8:
                    lines[-1].append(w)
                else:
                    lines.append([w])
            for ln in lines:
                last = "".join(w[4] for w in sorted(ln))
                if re.search(r"20\d\d.{0,12}(高|校|回)|高校\(|第\d回\)|回\)\(\d+\)", last):
                    foot = min(foot, min(w[1] for w in ln) - 1)
                    break
        hs = sorted(w[3] - w[1] for w in d["words"] if len(w[4]) > 1)
        mh = hs[len(hs) // 2] if hs else 11
        for x0, y0, x1, y1, t in d["words"]:
            if y0 > foot or y1 < H * self.ymin or (x1 - x0) > 300 and len(t) < 4:
                continue
            if y1 - y0 > mh * 1.45 and (y1 - y0) > 2.2 * (x1 - x0) and not re.search(r"[A-Za-z0-9\u3040-\u30ff\u4e00-\u9fff]{2}", t):
                continue                                           # スキャンのはしの線を読んだ「|」など
            if y1 - y0 > mh * 1.7 and x1 - x0 > (y1 - y0) * 0.5:      # 2行ぶんの高さに読まれた語 → 1行の高さに
                y1 = y0 + mh
            c0 = len(st)
            n = len(t)
            vert = (y1 - y0) > (x1 - x0) * 1.6 and n > 1
            for i, ch in enumerate(t):
                r = pymupdf.Rect(x0, y0 + (y1 - y0) * i / n, x1, y0 + (y1 - y0) * (i + 1) / n) if vert else \
                    pymupdf.Rect(x0 + (x1 - x0) * i / n, y0, x0 + (x1 - x0) * (i + 1) / n, y1)
                st.append(ch)
                rs.append(r)
            ws.append((c0, len(st), t, pymupdf.Rect(x0, y0, x1, y1)))
        self._c[pi] = ("".join(st), rs)
        self.words[pi] = ws
        return self._c[pi]


def norm(w):
    return re.sub(r"[^a-z0-9]", "", w.lower())


def tokens(src, pi, yr=None):
    """英数字のある語だけ（1けたの数字だけの語は並べかえの番号なので入れない）。→ [(語, 文字のはじめ, 終わり)]。yr＝(上, 下)：その高さの中だけ"""
    src.chars(pi)
    out = []
    for c0, c1, t, _r in src.words[pi]:
        if yr and not (yr[0] <= (_r.y0 + _r.y1) / 2 <= yr[1]):
            continue
        n = norm(t)
        if n and not (len(n) == 1 and n.isdigit()):
            out.append((n, c0, c1))
    return out


def read_data(path):
    """くわしい解説の dN.py → (ASK, [(文, {問}, 段落のはじめか)])。r6 と同じ書き方（sl・para・[[問:…]]）。"""
    t = open(path, encoding="utf-8").read()
    t = re.sub(r"<[^>]+>", "", t)
    t = re.sub(r"(?<![A-Za-z_])s\(", "sl(", t)                   # 本庄東：s(…) ＝ sl(…, label="")
    return EA.parse(t)


def align(src, pis, sents, dai, free=False, minr=0.6, yrs=None):
    """文 → (ページ, 文字 i0, i1)。順番にさがす。"""
    tk = {pi: tokens(src, pi, (yrs or {}).get(pi)) for pi in pis}
    found = {pi: [] for pi in pis}
    k, cur = 0, 0
    lost = False                                                   # 根拠の文が読めなかった → 次に見つかる文までの間は、うすくしない
    sm = difflib.SequenceMatcher(None, autojunk=False)
    for text, qs, first in sents:
        V = [norm(x) for x in re.split(r"[\s／/]+", re.sub(r"\{\{|\}\}", "", text))]
        V = [v for v in V if v and not (len(v) == 1 and v.isdigit())]
        if not V:
            continue
        sm.set_seq2(V)
        best = None
        if free:                                                   # 案内文・表：順番どおりでない → 毎回はじめからさがす
            k, cur = 0, 0
        for kk, win in [(k, 70), (k, 260)] + [(x, 400) for x in range(k + 1, len(pis))]:
            T = [x[0] for x in tk[pis[kk]]]
            s0 = cur if kk == k else 0
            for p in range(s0, min(len(T), s0 + win)):
                if T[p] not in V[:3] and T[p][:3] != V[0][:3] and not any(difflib.SequenceMatcher(None, T[p], v).ratio() > 0.74 for v in V[:2]):
                    continue
                for n in range(max(1, len(V) - 2), len(V) + 4):
                    W = T[p:p + n]
                    sm.set_seq1(W)
                    r = sm.ratio()
                    if r < 0.999:                                   # 語の中の読みちがい（OCR）も数える
                        r = max(r, difflib.SequenceMatcher(None, "".join(W), "".join(V)).ratio() - 0.04)
                    r -= 0.0015 * (p - s0)                          # 近い所を優先
                    if best is None or r > best[0]:
                        best = (r, kk, p, p + len(W))
            if best and best[0] >= 0.72:
                break
        if (not best or best[0] < (minr if len(V) > 3 else 0.8)) and k + 1 < len(pis) and not free:
            # ページをまたぐ文：前半＝いまのページの終わり、後半＝次のページのはじめ
            T0, T1 = tk[pis[k]], tk[pis[k + 1]]
            done = False
            for m in range(len(V) - 1, 2, -1):                      # 前半 m 語（本文の下に語注があるページでも合うように、長いほうから）
                if len(V) - m < 1 or not T1:
                    continue
                hit1 = None
                for p in range(cur, min(len(T0), cur + 40)):
                    if T0[p][0] != V[0] and T0[p][0][:3] != V[0][:3]:
                        continue
                    r1 = difflib.SequenceMatcher(None, [x[0] for x in T0[p:p + m]], V[:m]).ratio()
                    if r1 >= 0.8 and len(T0[p:p + m]) >= m - 1:
                        hit1 = p
                        break
                if hit1 is None:
                    continue
                V2 = V[m:]
                r2, n2 = max((difflib.SequenceMatcher(None, [x[0] for x in T1[:n]], V2).ratio(), n) for n in range(max(1, len(V2) - 1), len(V2) + 2))
                if r2 >= 0.6:
                    e1 = min(len(T0), hit1 + m) - 1
                    found[pis[k]].append((T0[hit1][1], T0[e1][2], set(qs), first))
                    found[pis[k + 1]].append((T1[0][1], T1[n2 - 1][2], set(qs), False))
                    k, cur, done = k + 1, n2, True
                    break
            if done:
                continue
        if not best or best[0] < (minr if len(V) > 3 else 0.8):
            print("  %s 大問%s：見つからない文 %s%s" % ("⚠" if qs else "△", dai, text[:60], " ← 根拠の文！問%s（その場所は、うすくしない）" % sorted(qs) if qs else ""))
            lost = lost or bool(qs)
            continue
        r, kk, p0, p1 = best
        if lost and kk == k and p0 > cur and not free:
            found[pis[kk]].append((tk[pis[kk]][cur][1], tk[pis[kk]][p0 - 1][2], set(), True))
        lost = False
        if r < 0.8:
            print("  △ あいまい一致 %.2f「%s」→「%s」" % (r, text[:40], " ".join(x[0] for x in tk[pis[kk]][p0:p1])[:40]))
        k, cur = kk, p1
        T = tk[pis[kk]]
        found[pis[kk]].append((T[p0][1], T[p1 - 1][2], set(qs), first))
    return found


def rows(src, pi):
    """語を行にまとめる → [(行のまん中の y, [語…（左から）])]"""
    src.chars(pi)
    out = []
    for w in sorted(src.words[pi], key=lambda w: (w[3].y0 + w[3].y1) / 2):
        yc = (w[3].y0 + w[3].y1) / 2
        if out and abs(yc - out[-1][0]) < 6:
            out[-1][1].append(w)
        else:
            out.append([yc, [w]])
    for o in out:
        o[1].sort(key=lambda w: w[3].x0)
    return out


def skew(src, pi):
    """スキャンのかたむき（行の dy/dx）。長い行の語のならびから中央値で求める。"""
    ms = []
    for _yc, ws in rows(src, pi):
        ws = [w for w in ws if len(w[2]) > 1]
        if len(ws) < 6 or ws[-1][3].x1 - ws[0][3].x0 < 250:
            continue
        xs = [(w[3].x0 + w[3].x1) / 2 for w in ws]
        ys = [w[3].y1 for w in ws]
        mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
        den = sum((x - mx) ** 2 for x in xs)
        if den:
            ms.append(sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / den)
    ms.sort()
    return ms[len(ms) // 2] if ms else 0.0


LABRE = {"mon": r"[問間門閲]([1-9])(?!\d)", "paren": r"[(（]([1-9])[)）]"}


def ocr_labels(pdf, pi, style="mon"):
    """「問N」を、条件を変えた OCR 4回で読む（1回でも読めればよい）→ {問: (上の y, 左の x)}。ocr/<PDF名>/lab<ページ>.json に保存。"""
    import subprocess
    import tempfile
    fn = os.path.join(HERE, "ocr", os.path.basename(pdf)[:-4], "lab%d%s.json" % (pi, "" if style == "mon" else style))
    if os.path.exists(fn):
        return {int(k): v for k, v in json.load(open(fn)).items()}
    pg = pymupdf.open(pdf)[pi]
    got = {}
    with tempfile.TemporaryDirectory() as td:
        for dpi, psm, lang in ((300, "6", "jpn+eng"), (400, "6", "jpn+eng"), (300, "4", "jpn"), (200, "6", "jpn")):
            png = "%s/%d.png" % (td, dpi)
            if not os.path.exists(png):
                pg.get_pixmap(dpi=dpi, colorspace=pymupdf.csGRAY).save(png)
            subprocess.run(["tesseract", png, td + "/o", "-l", lang, "--psm", psm, "tsv"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            lines = {}
            for ln in open(td + "/o.tsv", encoding="utf-8").read().splitlines()[1:]:
                f = ln.split("\t")
                if len(f) > 11 and f[11].strip():
                    lines.setdefault((f[2], f[3], f[4]), []).append((int(f[6]) * 72 / dpi, int(f[7]) * 72 / dpi, f[11].strip()))
            for l in lines.values():
                l.sort()
                m = re.match(LABRE[style], "".join(w[2] for w in l))
                if m and l[0][0] < pg.rect.width * 0.22:
                    got.setdefault(int(m.group(1)), []).append((round(l[0][1], 1), round(l[0][0], 1)))
    out = {q: sorted(v)[len(v) // 2] for q, v in got.items()}
    os.makedirs(os.path.dirname(fn), exist_ok=True)
    json.dump(out, open(fn, "w"))
    return out


def seq_labels(src, pis, ymins, nask, dai, manual=None, style="mon", ymaxs=None):
    """大問の設問の行 → {ページ: [(問, 文字 i0, i1)]}。
    ① OCR で読めた「問N」（ocr_labels）が元。② 読めなかった番号は、読めた番号と同じ左はしから始まる日本語の行を、順番に当てはめる。"""
    C = []                                                         # (ページの順, y, 番号 or None, pi, 行の語)
    for k, pi in enumerate(pis):
        if ymins.get(pi) is None:                                  # 本文だけのページ
            continue
        rws = rows(src, pi)
        known = {q: v for q, v in ocr_labels(src.path, pi, style).items() if v[0] >= ymins[pi] - 4 and v[0] < (ymaxs or {}).get(pi, 1e9)}
        m = skew(src, pi)
        pts = sorted((y, x) for y, x in known.values())
        if manual and pi in manual:                                # sh_*.py の LAB：{回: {ページ: [(問, y)]}}（読めない番号を手で足す）
            known.update({q: (y, 0) for q, y in manual[pi]})
        if len(pts) >= 2 and pts[-1][0] - pts[0][0] > 80:
            n = len(pts)
            my, mx = sum(p[0] for p in pts) / n, sum(p[1] for p in pts) / n
            b = sum((p[0] - my) * (p[1] - mx) for p in pts) / sum((p[0] - my) ** 2 for p in pts)
            fit = lambda y, mx=mx, b=b, my=my: mx + b * (y - my)
        elif pts:
            fit = lambda y, p=pts[0], m=m: p[1] - m * (y - p[0])
        else:
            fit = None
        used = set()
        for q, (y, x) in known.items():
            best = min(range(len(rws)), key=lambda r: abs(rws[r][0] - (y + 6)))
            used.add(best)
            C.append((k, rws[best][0], q, pi, rws[best][1], (x, y) if x else None))
        if fit:
            for r, (yc, ws) in enumerate(rws):
                if r in used or yc < ymins[pi] or yc > (ymaxs or {}).get(pi, 1e9):
                    continue
                ws2 = [w for w in ws if norm(w[2]) or CJK.search(w[2])]
                txt = "".join(w[2] for w in ws2)
                if style == "paren":                               # (1)(2)…：英語の行でもよい。行のはじめが「(3)」「3)」の形
                    if not re.match(r"[(（\[{]?[0-9A-Za-z][)）\]}]", txt):
                        continue
                elif len(txt) < 8 or len(CJK.findall(txt)) < len(txt) * 0.5:
                    continue
                dx = ws2[0][3].x0 - fit(yc)
                if -18 <= dx <= 6:
                    C.append((k, yc, None, pi, ws2, None))
    C.sort(key=lambda c: (c[0], c[1]))
    out, n, seq = {pi: [] for pi in pis}, 1, []
    for c in C:
        q = c[2]
        if q is None:
            seq.append([n, c, False])
            n += 1
        else:
            while seq and not seq[-1][2] and seq[-1][0] >= q:      # 番号のない行を数えすぎた → 取り消す
                seq.pop()
            if seq and seq[-1][0] >= q:
                print("  ⚠ 大問%s p%d：問%d が順番どおりでない" % (dai, c[3] + 1, q))
                continue
            seq.append([q, c, True])
            n = q + 1
    seq = [s for s in seq if s[0] <= nask]
    got = [s[0] for s in seq]
    if got != list(range(1, nask + 1)):
        print("  ⚠ 大問%s：設問の番号 %s（解説のデータは 問1〜%d）→ 色わくを確かめる" % (dai, got, nask))
    if got != list(range(1, nask + 1)) and style == "paren":       # (1)(2)…は本文の中にも出る → そろわないときは色わくを出さない
        print("    → この大問は、設問の番号の色わくなし")
        return out
    guess = [s[0] for s in seq if not s[2]]
    if guess:
        print("  ・大問%s：行の形から決めた番号 問%s" % (dai, guess))
    for q, c, _k in seq:
        ws = [w for w in c[4] if norm(w[2]) or CJK.search(w[2])] or c[4]
        if os.environ.get("YM_LAB"):
            print("    問%d%s p%d y%d %s" % (q, " " if _k else "*", c[3] + 1, c[1], "".join(w[2] for w in ws)[:22]))
        if c[5]:                                                   # OCR で読めた「問N」の場所そのもの
            r = pymupdf.Rect(c[5][0], c[5][1], c[5][0] + 23, c[5][1] + 12)
        else:
            r = pymupdf.Rect(ws[0][3].x0, ws[0][3].y0, ws[0][3].x0 + 23, max(ws[0][3].y1, ws[0][3].y0 + 11))
        out[c[3]].append((q, r))
    return out


def hint(a, sc):
    n, what, where = a[0], re.sub(r"<[^>]+>", "", a[1]), re.sub(r"<[^>]+>", "", a[2])
    m = re.search(r"下線部?[㋐-㋾①-⑳ア-オA-Za-z]?", what)
    if "並べかえ" in what or "並べ替え" in what or "語順" in what:
        return "%sの<b>1文だけ</b>読む。前後の語とつながる形を考える。" % (m.group(0) if m else "（　）")
    return EA.bold_en(where)


def make_pages(src, d, key):
    djf = d.src(key).replace(".pdf", ".daimon.json")
    dj = json.load(open(djf, encoding="utf-8")) if os.path.exists(djf) else {"pages": []}      # 講師アプリの過去問は pages() で決める
    pages = []
    for dai, meta in (d.dais(key) if hasattr(d, "dais") else d.DAI).items():
        ask, sents = d.read(key, dai) if hasattr(d, "read") else read_data(d.data(key, dai))
        if hasattr(d, "meta"):                                     # 年度ごとに大問の種類がちがう学校
            meta = d.meta(key, dai)
        pis = d.pages(key, dai) if hasattr(d, "pages") else [i for i, x in enumerate(dj["pages"]) if x == dai]
        yrs = {p[0]: (p[1], p[2]) for p in pis if isinstance(p, tuple)}       # ページの一部だけがこの大問（正智）：(ページ, 上, 下)
        pis = [p[0] if isinstance(p, tuple) else p for p in pis]
        free = meta.get("free", False) or getattr(d, "FREE", {}).get((key, dai), False)
        found = align(src, pis, sents, dai, free=free, minr=getattr(d, "MINR", 0.6), yrs=yrs)
        nfound = sum(len(v) for v in found.values())
        if not free and nfound < 0.75 * len([s for s in sents if len(norm(s[0])) > 8]):
            print("  ・大問%s：本文と合った文が少ない（%d／%d）→ うすくしない" % (dai, nfound, len(sents)))
            free = True
        part = 0
        ymins = {}
        for pi in pis:
            _st, _rs = src.chars(pi)
            ymins[pi] = (_rs[max(f[1] for f in found[pi]) - 1].y1 + 3) if found[pi] else (yrs[pi][0] if pi in yrs else 0)
            if meta.get("mid") and found[pi]:                      # 場面ごとに設問がはさまる会話文（公立）：本文の中の設問もさがす
                ymins[pi] = _rs[min(f[0] for f in found[pi])].y0 + 20
        labmap = seq_labels(src, pis, ymins, len(ask), dai, getattr(d, "LAB", {}).get(key), meta.get("lab", "mon"),
                            ymaxs={pi: yrs[pi][1] for pi in yrs})
        for pi in pis:
            st, rs = src.chars(pi)
            H, Wd = src.doc[pi].rect.height, src.doc[pi].rect.width
            fs = sorted(found[pi])
            good = [w for w in src.words[pi] if (norm(w[2]) or CJK.search(w[2])) and len(w[2]) > 1
                    and (pi not in yrs or yrs[pi][0] <= (w[3].y0 + w[3].y1) / 2 <= yrs[pi][1])]
            if not good:
                continue
            xs = sorted(w[3].x0 for w in good)
            left = xs[max(0, len(xs) // 20)] if xs else 40
            right = max((w[3].x1 for w in good), default=Wd - 30)
            top = min((w[3].y0 for w in good), default=40)
            bot = max((w[3].y1 for w in good), default=H - 60)
            if fs:                                                 # 本文の左はし（札をならべる余白の右）
                bx = sorted(r.x0 for r in src.lines(pi, min(f[0] for f in fs), max(f[1] for f in fs)) if r.width > 60)
                if bx:
                    left = min(left, bx[min(2, len(bx) - 1)])
            lx = [x[1].x0 for x in labmap.get(pi, []) if hasattr(x[1], "x0") and x[1].x0 > left - 60]
            if lx:                                                 # 「問N」が本文より左に出ているページ（設問だけのページ）
                left = min(left, min(lx) - 1)
            c = dict(pno=pi, dai=dai, time=meta["time"], sub=meta.get("sub"), mx=left, qfmt=meta.get("qfmt", "問%d"),
                     clip=(max(0, min([left - 40] + [x - 8 for x in xs if x > left - 95])), max(0, top - 10),
                           min(Wd, right + 12), min(H, bot + 9)))   # 左に出た「問N」の札が切れないように
            part += 1
            c["title"] = "読み方マップ　大問%s %s" % (meta.get("label", dai), meta["name"]) + (" %s" % "①②③④⑤"[part - 1] if len(pis) > 1 else "")
            order = []
            b0 = b1 = 0
            if fs:
                b0, b1 = min(f[0] for f in fs), max(f[1] for f in fs)
                c["body"] = ("#", b0, b1)
                c["read"] = [(tuple(sorted(f[2])), "#", f[0], f[1]) for f in fs if f[2]]
                c["keep"] = [("#", f[0], f[1]) for f in fs if f[3] and not f[2]]
                c["keep_t"] = meta.get("keep_t", "段落のはじめの文（話の流れ）")
                if free:                                           # 案内文・表：うすくしない（黄色＝設問で使う所だけ示す）
                    c["keep"] = [("#", b0, b1)]
                    c["keep_t"] = "ほかの所（設問で聞かれたら見る）"
            labs = labmap[pi]
            if meta.get("mid") and fs:
                # 文のないすき間（場面の間）に設問・〔注〕があれば、そこは うすくしない
                def inside(i):
                    return any(a <= i < b for a, b, _q, _f in fs)
                labs = [x for x in labs if not any(rs[a].y0 - 2 <= (x[1].y0 + x[1].y1) / 2 <= rs[b - 1].y1 + 2 and abs(rs[a].y0 - rs[b - 1].y0) < 3 for a, b, _q, _f in fs)]
                nof = []
                for (a0, a1, _q, _f), (n0_, _n1, _q2, _f2) in zip(fs, fs[1:]):
                    if n0_ - a1 > 12 and (any(rs[a1 - 1].y1 - 2 <= x[1].y0 <= rs[n0_].y0 + 2 for x in labs) or "注〕" in st[a1:n0_] or "(注)" in st[a1:n0_]):
                        nof.append(("#", a1, n0_))
                if nof:
                    c["nofade"] = nof
            c["qlab"] = labs
            qnums = [x[0] for x in labs]
            c["qnums"] = qnums
            # 本文の下の語注（日本語がある）
            if fs:
                n1 = next((i for i in range(b1, len(st)) if rs[i].y0 >= labs[0][1].y0 - 4), len(st)) if labs else len(st)
                if pi in yrs:                                      # この大問の高さの中だけ
                    n1 = min(n1, next((i for i in range(b1, len(st)) if rs[i].y0 > yrs[pi][1]), len(st)))
                if len(CJK.findall(st[b1:n1])) >= 2 and n1 - b1 > 4:
                    j = b1
                    while j < n1 and rs[j].y0 < rs[b1 - 1].y1 - 2:      # 本文の最後の行の続きは入れない
                        j += 1
                    if n1 - j > 3:
                        c["notes"] = ("#", j, n1)
                        c["notes_title"] = meta.get("notes_title", "下の語注（日本語）")
                        c["notes_t"] = "<b>日本語だけ</b>見る。話の中身が見えてくる。"
            ev = sorted(set(q for f in fs for q in f[2]))
            show = sorted(set(qnums) | set(ev)) or [a[0] for a in ask]
            c["hints"] = [(a[0], hint(a, d)) for a in ask if a[0] in show]
            order.append("qs")
            if "notes" in c:
                order.append("notes")
            if fs:
                order.append("body")
                c["body_t"] = meta.get("body_t", "札（問1 など）の所で、その問題を解く。")
                if not qnums:
                    c["qs_title"] = "設問を先に見る（次のページ）"
                c["qs_t"] = meta.get("qs_t", "先に<b>ページをめくって</b>設問を見る。さがす言葉に○。") if not qnums else "何を聞かれるかを見て、さがす言葉に○。"
            else:
                c["qs_t"] = meta.get("qonly_t", "本文を読む前に、ここを見る。選択肢は<b>ちがう所</b>に線。")
            c["order"] = order
            c["tip"] = meta.get("tip") if fs else meta.get("tip_q", meta.get("tip"))
            if fs and not c.get("read"):
                c["tip"] = "このページには、設問の答えの根拠がありません。<b>段落のはじめの文</b>で話をつかんだら、次へ進みます。"
            for kk, v in getattr(d, "OV", {}).get((key, pi), {}).items():
                if kk == "hint":
                    c["hints"] = [(q, v.get(q, h)) for q, h in c["hints"]]
                else:
                    c[kk] = v
            pages.append(c)
    return pages


def build(school, key, out):
    d = importlib.import_module("sh_" + school)
    src = WSrc(d.src(key), **getattr(d, "OCR", {}))
    pages = make_pages(src, d, key)
    S = Sheet()
    eigo.cover(S, d.cover(key), 1)
    for n, c in enumerate(pages, 2):
        eigo.eigo_page(S, src, c, n)
    S.save(out)
    write_daimon(out, [(c["dai"], sorted(q for q, _h in c.get("hints", [])), c.get("qnums")) for c in pages])


if __name__ == "__main__":
    build(*sys.argv[1:4])
