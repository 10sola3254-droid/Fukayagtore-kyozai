"""社会の図の部品（すべて自作）。地図の形は jp.json（国土地理院 地球地図日本をもとにした jpn-atlas／BSD-3 を簡略化。作成は tools/smartwork/README.md「社会」）。"""
import json, math, os, re
from rg import *
import sr
from sr import RT
_J = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jp.json'), encoding='utf-8')); JP = _J['p']; OF = _J['of']
def ll(lo, la):
    """経度・緯度 → 地図の座標"""
    l0, p0 = math.radians(138.5), math.radians(35.7); l = math.radians(lo) - l0; p = math.radians(la)
    c = math.sin(p0) * math.sin(p) + math.cos(p0) * math.cos(p) * math.cos(l); k = 1700 * math.sqrt(2 / (1 + c))
    return k * math.cos(p) * math.sin(l) + OF[0], -k * (math.cos(p0) * math.sin(p) - math.sin(p0) * math.cos(p) * math.cos(l)) + OF[1]
CHI = {'九州': '福岡 佐賀 長崎 熊本 大分 宮崎 鹿児島', '中国・四国': '鳥取 島根 岡山 広島 山口 徳島 香川 愛媛 高知', '近畿': '三重 滋賀 京都 大阪 兵庫 奈良 和歌山', '中部': '新潟 富山 石川 福井 山梨 長野 岐阜 静岡 愛知',
       '関東': '茨城 栃木 群馬 埼玉 千葉 東京 神奈川', '東北': '青森 岩手 宮城 秋田 山形 福島', '北海道': '北海道'}
CHI = {k: v.split() for k, v in CHI.items()}
BOX = {'九州': (128.9, 30.9, 132.2, 34.1), '中国・四国': (130.7, 32.65, 134.95, 35.75), '近畿': (134.2, 33.4, 136.95, 35.85), '中部': (135.4, 34.5, 139.95, 38.65), '関東': (138.35, 34.85, 140.95, 37.2), '東北': (139.0, 36.75, 142.2, 41.6), '北海道': (139.3, 41.3, 145.9, 45.6), '日本': (128.8, 30.8, 146, 45.7)}
# 場所：名前 → (経度, 緯度, 文字を置く向き[, 種類])。種類 m＝山地・山脈（線）／p＝平野・盆地など（面）／なし＝点
PL = {}
def pl(s):
    for l in s.strip().split('\n'):
        n, *v = l.split(); PL[n] = v
pl('''
中国山地 m 131.5,34.5 132.6,34.95 133.6,35.2 134.3,35.3
四国山地 m 132.9,33.55 133.4,33.8 134.2,33.95
瀬戸内海 p 133.2,34.2 .5 .14
鳥取砂丘 134.23,35.54 n
讃岐平野 p 134.0,34.23 .3 .1
高知平野 p 133.55,33.58 .3 .1
吉野川 134.2,34.06 s
瀬戸大橋 133.81,34.40 n
しまなみ海道 133.08,34.28 w
大鳴門橋 134.65,34.24 s
明石海峡大橋 135.02,34.62 n
関門海峡 130.96,33.96 n
角島 130.86,34.35 n
直島 133.99,34.46 n
上勝町 134.4,33.89 s
琵琶湖 p 136.1,35.3 .13 .3
淀川 135.6,34.78 e
紀伊山地 m 135.6,34.1 136.0,34.2 136.3,34.4
大阪平野 p 135.55,34.68 .18 .22
京都盆地 135.75,34.98 n
奈良盆地 135.82,34.6 e
若狭湾 135.75,35.62 n
志摩半島 136.8,34.35 s
英虞湾 136.8,34.28 s
丹波高地 135.5,35.25 n
播磨平野 p 134.75,34.8 .2 .1
和歌山平野 135.2,34.22 w
関西国際空港 135.24,34.43 w
淡路島 134.85,34.4 s
大阪 135.5,34.69 e
京都 135.76,35.01 n
神戸 135.19,34.69 n
飛騨山脈 m 137.65,36.7 137.65,36.3 137.5,35.95
木曽山脈 m 137.85,35.9 137.75,35.5
赤石山脈 m 138.25,35.75 138.15,35.25
日本アルプス m 137.65,36.7 137.75,35.9 138.2,35.3
越後平野 p 139.0,37.75 .25 .3
濃尾平野 p 136.75,35.25 .22 .22
信濃川 138.85,37.4 e
甲府盆地 138.57,35.66 e
長野盆地 138.2,36.65 e
松本盆地 137.95,36.2 w
八ケ岳 138.37,35.97 e
野辺山原 138.47,35.95 e
能登半島 137.0,37.3 w
富士山 138.73,35.36 e
牧ノ原 138.17,34.75 s
豊田 137.16,35.08 e
名古屋 136.91,35.18 n
渥美半島 137.15,34.64 s
東海 136.9,35.0 w
浜松 137.73,34.71 s
四日市 136.62,34.97 w
関東平野 p 139.8,36.1 .6 .45
利根川 140.4,35.88 n
関東山地 m 138.8,36.2 138.95,35.75
越後山脈 m 139.0,36.9 139.3,37.15
東京湾 139.9,35.45 e
成田国際空港 140.39,35.77 e
横浜 139.64,35.44 w
つくば 140.08,36.08 e
さいたま 139.65,35.86 w
幕張 140.03,35.65 e
鹿嶋 140.65,35.95 e
嬬恋村 138.5,36.52 n
東京23区 139.75,35.68 w
奥羽山脈 m 140.85,40.7 140.85,39.6 140.6,38.6 140.3,37.7
北上高地 m 141.55,40.1 141.5,39.4
白神山地 p 140.1,40.45 .2 .1
三陸海岸 141.95,39.4 e
津軽平野 p 140.45,40.75 .15 .2
庄内平野 p 139.85,38.85 .13 .25
秋田平野 p 140.1,39.75 .1 .2
仙台平野 p 140.95,38.3 .13 .3
山形盆地 140.33,38.3 w
会津盆地 139.85,37.55 w
霞ヶ浦 p 140.35,36.03 .12 .1
房総半島 p 140.15,35.3 .2 .22
三浦半島 139.65,35.25 s
東京国際空港 139.78,35.55 e
茨城港 140.6,36.45 e
守谷 140.0,35.95 n
青森 140.74,40.82 n
盛岡 141.15,39.7 e
大館 140.56,40.27 e
天童 140.38,38.36 w
会津 139.93,37.49 w
石巻 141.3,38.43 s
気仙沼 141.57,38.9 e
宮古 141.95,39.64 e
八戸 141.5,40.53 e
男鹿 139.8,39.9 w
北上川 141.15,39.1 e
最上川 140.1,38.75 e
八郎潟 140.0,40.0 w
仙台 140.88,38.27 e
陸奥湾 140.9,41.05 n
出羽山地 m 140.45,40.0 140.3,39.0
石狩平野 p 141.7,43.2 .25 .35
石狩川 141.9,43.5 e
十勝平野 p 143.2,42.85 .35 .3
根釧台地 p 144.7,43.4 .5 .2
日高山脈 m 142.75,43.0 143.0,42.3
北見山地 m 142.5,44.4 143.0,43.9
上川盆地 142.4,43.75 e
知床 145.15,44.1 w
洞爺湖 140.85,42.6 s
有珠山 140.84,42.54 s
札幌 141.35,43.06 w
釧路 144.38,42.98 s
函館 140.73,41.77 e
新千歳空港 141.69,42.78 s
オホーツク海 144.6,44.55 n
サロマ湖 143.8,44.15 n
''')
pl('''
筑紫平野 p 130.4,33.25 .25 .15
阿蘇山 131.1,32.88 e
宮崎平野 p 131.4,32.1 .13 .25
九州山地 m 131.4,32.8 131.15,32.45 130.9,32.2
桜島 130.66,31.59 e
シラス台地 p 130.75,31.55 .4 .3
北九州 130.85,33.87 e
博多湾 130.35,33.65 n
有明海 130.3,33.0 w
富士 138.68,35.16 s
諏訪 138.11,36.04 e
白川郷 136.9,36.26 w
妻籠宿 137.6,35.58 w
輪島 136.9,37.39 w
鯖江 136.18,35.94 w
小千谷 138.8,37.31 e
黒部ダム 137.66,36.57 e
金沢 136.65,36.56 w
''')
DIR = dict(n=(0, -10, 'middle'), s=(0, 11, 'middle'), e=(7, 0, 'start'), w=(-7, 0, 'end'))
SHORT = lambda p: p if p == '北海道' else p
def _reg(names, pref):
    c = {}
    for p in pref:
        for r, v in CHI.items():
            if p in v: c[r] = c.get(r, 0) + 1
    for n in names:
        a = PL[n]; q = a[1] if a[0] in 'mp' else a[0]; lo, la = map(float, q.split(','))
        for r, b in BOX.items():
            if r != '日本' and b[0] <= lo <= b[2] and b[1] <= la <= b[3]:
                d = abs(lo - (b[0] + b[2]) / 2) / (b[2] - b[0]) + abs(la - (b[1] + b[3]) / 2) / (b[3] - b[1]); c[r] = c.get(r, 0) + 1 - d
    r = [k for k in c if c[k] > .2]; return max(c, key=c.get) if c else '日本'
def mp(names='', pref='', reg=None, z=1.0, W=250, names_all=True, note='', sub=''):
    """地図。names＝PL にある場所（赤い印）、pref＝ぬる県、sub＝うすく印を付ける場所。reg は自動で決まる"""
    names, pref, sub = names.split(), pref.split(), sub.split(); reg = reg or _reg(names, pref); b = BOX[reg]
    c = [ll(x, y) for x in (b[0], (b[0] + b[2]) / 2, b[2]) for y in (b[1], b[3])]; x0, x1 = min(p[0] for p in c), max(p[0] for p in c); y0, y1 = min(p[1] for p in c), max(p[1] for p in c)
    s = min(W / (x1 - x0), (165 if MODE['ez'] else 138) / (y1 - y0)); H = (y1 - y0) * s; W = (x1 - x0) * s; X = lambda lo, la: tuple((v - o) * s for v, o in zip(ll(lo, la), (x0, y0))); cid = f'c{abs(hash((reg, tuple(names), tuple(pref), W))) % 999999}'
    o = f'<clipPath id="{cid}"><rect width="{W:.0f}" height="{H:.0f}"/></clipPath><rect width="{W:.0f}" height="{H:.0f}" fill="#DDEEFA"/><g clip-path="url(#{cid})">'; own = CHI.get(reg, sum(CHI.values(), []))
    for p, R in JP.items():
        Q = [[((x - x0) * s, (y - y0) * s) for x, y in r] for r in R]; Q = [r for r in Q if max(a for a, _ in r) > 0 and min(a for a, _ in r) < W and max(a for _, a in r) > 0 and min(a for _, a in r) < H]
        if reg == '日本': Q = Q[:4]
        if Q: o += '<path d="' + ''.join('M' + 'L'.join(f'{a:.1f},{e:.1f}' for a, e in r) + 'Z' for r in Q) + f'" fill="{"#FFC9A8" if p in pref else "#F7F3E3" if p in own else "#E4E4E0"}" stroke="{RED if p in pref else "#9A9A8C"}" stroke-width="{1.5 if p in pref else .7}" stroke-linejoin="round"/>'
    lb = ''; used = []
    def put(x, y, t, on, a='middle', size=12):
        w = len(t) * size * (1 if on else .95); hx = 0; l = x - w / 2 if a == 'middle' else x if a == 'start' else x - w
        if l < 2: hx = 2 - l
        elif l + w > W - 2: hx = W - 2 - l - w
        l += hx; y = min(max(y, 9), H - 8)
        for _ in range(4):
            k = next((u for u in used if l < u[2] and l + w > u[0] and abs(y - u[1]) < size + 1), None)
            if not k: break
            if not on: return ''
            y = k[1] + (size + 3 if y >= k[1] else -size - 3)
        used.append((l, y, l + w)); return f'<text x="{l:.1f}" y="{y:.1f}" font-size="{size}" fill="{RED if on else "#6B6B60"}" dominant-baseline="central"{" font-weight=\"bold\"" if on else ""} stroke="#fff" stroke-width="3" paint-order="stroke">{t}</text>'
    for i, n in enumerate(sub + names):
        a = PL[n]; on = i >= len(sub); col = RED if on else '#8a6d3b'
        if a[0] == 'm':
            P = [X(*map(float, q.split(','))) for q in a[1:]]; o += pg(P, c=col, w=5 if on else 3.5, close=False, op=1); m = P[len(P) // 2]; lb += put(m[0], m[1] - 12, n, on)
        elif a[0] == 'p':
            lo, la = map(float, a[1].split(',')); m = X(lo, la); e = X(lo + float(a[2]), la + float(a[3])); o += f'<ellipse cx="{m[0]:.1f}" cy="{m[1]:.1f}" rx="{abs(e[0] - m[0]):.1f}" ry="{abs(e[1] - m[1]):.1f}" fill="{"#FFD84D" if on else "#EAE0B0"}" fill-opacity=".75" stroke="{col}" stroke-width="1.8"/>'; lb += put(m[0], m[1], n, on)
        else:
            m = X(*map(float, a[0].split(','))); o += dt(m, col, 4.2 if on else 3); d = DIR[a[1]]; lb += put(m[0] + d[0], m[1] + d[1], n, on, d[2])
    for p in pref:
        if p in names: continue
        r = [((x - x0) * s, (y - y0) * s) for x, y in JP[p][0]]; lb += put(sum(a for a, _ in r) / len(r), sum(a for _, a in r) / len(r), p, True, size=12.5)
    if names_all and reg not in ('日本', '北海道'):
        for p in own:
            if p not in pref: r = [((x - x0) * s, (y - y0) * s) for x, y in JP[p][0]]; lb += put(sum(a for a, _ in r) / len(r), sum(a for _, a in r) / len(r), p, False, size=9.5)
    f = fit(o + '</g>' + lb + f'<rect width="{W:.0f}" height="{H:.0f}" fill="none" stroke="#7FA6C4"/>', [(0, 0), (W, H)], 2, z)
    return cap(f, RT(note)) if note else f
# ---------------- 言葉の図
def ef(*w, hl=None, z=1.0):
    """絵文字つきの流れ図。'🌋|火山灰\\nがつもる' を → でつなぐ"""
    o = ''; x = 0; hl = [hl] if isinstance(hl, int) else (hl if hl is not None else [len(w) - 1]); ls = [s.split('|') if '|' in s else ['', s] for s in w]; n = max(len(t.split('\n')) for _, t in ls); em = any(e for e, _ in ls); H = 17 * n + 10 + (32 if em else 0)
    for i, (e, t) in enumerate(ls):
        L = t.split('\n'); W = max(max(sum(13 if ord(c) > 0x2fff else 7.6 for c in l) for l in L) + 14, 44 if e else 0); on = i in hl
        o += f'<rect x="{x}" y="0" width="{W}" height="{H}" rx="8" fill="{FY if on else "#EEF4FB"}" stroke="{RED if on else NAV}" stroke-width="{2 if on else 1.3}"/>'
        if e: o += f'<text x="{x + W / 2}" y="20" font-size="24" text-anchor="middle" dominant-baseline="central" font-family="Noto Color Emoji">{e}</text>'
        y0 = (36 if em else 0) + (H - (36 if em else 0)) / 2 - (2 if em else 0)
        o += ''.join(tx(x + W / 2, y0 + (j - (len(L) - 1) / 2) * 17, l, 13, RED if on else INK, b=on) for j, l in enumerate(L)); x += W
        if i < len(w) - 1: o += arrow((x + 3, H / 2), (x + 22, H / 2), ORG, 2.4); x += 25
    return fit(o, [(0, 0), (x, H)], 3, z)
def tz(R, k=.8): return d1tbl(R) if MODE['ez'] else f'<div style="zoom:{k}">{d1tbl(R)}</div>'      # 横に長い表
def cp(a, b, hl=0, mid_='⇔'):
    """2つをくらべる。'題|文|文'"""
    return vsf(tuple(a.split('|')), tuple(b.split('|')), hl, mid_)
PAL = ['#CBE3F7', '#FBD9B5', '#D5EDD5', '#EBD9F3', '#FFE9A0', '#F9D0D8', '#E0E0E0']
def obi(rows, hl='', W=290, unit='%', z=1.0):
    """帯グラフ。rows=[('1960年', '金属14.1 機械21.6 …')]。hl＝赤くする言葉"""
    o = ''; hl = hl.split(); cs = {}; lw = max(sum(12 if ord(c) > 0x2fff else 7 for c in r[0]) for r in rows) + 6
    for i, (n, s) in enumerate(rows):
        L = [re.match(r'(.*?)([\d.]+)$', t).groups() for t in s.split()]; T_ = sum(float(v) for _, v in L); x = lw; y = i * 42; o += tx(lw - 4, y + 15, n, 12, INK, 'end', b=True)
        for k, v in L:
            w = float(v) / T_ * W; on = k in hl; cs.setdefault(k, PAL[len(cs) % 7]); o += f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="31" fill="{"#FFD84D" if on else cs[k]}" stroke="{RED if on else "#667"}" stroke-width="{2 if on else .8}"/>'; f = min(11.5, max(7, w / max(1, len(k)) - .6))
            o += tx(x + w / 2, y + 10, k, f, RED if on else INK, b=on) + tx(x + w / 2, y + 23, v, min(11, max(7, w / 2.6)), RED if on else INK, b=on); x += w
    return fit(o, [(0, 0), (lw + W, len(rows) * 42 - 11)], 3, z)
def bo(s, hl='', unit='', H=92, z=1.0, w=30):
    """棒グラフ。'愛知55 大阪18'"""
    L = [re.match(r'(.*?)([\d.]+)$', t).groups() for t in s.split()]; m = max(float(v) for _, v in L); o = ''; hl = hl.split(); w = max(w, max(len(k) for k, _ in L) * 11.5)
    for i, (k, v) in enumerate(L): h = float(v) / m * H; on = k in hl; x = i * (w + 9); o += f'<rect x="{x}" y="{H - h:.1f}" width="{w}" height="{h:.1f}" fill="{"#FFB38A" if on else "#BCD7EE"}" stroke="{RED if on else NAV}"/>' + tx(x + w / 2, H - h - 9, v + unit, 11.5, RED if on else INK, b=on) + tx(x + w / 2, H + 11, k, 11.5, RED if on else INK, b=on)
    return fit(o + ln((-4, H), (len(L) * (w + 9) - 4, H), INK, 1.4), [(0, -14), (len(L) * (w + 9) - 9, H + 18)], 6, z)
def oresen(xs, s, hl=None, W=230, H=100, unit='', z=1.0, note=''):
    """折れ線。xs='1990 95 2000'、s=[数…]"""
    xs = xs.split(); m = max(s); X = lambda i: i / (len(s) - 1) * W; Y = lambda v: H - v / m * H; o = ln((0, H), (W, H), INK, 1.3) + ln((0, 0), (0, H), INK, 1.3) + pg([(X(i), Y(v)) for i, v in enumerate(s)], c=RED, w=2.6, close=False)
    for i, t in enumerate(xs): o += tx(X(i * (len(s) - 1) / (len(xs) - 1)), H + 11, t, 11)
    if hl: i, t = hl; o += dt((X(i), Y(s[i])), RED, 4.5) + tx(X(i), Y(s[i]) - 12, t, 12, RED, b=True, bg=True)
    return fit(o, [(0, -14), (W, H + 16)], 12, z)
UON = {'日本海側': ('冬の雪が多い', [2.5, 2.7, 5.8, 11.7, 17, 20.9, 25, 26.4, 22.3, 16.4, 10.5, 5.3], [430, 263, 195, 105, 87, 137, 207, 185, 206, 214, 334, 476], (11, 0, 1)),
       '太平洋側': ('夏に雨が多い', [6.9, 7.7, 10.7, 15.2, 19.2, 22.4, 26.1, 27.3, 24.6, 19.5, 14.3, 9.3], [80, 105, 207, 222, 215, 269, 297, 187, 281, 250, 134, 81], (5, 6, 8)),
       '瀬戸内': ('1年中 雨が少ない', [5.9, 6.3, 9.4, 14.7, 19.8, 23.3, 27.5, 28.6, 24.7, 19, 13.2, 8.1], [39, 46, 81, 75, 101, 153, 160, 106, 167, 120, 55, 47], (0, 1, 7)),
       '内陸': ('雨が少なく、冬は寒い', [-.3, .6, 4.6, 10.8, 16.5, 20.2, 24.2, 25.1, 20.4, 13.9, 7.8, 2.5], [40, 39, 78, 81, 95, 115, 131, 102, 148, 128, 56, 33], (0, 1, 11)),
       '北海道': ('冬は0℃より下。梅雨がない', [-3.2, -2.7, 1.1, 7.3, 13, 17, 21.1, 22.3, 18.6, 12.1, 5.2, -.9], [108, 92, 78, 55, 56, 60, 91, 127, 142, 110, 114, 115], (3, 4, 5))}
def uon(k, z=1.0):
    t, T_, P, hl = UON[k]; W = 156; H = 104; o = f'<rect width="{W}" height="{H}" fill="#fff" stroke="#667"/>'; Y = lambda v: 78 - v * 2.2
    for i, p in enumerate(P): h = p / 500 * H; o += f'<rect x="{i * 13 + 1.5}" y="{H - h:.1f}" width="10" height="{h:.1f}" fill="{"#FF9E80" if i in hl else "#9CC9EC"}" stroke="{RED if i in hl else "#4a7fa8"}" stroke-width=".8"/>'
    o += pg([(i * 13 + 6.5, Y(v)) for i, v in enumerate(T_)], c='#C2185B', w=2.2, close=False) + ln((0, Y(0)), (W, Y(0)), '#999', .8, '3 2') + tx(-12, Y(0), '0℃', 10) + ''.join(tx(i * 13 + 6.5, H + 9, i + 1, 9.5) for i in (0, 3, 6, 9, 11)) + tx(W / 2, -21, f'{k}の気候', 12.5, NAV, b=True) + tx(W / 2, -7, t, 12, RED, b=True)
    return fit(o, [(-14, -28), (W, H + 14)], 6, z)
def mon(s='冬', N=('日本海', '中国山地', '瀬戸内', '四国山地', '太平洋'), hl='', z=1.0):
    """季節風の断面図。N＝(左の海, 山, まん中, 山, 右の海) か (左の海, 山, 右がわ, 右の海)"""
    two_ = len(N) == 5; W = 320; Y = 84; hx = (105, 215) if two_ else (150,); o = f'<rect y="{Y}" width="{W}" height="16" fill="#9CC9EC"/><path d="M48,{Y + 16} L48,{Y} ' + ''.join(f'L{h - 34},{Y - 4} L{h},{Y - 44} L{h + 34},{Y - 4} ' for h in hx) + f'L272,{Y} L272,{Y + 16} Z" fill="#C9A66B" stroke="#7a5a2b"/>'
    o += tx(24, Y + 26, N[0], 12) + tx(296, Y + 26, N[-1], 12) + ''.join(tx(h, Y + 26, n, 12, NAV, b=True) for h, n in zip(hx, N[1:-1:2]))
    if two_: o += tx(160, Y + 26, N[2], 12, RED, b=True)
    w = s == '冬'; h = hx[0] if w else hx[-1]; d = 1 if w else -1; a = 6 if w else 314; e = 314 if w else 6
    o += arrow((a, Y - 22), (h - 46 * d, Y - 34), BLU, 4, 8) + tx(a + 36 * d, Y - 52, 'しめった風', 12, BLU, b=True) + f'<text x="{h - 16 * d}" y="{Y - 58}" font-size="25" text-anchor="middle" dominant-baseline="central" font-family="Noto Color Emoji">{"🌨️" if w else "🌧️"}</text>' + tx(h - 14 * d, Y - 80, '雪が多い' if w else '雨が多い', 12.5, RED, b=True) + arrow((h + 36 * d, Y - 34), (e, Y - 22), ORG, 4, 8) + tx(e - 42 * d, Y - 48, 'かわいた風', 12, ORG, b=True)
    return fit(o + tx(160, -14, f'{s}の季節風（{"北西" if w else "南東"}から）', 13.5, NAV, b=True), [(0, -20), (W, Y + 32)], 4, z)
def yamase(z=1.0): return hs(mp('奥羽山脈', '青森 岩手 宮城', reg='東北', W=170), ef('🌬️|やませ\n（夏・北東の風）', '🥶|気温が\n上がらない', '🌾|冷害', hl=0, z=.95))
def tl(s, hl='', z=1.0):
    """年表（たて）。'1868 明治維新|1871 廃藩置県'。hl＝赤くする言葉"""
    L = [t.split(' ', 1) for t in s.split('|')]; o = ln((52, 4), (52, len(L) * 22 - 6), NAV, 3); w = 0
    for i, (y, t) in enumerate(L): on = bool(hl) and hl in t; Y = i * 22 + 10; o += tx(43, Y, y, 12.5, RED if on else NAV, 'end', b=True) + dt((52, Y), RED if on else NAV, 5 if on else 3.6) + tx(62, Y, t, 12.8, RED if on else INK, 'start', b=on); w = max(w, len(t) * 13)
    return fit(o, [(0, 0), (66 + w, len(L) * 22)], 3, z)
def pyr(a, b, z=1.0):
    """人口ピラミッド 富士山型・つぼ型。a,b＝題（下に書く文）"""
    o = ''
    for k, (t, P) in enumerate(((a, (46, 40, 34, 28, 22, 16, 10, 5)), (b, (16, 19, 22, 25, 28, 27, 24, 15)))):
        cx = 60 + k * 150
        for i, w in enumerate(P): y = 98 - i * 13; c = '#FBD9B5' if i < 2 else '#F9D0D8' if i < 6 else '#9CC9EC'; o += f'<rect x="{cx - w}" y="{y - 13}" width="{2 * w}" height="13" fill="{c}" stroke="#667" stroke-width=".8"/>'
        o += ln((cx, -6), (cx, 98), '#667', 1) + tx(cx, 110, t, 12.5, NAV, b=True)
    return fit(o + tx(135, 90, '子ども', 11, ORG, b=True) + tx(135, 45, '働く人', 11, '#B0305A', b=True) + tx(135, 6, 'お年寄り', 11, BLU, b=True), [(0, -8), (270, 116)], 4, z)
