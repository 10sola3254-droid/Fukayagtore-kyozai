"""英語スマートワーク：英単語 → 発音カタカナ。FIX（目で確かめた読み）→ 教材の読み → CMU 発音辞書（tools/eigo_drill/kana.py）の順。
 全単語の一覧： python3 ekana.py"""
import sys, os, re, json
H = os.path.dirname(os.path.abspath(__file__)); T = os.path.join(H, '../..')
sys.path[:0] = [os.path.join(T, 'eigo_drill'), os.path.join(T, 'seichi_eigo_study')]
import kana as _k, kana_dic as _d
FIX = {}
f = os.path.join(H, 'ekana.txt')
if os.path.exists(f):
    for l in open(f, encoding='utf-8'):
        for x in l.split('#')[0].split():
            a, b = x.split('='); FIX[a] = b
_n = json.load(open(os.path.join(T, 'nousan_study/kana_dict.json')))
_m = {k: v for d in (_k.FIX, {a.lower(): b for a, b in _n.items()}, _d.KANA) for k, v in d.items()}
MISS = set()
def src(w):
    w = w.lower().replace('’', "'")
    if w in FIX: return FIX[w], 'F'
    if w in _m and re.fullmatch('[ァ-ヿー]+', _m[w]): return _m[w], 'm'
    c = _k.cmu(w)
    if c: return c.replace('*', ''), 'c'
    if w.endswith("'s"):
        a, s = src(w[:-2])
        if a: return a + ('ス' if a[-1] in 'クプトフ' else 'ズ'), 'c'
    return None, '-'
def kana(w):
    k, s = src(w)
    if not k: MISS.add(w)
    return k or ''
WORD = r"[A-Za-z]+(?:['’][A-Za-z]+)*|\d[\d:,]*s?"
def words():
    W = {}
    for k in '12':
        for l in open(f'{H}/e{k}.txt', encoding='utf-8'):
            if l[0] in '#=@>\n': continue
            for s in l.split(' // '):
                e = re.sub(r'^P |^- ', '', s).split(' = ')[0]
                for w in re.findall(WORD, e): W[w.lower().replace('’', "'")] = W.get(w.lower(), 0) + 1
    return W
if __name__ == '__main__':
    W = words(); r = {}
    for w in sorted(W):
        k, s = src(w); r.setdefault(s, []).append(f'{w}={k}')
    for s in r: print('##', s, len(r[s])); print(' '.join(r[s]))
