# -*- coding: utf-8 -*-
"""文字起こし（/mnt/project-files/農三_文字起こし/）から、問題文・選択肢・正解・問題用紙のページ番号を読む。"""
import re, os, functools, html
ROOT = '/mnt/project-files/農三_文字起こし'
KAN = '一二三四五六七八九十'

def path(y, k, kind): return f'{ROOT}/{y}/{y}_第{k}回_{kind}.md'

@functools.lru_cache(None)
def pages(y, k):
    """PDFページ → (印刷ページ番号, そのページの行)"""
    out = {}; cur = None
    for ln in open(path(y, k, '国語_問題')).read().split('\n'):
        m = re.match(r'## PDF p\.(\d+)（印刷ページ\s*(.*?)）', ln)
        if m:
            cur = int(m.group(1)); no = re.sub(r'[()（）]', '', m.group(2)).strip()
            no = re.match(r'\d+', no).group(0) if re.match(r'\d+', no) else ''
            out[cur] = [no, []]; continue
        if ln.startswith('## '): cur = None; continue
        if cur: out[cur][1].append(ln)
    return out

def pageno(y, k):
    P = pages(y, k); r = {}
    ps = sorted(P)
    for i, p in enumerate(ps):
        no = P[p][0]
        if not no:   # 前後から推定（逆順）
            for j in range(i - 1, -1, -1):
                if P[ps[j]][0]: no = str(int(P[ps[j]][0]) - (ps[i] - ps[j])); break
        r[(y % 100) * 100 + p] = no
    return r

def clean_line(ln):
    return ln.strip()

def plain(s):
    s = re.sub(r'｜(.+?)《.+?》', r'\1', s)
    s = re.sub(r'［(?:傍線部|二重傍線|傍点|波線部?|点線部?)[^：］]*：(.+?)］', r'\1', s)
    s = re.sub(r'［行番号\d+］|［空行］', '', s)
    s = re.sub(r'［枠：(.+?)］', r'\1', s)
    return s

def to_html(s):
    s = html.escape(s)
    s = re.sub(r'｜(.+?)《(.+?)》', r'<ruby>\1<rt>\2</rt></ruby>', s)
    s = re.sub(r'［(?:傍線部|二重傍線|波線部?|点線部?)[^：］]*：(.+?)］', r'<span class="bs">\1</span>', s)
    s = re.sub(r'［傍点：(.+?)］', r'<span style="text-emphasis:dot">\1</span>', s)
    s = re.sub(r'［枠：(.+?)］', r'<span class="wk">\1</span>', s)
    s = re.sub(r'［太字：(.+?)］', r'<b><u>\1</u></b>', s)
    s = re.sub(r'［(\d+)］', r'<span class="wk">\1</span>', s)
    s = re.sub(r'［行番号\d+］|［空行］', '', s)
    return s

@functools.lru_cache(None)
def questions(y, k):
    """{(大問, 問X): dict(prob=html, choices=[html...])}"""
    out = {}; dai = None; cur = None
    for ln in open(path(y, k, '国語_問題')).read().split('\n'):
        m = re.match(r'### 大問(.+)', ln)
        if m: dai = m.group(1).strip(); cur = None; continue
        m = re.match(r'### (問.+)', ln)
        if m and dai:
            cur = out.setdefault((dai, m.group(1).strip()), dict(lines=[])); continue
        if ln.startswith('## 検査') : break
        if ln.startswith('#') or ln.startswith(('［柱', '［注', '［p.', '［印刷', '［PDF')) or ln.startswith('---') or not ln.strip():
            continue
        if cur is not None: cur['lines'].append(ln.strip())
    for key, d in out.items():
        L = d.pop('lines')
        d['prob'] = to_html(L[0]) if L else ''
        d['choices'] = [to_html(x) for x in L[1:]]
        d['raw'] = L
    return out

@functools.lru_cache(None)
def answers(y, k):
    t = open(path(y, k, '解説解答')).read()
    t = t[t.index('### 国語解答'):]
    out = {}
    for m in re.finditer(r'\|\s*［枠：(.)］\s*\|(.+?)\|', t):
        dai, row = m.group(1), m.group(2)
        row = row.replace('／', ' ')
        for q in re.finditer(r'(問[一二三四五六七八九十]+)\s*(.+?)(?=問[一二三四五六七八九十]+|$)', row):
            out[(dai, q.group(1))] = re.sub(r'\s+', '　', q.group(2).strip())
    return out

@functools.lru_cache(None)
def body(y, k):
    """大問ごとの本文（問一の前まで）。[(pdfpage, line)]"""
    out = {}; dai = None; cur = None; inq = False
    P = pages(y, k)
    for p in sorted(P):
        for ln in P[p][1]:
            m = re.match(r'### 大問(.+)', ln)
            if m: dai = m.group(1).strip(); inq = False; out[dai] = []; continue
            if re.match(r'### 問', ln): inq = True; continue
            if dai and not inq and ln.strip() and not ln.startswith(('［柱', '［注', '［p.', '［印刷', '［PDF', '---', '#')):
                out[dai].append((p, ln))
    return out

if __name__ == '__main__':
    import sys
    y, k = int(sys.argv[1]), int(sys.argv[2])
    print(pageno(y, k))
    for d, L in body(y, k).items():
        print('=====大問', d)
        lastp = None
        for p, ln in L:
            if p != lastp: print(f'--p{p}'); lastp = p
            print(plain(ln))
    if len(sys.argv) > 3:
        for kk, v in questions(y, k).items():
            print(kk, '\n'.join(v['raw']))
    print(answers(y, k))
