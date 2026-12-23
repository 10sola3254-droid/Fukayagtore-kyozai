#!/usr/bin/env python3
"""学校ワークの単元ごとの問題PDF（左に「解説」ボタンの余白）と位置データ。 SMART_SET=kami2 python3 make_work.py 出力フォルダ [確認画像フォルダ]"""
import sys, json, os
import pymupdf
from marks import W, PRE, work_unit, names
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../public/materials/")
SC, MX, MY = .94, .06, .012
out = sys.argv[1]; chk = sys.argv[2] if len(sys.argv) > 2 else None
for no, title, src, _, pr in W.UNITS:
    new = pymupdf.open(); asp = []
    for f, p in src:
        d = pymupdf.open(M + f); d[p - 1].remove_rotation(); r = d[p - 1].rect; h = 595 * r.height / r.width; asp.append(r.width / r.height)
        g = new.new_page(width=595, height=h)
        if PRE.startswith("work-k2"):          # 国語：暗く写ったページは、紙の色で割って白くする（中身は変えない）
            import numpy as np, cv2
            m = d[p - 1].get_pixmap(dpi=170); a = np.frombuffer(m.samples, np.uint8).reshape(m.height, m.width, m.n)[..., :3]
            if np.median(a) < 185:
                bg = cv2.GaussianBlur(cv2.morphologyEx(cv2.resize(a, None, fx=.125, fy=.125, interpolation=cv2.INTER_AREA), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)), (0, 0), 6); half = len(a) // 2 // 8
                bg = np.maximum(bg, np.minimum(np.median(bg[:half].reshape(-1, 3), 0), 255) * .75)          # 写真の所は明るくしすぎない
                w = np.clip(a.astype(np.float32) / cv2.resize(bg.astype(np.float32), (m.width, m.height)) * 258, 0, 255).astype(np.uint8)
                g.insert_image(pymupdf.Rect(595 * MX, h * MY, 595 * (MX + SC), h * (MY + SC)), stream=cv2.imencode('.jpg', w[..., ::-1], [1, 72])[1].tobytes()); print('白くした', no, p); continue
        g.show_pdf_page(pymupdf.Rect(595 * MX, h * MY, 595 * (MX + SC), h * (MY + SC)), d, p - 1)
    fx = lambda x: round(MX + SC * x / 760, 4)
    fy = lambda p, y: round(MY + SC * y * asp[p - 1] / 760, 4)
    marks, nav, btn, pages = [], [], [], []
    for d, (nm, p, x, y, L) in enumerate(work_unit(no), 1):
        y0 = max(0, round(fy(p, y) - .02, 4)); marks.append([p, y0, d, 0]); nav.append([p, y0, d, 0, nm])
        if not L: btn.append([p, fx(x), fy(p, y), d, 0, nm])
        for c, lb, q, a, b in L:
            m = max(0, round(fy(q, b) - .014, 4)); marks.append([q, m, d, c]); nav.append([q, m, d, c, lb]); btn.append([q, fx(a), fy(q, b), d, c, lb])
    for p in range(1, len(src) + 1): a = [m[2] for m in marks if m[0] == p]; pages.append(a[0] if a else pages[-1] if pages else 1)
    new.set_metadata({"title": f"{getattr(W, 'BOOK', '学校ワーク')} {W.GRADE}{getattr(W, "SUBJ", "数学")} {no} {title} 問題"}); new.save(f"{out}/{PRE}-{no}-mondai.pdf", garbage=4, deflate=True)
    json.dump({"keep": True, "pages": pages, "marks": marks, "nav": nav, "btn": btn}, open(f"{out}/{PRE}-{no}-mondai.daimon.json", "w"), ensure_ascii=False, separators=(",", ":"))
    if chk:
        from PIL import Image, ImageDraw
        for k, g in enumerate(new, 1):
            pm = g.get_pixmap(dpi=70); im = Image.frombytes("RGB", (pm.width, pm.height), pm.samples); dr = ImageDraw.Draw(im)
            for p, x, y, d, c, lb in btn:
                if p == k: X, Y = x * im.width, y * im.height; dr.rectangle([X - 30, Y - 7, X, Y + 7], fill="orange"); dr.text((X - 28, Y - 6), f"{d}-{c}", fill="blue")
            im.save(f"{chk}/{PRE}-{no}-{k}.png")
print("OK", len(W.UNITS))
