# -*- coding: utf-8 -*-
"""本文読みとりガイド（Unit 1冊）を Part ごとの PDF に分ける。
使い方：python3 mkguide.py [2-nh-u5 ...]  → public/materials/english-honbun-2-nh-u5-1-sp.pdf など
もとのガイドの枠（1文ごとの箱・並べかえの型カード）を切り取って、すき間なくならべ直す（中身は変えない）。
題名の帯と、終わりの「この Part の連語・単語」の表だけ新しく組む（語は本文チェッカーと同じデータ）。"""
import html, os, re, subprocess, sys, tempfile
import pymupdf
import model, mkdrill, parts

HERE = os.path.dirname(os.path.abspath(__file__))
MAT = os.path.join(HERE, "..", "..", "public", "materials")
E = html.escape
W, H, TOP, BOTTOM = 255.118, 453.543, 14, 434     # もとのガイドと同じ大きさ（スマホ用）
# 並べかえの型カードを入れる Part の番号（自動で決まらないものだけ）
PAT = {"1-nh-u9": {1: [1]}, "2-nh-u5": {4: [1], 6: [3]}, "2-hwg-u5": {3: [5]}, "2-hwg-u6": {5: [1]}}
JS = """const pp=require(process.cwd()+"/node_modules/puppeteer-core");(async()=>{const b=await pp.launch({executablePath:"/usr/bin/google-chrome",args:["--no-sandbox","--disable-gpu","--allow-file-access-from-files"]});
const p=await b.newPage();await p.goto("file://"+process.argv[2],{waitUntil:"networkidle0"});await p.evaluate(()=>document.fonts.ready);await p.pdf({path:process.argv[3],printBackground:true,preferCSSPageSize:true});await b.close();})();"""
CSS = """@page{size:255.118pt 1200pt;margin:0}*{box-sizing:border-box}html{-webkit-print-color-adjust:exact;font-family:"Inter","Noto Sans CJK JP",sans-serif;color:#1b1b1b}
body{margin:0}.pg{width:255.118pt;padding:14pt 17pt 0;break-after:page}.b{break-inside:avoid}
.t1{background:#1f4e8c;color:#fff;font-weight:700;font-size:8pt;padding:2pt 5pt}.t2{background:#2f6db5;color:#fff;font-weight:700;font-size:11.5pt;line-height:1.35;padding:3pt 5pt 4pt}
.t3{border:1pt solid #2f6db5;border-top:0;color:#1f4e8c;font-size:7.5pt;padding:3pt 5pt}
.h{border-left:4pt solid #2f6db5;background:#edf2fa;font-weight:700;font-size:9.5pt;padding:3pt 7pt}
table{border-collapse:collapse;width:100%}td{border:.6pt solid #c4cede;padding:2.2pt 4pt;font-size:8pt;line-height:1.35;vertical-align:middle}
td.e{width:36%;font-weight:700}td.k{width:28%;font-size:6.8pt;color:#555}td.m{color:#d6336c;font-weight:700}td.c{background:#edf2fa;font-weight:700;font-size:7.5pt}
.no{display:none}"""


def is_(c, *v):
    return bool(c) and all(abs(a - b) < .02 for a, b in zip(c, v))


def blocks(p):
    """ページの中の、よこ幅いっぱいの枠（上から順）→ [(y0, y1, 種類)]。種類：head＝Part の見出し、pat＝型カード、sec＝大きな見出し、box＝基本文・1文ごとの箱"""
    raw = {}
    for d in p.get_drawings():
        r = d["rect"]
        if r.x0 < 19 and r.x1 > 234 and r.height > 8:
            k = (round(r.y0), round(r.y1))
            c = d.get("fill") or d.get("color")
            kind = "head" if is_(c, .18, .43, .71) else "pat" if is_(c, .56, .69, .86) else "sec" if is_(c, .93, .95, .98) else "box"
            raw.setdefault(k, [r.y0, r.y1, set()])[2].add(kind)
    out = []
    for y0, y1, ks in sorted(raw.values(), key=lambda v: (v[0], -v[1])):
        if out and y0 < out[-1][1] - 1.5:      # 中の枠・同じ枠
            out[-1][2] |= ks
            out[-1][1] = max(out[-1][1], y1)
            continue
        out.append([y0, y1, set(ks)])
    res = []
    for y0, y1, ks in out:
        res.append((y0, y1, "sec" if "sec" in ks else "head" if "head" in ks else "pat" if "pat" in ks else "box"))
    return res


def scan(pdf):
    """もとのガイド → 凡例の場所、型カード [(ページ, y0, y1)]、Part ごとの枠"""
    pats, prt, legend, mode = [], [], None, "head"
    for i, p in enumerate(pdf):
        for y0, y1, k in blocks(p):
            t = " ".join(p.get_textbox(pymupdf.Rect(0, y0, W, y1)).split())
            if k == "sec":
                mode = "tbl" if "まとめ" in t else "pat"
                continue
            if mode == "tbl":
                break
            if k == "head" and mode != "head":
                mode = "body"
                prt.append([])
            if mode == "pat" and k == "pat":
                pats.append((i, y0, y1))
            elif mode == "body":
                prt[-1].append((i, y0, y1, k))
        if mode == "tbl":
            break
    p = pdf[0]
    a = p.search_for("That")[0].y0
    b = p.search_for("使い方")[0].y0
    small = [d["rect"] for d in p.get_drawings() if a - 8 < d["rect"].y0 and d["rect"].y1 < b - 1 and d["rect"].width > 80]
    legend = (0, min(r.y0 for r in small) - 1, max(r.y1 for r in small) + 1)
    return legend, pats, prt


def pat_parts(D, key):
    cs, res = parts.codes(D), []
    for i, q in enumerate(D["patterns"]):
        full = model.norm(" ".join(c[0] for c in q["chunks"]))
        hit = [c for P, c in cs if any(full in model.norm(t) for t in [s["en"] for s in P["sens"]] + [x["en"] for x in P["kihon"]])] or \
              [c for P, c in cs if any(full == model.norm(" ".join(z[0] for z in x["chunks"])) for x in P["narabe"])]
        hit = PAT.get(key, {}).get(i + 1, hit)
        assert hit, (key, i + 1, q["title"])
        res.append(hit)
    return res


def pieces(D, J):
    """新しく組む部品（題名・見出し・表の1行ずつ）の PDF。[Part ごとに [(ページ, y0, y1)]…]"""
    body = ""
    for P, c in parts.codes(D):
        rows = [w for w in J["words"] if P["n"] in w["p"] and w["t"] != "文法"]
        b = ['<div class="t1">中%d 英語　%s</div><div class="t2">%s　本文 読みとりガイド</div><div class="t3">%s　教科書%s<br>%s</div>' % (
                D["grade"], E(D["book"]), E(parts.unit_code(D, c)), E(P["name"]), E(P["pg"].rstrip("〜～")), E(P["sub"])),
             '<div class="h">この Part の並べかえの型</div>', '<div class="h">この Part の連語・単語（赤い意味をかくして言えるか確認）</div>']
        for t in ("連語", "単語"):
            ws = [w for w in rows if w["t"] == t]
            for k, w in enumerate([None] + ws if ws else []):
                b.append("<table><tr>" + ('<td class="c">%s</td>' % t if w is None else '<td class="e">%s</td><td class="k">%s</td><td class="m">%s</td>' % (E(w["e"]), E(w["k"]), E(w["m"]))) + "</tr></table>")
        # 部品のまわりに目じるし（あとで切り取る）
        body += '<div class="pg">' + "".join('<div class="b" style="margin-bottom:12pt">%s</div>' % x for x in b) + "</div>"
    td = tempfile.mkdtemp()
    hp, op, js = (os.path.join(td, x) for x in ("a.html", "a.pdf", "a.js"))
    open(hp, "w", encoding="utf-8").write("<!doctype html><meta charset=utf-8><style>%s</style>%s" % (CSS, body))
    open(js, "w").write(JS)
    subprocess.check_call(["node", js, hp, op], cwd="/home/claude/build")
    pdf = pymupdf.open(op)
    out = []
    for i in range(len(parts.codes(D))):
        ys = sorted((d["rect"].y0, d["rect"].y1) for d in pdf[i].get_drawings())
        g = []
        for y0, y1 in ys:
            if g and y0 < g[-1][1] + 6:
                g[-1][1] = max(g[-1][1], y1)
            else:
                g.append([y0, y1])
        out.append([(i, a, b) for a, b in g])
    return pdf, out


def make(key):
    D, J, _ = mkdrill.build(key)
    src = pymupdf.open(os.path.join(MAT, "english-honbun-%s-sp.pdf" % key))
    legend, pats, prt = scan(src)
    cs = parts.codes(D)
    assert len(pats) == len(D["patterns"]) and len(prt) == len(cs), (key, len(pats), len(D["patterns"]), len(prt), len(cs))
    pp = pat_parts(D, key)
    new, pcs = pieces(D, J)
    for n, (P, c) in enumerate(cs):
        T = pcs[n]
        rows = [w for w in J["words"] if P["n"] in w["p"] and w["t"] != "文法"]
        want = 3 + len(rows) + len({w["t"] for w in rows})
        assert len(T) == want, (key, c, len(T), want)
        flow = []          # (もとのPDF, ページ, y0, y1, 前のすき間, 次と離さない)
        def add(s, b, gap, keep=False):
            flow.append((s, b[0], b[1], b[2], gap, keep))
        add(new, T[0], 0); add(src, legend, 5)
        mine = [pats[i] for i in range(len(pats)) if c in pp[i]]
        if mine:
            add(new, T[1], 7, True)
            for b in mine:
                add(src, b, 5)
        prev = None
        for b in prt[n]:
            head = b[3] == "head"
            joined = prev is not None and prev[0] == b[0] and abs(prev[2] - b[1]) < 1.5      # もとも、くっついている箱
            nxt_pink = head
            add(src, b[:3], 8 if head else (0 if joined else 3), nxt_pink)
            prev = b
        add(new, T[2], 9, True)
        for i, b in enumerate(T[3:]):
            add(new, b, 5 if i == 0 else 0, i == 0)
        out = pymupdf.open()
        page, y = None, 0
        for i, (s, pi, y0, y1, gap, keep) in enumerate(flow):
            h = y1 - y0
            need, j = h, i
            while flow[j][5] and j + 1 < len(flow):
                j += 1
                need += flow[j][4] + flow[j][3] - flow[j][2]
            if page is None or y + gap + min(need, BOTTOM - TOP) > BOTTOM:
                page, y, gap = out.new_page(width=W, height=H), TOP, 0
            y += gap
            m = .6
            page.show_pdf_page(pymupdf.Rect(0, y - m, W, y + h + m), s, pi, clip=pymupdf.Rect(0, y0 - m, W, y1 + m))
            assert y + h <= BOTTOM + 3, (key, c, y + h)
            y += h
        N = len(out)
        for i, p in enumerate(out):
            t = "%s　%d / %d" % (parts.unit_code(D, c), i + 1, N)
            p.insert_textbox(pymupdf.Rect(0, H - 15, W, H - 3), t.replace("　", "   "), fontsize=6, fontname="helv", color=(.45, .45, .45), align=1)
        out.set_metadata({"title": "%s %s 本文 読みとりガイド" % (D["book"], parts.unit_code(D, c))})
        f = os.path.join(MAT, "english-honbun-%s-%d-sp.pdf" % (key, c))
        out.save(f, garbage=4, deflate=True)
        print(os.path.basename(f), N, "ページ 型", len(mine), "枠", len(prt[n]), "文", len(P["sens"]), "語", len(rows), os.path.getsize(f) // 1024, "KB")


if __name__ == "__main__":
    for k in sys.argv[1:] or model.KEYS:
        make(k)
