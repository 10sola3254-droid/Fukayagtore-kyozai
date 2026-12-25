# 本庄東 問題用紙のスキャン（CamScanner の写真）を整える。もとは tools/seichi_mondai/clean.py。
# ちがい：ページを切りつめすぎない（下のページ番号の行を残す）／裏写りをもう少し白くする。
import cv2, numpy as np

def clean(im, hi=232, gamma=1.7, soft=False, plain=False):
    # plain=True：ピントが合っていないページ用。濃淡をのばすだけ（写っているものをそのまま見せる）
    # soft=True：写真がひどくぼけて、字が裏写りと同じくらいうすいページ用（裏写りも少し出る）
    H, W = im.shape[:2]
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
    # 指（肌色＝赤〜黄の色あい）。紙は青白いので色あいで分ける
    hue = hsv[..., 0]
    skin = ((hsv[..., 1] > 70) & (hsv[..., 2] > 60) & ((hue < 28) | (hue > 165))).astype(np.uint8)
    skin = cv2.morphologyEx(skin, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(skin)
    fmask = np.zeros_like(skin)
    for i in range(1, n):
        if st[i, 4] > 1500: fmask[lab == i] = 1
    fmask = cv2.dilate(fmask, np.ones((45, 45), np.uint8))
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    bg = cv2.morphologyEx(g, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (61, 61)))
    bg = cv2.GaussianBlur(bg, (0, 0), 20)
    nrm = np.clip(g.astype(np.float32) / np.maximum(bg, 1) * 255, 0, 255)
    lo = 50
    # ピントが甘くて字がうすい所（写真のぼけ）は、その場所の字の濃さに合わせて濃くする
    D = 255.0 - cv2.GaussianBlur(nrm, (0, 0), 1.5)
    q = cv2.resize(D, None, fx=0.25, fy=0.25, interpolation=cv2.INTER_AREA)      # 1/4 の大きさで（速くするため）
    q = cv2.dilate(q, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (37, 37)))
    q = cv2.GaussianBlur(q, (0, 0), 12.5)
    dm = cv2.resize(q, (W, H), interpolation=cv2.INTER_LINEAR)
    t0 = 255.0 - hi
    gate = np.clip((dm - (26 if soft else 45)) / (10.0 if soft else 15.0), 0, 1)   # 字がない所（裏写りだけ）は強めない
    faint = np.clip((150 - dm) / 80.0, 0, 1) * gate
    t = t0 + faint * (-6 if soft else 5)
    gain = 1 + faint * (np.clip(185.0 / np.maximum(dm - t, 1), 1, 6.0 if soft else 3.5) - 1)
    v = np.clip((255.0 - nrm - t) * gain / (hi - lo), 0, 1)
    nrm = ((1 - v) ** gamma * 255).astype(np.uint8)
    if plain: nrm = np.clip((255.0 - D * 255.0 / max(float(np.percentile(D, 99.7)), 40.0)), 0, 255).astype(np.uint8)
    b = cv2.GaussianBlur(nrm, (0, 0), 1.0)
    out = cv2.addWeighted(nrm, 1.25, b, -0.25, 0)
    out[fmask > 0] = 255
    # 外周の長い影の線（とじ目・紙の端）だけ消す
    dark = out < 110
    ew, eh = int(W * 0.04), int(H * 0.02)
    def longrun(v):
        d = np.diff(np.concatenate(([0], v.astype(np.int8), [0])))
        s = np.where(d == 1)[0]; e = np.where(d == -1)[0]
        return int((e - s).max()) if len(s) else 0
    for x in list(range(ew)) + list(range(W - ew, W)):
        col = dark[:, x]
        if col.mean() > 0.2 and longrun(col) > H * 0.2: out[:, x] = 255
    for y in list(range(eh)) + list(range(H - eh, H)):
        row = dark[y, :]
        if row.mean() > 0.6 and longrun(row) > W * 0.5: out[y, :] = 255
    # ふちにくっついた黒いかたまり（紙の端・影・指のかげ）を消す。内側までのびる帯（年度の見出し）は残す
    dk = (out < 140).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(dk)
    bw, bh = int(W * 0.045), int(H * 0.03)
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if a < 30: continue
        touch = x <= 3 or y <= 3 or x + w >= W - 3 or y + h >= H - 3
        inband = (x + w <= bw) or (x >= W - bw) or (y + h <= bh) or (y >= H - bh)
        if touch and inband and a > 0.3 * w * h: out[lab == i] = 255   # 大問番号の四角（中が白い）は消さない
        # ふちの帯の中にある、文字より大きい黒いかたまり（指の影）
        elif a > 800 and a > 0.45 * w * h and max(w, h) >= 70 and ((x + w <= W * 0.035 or x >= W * 0.965) or (y + h <= H * 0.025 or y >= H * 0.975)): out[lab == i] = 255
        # 四すみの黒い三角（紙のかど・影）
        elif (x + w <= W * 0.06 or x >= W * 0.94) and (y + h <= H * 0.04 or y >= H * 0.96) and a > 60: out[lab == i] = 255
        # ふちの近くの細くて長い線（紙の端・とじ目の影）
        elif (w <= 30 and h >= H * 0.08 and (x + w <= W * 0.06 or x >= W * 0.94)) or \
             (h <= 30 and w >= W * 0.3 and (y + h <= H * 0.035 or y >= H * 0.965)): out[lab == i] = 255
    # 余白を切る（ページ番号の行は残す）
    ink = (out < 140).astype(np.uint8)
    ink = cv2.morphologyEx(ink, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    m = int(min(H, W) * 0.008)
    ink[:m, :] = 0; ink[-m:, :] = 0; ink[:, :m] = 0; ink[:, -m:] = 0
    rows = np.where(ink.sum(1) > 3)[0]; cols = np.where(ink.sum(0) > 3)[0]
    if len(rows) and len(cols):
        pad = 45
        y0, y1 = max(rows[0] - pad, 0), min(rows[-1] + pad, H)
        x0, x1 = max(cols[0] - pad, 0), min(cols[-1] + pad, W)
        out = out[y0:y1, x0:x1]
    return out

if __name__ == '__main__':
    import sys
    cv2.imwrite(sys.argv[2], clean(cv2.imread(sys.argv[1])), [cv2.IMWRITE_JPEG_QUALITY, 80])
