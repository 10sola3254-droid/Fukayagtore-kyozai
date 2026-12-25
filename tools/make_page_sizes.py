#!/usr/bin/env python3
"""定期試験対策の「まとめて見る」用：PDFのページ数と大きさの一覧（public/materials/pagesizes.json）を作る。

「まとめて見る」は、見出し（章）の中のPDFを1画面に続けて表示する（app.js renderMatome）。
この一覧にあるPDFは、開いた所の近くだけを読みこむ（ほかの単元は、そこまで動かしたときに読みこむ）。
一覧にないPDFは、はじめに全部読みこんでから表示する（動くが、開くのがおそくなる）。
    → 定期試験対策にPDFを足した・差しかえたら、最後にこれを動かす。

使い方:
    python3 tools/make_page_sizes.py

できるもの:
    public/materials/pagesizes.json = { "ファイル名.pdf": [ページ数, 幅, 高さ],            # 全ページ同じ大きさ
                                        "ファイル名.pdf": [[幅, 高さ], [幅, 高さ], …] }   # ページごとにちがう
    （大きさは pt。画面で見る向き＝回転を入れたあと）
"""
import json
import os
import re

import pymupdf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, "public")


def main():
    mats = json.load(open(os.path.join(PUB, "materials.json"), encoding="utf-8"))
    files = []
    for x in mats:
        u = x.get("URL", "")
        if x.get("教科") != "定期試験対策" or not re.match(r"materials/[^/]+\.pdf$", u):
            continue
        f = u.split("/", 1)[1]
        if f not in files:
            files.append(f)
    out, missing = {}, 0
    for f in sorted(files):
        path = os.path.join(PUB, "materials", f)
        if not os.path.exists(path):
            missing += 1
            continue
        doc = pymupdf.open(path)
        sizes = [[round(p.rect.width, 1), round(p.rect.height, 1)] for p in doc]
        if not sizes:
            continue
        out[f] = [len(sizes)] + sizes[0] if all(s == sizes[0] for s in sizes) else sizes
    dst = os.path.join(PUB, "materials", "pagesizes.json")
    json.dump(out, open(dst, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"), sort_keys=True)
    print("pagesizes.json: %d冊（ファイルなし %d）%.0fKB" % (len(out), missing, os.path.getsize(dst) / 1024))


if __name__ == "__main__":
    main()
