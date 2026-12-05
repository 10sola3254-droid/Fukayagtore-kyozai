# -*- coding: utf-8 -*-
"""元ファイルがない（PDFしかない）教材を、PDFの文字を1行ずつ直接書きかえて直す。

extract_fields(doc)  … ページごとに「1行＝1つの修正欄」を取り出す。色・太さがちがう部分は <s1>…</s1> の目印で囲む。
apply_edits(pdf_in, pdf_out, edits) … 修正（page・r・o・n）を書きこむ。
    1. 元の行を探す（同じページ・同じ位置・同じ文字）
    2. その行の文字だけを消す（図・線・背景は残す。ほかの行が1文字でも変わったらやめる）
    3. 新しい文字を同じ位置・同じ大きさ・同じ色で書く。もとのフォントに全部の文字があればそのフォント、
       なければ BIZ UDPゴシック／明朝。行に入りきらないときは 80% まで文字を小さくする（それでも無理ならやめる）。
    4. 書いたあと、そのページの文字を読み直して、直した行が新しい文になっていること・ほかの行が変わっていないことを確かめる。
"""
import os, re
import pymupdf

FONTDIR = os.path.expanduser("~/.fonts")
FALLBACK = {  # (明朝?, 太字?) → ファイル
    (False, False): "BIZUDPGothic-Regular.ttf", (False, True): "BIZUDPGothic-Bold.ttf",
    (True, False): "BIZUDPMincho-Regular.ttf", (True, True): "BIZUDPMincho-Bold.ttf",
}
TAGRE = re.compile(r"<(/?)s(\d+)>")


def _style(sp):
    bold = bool(sp["flags"] & 16) or bool(re.search(r"bold|black|heavy|-w[6-9]|demi", sp["font"], re.I))
    return (sp["font"], round(sp["size"], 1), sp["color"], bold)


def lines_of(page):
    """ページの行を上から順に返す。各行: dict(bbox, spans, text(目印つき), plain, styles, dir, block)"""
    d = page.get_text("dict", flags=pymupdf.TEXT_PRESERVE_WHITESPACE | pymupdf.TEXT_MEDIABOX_CLIP)
    out = []
    for bi, b in enumerate(d["blocks"]):
        if b.get("type") != 0: continue
        for ln in b["lines"]:
            sps = [s for s in ln["spans"] if s["text"] != ""]
            if not sps: continue
            plain = "".join(s["text"] for s in sps)
            if not plain.strip(): continue
            cnt = {}
            for s in sps: cnt[_style(s)] = cnt.get(_style(s), 0) + len(s["text"].strip())
            dom = max(cnt, key=cnt.get)
            styles = [dom]
            parts = []  # (style番号, 文字)
            for s in sps:
                k = _style(s)
                if not s["text"].strip() and parts:  # 空白だけの部分は前の文字と同じあつかい
                    parts[-1] = (parts[-1][0], parts[-1][1] + s["text"]); continue
                if k not in styles: styles.append(k)
                i = styles.index(k)
                if parts and parts[-1][0] == i: parts[-1] = (i, parts[-1][1] + s["text"])
                else: parts.append((i, s["text"]))
            if parts and parts[0][0] != 0 and not parts[0][1].strip(): parts[0] = (0, parts[0][1])
            text = "".join(t if i == 0 else f"<s{i}>{t}</s{i}>" for i, t in parts)
            out.append(dict(bbox=pymupdf.Rect(ln["bbox"]), spans=sps, text=text, plain=plain, styles=styles,
                            dir=ln["dir"], block=bi, parts=parts, origin=sps[0]["origin"]))
    return out


CTRL = re.compile(r"[\x00-\x08\x0b-\x1f\x7f]")


def norm(s):
    return re.sub(r"\s+", "", CTRL.sub("", TAGRE.sub("", s)))


def editable(page, ln):
    if page.rotation: return False, "ページが回転している"
    if abs(ln["dir"][1]) > 0.01 or ln["dir"][0] < 0: return False, "縦書き・ななめの文字"
    if any(s["font"].startswith("Type3") for s in ln["spans"]): return False, "特殊なフォント"
    return True, ""


def extract_fields(doc, mid):
    """修正画面のデータ（ページごとのリスト）を作る。"""
    pages = []
    for pno, page in enumerate(doc):
        W, H = page.rect.width, page.rect.height
        lns = lines_of(page)
        lns.sort(key=lambda l: (l["block"], l["bbox"].y0, l["bbox"].x0))
        fs, heads = [], {}
        for ln in lns:
            b = ln["block"]
            if b not in heads: heads[b] = norm(ln["text"])[:18] + ("…" if len(norm(ln["text"])) > 18 else "")
            ok, why = editable(page, ln)
            size = ln["styles"][0][1]
            k = "見出し" if size >= 13.5 else ("小さい文字" if size <= 7 else "")
            r = ln["bbox"]
            fs.append(dict(id=f"{mid}:p{pno + 1}:{round(r.x0, 1)}:{round(r.y0, 1)}", o=ln["text"], k=k,
                           g=heads[b], ok=ok, why=why,
                           r=[round(r.x0 / W, 4), round(r.y0 / H, 4), round(r.x1 / W, 4), round(r.y1 / H, 4)],
                           bb=[round(r.x0, 1), round(r.y0, 1), round(r.x1, 1), round(r.y1, 1)]))
        pages.append(fs)
    return pages


# ---------------------------------------------------------------- 書きこみ
_fontcache = {}


def _orig_font(doc, page, fontname):
    """ページで使われているフォントのうち、名前が fontname のもの（埋めこみ）を pymupdf.Font で返す。"""
    key = (id(doc), page.number, fontname)
    if key in _fontcache: return _fontcache[key]
    f = None
    for xref, ext, typ, base, name, enc, *_ in page.get_fonts(full=True):
        b = base.split("+", 1)[-1]
        if b == fontname or base == fontname:
            try:
                nm, ext2, _t, buf = doc.extract_font(xref)
                if buf and ext2 in ("ttf", "otf", "cff", "pfa", "pfb"):
                    f = pymupdf.Font(fontbuffer=buf)
            except Exception:
                f = None
            if f: break
    _fontcache[key] = f
    return f


def _fallback(style):
    name, size, color, bold = style
    mincho = bool(re.search(r"mincho|明朝|serif|times|century|ms-?p?mincho|ryumin|ipam", name, re.I))
    path = os.path.join(FONTDIR, FALLBACK[(mincho, bold)])
    if path not in _fontcache: _fontcache[path] = (pymupdf.Font(fontfile=path), path)
    return _fontcache[path]


def parse_parts(n, nstyles):
    """「…<s1>…</s1>…」を [(style番号, 文字)] に分ける。目印がこわれていたら None。"""
    parts, pos, cur = [], 0, 0
    for m in TAGRE.finditer(n):
        if m.start() > pos: parts.append((cur, n[pos:m.start()]))
        i = int(m.group(2))
        if m.group(1) == "":
            if cur != 0 or i >= nstyles or i == 0: return None
            cur = i
        else:
            if cur != i: return None
            cur = 0
        pos = m.end()
    if cur != 0: return None
    if pos < len(n): parts.append((cur, n[pos:]))
    return [(i, CTRL.sub("", t)) for i, t in parts if CTRL.sub("", t) != ""]


def _color(c):
    return ((c >> 16 & 255) / 255, (c >> 8 & 255) / 255, (c & 255) / 255)


def _find_line(page, e):
    lns = lines_of(page)
    bb = pymupdf.Rect(e["bb"]) if e.get("bb") else None
    same = [l for l in lns if l["text"] == e["o"]]
    if bb is not None:
        near = [l for l in same if abs(l["bbox"].x0 - bb.x0) < 3 and abs(l["bbox"].y0 - bb.y0) < 3]
        if len(near) == 1: return near[0], lns
    if len(same) == 1: return same[0], lns
    if not same: return None, "元の行が見つからない（すでに直っているか、PDFが変わった）"
    return None, "同じ文字の行が2つ以上あり、どれか決められない"


def apply_one(doc, e):
    """1件の修正をページに書きこむ。成功なら None、失敗なら理由。失敗したときは doc を変えたまま返すので、呼ぶ側で元に戻す。"""
    page = doc[int(e["page"]) - 1]
    ln, lns = _find_line(page, e)
    if ln is None: return lns
    ok, why = editable(page, ln)
    if not ok: return f"この行は自動では書きかえられない（{why}）"
    parts = parse_parts(e["n"], len(ln["styles"]))
    if parts is None: return "色・太字の目印 <s1>…</s1> がこわれている（目印は消さずに中の言葉だけ直してください）"
    if not "".join(t for _, t in parts).strip(): return "空の行にはできない（行を消すときは依頼欄へ）"
    # 使うフォント（もとのフォントに全部の文字があればそれを使う）
    fonts = {}
    for i, st in enumerate(ln["styles"]):
        chars = set("".join(t for j, t in parts if j == i))
        if not chars: continue
        f = _orig_font(doc, page, st[0])
        if f is not None and all(f.has_glyph(ord(c)) or c in " 　" for c in chars):
            fonts[i] = (f, None)
        else:
            fonts[i] = _fallback(st)
    # 幅（右どなりの文字・ページのはしをこえない）
    r = ln["bbox"]
    limit = page.rect.width - 18
    for o in lns:
        if o is ln: continue
        ob = o["bbox"]
        if ob.x0 >= r.x1 - 1 and min(ob.y1, r.y1) - max(ob.y0, r.y0) > 0.3 * r.height:
            limit = min(limit, ob.x0 - 3)
    cy = (r.y0 + r.y1) / 2
    for dr in page.get_drawings():  # 枠・線をこえない
        R = dr["rect"]
        if not (R.y0 - 1 <= cy <= R.y1 + 1): continue
        if R.x0 >= r.x1 - 1: limit = min(limit, R.x0 - 2)  # 右にある線・枠
        elif R.x0 <= r.x0 + 1 and R.x1 >= r.x1 - 0.5 and R.width < page.rect.width * 0.95:
            limit = min(limit, R.x1 - 2)  # 行を囲んでいる枠の右はし
    avail = max(r.width, limit - r.x0)
    width = sum(fonts[i][0].text_length(t, fontsize=ln["styles"][i][1]) for i, t in parts)
    scale = min(1.0, avail / width) if width > 0 else 1.0
    if scale < 0.8: return f"1行に入りきらない（{round(width / r.width * 100)}% の長さ。大きく増やすときは依頼欄へ）"
    before = {id(l): l["text"] for l in lns}
    # 1) その行の文字だけ消す（上下を少しけずった四角で、となりの行にかからないようにする）
    h = r.height
    red = pymupdf.Rect(r.x0 + 0.3, r.y0 + h * 0.28, r.x1 - 0.3, r.y1 - h * 0.28)
    page.add_redact_annot(red, fill=False)
    page.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_NONE,
                          text=pymupdf.PDF_REDACT_TEXT_REMOVE)
    after = lines_of(page)
    rest = [l["text"] for l in after]
    others = [t for l, t in ((l, before[id(l)]) for l in lns) if l is not ln]
    if sorted(rest) != sorted(others): return "近くの文字とかさなっていて、この行だけを消せない（依頼欄へ）"
    # 2) 新しい文字を書く
    x, y = ln["origin"]
    for i, t in parts:
        st = ln["styles"][i]
        f, path = fonts[i]
        size = st[1] * scale
        tw = pymupdf.TextWriter(page.rect)
        _, (x, y) = tw.append((x, y), t, font=f, fontsize=size)
        tw.write_text(page, color=_color(st[2]))
    # 3) 確かめる
    chk = [l["plain"] for l in lines_of(page)]
    want = norm(e["n"])
    if not any(norm(c) == want for c in chk) and want not in norm("".join(chk)):
        return "書いた文字を読み直せなかった（フォントの問題）"
    return None


def apply_edits(pdf_in, pdf_out, edits, page_map=None):
    """edits を順に書きこんで pdf_out に保存する。page_map（このPDFのページ番号 → 修正の page）を渡すと、
    まとめ／A問題などの分けたPDFにも同じ修正を書ける。戻り値: [(edit, err)]"""
    doc = pymupdf.open(pdf_in)
    res = []
    for e in edits:
        pages = [p for p, src in (page_map or {}).items() if src == int(e["page"])] if page_map is not None else [int(e["page"])]
        if not pages:
            continue
        snap = doc.tobytes()
        err = None
        for p in pages:
            err = apply_one(doc, dict(e, page=p))
            if err: break
        if err:
            doc = pymupdf.open("pdf", snap)
        res.append((e, err))
    doc.subset_fonts()
    doc.save(pdf_out, garbage=3, deflate=True)
    return res
