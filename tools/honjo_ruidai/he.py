# -*- coding: utf-8 -*-
"""本庄東 英語 類題プリント（大問別）の部品。組版は公立・農大三の英語類題（../ruidai_eigo2026・../ruidai_nousan_eigo）と同じ。
原稿は e{年}_{回}.py の D1〜D6（SHEET(...)）。
・選択肢 opts は「正しいものを先頭」に書く。ならびは自動でまぜて、記号（ア〜）と答え・○×表も自動で出る → 答えの書きまちがいが起きない。
・並べかえは RO('日本文', '正しい順|に|区切った|語句', '後ろに続く語', …)。記号・問題文・何番目の答えも自動。
・英文の発音カタカナは、答えと解説のページだけに自動で付く（kr()）。足りない語は ../honjo_eigo_teinei/kana.txt に足す。"""
import os, sys, re, random, subprocess, types
HERE = os.path.dirname(os.path.abspath(__file__))
T = os.path.abspath(os.path.join(HERE, '..'))
for q in ('ruidai_rika2026', 'ruidai_shakai2026', 'ruidai_eigo2026'):
    sys.path.insert(0, os.path.join(T, q))
from ek import *   # noqa
import rf, sunpo_off   # noqa（寸法線の自動変換を止める）
sys.path.append(os.path.join(T, 'smartwork/src'))   # 最後に足す（lib.py などの名前がぶつかるため）
import ekana
HERE = os.path.dirname(os.path.abspath(__file__))
KANA = 'アイウエオカキクケコ'
MARU = '①②③④⑤⑥⑦⑧⑨⑩'
KFIX = dict(l.strip().split('=') for l in open(os.path.join(T, 'honjo_eigo_teinei', 'kana.txt'), encoding='utf-8') if '=' in l)
KFIX = {a.lower(): b for a, b in KFIX.items()}
MISS = set()
SEEN = {}


def yomi(w):
    if w.lower() in KFIX: r = KFIX[w.lower()]
    else: r = (ekana._num(w) if w[0].isdigit() else None) or ekana.kana(w)
    if not r: MISS.add(w)
    else: SEEN[w.lower()] = r
    return r or ''


ORD = {'19th':'ナインティーンス','1st': 'ファースト', '2nd': 'セカンド', '3rd': 'サード', '4th': 'フォース', '5th': 'フィフス', '8th': 'エイス', '10th': 'テンス', '12th': 'トゥエルフス', '15th': 'フィフティーンス', '20th': 'トゥエンティイス', '25th': 'トゥエンティフィフス', '30th': 'サーティイス'}   # 足りないときは KeyError → ここに足す


def kr(en):
    """英文の1語ずつの上に発音カタカナ"""
    out = []
    for p in re.split(r'(<[^>]+>)', en.replace('’', "'")):
        if p.startswith('<'): out.append(p); continue
        o = ''
        p = re.sub(r'\b(\d+(?:st|nd|rd|th))\b', lambda m: '\0%s\0' % m.group(1), p)      # 序数（10th など）
        p, ords = re.sub('\0(.*?)\0', '\1', p), re.findall('\0(.*?)\0', p)
        ords0 = list(ords)
        for t in re.split(r'([(（]\s*[A-Z0-9]\s*[)）])', p):
            if re.fullmatch(r'[(（]\s*[A-Z0-9]\s*[)）]', t): o += t; continue
            o += re.sub('(\1|%s)(?:~([ァ-ヶー]+))?' % ekana.WORD, lambda m: '<ruby>%s<rt>%s</rt></ruby>' % (ords.pop(0), ORD[ords0.pop(0)]) if m.group(1) == '\1' else '<ruby>%s<rt>%s</rt></ruby>' % (m.group(1), m.group(2) or yomi(m.group(1))), t)
        out.append(o)
    return '<span class="kr">%s</span>' % ''.join(out)


def nk(t): return re.sub('~[ァ-ヶー]+', '', t)      # 読みの指定を消す（問題ページ用）


def _mix(items, seed):
    r = random.Random(seed); ix = list(range(len(items)))
    r.shuffle(ix)
    return ix


def grid(opts, cols, small=False):
    return '<div style="display:grid;grid-template-columns:repeat(%d,1fr);gap:0.4mm 4mm;margin:0.8mm 0 0 3mm%s">%s</div>' % (
        cols, '', ''.join('<div style="padding-left:1.4em;text-indent:-1.4em">%s %s</div>' % (KANA[i], o) for i, o in enumerate(opts)))


class X:
    """1問。q 問題文／a 答え（opts があるときは書かない）／body 解説／en 完成した英文／ja その訳／opts [正, 誤, 誤, 誤]（(文, 訳, 理由) なら○×表が出る）／
    k 正解の数／seed ならびを変える／cols 選択肢の列／h 書く場所(mm)／NOT 「書かれていないもの」をえらぶ問題"""
    def __init__(s, q, a='', body='', en='', ja='', opts=None, k=1, seed=0, cols=None, h=4, NOT=False, ttl='', miss=(), steps=(), keep=False):
        s.h, s.ttl, s.miss, s.steps = h, ttl, list(miss), list(steps)
        s.tab = ''
        if opts:
            txt = [o[0] if isinstance(o, tuple) else o for o in opts]
            ix = list(range(len(opts))) if keep else _mix(opts, re.sub('<[^>]+>', '', q) + str(seed))
            L = max(len(re.sub('<[^>]+>', '', t)) * (2 if re.search('[ぁ-んァ-ヶ一-龥]', t) else 1) for t in txt)
            s.colsA = cols or (2 if L <= 20 else 1)
            s.colsB = cols or (4 if L <= 16 else 2 if L <= 44 else 1)
            s.opts = [txt[i] for i in ix]
            good = sorted(ix.index(j) for j in range(k))
            a = '・'.join('%s %s' % (KANA[g], s.opts[g]) if k == 1 and len(s.opts[g]) < 76 else KANA[g] for g in good)
            s.letters = ''.join(KANA[g] for g in good)
            if any(isinstance(o, tuple) for o in opts):
                rows = [['', '選択肢の意味', '○×', '本文のどこ・理由']]
                for n, i in enumerate(ix):
                    o = opts[i]
                    rows.append([KANA[n], o[1], '<b class="r">答え</b>' if NOT and i < k else '○' if (i < k) != NOT else '×', o[2]])
                s.tab = '<div class="oxt">' + tbl(rows) + '</div>'
        else:
            s.opts = None; s.letters = ''
        s.q, s.a = q, a
        if en and re.sub('<[^>]+>', '', s.a).replace('（例）', '') == nk(en): s.a = kr(en) + ('（例）' if '（例）' in s.a else ''); en = ''
        s.body = body + (('<p class="fin">%s</p>' % kr(en)) if en else '') + (('<p class="ja">%s</p>' % ja) if ja else '')

    def anl(s):
        if s.h == 0: return ''
        if s.h >= 6: return '<div class="ln"></div>' * (2 if s.h >= 9 else 1)
        return '<div class="anl">%s（　　　　　）</div>' % getattr(s, 'nth', '答え')
    def qa(s): return s.q + (grid(s.opts, s.colsA) if s.opts else '')
    def qb(s): return s.q + (grid(s.opts, s.colsB) if s.opts else '')


def RO(ja, right, tail, why='', nth=4, seed=0, head='', alt=(), **kw):
    """並べかえ。right＝正しい順を | で区切る。nth＝何番目を聞くか"""
    ws = right.split('|')
    ix = _mix(ws, right + str(seed))
    if ix == list(range(len(ws))): ix = ix[1:] + ix[:1]
    low = lambda w: w if head or re.match(r"I\b|I'|[A-Z]\w+ [A-Z]", w) or w in PROPER else w[0].lower() + w[1:]
    lab = [low(nk(ws[i])) if i == 0 else nk(ws[i]) for i in ix]
    q = '%s<br>%s<b>（</b> %s <b>）</b> %s' % (ja, head + ' ' if head else '', '　'.join('<span style="white-space:nowrap">%s. %s</span>' % (KANA[n], w) for n, w in enumerate(lab)), nk(tail))
    g = ix.index(nth - 1)
    fig = '<div class="ro">%s' % (('<div class="t">%s</div>' % kr(head)) if head else '')
    for i, w in enumerate(ws):
        fig += '<div class="b%s"><small>%s</small>%s</div>' % (' on' if i == nth - 1 else '', MARU[i], kr(w))
    fig += '<div class="t">%s</div></div>' % kr(tail)
    x = X(q, '%s %s（%d番目）' % (KANA[g], lab[g], nth), (('<p>%s</p>' % why) if why else '') + fig + '<p class="ja">%s</p>' % re.sub('<[^>]+>|「|」', '', ja), **kw)
    x.letters = KANA[g]; x.nth = '%d番目' % nth
    return x


PROPER = {'July', 'Hokkaido', 'Okinawa', 'Kyoto', 'Ken', 'Japan', 'English', 'Mr.', 'Ms.', 'Emi', 'Yuki', 'Tokyo'}


def TY(name, key, *xs):
    """A の1つの型（2問）"""
    assert len(xs) == 2, name
    return (name, key, xs)


def PS(paras, notes=None, per=0):
    """本文 [(英語, 訳)] → 問題用（英語だけ）。段落ごとのかたまり（枠はつながって見える）"""
    o = ['<div class="px%s%s">%s</div>' % (' f' if i == 0 else '', ' l' if i == len(paras) - 1 and not notes else '', nk(e)) for i, (e, j) in enumerate(paras)]
    if notes: o.append('<div class="px l" style="font-size:9.5pt;text-indent:0">（注）' + '　　'.join('%s　%s' % kv for kv in notes) + '</div>')
    return o


def PA(paras):
    """本文と訳（カタカナつき・答えのページ）。段落ごとに1かたまり"""
    o = ['<p><b>本文と訳</b>（<span style="background:#FFF6B3">黄色</span>＝答えの根拠）</p>']
    for i, (e, j) in enumerate(paras):
        o.append('<div class="box pa"><p class="en">%s</p><p class="ja">訳：%s</p></div>' % (kr(e), j))
    return o


def TK(lines, ja=None):
    if ja: lines = [(a, e, j) for a, e, j in lines]
    """対話文 [(人, 英語, 訳)]"""
    if not ja:
        return ['<div class="box" style="font-size:12pt">%s</div>' % ''.join('<div class="tk"><b>%s</b><span>%s</span></div>' % (a, nk(e)) for a, e, j in lines)]
    return ['<p><b>対話文と訳</b></p><div class="box pa">%s</div>' % ''.join('<div class="tk"><b>%s</b><span><span class="en">%s</span><br><span class="ja">%s</span></span></div>' % (a, kr(e), j) for a, e, j in lines)]


strip = lambda s: re.sub(r'\{[^}]*\}', '', s)                       # 問題ページ用：{q} … {/} の印を消す
mark = lambda s: re.sub(r'\{q\d?\}', '<span style="background:#FFF6B3">', s).replace('{/}', '</span>')
SP = lambda P: [(strip(e), j) for e, j in P]
MP = lambda P: [(mark(e), j) for e, j in P]


def W(a, b, ans, body, en, ja, ttl='', **k):
    """大問3 書きかえの1問"""
    return X('%s<br>%s' % (a, b), ans, body, en=en, ja=ja, ttl=ttl, h=2, **k)


def GBOX(G):
    """対話文の選択肢（8つ）と答えらん（問題ページ）"""
    return ['<div class="box">%s</div><p style="text-align:center;margin:3mm 0">%s</p>' % (grid(G, 2), '　　'.join('( %d )〔　　　　〕' % i for i in range(1, 5)))]


def GTAB(G, J):
    h = len(G) // 2
    return ['<div class="oxt">%s</div>' % tbl([['', '選択肢', '意味', '', '選択肢', '意味']] + [[KANA[i], kr(G[i]), J[i], '<b>%s</b>' % KANA[i + h], kr(G[i + h]), J[i + h]] for i in range(h)])]


def PICK(L, G, J, n, right, ttl, steps, miss=(), p='.'):
    """対話文の空所 n。前後の発言を自動で再掲する"""
    i = G.index(right); k = next(m for m, l in enumerate(L) if '( %d )' % n in l[1])
    x = X(''.join('<div class="tk"><b>%s</b><span>%s</span></div>' % (a, nk(e)) for a, e, j in L[max(0, k - 1):k + 1]), '%s %s' % (KANA[i], right), '', ttl=ttl, steps=steps, miss=miss, h=0, en=right + p, ja=J[i])
    x.letters = KANA[i]; x.hide = 1
    return x


def y(s): return '<span style="background:#FFF6B3">%s</span>' % s


def ess(en, ja, rows, check):
    """英作文の答えの例。en・ja は文ごとの list、rows は型の表"""
    o = tbl([['', '役目', '英文（番号＝何文目か）', '意味']] + [[a, b, ' '.join('%s%s' % (MARU[i], kr(en[i])) for i in r), ' '.join(ja[i] for i in r)] for a, b, r in rows])
    o += '<p style="margin-top:1mm"><b>文の数：%d文</b>（8〜10文に入っている）</p>' % len(en)
    return '<div class="oxt ess">%s</div>' % o


CSS = r"""
.box{border:1.2px solid #777;border-radius:2mm;padding:1.5mm 3mm;margin:1.5mm 0;background:#fff}
ruby{ruby-align:center} rt{font-size:5.6pt;color:#1E6FD9;line-height:1.05;font-weight:400;letter-spacing:-0.2px}
.kr{line-height:1.95} .fin{font-size:11.5pt;margin:0.6mm 0 0} p.ja,span.ja{color:#555;font-size:9.6pt;line-height:1.5;margin:0}
.pa p.en{text-indent:1em;margin:0;font-size:11.2pt} .pa .en{font-size:11.2pt}
.tk{display:grid;grid-template-columns:14mm 1fr;margin:0.5mm 0;line-height:1.65}
.oxt table.grid{font-size:10pt!important} .oxt table.grid td{text-align:left} .oxt td .kr{display:inline-block;padding-top:0.8mm;line-height:1.8} .oxt td:nth-child(3){white-space:nowrap}
.ro{display:flex;flex-wrap:wrap;align-items:flex-end;gap:1.2mm;margin:1mm 0} .ro .b{border:1.3pt solid #1F4E79;border-radius:1.2mm;padding:0.3mm 1.6mm 0.6mm;background:#fff;text-align:center;font-size:11.2pt;white-space:nowrap}
.ro .b small{display:block;font-size:7.5pt;color:#1F4E79;line-height:1.1} .ro .b.on{border-color:#C00000;background:#FDECEC} .ro .b.on small{color:#C00000}
.ess td:nth-child(3){white-space:normal!important} .ess td:nth-child(2){white-space:nowrap}
.al{white-space:nowrap} .ac .ans .av{font-size:12pt!important;line-height:1.45} .ac .chk{position:static!important;float:right;margin:0 0 0.5mm 1.5mm} .ac .rq{padding-right:2mm!important}
.ac p{line-height:1.45;margin:0.3mm 0} .ac{padding:1mm 2.5mm!important;margin-bottom:1.5mm!important;font-size:11pt}
.anl{text-align:right;font-size:10.5pt;margin-top:0.8mm} .q i,.rq i,.mondai i{font-style:normal}
.px{border-left:1.2px solid #777;border-right:1.2px solid #777;padding:0.3mm 3mm;font-size:12pt;line-height:1.7;text-indent:1.2em} .px.f{border-top:1.2px solid #777;padding-top:1.5mm;border-radius:2mm 2mm 0 0} .px.l{border-bottom:1.2px solid #777;padding-bottom:1.5mm;border-radius:0 0 2mm 2mm;margin-bottom:2.5mm}
.ro .t{font-size:11.2pt;padding-bottom:0.6mm} .ln{border-bottom:0.6pt solid #888;height:9mm}
"""


def SHEET(sub, bsub, A, B, pre=(), pre_ans=(), lab='問%d', field='英語', title=''):
    return types.SimpleNamespace(sub=sub, bsub=bsub, A=A, B=B, pre=list(pre), pre_ans=list(pre_ans), lab=lab, title=title)


def blocks(M, t, dai):
    o = [wrap(globals()['title'](t, ''), '<div style="font-size:9.5pt;color:#555;margin:-1mm 0 1.5mm">%s</div>' % M.sub), sec('a', 'A　型の確認', '1つの型につき2問')]
    for i, (name, key, xs) in enumerate(M.A, 1):
        o.append(kgroup('問%d' % i, name, [(x.qa() + x.anl(), 0) for x in xs]))
    o += [BRK, wrap(sec('ans', 'A の答えと解説', '○△×に印をつけよう'))]
    for i, (name, key, xs) in enumerate(M.A, 1):
        o.append(akh('問%d' % i, key or name))
        o.append(apair(*[ac('問%d-%d' % (i, n + 1), x.qa(), x.a, x.tab + x.body) for n, x in enumerate(xs)]))
    o += [BRK, wrap(sec('b', 'B　本番と同じ形の類題', M.bsub))]
    o += [wrap(p) for p in M.pre]
    for i, x in enumerate(M.B, 1):
        if not getattr(x, 'hide', 0): o.append(bq(M.lab % i, x.qb() + x.anl(), 0))
    o += [BRK, wrap(sec('ans', 'B の答えと解説'))]
    o += [wrap(p) for p in M.pre_ans]
    for i, x in enumerate(M.B, 1):
        ps = [rhead('英語', '大問%d%s' % (dai, M.lab % i), x.ttl), mondai(x.qb().replace('<div class="ln"></div>', '')), answer(x.a)]
        st = list(x.steps)
        for n, s in enumerate(st):
            if n == 1: o.append(wrap(*ps)); ps = []
            ps.append(step(n + 1, s[0], s[1]))
        if x.tab and st: o.append(wrap(*ps)); ps = []     # 表は次のページへ送れるように分ける
        ps.append(x.tab + x.body)
        if x.miss: ps.append(miss(x.miss))
        o.append(wrap(*ps))
    return o


def build(M, key, dai, kai, out):
    t = '本庄東 %s年度 %s 英語 類題プリント　大問%d' % (key[:4], kai, dai)
    html = rf.build(t, blocks(M, t, dai))
    for a in ('数学', '理科', '社会'): html = html.replace('中3 ' + a, '中3 英語')
    html = html.replace('</style>', CSS + '</style>', 1)
    hp = '/tmp/honjo_eigo_ruidai_%s_%d.html' % (key, dai)
    open(hp, 'w').write(html)
    r = subprocess.run(['node', 'render.js', hp, os.path.abspath(out)], cwd='/home/claude/build', capture_output=True, text=True)
    rep = r.stdout + r.stderr
    bad = [l for l in rep.splitlines() if re.match(r'p\d+: over=([3-9]|\d\d)', l) or ('WIDE' in l and l.strip() != 'WIDE:[]') or 'PAGEERR' in l]
    print(os.path.basename(out), 'ページ', len(re.findall(r'^p\d+:', rep, re.M)), 'B:', ' '.join(x.letters or re.sub('<[^>]+>', '', x.a)[:14] for x in M.B), ('⚠ ' + ' / '.join(bad)) if bad else 'OK')
