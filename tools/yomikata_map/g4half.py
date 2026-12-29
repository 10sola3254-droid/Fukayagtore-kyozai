# -*- coding: utf-8 -*-
"""スキャン（白黒2値・600dpi・CCITT G4 / JBIG2）の問題用紙を重ねたマップを軽くする：画像を半分の大きさ（300dpi）の G4 に入れかえる。
  python3 g4half.py in.pdf out.pdf
講師アプリは容量（1つの版で 256MiB）がいっぱいに近いので、直前講習の読み方マップはこれを通してから入れる。"""
import io
import sys
import pymupdf
from PIL import Image


def g4(im):
    b = io.BytesIO()
    im.save(b, format="TIFF", compression="group4", tiffinfo={278: im.height})     # 1ストリップ（分かれると PDF で読めない）
    t = Image.open(io.BytesIO(b.getvalue()))
    off, cnt = t.tag_v2[273], t.tag_v2[279]
    raw = b.getvalue()
    assert len(off) == 1, "G4 が複数ストリップ"
    return raw[off[0]:off[0] + cnt[0]]


def main(src, dst, minw=3000):
    d = pymupdf.open(src)
    n = 0
    for x in range(1, d.xref_length()):
        f = d.xref_get_key(x, "Filter")[1]
        if d.xref_get_key(x, "Subtype")[1] != "/Image" or not ("CCITT" in f or "JBIG2" in f):
            continue
        w = int(d.xref_get_key(x, "Width")[1])
        if w < minw:
            continue
        pm = pymupdf.Pixmap(d, x)
        im = Image.frombytes("L", (pm.width, pm.height), pm.samples) if pm.n == 1 else Image.frombytes("RGB", (pm.width, pm.height), pm.samples).convert("L")
        im = im.resize((pm.width // 2, pm.height // 2), Image.LANCZOS).point(lambda v: 255 if v > 150 else 0).convert("1")
        d.update_stream(x, g4(im), compress=False)
        d.xref_set_key(x, "Width", str(im.width))
        d.xref_set_key(x, "Height", str(im.height))
        d.xref_set_key(x, "Filter", "/CCITTFaxDecode")
        d.xref_set_key(x, "DecodeParms", "<</K -1/Columns %d/Rows %d/BlackIs1 true>>" % (im.width, im.height))   # PIL の G4 は 0＝黒
        d.xref_set_key(x, "Decode", "null")
        d.xref_set_key(x, "BitsPerComponent", "1")
        d.xref_set_key(x, "ColorSpace", "/DeviceGray")
        n += 1
    d.save(dst, garbage=4, deflate=True)
    return n


if __name__ == "__main__":
    print(main(sys.argv[1], sys.argv[2]), "枚")
