"""GKT 数学 p.36〜51・p.68〜71 のスキャンを整える（書きこみ・指・黒いふちを消す）。python3 gkt_prep2.py 元.pdf 出力フォルダ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
import gktw, cv2, numpy as np, pymupdf
from PIL import Image, ImageDraw, ImageFont
src, out = sys.argv[1:3]; S = 2; W0 = 900 * S
ER = {1: [(430, 1297, 680, 1420), (170, 1385, 215, 1420)], 2: [(60, 1035, 680, 1190), (15, 915, 50, 945)], 4: [(180, 560, 345, 645)], 6: [(120, 965, 170, 1000)], 7: [(480, 1258, 520, 1290)], 10: [(190, 532, 216, 549)], 11: [(337, 1190, 375, 1218)],
      15: [(240, 1470, 580, 1510), (205, 500, 240, 530), (350, 835, 395, 870)], 16: [(330, 880, 370, 910)], 17: [(750, 1360, 800, 1390)], 18: [(440, 1051, 466, 1066)], 19: [(240, 1420, 580, 1456), (690, 552, 720, 578)]}          # 消す四角（幅900）
NO = {9: (420, 1375, 44), 11: (450, 1405, 46), 15: (420, 1482, 50), 19: (420, 1428, 70)}          # 切れているページ番号を書きなおす
def F(s): return ImageFont.truetype('/home/claude/fonts/BIZUDPGothic-Bold.ttf', s * S)
doc = pymupdf.open(src); new = pymupdf.open()
for p in gktw.pages('m2'):
    pg = doc[p - 1]; m = pg.get_pixmap(matrix=pymupdf.Matrix(W0 / pg.rect.width, W0 / pg.rect.width)); a = np.frombuffer(m.samples, np.uint8).reshape(m.height, m.width, m.n)[:, :, :3]
    g = a.min(2); bg = cv2.morphologyEx(cv2.resize(g, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), cv2.MORPH_CLOSE, np.ones((21, 21), np.uint8)); bg = cv2.resize(cv2.GaussianBlur(bg, (0, 0), 9), (g.shape[1], g.shape[0])).astype(np.float32)
    g = (np.clip((g / np.maximum(bg, 90) - .35) / (.92 - .35), 0, 1) * 255).astype(np.uint8)
    for q in ER.get(p, []): q = [round(t * S) for t in q]; g[q[1]:q[3], q[0]:q[2]] = 255
    im = Image.fromarray(g)
    if p in NO: x, y, n = NO[p]; ImageDraw.Draw(im).text((x * S, y * S), f'◇◆◇　{n}　◇◆◇', 20, F(19), anchor='mm')
    x0, y0, x1, y1 = [round(t * S) for t in gktw.WIN['m2'][p]]; g = np.array(im)[y0:y1, x0:x1].copy(); H, W = g.shape
    n, lb, st, _ = cv2.connectedComponentsWithStats((g < 215).astype(np.uint8), connectivity=8); L = x0 > 0
    for i in range(1, n):
        x, y, w, h, ar = st[i]
        if ar <= 90 and max(w, h) < 16 and (g[max(0, y - 26):y + h + 26, max(0, x - 26):x + w + 26] < 215).sum() <= ar + 2: g[lb == i] = 255; continue
        if ((x <= 2 and L or y <= 2 or x + w >= W - 2 or y + h >= H - 2) and ar > 20) or (x + w > W * .955 or x < W * .012 and L or y < H * .03 and h < 40): g[lb == i] = 255
    Image.fromarray(g).save('/tmp/gp2.jpg', quality=60, optimize=True); q = new.new_page(width=595, height=595 * H / W); q.insert_image(q.rect, filename='/tmp/gp2.jpg')
new.set_metadata({'title': 'GKT2026 学力アップ問題集 中2 数学 p.36〜51・p.68〜71'}); f = os.path.join(out, gktw.FILE['m2']); new.save(f, garbage=4, deflate=True); print(f, len(new), os.path.getsize(f) // 1024, 'KB')
