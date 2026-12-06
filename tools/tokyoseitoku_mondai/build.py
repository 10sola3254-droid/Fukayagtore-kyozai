"""東京成徳深谷 問題用紙（CamScannerのスキャン）を補正して 年度×英数国 のPDFに分ける。
使い方: python3 build.py 元PDFのフォルダ 出力フォルダ [年度...]
補正: 一番大きい画像だけ取り出す（CamScannerロゴは別画像なので消える）→白黒→背景・裏写りを白→
      ふちの指（赤っぽい所＋影）を白→ふちの黒い帯を白→国語は270度回して縦書きを正しい向きに。
学校の解答・解説ページは入れない（ひろ指示 2026-12-06）。"""
import sys, io, os
import numpy as np, pymupdf, img2pdf
from PIL import Image
from scipy import ndimage

# 年度: (英語, 数学, 国語) のページ範囲（1始まり・両端ふくむ）
PAGES = {
    2022: ((1, 7), (8, 13), (14, 21)),
    2023: ((1, 7), (8, 14), (15, 20)),
    2024: ((1, 8), (9, 13), (14, 20)),
    2025: ((1, 8), (9, 14), (15, 21)),
    2026: ((1, 7), (8, 13), (14, 21)),
}
SUBJ = ('eigo', 'sugaku', 'kokugo')

def erase_finger(a):
    """a: RGB int配列。ふちの近くの赤っぽい所（指）とまわりの影を白くする。"""
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    H, W = r.shape
    red = (r - g > 35) & (r - b > 35)
    band = np.zeros_like(red); m = int(min(H, W) * 0.22)
    band[:m, :] = band[-m:, :] = True; band[:, :m] = band[:, -m:] = True
    red &= band
    if red.sum() < 300: return a, 0
    near = ndimage.binary_dilation(red, iterations=90)
    light = a.min(axis=2) > 150
    tinted = ((a.max(axis=2) - a.min(axis=2)) > 18) & (a.min(axis=2) > 70)
    paint = ndimage.binary_dilation(red, iterations=12) | (near & (light | tinted) & ~(a.max(axis=2) < 90))
    a = a.copy(); a[paint] = 255
    return a, int(red.sum())

def enhance(gray, white=0.88, black=0.55, gamma=1.6):
    """場所ごとの紙の明るさ（影・明るさのむら）で割ってから、うすい・ぼやけた文字を濃くする。
    r=文字の濃さ/紙の明るさ。white 以上は白（裏写りも消える）、black 以下は黒、間は gamma でうすい所を濃く。"""
    H, W = gray.shape; s = 4
    bg = ndimage.grey_closing(gray[::s, ::s], size=(13, 13))   # 文字をうめた「紙の明るさ」
    bg = ndimage.uniform_filter(bg, 9)
    bg = np.array(Image.fromarray(bg.astype('float32'), 'F').resize((W, H), Image.BILINEAR))
    r = np.clip(gray / np.maximum(bg, 1), 0, 1.2)
    r = r + 0.8 * (r - ndimage.gaussian_filter(r, 1.2))         # ふちをくっきり
    t = np.clip((white - r) / (white - black), 0, 1) ** (1 / gamma)
    return 255 * (1 - t)

def clear_edges(out):
    """ふちにさわっている大きな黒いかたまり（紙のはし・となりのページ・影）だけ白くする。
    ふちぎりぎりの文字（小さいかたまり）は残す。"""
    H, W = out.shape
    lab, n = ndimage.label(out < 140)
    if n == 0: return out
    sl = ndimage.find_objects(lab)
    # ふちに沿って長くのびているもの（上下のふち→横に15%超、左右のふち→縦に15%超）だけ消す。
    # 「2026年度」の黒い見出しのように、ふちにさわっていても短いものは残す。
    tb = set(np.unique(np.concatenate([lab[0], lab[-1]]))) - {0}
    lr = set(np.unique(np.concatenate([lab[:, 0], lab[:, -1]]))) - {0}
    kill = [k for k in tb if (sl[k-1][1].stop - sl[k-1][1].start) > W * 0.15] + \
           [k for k in lr if (sl[k-1][0].stop - sl[k-1][0].start) > H * 0.15]
    # ふちの近く（8%以内）にある細長い黒い帯（紙のはしの影）。枠線は四角につながっているので幅があり、残る
    for k, (sy, sx) in enumerate(sl, 1):
        h, w = sy.stop - sy.start, sx.stop - sx.start
        if h > H * 0.25 and w < W * 0.025 and (sx.stop < W * 0.08 or sx.start > W * 0.92): kill.append(k)
        if w > W * 0.25 and h < H * 0.012 and (sy.stop < H * 0.05 or sy.start > H * 0.95): kill.append(k)
    if kill:
        m = np.isin(lab, kill); m = ndimage.binary_dilation(m, iterations=6)
        out[m] = 255
    e = 4; out[:e, :] = 255; out[-e:, :] = 255; out[:, :e] = 255; out[:, -e:] = 255
    return out

def clean(im, rotate):
    a = np.array(im.convert('RGB')).astype(int)
    a, n = erase_finger(a)
    out = enhance(a.mean(axis=2))
    out = clear_edges(out)
    g = Image.fromarray(out.astype('uint8'), 'L')
    if rotate: g = g.rotate(270, expand=True)
    return g, n

def build(src, outdir, year):
    d = pymupdf.open(src)
    files = []
    for subj, (p0, p1) in zip(SUBJ, PAGES[year]):
        imgs = []
        for p in range(p0, p1 + 1):
            pg = d[p - 1]
            xref = sorted(pg.get_images(), key=lambda x: -x[2] * x[3])[0][0]
            im = Image.open(io.BytesIO(d.extract_image(xref)['image']))
            g, n = clean(im, rotate=(subj == 'kokugo'))
            if n: print(f'{year} p{p}: 指を消した（{n}px）')
            buf = io.BytesIO(); g.save(buf, 'JPEG', quality=60, dpi=(266, 266)); imgs.append(buf.getvalue())
        out = f'{outdir}/tokyoseitoku-{year}-{subj}-mondai.pdf'
        with open(out, 'wb') as f:
            f.write(img2pdf.convert(imgs))
        files.append(out)
        print(out, len(imgs), 'ページ', os.path.getsize(out) // 1024, 'KB')
    return files

if __name__ == '__main__':
    src, outdir = sys.argv[1], sys.argv[2]
    years = [int(y) for y in sys.argv[3:]] or sorted(PAGES)
    os.makedirs(outdir, exist_ok=True)
    for y in years:
        build(f'{src}/東京成徳大学{y}.pdf', outdir, y)
