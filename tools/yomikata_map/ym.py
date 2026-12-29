# -*- coding: utf-8 -*-
"""読み方マップ（長文は設問が先）の部品。
問題用紙PDFの上に「読む順番・じっくり読む所（薄い黄色）・とばす所（うすくする）」を重ねる。
使い方は README.md。 pip install pymupdf fonttools ／ BIZ UDPゴシック（FONTDIR）"""
import os
import re
import pymupdf

FD = os.environ.get("FONTDIR", "/home/claude/fonts")
FR = pymupdf.Font(fontfile=FD + "/BIZUDPGothic-Regular.ttf")
FB = pymupdf.Font(fontfile=FD + "/BIZUDPGothic-Bold.ttf")
ARCH = pymupdf.Archive(FD)
CSS = ("@font-face{font-family:biz;src:url(BIZUDPGothic-Regular.ttf);}"
       "@font-face{font-family:biz;font-weight:bold;src:url(BIZUDPGothic-Bold.ttf);}"
       "*{font-family:biz;} b{font-weight:bold;} p{margin:0;} .r{color:#C00000;font-weight:bold;}"
       ".g{color:#2E7D32;font-weight:bold;} .o{color:#C07000;font-weight:bold;} .n{color:#1F4E79;font-weight:bold;}"
       ".y{background-color:#FFF6B3;} .s{color:#9a9a9a;}")


def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


NAVY, RED, GREEN, ORANGE = rgb("1F4E79"), rgb("C00000"), rgb("2E7D32"), rgb("C07000")
YEL = (1.0, 0.91, 0.0)          # 薄い黄色（不透明度 0.30 でぬる）
WHITE, GRAY, INK = (1, 1, 1), rgb("8a8f98"), rgb("222222")
PALE = rgb("EEF4FA")
QCOL = {1: "1565C0", 2: "2E7D32", 3: "E65100", 4: "6A1B9A", 5: "AD1457", 6: "00838F", 7: "5D4037"}
NOTE = "学習空間 深谷上柴教室 教材用（入試問題の著作権は出題者および各原著作者に帰属します）　無断転載・複製・配布を禁じます"


def qc(q):
    return rgb(QCOL.get(q, "444444"))


TR = str.maketrans({"’": "'", "‘": "'", "“": '"', "”": '"', "／": "/"})


def nz(s):
    return re.sub(r"[\s*＊]", "", s).translate(TR)


class Src:
    """問題用紙PDF。文字の位置から言葉をさがす（回転ページは回転をなくしてから）。"""

    def __init__(self, path, minsize=8, sort_h=False):
        self.sort_h = sort_h          # 横書き：文字を「上の行から・左から」の順にならべ直す
        self.doc = pymupdf.open(path)
        for p in self.doc:
            if p.rotation:
                p.remove_rotation()
        self.minsize = minsize
        self._c = {}

    def chars(self, pi):
        if pi not in self._c:
            s, rs = [], []
            for b in self.doc[pi].get_text("rawdict")["blocks"]:
                for ln in b.get("lines", []):
                    for sp in ln["spans"]:
                        if sp["size"] < self.minsize:
                            continue
                        for c in sp["chars"]:
                            if c["c"].strip() and c["c"] not in "*＊" and ord(c["c"][0]) >= 32:
                                s.append(c["c"][0].translate(TR))
                                rs.append(pymupdf.Rect(c["bbox"]))
            if self.sort_h and rs:
                order = sorted(range(len(rs)), key=lambda i: (rs[i].y0 + rs[i].y1) / 2)
                lines = []
                for i in order:
                    yc = (rs[i].y0 + rs[i].y1) / 2
                    if lines and abs(yc - lines[-1][0]) < 4.5:
                        lines[-1][1].append(i)
                    else:
                        lines.append([yc, [i]])
                seq = [i for _, ln in lines for i in sorted(ln, key=lambda i: rs[i].x0)]
                s, rs = [s[i] for i in seq], [rs[i] for i in seq]
            self._c[pi] = ("".join(s), rs)
        return self._c[pi]

    def find(self, pi, phrase, nth=0, start=0):
        s, _ = self.chars(pi)
        ph = nz(phrase)
        k = start - 1
        for _i in range(nth + 1):
            k = s.find(ph, k + 1)
            if k < 0:
                raise SystemExit("× 見つからない: p%d「%s」(%d)" % (pi + 1, phrase, nth))
        return k, k + len(ph)

    def span(self, pi, a, b=None, nth=0):
        """a から b の終わりまで（b なし＝a だけ）。"""
        if isinstance(a, tuple):
            a, nth = a
        if isinstance(b, int):
            nth, b = b, None
        i0, i1 = self.find(pi, a, nth)
        if b:
            _, i1 = self.find(pi, b, 0, i0)
        return i0, i1

    def lines(self, pi, i0, i1, vertical=False):
        """文字 i0..i1 を、行（縦書きは列）ごとの四角にまとめる。"""
        _, rs = self.chars(pi)
        out = []
        for r in rs[i0:i1]:
            if out:
                p = out[-1]
                same = abs((r.x0 + r.x1) - (p.x0 + p.x1)) < 6 if vertical else abs((r.y0 + r.y1) / 2 - (p.y0 + p.y1) / 2) < 5
                near = (r.y0 - p.y1 < 14 and r.y0 >= p.y0 - 2) if vertical else (r.x0 - p.x1 < 40 and r.x0 >= p.x0 - 2)
                if same and near:
                    out[-1] = p | r
                    continue
            out.append(pymupdf.Rect(r))
        m = getattr(self, "vmerge", 0)                         # 縦書きのOCR：同じ列なのに細かく分かれた四角をまとめる（傍線の線で字の位置がずれる問題用紙）
        if vertical and m and len(out) > 1:
            res = []
            for r in out:
                for k, p in enumerate(res):
                    if abs((r.x0 + r.x1) - (p.x0 + p.x1)) < 2 * m and r.y0 - p.y1 < 24 and p.y0 - r.y1 < 24:
                        res[k] = p | r
                        break
                else:
                    res.append(pymupdf.Rect(r))
            out = res
        return out


class Sheet:
    def __init__(self, land=False):
        self.doc = pymupdf.open()
        self.land = land
        self.W, self.H = (841.89, 595.28) if land else (595.28, 841.89)
        self.pg = None

    def new(self):
        self.pg = self.doc.new_page(width=self.W, height=self.H)
        return self.pg

    # ---- 文字 ----
    def t(self, x, y, text, size=9, color=INK, bold=True, anchor="l"):
        f = FB if bold else FR
        w = f.text_length(text, size)
        if anchor == "c":
            x -= w / 2
        elif anchor == "r":
            x -= w
        tw = pymupdf.TextWriter(self.pg.rect)
        tw.append((x, y), text, font=f, fontsize=size)
        tw.write_text(self.pg, color=color)
        return w

    def box(self, rect, html, size=9, color="#222", lh=1.32, align="left", low=0.72):
        h = "<div style='font-size:%spt;color:%s;line-height:%s;text-align:%s'>%s</div>" % (size, color, lh, align, html)
        spare, sc = self.pg.insert_htmlbox(pymupdf.Rect(rect), h, css=CSS, archive=ARCH, scale_low=low)
        if spare < 0:
            print("  ⚠ 文字が入らない:", re.sub("<[^>]+>", "", html)[:30])
        elif sc < 0.999:
            print("  △ 縮小 %.2f: %s" % (sc, re.sub("<[^>]+>", "", html)[:24]))
        return spare

    # ---- 図形 ----
    def rect(self, r, fill=None, color=None, width=0.8, radius=None, op=1, sop=1, dashes=None, under=False):
        self.pg.draw_rect(pymupdf.Rect(r), color=color, fill=fill, width=width, radius=radius,
                          fill_opacity=op, stroke_opacity=sop, dashes=dashes, overlay=not under)

    def measure(self, w, html, size=9, lh=1.32):
        """幅 w に入れたときの高さ（かかずに測る）。"""
        d = pymupdf.open(); pg = d.new_page(width=w + 2, height=2000)
        h = "<div style='font-size:%spt;line-height:%s'>%s</div>" % (size, lh, html)
        spare, _ = pg.insert_htmlbox(pymupdf.Rect(0, 0, w, 2000), h, css=CSS, archive=ARCH, scale_low=1)
        return 2000 - spare

    def para(self, x, y, w, html, size=9, color="#222", lh=1.32):
        """(x,y) から幅 w でかく。使った高さを返す。"""
        h = self.measure(w, html, size, lh)
        self.box((x, y, x + w, y + h + 2), html, size, color, lh, low=1)
        return h

    def card(self, x, y, w, n, title, html, col, size=8.4, bg=None, rows=None):
        """手順カード：番号の丸＋見出し＋本文（rows=[(札の字, 色, html)]）。下の y を返す。"""
        y0 = y
        self.badge(x + 11, y + 12, n, col, r=8.5)
        th = self.para(x + 23, y + 4.5, w - 27, "<b>%s</b>" % title, 9.6, "#1F4E79", 1.2)
        y += max(th + 7, 24)
        if html:
            y += self.para(x + 6, y, w - 12, html, size) + 3
        for lab, c, h in rows or []:
            cw = self.chip(x + 5, y + 1.2, lab, c, size=7.2, padx=2.4)
            y += self.para(x + 5 + cw + 3, y, w - 13 - cw, h, size - 0.3, lh=1.28) + 3.5
        y += 2
        self.rect((x, y0, x + w, y), fill=bg or PALE, color=col, width=1.1, radius=0.06, under=True)
        return y + 6

    def line(self, p, q, color=INK, width=1, dashes=None):
        self.pg.draw_line(p, q, color=color, width=width, dashes=dashes)

    def arrow(self, p, q, color=NAVY, width=1.6, head=5):
        import math
        self.pg.draw_line(p, q, color=color, width=width)
        a = math.atan2(q[1] - p[1], q[0] - p[0])
        pts = [q, (q[0] - head * math.cos(a - 0.45), q[1] - head * math.sin(a - 0.45)),
               (q[0] - head * math.cos(a + 0.45), q[1] - head * math.sin(a + 0.45))]
        self.pg.draw_polyline(pts + [q], color=color, fill=color, width=0.5)

    def chip(self, x, y, text, col, size=7, padx=2.6, h=None, fg=WHITE, anchor="l"):
        """色つきの札。x,y は左上。幅を返す。"""
        w = FB.text_length(text, size) + padx * 2
        h = h or size + 3.2
        if anchor == "r":
            x -= w
        elif anchor == "c":
            x -= w / 2
        self.rect((x, y, x + w, y + h), fill=col, radius=0.28)
        self.t(x + padx, y + h / 2 + size * 0.36, text, size, fg)
        return w

    def badge(self, cx, cy, n, col=RED, r=8, size=None):
        self.pg.draw_circle((cx, cy), r, color=WHITE, fill=col, width=1)
        size = size or r * 1.35
        self.t(cx, cy + size * 0.36, str(n), size, WHITE, anchor="c")

    def header(self, kyoka, title, time=None, sub=None):
        W = self.W
        self.rect((0, 0, W, 34), fill=NAVY)
        w = self.chip(10, 8, kyoka, WHITE, size=10, padx=6, h=18, fg=NAVY)
        self.t(10 + w + 10, 23, title, 13.5, WHITE)
        if sub:
            x = 10 + w + 10 + FB.text_length(title, 13.5) + 12
            self.t(x, 22.5, sub, 9, rgb("CFE0F0"), bold=False)
        if time:
            self.chip(W - 10, 8, "目安 " + time, rgb("FFD54F"), size=10, padx=7, h=18, fg=rgb("5A3D00"), anchor="r")

    def footer(self, n, note=True):
        if note:
            self.t(self.W / 2, self.H - 6, NOTE, 5.2, GRAY, bold=False, anchor="c")
        self.t(self.W / 2, self.H - 14, "− %d −" % n, 9, INK, bold=False, anchor="c")

    def save(self, path):
        self.doc.subset_fonts()
        self.doc.save(path, garbage=4, deflate=True, clean=True)
        print("→", path, len(self.doc), "ページ")


# ================= 問題用紙を貼って、色を重ねる =================
class Map:
    """1ページぶんの問題用紙を rect の中に貼る。src 座標 → 紙の座標。"""

    def __init__(self, S, src, pi, clip, x0, y0, scale, vertical=False):
        self.S, self.src, self.pi, self.v = S, src, pi, vertical
        self.clip, self.x0, self.y0, self.s = pymupdf.Rect(clip), x0, y0, scale
        self.area = pymupdf.Rect(x0, y0, x0 + self.clip.width * scale, y0 + self.clip.height * scale)
        self.top = getattr(src, "image_only", False)   # 画像のページは、黄色を上から薄くぬる
        self.under = []      # 先にぬる黄色
        self.over = []       # 貼ったあとにかく物（関数）
        self.nread = 0

    def X(self, x):
        return self.x0 + (x - self.clip.x0) * self.s

    def Y(self, y):
        return self.y0 + (y - self.clip.y0) * self.s

    def R(self, r, pad=0):
        return pymupdf.Rect(self.X(r.x0) - pad, self.Y(r.y0) - pad, self.X(r.x1) + pad, self.Y(r.y1) + pad)

    def lines(self, i0, i1):
        """行ごとの四角（貼った範囲の外にある文字＝OCRのごみ などは入れない）。"""
        out = [self.R(r) for r in self.src.lines(self.pi, i0, i1, self.v)]
        out = [r for r in out if r.width > 1.5 or r.height > 1.5] or out          # OCR の点のごみは入れない
        return [r for r in out if self.area.contains(pymupdf.Point((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2))] or out[:1]

    def paste(self):
        S = self.S
        if not self.top:
            for r in self.under:
                S.rect(r, fill=YEL, op=0.30)
        S.pg.show_pdf_page(self.area, self.src.doc, self.pi, clip=self.clip)
        if self.top:
            for r in self.under:
                S.rect(r, fill=YEL, op=0.26)
        for m in getattr(self, "mask", []):                     # 問題用紙のスタンプなどをかくす
            S.rect(self.R(pymupdf.Rect(m)) & self.area, fill=WHITE)
        for f in self.over:
            f()
        S.rect(self.area, color=rgb("B8C4D0"), width=0.6)

    def yellow(self, i0, i1):
        ls = self.lines(i0, i1)
        for r in ls:
            self.under.append(r + (-1.2, -0.6, 1.2, 0.6) if not self.v else r + (-0.8, -1, 0.8, 1))
        self.nread += i1 - i0
        return ls

    def veil(self, i0, i1, op=0.74):
        ls = self.lines(i0, i1)
        S = self.S
        for r in ls:
            rr = r + (-1.5, -1.2, 1.5, 1.2)
            self.over.append(lambda rr=rr: S.rect(rr, fill=WHITE, op=op))

    def ring(self, i0, i1, col=RED, width=1.0):
        S = self.S
        for r in self.lines(i0, i1):
            rr = r + (-2.2, -1.2, 2.2, 1.2) if not self.v else r + (-1.2, -2.2, 1.2, 2.2)
            self.over.append(lambda rr=rr: S.pg.draw_oval(rr, color=col, width=width))

    def frame(self, i0, i1, col=RED, width=1.0):
        S = self.S
        for r in self.lines(i0, i1):
            rr = r + (-1.3, -1.3, 1.3, 1.3)
            self.over.append(lambda rr=rr: S.rect(rr, color=col, width=width, radius=0.15))


class OcrSrc(Src):
    """画像だけの問題用紙：tesseract の hOCR（300dpi）から文字の位置を取る。言葉はあいまい一致（0.6以上）でもさがす。"""
    image_only = True

    def __init__(self, path, hocr_dir, dpi=300):
        self.doc = pymupdf.open(path)
        self.dir, self.k = hocr_dir, 72 / dpi
        self._c = {}

    def chars(self, pi):
        if pi in self._c:
            return self._c[pi]
        from html.parser import HTMLParser
        fn = "%s/p%d.hocr" % (self.dir, pi)
        words = []

        class P(HTMLParser):
            cur, inc = None, False

            def handle_starttag(s, tag, a):
                a = dict(a)
                c = a.get("class", "")
                if c == "ocrx_word":
                    m = re.search(r"bbox (\d+) (\d+) (\d+) (\d+)", a.get("title", ""))
                    s.cur = [tuple(map(int, m.groups())), []]
                    words.append(s.cur)
                elif c == "ocrx_cinfo":
                    s.inc = True

            def handle_endtag(s, tag):
                s.inc = False

            def handle_data(s, d):
                if s.inc and s.cur is not None and d.strip():
                    s.cur[1].append(d.strip())
        if os.path.exists(fn):
            P().feed(open(fn, encoding="utf-8").read())
        st, rs = [], []
        for (x0, y0, x1, y1), cs in words:
            cs = list("".join(cs))
            n = len(cs)
            if not n:
                continue
            vert = (y1 - y0) >= (x1 - x0) * 0.9
            for i, c in enumerate(cs):
                r = pymupdf.Rect(x0, y0 + (y1 - y0) * i / n, x1, y0 + (y1 - y0) * (i + 1) / n) if vert else \
                    pymupdf.Rect(x0 + (x1 - x0) * i / n, y0, x0 + (x1 - x0) * (i + 1) / n, y1)
                st.append(c)
                rs.append(r * self.k)
        self._c[pi] = ("".join(st), rs)
        return self._c[pi]

    def fuzzy(self, pi, phrase, start=0):
        """いちばん似ている所 (一致率, i0, i1)。"""
        import difflib
        s, _ = self.chars(pi)
        ph = nz(phrase)
        best = None
        n = len(ph)
        sm = difflib.SequenceMatcher(None, autojunk=False)
        sm.set_seq2(ph)
        for k in range(start, max(start + 1, len(s) - n + 1)):
            if not (set(s[k:k + n]) & set(ph)):
                continue
            for dn in (0, -1, 1, -2, 2):
                w = s[k:k + n + dn]
                if not w:
                    continue
                sm.set_seq1(w)
                r = sm.ratio()
                if best is None or r > best[0]:
                    best = (r, k, k + n + dn)
        return best

    def find(self, pi, phrase, nth=0, start=0):
        s, _ = self.chars(pi)
        ph = nz(phrase)
        k, hits = start - 1, []
        while True:
            k = s.find(ph, k + 1)
            if k < 0:
                break
            hits.append(k)
        if len(hits) > nth:
            return hits[nth], hits[nth] + len(ph)
        best = self.fuzzy(pi, phrase, start)
        if best and best[0] >= 0.6:
            if best[0] < 0.8:
                print("  △ あいまい一致 %.2f p%d「%s」→「%s」" % (best[0], pi + 1, phrase[:16], s[best[1]:best[2]][:16]))
            return best[1], best[2]
        raise SystemExit("× 見つからない: p%d「%s」" % (pi + 1, phrase))


def write_daimon(out, pages):
    """読み方マップの .daimon.json（問題⇔解説⇔読み方で同じ大問・小問のページへ飛ぶ用）。
    pages=[(大問, [そのページに出る問…], [設問の番号があるページなら その問…])]（表紙のあとから）。設問の番号があるページを先に使う。"""
    import json
    pages = [(p[0], list(p[1]), list(p[2]) if len(p) > 2 and p[2] else []) for p in pages]
    home = {}
    for n, (dai, qs, lab) in enumerate(pages, 2):
        for q in lab:
            home.setdefault((dai, q), n)
    for n, (dai, qs, lab) in enumerate(pages, 2):
        for q in qs:
            home.setdefault((dai, q), n)
    pg, marks, nav, first = [0], [], [], set()
    for n, (dai, qs, lab) in enumerate(pages, 2):
        pg.append(dai)
        if dai not in first:
            first.add(dai)
            marks.append([n, 0, dai, 0])
            nav.append([n, 0, dai, 0, ""])
        new = sorted(q for (d2, q), h in home.items() if d2 == dai and h == n)
        for q in new:
            marks.append([n, 0, dai, q])
        if new:
            lab = "問%d" % new[0] if len(new) == 1 else ("問%d・%d" % tuple(new) if len(new) == 2 else "問%d〜%d" % (new[0], new[-1]))
            nav.append([n, 0, dai, new[0], lab])
    json.dump({"keep": True, "pages": pg, "marks": marks, "nav": nav},
              open(out.replace(".pdf", ".daimon.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
