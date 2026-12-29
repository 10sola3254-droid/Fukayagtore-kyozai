"""世界地図の図（すべて自作）。国の形は wj.json（Natural Earth 1:50m＝パブリックドメイン。world-atlas（ISC）から tools/smartwork/mk_world.py で簡略化）。
 wm('イギリス インド 清', arr='イギリス>インド:綿織物 インド>清:アヘン')   … 国をぬる・矢印
 wm('', pins='南京 香港', box='東アジア')                                   … 都市に印
 国の名前は NM（日本語 → wj.json の名前）。歴史の国（清・朝鮮・ソ連など）も入れてある。"""
import json, math, os, re
from rg import *
WJ = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wj.json'), encoding='utf-8'))
for _n, _R in WJ.items():      # 日付変更線をまたぐ形（ロシアなど）は、経度をつなげておく
    for _r in _R:
        if max(p[0] for p in _r) - min(p[0] for p in _r) > 300:
            for p in _r:
                if p[0] < 0: p[0] += 360
NM = {}
def nm(s):
    for l in s.strip().split('\n'):
        a, b = l.split('=', 1)
        for j in a.split('＝'): NM[j.strip()] = [x.strip() for x in b.split(',')]
nm('''
日本=Japan
中国＝清＝中華民国＝中華人民共和国＝明＝元＝宋＝唐＝隋＝漢＝秦=China
朝鮮＝朝鮮国＝高麗＝新羅＝大韓帝国=North Korea,South Korea
韓国＝大韓民国=South Korea
北朝鮮=North Korea
台湾=Taiwan
モンゴル=Mongolia
ロシア＝ソ連＝ソビエト連邦＝ロシア連邦=Russia
インド=India
ベトナム=Vietnam
タイ＝シャム=Thailand
フィリピン=Philippines
インドネシア=Indonesia
マレーシア=Malaysia
シンガポール=Singapore
ミャンマー=Myanmar
カンボジア=Cambodia
ラオス=Laos
パキスタン=Pakistan
バングラデシュ=Bangladesh
スリランカ=Sri Lanka
ネパール=Nepal
サウジアラビア=Saudi Arabia
イラン=Iran
イラク=Iraq
トルコ＝オスマン帝国=Turkey
イスラエル=Israel
アラブ首長国連邦=United Arab Emirates
カザフスタン=Kazakhstan
イギリス=United Kingdom
フランス=France
ドイツ＝プロイセン=Germany
イタリア=Italy
スペイン=Spain
ポルトガル=Portugal
オランダ=Netherlands
ベルギー=Belgium
スイス=Switzerland
オーストリア=Austria
ポーランド=Poland
ギリシャ=Greece
スウェーデン=Sweden
ノルウェー=Norway
フィンランド=Finland
デンマーク=Denmark
アイルランド=Ireland
アイスランド=Iceland
ウクライナ=Ukraine
ハンガリー=Hungary
チェコ=Czechia
ルーマニア=Romania
ブルガリア=Bulgaria
ルクセンブルク=Luxembourg
スロバキア=Slovakia
クロアチア=Croatia
エストニア=Estonia
ラトビア=Latvia
リトアニア=Lithuania
ベラルーシ=Belarus
チュニジア=Tunisia
ニジェール=Niger
マリ=Mali
チャド=Chad
セネガル=Senegal
カメルーン=Cameroon
ウガンダ=Uganda
ルワンダ=Rwanda
ソマリア=Somalia
アンゴラ=Angola
モザンビーク=Mozambique
ジンバブエ=Zimbabwe
ナミビア=Namibia
ギニア=Guinea
リベリア=Liberia
ガボン=Gabon
コンゴ共和国=Congo
モーリタニア=Mauritania
ブルキナファソ=Burkina Faso
ジャマイカ=Jamaica
ハイチ=Haiti
パナマ=Panama
グアテマラ=Guatemala
コスタリカ=Costa Rica
パラグアイ=Paraguay
ウルグアイ=Uruguay
アフガニスタン=Afghanistan
シリア=Syria
クウェート=Kuwait
カタール=Qatar
オマーン=Oman
イエメン=Yemen
ウズベキスタン=Uzbekistan
セルビア=Serbia
エジプト=Egypt
南アフリカ共和国＝南アフリカ=South Africa
ナイジェリア=Nigeria
ケニア=Kenya
エチオピア=Ethiopia
ガーナ=Ghana
コートジボワール=Côte d'Ivoire
アルジェリア=Algeria
モロッコ=Morocco
リビア=Libya
コンゴ民主共和国=Dem. Rep. Congo
ザンビア=Zambia
ボツワナ=Botswana
タンザニア=Tanzania
マダガスカル=Madagascar
スーダン=Sudan
南スーダン=S. Sudan
アメリカ＝アメリカ合衆国=United States of America
カナダ=Canada
メキシコ=Mexico
キューバ=Cuba
ブラジル=Brazil
アルゼンチン=Argentina
チリ=Chile
ペルー=Peru
コロンビア=Colombia
ベネズエラ=Venezuela
エクアドル=Ecuador
ボリビア=Bolivia
オーストラリア=Australia
ニュージーランド=New Zealand
パプアニューギニア=Papua New Guinea
フィジー=Fiji
''')
YOMI = dict(清='しん', 明='みん', 元='げん', 宋='そう', 唐='とう', 隋='ずい', 漢='かん', 秦='しん', 朝鮮='ちょうせん', 高麗='こうらい', 新羅='しらぎ', 中国='ちゅうごく', 台湾='たいわん', 韓国='かんこく', 日本='にっぽん', 南アフリカ共和国='みなみアフリカきょうわこく', 北朝鮮='きたちょうせん', 中華民国='ちゅうかみんこく', 朝鮮国='ちょうせんこく', 大韓帝国='だいかんていこく', ソ連='それん', 満州='まんしゅう', 遼東半島='リャオトン', 山東半島='シャントン', 樺太='からふと', 琉球='りゅうきゅう', 南京='ナンキン', 上海='シャンハイ', 香港='ホンコン', 北京='ペキン', 旅順='りょじゅん', 奉天='ほうてん', 漢城='かんじょう', 釜山='プサン', 天津='テンシン', 広州='こうしゅう', 重慶='じゅうけい', 対馬='つしま', 蝦夷地='えぞち', 千島列島='ちしま', 真珠湾='しんじゅわん', 喜望峰='きぼうほう', 大西洋='たいせいよう', 太平洋='たいへいよう')
# 国名を置く所（大きい国・形がかたよる国）
LP = {'United States of America': (-100, 39), 'Russia': (95, 61), 'Canada': (-106, 58), 'China': (104, 35), 'India': (79, 22), 'Brazil': (-53, -10), 'Australia': (134, -25), 'Japan': (138.5, 36.5), 'United Kingdom': (-1.8, 53), 'France': (2.5, 46.6), 'Norway': (9, 61), 'Indonesia': (114, -1), 'North Korea': (127, 40), 'South Korea': (127.8, 36.3), 'Chile': (-71, -33), 'Portugal': (-8.2, 39.6), 'Netherlands': (5.6, 52.3), 'Spain': (-3.5, 40), 'Italy': (12.5, 42.8), 'Germany': (10.3, 51), 'Vietnam': (107.8, 14.5), 'Malaysia': (102, 4), 'New Zealand': (172, -42.5), 'Greece': (22, 39.3), 'Turkey': (34, 39), 'Mexico': (-102, 23.5), 'Argentina': (-65, -36), 'Egypt': (29.5, 26.5), 'Philippines': (122, 13), 'Denmark': (9.3, 56)}
# 都市・場所：名前 → (経度, 緯度, 文字の向き)
WP = {}
def wp(s):
    for l in s.strip().split('\n'):
        n, xy, *d = l.split(); lo, la = map(float, xy.split(',')); WP[n] = (lo, la, d[0] if d else 'e')
wp('''
南京 118.8,32.06 e
上海 121.47,31.23 e
香港 114.17,22.3 s
北京 116.4,39.9 n
旅順 121.26,38.8 w
大連 121.6,38.9 e
奉天 123.43,41.8 n
満州 126,45.5 n
遼東半島 122.3,39.8 w
山東半島 120.5,36.8 w
漢城 126.98,37.57 w
釜山 129.07,35.18 e
天津 117.2,39.1 e
広州 113.26,23.13 w
重慶 106.55,29.56 w
柳条湖 123.5,41.9 n
盧溝橋 116.2,39.85 w
樺太 142.8,49.5 e
千島列島 150.5,46.5 e
琉球 127.7,26.3 e
台湾 121,23.7 e
サラエボ 18.4,43.86 s
ベルサイユ 2.13,48.8 w
パリ 2.35,48.86 n
ロンドン -0.12,51.5 n
ベルリン 13.4,52.52 n
ローマ 12.5,41.9 s
モスクワ 37.6,55.75 n
ワシントン -77.03,38.9 e
ニューヨーク -74,40.7 e
ポーツマス -70.76,43.07 e
真珠湾 -157.95,21.35 n
ハワイ -157.5,20.8 s
喜望峰 18.5,-34.35 s
カリカット 75.78,11.25 w
ゴア 73.9,15.4 w
マラッカ 102.25,2.2 s
マカオ 113.55,22.2 w
マニラ 120.98,14.6 e
エルサレム 35.2,31.77 e
メッカ 39.8,21.4 e
ジュネーブ 6.14,46.2 s
ポツダム 13.06,52.4 w
ヤルタ 34.16,44.5 s
スターリングラード 44.5,48.7 e
ノルマンディー -0.6,49.3 n
ミッドウェー -177.4,28.2 n
広島 132.45,34.4 w
長崎 129.87,32.75 w
''')
BOX = {'世界': (-25, -56, 335, 78), 'アジア': (26, -11, 150, 56), '東アジア': (98, 18, 150, 54), 'ヨーロッパ': (-24, 34, 44, 71), '西ヨーロッパ': (-12, 35, 22, 60), 'アフリカ': (-20, -36, 53, 38), '北アメリカ': (-168, 6, -52, 74), '南アメリカ': (-84, -56, -33, 14), 'オセアニア': (110, -48, 182, 2),
       '日本周辺': (118, 24, 152, 50), '東南アジア': (90, -11, 142, 29), '西アジア': (25, 11, 78, 44), '南アジア': (60, 5, 99, 38), 'ユーラシア': (-12, 5, 150, 72), '太平洋': (95, -48, 292, 64), '大西洋': (-100, -40, 30, 66), '北半球': (-25, 0, 335, 78), 'アメリカ東部': (-100, 24, -64, 50)}
def _cent(n):
    if n in LP: return LP[n]
    r = WJ[n][0]; return sum(p[0] for p in r) / len(r), sum(p[1] for p in r) / len(r)
def _pt(t):
    """名前 → (経度, 緯度)。都市 → 国の順にさがす"""
    if t in WP: return WP[t][:2]
    if t in NM: c = [_cent(e) for e in NM[t]]; return sum(p[0] for p in c) / len(c), sum(p[1] for p in c) / len(c)
    raise KeyError(t)
def _box(P):
    if not P: return '世界'
    best = None
    for k in [x for x in ('西ヨーロッパ', '日本周辺', '東アジア', 'ヨーロッパ', 'ヨーロッパ広', '南アメリカ', '東南アジア', '西アジア', '南アジア', 'アメリカ東部', 'オセアニア', 'アフリカ', '北アメリカ', 'アジア', 'ユーラシア') if x in BOX]:
        b = BOX[k]; mx, my = (b[2] - b[0]) * .08, (b[3] - b[1]) * .08
        if all(b[0] + mx <= x <= b[2] - mx and b[1] + my <= y <= b[3] - my for x, y in P): return k
    return '世界'
DEF = [250, None]      # 幅・高さの上限（hz.auto が、カードの大きさに合わせて変える）
def wm(hl='', box=None, pins='', arr='', sub='', W=None, note='', label=True, z=1.0, H=None):
    """世界地図。hl＝赤くぬる国、sub＝うすくぬる国、pins＝都市・場所、arr＝'A>B:文字 …'（矢印）"""
    if W is None: W, H = DEF[0], H or DEF[1]
    hl, sub, pins = hl.split(), sub.split(), pins.split(); A = [re.match(r'(.+?)>(.+?)(?::(.*))?$', t).groups() for t in arr.split()]
    box = box or _box([_pt(t) for t in hl + sub + pins]); b = BOX[box]; world = b[2] - b[0] > 300
    k = math.cos(math.radians((b[1] + b[3]) / 2)) if not world else .82; s = W / ((b[2] - b[0]) * k); Hh = (b[3] - b[1]) * s
    if H and Hh > H: s *= H / Hh; W = (b[2] - b[0]) * k * s; Hh = H
    def X(lo, la):
        if world and lo < b[0]: lo += 360
        return (lo - b[0]) * k * s, (b[3] - la) * s
    en_hl = {e for t in hl for e in NM[t]}; en_sub = {e for t in sub for e in NM[t]}; cid = f'w{abs(hash((box, tuple(hl), tuple(pins), W, arr))) % 9999999}'
    o = f'<clipPath id="{cid}"><rect width="{W:.0f}" height="{Hh:.0f}"/></clipPath><rect width="{W:.0f}" height="{Hh:.0f}" fill="#DDEEFA"/><g clip-path="url(#{cid})">'; top = ''
    for n, R in WJ.items():
        if n == 'Antarctica': continue
        d = ''
        for r in R:
            lo0, lo1 = min(p[0] for p in r), max(p[0] for p in r); la0, la1 = min(p[1] for p in r), max(p[1] for p in r)
            if la1 < b[1] or la0 > b[3]: continue
            for off in (-360, 0, 360):
                if lo1 + off < b[0] or lo0 + off > b[2]: continue
                if (lo1 - lo0) * k * s < 1.2 and (la1 - la0) * s < 1.2: continue      # 点より小さい島は かかない
                Q = []      # 0.8px より近い点は まとめる（小さい地図なので。PDFを軽くする）
                for x, y in r:
                    q = ((x + off - b[0]) * k * s, (b[3] - y) * s)
                    if not Q or abs(q[0] - Q[-1][0]) + abs(q[1] - Q[-1][1]) > .8: Q.append(q)
                if len(Q) >= 3: d += 'M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in Q) + 'Z'
        if not d: continue
        on = n in en_hl; sb = n in en_sub; p = f'<path d="{d}" fill="{"#FFB38A" if on else "#FFE9A0" if sb else "#F7F3E3"}" stroke="{RED if on else "#A9A99A"}" stroke-width="{1.3 if on else .5}" stroke-linejoin="round"/>'
        if on: top += p
        else: o += p
    o += top + '</g>'; lb = ''; used = []
    def put(x, y, t, c=RED, size=12, a='middle', skip=False):      # skip＝入りきらない国名は書かない（色だけ）
        yo = YOMI.get(t); w = max(len(t) * size, len(yo or '') * 6.5); l = x - w / 2 if a == 'middle' else x if a == 'start' else x - w
        l = min(max(l, 2), W - w - 2); y = min(max(y, 14 if yo else 8), Hh - 8)
        for _ in range(5):
            u = next((u for u in used if l < u[2] + 2 and l + w > u[0] - 2 and abs(y - u[1]) < size + (8 if yo else 2)), None)
            if not u: break
            y = u[1] + (size + 9 if y >= u[1] else -size - 9)
        if skip and (y > Hh - 5 or y < 5 or any(l < v[2] and l + w > v[0] and abs(y - v[1]) < size for v in used)): return ''
        used.append((l, y, l + w)); cx = l + w / 2
        return (tx(cx, y - size * .5 - 4, yo, 7, '#444') if yo else '') + f'<text x="{cx:.1f}" y="{y:.1f}" font-size="{size}" fill="{c}" text-anchor="middle" dominant-baseline="central" font-weight="bold" stroke="#fff" stroke-width="3" paint-order="stroke">{t}</text>'
    for t in pins:
        lo, la, d = WP[t]; m = X(lo, la); o += dt(m, RED, 4) + f'<circle cx="{m[0]:.1f}" cy="{m[1]:.1f}" r="7" fill="none" stroke="{RED}" stroke-width="1.4"/>'; dx, dy, a = dict(n=(0, -13, 'middle'), s=(0, 14, 'middle'), e=(9, 0, 'start'), w=(-9, 0, 'end'))[d]; lb += put(m[0] + dx, m[1] + dy, t, RED, 12, a)
    if label:      # 国の名前は、場所の名前のあとに置く（重なったら国の名前のほうをずらす。場所があるときは少し小さく）
        for t in hl: lb += put(*X(*_pt(t)), t, RED, (12.5 if not world else 11) if not pins else 10.5, skip=len(hl) > 1)
        for t in sub: lb += put(*X(*_pt(t)), t, '#7a5a00', 11 if not pins else 10)
    for f, t, s_ in A:
        p, q = X(*_pt(f)), X(*_pt(t)); mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2; L = math.hypot(q[0] - p[0], q[1] - p[1]) or 1; nx, ny = -(q[1] - p[1]) / L, (q[0] - p[0]) / L; c = (mx + nx * L * .18, my + ny * L * .18)
        e = (q[0] - (q[0] - c[0]) / (math.hypot(q[0] - c[0], q[1] - c[1]) or 1) * 10, q[1] - (q[1] - c[1]) / (math.hypot(q[0] - c[0], q[1] - c[1]) or 1) * 10)
        o += f'<path d="M{p[0]:.1f},{p[1]:.1f} Q{c[0]:.1f},{c[1]:.1f} {e[0]:.1f},{e[1]:.1f}" fill="none" stroke="{BLU}" stroke-width="2.6"/>' + arrow((c[0] * .25 + e[0] * .75, c[1] * .25 + e[1] * .75), q, BLU, 2.6, 8)
        if s_: lb += f'<text x="{c[0] * .5 + mx * .5:.1f}" y="{c[1] * .5 + my * .5:.1f}" font-size="11.5" fill="{BLU}" text-anchor="middle" dominant-baseline="central" font-weight="bold" stroke="#fff" stroke-width="3.2" paint-order="stroke">{s_}</text>'
    f = fit(o + lb + f'<rect width="{W:.0f}" height="{Hh:.0f}" fill="none" stroke="#7FA6C4"/>', [(0, 0), (W, Hh)], 2, z)
    return cap(f, note) if note else f
