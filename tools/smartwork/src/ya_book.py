"""やさしい教科書：教科書の画像に「問いと答え・心情・ポイント・表現・語句」の書きこみと、場面マップ（いまここ）を入れる。
  python3 src/ya_book.py merosu 教科書画像フォルダ(tb) 出力フォルダ [確かめ用の画像フォルダ]
中身は src/ya_<名前>.py（A＝書きこみ、SCENES＝場面、SUM＝ページの一言、HEAD・TAIL＝前後のページのHTML）。
本文の場所は kk_book.py と同じしくみ（OCR＋文字のマス目）でさがす。ページは自動でさがす（p= で指定もできる）。"""
import sys, os, re, io, math, importlib, functools, numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE]
import kk_book as kb
FD = '/home/claude/fonts/'          # KleeOne-SemiBold.ttf（google/fonts の ofl/kleeone）と BIZ UDPゴシック
@functools.lru_cache(None)
def font(n, z): return ImageFont.truetype(FD + n, z)
KL = lambda z: font('KleeOne-SemiBold.ttf', z); BZ = lambda z: font('BIZUDPGothic-Bold.ttf', z)
KIND = {'Q': ('問い', '#C00000'), 'K': ('心情', '#1565C0'), 'R': ('ポイント', '#2E7D32'), 'H': ('表現', '#7B3FA0'), 'G': ('語句', '#666666')}
RED, INK, NAVY, ORG = '#C00000', '#222222', '#1F4E79', '#C07000'
W = 1500

# ---- 中身を書くための部品（ya_*.py で使う） ----
def Q(t, q, a, star=0, typ='', p=None): return dict(k='Q', t=t, q=q, a=a, star=star, typ=typ, p=p)
def K(t, n, p=None): return dict(k='K', t=t, n=n, p=p)
def R(t, n, p=None): return dict(k='R', t=t, n=n, p=p)
def H(t, n, p=None): return dict(k='H', t=t, n=n, p=p)
def G(t, n, p=None): return dict(k='G', t=t, n=n, p=p)
def C(t, p=None): return dict(k='C', t=t, p=p)          # 前の書きこみの続き（線・マーカーだけ）
def S(t, n, p=None): return dict(k='S', t=t, n=n, p=p)   # 場面 n の始まり

def segs(s, base=INK):
    """**…** は赤"""
    return [(x, RED if i % 2 else base) for i, x in enumerate(s.split('**')) if x]
def wrap(sg, f, w):
    L = [[]]; cur = 0
    for t, c in sg:
        for ch in re.findall(r'[0-9A-Za-z.]+|.|\n', t):          # 数字・英字は途中で切らない
            if ch == '\n': L.append([]); cur = 0; continue
            cw = f.getlength(ch)
            if cur + cw > w and ch not in '、。」）？！…ー』': L.append([]); cur = 0
            L[-1].append((ch, c)); cur += cw
    return L
def put(d, x, y, L, f, lh):
    for ln in L:
        xx = x
        for ch, c in ln: d.text((xx, y), ch, c, f); xx += f.getlength(ch)
        y += lh
    return y
def chip(d, cx, cy, n, col, r=15):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), col, '#ffffff', 2); d.text((cx, cy + 1), str(n), '#ffffff', BZ(19 if n < 10 else 16), anchor='mm')

def card(a, n):
    """書きこみ1つ → 画像"""
    k = a['k']; name, col = KIND[k]; w = {'Q': 368, 'G': 262}.get(k, 304); pad = 11; f = KL(25); lh = 33; iw = w - pad * 2
    if k == 'Q': body = wrap([('問 ', NAVY)] + segs(a['q']), f, iw) + wrap([('答 ', RED)] + [(x, RED if c == INK else '#8A0000') for x, c in segs(a['a'])], f, iw)
    else: body = wrap(segs(a['n']), f, iw)
    h = 40 + len(body) * lh + pad; I = Image.new('RGB', (w, h), '#ffffff'); d = ImageDraw.Draw(I)
    d.rounded_rectangle((1, 1, w - 2, h - 2), 12, '#FFFDF4' if k == 'Q' else '#ffffff', col, 3)
    chip(d, pad + 15, 22, n, col); d.text((pad + 36, 10), name, col, BZ(20)); x = pad + 40 + BZ(20).getlength(name)
    if a.get('typ'): t = a['typ']; tw = BZ(16).getlength(t) + 12; d.rounded_rectangle((x, 11, x + tw, 33), 6, None, col, 2); d.text((x + 6, 14), t, col, BZ(16)); x += tw + 6
    if a.get('star'): d.text((w - pad, 11), '★' * a['star'], ORG, BZ(18), anchor='ra')
    put(d, pad, 40, body, f, lh); return I

def rows(items, gap=8):
    """横にならべる。行の中では本文の行の真上（真下）に近づけ、重なったらずらす。入りきらなければ行をふやす"""
    items = sorted(items, key=lambda z: -z['x']); n = 1
    while True:
        R_ = [items[i::n] for i in range(n)]
        if all(sum(z['im'].width + gap for z in r) + gap <= W for r in R_): break
        n += 1
    y = 0
    for r in R_:
        r.sort(key=lambda z: z['x']); left = gap
        for z in r: z['bx'] = max(left, z['x'] - z['im'].width / 2); left = z['bx'] + z['im'].width + gap
        right = W - gap
        for z in reversed(r): z['bx'] = min(z['bx'], right - z['im'].width); right = z['bx'] - gap
        for z in r: z['by'] = y
        y += max(z['im'].height for z in r) + gap
    return y

class Doc: pass
def load(base, pages):
    kb.BASE = base; D = Doc(); D.pages = list(pages)
    D.im = {p: Image.open(f'{base}/c/{kb.IDX[p]:03d}.png').convert('RGB') for p in pages}
    D.ch = {p: kb.page_chars(kb.IDX[p], D.im[p].height) for p in pages}; D.grid = {}
    for p in pages: D.grid[p] = kb.Grid(D.im[p]); D.grid[p].pitch(D.ch[p])
    D.S = {p: ''.join(x[4][0] for x in D.ch[p]).translate(kb.NORM) for p in pages}
    return D
def locate(D, a):
    text = a['t'] if '==' in a['t'] else '==' + a['t'] + '=='
    q = re.sub(r'\s', '', text.split('…')[0].replace('==', '')).translate(kb.NORM)
    cand = [a['p']] if a.get('p') else [p for p in D.pages if any(q[i:i + 3] in D.S[p] for i in range(len(q) - 2))] or D.pages
    p = min(cand, key=lambda p: kb.align(q, D.S[p])[0]) if len(cand) > 1 else cand[0]
    r, g = kb.spans(p, text, D.im[p].height, D.ch[p], D.grid[p]); return p, r, [s for G_ in g for s in G_]

BARNOTE = ['']
def scene_bar(SC, cur, title):
    I = Image.new('RGB', (W, 128), '#ffffff'); d = ImageDraw.Draw(I); n = len(SC); cw = (W - 16) / n
    d.text((10, 5), f'{title}　場面マップ', NAVY, BZ(21)); d.text((W - 10, 8), BARNOTE[0], '#666666', BZ(17), anchor='ra')
    for i, (t, m) in enumerate(SC):
        x0 = 8 + cw * i; x1 = x0 + cw - 4; on = (i + 1) in cur; done = (i + 1) < min(cur)
        fill = NAVY if on else '#DCE6F1' if done else '#F1F1F1'; tc = '#ffffff' if on else NAVY if done else '#888888'
        d.polygon([(x0, 34), (x1 - 14, 34), (x1, 62), (x1 - 14, 90), (x0, 90), (x0 + 14, 62)] if i else [(x0, 34), (x1 - 14, 34), (x1, 62), (x1 - 14, 90), (x0, 90)], fill)
        fz = (24 if len(t) <= 5 else 20) if n > 6 else 24; d.text(((x0 + x1) / 2 + 4, 62), f'{"①②③④⑤⑥⑦⑧⑨⑩"[i]}{t}', tc, BZ(fz), anchor='mm')
        d.text(((x0 + x1) / 2, 109), m, '#1565C0' if on else '#8794a3', BZ(21 if on else 18), anchor='mm')
    return I

def compose(D, p, anns, flags, cur, M, pno):
    I0 = D.im[p]; Hh = I0.height; a = np.asarray(I0).copy(); m = np.zeros(a.shape[:2], bool)
    for an in anns:
        if an['kk'] == 'Q':
            for x, y0, y1 in an['seg']: m[max(0, int(y0)):int(y1), max(0, int(x - 19)):int(x + 19)] = 1
    a[m] = (a[m].astype(np.uint16) * np.array([255, 240, 140], np.uint16) // 255).astype(np.uint8); I = Image.fromarray(a); d = ImageDraw.Draw(I)
    ys = [c[1] for c in D.ch[p]] + [c[3] for c in D.ch[p]]; top, bot = min(ys), max(ys)
    for an in anns:          # 問い以外は、行の左に色の線
        if an['kk'] == 'Q': continue
        col = KIND[an['kk']][1]
        for x, y0, y1 in an['seg']:
            if an['kk'] == 'G':
                for yy in range(int(y0), int(y1) - 6, 14): d.line((x - 23, yy, x - 23, yy + 8), col, 5)
            else: d.line((x - 23, y0 + 2, x - 23, y1 - 2), col, 5)
    # 番号の丸：始まりの右どなり
    main = [an for an in anns if an['k'] != 'C']; two = kb.GR == '1' and kb.IDX[p] in kb.TWO; bl = lambda y: int(two and y > .48 * Hh)
    main.sort(key=lambda z: (bl(z['seg'][0][1]), -z['seg'][0][0], z['seg'][0][1])); used = []
    for n, an in enumerate(main, 1):
        x, y0, _ = an['seg'][0]; cx, cy = x + 34, y0 + 16
        while any(abs(cx - ux) < 28 and abs(cy - uy) < 32 for ux, uy in used): cy += 33
        used.append((cx, cy)); chip(d, min(W - 17, cx), cy, n, KIND[an['k']][1]); an['no'] = n
        an['x'] = x; an['ym'] = (an['seg'][0][1] + an['seg'][0][2]) / 2; an['im'] = card(an, n)
    for x, y0, n in flags:          # 場面の切れ目：行の右に点線
        bt = .47 * Hh if two and not bl(y0) else bot
        for yy in range(int(max(top - 6, y0 - 10 if y0 > top + 80 else 0)), int(bt), 22): d.line((x + 37, yy, x + 37, yy + 12), ORG, 4)
        if y0 > top + 80: d.line((x - 20, y0 - 8, x + 37, y0 - 8), ORG, 4)
    # 下を切る：脚注の終わりまで（ページ番号は付けなおす）
    ink = (D.grid[p].ink[:, 30:-30] > 70).sum(1); y = int(.752 * Hh); end = y; blank = 0; seen = False
    for yy in range(y, int(.955 * Hh)):
        if ink[yy] > 2: end = yy; blank = 0; seen = True
        else:
            blank += 1
            if seen and blank > 80: break
    if kb.IDX[p] in kb.TWO: end = max(np.where(ink[:int(.985 * Hh)] > 2)[0])
    I = I.crop((0, 0, W, min(Hh, end + 22)))
    # 上と下に書きこみを分ける
    mid = (top + bot) / 2; T = [z for z in main if z['ym'] < mid]; B = [z for z in main if z['ym'] >= mid]
    while len(T) - len(B) > 2: z = max(T, key=lambda z: z['ym']); T.remove(z); B.append(z)
    while len(B) - len(T) > 2: z = min(B, key=lambda z: z['ym']); B.remove(z); T.append(z)
    hT = rows(T) if T else 0
    for z in T: z['pos'] = (z['bx'], z['by'])
    hB = rows(B) if B else 0
    bar = scene_bar(M.SCENES, cur, M.TITLE); fl = 46 if flags else 8; foot = 100
    Cv = Image.new('RGB', (W, bar.height + hT + fl + I.height + hB + 8 + foot), '#ffffff'); d = ImageDraw.Draw(Cv); Cv.paste(bar, (0, 0)); y = bar.height
    d.rectangle((0, y - 4, W, y + hT + fl), '#F4F8FC')
    for z in T: Cv.paste(z['im'], (int(z['pos'][0]), int(y + 4 + z['pos'][1])))
    y += hT
    fx = []
    for x, y0, n in flags:
        t = f'▼ 場面{"①②③④⑤⑥⑦⑧⑨⑩"[n - 1]} {M.SCENES[n - 1][0]}'; tw = BZ(22).getlength(t) + 20; x0 = min(W - tw - 6, max(6, x + 37 - tw + 30))
        while any(x0 < b and a < x0 + tw + 8 for a, b in fx) and x0 > 0: x0 -= 10
        fx.append((x0, x0 + tw + 8)); d.rounded_rectangle((x0, y + 6, x0 + tw, y + 40), 8, ORG); d.text((x0 + 10, y + 11), t, '#ffffff', BZ(22))
    y += fl; Cv.paste(I, (0, y)); y += I.height
    d.rectangle((0, y, W, y + hB + 8), '#F4F8FC')
    for z in B: Cv.paste(z['im'], (int(z['bx']), int(y + 6 + z['by'])))
    y += hB + 8; d.line((0, y, W, y), NAVY, 3)
    s = M.SUM.get(p, '')
    if s:
        d.rounded_rectangle((10, y + 14, 196, y + 52), 8, NAVY); d.text((103, y + 34), 'このページは', '#ffffff', BZ(21), anchor='mm'); put(d, 208, y + 15, wrap(segs(s), KL(27), W - 420), KL(27), 34)
    d.text((W - 12, y + 22), f'教科書 p.{p}', '#666666', BZ(19), anchor='ra'); d.text((W / 2, y + 82), f'- {pno} -', '#444444', BZ(19), anchor='mm')
    return Cv

def html_pdf(html, out):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path='/usr/bin/google-chrome'); g = b.new_page(); g.set_content(html); g.wait_for_timeout(300)
        g.pdf(path=out, format='A4', print_background=True, margin=dict(top='0', bottom='0', left='0', right='0')); b.close()

def mk_head(M):
    """INFO から「読む前」のページを作る"""
    import ya_merosu as mm
    I = M.INFO; kn = KIND['K'][0]; fl = I['flow']; n = len(fl)
    h = mm.CSS + f'<div class="pg"><div class="hd"><b>中{kb.GR} 国語</b><span>やさしい教科書　{M.TITLE}（{I["author"]}）</span><small>教科書 {I["pages"]}</small></div>'
    h += '<h2>この教材の読み方（3回読む）</h2><div class="row"><div class="cd"><i>1</i><b>流れをつかむ</b><br>上の「場面マップ」と、下の「このページは」だけを見て読む。</div><div class="cd"><i>2</i><b>色の所を読む</b><br>黄色マーカーと色の線の所で止まり、同じ番号のメモを読む。</div><div class="cd"><i>3</i><b>答えをかくす</b><br>メモの「答」を手でかくして、自分で言えるかためす。</div></div>'
    h += f'<h2>色と記号のきまり（全ページ同じ）</h2><table><tr><td><span class="mk">黄色マーカー</span>＋<span class="r">赤い番号</span>＝<b>問い</b>の答えになる所</td><td><span class="ln" style="background:#1565C0"></span><span class="b">青い線</span>＝<b>{kn}</b></td><td><span class="ln" style="background:#2E7D32"></span><span class="g">緑の線</span>＝<b>ポイント</b>（理由・できごと）</td></tr><tr><td><span class="ln" style="background:#7B3FA0"></span><span class="pu">むらさきの線</span>＝<b>表現</b>（たとえ・情景）</td><td><span class="ln" style="background:#666"></span>灰色の点線＝<b>語句</b>の意味</td><td><span class="o">★★★</span>＝テストによく出る　<span class="o">┆</span>＝場面の切れ目</td></tr></table>'
    if I.get('people'):
        h += f'<h2>{I.get("peoplehead", "登場人物")}</h2><div class="row" style="flex-wrap:wrap">' + ''.join(f'<div class="cd" style="border-color:{c};min-width:30%"><b style="color:{c}">{a}</b><br>{b}</div>' for a, b, c in I['people']) + '</div>'
        h += ''.join(f'<div style="margin:3px 4px">{x}</div>' for x in I.get('rel', []))
    h += f'<h2>{I.get("flowtitle", "話の流れ")}</h2><table><tr>' + ''.join(f'<th>{x}</th>' for x in I['flowhead']) + '</tr>' + ''.join('<tr>' + ''.join(f'<td{" class=b" if j == len(r) - 1 else ""}>{"<b>" + x + "</b>" if j == 0 else x}</td>' for j, x in enumerate(r)) + '</tr>' for r in fl) + '</table>'
    if I.get('curve'):
        ys, up, dn, notes = I['curve']; X = [50 + (618 / (n - 1)) * i for i in range(n)]; Y = [160 - y * 1.3 for y in ys]
        h += f'<h2>{I.get("curvetitle", "気持ちの線（心情曲線）")}</h2><svg viewBox="0 0 718 200" width="100%"><rect x="1" y="1" width="716" height="198" rx="8" fill="#F4F8FC" stroke="#9bb0c6"/><text x="10" y="16" font-size="12.5" fill="#555">↑ {up}</text><text x="10" y="176" font-size="12.5" fill="#555">↓ {dn}</text><polyline points="' + ' '.join(f'{x:.0f},{y:.0f}' for x, y in zip(X, Y)) + '" fill="none" stroke="#1565C0" stroke-width="4" stroke-linejoin="round"/>'
        h += ''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="7" fill="#1565C0"/><text x="{x:.0f}" y="{y - 13:.0f}" font-size="13" font-weight="bold" text-anchor="middle" fill="#1565C0">{fl[i][-1][:9]}</text><text x="{x:.0f}" y="192" font-size="12.5" text-anchor="middle" fill="#1F4E79">{fl[i][0][:8]}</text>' for i, (x, y) in enumerate(zip(X, Y)))
        h += ''.join(f'<text x="{x}" y="{y}" font-size="12.5" fill="#C00000">{t}</text>' for x, y, t in notes) + '</svg>'
    return h + ''.join(I.get('headextra', [])) + '<div class="no">- 1 -</div></div>'
def _tb(title, head, rows_): return f'<h2>{title}</h2><table>' + ('<tr>' + ''.join(f'<th>{x}</th>' for x in head) + '</tr>' if head else '') + ''.join('<tr>' + ''.join((f'<th>{x[1:]}</th>' if x[:1] == '#' else f'<td>{x}</td>') for x in r) + '</tr>' for r in rows_) + '</table>'
def _r(s): return re.sub(r'\*\*(.+?)\*\*', r'<span class="r">\1</span>', s)
def mk_tail(M):
    import ya_merosu as mm
    I = M.INFO; t = mm.CSS + f'<div class="pg"><div class="hd"><b>中{kb.GR} 国語</b><span>{M.TITLE}　テスト前に「これだけ」</span><small>まとめ</small></div><div class="box"><b class="r">{I.get("themehead", "主題（作者が伝えたいこと）")}</b><br>{_r(I["theme"])}</div>'
    for title, head, rows_ in I.get('tables', []): t += _tb(title, head, [[_r(x) for x in r] for r in rows_])
    t += '<h2>記述の答え方の型</h2><div class="gb">理由をきかれたら →「<span class="g">〜から。</span>」　気持ちをきかれたら →「<span class="g">〜気持ち。</span>」　どんなことかをきかれたら →「<span class="g">〜こと。</span>」<br>例）' + I['kata'].replace('{', '<span class="g">').replace('}', '</span>') + '</div>'
    w = I.get('words', [])
    if w: t += '<h2>語句</h2><table>' + ''.join('<tr>' + ''.join(f'<td><b>{a}</b>＝{b}</td>' for a, b in w[i:i + 3]) + '</tr>' for i in range(0, len(w), 3)) + '</table>'
    if I.get('kanji'): t += '<h2>読みで出る漢字（赤が読み）</h2><div class="kj">' + ''.join(f'<span>{a.split()[0]} <small>{a.split()[1]}</small></span>' for a in I['kanji'].split('|')) + '</div>'
    t += f'<h2>{I.get("authorhead", "作者")}</h2>{I["authornote"]}<div class="no">- {{P}} -</div></div>'
    t += f'<div class="pg"><div class="hd"><b>中{kb.GR} 国語</b><span>{M.TITLE}　読み終わりの確認テスト</span><small>{len(I["test"])}問</small></div><p style="margin:4px 0">下の「答え」を紙でかくして、言えるかためそう。まちがえたら、（　）のページの同じ色の所を読み直す。</p><ol style="font-size:12pt;line-height:1.75">' + ''.join(f'<li>{q}</li>' for q, a, p in I['test']) + '</ol><div class="ans"><b class="r">答え</b><ol style="line-height:1.6">' + ''.join(f'<li><span class="r">{a}</span>（{p}）</li>' for q, a, p in I['test']) + '</ol></div><div class="no">- {P2} -</div></div>'
    return t
def main():
    name, base, out = sys.argv[1:4]; chk = sys.argv[4] if len(sys.argv) > 4 else None
    M = importlib.import_module('ya_' + name)
    if getattr(M, 'GRADE', 2) == 1: kb.use1()
    D = load(base, getattr(M, 'PAGES', None) or kb.BOOK[M.BOOKKEY]); BARNOTE[0] = getattr(M, 'BARNOTE', 'こい色＝いま読んでいる場面　／　下の字＝メロスの気持ち')
    for k_, v_ in getattr(M, 'KNAME', {}).items(): KIND[k_] = (v_, KIND[k_][1])
    if not hasattr(M, 'HEAD'): M.HEAD = mk_head(M); M.TAIL = mk_tail(M)
    per = {p: [] for p in D.pages}; flags = {p: [] for p in D.pages}; start = {}; bad = []; last = None
    for a in M.A:
        p, r, seg = locate(D, a)
        if r > .34 or not seg: bad.append(f'△ p.{p} {r:.2f} {a["t"][:36]}')
        if not seg: continue
        a['seg'] = seg
        if a['k'] == 'S': flags[p].append((seg[0][0], seg[0][1], a['n'])); start[a['n']] = (p, -seg[0][0]); continue
        a['kk'] = last['kk'] if a['k'] == 'C' and last else a['k']
        if a['k'] != 'C': last = a
        per[p].append(a)
    import pymupdf
    doc = pymupdf.open(); n0 = 0
    if getattr(M, 'HEAD', None): html_pdf(M.HEAD, f'{out}/_h.pdf'); h = pymupdf.open(f'{out}/_h.pdf'); doc.insert_pdf(h); n0 = len(h)
    for i, p in enumerate(D.pages):
        st = [n for n, (pp, _) in start.items() if pp == p]; before = [n for n, (pp, _) in start.items() if pp < p]
        first_x = max([-x for n, (pp, x) in start.items() if pp == p], default=None)
        cur = set(st)
        if before and not (st and first_x is not None and first_x > max(c[2] for c in D.ch[p]) - 90): cur.add(max(before))
        if not cur: cur = {1}
        if hasattr(M, 'PAGESCENE'): cur = set(M.PAGESCENE[p])
        Cv = compose(D, p, per[p], flags[p], cur, M, n0 + i + 1); Cv = Cv.resize((1400, round(Cv.height * 1400 / W)), Image.LANCZOS)
        if chk: Cv.save(f'{chk}/ya-{name}-{p}.jpg', quality=80)
        b = io.BytesIO(); Cv.save(b, 'JPEG', quality=66, optimize=True); g = doc.new_page(width=595, height=595 * Cv.height / Cv.width); g.insert_image(g.rect, stream=b.getvalue())
        print(p, '場面', sorted(cur), '書きこみ', len([a for a in per[p] if a['k'] != 'C']), [a['k'] + (a.get('q') or a.get('n') or '')[:8] for a in per[p] if a['k'] != 'C'])
    if getattr(M, 'TAIL', None): html_pdf(M.TAIL.replace('{P}', str(len(doc) + 1)).replace('{P2}', str(len(doc) + 2)), f'{out}/_t.pdf'); doc.insert_pdf(pymupdf.open(f'{out}/_t.pdf'))
    doc.set_metadata({'title': f'やさしい教科書 {M.TITLE}'}); f = f'{out}/kokugo-yasashii{kb.GR}-{name}.pdf'; doc.save(f, garbage=4, deflate=True)
    if chk:          # マーカー・線の最初と最後の字を切り出して、文字とならべる
        n, cw, P = 40, 48, 30; rh = P * 9 + 40; CH = kb.CHK; Sx = Image.new('RGB', (cw * n, rh * (len(CH) // n + 1)), 'white'); dd = ImageDraw.Draw(Sx)
        for i, (G_, seg, t) in enumerate(CH):
            X, Y = i % n * cw, i // n * rh; pp = G_.P
            for x, y, hh, oy, y0, y1 in ((seg[0][0], seg[0][1] - pp, 4.5, 0, *seg[0][1:]), (seg[-1][0], seg[-1][2] - 3.2 * pp, 4.2, P * 4.7, *seg[-1][1:])):
                a = 255 - np.clip(G_.ink[max(0, int(y)):int(y + hh * pp), int(x) - 19:int(x) + 19] * 1.3, 0, 255).astype(np.uint8); A_ = np.stack([a] * 3, -1); yy = np.arange(len(a)) + max(0, int(y)); A_[(yy >= y0) & (yy < y1), :, 2] //= 2
                J = Image.fromarray(A_); Sx.paste(J.resize((36, int(J.height * P / pp))), (X, int(Y + oy)))
            t = t.strip(); dd.text((X, Y + P * 9), t[:2], 'red', BZ(15)); dd.text((X, Y + P * 9 + 17), t[-2:], 'blue', BZ(15))
        Sx.save(f'{chk}/ya-{name}-chk.png')
    print(len(doc), 'ページ', os.path.getsize(f) // 1024, 'KB'); print('\n'.join(bad) or '注意なし')
if __name__ == '__main__': main()
