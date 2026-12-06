# -*- coding: utf-8 -*-
"""v3（tokyoseitoku_sugaku_v3）の部品と同じ名前で、新しい形（公立2026 r6 と同じ）の HTML を作る。
v3_y20XX.py を import するときに engine の代わりに使う。"""
import re
from lib import *

def M(s):
    return re.sub(r'\$(.+?)\$', lambda m: r'\(' + m.group(1) + r'\)', s, flags=re.S)


def _note(n):
    n = n.strip()
    if n.startswith('←'):
        n = n[1:].strip()
    return M(n)


def eq(rows, size='big'):
    h = ['<table class="calc">']
    for r in rows:
        if isinstance(r, str):
            h.append('<tr><td class="f" colspan="2" style="white-space:normal">%s</td></tr>' % M(r))
            continue
        f = (r[0] or '') + (r[1] or '')
        n = r[2] if len(r) > 2 else ''
        h.append('<tr><td class="f">%s</td><td class="n">%s</td></tr>' % (m(f) if f else '', ('← ' + _note(n)) if n else ''))
    h.append('</table>')
    return ''.join(h)


def dm(tex, note=''):
    return eq([(tex, '', note)])


def p(s):
    return '<p>%s</p>' % M(s)


class _Warn(str):
    pass


def warn(where, why, how):
    w = _Warn('')
    w.items = ['<b>どこで：</b>' + M(where), '<b>なぜ：</b>' + M(why), '<b>防ぐには：</b>' + M(how)]
    return w


def note(s):
    return '<p class="g">%s</p>' % M(s)


def row(left, right, lw=None):
    if '<svg' in right:
        return '<div class="sflex"><div class="stx">%s</div><div class="sfig" style="width:62mm">%s</div></div>' % (left, right)
    return '<div class="sflex"><div class="stx">%s</div><div>%s</div></div>' % (left, right)


def table(rows, cls='tb'):
    h = ['<table class="grid">']
    for i, r in enumerate(rows):
        h.append('<tr>' + ''.join(('<th>%s</th>' % M(c)) if (i == 0 or j == 0) and cls != 'tbplain' else '<td>%s</td>' % M(c) for j, c in enumerate(r)) + '</tr>')
    h.append('</table>')
    return ''.join(h)


def S(head, *body):
    return {'h': head, 'b': ''.join(body)}


class Prob:
    def __init__(self, no, title, kind, q, focus, steps, ans, kq='', ka='', fig='', qfig_w=None, brk=False, kfig='', kspace=1, ka_short=None, after='', **kw):
        self.no, self.title, self.kind, self.q, self.focus, self.steps, self.ans = no, title, kind, q, focus, steps, ans
        self.fig, self.after = fig, after


def A(ans, *parts):
    return ''


def build(*a, **k):
    pass


# ---- 新しい形にする ----
def zen(no):
    return no.replace('（', '(').replace('）', ')')


STYLE2 = False


def convert(pr, daimon=None, nocol=False, extra=None, fig=None):
    unit, _, title = pr.title.partition('｜')
    if not title:
        unit, title = pr.kind, pr.title
    h = (section(M(daimon)) if daimon else '') + head(M(unit), '大問' + zen(pr.no), M(title))
    f = pr.fig if fig is None else fig
    h += mondai(M(pr.q), f, 58 if f else None) + answer(M(pr.ans))
    if pr.focus:
        if pr.no.startswith('1（') and pr.kind in ('計算', '文字式', '方程式', '因数分解', '式の値'):
            if not STYLE2:
                h += junban([M(f) for f in pr.focus])
        else:
            h += kata([M(f) for f in pr.focus])
    parts = [h]
    for i, s in enumerate(pr.steps, 1):
        parts.append(step(i, M(s['h']), s['b'] + ((extra or {}).get(i, ''))))
    a = pr.after
    calc1 = pr.no.startswith('1（') and pr.kind in ('計算', '文字式', '方程式', '因数分解', '式の値', '数と式')
    if STYLE2 and calc1:
        a = None
    if isinstance(a, _Warn):
        parts[-1] += miss(a.items)
    elif a:
        parts[-1] += a
    calc1 = pr.no.startswith('1（') and pr.kind in ('計算', '文字式', '方程式', '因数分解', '式の値', '数と式')
    return problem(parts, nocol=nocol, pack=STYLE2 and calc1)


def groups(G):
    """G（大問見出しの文字列と Prob の並び）→ [(no, daimon, Prob)]"""
    out, pend = [], None
    for g in G:
        if isinstance(g, str):
            pend = g
            continue
        out.append((g.no, pend, g))
        pend = None
    return out
