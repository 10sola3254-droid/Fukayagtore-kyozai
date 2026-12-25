"""理科の学校ワークの解説を組む部品（2026-12-22 先生の指示）。
 unit(ページ, 題名, [(元PDF,ページ)…], 'p.84〜85')          … 単元
 D('A1', p, x, y, 題, xr=右はし, b=下はし, f=[(p,x0,y0,x1,y1)…])   … 大問。座標は幅760pxのページ画像。問題文は元のページから自動で切り出す
 i('①', x, y, 答え, なぜ, 図, やさしい言葉, st=[(題,文,図)…])   … 1問。K にある言葉なら i('①',x,y,'マグマ') だけでよい
 図は lambda か文字列。やさしい解説では1問ずつ大きな図、くわしい解説では横に小さな図。"""
import re, io, base64, os, sys
import lib
from lib import T, MODE, SECS
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../public/materials/')
U = []                      # 単元
K = {}                      # 言葉の辞書：K[言葉] = (なぜ, やさしい言葉, 図)
_doc = {}
def unit(no, title, src, pr, yz='', fm=None): U.append(dict(no=str(no), t=title, src=src, pr=pr, D=[], yz=yz, fm=fm))
def D(name, p, x, y, title, xr=590, b=None, f=(), xl=None, col=None, tip=None, lead=True, ezl=True):
    U[-1]['D'].append(dict(ezl=ezl, n=name, p=p, x=x, y=y, t=title, xr=xr, b=b, f=f, xl=xl, I=[], col=col, tip=tip, lead=lead))
MARU = '①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳㉑㉒㉓㉔㉕㉖㉗㉘㉙㉚㉛㉜㉝㉞㉟㊱㊲㊳㊴㊵'
M99 = list(MARU) + list('㊶㊷㊸㊹㊺㊻㊼㊽㊾㊿') + [str(n) for n in range(51, 100)]      # 番号が40をこえるワーク用
def i(lab, x, y, ans, why=None, fig=None, easy=None, st=None, p=None, b=None, xr=None, tip=None, xl=None, q=None):
    d = U[-1]['D'][-1]; I = d['I']; key = ans if why is None else None
    if key is not None:
        k = K[key if key in K else re.sub('（.*?）', '', key)]; why = k[0]; easy = easy or k[1]; fig = fig or k[2]
    m = re.match(r'\((\d+)\)([①-⑳]?)', lab)
    if not lab: code = 0
    elif m: code = int(m[1]) * 10 + (MARU.index(m[2]) + 1 if m[2] else 0)
    elif lab in M99: code = (M99.index(lab) + 1) * 10
    elif lab[0] in MARU: code = (MARU.index(lab[0]) + 1) * 10
    else: code = (len(I) + 1) * 10
    while code and any(t['c'] == code for t in I): code += 1      # 「(1)A」「(1)B」のように同じ番号が続くとき
    I.append(dict(l=lab, c=code, x=x, y=y, a=ans, w=why, f=fig, e=easy, st=st, p=p or (I[-1]['p'] if I else d['p']), b=b, xr=xr, tip=tip, xl=xl, q=q))
def rows():
    """marks.py 用：{単元: [(名前, p, x, y, [(code, label, p, x, y)…])…]}"""
    return {u['no']: [(d['n'], d['p'], d['x'], d['y'], [(t['c'], t['l'], t['p'], t['x'], t['y']) for t in d['I'] if t['c']]) for d in u['D']] for u in U}
def units(): return [(u['no'], u['t'], u['src'], '', u['pr']) for u in U]
# ---------------- 問題文の切り出し
HM = [700]     # 切り出した画像の高さの上限（1ページに入るように）
def crop(src, x0, y0, x1, y1, w):
    """元のページの一部を画像で。座標は幅760px"""
    import pymupdf
    from PIL import Image
    f, p = src
    if f not in _doc: _doc[f] = pymupdf.open(M + f)
    pg = _doc[f][p - 1]; s = pg.rect.width / 760; r = pymupdf.Rect(x0 * s, y0 * s, x1 * s, y1 * s) & pg.rect
    z = min(3, 1.75 * 760 / pg.rect.width); px = pg.get_pixmap(matrix=pymupdf.Matrix(z, z), clip=r); im = Image.frombytes('RGB', (px.width, px.height), px.samples)
    o = io.BytesIO(); im.save(o, 'JPEG', quality=62, optimize=True); w = min(w, (x1 - x0) * 1.12, HM[0] * (x1 - x0) / (y1 - y0))
    return f'<img class="cr" style="width:{w:.0f}px" src="data:image/jpeg;base64,{base64.b64encode(o.getvalue()).decode()}">'
def ybot(u, d, k=None):
    """大問（k＝None）・小問 k の下はし"""
    if k is None:
        if d['b']: return d['b']
        j = u['D'].index(d) + 1; nx = u['D'][j] if j < len(u['D']) else None
        return nx['y'] - 14 if nx and nx['p'] == d['p'] and nx['y'] > d['y'] and abs(nx['x'] - d['x']) < 150 else 1060
    t = d['I'][k]
    if t['b']: return t['b']
    for n in d['I'][k + 1:]:
        if n['p'] == t['p'] and n['y'] > t['y'] + 6 and abs(n['x'] - t['x']) < 120: return n['y'] - 9
    return ybot(u, d) if t['p'] == d['p'] else 1060
RTF = [lambda s: s]     # 社会：ふりがなを付ける（sr.RT）
g_ = lambda f: f() if callable(f) else (f or '')
KN = lambda n: f'<i class="kn">{n}</i>'
def badge(d, n, t, body=''):
    s = f'<small>{d["n"]}</small>' if t['l'] else ''
    return f'<div class="pb rp"><div class="tx"><a class="mk" href="https://m.k/{n}/{t["c"]}"><i class="no">{s}{t["l"] or d["n"]}</i></a>{body}</div></div>'
def lns(s, num=True):
    import ez
    return ez.lines(s) if num else f'<div class="ln"><div>{T(s)}</div></div>'
def km(n, title, fig, body):
    w = [float(x) for x in re.findall(r'<svg[^>]*?\swidth="([\d.]+)"', fig)]; wide = bool(fig) and (max(w, default=0) * 1.25 > 300 or sum(w) * 1.25 > 330 or 'class="tb' in fig or 'data-wide' in fig)
    return f'<div class="km{" wd" if wide else ""}"><div class="kh">{KN(n) if n else ""}<b>{T(title)}</b></div><div class="kb"><div class="kf">{fig}</div>' + (f'<div class="kt">{body}</div>' if body else '') + '</div></div>'
def item(u, d, n, k):
    t = d['I'][k]; col = d['col'] or {'A': 1, 'B': 2, 'C': 3}.get(d['n'][0], (n - 1) % 3 + 1); src = u['src'][t['p'] - 1]
    hd = f'<div class="q {"ez " if MODE["ez"] else "ri "}d{col}" data-d="{n}" data-c="{t["c"]}" data-n="{t["l"] or d["n"]}">'
    if not MODE['ez']:
        h = hd + badge(d, n, t, f'<b class="ra">{RTF[0](T(t["a"]))}</b>'); f = '' if t['st'] else g_(t['f'])
        if not d['lead']: h += f'<div class="rq">{crop(src, (t["xl"] or t["x"] - 8), t["y"] - 11, t["xr"] or d["xr"], ybot(u, d, k), 540)}</div>'
        if t['st']: h += ''.join(lib.step(j + 1, a, b_, g_(c)) for j, (a, b_, c) in enumerate(t['st']))
        else: h += f'<div class="rb"><div class="rw">{RTF[0](T(t["w"]))}</div>{f"<div class=rf>{f}</div>" if f else ""}</div>'
        return h + '</div>'
    im = crop(src, *t['q'], 590) if t['q'] else crop(src, (t['xl'] or t['x'] - 8), t['y'] - 11, t['xr'] or d['xr'], ybot(u, d, k), 590)
    h = hd + badge(d, n, t) + f'<div class="rq">{im}</div>'
    if t['st']: h += ''.join(km(j + 1, a, g_(c), lns(b_)) for j, (a, b_, c) in enumerate(t['st']))
    else: h += km(0, '図で見てみよう', g_(t['f']), RTF[0](lns(t['e'] or t['w'])))
    h += f'<div class="an"><i>{t["l"].replace("答え", "")}{"の" if t["l"].replace("答え", "") else ""}答え</i><span>{RTF[0](T(t["a"]))}</span></div>'
    if t['tip'] or d['tip']: h += f'<div class="hm"><b>ひとことまとめ</b>{RTF[0](T(t["tip"] or d["tip"]))}</div>'
    return h + '</div>'
def render():
    for u in U:
        b = ''
        if u['yz']: b += f'<div class="yz"><b>やさしく言うと</b><div>{RTF[0](T(u["yz"]))}</div></div>' if MODE['ez'] else f'<div class="us"><b>この単元のポイント</b><br>{RTF[0](T(u["yz"]))}</div>'
        if u['fm']: b += lib.formula(*u['fm'])
        for n, d in enumerate(u['D'], 1):
            col = d['col'] or {'A': 1, 'B': 2, 'C': 3}.get(d['n'][0], (n - 1) % 3 + 1)
            b += f'<div class="bw d{col}" data-d="{n}">{d["n"]}　{T(d["t"])}</div>'
            if d['lead'] and (d['ezl'] or not MODE['ez']):
                HM[0] = (690 if n == 1 else 770) * (.93 if MODE['ez'] else 1) - 60 * len(d['f'])
                im = crop(u['src'][d['p'] - 1], (d['xl'] or min([d['x']] + [t['x'] for t in d['I'] if t['p'] == d['p']]) - 13), d['y'] - 14, d['xr'], ybot(u, d), 575 if MODE['ez'] else 560)
                b += f'<div class="rl"><b>問題</b>{im}{"".join(crop(u["src"][p - 1], *xy, 560) for p, *xy in d["f"])}</div>'
            b += ''.join(item(u, d, n, k) for k in range(len(d['I'])))
        SECS.append((u['no'], u['t'], u['pr'], b))
CSS = '''
.cr{display:block;max-width:100%;border-radius:4px}
.rl{border:1.4px dashed #777;border-radius:6px;padding:5px 7px;margin:0 0 7px;background:#fff;text-align:center}.rl>b{float:left;background:#777;color:#fff;border-radius:3px;padding:0 8px;font-size:12px;margin-right:8px}.rl .cr{margin:0 auto}
.rq{margin:0 0 6px;border:1.2px dashed #999;border-radius:6px;padding:4px 6px;background:#fff}
.q.ri{padding:4px 8px 3px;margin-bottom:6px;border-width:1.6px;border-left-width:7px}.q.ri>.pb{padding:2px 6px;margin-bottom:3px;font-size:15px}.q.ri>.pb .no{font-size:17px;padding:0 8px}
.ra{color:#C00000;font-size:16px;line-height:1.4}.q.ri .end{display:none}
.rb{display:flex;gap:10px;align-items:center;padding:0 4px 2px}.rw{flex:1 1 0;min-width:0;font-size:14.2px;line-height:1.55}.rf{flex:0 0 auto;max-width:52%;text-align:center}.rf svg.fig{zoom:.86}
.q.ez>.rp{margin-bottom:3px;min-height:32px;padding:2px 8px}.q.ez .kf svg.fig{zoom:1.06}.q.ez .an{margin:3px 0 2px!important;padding:2px 10px!important}.q.ez .kb{padding:4px 10px}.kf .cr{margin:0 auto}
'''
CSS += '.q.ri .sb svg.fig{flex:0 1 auto;max-width:58%;height:auto}.q.ri .sb .tx{min-width:40%}'
# ---------------- 同じ問題が別の学校のワークにもあるとき：中身は bank に1回だけ書き、位置だけ変えて use で置く
BK = {}
def bank(key, *items):
    """items＝(ラベル, 答え[, なぜ, 図, やさしい]) か dict(l=…, a=…, st=…)"""
    BK[key] = items
def use(key, *pos, n=None):
    """pos＝(x, y[, dict(xr=…, b=…, p=…, xl=…, lab=…)])。n＝使う番号（0から）"""
    L = [BK[key][k] for k in n] if n else BK[key]; assert len(L) == len(pos), (key, len(L), len(pos))
    for it, q in zip(L, pos):
        kw = dict(q[2]) if len(q) > 2 else {}; lb = kw.pop('lab', it['l'] if isinstance(it, dict) else it[0])
        if isinstance(it, dict): i(lb, q[0], q[1], it['a'], it.get('w', ''), it.get('f'), it.get('e'), it.get('st'), **kw)
        elif len(it) == 2: i(lb, q[0], q[1], it[1], **kw)
        else: i(lb, q[0], q[1], *it[1:], **kw)
