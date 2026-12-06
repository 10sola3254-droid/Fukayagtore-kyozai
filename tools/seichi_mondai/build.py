import img2pdf, os
from PIL import Image
R = {
 '2023': {1: {'eigo': (1,6), 'sugaku': (7,8), 'kokugo': (9,18)}, 2: {'eigo': (30,37), 'sugaku': (38,39), 'kokugo': (40,48)}},
 '2024': {1: {'eigo': (1,6), 'sugaku': (7,9), 'kokugo': (10,17)}, 2: {'eigo': (30,36), 'sugaku': (37,38), 'kokugo': (39,47)}},
 '2025': {1: {'eigo': (1,7), 'sugaku': (8,11), 'kokugo': (12,24)}, 2: {'eigo': (38,43), 'sugaku': (44,46), 'kokugo': (47,54)}},
 '2026': {1: {'eigo': (1,6), 'sugaku': (7,10), 'kokugo': (11,18)}, 2: {'eigo': (32,37), 'sugaku': (38,40), 'kokugo': (41,50)}},
}
for y, rr in R.items():
    for k, subs in rr.items():
        for s, (a, b) in subs.items():
            pages = list(range(a, b + 1))
            if s == 'kokugo': pages = pages[::-1]   # 縦書きは冊子の後ろから並んでいる
            files = [f'/home/claude/w/cl70/{y}-{p:02d}.jpg' for p in pages]
            def lay(imgsize, imgw, imgh):
                w = img2pdf.mm_to_pt(210)
                return (w, w * imgsize[1] / imgsize[0])
            layout = lambda iw, ih, ndpi: (595.0, 595.0 * ih / iw, 595.0, 595.0 * ih / iw)
            out = f'/home/claude/w/out/seichi-{y}-{k}-{s}-mondai.pdf'
            with open(out, 'wb') as f:
                f.write(img2pdf.convert(files, layout_fun=layout))
            print(os.path.basename(out), pages, round(os.path.getsize(out)/1e6, 1), 'MB')
