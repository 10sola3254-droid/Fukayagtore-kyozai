# -*- coding: utf-8 -*-
"""2021〜2023（講師デスク用）のもっとやさしい解説：くわしい解説（tools/kakomon_2021_2023/rika/r202X.py）の
問題文・図・答え・ステップを読みこみ、もっとやさしい解説の形（rk.py）に組みなおす。
むずかしい問題は y2X_extra.py の EXTRA で、会話・図つきステップ・計算レシピ・チェックを足す。"""
import os, sys, re, importlib.util
from rk import *
import rk

HERE = os.path.dirname(os.path.abspath(__file__))
KK = os.path.join(HERE, '..', 'kakomon_2021_2023')

QCSS = '''
table.t { border-collapse: collapse; margin: 1mm auto; font-size: 11.5pt; }
table.t th, table.t td { border: 1px solid #9AA7B4; padding: 0.8mm 2.2mm; text-align: center; }
table.t th { background: #E8EEF5; }
table.t td.hl, table.t th.hl { background: #FDE2E2; }
.f { font-size: 12.5pt; margin: 1mm 0 1mm 4mm; }
.cap { font-size: 8.5pt; color: #555; text-align: center; }
.fr { display: inline-flex; flex-direction: column; vertical-align: middle; text-align: center; margin: 0 0.6mm; line-height: 1.15; }
.fr > span:first-child { border-bottom: 1px solid currentColor; padding: 0 0.6mm; }
.mk { background: #fff59d; }
.pm { margin: 1mm 0; }
.row2 { display: flex; gap: 3mm; align-items: flex-start; justify-content: center; }
.fg { text-align: center; }
'''

rk.CSS += QCSS


def load(year):
    """r{year}.py の Q(...) の引数を辞書のリストで返す"""
    sys.path.insert(0, os.path.join(KK, 'common'))
    import qlib
    got = []

    def cap(dai, toi, pt, title, mon, kik, zu, ans, steps, how='', goku='', miss='', monfig='', ans_sub=''):
        got.append(dict(dai=dai, toi=toi, pt=pt, title=title, mon=mon, kik=kik, zu=zu, ans=ans, steps=steps,
                        how=how, goku=goku, miss=miss, monfig=monfig, ans_sub=ans_sub))
        return ''
    qlib.Q = cap
    path = os.path.join(KK, 'rika', 'r%s.py' % year)
    spec = importlib.util.spec_from_file_location('r%s_src' % year, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return got


def _no(toi):
    m = re.match(r'問(\d+)', toi)
    return int(m.group(1)) if m else 0


def sections(year, flows, extra):
    """flows: {大問: (タイトル, [(アイコンSVG, 文字)])}、extra: {(大問, '問N'): {...}}"""
    qs = load(year)
    out = []
    for dai in sorted({q['dai'] for q in qs}):
        group = [q for q in qs if q['dai'] == dai]
        title, flow = flows[dai]
        lst = []
        for q in group:
            e = extra.get((dai, q['toi']), {})
            st = e.get('stars', 3 if ('5点' in q['pt'] or '記述' in q['title']) else 2)
            kind = e.get('kind', '書く' if re.search(r'書きなさい|説明しなさい|求めなさい', q['mon']) and not re.search(r'記号|選び', q['mon']) else '選ぶ')
            lst.append((q['toi'].replace('問', ''), q['title'], st, kind))
        out.append(dmap(dai, title, flow, lst))
        for q in group:
            out.append(one(q, extra.get((dai, q['toi']), {})))
    return out


def one(q, e):
    nums = [int(x) for x in re.findall(r'\d+', re.sub(r'\(\d\)', '', q['pt']))]
    pt = ('各%d' % nums[0]) if '各' in q['pt'] else str(sum(nums) or '?')
    st = e.get('stars', 2)
    no = q['toi'].replace('問', '')
    h = qhead(q['dai'], no, q['title'], st, pt)
    h += mondai(q['mon'], q['monfig'], 60)
    parts = [h, hitokoto(e.get('hito') or q['kik'] + ('<br><span class="hl">' + q['how'] + '</span>' if q['how'] else ''))]
    if e.get('talk'):
        parts.append(talk(e['talk']))
    if q['goku'] and not e.get('no_goku'):
        parts.append(dougu('ことばと知識', q['goku']))
    steps = e.get('steps')
    if steps is None:
        steps = []
        if q['zu']:
            steps.append(('図で見る', q['zu']))
        for s in q['steps']:
            steps.append((None, s))
        steps += e.get('more', [])
    n = 0
    for i, (t, body) in enumerate(steps):
        n += 1
        if t is None:
            k = sum(1 for tt, _ in steps[:i] if tt is None)
            last = k == sum(1 for tt, _ in steps if tt is None) - 1
            t = 'だから、こうなる' if (last and k > 0) else ['まず、ここを見る', 'つぎに、こう考える', 'さらに、こう考える', 'もう一歩'][min(k, 3)]
        parts.append(step('ステップ%d' % n, t, body if body.lstrip().startswith('<') else p(body), wide=True))
        if i < len(steps) - 1:
            parts.append(down())
    if e.get('recipe'):
        parts.append(step('計算の順番', '番号の順に計算しよう', recipe(e['recipe']), wide=True))
    parts.append(kotae(q['ans'] + ('<br><span class="small">' + q['ans_sub'] + '</span>' if q['ans_sub'] else ''), e.get('toan')))
    if q['miss']:
        parts.append(machigai(e['machigai']) if e.get('machigai') else
                     '<div class="mc"><div class="mch">ここで間違える！</div><div class="mi"><span class="ok">！</span>%s</div></div>' % q['miss'])
    if e.get('check'):
        parts.append(check(*e['check']))
    return problem(parts)


def icon(t, color=NAVY, size=15):
    return svg(80, 60, T(40, 38, t, size, color))
