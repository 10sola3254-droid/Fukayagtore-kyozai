# -*- coding: utf-8 -*-
"""本庄東 英語「とてもていねいな解説」の部品。
農大三（tools/nousan_eigo_teinei の nt.py・src.py）と公立（tools/nyushi_eigo_teinei の tk.py）の上に重ねる。
くわしい解説（tools/honjo_eigo/y{key}/d1〜d6.py）のデータを読み、本文の文・選択肢・答えはそこから取る。"""
import os, sys, re, importlib, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
T = os.path.abspath(os.path.join(HERE, '..'))
for q in ('smartwork/src', 'nousan_eigo', 'nyushi_eigo_teinei', 'nousan_eigo_teinei'):
    sys.path.insert(0, os.path.join(T, q))
import tk, nt, src as _src
from nt import *  # noqa
import ekana
HERE = os.path.dirname(os.path.abspath(__file__))   # tk・nt が書きかえるので、もう一度
KEY = ''
KFIX = {}
for l in open(os.path.join(HERE, 'kana.txt'), encoding='utf-8'):
    if '=' in l:
        a, b = l.strip().split('='); KFIX[a.lower()] = b

tk.CSS += r"""
.wg .c .k { font-size:7.6pt; line-height:1.15; color:#1E6FD9; }
.wt { display:grid; grid-template-columns:1fr 1fr; gap:0 5mm; font-size:10pt; margin-top:0.8mm; }
.wt div { border-bottom:0.7pt solid #d6b8e0; padding:0.35mm 1mm; display:flex; gap:2mm; align-items:baseline; }
.wt b.e { font-size:11pt; } .wt .k { font-size:8pt; color:#1E6FD9; } .wt .j { margin-left:auto; text-align:right; }
.flow { display:flex; flex-wrap:wrap; align-items:center; gap:1.5mm; margin:1.2mm 0; }
.flow .f { border:1.4pt solid #1F4E79; border-radius:1.5mm; padding:0.8mm 2.5mm; background:#fff; font-size:11.5pt; text-align:center; line-height:1.35; }
.flow .f.r1 { border-color:#C00000; background:#FDECEC; } .flow .f.y1 { border-color:#E0B000; background:#FFF9DC; }
.flow .ar { color:#E07B00; font-weight:bold; font-size:14pt; }
.flow .f small { display:block; font-size:9pt; color:#555; }
.half { break-inside:avoid; margin-bottom:5mm; }
.half + .half { break-before:page; }
.bk { display:flex; gap:3mm; margin:1mm 0; } .bk > div { flex:1; border:1.4pt solid #1F4E79; border-radius:1.5mm; padding:1mm 2.5mm; background:#fff; }
.bk > div.r1 { border-color:#C00000; background:#FFF5F5; } .bk .h { font-weight:bold; color:#1F4E79; } .bk .r1 .h { color:#C00000; }
.mondai { font-size:10.8pt; }
.pmap.g2 { display:grid; grid-template-columns:1fr 1fr; gap:0.8mm 1.5mm; }
"""


ORD = {'1st': 'first', '2nd': 'second', '3rd': 'third', '4th': 'fourth', '5th': 'fifth', '10th': 'tenth', '15th': 'fifteenth', '20th': 'twentieth', '25th': 'twenty-fifth', '19th': 'nineteenth', '18th': 'eighteenth'}


def kana(t):
    t = re.sub(r'<[^>]+>', ' ', t).replace('’', "'")
    t = re.sub(r'[(（〔]\s*[(（]?\s*[A-Z0-9]?\s*[)）]?\s*[)）〕]', ' ', t)      # (A)・〔 〕 は読まない
    t = re.sub(r'[¥￥]([\d,]+)', r'\1 yen', t)
    t = re.sub(r'\b(\d+(?:st|nd|rd|th))\b', lambda m: ORD[m.group(1)], t)      # 序数（足りないときは ORD に足す）
    out = []
    for w in re.findall(ekana.WORD, t):
        if w.lower() in KFIX: out.append(KFIX[w.lower()]); continue
        n = ekana._num(w) if w[0].isdigit() else None
        out.append(n or ekana.kana(w) or '')
        if not out[-1]: MISS.add(w)
    return ' '.join(x for x in out if x)


MISS = set()
_wg = tk.wg


def wg(en, ja, yaku='', kana_=None, spk=None):
    ks = '|'.join(kana(re.sub(r'^[*!^~]', '', x.strip())) or ' ' for x in en.split('|'))
    return _wg(en, ja, yaku, ks, spk)


def pm(s, on=(), here='ここを読む'):
    """本文の地図。段落が6つ以上なら2列にして場所をとらない"""
    h = nt.pm(s, on, here)
    return h.replace('class="pmap"', 'class="pmap g2"') if len(s.paras) > 5 else h


nt.wg = wg   # sen() もカタカナつきになる


class Src(_src.Src):
    def __init__(self, n):
        _src.KW = os.path.join(T, 'honjo_eigo')
        import common
        super().__init__(KEY, n)

    def words(self):
        for c in self.cards:
            for a, k in c.get('words', []): return a[0]
        return []

    def prob(self, i):
        return self.q(i)['prob'][-1][0][0]


def wtable(s):
    """大問のはじめの「先に見る単語」"""
    w = s.words()
    if not w: return ''
    return dougu('この話に出る単語（先に見ておく）', '<div class="wt">' + ''.join(f'<div><b class="e">{e}</b><span class="k">{k}</span><span class="j">{j}</span></div>' for e, k, j in w) + '</div>')


OKL = {'○': '○'}


def oxs(s, i, ok='本文と同じ', fix=None):
    rows = []
    for a, t, m, why, w in s.ox(i):
        if fix and a in fix: t, w = fix[a]
        why = ok if why == '○' else nt.TAGMAP.get(why, why)
        rows.append((a, t, m, why, w))
    r = tk.ox(rows)
    return r.replace(f'tagx t-none">{ok}<', f'tagx t-ok">{ok}<').replace('tagx t-none">本文と逆<', 'tagx t-rev">本文と逆<')


def card(s, i, no, title, yaru_, tool, first_, steps, machi_, note='', toan=None, q=None, half=False, ans=None):
    """1問ぶん。答えは くわしい解説（出版社の解答と照合ずみ）から取る。steps: [(見出し, 中身), …]"""
    n = s.D['n']
    a = ans or s.ans(i)
    b = (qhead(f'大問{n} {no}', title, '', first=half) + mondai(q or s.prob(i)) + yaru(yaru_) + dougu(*tool) + first(*first_) +
         ''.join(step(k, t, c) for k, (t, c) in enumerate(steps, 1)) + kotae(a, toan, note) + machi(machi_))
    return f'<div class="half">{b}</div>' if half else b


def flow(*xs):
    """流れ図。先頭 ! 赤わく、* 黄わく"""
    o = []
    for x in xs:
        c = {'!': ' r1', '*': ' y1'}.get(x[:1], '')
        o.append(f'<span class="f{c}">{mk(x[1:] if c else x)}</span>')
    return '<div class="flow">' + '<span class="ar">→</span>'.join(o) + '</div>'


def two(h1, b1, h2, b2, red=2):
    """2つをならべてくらべる図"""
    return (f'<div class="bk"><div{" class=r1" if red == 1 else ""}><div class="h">{h1}</div>{mk(b1)}</div>'
            f'<div{" class=r1" if red == 2 else ""}><div class="h">{h2}</div>{mk(b2)}</div></div>')


def tline(pts, segs):
    """時間の線。pts: [(字, 色)]、segs: 間の字"""
    n = len(pts); w = 640; x = lambda i: 50 + i * (w - 100) / (n - 1)
    s = f'<line x1="{x(0)}" y1="52" x2="{x(n - 1)}" y2="52" stroke="#1F4E79" stroke-width="3"/>'
    for i, (t, c) in enumerate(pts):
        a, _, b = t.partition('\n')
        s += f'<circle cx="{x(i)}" cy="52" r="7" fill="{c}"/><text x="{x(i)}" y="82" text-anchor="middle" font-size="17" font-weight="bold" fill="{c}">{a}</text><text x="{x(i)}" y="102" text-anchor="middle" font-size="13" fill="#333">{b}</text>'
    for i, t in enumerate(segs):
        s += f'<text x="{(x(i) + x(i + 1)) / 2}" y="36" text-anchor="middle" font-size="15" font-weight="bold" fill="#E07B00">{t}</text>'
    return f'<svg viewBox="0 0 {w} 112" style="width:100%;font-family:\'BIZ UDPGothic\'">{s}</svg>'


def head(s, title, story, qrows, extra='', first_=False):
    return daimon2(s.D['n'], title, story, qrows, extra=extra, first_=first_)


def cover(title, sub, rules, last):
    rows = ''
    for st in (3, 2, 1):
        for n in range(1, 7):
            xs = [x for x in nt.EASY if x[0] == n and x[3] == st]
            if xs and st > 1:
                rows += (f'<tr><td class="star">{"★" * st}{"☆" * (3 - st)}</td><td style="white-space:nowrap"><b>大問{n}</b> {"・".join(x[1] for x in xs)}</td>'
                         f'<td style="font-size:9.5pt">{"／".join(mk(x[2]) for x in xs)}</td></tr>')
    k = sum(1 for x in nt.EASY if x[3] == 3)
    return ('<div class="cv"><div class="cover"><h1>英語が苦手な人のための とてもていねいな解説</h1>'
            f'<div class="sub">{sub}　／　1問ずつ、1つずつ進めます。</div></div>'
            + ''.join(f'<div class="rule"><span class="n">{i}</span><div class="t"><b>{a}</b><br>{b}</div></div>' for i, (a, b) in enumerate(rules, 1))
            + '<div class="dmap"><div class="h">とりやすい順（ここから先にとる）</div>'
            f'<table class="ql"><tr><th>とりやすさ</th><th>問題</th><th>やること</th></tr>{rows}</table>'
            f'<p style="margin-top:1.2mm"><b>★★★は{k}問</b>。{last}</p></div></div>')


RULES = [
    ('全部読まなくていい。', '先に<b>問題</b>を読んで、本文で「さがす言葉」を決める。その言葉がある<b>1〜2文だけ</b>読めば答えが出る。'),
    ('問題の言葉と、本文の言葉は「同じ」か「言いかえ」。', "問題と同じ言葉は<span style='background:#E3F2FD;color:#1E6FD9;font-weight:bold;padding:0 1mm'>青</span>、"
     "目じるしは<span class='hl'>黄色</span>、答えは<span class='r'>赤</span>。"),
    ('英文は、かたまりごとに読む。', '上に<b>発音</b>、下に<b>意味</b>を書いています。左から順に、意味だけつないで読めば大丈夫。'),
    ('選択肢は「消していく」。', '本文に<b>ない</b>、本文と<b>逆</b>、<b>人や時</b>がちがう → ×。最後に残ったものが答え。'),
    ('書く問題・並べかえは「型」に入れる。', '1語ずつ<b>マス</b>に入れる形で見せています。並べかえは、全部並べてから数える。'),
]


def NP(*cards):
    return '<div class="np"></div>' + ''.join(cards)


def essay(s, theme, naze, R, easy, ex1, ex2, machi_, easyhead=('書きたいこと', 'かんたんな英語'), yes='Yes', fixed=(0, 1, 2), kata='意見 → 理由2つ → 自分の例 → まとめ',
          s1='ほかの題でも使えるので、まるごと覚える。', s2=('理由は「かんたんな文」でよい', '1つ選んで First、もう1つ選んで Second のあとに書く。')):
    """大問6 英作文（9文の型）。R: [(役わり, 英語, 意味)]×9、easy: 理由の言いかえ表、ex1: くわしい文（wg の引数＋説明）、ex2: 自分の例（同じ）"""
    h = head(s, '英作文（8〜10文で書く）', f'「<b>{theme}</b>」に、自分の考えを8〜10文で書く。長く見えるが、<b>型に入れれば{len(R)}文</b>になる。1文は短くてよい。',
             [('英作文', kata, 2)])
    nw = lambda t: f'<span style="white-space:nowrap">{t}</span>'
    tb = dt(['', '役わり', '英語', '意味'], [[str(i), nw(a), b, c] for i, (a, b, c) in enumerate(R, 1)])
    q = (qhead('大問6 英作文', f'型に入れて{len(R)}文書く', '', first=True) + mondai(s.prob(1)) + yaru(f'{yes} に決めて、<b>{len(R)}つの文</b>を上から順にうめる。') +
         dougu(f'{len(R)}文の型（太い字は、いつも同じ）', tb) + first(f'まず <b>{yes}</b> に決める。', naze) +
         step(1, f'いつも同じ{len(fixed) + 1}つの文を書く', flow(*[re.sub('<[^>]+>', '', x) for x in [R[i][1] for i in fixed]], '（最後）' + re.sub('<[^>]+>', '', R[-1][1])) + f'<p>これだけで<b>{len(fixed) + 1}文</b>。{s1}</p>') +
         step(2, s2[0], dt(list(easyhead), easy) + f'<p>{s2[1]}</p>') +
         step(3, '1つずつ「くわしく」を足す', wg(*ex1[:3]) + ex1[3]) +
         step(4, '自分の例を書いて、文の数を数える', wg(*ex2[:3]) + ex2[3] + '<p>最後に<b>ピリオドの数</b>を数える。8〜10ならOK。</p>') +
         kotae(f'答えの例（{len(R)}文）', [' '.join(re.sub(r'<[^>]+>', '', b) for a, b, c in R)]) + machi(machi_))
    return [h, q]
