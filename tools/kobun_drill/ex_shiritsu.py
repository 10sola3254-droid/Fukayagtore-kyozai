# -*- coding: utf-8 -*-
"""私立入試 国語の古文 → src/*.json
   正智深谷（s）：tools/seichi_kokugo_r4/k年_回.py（設問）＋ seichi_kokugo2026_r5/kobun_data.py・kd年_回.py（1文ずつ）
   東京農大三（n）：tools/nousan_kokugo/n年_回.py（1文ずつ・解き方）＋ くわしい解説PDF（問題文・選択肢・正解）
   東京成徳深谷（t）：tools/tokyoseitoku_kokugo_v3/content/年.txt ＋ passages/年-2.txt（2026 の1文ずつは v4 の kobun.py）"""
import os, re, json, ast, sys, glob, types
from common import HERE, TOOLS, ROOT, strip_tags as st, split_opts, save, parse_multi
from nq import NQ

def run(path, drop_imports=True, pre=None, reset=None):
    """ツールの原稿ファイルを、足りない関数を「引数を覚えるだけの関数」にして読む"""
    src = open(path, encoding='utf-8').read()
    if drop_imports: src = re.sub(r'^(from|import) .*$', '', src, flags=re.M)
    code = compile(src, path, 'exec'); extra = {}
    for _ in range(200):
        g = {'__builtins__': __builtins__, '__file__': path}; g.update(extra); g.update(pre or {})
        if reset: reset()
        try:
            exec(code, g); return g
        except NameError as e:
            k = re.search(r"name '(\w+)' is not defined", str(e)).group(1)
            extra[k] = (lambda k: (lambda *a, **kw: dict(_f=k, a=a, **kw)))(k)
    raise RuntimeError(path)

def lit_after(src, key):
    i = src.index(key) + len(key) - 1; depth = 0
    for j in range(i, len(src)):
        if src[j] == '[': depth += 1
        elif src[j] == ']':
            depth -= 1
            if depth == 0: return ast.literal_eval(src[i:j + 1])

def intro_text(intro):
    out = []
    for row in intro or []:
        for cell in row:
            out.append(st(cell[0]) + '：' + st(cell[1]))
    return out

def work_of(title):
    m = re.search(r'『([^』]+)』', title); return m.group(1) if m else re.sub(r'^古文[（(]?|[）)]$', '', title)

class EXS(str): pass
def EX(*a, **k):
    x = EXS(''); x.a = a; return x

# ---------------------------------------------------------------- 正智深谷
def seichi():
    D = {}
    for f in ['kobun_data.py'] + sorted(glob.glob(os.path.join(TOOLS, 'seichi_kokugo2026_r5', 'kd*.py'))):
        ns = run(os.path.join(TOOLS, 'seichi_kokugo2026_r5', os.path.basename(f))); D.update(ns['DATA'])
    for y in (2023, 2024, 2025, 2026):
        for k in (1, 2):
            key = 'k%d_%d' % (y, k)
            E = lambda *a, **k: ''
            ns = run(os.path.join(TOOLS, 'seichi_kokugo_r4', key + '.py'), pre=dict(tb=E, flow=E, vs=E, masu=E, ex=EX))
            dai = [v for n, v in ns.items() if isinstance(v, dict) and 'qs' in v and '古文' in v.get('title', '')][0]
            Q = []
            for q in dai['qs']:
                a = q['a']; no, title, tag, text = a[0], a[1], a[2], a[3]; ch = list(a[4]) if len(a) > 4 and a[4] else []
                opts = []; labels = []; parts = []
                for c in ch:
                    c = st(c); pm = re.match(r'^[(（](\d)[)）]\s*', c)
                    if pm:
                        parts.append(dict(k='(%s)' % pm.group(1), text='', opts=[], labels=[], ans='')); c = c[pm.end():]
                    for piece in re.split(r'[　 ]+(?=[②-⑥][　 ])', c):
                        m = re.match(r'^([①-⑥ア-オ])[　 ]*(.+)$', piece)
                        if not m: print('  ? 選択肢', key, no, repr(piece)[:60]); continue
                        tgt = parts[-1] if parts else None
                        (tgt['labels'] if tgt else labels).append(m.group(1)); (tgt['opts'] if tgt else opts).append(m.group(2))
                why = []
                for w in q.get('where') or []:
                    if isinstance(w, EXS):
                        why.append('【本文】' + st(w.a[0]) + '：' + st(w.a[1]) + (('\n（訳）' + st(w.a[2])) if len(w.a) > 2 else ''))
                for t in q.get('think') or []: why.append(st(t))
                judge = [[c[0], c[1], '', st(c[2])] for c in (q.get('check') or [])]
                ans = st(str(q.get('ans', '')))
                note = st(q['why']) if isinstance(q.get('why'), str) else ''
                if '（学校の解答）' in ans: ans = ans.replace('（学校の解答）', ''); note = note or '正解は学校の解答のとおりです。'
                multi = parse_multi(ans)
                if parts:
                    for p in parts: p['ans'] = dict(multi).get(p['k'], '')
                    for p in parts:                       # 小問の見出し（問題文の「(1) 歌の解釈、(2) …」から）
                        mm = re.search(re.escape(p['k']) + r'\s*([^、。（(]+)', st(text))
                        if mm and not p['text']: p['text'] = p['k'] + ' ' + mm.group(1).strip()
                elif len(multi) > 1:                      # 選択肢は共通で、ア・イ…それぞれを答える
                    for k2, v in multi:
                        m = re.search(k2 + r'「([^」]+)」', st(text))
                        parts.append(dict(k=k2, text=(k2 + '「' + m.group(1) + '」') if m else k2, opts=opts, labels=labels, ans=v))
                Q.append(dict(no=no, title=st(title), text=st(text), opts=opts, labels=labels, ans=ans, parts=parts,
                              kiku=st(q.get('ask', '')), why=why, judge=judge, miss=st(q.get('rule', '')), goku='', note=note))
            d = D[key]
            save(dict(id='s%d_%d' % (y, k), group='seichi', year=y, kai='第%d回' % k, label='正智深谷 %d年度 第%d回 国語 大問三' % (y, k),
                      short='%d 第%d回' % (y, k), work=work_of(dai['title']), intro=intro_text(d.get('intro')), tips=st(d.get('kata', '')),
                      S=[[a, b, [list(g) for g in gl]] for a, b, gl in d['S']], Q=Q))

# ---------------------------------------------------------------- 東京農大三
# 小問で選択肢がちがう問題（自動では分けられないので、問題用紙どおりに手で書く）
NOV = {
 ('n2026_1', '問二'): ('傍線部B「我に物を得させ給へ。やがて率て奉らん」とあるが、これについて、次の問いに答えなさい。', [
   dict(k='(1)', text='誰の発言か。最も適当なものを次から選び、その番号をマークしなさい。', opts=['尼', '博打', '親', '童', '地蔵菩薩'], labels=list('①②③④⑤')),
   dict(k='(2)', text='この解釈として最も適当なものを次から選び、その番号をマークしなさい。',
        opts=['自分にお金を貸してくれたら、地蔵に案内しよう', '自分に物をくれれば、すぐに地蔵の所へ連れて行こう', '自分と一緒に来れば、あなたが求めるものを与えよう',
              '自分の言うことを聞けば、地蔵の教えを説いてあげよう', '自分に衣を貸してくれれば、一緒に歩いて行こう'], labels=list('①②③④⑤'))]),
}
def nousan():
    import pymupdf
    mats = json.load(open(os.path.join(ROOT, 'public', 'materials.json'), encoding='utf-8'))
    for f in sorted(glob.glob(os.path.join(TOOLS, 'nousan_kokugo', 'n20*.py'))):
        key = os.path.basename(f)[:-3]; y, k = int(key[1:5]), int(key[6])
        rec = []
        def Q(*a, **kw): rec.append(dict(a=a, **kw))
        def Dai(*a, **kw): rec.append(dict(dai=a))
        ns = run(f, pre=dict(Q=Q, Dai=Dai), reset=rec.clear)
        KB = ns['KOBUN']
        dai = None; qs = []
        for r in rec:
            if 'dai' in r: dai = r['dai']
            elif r['a'][0] == '三': qs.append(r)
        title = [r['dai'][1] for r in rec if 'dai' in r and r['dai'][0] == '三'][0]
        url = [m['URL'] for m in mats if m.get('教科') == '私立入試対策' and m.get('フォルダ', '').startswith('東京農業大学第三高校/%d年度/過去問/国語' % y)
               and ('第%d回' % k) in m.get('単元', '') and 'くわしい解説' in m.get('細かい単元', '')][0]
        doc = pymupdf.open(os.path.join(ROOT, 'public', url)); pages = {}
        for p in doc:
            t = p.get_text()
            m = re.match(r'\s*三　(問[一二三四五六七八九十]+)', t)
            if m: pages.setdefault(m.group(1), t)
        Qs = []
        for q in qs:
            no = q['a'][0 + 1]; t = pages.get(no)
            if not t: print('  ⚠', key, no, '解説PDFに見つからない'); continue
            body = t.split('\n問題\n', 1)[1].split('聞かれていること')[0]
            lines = body.split('\n'); buf = []
            for ln in lines:                       # 行の折り返しを元にもどす（選択肢の行は ①〜 で始まる）
                if re.match(r'^[①-⑥ア-オ][　 ]', ln) or re.match(r'^[(（][12１２][)）]', ln) or not buf: buf.append(ln)
                else: buf[-1] += ln
            text, opts, labels = split_opts('\n'.join(buf))
            text = re.sub(r'解答番号は\s*[\d\s・〜～、,]*。?', '', text).replace('\n', '').strip()
            text = re.sub(r'[〜～]\s*\d+\s*。', '', text)
            opts = [re.sub(r'^\d+\s*[　 ]*', '', o) for o in opts]
            text = re.sub(r'^' + no + r'[　 ]*', '', text)
            ans = t.split('\n正解\n', 1)[1].split('間違えやすい')[0].split('関連する語句')[0].replace('\n', ' ').strip() if '\n正解\n' in t else ''
            why = [st(q.get('how', ''))] + [st(s[0]) + '　' + st(s[1]) for s in q.get('steps', [])]
            judge = []
            for i, c in enumerate(q.get('c') or []):
                kind, reason = c.split(':', 1)
                judge.append([labels[i] if i < len(labels) else str(i + 1), '○' if kind == 's' else '×', {'s': '本文と同じ', 'd': '本文とちがう', 'n': '本文に書いていない'}[kind], st(reason)])
            for c in q.get('check') or []:
                judge.append([st(c[0]), st(c[1]), '', st(c[2])])
            parts = []; multi = parse_multi(ans)
            if (key, no) in NQ:                                   # 解説PDFに問題文がない回（問題用紙から手で打ったもの）
                nq = NQ[(key, no)]; text = nq[0]; extra = nq[2] if len(nq) > 2 else None
                if extra == 'TF':
                    opts = list(nq[1]); labels = list('アイウエオ')[:len(opts)]
                else:
                    opts = list(nq[1]); labels = list('①②③④⑤⑥')[:len(opts)]
                    if extra:
                        for (k2, v), hd in zip(multi, extra): parts.append(dict(k=k2, text=hd, opts=opts, labels=labels, ans=v))
            if len(multi) > 1 and labels and [k2 for k2, _ in multi] == labels:      # ア〜オの文が本文と合うか（①一致・②一致しない）
                for (k2, v), o in zip(multi, opts):
                    parts.append(dict(k=k2, text=o, opts=['本文の内容に一致する', '本文の内容に一致しない'], labels=['①', '②'], ans=v))
            if (key, no) in NOV:
                text, parts = NOV[(key, no)]; opts = []; labels = []
                for p, (k2, v) in zip(parts, multi): p['ans'] = v
            Qs.append(dict(no=no, title=st(q.get('theme', '')), text=text, opts=opts, labels=labels, ans=ans, parts=parts, kiku=st(q['a'][2]),
                           why=[w for w in why if w], judge=judge, miss=st(q.get('miss', '')), goku=st(q.get('go', '')), neg=bool(q.get('neg'))))
        save(dict(id='n%d_%d' % (y, k), group='nousan', year=y, kai='第%d回' % k, label='東京農大三 %d年度 第%d回 国語 大問三' % (y, k),
                  short='%d 第%d回' % (y, k), work=work_of(title), intro=intro_text(KB.get('intro')), tips=st(KB.get('kata', '')),
                  S=[[a, b, [list(g) for g in gl]] for a, b, gl in KB['S']], Q=Qs))

# ---------------------------------------------------------------- 東京成徳深谷
def seitoku():
    base = os.path.join(TOOLS, 'tokyoseitoku_kokugo_v3', 'content')
    for y in (2022, 2023, 2024, 2025, 2026):
        txt = open(os.path.join(base, '%d.txt' % y), encoding='utf-8').read()
        blk = re.search(r'^== 大問二(.*?)\n(.*?)(?=^== )', txt, flags=re.S | re.M)
        head, body = blk.group(1), blk.group(2)
        work = work_of(head)
        # 本文
        S = []
        if y == 2026:
            src = open(os.path.join(TOOLS, 'tokyoseitoku_kokugo2026_v4', 'kobun.py'), encoding='utf-8').read()
            S = [[a, b, [list(g) for g in gl]] for a, b, gl in lit_after(src, 'S = [')]
        else:
            cur = [[], []]
            for ln in open(os.path.join(base, 'passages', '%d-2.txt' % y), encoding='utf-8'):
                if not ln.startswith('KO '): continue
                o, t = ln[3:].strip().split(' // ')
                cur[0].append(o.strip()); cur[1].append(t.strip().replace('，', '、'))
                if re.search(r'[。」]$', o.strip()) and o.strip().endswith(('。', '。」')):
                    S.append(['／'.join(cur[0]), '／'.join(cur[1]), []]); cur = [[], []]
            if cur[0]: S.append(['／'.join(cur[0]), '／'.join(cur[1]), []])
            gl = re.search(r'^GL 言葉：(.*)$', body, flags=re.M)
            for item in (gl.group(1).split('　') if gl else []):
                if '＝' not in item: continue
                w, m = item.split('＝', 1); w0 = re.sub(r'（.*?）', '', w)
                tgt = next((s for s in S if w0 in s[0].replace('／', '')), None)
                if tgt is None:                                # 活用している語は語幹でさがす
                    tgt = next((s for s in S if len(w0) > 2 and w0[:-1] in s[0].replace('／', '')), S[0])
                tgt[2].append([w, m])
        intro = []
        for m in re.finditer(r'^T (?!!)(.*?) \| (.*)$', body.split('@q')[0], flags=re.M): intro.append(st(m.group(1)) + '：' + st(m.group(2)))
        fl = re.search(r'^FLOW (.*)$', body.split('@q')[0], flags=re.M)
        if fl: intro.append('話の流れ：' + st(fl.group(1).replace('*', '')))
        # 設問
        Qs = []
        for qb in re.split(r'^@q[!~]? ', body, flags=re.M)[1:]:
            lines = qb.strip().split('\n'); hd = [x.strip() for x in lines[0].split('|')]
            no = hd[0].replace('大問二', '').strip(); title = hd[1]
            text = []; opts = []; labels = []; ans = ''; why = []; judge = []; miss = []; goku = []
            for ln in lines[1:]:
                ln = ln.rstrip()
                if not ln: continue
                if ln.startswith('問 '): text.append(st(re.sub(r'\[\[([①-⑨])\]\]', r'傍線\1 ', ln[2:])))
                elif ln.startswith('選 '):
                    for p in re.split(r'[　 ]+(?=[ア-オ] )', ln[2:].strip()):
                        labels.append(p[0]); opts.append(st(p[1:]))
                elif ln.startswith('正解 '): ans = re.sub(r'^[12１２]\s+', '', st(ln[3:]))
                elif ln.startswith('型 '): miss += [st(x) for x in ln[2:].split(';;')]
                elif ln.startswith('覚 '): goku.append(st(ln[2:]))
                elif ln.startswith('確 ') or ln.startswith('MASU') or ln.startswith('LAB '): continue
                elif ln.startswith('>> '): why.append('■ ' + st(ln[3:]))
                elif ln.startswith('Q '):
                    a, b = ln[2:].split(' :: ', 1); why.append('【' + st(a) + '】' + st(b))
                elif ln.startswith('FLOW '): why.append(st(ln[5:].replace('*', '')))
                elif ln.startswith('T '):
                    if ln.startswith('T !'): continue
                    cells = [st(c) for c in ln[2:].split('|')]
                    m = re.match(r'^>?([ア-オ])$', cells[0])
                    m2 = re.match(r'^([○×])\s*(.*)$', cells[1]) if len(cells) > 1 else None
                    if m and m2: judge.append([m.group(1), m2.group(1), '', m2.group(2)])
                    else: why.append('・' + ' ／ '.join(cells))
                else: why.append(st(ln))
            Qs.append(dict(no=no, title=title, text='\n'.join(text), opts=opts, labels=labels, ans=ans, kiku='', why=why, judge=judge,
                           miss='　'.join(miss), goku='　'.join(goku)))
        save(dict(id='t%d' % y, group='seitoku', year=y, kai='', label='東京成徳深谷 %d年度 国語 大問二' % y, short='%d' % y, work=work,
                  intro=intro, tips='', S=S, Q=Qs))

if __name__ == '__main__':
    seichi(); nousan(); seitoku()
