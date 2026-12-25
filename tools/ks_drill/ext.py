# -*- coding: utf-8 -*-
"""理科・社会 タブレット演習（drill/rika.html・shakai.html）用：くわしい解説の原稿から、1問ごとのデータを取り出す。
  load('r', 2021..2026) / load('s', 2021..2026) → [dict(d, no, pts, title, mon, kik, zu, ans, ans_sub, steps, how, goku, miss, monfig, …)]
原稿：2021〜2023＝tools/kakomon_2021_2023、理科 2024〜2026＝tools/nyushi_rika_kaisetsu、社会 2024〜2026＝tools/nyushi_shakai_kaisetsu"""
import os, sys, re, types, importlib, html as H
HERE = os.path.dirname(os.path.abspath(__file__))
T = os.path.dirname(HERE)
PATCH = None

def _run(path, mods):
    """path の原稿を、mods（名前→モジュール）を差しかえて読みこむ"""
    old = {k: sys.modules.get(k) for k in mods}
    sys.modules.update(mods)
    sys.path.insert(0, os.path.dirname(path))
    try:
        ns = {'__name__': 'ksx', '__file__': path}
        srcx = open(path, encoding='utf-8').read()
        if PATCH: srcx = re.sub(PATCH[0], lambda m: PATCH[1], srcx)
        exec(compile(srcx, path, 'exec'), ns)
    finally:
        sys.path.pop(0)
        for k, v in old.items():
            if v is None: sys.modules.pop(k, None)
            else: sys.modules[k] = v
    return ns

def load_k(subj, year):
    """2021〜2023（qlib の Q / QS）"""
    sys.path.insert(0, os.path.join(T, 'kakomon_2021_2023', 'common'))
    import qlib as real
    sys.path.pop(0)
    m = types.ModuleType('qlib')
    for k in dir(real):
        if not k.startswith('__'): setattr(m, k, getattr(real, k))
    def Q(dai, toi, pt, title, mon, kik, zu, ans, steps, how='', goku='', miss='', monfig='', ans_sub=''):
        return dict(d=dai, no=toi, pts=pt, title=title, mon=mon, kik=kik, zu=zu, ans=ans, steps=list(steps), how=how, goku=goku, miss=miss, monfig=monfig, ans_sub=ans_sub)
    def QS(dai, toi, pt, title, mon, kik, ans, steps, how='', goku='', miss='', ans_sub=''):
        return Q(dai, toi, pt, title, mon, kik, '', ans, steps, how, goku, miss, '', ans_sub)
    def setfig(d): real.FIGDIR = d
    m.Q = Q; m.QS = QS; m.setfig = setfig
    m.build = lambda *a, **k: None
    f = os.path.join(T, 'kakomon_2021_2023', 'rika' if subj == 'r' else 'shakai', ('r' if subj == 'r' else 's') + str(year) + '.py')
    global PATCH; PATCH = (r"SRC = '/mnt/project-files/[^']*'", 'SRC = ' + repr(os.environ.get('KAKO_SRC', '/home/claude/kako/src') + '/s2023.pdf'))
    ns = _run(f, {'qlib': m})
    return ns.get('qs') or ns.get('Qs')

def load_r(year):
    """理科 2024〜2026（core の Q(dai, mon, pts, title, body)）"""
    sys.path.insert(0, os.path.join(T, 'nyushi_rika_kaisetsu'))
    for k in ('core', 'svgs'): sys.modules.pop(k, None)
    import core as real
    def img(path, w='80%', cap=''):
        c = f'<div class="cap">{cap}</div>' if cap else ''
        return f'<div class="fig"><img style="width:{w}" src="file://{os.path.join(T, "nyushi_rika_kaisetsu", path)}">{c}</div>'
    def Q(dai, mon, pts, title, body, np=False, run=''):
        return dict(d=dai, no=mon, pts=f'{pts}点', title=title, body=body, run=run)
    real.img = img; real.Q = Q
    f = os.path.join(T, 'nyushi_rika_kaisetsu', f'y{year}.py')
    cwd = os.getcwd(); os.chdir(os.path.dirname(f))
    try:
        ns = _run(f, {'core': real})
        out = [x for x in ns['parts']() if isinstance(x, dict)]
    finally:
        os.chdir(cwd); sys.path.pop(0)
        for k in ('core', 'svgs'): sys.modules.pop(k, None)
    return out

def load_s(year):
    """社会 2024〜2026（dict のならび QS と、問題PDF）"""
    f = os.path.join(T, 'nyushi_shakai_kaisetsu', f'a{str(year)[2:]}.py')
    ns = _run(f, {})
    return ns['QS'], ns['PDF']

def load(subj, year):
    if year <= 2023: return load_k(subj, year)
    return load_r(year) if subj == 'r' else load_s(year)[0]

def txt(s):
    s = re.sub(r'<svg.*?</svg>', '〔図〕', s or '', flags=re.S)
    s = re.sub(r'<img[^>]*>', '〔図〕', s)
    s = re.sub(r'<br\s*/?>|</p>|</tr>|</div>|</li>', ' ', s)
    s = re.sub(r'<[^>]+>', '', s)
    return re.sub(r'\s+', ' ', H.unescape(s)).strip()

if __name__ == '__main__':
    subj, year = sys.argv[1], int(sys.argv[2])
    qs = load(subj, year)
    for i, q in enumerate(qs):
        if 'body' in q and isinstance(q['body'], str):   # 理科 2024〜2026
            b = q['body']
            a = re.search(r'<div class="ans"><span class="lab">.*?</span>(.*?)</div>', b, re.S)
            mon = b.split('<h3>解き方')[0]
            print(f"{i}|{q['d']}|{q['no']}|{q['pts']}|{q['title']}|Q:{txt(mon)[:260]}|A:{txt(a.group(1)) if a else '??'}")
        elif 'point' in q:                               # 社会 2024〜2026
            print(f"{i}|{q['no']}|{q['kind']}|{q['title']}|Q:{q['point'][:200]}|C:{' / '.join(q.get('choices', []))[:200]}|A:{q['ans'][:160]}|chk:{q['check'][0][:60]}→{q['check'][1][:40]}")
        else:
            print(f"{i}|{q['d']}|{q['no']}|{q['pts']}|{q['title']}|Q:{txt(q['mon'])[:230]}|K:{txt(q['kik'])[:90]}|A:{txt(q['ans'])[:150]} {txt(q['ans_sub'])[:60]}|G:{txt(q['goku'])[:170]}")
