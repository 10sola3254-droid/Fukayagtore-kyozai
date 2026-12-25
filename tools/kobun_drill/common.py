# -*- coding: utf-8 -*-
import os, re, json, html
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.dirname(HERE)
ROOT = os.path.dirname(TOOLS)
SRC = os.path.join(HERE, 'src')
os.makedirs(SRC, exist_ok=True)

LAB = 'アイウエオカ①②③④⑤⑥'
def strip_tags(s):
    s = re.sub(r'\[\[(.*?)\]\]', r'\1', s or '')
    s = re.sub(r'\{\{(.*?)\}\}', r'\1', s)
    s = re.sub(r'\*\*(.*?)\*\*', r'\1', s)
    s = re.sub(r'<br\s*/?>', '\n', s)
    s = re.sub(r'<[^>]+>', '', s)
    return html.unescape(s).strip()

def split_opts(mondai):
    """問題文から選択肢（ア〜 / ①〜）を分ける → (本文, [選択肢], [記号])"""
    lines = mondai.split('\n'); body = []; opts = []; labels = []
    for ln in lines:
        s = ln.strip()
        m = re.match(r'^([ア-オ①-⑥])[　 ]+(.+)$', s)
        if m and (not opts or LAB.index(m.group(1)) == LAB.index(labels[-1]) + 1) and (opts or m.group(1) in 'ア①'):
            parts = re.split(r'[　 ]+(?=[イ-オ②-⑥][　 ])', s)
            if len(parts) > 1 and all(re.match(r'^[ア-オ①-⑥][　 ]', p) for p in parts):
                for p in parts:
                    labels.append(p[0]); opts.append(p[1:].strip())
            else:
                labels.append(m.group(1)); opts.append(m.group(2).strip())
        elif opts and s and not re.match(r'^[ア-オ①-⑥]', s) and len(lines) > 1 and ln.startswith(('　', ' ')) and len(opts) < 2 and False:
            opts[-1] += s
        else:
            body.append(ln)
    return '\n'.join(body).strip(), opts, labels

def parse_multi(ans):
    """「ア ②　イ ④」「(1)…②　(2)…②」「a…①　b…⑤」→ [(小問, 答え), …]"""
    return re.findall(r'([(（]\d[)）]|[ア-オ]|[a-eａ-ｅA-EＡ-Ｅ])\s*[…・:：]?\s*([①-⑥])', ans.replace('（', '(').replace('）', ')'))

def save(d):
    p = os.path.join(SRC, d['id'] + '.json')
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    nch = sum(len(s[0].split('／')) for s in d['S'])
    bad = [i + 1 for i, s in enumerate(d['S']) if len(s[0].split('／')) != len(s[1].split('／'))]
    print('%-10s %-22s 文%2d かたまり%3d 設問%2d（選ぶ%d）%s' % (d['id'], d['work'][:20], len(d['S']), nch, len(d['Q']),
          sum(1 for q in d['Q'] if q['opts']), (' ⚠区切りの数がちがう文: %s' % bad) if bad else ''))
