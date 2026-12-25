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
# ---------------- 数字と、日本の名前（ローマ字）は自動で読む（2026-12-25）
_O = 'ズィロウ ワン トゥー スリー フォー ファイヴ スィックス セヴン エイト ナイン テン イレヴン トゥエルヴ サーティーン フォーティーン フィフティーン スィックスティーン セヴンティーン エイティーン ナインティーン'.split(); _Z = 'x x トゥエンティ サーティ フォーティ フィフティ スィックスティ セヴンティ エイティ ナインティ'.split()
def num(n):
    if n < 20: return _O[n]
    if n < 100: return _Z[n // 10] + (_O[n % 10] if n % 10 else '')
    if n < 1000: return _O[n // 100] + 'ハンドレッド' + (num(n % 100) if n % 100 else '')
    return num(n // 1000) + 'サウザンド' + (num(n % 1000) if n % 1000 else '')
def _num(w):
    if re.fullmatch(r'\d{1,2}:\d\d', w): a, b = map(int, w.split(':')); return num(a) + (('オウ' if b < 10 else '') + num(b) if b else '')
    w = w.replace(',', '').rstrip(':')
    if not w.isdigit(): return None
    n = int(w)
    if len(w) == 4 and 1100 <= n < 2000: return num(n // 100) + (num(n % 100) if n % 100 else 'ハンドレッド')
    if len(w) == 4 and 2010 <= n < 2100: return 'トゥエンティ' + num(n % 100)
    return num(n)
_R = {}
for _c, _l in (('', 'アイウエオ'), ('k', 'カキクケコ'), ('s', 'サシスセソ'), ('t', 'タチツテト'), ('n', 'ナニヌネノ'), ('h', 'ハヒフヘホ'), ('m', 'マミムメモ'), ('r', 'ラリルレロ'), ('g', 'ガギグゲゴ'), ('z', 'ザジズゼゾ'), ('d', 'ダヂヅデド'), ('b', 'バビブベボ'), ('p', 'パピプペポ')): _R.update({_c + v: k for v, k in zip('aiueo', _l)})
_R.update(ya='ヤ', yu='ユ', yo='ヨ', wa='ワ', shi='シ', chi='チ', tsu='ツ', fu='フ', ji='ジ', sha='シャ', shu='シュ', sho='ショ', cha='チャ', chu='チュ', cho='チョ', ja='ジャ', ju='ジュ', jo='ジョ', n='ン')
for _c, _k1 in zip('k n h m r g b p'.split(), 'キニヒミリギビピ'): _R.update({_c + 'y' + v: _k1 + s_ for v, s_ in zip('auo', 'ャュョ')})
def roma(w):
    o = ''; i = 0
    while i < len(w):
        if i + 1 < len(w) and w[i] == w[i + 1] and w[i] in 'kstpcgbdz': o += 'ッ'; i += 1; continue
        if w[i:i + 2] == 'tc': o += 'ッ'; i += 1; continue
        k = next((n for n in (3, 2, 1) if w[i:i + n] in _R), 0)
        if not k: return None
        if k == 1 and w[i] == 'm': return None
        o += _R[w[i:i + k]]; i += k
    return re.sub('オウ$', 'オウ', o)
def src(w):
    w = w.lower().replace('’', "'")
    if w in FIX: return FIX[w], 'F'
    if w in _m and re.fullmatch('[ァ-ヿー]+', _m[w]): return _m[w], 'm'
    c = _k.cmu(w)
    if c: return c.replace('*', ''), 'c'
    if w.endswith("'s"):
        a, s = src(w[:-2])
        if a: return a + ('ス' if a[-1] in 'クプトフ' else 'ズ'), 'c'
    r = _num(w) if w[0].isdigit() else roma(w)
    if r: return r, 'r'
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
