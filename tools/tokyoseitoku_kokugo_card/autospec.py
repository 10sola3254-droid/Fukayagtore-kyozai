"""v3 の原稿から spec.py の下書きを作る（傍線＝問題文の［[①]］のあと、根拠＝Q 行の [[ ]]）。
使い方：TSY=2025 python3 autospec.py 大問一=14,15 大問二=18 大問三=19 > y2025/spec_draft.py
見つからない所は # NG と出る → spec.py で文字列を直すか rects で座標を書く。"""
import os, re, sys
from locate import find
Y = os.environ['TSY']
C = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tokyoseitoku_kokugo_v3', 'content', Y + '.txt')
pages = {a.split('=')[0]: [int(x) for x in a.split('=')[1].split(',')] for a in sys.argv[1:]}

def best(dai, t):
    r = []
    for p in pages.get(dai, []):
        try:
            b, e, s = find(p, t, maxerr=len(t) * 0.45); r.append((e / max(1, len(t)), p, s))
        except Exception as ex: pass
    return min(r) if r else None

qs = []; cur = None
for ln in open(C, encoding='utf-8'):
    ln = ln.rstrip('\n')
    if ln.startswith('@q'):
        no = ln.split(' ', 1)[1].split('|')[0].strip(); theme = ln.split('|')[1].strip()
        cur = dict(no=no, theme=theme, q=[], ev=[]); qs.append(cur)
    elif ln.startswith('== '): cur = None
    elif cur and ln.startswith('問 ') and not cur['q']: cur['q'].append(ln[2:])
    elif cur and ln.startswith('Q '):
        src, _, t = ln[2:].partition('::'); t = re.sub(r'（＝.*?）', '', t.strip())
        if '[[' in t: cur['ev'].append(t)
print('Q = {')
qn = {}
for q in qs:
    dai = q['no'].split()[0]; qn[dai] = qn.get(dai, 0) + 1
    print(f" '{q['no']}': dict(ask='{q['theme']}', qn={qn[dai]},\n   pieces=[[", end='')
    items = []
    m = re.match(r'\[\[(.)\]\]\s*「?(.+?)(」|とあります|とは|について|の、|の意味|の活用|の部首|と同じ|を現代|$)', q['q'][0]) if q['q'] else None
    if m and dai in pages:
        t = m.group(2)[:30]
        b = best(dai, m.group(1) + t) or best(dai, t)
        items.append(f"bou({b[1] if b else 0}, '{m.group(1)}［{t}］')" + ('' if b and b[0] < 0.3 else f"  # NG {b}"))
    for k, t in enumerate(q['ev']):
        key = re.search(r'\[\[(.+?)\]\]', t).group(1)
        ctx = t.replace('[[', '［').replace(']]', '］').replace('**', '')
        plain = ctx.replace('［', '').replace('］', '')
        b = best(dai, plain) if dai in pages else None
        items.append(f"ev({b[1] if b else 0}, '{ctx}', '根拠{'①②③④⑤'[k]}')" + ('' if b and b[0] < 0.3 else f"  # NG {b}"))
    print(',\n            '.join(items) + ']]),')
print('}')
