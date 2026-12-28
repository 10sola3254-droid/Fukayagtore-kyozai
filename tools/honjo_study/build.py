# -*- coding: utf-8 -*-
"""本庄東 英語「1問ずつ学習」（タブレット用）ページを作る
  python3 build.py 2026_1      → public/study/honjo-2026-1-eigo.html（と共通の lv-honjo.css）
  python3 build.py all         → 8回分
くわしい解説（tools/honjo_eigo）＝解説、とてもていねいな解説（tools/honjo_eigo_teinei）＝もっとくわしい解説 のデータを読む。
手で書くのは data/y{key}.py だけ（書く問題のまちがいの選択肢 DS・並べかえの英文 OS・覚える単語 W・チェッカー CHK）。
答えは tools/honjo_eigo/y{key}/ans.py（出版社の解答と照合ずみ）と照らし、ちがえば止まる。"""
import sys, os, re, json, subprocess, html as _h, importlib, importlib.util
BASE = os.path.dirname(os.path.abspath(__file__))
T = os.path.join(BASE, '..'); PUB = os.path.join(T, '..', 'public', 'study')
KEYS = ['2023_1', '2023_2', '2024_1', '2024_2', '2025_1', '2025_2', '2026_1', '2026_2']
if len(sys.argv) > 2 or sys.argv[1] == 'all':
    for k in (KEYS if sys.argv[1] == 'all' else sys.argv[1:]):
        if os.path.exists(os.path.join(BASE, 'data', f'y{k}.py')): subprocess.run([sys.executable, os.path.abspath(__file__), k], check=True)
    sys.exit()
key = sys.argv[1]; year, kai = key.split('_')
KAI = ('推薦第%s回' if year in ('2023', '2024') else '第%s回') % kai
SY = 'アイウエオカキク'
MARK = '\x00'


def load(p, n):
    sp = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m


sys.path.insert(0, os.path.join(T, 'nousan_eigo'))
import core, common  # noqa
core.QC[9] = ('#F3E3C8', '#9A6B1F')
orig = {k: getattr(common, k) for k in dir(common) if not k.startswith('_')}
KEDIR = os.path.join(T, 'honjo_eigo', 'y' + key)
tag = lambda s: re.sub(r'<[^>]+>', '', s)
X = {}
for n in range(1, 7):
    for k, v in orig.items(): setattr(common, k, v)
    rec = dict(words=[], qs=[], sents=[], paras=[], tbls=[], note=''); cur = {}

    def ch(*xs):
        cur['ch'] = list(xs); return MARK
    def prob(t):
        cur['prob'] = t; return ''
    def ans(a, note=''):
        cur['ans'] = a; return orig['ans'](a, note)
    def ox(rows, head=None):
        cur['ox'] = [list(r) for r in rows]; return orig['ox'](rows) if head is None else orig['ox'](rows, head)
    def qcard(nn, no, pt, ttl, body, color=None):
        rec['qs'].append(dict(no=no, ttl=ttl, lv1=body, **cur)); cur.clear(); return ''
    def words(ws, title=''):
        rec['words'] = [list(w) for w in ws]; return ''
    def sl(en, ja, kana=None, spk=None, label='問'):
        rec['sents'].append(dict(en=en, ja=ja, para=max(0, len(rec['paras']) - 1), spk=spk)); return ''
    def para(t):
        rec['paras'].append(t); return ''
    def tbl(head, rows, *a, **k):
        rec['tbls'].append((head, rows)); return orig['tbl'](head, rows, *a, **k)
    def passage(title, body, how=''):
        rec['ptitle'] = title; return ''
    for f in (ox, prob, ans, qcard, words, sl, para, tbl, passage): setattr(common, f.__name__, f)
    common.ch = common.chl = ch
    D = getattr(load(os.path.join(KEDIR, f'd{n}.py'), f'_kw{n}'), f'D{n}')
    rec['title'] = D['title']; X[n] = rec
for k, v in orig.items(): setattr(common, k, v)
css1 = core.CSS + common.CSS_ADD
importlib.reload(common)

# ---------- とてもていねいな解説：1問ごとの中身を取り出す ----------
sys.path.insert(0, os.path.join(T, 'honjo_eigo_teinei'))
import nt2, nt, tk, ekana  # noqa
nt2.KEY = key
noop = lambda *a, **k: ''
nt2.mondai = nt2.qhead = noop
LV2, BOX, WG = {}, {}, {}
_buf = dict(box=[], wg=[])
_card, _boxes, _wg, _essay = nt2.card, nt2.boxes, nt2.wg, nt2.essay


def boxes(rows, *a, **k):
    _buf['box'].append(rows); return _boxes(rows, *a, **k)
def wg(en, ja, yaku='', *a, **k):
    _buf['wg'].append((en, ja)); return _wg(en, ja, yaku, *a, **k)
def card(s, i, *a, **k):
    h = _card(s, i, *a, **k); n = s.D['n']
    LV2[n, i] = re.sub(r'^<div class="half">(.*)</div>$', r'\1', h, flags=re.S)
    BOX[n, i] = _buf['box'][-1] if _buf['box'] else None; WG[n, i] = _buf['wg'][-1] if _buf['wg'] else None
    _buf['box'].clear(); _buf['wg'].clear(); return h
def essay(s, *a, **k):
    r = _essay(s, *a, **k); LV2[6, 1] = r[1]; return r


nt2.card, nt2.boxes, nt2.wg, nt2.essay = card, boxes, wg, essay
for n in range(1, 7): load(os.path.join(T, 'honjo_eigo_teinei', 'y' + key, f'd{n}.py'), f'_t{n}')
css2 = tk.CSS


def scope_css(css, sc):
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S); out = []
    for blk in css.split('}'):
        if '{' not in blk: continue
        sel, body = blk.split('{', 1); sel = sel.strip()
        if not sel or sel.startswith('@'): continue
        ss = []
        for s in sel.split(','):
            s = s.strip()
            ss.append(sc if s in ('html', 'body') else f'{sc} *' if s == '*' else sc + s[4:] if s.startswith('body ') else f'{sc} {s}')
        out.append(', '.join(ss) + ' {' + body.strip() + '}')
    return '\n'.join(out)


# ---------- 本文 ----------
def mkchunk(e):
    e = re.sub(r'\[\[(\d):(.+?)\]\]', r'<span class="m m\1">\2</span>', e)
    e = re.sub(r'\[\[(.+?)\]\]', r'\1', e)
    e = re.sub(r'\{\{(.+?)\}\}', r'<b class="ans">\1</b>', e)
    return re.sub(r'##(.+?)##', r'<b>\1</b>', e)
def split_sl(en, ja):
    parts, op, u = [], None, []
    for p in [x.strip() for x in en.split(' / ')]:
        p = ''.join(f'<{t}>' for t in u) + p
        if op: p = (f'[[{op}:' if op != 'y' else '[[') + p
        m = re.findall(r'\[\[(\d):', p)
        for c, t in re.findall(r'<(/?)(u|b|i)>', p[p.index('>') + 1:] if 0 else p):
            pass
        u = []
        for c, t in re.findall(r'<(/?)(u|b|i)>', p):
            if c: u.pop()
            else: u.append(t)
        end = ''.join(f'</{t}>' for t in reversed(u))
        if p.count('[[') > p.count(']]'):
            p += end + ']]'; op = m[-1] if m else 'y'
        else: p += end; op = None
        parts.append(p)
    js = [x.strip() for x in ja.split(' / ')]
    assert len(parts) == len(js), (en, ja)
    return [mkchunk(p) for p in parts], [mkchunk(j) for j in js]
def plain(s):
    s = re.sub(r'\[\[(\d:)?(.+?)\]\]', r'\2', s); s = re.sub(r'\{\{(.+?)\}\}', r'\1', s)
    return tag(s).replace(' / ', ' ')


M = load(os.path.join(BASE, 'data', f'y{key}.py'), '_data')
want = load(os.path.join(KEDIR, 'ans.py'), '_ans').ANS
mine, secs = '', []
LAB = {1: '長文', 2: '長文', 3: '書きかえ', 4: '並べかえ', 5: '対話文', 6: '英作文'}
for n in range(1, 7):
    d = X[n]; qs = []
    osents = {}
    for i, q in enumerate(d['qs'], 1):
        a = tag(q.get('ans', '')).strip(); mine += a[0] if n < 6 else ''
        no = f'大問{n} ' + (q['no'].replace(' ', '') if n < 6 else '英作文')
        p = q.get('prob', '')
        lead = ''
        if n in (3, 4) and i > 1: lead = d['qs'][0]['prob'].split('<br>')[0] + '<br>'
        pr = mkchunk(re.sub(r'(<br>\s*)+$', '', (lead + p).split(MARK)[0]))
        e = dict(id=f'{n}-{i}', no=no, ttl=tag(q['ttl']), lv1=q['lv1'], lv2=LV2[n, i], zu='')
        e['hint'] = i if any(f'[[{i}:' in s['en'] for s in d['sents']) else 0
        tr = dict(s=[j for j, s in enumerate(d['sents']) if f'[[{i}:' in s['en']], ch=[])
        x = None
        if (n, i) in M.OS: x = split_sl(*M.OS[n, i])
        elif n == 3:
            en, ja = WG[n, i]
            x = split_sl(' / '.join(re.sub(r'^!(.*)$', r'{{\1}}', re.sub(r'^[*^~]', '', c.strip())) for c in en.split('|')), ja.replace('|', ' / '))
        if x and n in (3, 4): osents[i] = x; tr['s'] = [i - 1]
        elif x: tr['x'] = dict(en=x[0], ja=x[1])
        if n == 6: e['t'] = 's'; e['prob'] = pr
        elif BOX[n, i]:      # 並べかえ
            b = BOX[n, i]; k0 = [j for j, r in enumerate(b) if r[2] == 'a']
            assert k0 == list(range(k0[0], k0[-1] + 1)), b
            seq = [(r[1], r[0].strip()) for r in b if r[2] == 'a']
            used = []; lab = []
            for s_, w in seq:
                for c in s_.split('か'):
                    if c not in used: used.append(c); lab.append(c); break
            assert sorted(lab) == list(SY[:len(lab)]), (n, i, lab)
            order = sorted(range(len(seq)), key=lambda j: lab[j])
            inner = re.search(r'[(（]\s*(ア.*?)\s*[)）]', tag(p).replace('\n', ' ')).group(1)
            real = [re.sub(r'^.[.．]\s*', '', z).strip() for z in re.split(r'[／　]+\s*(?=[ア-ク][.．])|\s+(?=[イ-ク][.．])', inner)]
            assert len(real) == len(seq), (n, i, real, seq)
            low = lambda z: z.lower().strip(' .?!')
            assert [low(z) for z in real] == [low(seq[j][1]) for j in order], (n, i, real, [seq[j] for j in order])
            km = re.search(r'(\d)番目', a); kk = int(km.group(1))
            assert a[0] in seq[kk - 1][0], (n, i, a, seq)
            e.update(t='o', w=[[SY[j], real[j]] for j in range(len(real))], a=[order.index(j) for j in range(len(seq))], k=kk, ka=f'{a[0]}（{seq[kk - 1][1]}）',
                     pre=' '.join(r[0] for r in b[:k0[0]]), post=' '.join(r[0] for r in b[k0[-1] + 1:]), prob=pr)
            if x: # 並べた形と、書いた英文が同じか
                j1 = re.sub(r"[^a-z0-9']", '', ' '.join(r[0] for r in b).lower()); j2 = re.sub(r"[^a-z0-9']", '', plain(M.OS[n, i][0]).lower())
                assert j1 in j2, (n, i, j1, j2)
            else: print('⚠ 並べかえの英文（OS）がない', n, i)
        else:
            if n == 5:
                sel = next(r for h, r in d['tbls'] if h[0] == '記号')
                chs = [r[1] for r in sel]; mean = [tag(r[2]) for r in sel]
                e['prob'] = f'空らん <b>( {i} )</b> に入るものを、ア〜クから選ぼう。'
            elif 'ch' in q:
                chs = [re.sub(r'^[ア-ク][　 .．]*', '', c).strip() for c in q['ch']]
                oxm = {r[0].lstrip('>'): tag(mkchunk(r[1])) for r in q.get('ox', [])}
                mean = [oxm.get(SY[j], '') for j in range(len(chs))]; e['prob'] = pr
            else:            # 書く問題 → 4つから選ぶ
                ds = M.DS[n, i]; assert len(ds) == 3 and a not in ds, (n, i)
                chs = sorted([a] + ds, key=lambda z: sum(map(ord, z + key)) % 97); mean = [''] * 4
                e['prob'] = pr + '<br><b>→ 入る語を選ぼう。</b>（本番は自分で書く。つづりも覚えよう）'
                e['a'] = chs.index(a)
            e['ch'] = chs; e['sy'] = list(SY[:len(chs)])
            if 'a' not in e:
                al = [SY.index(z) for z in re.findall(r'[ア-ク]', a if re.fullmatch(r'[ア-ク](・[ア-ク])+', a) else a[0])]
                if len(al) > 1: e['t'] = 'm'; e['a'] = al
                else: e['a'] = al[0]
            tr['ch'] = [[SY[j], c, mean[j] if re.search('[ぁ-んァ-ン一-龥]', mean[j]) else ''] for j, c in enumerate(chs) if re.search('[A-Za-z]{2}', tag(c)) and mean[j]]
        if n != 6: e['tr'] = tr
        qs.append(e)
    sec = dict(n=n, lab=LAB[n], title=d['title'], qs=qs, psg=n in (1, 2, 5), paras=d['paras'] or [''], ptitle=d.get('ptitle', ''), note='')
    if n in (3, 4):
        sec['paras'] = [f'大問{n}の英文（答えを入れた形）']; sec['sents'] = [dict(p=0, en=osents[i][0], ja=osents[i][1]) for i in sorted(osents)]
        assert len(sec['sents']) == 4, (n, sorted(osents))
    else:
        sec['sents'] = []
        for s in d['sents']:
            en, ja = split_sl(s['en'], s['ja']); z = dict(p=s['para'], en=en, ja=ja)
            if s['spk']: z['k'] = s['spk']
            sec['sents'].append(z)
    kn = lambda e: nt2.kana(tag(e))
    sec['words'] = [[w[0], kn(w[0]), tag(w[2])] for w in d['words']] + [[e, kn(e), j] for e, j in M.W.get(n, [])]
    secs.append(sec)
if mine != want: sys.exit(f'{key} 正答とちがう {mine} {want}')

# ---------- 覚えるチェッカー ----------
alls = [(plain(s['en']), plain(s['ja'])) for n in (1, 2, 5) for s in X[n]['sents']] + [(tag(' '.join(s['en'])), tag(''.join(s['ja']))) for z in secs if z['n'] in (3, 4) for s in z['sents']]
alls = [a for a in alls if not re.search(r'[(（〔【]\s*[（(]?\s*[A-D0-9]?\s*[)）]?\s*[)）〕】]|／', a[0])]
alls = [(re.sub(r'\(\d\)\s*', '', a), re.sub(r'\(\d\)\s*', '', b)) for a, b in alls]
chk, seen = [], set()
SUF = r"(?:'s|s|es|ed|d|ing|ly)?\b"
EX = getattr(M, 'EX', {})      # 例文を手で決める語：{'last': ('英文', '和訳')}（空なら例文なし）
for z in secs:
    for w, k, j in z['words']:
        if w.lower() in seen: continue
        seen.add(w.lower())
        base = re.split(r'～', re.sub(r"one's|\(.*?\)|（.*?）", '', w))[0].strip() or w.replace('～', ' ').strip()
        exs = [s for s in alls if re.search(r'\b' + re.escape(base) + SUF, s[0], re.I)] or [s for s in alls if len(base) > 4 and ' ' not in base and re.search(r'\b' + re.escape(base[:-1]) + r"(?:ing|ies|ied|e?d|e?s|ying)\b", s[0], re.I)]
        exs.sort(key=lambda s: len(s[0]))
        if w in EX: exs = [EX[w]] if EX[w] else []
        chk.append(dict(cat='単語', q=w, kana=k, a=j, pool=z['n'], ex=exs[0][0] if exs else '', exja=exs[0][1] if exs else '', tip=''))
for c in M.CHK:
    cat, q, a, ds, ex_, exja, tip = c
    assert a not in ds and len(set(ds)) == 3, c
    chk.append(dict(cat=cat, q=q, a=a, ds=ds, ex=ex_, exja=exja, tip=tip))
kana = {}
for c in chk:
    for f in ('q', 'a', 'ex'):
        for w in re.findall(r"[A-Za-z][A-Za-z'’\-]*", tag(c.get(f, ''))):
            m = w.replace('’', "'").lower().strip("'-")
            if re.fullmatch(r'a|b|ing|s|st|th|er|est', m) and w != 'a': continue
            if m not in kana: kana[m] = ' '.join(filter(None, (nt2.kana(z) for z in m.split('-'))))
miss = sorted(m for m, k in kana.items() if not k)
if miss or nt2.MISS: print('⚠ カタカナがない語（honjo_eigo_teinei/kana.txt に足す）:', miss, sorted(nt2.MISS))
name = f'本庄東高校 {year}年度 {KAI} 英語'
data = dict(key='h' + key, head=f'{year}年度 {KAI} 英語', app='本庄東 英語 1問ずつ学習', sub='本庄東高校　大問1（長文）〜大問6（英作文）', zuk=1, secs=secs, chk=chk, kana=kana)
js = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
v = 6
open(os.path.join(PUB, f'honjo-{year}-{kai}-eigo.html'), 'w').write(f'''<!doctype html>
<html lang="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{name} 1問ずつ学習</title>
<link rel="stylesheet" href="lv-honjo.css?v={v}">
<link rel="stylesheet" href="study.css?v={v}">
</head><body>
<div id="app"></div>
<script>var DATA = {js};</script>
<script src="study.js?v={v}"></script>
</body></html>
''')
NARROW = '''@media (max-width: 600px) {
  .lv2 .pmap.g2 { display:block; }
  .lv2 .pmap.g2 .pr { margin-bottom:4px; }
  .lv2 table.dt { table-layout:auto; }
  .lv2 table.dt tr > :nth-child(4):last-child { min-width:7.5em; }
  .lv2 table.dt tr > :first-child:has(~ :nth-child(4)) { width:1.6em; padding-left:3px; padding-right:3px; }
  .lv2 table.dt tr > :nth-child(2) > span { white-space:normal !important; }
}
'''
open(os.path.join(PUB, 'lv-honjo.css'), 'w').write('/* 自動生成（tools/honjo_study/build.py） */\n' + scope_css(css1, '.lv1') + '\n' + scope_css(css2, '.lv2') + '\n' + NARROW)
print(f"{key}: 照合OK {sum(len(z['qs']) for z in secs)}問・チェッカー {len(chk)}（単語 {sum(1 for c in chk if c['cat'] == '単語')}、例文なし {sum(1 for c in chk if not c['ex'])}）")
