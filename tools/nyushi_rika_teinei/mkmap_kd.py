# -*- coding: utf-8 -*-
"""講師デスク過去問ページ（2021〜2023）用：問題・くわしい解説・もっとやさしい解説の PDF から marks [[ページ, 上からの位置, 大問, 小問]] を作る。
  python3 mkmap_kd.py kaisetsu a.pdf   … くわしい解説（各ページ上の「大問N」「問M」）
  python3 mkmap_kd.py mondai   b.pdf [最後のページ]  … テキストのある問題（左はしの大問番号・「問M」）
  python3 mkmap_kd.py teinei   c.pdf   … もっとやさしい解説（mkmap.py と同じ読み方）
結果は JSON で標準出力へ。スキャンの問題は手で marks を書く（kd_marks.json）。"""
import sys, re, json
import pymupdf


def lines(pg):
    for b in pg.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            t = ''.join(s['text'] for s in l['spans']).strip()
            if t:
                yield l['bbox'][0], l['bbox'][1] / pg.rect.height, t, max(s['size'] for s in l['spans'])


def kaisetsu(d):
    out, seen = [], set()
    for pn, pg in enumerate(d, 1):
        L = sorted(lines(pg), key=lambda x: x[1])
        dai = next((int(m.group(1)) for x, y, t, s in L if (m := re.match(r'^大問\s*(\d)', t))), None)
        q = next(((y, int(m.group(1))) for x, y, t, s in L if (m := re.match(r'^問\s*(\d)', t))), None)
        if dai and q:
            if dai not in seen:
                out.append([pn, 0.0, dai, 0]); seen.add(dai)
            if not any(o[2] == dai and o[3] == q[1] for o in out):
                out.append([pn, max(0.0, round(q[0] - 0.02, 4)), dai, q[1]])
    return out


def mondai(d, last):
    out, dai = [], 0
    for pn, pg in enumerate(d, 1):
        if pn > last:
            break
        L = sorted(lines(pg), key=lambda x: x[1])
        for x, y, t, s in L:
            if x < 68 and re.fullmatch(r'[1-5]', t) and y < 0.2:
                dai = int(t); out.append([pn, max(0.0, round(y - 0.02, 4)), dai, 0])
            elif x < 90 and (m := re.match(r'^問([1-9])(?![～~])', t)) and dai:
                s_ = int(m.group(1))
                if not any(o[2] == dai and o[3] == s_ for o in out):
                    out.append([pn, max(0.0, round(y - 0.012, 4)), dai, s_])
    return out


def teinei(d):
    out, cur = [], 0
    for pn, pg in enumerate(d, 1):
        L = sorted(lines(pg), key=lambda x: x[1])
        for i, (x, y, t, s) in enumerate(L):
            m = re.match(r'^大問(\d)\s', t)
            if m and s > 15:
                cur = int(m.group(1)); out.append([pn, round(y, 4), cur, 0]); continue
            m = re.fullmatch(r'大問(\d)', t)
            if m and i + 1 < len(L):
                m2 = re.match(r'^問(\d)', L[i + 1][2])
                if m2:
                    dd, ss = int(m.group(1)), int(m2.group(1))
                    if not any(o[2] == dd and o[3] == ss for o in out):
                        out.append([pn, round(y, 4), dd, ss])
    return out


if __name__ == '__main__':
    kind, f = sys.argv[1], sys.argv[2]
    d = pymupdf.open(f)
    r = kaisetsu(d) if kind == 'kaisetsu' else mondai(d, int(sys.argv[3]) if len(sys.argv) > 3 else 99) if kind == 'mondai' else teinei(d)
    print(json.dumps(r, separators=(',', ':')))
