#!/usr/bin/env python3
"""本庄東 問題用紙（入試問題）と原本の解説解答を、スキャンPDFから教科ごとのPDFに分ける。
  python3 build.py 元PDFのフォルダ 作業フォルダ 出力フォルダ [年度...]
元PDF：本庄東2023.pdf・本庄東2024.pdf・本庄東2025.pdf・本庄東2026.pdf（CamScanner。1ページ＝1枚の写真）
  ならび：第1回 英→数→国 → 解説解答（英→数→国）→ 第2回 英→数→国 → 解説解答
向き：rot.json（ページごとに、読む向きにするための回転。国語の問題は縦書きの向き＝横長のページ）
"""
import sys, os, json, glob, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cv2, img2pdf
from clean import clean
HERE = os.path.dirname(os.path.abspath(__file__))
ROT = json.load(open(os.path.join(HERE, 'rot.json')))
# 年度 → 回 → 教科 → (はじめ, おわり)。m＝問題、k＝解説解答
P = {
 '2023': {1: {'m': {'eigo': (1, 8), 'sugaku': (9, 12), 'kokugo': (13, 23)}, 'k': {'eigo': (24, 27), 'sugaku': (28, 31), 'kokugo': (32, 34)}},
          2: {'m': {'eigo': (35, 42), 'sugaku': (43, 46), 'kokugo': (47, 60)}, 'k': {'eigo': (61, 64), 'sugaku': (65, 68), 'kokugo': (69, 71)}}},
 '2024': {1: {'m': {'eigo': (1, 8), 'sugaku': (9, 12), 'kokugo': (13, 25)}, 'k': {'eigo': (26, 29), 'sugaku': (30, 33), 'kokugo': (34, 36)}},
          2: {'m': {'eigo': (37, 43), 'sugaku': (44, 46), 'kokugo': (47, 59)}, 'k': {'eigo': (60, 63), 'sugaku': (64, 67), 'kokugo': (68, 70)}}},
 '2025': {1: {'m': {'eigo': (1, 7), 'sugaku': (8, 11), 'kokugo': (12, 25)}, 'k': {'eigo': (26, 29), 'sugaku': (30, 33), 'kokugo': (34, 36)}},
          2: {'m': {'eigo': (37, 43), 'sugaku': (44, 47), 'kokugo': (48, 62)}, 'k': {'eigo': (63, 66), 'sugaku': (67, 69), 'kokugo': (70, 72)}}},
 '2026': {1: {'m': {'eigo': (1, 7), 'sugaku': (8, 11), 'kokugo': (12, 26)}, 'k': {'eigo': (27, 30), 'sugaku': (31, 34), 'kokugo': (35, 38)}},
          2: {'m': {'eigo': (39, 45), 'sugaku': (46, 49), 'kokugo': (50, 62)}, 'k': {'eigo': (63, 66), 'sugaku': (67, 71), 'kokugo': (72, 75)}}},
}
SOFT = {'2024-12'}    # ひどくぼけたページ
PLAIN = {'2025-25'}   # ピントが合っていないページ（撮り直しが必要）
SKIP = {'2025-50'}    # 同じページを2回撮ってある（2025 第2回 国語 p.13）。2枚目は使わない
ROTCV = {90: cv2.ROTATE_90_COUNTERCLOCKWISE, 180: cv2.ROTATE_180, 270: cv2.ROTATE_90_CLOCKWISE}

def page(src, work, y, p):
    raw = f'{work}/raw/{y}-{p:02d}.jpg'
    if not os.path.exists(raw):
        os.makedirs(f'{work}/raw', exist_ok=True)
        subprocess.run(['pdftoppm', '-r', '72', '-jpeg', '-jpegopt', 'quality=95', glob.glob(f'{src}/*{y}*.pdf')[0], f'{work}/raw/{y}'], check=True)
    out = f'{work}/cl/{y}-{p:02d}.jpg'
    if os.path.exists(out): return out
    os.makedirs(f'{work}/cl', exist_ok=True)
    im = cv2.imread(raw)
    r = ROT[f'{y}-{p:02d}']
    if r: im = cv2.rotate(im, ROTCV[r])
    g = clean(im, soft=f'{y}-{p:02d}' in SOFT, plain=f'{y}-{p:02d}' in PLAIN)
    h, w = g.shape
    tw = 1600 if h >= w else 2200          # 横長（国語）は広めに
    if w > tw: g = cv2.resize(g, None, fx=tw / w, fy=tw / w, interpolation=cv2.INTER_AREA)
    cv2.imwrite(out, g, [cv2.IMWRITE_JPEG_QUALITY, 66])
    return out

def lay(iw, ih, ndpi):
    w = 595.0 if ih >= iw else 842.0
    return (w, w * ih / iw, w, w * ih / iw)

def main():
    src, work, outd = sys.argv[1:4]
    years = sys.argv[4:] or list(P)
    os.makedirs(outd, exist_ok=True)
    for y in years:
        for k, mk in P[y].items():
            for kind, subs in mk.items():
                for s, (a, b) in subs.items():
                    files = [page(src, work, y, p) for p in range(a, b + 1) if f'{y}-{p:02d}' not in SKIP]
                    name = f'honjo-{y}-{k}-{s}-' + ('mondai' if kind == 'm' else 'kaitou') + '.pdf'
                    with open(f'{outd}/{name}', 'wb') as f:
                        f.write(img2pdf.convert(files, layout_fun=lay))
                    print(name, f'p{a}-{b}', round(os.path.getsize(f'{outd}/{name}') / 1e6, 1), 'MB')

if __name__ == '__main__':
    main()
