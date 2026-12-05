# 図（SVG）部品。科学的な向き・角度を計算で決める
import math
INK = '#1b2533'; ACC = '#1d6b63'; RED = '#a3372a'; GRAY = '#7d8a92'

def arrow_defs(idn, color):
    return (f'<marker id="{idn}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0,0 L10,5 L0,10 z" fill="{color}"/></marker>')

def svg(w, h, body, defs='', width=None):
    if width:
        return f'<svg viewBox="0 0 {w} {h}" style="width:{width};height:auto;display:block;margin:0 auto" xmlns="http://www.w3.org/2000/svg"><defs>{defs}</defs>{body}</svg>'
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg"><defs>{defs}</defs>{body}</svg>'

def T(x, y, s, size=13, color=INK, anchor='middle', weight=400):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>'

def L(x1, y1, x2, y2, color=INK, w=1.6, dash='', mk=''):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    m = f' marker-end="url(#{mk})"' if mk else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{w}"{d}{m}/>'

# ---- 斜面上の重力の分解（3段階） ----
def slope_decomp(theta_deg=22, Lg=120):
    th = math.radians(theta_deg)
    defs = arrow_defs('ak', INK) + arrow_defs('ar', RED)
    panels = []
    titles = ['① 重力を確認', '② 補助線で長方形', '③ 分力をかく']
    for k in range(3):
        ox = 20 + k * 230; cx, cy = ox + 95, 70; r = 26
        g = ''
        # 斜面：右下がり。鉄球は斜面に接する
        # 斜面の方向ベクトル u=(cos,sin) 画面座標(下が+)
        ux, uy = math.cos(th), math.sin(th)
        nx, ny = -math.sin(th), math.cos(th)   # 斜面に垂直で斜面の中へ向かう向き
        # 接点 = 中心 + r*n
        px, py = cx + r * nx, cy + r * ny
        x1, y1 = px - 110 * ux, py - 110 * uy; x2, y2 = px + 110 * ux, py + 110 * uy
        g += L(x1, y1, x2, y2, GRAY, 1.4)
        g += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="1.3"/>'
        g += f'<circle cx="{cx}" cy="{cy}" r="3" fill="{INK}"/>'
        gx, gy = cx, cy + Lg
        par = Lg * math.sin(th); per = Lg * math.cos(th)
        ax, ay = cx + par * ux, cy + par * uy        # 斜面に平行な分力の先
        bx, by = cx + per * nx, cy + per * ny        # 斜面に垂直な分力の先
        g += L(cx, cy, gx, gy, INK, 2.2, mk='ak')
        if k >= 1:
            g += L(ax, ay, gx, gy, ACC, 1.4, '4 3') + L(bx, by, gx, gy, ACC, 1.4, '4 3')
            g += L(cx, cy, ax, ay, ACC, 1.2, '4 3') + L(cx, cy, bx, by, ACC, 1.2, '4 3')
        if k == 2:
            g += L(cx, cy, ax, ay, RED, 2.4, mk='ar') + L(cx, cy, bx, by, RED, 2.4, mk='ar')
            g += T(ax + 10, ay - 8, '平行', 16, RED, 'start')
            g += T(bx - 6, by + 18, '垂直', 16, RED, 'end')
        g += T(gx + 6, gy + 4, '重力', 16, INK, 'start')
        g += T(ox + 100, 18, titles[k], 16, INK, 'middle', 700)
        panels.append(g)
    return svg(700, 230, ''.join(panels), defs, '100%')

# ---- 試験管の口の向き：正しい・誤り ----
def tube_compare():
    defs = arrow_defs('aw', ACC) + arrow_defs('ar2', RED)
    g = ''
    for k, (deg, ttl, col, mk) in enumerate([(9, '正しい：口を少し下げる', ACC, 'aw'), (-9, '誤り：口が上がっている', RED, 'ar2')]):
        ox = 25 + k * 345
        ph = math.radians(deg)          # 画面で右下がりが＋
        bx, by = ox + 45, 95
        P = lambda s, o=0: (bx + s * math.cos(ph) - o * math.sin(ph), by + s * math.sin(ph) + o * math.cos(ph))
        ex, ey = P(230)
        g += f'<line x1="{bx}" y1="{by}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="#c9d3d8" stroke-width="24" stroke-linecap="round"/>'
        g += f'<path d="M{P(0,-12)[0]:.1f},{P(0,-12)[1]:.1f} L{P(230,-12)[0]:.1f},{P(230,-12)[1]:.1f} M{P(0,12)[0]:.1f},{P(0,12)[1]:.1f} L{P(230,12)[0]:.1f},{P(230,12)[1]:.1f}" stroke="{INK}" stroke-width="1.3" fill="none"/>'
        g += f'<path d="M{P(0,-12)[0]:.1f},{P(0,-12)[1]:.1f} A12,12 0 0 0 {P(0,12)[0]:.1f},{P(0,12)[1]:.1f}" stroke="{INK}" stroke-width="1.3" fill="none"/>'
        fx, fy = P(35, 12)
        g += f'<path d="M{fx-11:.1f},{fy+44:.1f} Q{fx:.1f},{fy+4:.1f} {fx+11:.1f},{fy+44:.1f} z" fill="#f6c86a" stroke="#b9791d" stroke-width="1"/>'
        g += T(fx, fy + 62, '加熱部分', 15)
        dx, dy = P(185, 8)
        g += f'<circle cx="{dx:.1f}" cy="{dy:.1f}" r="4.5" fill="#4f95cf"/>'
        g += T(dx, dy + 26, '水滴', 15, '#2d6f9f')
        a0, a1 = (P(200, 2), P(258, 2)) if k == 0 else (P(170, 2), P(75, 2))
        g += L(a0[0], a0[1], a1[0], a1[1], col, 2.2, mk=mk)
        g += T(ex + 4, ey - 18, '口', 16, INK, 'start')
        g += T(ox + 150, 24, ttl, 17, col, 'middle', 700)
        lab = '水は口の方へ流れる → 安全' if k == 0 else '水が加熱部分へ流れもどる → 割れる'
        g += T(ox + 150, 205, lab, 15, col)
    return svg(700, 215, g, defs, '100%')

def circles_ratio():
    g = ''
    g += f'<circle cx="110" cy="70" r="45" fill="none" stroke="{INK}" stroke-width="1.6"/>'
    g += L(65, 70, 155, 70, INK, 1.3) + T(110, 60, '直径 1', 17)
    R = 45 * 1.14
    g += f'<circle cx="330" cy="70" r="{R:.1f}" fill="none" stroke="{ACC}" stroke-width="2"/>'
    g += L(330 - R, 70, 330 + R, 70, ACC, 1.3) + T(330, 60, '直径 1.14', 17, ACC)
    g += T(110, 142, '小さく見える満月', 16) + T(330, 142, '大きく見える満月', 16)
    return svg(440, 152, g, '', '60%')

def lens_top():
    # 円柱コップを真上から見た図。コップの中心を通る光（まっすぐ進む）で像の位置を示す
    defs = arrow_defs('ab', ACC) + arrow_defs('ac', RED)
    g = ''
    g += L(60, 34, 540, 34, INK, 2.2) + T(555, 42, '壁', 22, INK, 'start')
    g += T(140, 24, '「は」の左はし', 22) + T(460, 24, '「は」の右はし', 22)
    cx, cy, r = 300, 150, 36
    g += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#d9ecf7" stroke="{INK}" stroke-width="1.6"/>'
    g += T(cx + 46, cy + 8, 'コップ', 22, INK, 'start')
    lx, rx = 140, 460
    k = (260 - 34) / (cy - 34)
    ix = 300 + (cx - lx) * (260 - cy) / (cy - 34); jx = 600 - ix
    g += L(lx, 36, ix, 260, ACC, 2) + L(ix, 260, cx + 10, 322, ACC, 2, mk='ab')
    g += L(rx, 36, jx, 260, RED, 2, '6 4') + L(jx, 260, cx - 10, 322, RED, 2, '6 4', mk='ac')
    g += f'<circle cx="{ix:.1f}" cy="260" r="5" fill="{ACC}"/><circle cx="{jx:.1f}" cy="260" r="5" fill="{RED}"/>'
    g += T(ix + 12, 256, '左はしの像', 22, ACC, 'start') + T(jx - 12, 256, '右はしの像', 22, RED, 'end')
    g += f'<ellipse cx="{cx}" cy="338" rx="18" ry="10" fill="none" stroke="{INK}" stroke-width="1.6"/><circle cx="{cx}" cy="338" r="4" fill="{INK}"/>'
    g += T(cx, 374, '目', 22)
    return svg(600, 384, g, defs, '58%')

def epicenter_grid():
    s = 34; ox, oy = 20, 20
    g = ''
    for i in range(17): g += L(ox + i*s, oy, ox + i*s, oy + 7*s, '#9aa6ad', 1, '3 3')
    for j in range(8): g += L(ox, oy + j*s, ox + 16*s, oy + j*s, '#9aa6ad', 1, '3 3')
    P = lambda c, r: (ox + c*s, oy + r*s)
    ax, ay = P(7, 1); bx, by = P(2, 6); cx, cy = P(14, 6); ex, ey = P(8, 4)
    g += L(ex, oy - 6, ex, oy + 7*s + 6, ACC, 1.6, '7 4')
    g += L(ex, ey, ax, ay, RED, 2) + L(ex, ey, bx, by, ACC, 2) + L(ex, ey, cx, cy, ACC, 2)
    for (x, y, n) in [(ax, ay, 'A'), (bx, by, 'B'), (cx, cy, 'C')]:
        g += L(x-6, y-6, x+6, y+6, INK, 2) + L(x-6, y+6, x+6, y-6, INK, 2) + T(x - 12, y - 8, n, 18, INK, 'end', 700)
    g += f'<circle cx="{ex}" cy="{ey}" r="7" fill="{RED}"/>' + T(ex + 12, ey + 6, '震央', 17, RED, 'start', 700)
    g += T(ex + 8, oy + 7*s + 22, 'BとCから同じ距離の線', 15, ACC, 'start')
    return svg(16*s + 40, 7*s + 50, g, '', '78%')

def dicot_stem(n=8):
    # 双子葉類の茎の断面：維管束が輪の形に並ぶ。輪（形成層）の内側＝道管を塗る
    cx, cy, R0, R = 150, 150, 130, 72
    g = f'<circle cx="{cx}" cy="{cy}" r="{R0}" fill="white" stroke="{INK}" stroke-width="2"/>'
    g += f'<defs><clipPath id="inner"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath>'
    g += f'<pattern id="hp" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="7" height="7" fill="#e7a6a0"/><line x1="0" y1="0" x2="0" y2="7" stroke="{RED}" stroke-width="2.4"/></pattern></defs>'
    for k in range(n):
        a = 360 * k / n
        el = f'<ellipse cx="{cx}" cy="{cy - R}" rx="17" ry="36" transform="rotate({a} {cx} {cy})"'
        g += el + f' fill="url(#hp)" stroke="none" clip-path="url(#inner)"/>'
        g += el + f' fill="none" stroke="{INK}" stroke-width="1.6"/>'
    g += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{INK}" stroke-width="2.4"/>'
    g += T(330, 120, '斜線（赤）の部分', 17, RED, 'start', 700) + T(330, 145, '＝道管（輪の内側）', 17, RED, 'start', 700)
    g += T(330, 195, '外側の白い部分', 17, INK, 'start') + T(330, 220, '＝師管', 17, INK, 'start')
    return svg(520, 300, g, '', '62%')
