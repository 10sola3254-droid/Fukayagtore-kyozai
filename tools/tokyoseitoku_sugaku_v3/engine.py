# -*- coding: utf-8 -*-
"""東京成徳深谷 数学 くわしい解説（改善版）HTML→PDF 生成エンジン"""
import re, html, os, subprocess, json

HERE = os.path.dirname(os.path.abspath(__file__))
KATEX = os.path.join(HERE, 'node_modules/katex/dist')

def M(s):
    """$...$ を KaTeX 用 span に変換。それ以外はそのまま HTML として扱う。"""
    def rep(m):
        return '<span class="m">' + html.escape(m.group(1)) + '</span>'
    return re.sub(r'\$(.+?)\$', rep, s, flags=re.S)

# ---------- 部品 ----------
def eq(rows, size='big'):
    """縦にそろえた途中式。rows: (左辺, '= 右辺', 注) のタプル。
    左辺が '' の行は等号の位置だけそろえて続ける。注は短い理由。"""
    out = [f'<table class="eq {size}">']
    for r in rows:
        if isinstance(r, str):
            out.append(f'<tr><td colspan="3" class="eqtxt">{M(r)}</td></tr>')
            continue
        l, rr = r[0], r[1]
        note = r[2] if len(r) > 2 else ''
        out.append('<tr><td class="l">' + (f'<span class="d">{html.escape(l)}</span>' if l else '') +
                   '</td><td class="r">' + (f'<span class="d">{html.escape(rr)}</span>' if rr else '') +
                   '</td><td class="n">' + (M(note) if note else '') + '</td></tr>')
    out.append('</table>')
    return ''.join(out)

def dm(tex, note=''):
    """1 行の大きい式（中央寄せでなく左寄せ）"""
    return f'<div class="dm"><span class="d">{html.escape(tex)}</span>' + (f'<span class="n">{M(note)}</span>' if note else '') + '</div>'

def p(s):
    return f'<p>{M(s)}</p>'

def warn(where, why, how):
    return ('<div class="warn"><div class="wt">まちがえやすい</div>'
            f'<div><b>どこで：</b>{M(where)}</div><div><b>なぜ：</b>{M(why)}</div><div><b>防ぐには：</b>{M(how)}</div></div>')

def note(s):
    return f'<div class="note">{M(s)}</div>'

def row(left, right, lw=None):
    st = f' style="flex:0 0 {lw}"' if lw else ''
    return f'<div class="row"><div class="rl"{st}>{left}</div><div class="rr">{right}</div></div>'

def table(rows, cls='tb'):
    out = [f'<table class="{cls}">']
    for i, r in enumerate(rows):
        out.append('<tr>' + ''.join((f'<th>{M(c)}</th>' if (i == 0 or j == 0) and cls != 'tbplain' else f'<td>{M(c)}</td>') for j, c in enumerate(r)) + '</tr>')
    out.append('</table>')
    return ''.join(out)

def S(head, *body):
    return {'h': head, 'b': ''.join(body)}

class Prob:
    def __init__(self, no, title, kind, q, focus, steps, ans, kq, ka,
                 fig='', qfig_w=None, brk=False, kfig='', kspace=1, ka_short=None, after=''):
        self.__dict__.update(locals())

# ---------- HTML ----------
CSS = r"""
@page { size: A4; }
* { box-sizing: border-box; }
body { width: 184mm; font-family: 'BIZ UDPGothic', sans-serif; font-size: 12pt; line-height: 1.5; color: #111; margin: 0; }
.katex { font-size: 1.12em; font-family: KaTeX_Main, 'BIZ UDPGothic', serif; }
.katex .mathnormal { font-family: KaTeX_Math, 'BIZ UDPGothic'; }
.katex .mord.text, .katex .text { font-family: 'BIZ UDPGothic', sans-serif; }
.hl { background: #fbd9bd; border-bottom: 2px solid #c2410c; padding: 0 1px; }
.ac { color: #c2410c; font-weight: bold; }
.nv { color: #1f3a5f; }
.cover { border-bottom: 3px solid #1f3a5f; padding-bottom: 6px; margin-bottom: 8px; }
.cover h1 { font-size: 20pt; margin: 0; color: #1f3a5f; }
.cover .sub { font-size: 11pt; color: #333; }
.howto { border: 1.5px solid #1f3a5f; border-radius: 4px; padding: 6px 10px; margin: 6px 0 10px; font-size: 11.5pt; }
.howto ol { margin: 2px 0 0 1.2em; padding: 0; }
.daimon { font-size: 14pt; font-weight: bold; color: #fff; background: #1f3a5f; padding: 3px 10px; margin: 4px 0 8px; break-after: avoid; }
.prob { margin: 0; padding: 0 0 12px; }
.pk { display: flow-root; }
.prob.keep { break-inside: avoid; }
.ph { display: flex; align-items: baseline; gap: 10px; border-bottom: 2px solid #1f3a5f; padding-bottom: 2px; margin-bottom: 6px; break-after: avoid; }
.ph .no { font-size: 13pt; font-weight: bold; color: #fff; background: #1f3a5f; padding: 0 8px; border-radius: 3px; white-space: nowrap; }
.ph .ttl { font-size: 19pt; font-weight: bold; color: #1f3a5f; flex: 1; line-height: 1.25; }
.ph .kind { font-size: 10.5pt; color: #1f3a5f; border: 1px solid #1f3a5f; padding: 0 6px; border-radius: 10px; white-space: nowrap; }
.lbl { display: inline-block; font-weight: bold; font-size: 12pt; color: #1f3a5f; border-left: 5px solid #1f3a5f; padding-left: 6px; margin: 5px 0 2px; break-after: avoid; }
.mondai { border: 1.5px solid #333; border-radius: 4px; padding: 6px 10px; font-size: 13pt; break-inside: avoid; }
.mondai .qf { display: flex; gap: 12px; align-items: flex-start; }
.mondai .qf .qt { flex: 1; }
.focus { margin: 2px 0 0; padding: 0 0 0 4px; break-inside: avoid; }
.focus li { margin: 1px 0 1px 1.2em; }
.step { margin: 6px 0 4px; break-inside: avoid; }
.step .sh { display: flex; align-items: center; gap: 8px; break-after: avoid; }
.step .sn { flex: 0 0 24px; height: 24px; border-radius: 50%; background: #1f3a5f; color: #fff; font-weight: bold; text-align: center; line-height: 24px; font-size: 12pt; }
.step .st { font-size: 14.5pt; font-weight: bold; color: #1f3a5f; }
.step .sb { margin-left: 32px; }
.step p { margin: 2px 0; }
table.eq { border-collapse: collapse; margin: 4px 0 4px 6px; }
table.eq td { padding: 2px 2px; vertical-align: middle; }
table.eq td.l { text-align: right; white-space: nowrap; }
table.eq td.r { text-align: left; white-space: nowrap; padding-right: 14px; }
table.eq td.n { font-size: 11pt; color: #1f3a5f; padding-left: 6px; }
table.eq.big td.l .katex, table.eq.big td.r .katex { font-size: 1.42em; }
table.eq.mid td.l .katex, table.eq.mid td.r .katex { font-size: 1.27em; }
table.eq td.n .katex { font-size: 1em; }
table.eq td.eqtxt { font-size: 11pt; color: #1f3a5f; padding: 2px 0 0; }
.dm { margin: 4px 0 4px 6px; display: flex; align-items: center; gap: 14px; flex-wrap: wrap; }
.dm .d .katex { font-size: 1.42em; }
.dm .n { font-size: 11pt; color: #1f3a5f; }
.warn { border: 1.5px dashed #c2410c; border-radius: 4px; padding: 4px 8px; margin: 6px 0 4px 32px; font-size: 11.5pt; break-inside: avoid; }
.warn .wt { font-weight: bold; color: #c2410c; }
.note { margin: 4px 0 2px 32px; font-size: 11.5pt; border-left: 3px solid #9aa8b8; padding-left: 6px; }
.row { display: flex; gap: 12px; align-items: center; }
.row .rl { flex: 1; }
.kotae { margin: 8px 0 6px; font-size: 15pt; font-weight: bold; border: 2.5px solid #1f3a5f; border-radius: 4px; padding: 4px 12px; display: inline-block; break-inside: avoid; }
.kotae .katex { font-size: 1.15em; }
.jibun { border: 1.5px solid #1f3a5f; border-radius: 4px; padding: 5px 10px; margin-top: 4px; break-inside: avoid; }
.jibun .jt { font-weight: bold; color: #1f3a5f; }
.jibun .js { border-top: 1px dotted #9aa8b8; margin-top: 6px; min-height: 50px; }
table.tb { border-collapse: collapse; margin: 4px 0; }
table.tb th, table.tb td { border: 1px solid #333; padding: 3px 10px; text-align: center; font-size: 13pt; }
table.tb .katex { font-size: 1.15em; }
table.tb th { background: #e8edf3; }
svg text { font-family: 'BIZ UDPGothic', sans-serif; }
.anssec h2 { font-size: 18pt; color: #1f3a5f; border-bottom: 3px solid #1f3a5f; margin: 0 0 8px; }
.ak { break-inside: avoid; border-bottom: 1px dashed #9aa8b8; padding: 4px 0 6px; }
.ak .an { font-weight: bold; color: #fff; background: #1f3a5f; padding: 0 6px; border-radius: 3px; margin-right: 6px; }
.ak .aa { font-weight: bold; font-size: 13pt; }
.ak .katex { font-size: 1.1em; }
.ak table.eq td.l .katex, .ak table.eq td.r .katex { font-size: 1.2em; }
ruby rt { font-size: 8pt; }
"""

JS = r"""
<script src="%(k)s/katex.min.js"></script>
<script>
window.__errs = [];
const macros = {"\\hl": "\\htmlClass{hl}{#1}", "\\ac": "\\htmlClass{ac}{#1}"};
document.querySelectorAll('.m, .d').forEach(el => {
  const t = el.textContent;
  try { katex.render(t, el, {displayMode: false, throwOnError: true, trust: true, strict: false, macros});
    if (el.classList.contains('d')) { /* displaystyle */ }
  } catch (e) { window.__errs.push(t + ' :: ' + e.message); el.style.color = 'red'; }
});
document.fonts.ready.then(() => {
  const H = 1026;
  const secs = Array.from(document.querySelectorAll('.pk'));
  let page = [], used = 0;
  const flush = () => {
    if (!page.length) return;
    const rest = H - used;
    const tgt = page.filter(e => e.querySelector('.js'));
    if (rest > 0 && tgt.length) tgt.forEach(e => { const js = e.querySelector('.js'); js.style.height = (js.offsetHeight + Math.floor(rest / tgt.length) - 2) + 'px'; });
    page = []; used = 0;
  };
  window.__h = secs.map(e => e.offsetHeight);
  const sim = (e) => {  // 複数ページにまたがる節の、最後のページの使用量
    const ch = Array.from(e.children); let pos = 0;
    ch.forEach((c, k) => {
      const h = (k + 1 < ch.length ? ch[k + 1].offsetTop : e.offsetTop + e.offsetHeight) - c.offsetTop;
      if (pos + h > H && pos > 0) pos = 0;
      pos += h;
    });
    return pos;
  };
  secs.forEach((e, i) => {
    const h = e.offsetHeight;
    if (page.length && used + h > H) flush();
    if (!page.length && i > 0) e.style.breakBefore = 'page';
    if (h <= H) { page.push(e); used += h; }
    else { page.push(e); used = sim(e); }
  });
  flush();
  window.__done = true;
});
</script>
"""

def render_prob(pr, idx):
    cls = 'prob pk'
    h = [f'<section class="{cls}">' + (f'<div class="daimon">{M(pr.daimon)}</div>' if getattr(pr,'daimon',None) else ''),
         f'<div class="ph"><span class="no">{pr.no}</span><span class="ttl">{M(pr.title)}</span><span class="kind">{pr.kind}</span></div>',
         '<div class="lbl">問題</div>']
    if pr.fig:
        h.append(f'<div class="mondai"><div class="qf"><div class="qt">{M(pr.q)}</div><div>{pr.fig}</div></div></div>')
    else:
        h.append(f'<div class="mondai">{M(pr.q)}</div>')
    if pr.focus:
        h.append('<div class="lbl">最初に注目すること</div><ul class="focus">' + ''.join(f'<li>{M(f)}</li>' for f in pr.focus) + '</ul>')
    h.append('<div class="lbl">解き方</div>')
    for i, s in enumerate(pr.steps, 1):
        h.append(f'<div class="step"><div class="sh"><span class="sn">{i}</span><span class="st">{M(s["h"])}</span></div><div class="sb">{s["b"]}</div></div>')
    if pr.after:
        h.append(pr.after)
    h.append(f'<div><span class="kotae">答え　{M(pr.ans)}</span></div>')
    sp = '<br>'
    kf = f'<div style="float:right;margin-left:8px">{pr.kfig}</div>' if pr.kfig else ''
    h.append(f'<div class="jibun">{kf}<span class="jt">自分で解いてみよう（確認問題 {idx}）</span>　解説をかくして解こう。答えは最後のページ。<div>{M(pr.kq)}</div><div class="js">{sp}</div><div style="clear:both"></div></div>')
    h.append('</section>')
    return ''.join(h)

def build(year, groups, outpdf, intro_extra=''):
    body = [f'<div class="pk"><div class="cover"><h1>東京成徳大深谷高校 {year}年度 数学　くわしい解説</h1>'
            '</div>',
            '<div class="howto"><b>使い方</b>　①「最初に注目すること」だけ読んで解いてみる　② 止まったら「解き方」を 1 行ずつノートに写す　③ <span class="hl">色の部分</span>は前の行から変わったところ　④ 解説をかくして「自分で解いてみよう」を解く（答えは最後のページ）'
            '<div style="font-size:9.5pt;color:#444">配点は学校が公表していないため、のせていません。</div></div>' + intro_extra + '</div>']
    idx = 0
    answers = []
    pend = None
    for g in groups:
        if isinstance(g, str):
            pend = g
            continue
        g.daimon = pend; pend = None
        idx += 1
        body.append(render_prob(g, idx))
        answers.append((idx, g))
    # 確認問題の答え
    body.append('<section class="anssec" style="break-before:page"><h2>「自分で解いてみよう」の答え</h2>'
                '<p style="margin:0 0 6px">まちがえたら、その問題の解説の「解き方」にもどって、同じ番号のステップを読み直そう。</p>')
    for i, g in answers:
        body.append(f'<div class="ak"><span class="an">確認問題 {i}</span><span style="font-size:10.5pt;color:#1f3a5f">（{g.no} と同じ考え方）</span><div>{g.ka}</div></div>')
    body.append('<p style="font-size:9.5pt;color:#444;margin-top:10px">※入試問題の著作権は出題者および各原著作者に帰属します。解説・確認問題・図の著作権は学習空間 深谷上柴教室に帰属します。</p></section>')
    doc = ('<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8">'
           f'<link rel="stylesheet" href="{KATEX}/katex.min.css"><style>{CSS}</style></head><body>'
           + ''.join(body) + (JS % {'k': KATEX}) + '</body></html>')
    hp = outpdf.replace('.pdf', '.html')
    open(hp, 'w').write(doc)
    r = subprocess.run(['node', os.path.join(HERE, 'print.js'), hp, outpdf], capture_output=True, text=True,
                       env=dict(os.environ, NODE_PATH='/opt/node22/lib/node_modules'))
    print(r.stdout, r.stderr)
    return outpdf

def A(ans, *parts):
    return f'<div class="aa">答え　{M(ans)}</div>' + ''.join(parts)
