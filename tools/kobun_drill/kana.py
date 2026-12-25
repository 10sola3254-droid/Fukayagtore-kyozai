# -*- coding: utf-8 -*-
"""歴史的かなづかい → 現代かなづかい（1語ずつ）。入試の答えの書き方に合わせる。
   conv(読み, verb=動詞か) → (現代かなづかい, [使ったきまり…])。変わらなければ きまり は空。
   きまりで決められない語は FIX に書く（check.py が入試の正答と照らす）。"""
import re

HA = dict(zip('はひふへほ', 'わいうえお'))
A_O = dict(zip('あかさたなはまやらわがざだばぱ', 'おこそとのほもよろおごぞどぼぽ'))
I_YU = {'き': 'きゅう', 'し': 'しゅう', 'ち': 'ちゅう', 'に': 'にゅう', 'ひ': 'ひゅう', 'り': 'りゅう', 'じ': 'じゅう', 'ぎ': 'ぎゅう', 'び': 'びゅう', 'い': 'ゆう'}
E_YO = {'け': 'きょう', 'せ': 'しょう', 'て': 'ちょう', 'ね': 'にょう', 'へ': 'ひょう', 'め': 'みょう', 'れ': 'りょう', 'え': 'よう',
        'げ': 'ぎょう', 'ぜ': 'じょう', 'で': 'じょう', 'べ': 'びょう'}
# きまりどおりにならない語・連濁でもとのままの語（読み → 現代かなづかい）
FIX = {
 'さうらふ': 'そうろう', 'さうらひ': 'そうらい', 'さうらへ': 'そうらえ', 'さうらは': 'そうらわ',
 'つかうまつる': 'つこうまつる', 'つかうまつれ': 'つこうまつれ',
 'はねづかひ': 'はねづかい', 'づつ': 'ずつ', 'けふ': 'きょう', 'てふ': 'ちょう', 'あふぎ': 'おうぎ', 'きのふ': 'きのう',
 'たまふ': 'たまう', 'のたまふ': 'のたまう', 'いふ': 'いう', 'おもふ': 'おもう', 'わらふ': 'わらう', 'ならふ': 'ならう', 'あふ': 'あう',
 'ぢゃうろく': 'じょうろく', 'せじやう': 'せじょう', 'じやうず': 'じょうず', 'しやうず': 'しょうず', 'ゆゑづく': 'ゆえづく', 'おもひはかり': 'おもいはかり',
 'むかふ': 'むこう', 'ゆふ': 'ゆう', 'ゆふぐれ': 'ゆうぐれ', 'ゆふべ': 'ゆうべ',
}
KEEP_DZ = ('つづ', 'ちぢ', 'みかづき', 'づか', 'こづ', 'きづ', 'てづ', 'かたづ', 'いきづ', 'ことづ', 'ひとづ', 'こころづ', 'たづな', 'はなぢ', 'そこぢから', 'まぢか', 'みぢか')

def conv(w, verb=False):
    """w：ひらがな1語。verb：ハ行四段などの動詞（〜ふ で終わる形は「〜う」のまま。例 給ふ→たまう）"""
    if w in FIX: return FIX[w], ['きまった読み方（' + w + ' → ' + FIX[w] + '）'] if FIX[w] != w else []
    rules = []; s = list(w); from_fu = set()
    # ① ゐ・ゑ・を
    for i, c in enumerate(s):
        if c == 'ゐ': s[i] = 'い'; rules.append('「ゐ」→「い」')
        elif c == 'ゑ': s[i] = 'え'; rules.append('「ゑ」→「え」')
        elif c == 'を': s[i] = 'お'; rules.append('「を」→「お」')
    # ② 語の最初以外の は・ひ・ふ・へ・ほ
    for i, c in enumerate(s):
        if i > 0 and c in HA:
            s[i] = HA[c]; rules.append('語の最初以外の「%s」→「%s」' % (c, HA[c]))
            if c == 'ふ': from_fu.add(i)
    # ③ ぢ・づ（連濁などはそのまま）
    t = ''.join(s)
    if not any(k in w for k in KEEP_DZ):
        for i, c in enumerate(s):
            if c == 'ぢ': s[i] = 'じ'; rules.append('「ぢ」→「じ」')
            elif c == 'づ': s[i] = 'ず'; rules.append('「づ」→「ず」')
    # ④ くわ・ぐわ
    t = ''.join(s)
    if 'くわ' in t and 'くわ' in w: t = t.replace('くわ', 'か'); rules.append('「くわ」→「か」')
    if 'ぐわ' in t and 'ぐわ' in w: t = t.replace('ぐわ', 'が'); rules.append('「ぐわ」→「が」')
    # ⑤ のばす音（au→ô、iu→yû、eu→yô）。動詞の終わりの「〜ふ→〜う」はそのまま
    s = list(t); out = []; i = 0; n = len(s)
    last_fu = verb and w.endswith('ふ')
    while i < n:
        c = s[i]; nx = s[i + 1] if i + 1 < n else ''
        is_last = (i + 1 == n - 1)
        if nx == 'う' and not (last_fu and is_last):
            if c in A_O: out.append(A_O[c] + 'う'); rules.append('「%sう」→「%sう」（アウ→オー）' % (c, A_O[c])); i += 2; continue
            if c in I_YU and c != 'い': out.append(I_YU[c]); rules.append('「%sう」→「%s」（イウ→ユー）' % (c, I_YU[c])); i += 2; continue
            if c in E_YO: out.append(E_YO[c]); rules.append('「%sう」→「%s」（エウ→ヨー）' % (c, E_YO[c])); i += 2; continue
            if c in 'ゃ':                                   # しやう → しょう（拗音）
                pass
        out.append(c); i += 1
    t = ''.join(out)
    # 拗音：き/し/ち…＋「や」＋う → 「ょ」う（例 しやう→しよう→しょう）は語ごとに FIX で
    return t, (rules if t != w else [])

VOW = 'わいうえお'
def distract(hist, ans, mixed=False):
    """まちがいの選択肢を3つ（もとのまま・1か所だけ直す・ちがう音に直す）"""
    cand = []
    def add(x):
        if x and x != ans and x not in cand: cand.append(x)
    add(hist)
    # 1か所だけ直した形／直しすぎた形
    for i, (a, b) in enumerate(zip(hist, ans)) if len(hist) == len(ans) else []:
        if a != b:
            add(ans[:i] + a + ans[i + 1:])                       # そこだけ直していない
            for v in VOW:
                if v != b and b in VOW: add(ans[:i] + v + ans[i + 1:])
    if len(hist) != len(ans):
        # のばす音：途中まで直した形
        half = hist
        for k, v in HA.items():
            half2 = re.sub(r'(?<=.)' + k, v, half)
            if half2 != hist: add(half2)
        for a, o in A_O.items():
            if a + 'う' in ans.replace(o + 'う', a + 'う') and o + 'う' in ans:
                add(ans.replace(o + 'う', a + 'う', 1)); add(ans.replace(o + 'う', o + 'お', 1))
        for k, v in list(I_YU.items()) + list(E_YO.items()):
            if v in ans:
                add(ans.replace(v, k + 'う', 1)); add(ans.replace(v, v[0] + 'ゆう' if 'ゅ' in v else v[0] + 'よう', 1))
    # ちがう音にした形（足りないとき）
    for i, ch in enumerate(ans):
        if len(cand) >= 3: break
        if ch in VOW and i > 0 and (i >= len(hist) or hist[i] != ch):
            for v in VOW:
                if v != ch: add(ans[:i] + v + ans[i + 1:])
    for a, b in (('じ', 'ぢ'), ('ず', 'づ'), ('お', 'を'), ('い', 'ゐ'), ('え', 'ゑ'), ('わ', 'は'), ('う', 'ふ'), ('い', 'ひ'), ('え', 'へ'), ('お', 'ほ')):
        if len(cand) >= 3: break
        if a in ans[1:]: add(ans[0] + ans[1:].replace(a, b, 1))
    return cand[:3]
