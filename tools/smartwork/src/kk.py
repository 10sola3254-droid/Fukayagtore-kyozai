"""国語の学校ワーク：くわしい解説の部品（2026-12-23 先生の指示）。中身は dk2y1〜3.py（よくわかる国語の学習2）・dk2h.py（江南中）・dk1a〜1d.py（中1 よくわかる国語の学習1）。
1単元＝(はじめのページ, 題名, 'p.○', [(PDF, ページ)…], まず ここをつかむ, [(大問の名前, 見出し, 位置, [(小問の番号×10, 字, 位置, 問題文, 答え, [ブロック…])…])…])
位置＝'ワークの何枚目,x,y'（幅1000pxのページ画像で、番号の所）
ブロック（1文字目が種類）： S 見出し|文（ステップ）　V 教科書のページ|本文 ==黄色マーカー==　F 言葉>言葉*赤くする番号（⇔ は対比）　O 正解・正解|アの理由|イの理由…
  K 書き方の型（__ここをかえる__）　C 条件|どう書いたか|…　A ほかの答えの例　M 間違えやすい　T 文|答え|なぜ（1行に1つ）　L 問い|答え|問い|答え…（漢字など。3列の表）
V の ==…== が、そのまま「教科書（根拠に黄色マーカー）」のマーカーになる（kk_book.py）。"""
import re
def rows(U):
    k = lambda s: (lambda p, x, y: (p, round(x * .76), round(y * .76)))(*map(int, s.split(',')))
    return {u[0]: [(s[0], *k(s[2]), [(q[0], q[1], *k(q[2])) for q in s[3]]) for s in u[5]] for u in U}
def units(U): return [(u[0], u[1], u[3], '', u[2]) for u in U]
def vjoin(B):
    """教科書のページをまたぐ文（文の途中で終わる V と、次のページの V）を1つにまとめる"""
    out = []
    for i, b in enumerate(B):
        if b[0] == 'V':
            p, t = b[2:].split('|', 1); p = int(p)
            if out and out[-1][0] == 'V' and out[-1][1][-1] + 1 == p and not re.search(r'[。」、…！？]$', out[-1][2].replace('==', '')):
                out[-1] = ('V', out[-1][1] + [p], (out[-1][2] + t).replace('====', ''), out[-1][3] + [i]); continue
            out.append(('V', [p], t, [i]))
        else: out.append((b[0], b[2:]))
    return out
def pack(no):
    """教科書と合体する用の画像（kk_book.py が KK_EV に出す）。なければ文字だけの解説になる"""
    import os, json
    f = f"{os.environ.get('KK_EV', '')}/{os.environ.get('SMART_SET', '')}/{no}/pack.json"
    if not os.path.exists(f): return None
    P = json.load(open(f)); P['dir'] = 'file://' + os.path.dirname(os.path.abspath(f)); return P
def render(U):
    import lib, d1
    from lib import T, step, miss, sec, CUR
    from rg import flow, vsf
    d1.CSS1 += '''
.q>.pb .mk .no{margin-right:10px!important}.mkr{background:#FFF6B3;padding:0 2px}.ev{border:1.4px solid #C9A400;border-radius:6px;padding:4px 10px;margin-bottom:5px;font-size:14px;line-height:1.6;break-inside:avoid}.ev>i{background:#8A6D00;color:#fff;border-radius:3px;padding:1px 7px;font-weight:bold;font-size:12px;margin-right:6px}.ev b.pg{color:#8A6D00;font-size:12.5px;margin-right:4px}
.op{width:100%;border-collapse:collapse;font-size:13.6px;line-height:1.45;margin-bottom:5px;break-inside:avoid}.op td,.op th{border:1px solid #9fb0c6;padding:2px 8px;text-align:left}.op th{background:#E3EAF5;color:#1F4E79;text-align:center}.op td:first-child,.op td:nth-child(2){text-align:center;font-weight:bold;white-space:nowrap}.op tr.ok td{background:#FFF6B3}.op tr.ok td:nth-child(2){color:#C00000}.op.c td:first-child{text-align:left;white-space:normal}.op.c td:nth-child(2){text-align:left;font-weight:normal;white-space:normal}
.op.t td:first-child{text-align:left;font-weight:normal;white-space:normal;width:52%}.op.t td:nth-child(2){color:#C00000}
.kt_{border:1.6px dashed #2E7D32;border-radius:6px;padding:4px 10px;margin-bottom:5px;font-size:14px;line-height:1.7;break-inside:avoid}.kt_>b:first-child{color:#2E7D32}.bl{border-bottom:1.6px solid #2E7D32;color:#2E7D32;padding:0 6px;font-weight:bold}
.bt{border:1.4px solid #7B2D8E;border-radius:6px;padding:4px 10px;margin-bottom:5px;font-size:13.8px;line-height:1.55;break-inside:avoid}.bt>b:first-child{color:#7B2D8E}

.kl{display:grid;grid-template-columns:repeat(3,1fr);gap:0 10px;margin-bottom:6px;font-size:13.4px;line-height:1.35}.kl>div{display:flex;align-items:baseline;border-bottom:1px solid #cfd8e6;padding:2.5px 0;break-inside:avoid}.kl i{color:#1F4E79;font-style:normal;font-size:10.5px;width:19px;flex:none;font-weight:bold}.kl span{flex:1}.kl b{color:#C00000;font-size:14.6px;margin-left:6px;white-space:nowrap}
.ev2{padding:5px 8px 6px}.ev2>small{color:#8A6D00;font-size:11.5px}.evb{display:flex;gap:10px;align-items:flex-start;margin-top:4px}.evt{flex:1 1 150px;min-width:150px;font-size:13.6px;line-height:1.6}.evi{flex:0 0 auto;display:flex;flex-direction:row-reverse;gap:8px;align-items:flex-start}
.evb.wd{flex-direction:column}.evb.wd .evt{flex:none;width:100%}.evb.wd .evi{align-self:flex-end;flex-wrap:wrap;max-width:100%}
.evi figure{margin:0;text-align:center}.evi img{display:block;border:1.4px solid #C9A400;border-radius:3px;background:#fff}.evi img.ct{border-top:2px dashed #C9A400}.evi img.cb{border-bottom:2px dashed #C9A400}.evi figcaption{font-size:10.5px;color:#8A6D00;font-weight:bold;line-height:1.3;margin-top:1px}
.evl{display:flex;gap:10px;margin-top:6px;align-items:flex-end;flex-wrap:wrap}.evl>div{font-size:10.5px;color:#555;line-height:1.25;text-align:center}.mp{display:block;position:relative;width:50px;border:1px solid #999;background:#fff;margin:0 auto 1px}.mp img{display:block;width:50px;opacity:.75}.mp u{position:absolute;border:1.6px solid #C00000;background:rgba(255,232,0,.45);box-sizing:border-box}
.ov{width:1062px}.ovh{display:flex;align-items:center;gap:10px;font-size:13px;height:24px;margin-bottom:4px;white-space:nowrap}.ovh>b{background:#1F4E79;color:#fff;border-radius:4px;padding:1px 10px;font-size:14px}.ovh .mkr{font-size:12px}.ovh i{font-style:normal;color:#fff;border-radius:3px;padding:0 6px;font-size:11.5px;font-weight:bold;margin-left:3px}.ovh span{color:#555;font-size:12px}
.ovs{display:flex;flex-direction:row-reverse;justify-content:center;gap:14px}.ovs figure{margin:0;text-align:center;width:516px}.ovs img{max-width:516px;max-height:626px;border:1px solid #bbb}.ovs figcaption{font-size:11px;color:#555;line-height:1.2}
.q .an{align-items:flex-start}.q .an span{flex:1}.sb .tx{flex-basis:200px!important}
'''
    PK = None
    mm = lambda s: re.sub(r'__(.+?)__', r'<span class="bl">\1</span>', re.sub(r'==(.+?)==', r'<span class="mkr">\1</span>', s))
    X = lambda s: T(mm(s))
    def fig(s):
        s, _, h = s.partition('*'); P = s.split('>')
        if len(P) == 3 and P[1] == '⇔': a, b = (tuple(p.split('\n')) for p in (P[0], P[2])); return vsf(a if len(a) > 1 else (a[0], '　'), b if len(b) > 1 else (b[0], '　'))
        return flow(*P, hl=min(int(h), len(P) - 1) if h else None)
    def blocks(B, ev=None):
        o = []; n = 0; B = vjoin(B); ns = sum(b[0] == 'S' for b in B); i = 0
        while i < len(B):
            k = B[i][0]
            if k == 'S':
                n += 1; t, _, b = B[i][1].partition('|'); f = ''
                if i + 1 < len(B) and B[i + 1][0] == 'F': f = fig(B[i + 1][1]); i += 1
                h = step(n, t, mm(b), f); o.append(h if ns > 1 else h.replace('<i>ステップ1</i>', '<i>考え方</i>'))
            elif k == 'V':
                L = []; CR = []
                while i < len(B) and B[i][0] == 'V':
                    L.append(f'<b class="pg">p.{"〜".join(map(str, B[i][1]))}</b>{X(B[i][2])}'); CR += [c for bi in B[i][3] for c in (ev or {}).get(str(bi), [])]; i += 1
                i -= 1
                if CR:
                    CR = [dict(c) for c in CR]; wd = sum(c['w'] + 8 for c in CR) > 420
                    if wd:      # 切り抜きが多いとき：文の下にならべる。高さ330まで、横は1行に入るように縮める
                        for c in CR:
                            if c['h'] > 330: c['w'] = round(c['w'] * 330 / c['h']); c['h'] = 330
                        tot = sum(c['w'] + 10 for c in CR)
                        if tot > 606:
                            for c in CR: c['w'] = int(c['w'] * 606 / tot); c['h'] = int(c['h'] * 606 / tot)
                    figs = ''.join(f'<figure><img class="{"ct " * c["cut"][0]}{"cb" * c["cut"][1]}" src="{PK["dir"]}/{c["img"]}" style="width:{c["w"]}px;height:{c["h"]}px"><figcaption>p.{c["p"]}{" " + c["dan"] if c["dan"] else ""}</figcaption></figure>' for c in CR)
                    loc = ''
                    for p in dict.fromkeys(c['p'] for c in CR):
                        t, r = PK['th'][str(p)]; h = 50 * r
                        loc += f'<div><span class="mp"><img src="{PK["dir"]}/{t}">' + ''.join(f'<u style="left:{c["box"][0] * 50:.1f}px;top:{c["box"][1] * h:.1f}px;width:{(c["box"][2] - c["box"][0]) * 50:.1f}px;height:{(c["box"][3] - c["box"][1]) * h:.1f}px"></u>' for c in CR if c['p'] == p) + f'</span>p.{p} の<br>赤わくの所</div>'
                    o.append(f'<div class="ev ev2"><i>教科書のここを読む</i><small>黄色のマーカー＝答えの根拠</small><div class="evb{" wd" * wd}"><div class="evt">' + '<br>'.join(L) + f'<div class="evl">{loc}</div></div><div class="evi">{figs}</div></div></div>')
                else: o.append('<div class="ev"><i>教科書の根拠</i>' + '<br>'.join(L) + '</div>')
            elif k == 'F': o.append(f'<div style="margin:0 0 6px 8px">{fig(B[i][1])}</div>')
            elif k == 'O':
                ok, *R = B[i][1].split('|'); ok = ok.split('・')
                o.append('<table class="op"><tr><th>選択肢</th><th>○×</th><th>なぜ？</th></tr>' + ''.join(f'<tr class="{"ok" if c in ok else ""}"><td>{c}</td><td>{"○" if c in ok else "×"}</td><td>{X(r)}</td></tr>' for c, r in zip('アイウエオカ', R)) + '</table>')
            elif k == 'C':
                c = B[i][1].split('|'); assert len(c) % 2 == 0, c
                o.append('<table class="op c"><tr><th>条件チェック</th><th>答えの例では？</th></tr>' + ''.join(f'<tr><td>□ {T(a)}</td><td>{X(b)}</td></tr>' for a, b in zip(c[::2], c[1::2])) + '</table>')
            elif k == 'T':
                R = [r.split('|') for r in B[i][1].split('\n')]; assert all(len(r) == 3 for r in R), R
                o.append('<table class="op t"><tr><th>文</th><th>答え</th><th>なぜ？</th></tr>' + ''.join(f'<tr><td>{X(a)}</td><td>{T(b)}</td><td>{X(c)}</td></tr>' for a, b, c in R) + '</table>')
            elif k == 'L':
                c = B[i][1].split('|'); assert len(c) % 2 == 0, c
                o.append('<div class="kl">' + ''.join(f'<div><i>{q + 1}</i><span>{T(a)}</span><b>{T(b)}</b></div>' for q, (a, b) in enumerate(zip(c[::2], c[1::2]))) + '</div>')
            elif k == 'K': o.append(f'<div class="kt_"><b>書き方の型</b>（下線の所を、自分の言葉にかえる）<br>{X(B[i][1])}</div>')
            elif k == 'A': o.append(f'<div class="bt"><b>ほかの答えの例</b><br>{X(B[i][1])}</div>')
            elif k == 'M': o.append(miss(mm(B[i][1])))
            else: raise ValueError(B[i])
            i += 1
        return ''.join(o)
    for no, title, pr, _, point, S in U:
        PK = pack(no); body = []
        if PK:      # 本文の一覧：教科書の見開き（右→左）に、全部の問の根拠（黄色）と番号の札（色＝大問）
            O = {o[0]: o for o in PK['ov']}; SP = []
            for p in PK['pages']:
                if SP and len(SP[-1]) == 1 and SP[-1][0] % 2 == 0 and p == SP[-1][0] + 1: SP[-1].append(p)
                else: SP.append([p])
            lg = ''.join(f'<i style="background:{("#1769AA", "#2E7D32", "#B35C00")[k % 3]}">{T(n)}</i>' for k, n in enumerate(PK['names']) if any(key.startswith(f'{k + 1}-') for key in PK['ev']))
            for k, sp in enumerate(SP):
                body.append(f'<div class="ov"><div class="ovh"><b>本文の一覧</b>教科書 p.{sp[0]}{"・" + str(sp[1]) if len(sp) > 1 else ""}（{k + 1} / {len(SP)}）<span class="mkr">黄色</span>＝答えの根拠<span>札＝その根拠を使う問題</span>{lg}</div><div class="ovs">'
                            + ''.join(f'<figure><img src="{PK["dir"]}/{O[p][1]}"><figcaption>p.{p}</figcaption></figure>' for p in sp) + '</div></div>')
        body.append(f'<div class="us"><b>まず、ここをつかむ</b><br>{X(point)}</div>')
        for d, (nm, t, _, Q) in enumerate(S, 1):
            CUR['name'] = nm; body.append(f'<div class="bw d{(d - 1) % 3 + 1}" data-d="{d}">{nm}　{T(t)}</div>')
            for c, lb, _, text, ans, B in Q:
                body.append(f'<div class="q d{(d - 1) % 3 + 1}" data-d="{d}" data-c="{c}" data-n="{lb}"><div class="pb"><div class="tx"><a class="mk" href="https://m.k/{d}/{c}"><i class="no"><small>{nm if nm != lb else ""}</small>{lb}</i></a>{X(text)}</div></div>'
                            f'<div class="an"><i>{lb}の答え</i><span>{T(ans)}</span></div>{blocks(B, PK and PK['ev'].get(f'{d}-{c}'))}</div>')
        sec(no, title, pr, *body)
