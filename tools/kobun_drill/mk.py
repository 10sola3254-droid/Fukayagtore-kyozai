# -*- coding: utf-8 -*-
"""src/*.json → public/drill/data/kobun-<id>.js（古文チェッカーのデータ）
   python3 mk.py            全部作る
   python3 mk.py --review   かなづかい・主語・文法の問題を一覧（目で確かめる用）"""
import os, re, json, glob, sys, random, hashlib
from common import HERE, ROOT, SRC
import kana as K
import ov

OUT = os.path.join(ROOT, 'public', 'drill', 'data')
HIRA = r'ぁ-ゖー'
def is_hira(s): return bool(re.fullmatch('[' + HIRA + ']+', s))
def norm(s): return re.sub(r'[、。「」『』（）()\s　・…]', '', s)
def rnd(key): return random.Random(int(hashlib.md5(key.encode()).hexdigest()[:8], 16))

# ---------------------------------------------------------------- かなづかい
SKIP_HEAD = ('ひと', 'ひそ', 'ひま', 'ひた', 'ひさ', 'ひが', 'ひる', 'ひか', 'ひろ', 'ひき', 'ひら', 'ふと', 'ふる', 'ふた', 'ふみ', 'ふね', 'ふし', 'ふか', 'ふく', 'ふす', 'ふり', 'ふも', 'ふせ')
CONVC = 'はひふへほゐゑをぢづ'
WORDS = [  # 本文にひらがなで出る語（歴史的かなづかい → 現代かなづかい）。長い順にさがす
 ('やうやう', 'ようよう'), ('いかやう', 'いかよう'), ('かやう', 'かよう'), ('さやう', 'さよう'), ('いにしへ', 'いにしえ'), ('いはんや', 'いわんや'),
 ('おはしま', 'おわしま'), ('おはし', 'おわし'), ('おはす', 'おわす'), ('おはせ', 'おわせ'), ('のたまふ', 'のたまう'), ('のたまひ', 'のたまい'), ('のたまは', 'のたまわ'),
 ('たまふ', 'たまう'), ('たまひ', 'たまい'), ('たまへ', 'たまえ'), ('たまは', 'たまわ'), ('おもふ', 'おもう'), ('おもひ', 'おもい'), ('おもへ', 'おもえ'), ('おもは', 'おもわ'),
 ('いはく', 'いわく'), ('いふ', 'いう'), ('いひ', 'いい'), ('いへば', 'いえば'), ('いへど', 'いえど'), ('いへり', 'いえり'), ('いはず', 'いわず'), ('いはれ', 'いわれ'), ('いはむ', 'いわむ'), ('いはん', 'いわん'),
 ('まゐ', 'まい'), ('まうし', 'もうし'), ('まうす', 'もうす'), ('まうで', 'もうで'), ('なほ', 'なお'), ('をかし', 'おかし'), ('あはれ', 'あわれ'), ('ゆゑ', 'ゆえ'), ('こゑ', 'こえ'), ('すゑ', 'すえ'),
 ('うへ', 'うえ'), ('いづれ', 'いずれ'), ('いづこ', 'いずこ'), ('いづく', 'いずく'), ('よろづ', 'よろず'), ('わづか', 'わずか'), ('はづかし', 'はずかし'), ('まづ', 'まず'),
 ('かへり', 'かえり'), ('かへる', 'かえる'), ('かへし', 'かえし'), ('かへす', 'かえす'), ('おほき', 'おおき'), ('おほく', 'おおく'), ('おほかた', 'おおかた'), ('おほせ', 'おおせ'),
 ('とほ', 'とお'), ('かほ', 'かお'), ('にほひ', 'におい'), ('にほふ', 'におう'), ('なんぢ', 'なんじ'), ('をとこ', 'おとこ'), ('をんな', 'おんな'), ('をさな', 'おさな'),
 ('つひに', 'ついに'), ('たとひ', 'たとい'), ('ほふし', 'ほうし'), ('かなふ', 'かなう'), ('かなひ', 'かない'), ('したがふ', 'したがう'), ('したがひ', 'したがい'),
 ('むかひ', 'むかい'), ('つかひ', 'つかい'), ('ならひ', 'ならい'), ('わらひ', 'わらい'), ('わらふ', 'わらう'), ('ゐたり', 'いたり'), ('ゐたる', 'いたる'), ('ゐて', 'いて'), ('けふ', 'きょう'),
 ('やうに', 'ように'), ('やうなる', 'ようなる'), ('やうなり', 'ようなり'), ('やうにて', 'ようにて'), ('あやふ', 'あやう'), ('いとほし', 'いとおし'), ('ゆくへ', 'ゆくえ'), ('ひとへに', 'ひとえに'),
 ('くはへ', 'くわえ'), ('こずゑ', 'こずえ'), ('をり', 'おり'), ('をば', 'おば'),
]
WORDS = [w for w in WORDS if w[0] not in ('をり', 'をば')]
WORDS.sort(key=lambda x: -len(x[0]))
RULE1 = {'は': 'わ', 'ひ': 'い', 'ふ': 'う', 'へ': 'え', 'ほ': 'お'}

def rule_note(h, a):
    r = []
    if len(h) == len(a):
        for x, y in zip(h, a):
            if x != y:
                s = ('語の最初以外の「%s」→「%s」' if x in RULE1 else '「%s」→「%s」') % (x, y)
                if s not in r: r.append(s)
    return r

def kana_items(d):
    items = []; seen = set()
    def add(si, h, a, kj, rules, d3=None):
        if h in seen or h == a or any(x.startswith(h) or (h.startswith(x) and len(x) >= 3 and not re.search('[一-龥]', x)) for x in seen): return
        if (d['id'], h) in ov.KANA_DROP or h in ov.KANA_DROP_ALL: return
        a = ov.KANA_FIX.get(h, a)
        seen.add(h)
        ds = d3 or K.distract(h, a)
        ds = [x for x in ds if x != a][:3]
        if len(ds) < 2: return
        items.append(dict(k='kana', s=si, w=h, kj=kj or '', a=a, d=ds, note=rules or rule_note(h, a)))
    for si, (o, t, gl) in enumerate(d['S']):
        full = o.replace('／', '')
        # ① 古語の表の読み
        for w, m in gl:
            mm = re.match(r'^〜?([^（〜]+)(?:（([^）]+)）)?', w)
            if not mm: continue
            head, par = mm.group(1), mm.group(2)
            if par and is_hira(par) and not is_hira(head): rd, kj = par, head
            elif is_hira(head): rd, kj = head, (par if par and not is_hira(par) else '')
            else: continue
            if w.startswith('〜') and not kj: continue
            if '・' in rd or len(rd) < 2: continue
            verb = rd.endswith('ふ') and (not kj or kj.endswith('ふ'))
            a, rules = K.conv(rd, verb=verb)
            if a != rd: add(si, rd, a, kj, rules)
        # ② 漢字＋送りがな（言ふ・思ひて など）
        for m in re.finditer(r'([一-龥々])([ひふ])(ければ|けれ|けり|ける|たり|たる|つる|ぬる|つつ|ながら|て)?', full):
            kj, c, tail = m.group(1), m.group(2), m.group(3) or ''
            rest = full[m.start(2):m.start(2) + 3]
            if not tail and rest.startswith(SKIP_HEAD): continue
            if c == 'ふ': tail = ''
            h = kj + c + tail; a = kj + RULE1[c] + tail
            dd = [h] + [kj + v + tail for v in 'えわお' if v != RULE1[c]]
            add(si, h, a, '', ['語の最初以外の「%s」→「%s」' % (c, RULE1[c])], dd)
        # ③ ひらがなの語
        pos = 0
        while pos < len(full):
            hit = None
            for h, a in WORDS:
                if full.startswith(h, pos):
                    hit = (h, a); break
            if hit:
                h, a = hit; before = full[max(0, pos - 1):pos]
                if h in ('いふ', 'いひ', 'ゐて', 'うへ', 'なほ', 'とほ', 'かほ', 'まづ', 'けふ') and before and is_hira(before) and before not in 'とをはもにがのでてやぞ':
                    pos += 1; continue
                add(si, h, a, '', None); pos += len(h)
            else: pos += 1
    return items

# ---------------------------------------------------------------- 主語
PRE = re.compile(r'（([^（）がはをにとのも、]{1,9})[がは]([^（）]{0,6})）')
def persons(d):
    ps = []
    for si, (o, t, gl) in enumerate(d['S']):
        for ci, tc in enumerate(t.split('／')):
          if (d['id'], si, ci) in ov.SHUGO_DROP: continue
          for m in PRE.finditer(tc):
            p = m.group(1)
            if p not in ps: ps.append(p)
    return ps

def shugo_items(d):
    ps = persons(d); items = []; done = set()
    man = ov.SHUGO.get(d['id'])
    pool = []
    for p in list(ps) + ov.PERSONS.get(d['id'], []) + (man[0] if man else []):
        if p not in pool: pool.append(p)
    def others(who, key):
        r = rnd(d['id'] + key); o = [p for p in pool if p != who and p not in who and who not in p]; r.shuffle(o); return o[:3]
    if len(pool) >= 2:
        for si, (o, t, gl) in enumerate(d['S']):
            oc, tc = o.split('／'), t.split('／')
            if len(oc) != len(tc): continue
            for ci, (a, b) in enumerate(zip(oc, tc)):
                m = PRE.search(b)
                if not m or (d['id'], si, ci) in ov.SHUGO_DROP: continue
                who = m.group(1); done.add((si, ci))
                items.append(dict(k='shugo', s=si, c=ci, a=who, d=others(who, 'sh%d-%d' % (si, ci))))
    for si, ci, who in (man[1] if man else []):
        if (si, ci) in done: continue
        oc = d['S'][si][0].split('／'); core = re.sub(r'[（「].*$', '', who)
        if ci >= len(oc): print('  ⚠ 主語', d['id'], si, ci, 'かたまりがない'); continue
        if core and core in oc[ci]: print('  （主語が原文に書いてあるので出さない）', d['id'], si, ci, oc[ci], who); continue
        items.append(dict(k='shugo', s=si, c=ci, a=who, d=others(who, 'sh%d-%d' % (si, ci))))
    items.sort(key=lambda x: (x['s'], x['c']))
    return items

# ---------------------------------------------------------------- 文法（助動詞・助詞・敬語）
KEIGO = [('尊敬語', r'うやまう言い方|尊敬語|尊敬）'), ('謙譲語', r'へりくだ|けんじょう|謙譲'), ('丁寧語', r'ていねいな言い方|丁寧語|ていねい語|丁寧）|ていねい）')]
KEIGO_D = {'尊敬語': '相手（動作をする人）を高める', '謙譲語': '自分を低めて、相手を高める', '丁寧語': '「〜です・〜ます」とていねいに言う'}
def clean_m(m): return re.sub(r'\s*※.*$', '', m).strip()

# 意味が近くて、どちらも正解になりうるもの（同じ組の言葉は、まちがいの選択肢にしない）
GROUPS = [('ので', 'ると', 'ところ', 'ため'), ('いけない', 'ならない', 'するな')]
def same_group(a, b):
    return any(any(t in a for t in g) and any(t in b for t in g) for g in GROUPS)

def bunpo_pool(all_sets):
    pool = []
    for d in all_sets:
        for o, t, gl in d['S']:
            for w, m in gl:
                if w.startswith('〜') and clean_m(m) not in pool: pool.append(clean_m(m))
    return pool

def bunpo_items(d, pool):
    items = []; seen = set()
    for si, (o, t, gl) in enumerate(d['S']):
        for w, m in gl:
            m0 = clean_m(m); w0 = re.sub(r'（[^）]*）', '', w)
            if (d['id'], w) in ov.BUNPO_DROP: continue
            if w.startswith('〜') and w not in seen and len(m0) <= 22:
                seen.add(w); r = rnd(d['id'] + w)
                core = norm(re.sub(r'（.*?）', '', m0)).replace('〜', '')
                cand = [p for p in pool if p != m0 and len(p) <= 22 and core not in norm(p) and norm(re.sub(r'（.*?）', '', p)).replace('〜', '') not in norm(m0)]
                cand = [p for p in cand if not same_group(m0, p)]
                r.shuffle(cand)
                ds = []
                for c in cand:
                    if all(norm(c)[:3] != norm(x)[:3] for x in ds + [m0]): ds.append(c)
                    if len(ds) == 3: break
                if len(ds) == 3: items.append(dict(k='bunpo', s=si, w=w, a=m0, d=ds, q='imi'))
            kg = next((n for n, rx in KEIGO if re.search(rx, m)), None)
            if kg and ('k' + w0) not in seen:
                seen.add('k' + w0)
                items.append(dict(k='bunpo', s=si, w=w, a=kg, d=[n for n, _ in KEIGO if n != kg], q='keigo', m=m0))
    return items

# ---------------------------------------------------------------- 過去問
def conv_q(d, q):
    out = []
    base = dict(t=q['title'], kiku=q.get('kiku', ''), why=q.get('why', []), judge=q.get('judge', []), miss=q.get('miss', ''), goku=q.get('goku', ''))
    if q.get('note'): base['note'] = q['note']
    if q.get('img'): base['img'] = q['img']
    if q.get('neg') or re.search(r'正しくないもの|適当でないもの|適切でないもの|誤っているもの|間違っているもの|ふさわしくないもの|合致しないもの', q['text']): base['neg'] = 1
    parts = q.get('parts') or []
    if parts:
        for p in parts:
            x = dict(base); x['n'] = q['no'] + p['k']; x['text'] = q['text'] + '\n' + (p['text'] if p['text'].startswith(p['k']) else (p['k'] + ' ' + p['text']).strip())
            x['opts'] = p['opts']; x['labels'] = p['labels']; x['a'] = p['labels'].index(p['ans']); x['kind'] = 'c'
            x['judge'] = [j for j in base['judge'] if j[0] == p['k'] or j[0].replace('（', '(').replace('）', ')') == p['k']] if any(j[0] in (p['k'],) for j in base['judge']) else ([] if len(parts) > 1 and p['opts'] and len(p['opts']) == 2 else base['judge'])
            out.append(x)
        return out
    x = dict(base); x['n'] = q['no']; x['text'] = q['text']
    key = (d['id'], q['no'])
    if q['opts']:
        x['opts'] = q['opts']; x['labels'] = q['labels']; x['a'] = q['labels'].index(q['ans']); x['kind'] = 'c'
    elif key in ov.KQ:
        r = rnd('%s%s' % key); opts = [q['ans']] + ov.KQ[key]; r.shuffle(opts)
        x['opts'] = opts; x['labels'] = list('アイウエ')[:len(opts)]; x['a'] = opts.index(q['ans']); x['kind'] = 'c'; x['made'] = 1
    elif q.get('nopt'):
        x['opts'] = [''] * q['nopt']; x['labels'] = list('①②③④⑤⑥')[:q['nopt']]; x['a'] = x['labels'].index(q['ans']); x['kind'] = 'c'
    else:
        x['kind'] = 's'; x['ans'] = q['ans']
    out.append(x); return out

def build(d, pool):
    S = [dict(o=o.split('／'), t=t.split('／'), g=gl) for o, t, gl in d['S']]
    ck = kana_items(d) + shugo_items(d) + bunpo_items(d, pool)
    qs = []
    for q in d['Q']: qs += conv_q(d, q)
    intro = d['intro'] if isinstance(d['intro'], list) else ([d['intro']] if d['intro'] else [])
    return dict(id=d['id'], group=d['group'], year=d['year'], kai=d['kai'], title=d['label'], short=d['short'], work=d['work'],
                intro=intro, tips=d.get('tips', ''), S=S, ck=ck, qs=qs)

def main():
    sets = [json.load(open(f, encoding='utf-8')) for f in sorted(glob.glob(os.path.join(SRC, '*.json')))]
    for d in sets: ov.patch(d)
    pool = bunpo_pool(sets); os.makedirs(OUT, exist_ok=True)
    review = '--review' in sys.argv; idx = []
    for d in sets:
        D = build(d, pool)
        n = {k: sum(1 for x in D['ck'] if x['k'] == k) for k in ('kana', 'shugo', 'bunpo')}
        idx.append([D['id'], D['group'], D['year'], D['kai'], D['work'], len(D['S']), len(D['qs'])])
        if review:
            print('==', D['id'], D['work'], n)
            print(' かな:', ' '.join('%s→%s' % (x['w'], x['a']) for x in D['ck'] if x['k'] == 'kana'))
            print(' 主語:', ' '.join('%s＝%s' % (D['S'][x['s']]['o'][x['c']][:14], x['a'][:6]) for x in D['ck'] if x['k'] == 'shugo'))
            print(' 文法:', ' '.join('%s＝%s' % (x['w'], x['a'][:12]) for x in D['ck'] if x['k'] == 'bunpo'))
        else:
            js = 'window.KOBUN=window.KOBUN||{};window.KOBUN[%s]=%s;\n' % (json.dumps(D['id']), json.dumps(D, ensure_ascii=False, separators=(',', ':')))
            open(os.path.join(OUT, 'kobun-%s.js' % D['id']), 'w', encoding='utf-8').write(js)
            print('%-8s かな%2d 主語%2d 文法%2d 訳%3d 過去問%2d  %dKB' % (D['id'], n['kana'], n['shugo'], n['bunpo'], sum(len(s['o']) for s in D['S']), len(D['qs']), len(js.encode()) // 1024))
    if not review:
        open(os.path.join(OUT, 'kobun-index.js'), 'w', encoding='utf-8').write('window.KOBUN_INDEX=%s;\n' % json.dumps(idx, ensure_ascii=False, separators=(',', ':')))

if __name__ == '__main__':
    main()
