# -*- coding: utf-8 -*-
"""農三（東京農業大学第三高校）国語 くわしい解説（公立「国語見本」の形：本文にマーカー＋1問1ページ）
  python3 build.py n2026_1 out/nousan-2026-1-kokugo-kaisetsu.pdf
中身は n年_回.py（api の Dai / Q / B / E で書く）。問題文・選択肢・正解は文字起こし（src.py）から自動で読む。"""
import sys, os, re, html, importlib, io
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import pymupdf
from PIL import Image
from weasyprint import HTML
import shots, src
from shots import resolve, shot, draw, tiers, vtag, QTAG, QCOL
import api
import kobun

NAVY = '#1F3A5F'; RED = '#C62828'; GREEN = '#2E7D32'; ORANGE = '#E07B00'
IMG = os.path.join(HERE, 'img'); os.makedirs(IMG, exist_ok=True)
MARU = '①②③④⑤⑥⑦⑧⑨⑩'

CSS = """
@page { size: A4; margin: 13mm 12mm 12mm 12mm;
  @top-left { content: "中3 国語"; font-family: "BIZ UDPGothic"; font-weight: bold; font-size: 8.5pt; color: #fff; background: #1F3A5F; padding: 0.6mm 2mm; margin-top: 6mm; height: 4.5mm; }
  @top-center { content: "TITLE"; font-family: "BIZ UDPGothic"; font-weight: bold; font-size: 10pt; color: #1F3A5F; margin-top: 6mm; }
  @top-right { content: "くわしい解説"; font-family: "BIZ UDPGothic"; font-size: 8pt; color: #777; margin-top: 6mm; }
  @bottom-left { content: "© 2026 学習空間 深谷上柴教室　無断転載・複製・配布を禁じます"; font-family: "BIZ UDPGothic"; font-size: 7pt; color: #888; }
}
* { box-sizing: border-box; }
body { font-family: "BIZ UDPGothic"; font-size: FSpt; line-height: 1.5; color: #222; margin: 0; }
p { margin: 0 0 1mm; }
.ev { font-weight: bold; background: #FFF1A8; text-decoration: none; }
.ok { color: #C62828; font-weight: bold; }
.bs { text-decoration: underline; text-underline-offset: 2.5pt; }
.small { font-size: 0.9em; color: #444; }
.qh { display: flex; align-items: center; background: #1F3A5F; color: #fff; padding: 1.3mm 3mm; border-radius: 1.5mm 1.5mm 0 0; }
.qh .no { font-size: 14pt; font-weight: bold; margin-right: 3mm; white-space: nowrap; }
.qh .th { font-size: 12pt; font-weight: bold; }
.qh .tg { margin-left: auto; font-size: 8.5pt; border: 0.7pt solid #fff; border-radius: 1mm; padding: 0 2mm; white-space: nowrap; }
.prob { background: #F2F2F2; border: 0.6pt solid #ccc; border-top: none; padding: 1.6mm 3mm 1.6mm 3mm; border-radius: 0 0 1.5mm 1.5mm; font-size: 0.9em; line-height: 1.45; }
.prob .lb { display: inline-block; background: #555; color: #fff; font-size: 0.85em; font-weight: bold; padding: 0 1.6mm; border-radius: 1mm; margin-right: 2mm; }
.prob.sm { font-size: 0.8em; line-height: 1.38; }
.prob .ch { margin: 0.3mm 0 0.3mm 1.2em; text-indent: -1.2em; padding-left: 1.2em; }
.ask { border-left: 2mm solid #E07B00; background: #FFF6DE; padding: 1.1mm 3mm; margin: 2mm 0 1.6mm; font-weight: bold; }
.ask .l { color: #B85C00; font-size: 0.88em; margin-right: 2.5mm; }
.mid { display: flex; gap: 3.5mm; align-items: flex-start; }
.mid .left { flex: 1; min-width: 0; }
.mid .right { flex: none; text-align: center; }
.mid .right img { display: block; border: 1pt solid #2E7D32; }
.wide { margin-top: 2mm; text-align: center; } .wide img { display: block; margin: 0 auto; border: 1pt solid #2E7D32; } .wide .figh { display: block; text-align: left; } .wide .cap { font-size: 7.5pt; color: #555; text-align: right; }
.mid .right .cap { font-size: 7.5pt; color: #555; margin-top: 0.6mm; line-height: 1.3; text-align: left; }
.figh { display: inline-block; background: #2E7D32; color: #fff; font-size: 8pt; font-weight: bold; padding: 0.2mm 2mm; border-radius: 1mm 1mm 0 0; }
.how { color: #1F3A5F; font-weight: bold; margin: 0 0 1mm; }
.how .l { display: inline-block; background: #1F3A5F; color: #fff; font-size: 0.82em; padding: 0 1.6mm; border-radius: 1mm; margin-right: 1.5mm; }
.st { margin: 1.4mm 0 0; }
.st .h { font-weight: bold; }
.st .h .n { display: inline-block; background: #1F3A5F; color: #fff; font-size: 0.8em; padding: 0 1.6mm; border-radius: 1mm; margin-right: 1.5mm; }
.st .b { margin: 0.4mm 0 0 2mm; }
.chip { display: inline-block; background: #FFE58C; color: #7A4F00; border: 0.6pt solid #D9A400; font-size: 0.8em; font-weight: bold; padding: 0 1.4mm; border-radius: 1mm; margin-right: 1.2mm; }
.chip.bou { background: #fff; color: #C62828; border-color: #C62828; }
.quote { margin: 0.5mm 0; }
.quote q { quotes: "「" "」"; font-weight: bold; }
.judge { border: 1.2pt solid #2E7D32; border-radius: 1.5mm; padding: 1.2mm 2.5mm 1.5mm; margin: 2mm 0 0; break-inside: avoid; }
.judge .t { color: #2E7D32; font-weight: bold; font-size: 0.9em; margin-bottom: 0.6mm; }
table.jg { border-collapse: separate; border-spacing: 0 0.8mm; width: 100%; font-size: 0.92em; }
table.jg td { padding: 0.5mm 2mm; vertical-align: middle; line-height: 1.4; }
table.jg td.s { width: 7mm; text-align: center; font-weight: bold; background: #E3E8EF; border-radius: 1mm; }
table.jg td.k { width: 33mm; font-weight: bold; white-space: nowrap; border-radius: 1mm; }
table.jg tr.s td.k { background: #E4F3E5; color: #1B5E20; border: 1pt solid #2E7D32; }
table.jg tr.d td.k { background: #FDE8E8; color: #B71C1C; border: 1pt solid #C62828; }
table.jg tr.n td.k { background: #F1F1F1; color: #555; border: 1pt dashed #999; }
table.jg tr.s td.r { background: #F3FAF3; }
table.jg td.r { border-bottom: 0.5pt dashed #bbb; }
table.ans3 { border-collapse: collapse; width: 100%; font-size: 0.92em; }
table.ans3 td { border-bottom: 0.5pt solid #ccc; padding: 0.5mm 2mm; vertical-align: top; }
table.ans3 td.s { width: 8mm; font-weight: bold; text-align: center; }
table.ans3 td.a { width: 12mm; font-weight: bold; color: #C62828; text-align: center; }
.ans { border: 1.6pt solid #C62828; border-radius: 1.5mm; padding: 1mm 3mm; margin: 2mm 0 0; break-inside: avoid; }
.ans .l { display: inline-block; background: #C62828; color: #fff; font-weight: bold; font-size: 0.9em; padding: 0 2mm; border-radius: 1mm; margin-right: 2.5mm; }
.ans .v { color: #C62828; font-weight: bold; font-size: 1.3em; }
.ans .w { font-size: 0.9em; margin-top: 0.4mm; }
.bottom { display: flex; gap: 3mm; margin-top: 2mm; align-items: stretch; break-inside: avoid; }
.bottom > div { flex: 1; border-radius: 1.5mm; padding: 1.2mm 3mm; font-size: 0.9em; }
.bottom .h { font-weight: bold; }
.miss { border: 1.2pt solid #E07B00; background: #FFF8EC; } .miss .h { color: #B85C00; }
.rule { border: 1.2pt solid #1F3A5F; background: #F4F7FB; } .rule .h { color: #1F3A5F; }
.go { border: 1.2pt solid #2E7D32; background: #F3FAF3; } .go .h { color: #2E7D32; }
/* r4 の図 */
.flow { margin: 1mm 0; } .flow .bx { border: 1pt solid #888; border-radius: 1.5mm; padding: 0.6mm 2.5mm; }
.flow .bx.k { border: 1.6pt solid #1F3A5F; font-weight: bold; } .flow .ar { text-align: center; color: #1F3A5F; font-weight: bold; line-height: 1.2; }
.flow .ar .w { font-size: 0.85em; color: #444; font-weight: normal; margin-left: 2mm; }
table.tb, table.kj { border-collapse: collapse; margin: 1mm 0; width: 100%; font-size: 0.92em; }
table.tb th, table.tb td, table.kj th, table.kj td { border: 0.7pt solid #999; padding: 0.6mm 2mm; vertical-align: top; line-height: 1.45; }
table.tb th, table.kj th { background: #EEF1F5; font-size: 0.9em; text-align: left; }
table.tb tr.k td { border: 1.5pt solid #1F3A5F; font-weight: bold; }
table.kj td.big { font-size: 1.35em; font-weight: bold; white-space: nowrap; }
.vs { display: table; width: 100%; border-spacing: 2mm 0; margin: 1mm 0; }
.vs > div { display: table-cell; width: 50%; border: 1pt solid #888; border-radius: 1.5mm; padding: 1mm 2.5mm; vertical-align: top; }
.vs > div .h { font-weight: bold; color: #1F3A5F; border-bottom: 0.6pt solid #bbb; margin-bottom: 0.6mm; }
.sec .h { font-weight: bold; color: #1F3A5F; margin: 1mm 0 0.6mm; }
.masu { margin: 1mm 0; line-height: 1; }
.masu span { display: inline-block; width: 6.5mm; height: 7.5mm; border: 0.8pt solid #888; margin: 0 -0.8pt -0.8pt 0; text-align: center; font-size: 11.5pt; line-height: 7.5mm; position: relative; }
.masu span.on { border: 1.4pt solid #1F3A5F; font-weight: bold; }
.masu span i { position: absolute; top: -3mm; left: 0; width: 100%; font-size: 7pt; font-style: normal; color: #666; line-height: 1; }
/* 大問・本文一覧 */
.daih { background: #1F3A5F; color: #fff; font-size: 15pt; font-weight: bold; padding: 1.6mm 4mm; border-radius: 1.5mm; margin: 0 0 2.5mm; }
.title1 { font-size: 19pt; color: #1F3A5F; font-weight: bold; margin: 0 0 1.5mm; }
.lead { font-size: 10pt; line-height: 1.6; margin: 0 0 2mm; }
.lead .y { background: #FFE58C; font-weight: bold; padding: 0 1mm; } .lead .r { color: #C62828; font-weight: bold; }
.intro { border: 1.4pt solid #2E7D32; border-radius: 2mm; padding: 1.5mm 3mm; margin: 0 0 3mm; font-size: 10.5pt; }
.intro .t { color: #2E7D32; font-weight: bold; font-size: 11pt; margin-bottom: 1mm; }
.lhead { font-size: 12.5pt; font-weight: bold; color: #1F3A5F; border-bottom: 1.2pt solid #1F3A5F; margin-bottom: 1mm; }
.lsub { font-size: 9pt; margin-bottom: 1.2mm; line-height: 1.45; }
.lgd span { display: inline-block; color: #fff; font-weight: bold; font-size: 8.5pt; padding: 0 1.8mm; border-radius: 1mm; margin: 0 1mm 0.6mm 0; }
.limg { text-align: center; } .limg img { border: 0.6pt solid #aaa; }
.lcap { font-size: 8pt; color: #555; text-align: right; }
.fl { display: flex; flex-wrap: wrap; align-items: stretch; gap: 1.2mm 0; }
.fb { width: 39mm; border: 1.3pt solid; border-radius: 1.5mm; overflow: hidden; font-size: 9pt; line-height: 1.4; }
.fh { color: #fff; font-weight: bold; font-size: 8.5pt; padding: 0.3mm 1.6mm; }
.fx { padding: 0.8mm 1.6mm; }
.fa { width: 5mm; display: flex; align-items: center; justify-content: center; color: #555; font-weight: bold; }
.fn { font-size: 9pt; margin-top: 1.5mm; line-height: 1.5; }
.wk { display: inline-block; border: 0.8pt solid #333; padding: 0 0.8mm; line-height: 1.1; margin: 0 0.5mm; font-size: 0.92em; }
.prob ruby rt { font-size: 0.55em; }
"""


def esc(s): return html.escape(s)


def mk(s):
    """記法：[[根拠の言葉]] 黄色　{{答え}} 赤字　__傍線__　【根拠①】札　【傍線A】赤い札"""
    if s is None: return ''
    s = re.sub(r"\[\[(.+?)\]\]", r'<span class="ev">\1</span>', s, flags=re.S)
    s = re.sub(r"\{\{(.+?)\}\}", r'<span class="ok">\1</span>', s, flags=re.S)
    s = re.sub(r"__(.+?)__", r'<span class="bs">\1</span>', s, flags=re.S)
    s = re.sub(r"【(傍線[^】]*|空欄[^】]*)】", r'<span class="chip bou">\1</span>', s)
    s = re.sub(r"【(根拠[^】]*)】", r'<span class="chip">\1</span>', s)
    return s


def kanji_html(rows):
    h = ('<div class="sec"><table class="kj"><tr><th></th><th>カタカナ</th><th>漢字にすると</th><th>同じ漢字（正解）</th><th>ほかの選択肢</th></tr>'
         + ''.join(f'<tr><td><b>{esc(a)}</b></td><td>{esc(b)}</td><td class="big">{mk(c)}</td><td class="big">{mk(d)}</td><td>{mk(e)}</td></tr>' for a, b, c, d, e in rows)
         + '</table></div>')
    return h


def intro_html(D):
    """大問の最初の図：段落（場面）の組み立て・登場人物。"""
    o = []
    cols = ['#1E6FD9', '#2E7D32', '#EF8C00', '#7B1FA2', '#00838F', '#C62828', '#6D4C41', '#455A64']
    for title, boxes, note in D.get('flows') or []:
        o.append(f'<div class="intro"><div class="t">{esc(title)}</div><div class="fl">')
        for i, (h, b) in enumerate(boxes):
            if i: o.append('<div class="fa">→</div>')
            o.append(f'<div class="fb" style="border-color:{cols[i % len(cols)]}"><div class="fh" style="background:{cols[i % len(cols)]}">{mk(h)}</div><div class="fx">{mk(b)}</div></div>')
        o.append('</div>')
        if note: o.append(f'<div class="fn">{mk(note)}</div>')
        o.append('</div>')
    return ''.join(o)


def chips_of(q):
    return [m for m in q['marks'] if m.get('tag') and m.get('chip', True)]


def problem_html(q, r):
    prob = q.get('prob') or r.get('prob') or ''
    chs = q.get('choices') or r.get('choices_text') or []
    long = sum(len(re.sub(r'<.+?>', '', c)) for c in chs) > 330
    o = [f'<div class="prob{" sm" if long else ""}"><span class="lb">問題</span>{mk(prob)}']
    for c in chs:
        o.append(f'<div class="ch">{mk(c)}</div>')
    o.append('</div>')
    return ''.join(o)


def kind_auto(reason, mark):
    if mark == '○': return 's'
    if re.search(r'(本文に|には)?(ありません|書いていません|書かれていません|出てきません|書いてありません|ない話|ふれていません)', reason) and not re.search(r'反対|ちがい|違い|ではありません。.*とあります', reason):
        return 'n'
    return 'd'


KL = {'s': '○ 本文と同じ', 'd': '× 本文とちがう', 'n': '× 本文に書いていない'}
KNOW = {'漢字', '接続語', 'ことわざ', '知識', '文学史', '空欄補充', '慣用句', '文の位置', '人物', '古文・文法', '古文・現代語訳', '語句', '指示語', '古語の意味', '古文・人物', '内容'}


def first_sentence(s):
    s = re.sub(r'<br>', ' ', s)
    m = re.match(r'(.+?。)', s)
    return m.group(1) if m and len(m.group(1)) < len(s) and len(m.group(1)) >= 12 else s


def judge_html(q, r):
    ck = q.get('check') or r.get('check') or []
    if not ck: return ''
    if any(c[1] not in ('○', '×', '△') for c in ck):
        rows = ''.join(f'<tr><td class="s">{mk(s)}</td><td class="a">{mk(a)}</td><td>{mk(w)}</td></tr>' for s, a, w in ck)
        return f'<div class="judge"><div class="t">図で見る（答えと理由）</div><table class="ans3">{rows}</table></div>'
    js = (q.get('j') or '').replace(' ', '')
    rows = []
    tag = q.get('tag') or ''
    if q.get('neg'):
        kl = {'s': '★ これが答え', 'd': '本文と合う', 'n': '本文と合う'}
        head = '図で見る（選択肢の判定）　「合わないもの」を選ぶ問題。本文と合うものを消していく'
    elif tag in KNOW:
        kl = {'s': '○ 正しい', 'd': '× ちがう', 'n': '× ちがう'}
        head = '図で見る（選択肢の判定）'
    else:
        kl = KL
        head = '図で見る（選択肢の判定）　○＝本文と同じ　×＝本文とちがう・本文に書いていない'
    for i, (s, mark, w) in enumerate(ck):
        k = js[i] if i < len(js) else kind_auto(w, mark)
        rows.append(f'<tr class="{k}"><td class="s">{mk(s)}</td><td class="k">{kl[k]}</td><td class="r">{mk(first_sentence(w))}</td></tr>')
    return f'<div class="judge"><div class="t">{head}</div><table class="jg">{"".join(rows)}</table></div>'


def left_html(q, r, has_img):
    o = []
    if q.get('how'): o.append(f'<div class="how"><span class="l">解き方</span>{mk(q["how"])}</div>')
    if r.get('body') and not q.get('steps'):
        o.append(r['body'])
        return ''.join(o)
    steps = []
    if q.get('steps') is not None:
        steps = q['steps']
    else:
        look = [w for w in (r.get('where') or []) if isinstance(w, str)]
        chips = chips_of(q)
        cb = ''.join(f'<div class="quote"><span class="chip{" bou" if m["k"] == "bou" else ""}">{esc(m["tag"])}</span><q>{mk(m.get("show") or m["t"])}</q></div>' for m in chips)
        if look or cb:
            steps.append(('本文のどこを見る？', ''.join(f'<div>{mk(w)}</div>' for w in look) + cb))
        th = r.get('think') or []
        for t in th[:3]:
            steps.append((None, t))
    n = 0
    for h, b in steps:
        n += 1
        hh = f'<span class="n">ステップ{n}</span>{mk(h) if h else ""}'
        if h is None:
            o.append(f'<div class="st"><div class="h"><span class="n">ステップ{n}</span></div><div class="b">{mk(b)}</div></div>')
        else:
            o.append(f'<div class="st"><div class="h">{hh}</div><div class="b">{mk(b) if not b.startswith("<") else b}</div></div>')
    if r.get('fig') and q.get('fig', True): o.append(r['fig'])
    if q.get('left'): o.append(q['left'])
    return ''.join(o)


def card_html(q, r, imgfn, imgsize, shot_h):
    no = f'{q["dai"]}　{q["no"]}'
    theme = q.get('theme') or r.get('theme', '')
    tag = q.get('tag') or r.get('kind', '')
    right = ''; wide = ''
    if imgfn:
        w, h = imgsize
        cap = '（上下を少し省略）' if q.get('_cut') else ''
        capd = f'<div class="cap">問題用紙{q["_pages"]}{cap}　<b style="background:#FFE58C">黄色</b>＝根拠　<b style="color:#C62828">赤い枠</b>＝傍線部</div>'
        if w / h > 1.15:      # 横に長い切り出し（2ページ以上）は、解き方の下に横いっぱいで
            ww = min(186, w / h * shot_h * 0.75); hh = h / w * ww
            wide = (f'<div class="wide"><div class="figh">図で見る（本文の根拠）入試問題の切り出し</div>'
                    f'<img src="file://{imgfn}" style="width:{ww:.1f}mm;height:{hh:.1f}mm">{capd}</div>')
        else:
            hh = shot_h; ww = w / h * hh
            if ww > 104: ww = 104; hh = h / w * ww
            right = (f'<div class="right" style="width:{max(ww, 40):.1f}mm"><div class="figh" style="display:block;text-align:left">図で見る（本文の根拠）入試問題の切り出し</div>'
                     f'<img src="file://{imgfn}" style="width:{ww:.1f}mm;height:{hh:.1f}mm">{capd}</div>')
    ans = q.get('ans') or r.get('ans', '')
    why = q.get('why', r.get('why'))
    bottom = []
    miss = q.get('miss')
    if miss: bottom.append(f'<div class="miss"><div class="h">間違えやすい！</div>{mk(miss)}</div>')
    rule = q.get('rule') or r.get('rule')
    if rule: bottom.append(f'<div class="rule"><div class="h">次の問題でも使える解き方</div>{mk(rule)}</div>')
    if q.get('go'): bottom.append(f'<div class="go"><div class="h">関連する語句</div>{mk(q["go"])}</div>')
    o = [f'<div class="qh"><span class="no">{esc(no)}</span><span class="th">{mk(theme)}</span><span class="tg">{esc(tag)}</span></div>',
         problem_html(q, r),
         f'<div class="ask"><span class="l">聞かれていること</span>{mk(q["ask"])}</div>',
         f'<div class="mid"><div class="left">{left_html(q, r, bool(imgfn))}</div>{right}</div>', wide,
         judge_html(q, r),
         f'<div class="ans"><span class="l">正解</span><span class="v">{mk(ans)}</span>' + (f'<div class="w">{mk(why)}</div>' if why else '') + '</div>',
         f'<div class="bottom">{"".join(bottom)}</div>' if bottom else '']
    return ''.join(o)


def doc(body, fs, title):
    c = (CSS + kobun.CSS).replace('FSpt', f'{fs}pt').replace('TITLE', title)
    return f'<html lang="ja"><head><meta charset="utf-8"><style>{c}</style></head><body>{body}</body></html>'


def pdf(body, fs, title):
    return HTML(string=doc(body, fs, title), base_url='/').write_pdf()


def npages(b): return pymupdf.open(stream=b, filetype='pdf').page_count


def fit(q, r, imgfn, imgsize, title):
    """1ページに入る、いちばん大きい切り出し（次に大きい文字）を選ぶ。"""
    shs = (175, 160, 148, 136, 125, 115, 105, 95, 85, 75) if imgfn else (0,)
    tries = [(sh, fs) for sh in shs for fs in (11, 10.5, 10)] + [(sh, fs) for sh in shs for fs in (9.5, 9)]
    for sh, fs in tries:
        b = pdf(card_html(q, r, imgfn, imgsize, sh), fs, title)
        if npages(b) == 1: return b, fs, sh
    print('  !! 1ページに入らない:', q['dai'], q['no'])
    return b, fs, sh


# ---------- 本文一覧 ----------
def list_image(p, tier, marks, qn_tags, xr=None):
    """ページ p（段 tier: None=全部）に問題ごとの色のマーカーと「問N」の札。札は段の上に帯を足して置く。"""
    im = draw(p, marks, mode='list')
    T = tiers(p)
    parts = []
    for t, (y0, y1) in enumerate(T):
        if tier is not None and t != tier: continue
        xa, xb = xr or (0, im.width)
        crop = im.crop((int(xa), y0 - 6, int(min(xb, im.width)), y1 + 6))
        tags = [(m, m['rects'][0]) for m in marks if m['p'] == p and m.get('_ltag') and shots.tier_of(p, (m['rects'][0][1] + m['rects'][0][3]) / 2) == t]
        if tags:
            TH = max(vtag(m['_ltag'], QTAG[m['q']]).height for m, _ in tags) + 10
            out = Image.new('RGB', (crop.width, crop.height + TH), 'white'); out.paste(crop, (0, TH))
            used = []
            for m, rc in sorted(tags, key=lambda z: -z[1][0]):
                tg = vtag(m['_ltag'], QTAG[m['q']])
                x = int((rc[0] + rc[2]) / 2 - tg.width / 2 - xa)
                while any(abs(x - u) < tg.width + 2 for u in used): x -= tg.width + 2
                used.append(x); out.paste(tg, (x, 3), tg)
            crop = out
        parts.append(crop)
    h = sum(c.height for c in parts) + 20 * (len(parts) - 1)
    out = Image.new('RGB', (max(c.width for c in parts), h), 'white'); y = 0
    for c in parts:
        out.paste(c, (0, y)); y += c.height + 20
    return out


def main(name, outpath):
    spec = importlib.import_module(name)
    Y, K = spec.Y, spec.K
    QQ = src.questions(Y, K); AA = src.answers(Y, K)
    PAGENO.update(src.pageno(Y, K))
    title = spec.TITLE
    log = []; parts = []
    qs = api.QS
    # 位置を決める
    for q in qs:
        D = api.DAI[q['dai']]
        qq = QQ.get((q['dai'], q['no']), {})
        r = dict(prob=qq.get('prob', ''), choices_text=qq.get('choices', []), ans=AA.get((q['dai'], q['no']), ''))
        if q.get('c'):
            q['check'] = [(q.get('syms', MARU)[i], '○' if c[0] == 's' else '×', c[2:]) for i, c in enumerate(q['c'])]
            q['j'] = ''.join(c[0] for c in q['c'])
        if q.get('kanji'):
            q['left'] = kanji_html(q['kanji']) + q.get('left', '')
        q['_r'] = r
        marks = list(q['m'])
        if q.get('auto', True) and not any(m['k'] == 'bou' for m in marks):
            pr = re.sub(r'<.+?>', '', q.get('prob') or r.get('prob') or '')
            for lab, ph in re.findall(r'線部\s*[（(]?([ア-ンA-Za-zａ-ｚＡ-Ｚ0-9０-９①-⑳]?)[）)]?\s*「(.+?)」', pr)[:1]:
                ph = max(re.split(r'[〜～…]+', ph), key=len)
                marks.insert(0, api.B(ph, f'傍線{lab}' if lab else '傍線部'))
        if q.get('auto', True) and not any(m['k'] == 'ev' for m in marks):
            k = 0
            for w in []:
                if isinstance(w, tuple):
                    for ph in re.findall(r'\[\[(.+?)\]\]', w[1]):
                        k += 1
                        marks.append(api.E(re.sub(r'<.+?>', '', ph), f'根拠{MARU[k - 1]}'))
        q['marks'] = resolve(marks, D['pages']) if marks else []
        for m in q['marks']:
            if m.get('err', 0) > 2: print(f'  ? {q["dai"]} {q["no"]} 誤差{m["err"]}: {m["t"]} ~ {m.get("ocr")}')
    shots.shot.order = sorted({(pp[0] if isinstance(pp, tuple) else pp) for D in api.DAI.values() for pp in D['pages']}, key=lambda p: -p)
    # 大問ごと
    first = True
    for did, D in api.DAI.items():
        dq = [q for q in qs if q['dai'] == did]
        # 本文一覧
        allm = []
        for i, q in enumerate(dq, 1):
            q['_qn'] = i
            tagged = False
            for m in q['marks']:
                mm = dict(m); mm['q'] = i
                if not tagged and m['k'] == 'ev':
                    mm['_ltag'] = q['no']; tagged = True
                allm.append(mm)
            if not tagged:
                for mm in allm[::-1]:
                    if mm['q'] == i: mm['_ltag'] = q['no']; break
        legend = ''.join(f'<span style="background:rgb{QTAG[q["_qn"]]}">{q["no"]}</span>' for q in dq if q['marks'])
        head = ''
        if first:
            head = (f'<div class="title1">{title}</div>'
                    '<div class="lead">このプリントだけで勉強できるように、<b>入試の問題と、答えの根拠になる本文を、問題用紙のまま</b>のせてあります。'
                    '①「聞かれていること」で何を答えるかをつかむ → ②「図で見る（本文の根拠）」の<span class="y">黄色のマーカー</span>を読む → ③ステップと選択肢の判定を読む。'
                    '<br><span class="y">黄色</span>＝答えの根拠　<span class="r">赤い枠</span>＝傍線部　<span class="chip">根拠①</span>＝マーカーの番号（左の説明と同じ）</div>')
            first = False
        intro = (D.get('intro') or '') + intro_html(D)
        body = f'{head}<div class="daih">大問{did}　{D["title"]}</div>{intro}'
        lp = []
        for k, lpe in enumerate(D['listpages']):
            p, tier, xr = (tuple(lpe) + (None,) * 3)[:3]
            im = list_image(p, tier, allm, None, xr)
            fn = f'{IMG}/{name}_list_{did}_{p}_{tier}.jpg'
            im.convert('RGB').save(fn, quality=82)
            lp.append((p, tier, fn, im.size))
        # 大問の見出し（＋場面の流れ・登場人物）は1ページ。本文一覧は1ページに1枚。
        if intro:
            parts.append(pdf(body, 11, title)); body = ''
        for k, (p, tier, fn, (w, h)) in enumerate(lp):
            maxh = 228 if body else 246
            W0 = shots.gray(p).shape[1]; H0 = sum(b - a for a, b in tiers(p)) + 120
            sc = min(186 / W0, maxh / H0)           # 全ページを入れたときと同じ文字の大きさ
            ww = w * sc; hh = h * sc
            if hh > maxh: hh = maxh; ww = w / h * hh
            sub = f'大問{did}　本文（問題用紙 {PAGENO[p]}ページ{"の上段" if tier == 0 else "の下段" if tier == 1 else ""}）'
            blk = (f'<div class="lhead">{sub}</div>'
                   + f'<div class="lsub">色のマーカー＝その問題の答えの根拠。札は問題の番号（問題ごとに色がちがう）。<span style="color:#C62828;font-weight:bold">赤い枠</span>＝傍線部。<b>まず自分で解いてから</b>、答えの場所を確かめよう。　<span class="lgd">{legend}</span></div>'
                   + f'<div class="limg"><img src="file://{fn}" style="width:{ww:.1f}mm;height:{hh:.1f}mm"></div>')
            parts.append(pdf(body + blk, 11, title)); body = ''
        if D.get('kobun'):
            parts.append(pdf(D['kobun'], 11, title))
        # 小問カード
        for q in dq:
            r = q['_r']
            fn = None; size = None
            if q['marks'] and q.get('img', True):
                im, keys = shot(q['marks']); q['_cut'] = shot.cut
                fn = f'{IMG}/{name}_{did}_{q["no"]}.jpg'.replace('(', '_').replace(')', '')
                im.save(fn, quality=85); size = im.size
                pg = []
                for p, t in keys:
                    s = f'{PAGENO[p]}ページ'
                    if s not in pg: pg.append(s)
                q['_pages'] = '・'.join(pg)
            b, fs, sh = fit(q, r, fn, size, title)
            parts.append(b); log.append((did, q['no'], fs, sh))
    out = pymupdf.open()
    for b in parts: out.insert_pdf(pymupdf.open(stream=b, filetype='pdf'))
    for i, pg in enumerate(out, 1):
        rr = pg.rect
        pg.insert_text((rr.width / 2 - 8, rr.height - 20), f'- {i} -', fontsize=9, fontname='helv', color=(0.3, 0.3, 0.3))
    out.set_metadata({'title': title})
    os.makedirs(os.path.dirname(os.path.abspath(outpath)), exist_ok=True)
    out.save(outpath, garbage=4, deflate=True)
    for l in log: print(*l)
    print('pages', out.page_count, '->', outpath)


# 問題用紙のページ番号（スキャンのPDFページ → 冊子の番号）。src.pageno で入れる。
PAGENO = {}

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
