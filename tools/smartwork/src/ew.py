"""英語の学校ワーク（e2k・e2m・e1k …）で共通の型と読みこみ。入口は w_e○○.py（from ew import * → load('2k')）。
 型：bt＝be動詞＋形容詞＋that、tt＝think／know that、cj＝接続詞、ej＝英語→日本語の語句、ph＝連語、ex＝自分で文を作る、nt＝ひとことだけ、c1〜c5＝比較
 K(名前, …)＝図が決まっている型、TB(名前, …)＝表の行を自動でえらぶ型（2026-12-25 追加）"""
import re, json, os
import ek, rk
from ek import g, form, cards, stack, phr, line, rest, X, G
H = os.path.dirname(os.path.abspath(__file__))
TTL = {'語句': '必ず覚えたい語句', 'A': 'Ａ 基本を確認する！ ', 'B': 'Ｂ 伝える練習をする！ ', '問題': '問題練習 ', 'テスト': 'まとめテスト ', 'まとめ': '文法のまとめ ', '単語': '単語チェック', '表現': '重要表現', '会話': '会話練習', '作文': '作文練習', 'ドリル': '場面別ドリル', '言いかえ': '日本語パラフレーズ', '読解': '読解のコツ'}
ek.TTL.clear(); ek.TTL.update(TTL)
_R = 'close select sell'.split(); ek.IRR['sell'] = ['sold', 'sold']; ek.VB |= set(_R); ek.PAST.update({ek.ed(v): v for v in _R}); ek.PP.update({ek.pp(v): v for v in _R})
ek.PP.update({x.split('=')[0]: x.split('=')[1] for x in 'baked=bake created=create founded=found checked=check learned=learn respected=respect removed=remove followed=follow'.split()})
# ---------------- 型
ADJ = [('sure', 'きっと～だと思う（確信している）'), ('glad', '～してうれしい'), ('happy', '～してうれしい'), ('sorry', '～してすまなく思う'), ('surprised', '～に驚いている'), ('excited', '～にわくわくしている'), ('sad', '～で悲しい')]
AJ = dict(ADJ); AC = [(j.split('（')[0], e) for e, j in ADJ if e != 'happy']
BTR = re.compile(r"^(?:- )?(.*?(?:'m|’m|'re|’re| am| is| are| was| were)) (sure|glad|happy|sorry|surprised|excited|sad)(?: that)? (.*)$")
def _bt(it):
    s = next(x for x in it['S'] if BTR.match(x['pl'])); m = BTR.match(s['pl']); a = m[2]
    return a, stack(form((m[1], '主語 ＋ be動詞'), (a, AJ[a].split('（')[0], 1), ('that', 'つなぐ言葉', 1), (rest(m[3])[:38], '主語＋動詞の文')), cards(AC, [e for _, e in AC].index('glad' if a == 'happy' else a)))
@g('bt')
def _(it):
    a, f = _bt(it)
    return f'気持ちとその中身は [[be動詞 ＋ {a} ＋ that ＋ 文]] で言う。{a} は「{AJ[a]}」。that のうしろには「主語＋動詞」の文をそのまま続ける。', '気持ち ＋ that ＋ 文', f
TTR = re.compile(r"^(?:- )?(.*?\b(think|know)s?\b)(?: that)? (.*)$"); TJ = {'think': '～だと思う', 'know': '～ということを知っている'}
@g('tt')
def _(it):
    s = it['S'][0]; m = TTR.match(s['pl']); v = m[2]
    return f'[[{v} that ＋ 文]]＝「{TJ[v]}」。that は「～ということ」で、うしろに「主語＋動詞」の文を続ける。', f'{v} ＋ that ＋ 文', stack(form((m[1], 'だれが・どうする'), ('that', '～ということ', 1), (rest(m[3])[:38], '主語＋動詞の文')), cards([(j, f'{e} that ～') for e, j in TJ.items()], int(v == 'know')))
CJ = [('～のとき', 'when'), ('もし～ならば', 'if'), ('～なので・～だから', 'because'), ('～したあとに', 'after'), ('～する前に', 'before'), ('～ということ', 'that')]
@g('cj')
def _(it):
    pl = ' '.join(s['pl'] for s in it['S']); k = next(i for i, (_, e) in enumerate(CJ) if re.search(rf'\b{e}\b', pl, re.I)); c = CJ[k][1]
    m = re.search(rf'\b{c}\b (.*?)(?:[.?,]|$)', pl, re.I)
    return f'文と文をつなぐ言葉。[[{c}]]＝「{CJ[k][0]}」。{c} のうしろには「主語＋動詞」の文が続く。', 'つなぐ言葉をえらぶ', stack(form((c, CJ[k][0], 1), (m[1][:38], '主語＋動詞の文')), cards(CJ, k))
@g('ej')
def _(it):
    s = it['S'][0]
    return f'{s["pl"]}＝{s["A"]}。', 'この単語を覚えよう', f'<div class="vc"><i>🔑</i><div>{line(dict(C=[(s["pl"], "")], pl="", dash=False), ja=False, big=True)}</div><div class="vm">＝ {X(s["A"])}</div></div>'
PH = [('over here', 'こちらに、こちら側に'), ('thanks to ～', '～のおかげで'), ('regardless of ～', '～にかかわらず'), ('such as ～', '～のような'), ('according to ～', '～によれば'), ('more than ～', '～より多くの')]
@g('ph')
def _(it):
    pl = ' '.join(s['pl'] for s in it['S']).lower(); k = next(i for i, (e, _) in enumerate(PH) if e.replace(' ～', '') in pl)
    return '2語でひとまとまりの意味になる言葉（連語）。まとめて覚える。', '連語を覚えよう', phr(PH, [k])
@g('nt')
def _(it): return '', 'ここに注目', None
@g('ex')
def _(it):
    pl = it['S'][0]['pl']
    if 'tell me' in pl:
        w, v = ek._qt(pl); f = stack(form(('Please tell me', '私に教えてください'), (f'{w} to', ek.QT[ek.QI[w]][0].replace('～', '…'), 1), (v, '動詞のもとの形')), cards(ek.QT, ek.QI[w]))
    else: f = _bt(it)[1]
    return '自分で文を作る問題なので、答えは1つではない（上の答えは例）。', '文の形にあてはめて書く', f
# ---------------- 比較（Unit 6）。c1＝-er than、c2＝the -est、c3＝more・most、c4＝better・best、c5＝as ～ as、exc＝自分で文を作る
from ek import ERC, ERN, cmpb, LD
_pl = lambda it: ' '.join(s['pl'] for s in it['S'])
def _c1(it):
    w = re.search(r"\b(\w+er) than\b", _pl(it))[1]; b, k = cmpb(w)
    return f'2つを比べて「～よりも…」は [[比較級（-er）＋ than]]。{b} → [[{w}]]（{ERN("er")[k]}）。', '2つを比べる形（-er than）', stack(form((b, 'もとの形'), '→', (w, '比べる形', 1), ('than', '～よりも', 1)), cards(ERC('er'), k))
def _c2(it):
    pl = _pl(it); w = re.search(r"\bthe (\w+est)\b", pl)[1]; b, k = cmpb(w); io = re.search(rf"{w}(?: \w+)? (in|of) ", pl)
    t = f'「～の中で」は、{"数・all なので of" if io[1] == "of" else "場所・グループなので in"}。' if io else ''
    return f'3つ以上を比べて「いちばん…」は [[the ＋ 最上級（-est）]]。{b} → [[{w}]]（{ERN("est")[k]}）。the を忘れない。{t}', 'いちばん…の形（the -est）', stack(form((b, 'もとの形'), '→', ('the', '忘れない', 1), (w, 'いちばんの形', 1), *([(io[1], '～の中で')] if io else [])), cards(ERC('est'), k))
def _c3(it):
    m = re.search(r"\b(more|most) (\w+)", _pl(it)); k = int(m[1] == 'most'); w = m[2]
    return f'{w} はつづりの長い語なので、-er・-est をつけず、前に [[{"the most" if k else "more"}]] を置く。{w} の形はかえない。', '長い語は more・the most', stack(form(('the most', 'いちばん', 1), (w, '形はかえない')) if k else form(('more', 'もっと', 1), (w, '形はかえない'), ('than', '～よりも')), cards([('2つを比べる', 'more ～ than …'), ('3つ以上でいちばん', 'the most ～')], k))
def _c4(it):
    pl = _pl(it); k = 2 if re.search(r"\bbest\b", pl) else 1; lk = re.search(r"\blikes?\b", pl)
    if not lk: return 'good（よい）・well（じょうずに）は形がかわる。比べる形は [[better]]、いちばんの形は [[the best]]。', 'good・well の変身', cards(LD, k)
    if k == 1: return '「B よりも A が好き」は [[like A better than B]]。好きなほう（A）を like のすぐあとに置く。', '「～よりも…が好き」の順番', stack(form(('like', '好き'), ('A', '好きなほう', 1), ('better than', '～よりも', 1), ('B', '比べる相手')), cards(LD, 1))
    return '「A がいちばん好き」は [[like A the best]]。好きなもの（A）を like のすぐあとに置き、the best はそのうしろ。', '「…がいちばん好き」の順番', stack(form(('like', '好き'), ('A', '好きなもの', 1), ('the best', 'いちばん', 1)), cards(LD, 2))
def _c5(it):
    pl = _pl(it); m = re.search(r"\bas (\w+) as\b", pl); ng = bool(re.search(r"(\bnot\b|n't\b).* as \w+ as\b", pl))
    return f'「…と同じくらい～」は [[as ＋ もとの形 ＋ as]]。2つの as で {m[1]} をはさむ（er や more はつけない）。' + ('否定文にすると「…ほど～ではない」。' if ng else ''), '「同じくらい」の形（as ～ as）', stack(form(('as', '', 1), (m[1], 'もとの形', 1), ('as', '…と', 1)), cards([('…と同じくらい～', 'as ～ as …'), ('…ほど～ではない', 'not as ～ as …')], int(ng)))
BAD = []
def _safe(f, name):
    def h(it):
        try: return f(it)
        except Exception as e:
            BAD.append(f'{name} {_pl(it)[:50]} {type(e).__name__}'); return '', 'ここに注目', None
    return h
for _n, _f in (('c1', _c1), ('c2', _c2), ('c3', _c3), ('c4', _c4), ('c5', _c5)): G[_n] = _safe(_f, _n)
@g('exc')
def _(it):
    pl = _pl(it); f = _c5 if re.search(r"\bas \w+ as\b", pl) else _c3 if re.search(r"\b(more|most) \w+", pl) else _c4 if re.search(r"\b(better|best)\b", pl) else _c2 if re.search(r"\bthe \w+est\b", pl) else _c1
    return '自分の考えを書く問題なので、答えは1つではない（上の答えは例）。', '文の形にあてはめて書く', _safe(f, 'exc')(it)[2]
# ---------------- 図が決まっている型・表の型（2026-12-25）
def K(name, wake, ttl, box, cd=None, on=None):
    """box＝form の箱。cd＝えらぶカード、on＝正規表現の表（上から見て、はじめに合った番号のカードに色）"""
    def h(it):
        pl = _pl(it); f = form(*box)
        if cd:
            k = [j for j, r in enumerate(on or []) if re.search(r, pl)]; f = stack(f, cards(cd, k[:1]))
        return wake, ttl, f
    G[name] = h
def TB(name, ttl, L):
    """L＝[(英語, 日本語, 正規表現)]。文に合う行に色"""
    R = [(a, b) for a, b, _ in L]
    def h(it):
        pl = _pl(it); on = [k for k, x in enumerate(L) if re.search(x[2], pl)]
        if not on: BAD.append(f'{name} 表に合う行がない: {pl[:60]}')
        return ''.join(f'「{L[k][1]}」は [[{L[k][0].rstrip(".")}]]。' for k in on[:3]), ttl, phr(R, on)
    G[name] = h
# 中2：電車・買い物（e2w・e2a）
TB('tr', '電車の案内で使う言い方', [('Could you tell me how to get to ～?', '～への行き方を教えてくださいませんか', r'Could you'), ('Take the ～ Line.', '～線に乗ってください', r'Take the'), ('change trains', '電車を乗りかえる', r'change'), ('Which line should I take?', 'どの路線に乗ればよいですか', r'Which line'), ("It'll take about ～ minutes.", '約～分かかります', r"It'll"), ('It is ～ stops from here.', 'ここから～駅です', r'stops'), ('Shall I ～?', '（私が）～しましょうか', r'Shall')])
TB('shp', '買い物で使う言い方', [('May I help you?', '何かおさがしですか（店員）', r'May'), ("I'm looking for ～.", '～をさがしています', r"I'm looking"), ('How about this one?', 'これはどうですか', r'How\]? ?\[?about'), ('Do you have a smaller size?', 'もっと小さいサイズはありますか', r'(?i)do you have'), ('What color are you looking for?', '何色をおさがしですか', r'color'), ('Can I try this on?', '試着してもよいですか', r'try'), ('How much is it?', 'いくらですか', r'much')])
# ---------------- 読みこみ（元のPDFが2つ以上。□が番号の下にある問題・2列の語句）
def load(k):
    PG = [(f, p) for f, n in json.load(open(f'{H}/e{k}.src.json')) for p in range(1, n + 1)]
    for u in ek.parse(k):
        rk.unit(u['no'], u['t'], [PG[p - 1] for p in range(u['a'], u['b'] + 1)], u['pr'], u['yz'])
        for d in u['D']:
            assert len(d['I']) == len(d['xy']), (u['no'], d['n'], len(d['I']), len(d['xy']))
            rk.D(d['n'], d['p'] - u['a'] + 1, 46, d['y'], d['n'], xr=748, b=next((int(x[2:]) for x in d['fl'] if x.startswith('b=')), None)); rk.U[-1]['D'][-1]['e'] = d
            LB = next((x[2:].split(',') for x in d['fl'] if x.startswith('L=')), None)      # 番号の名前（(1)①,(1)②,(2) など）
            for j, (it, (x, y)) in enumerate(zip(d['I'], d['xy'])):
                nb = [q[0] for q in d['xy'] if abs(q[1] - y) < 12 and q[0] > x + 60]      # 同じ行の右にも問題がある（2列の語句）
                rk.i(LB[j] if LB else '' if len(d['I']) == 1 else rk.MARU[j] if d['n'].startswith(('語句', 'ドリル')) else f'({j + 1})', x, y, 'x', '', xr=min(nb) - 10 if nb else None); rk.U[-1]['D'][-1]['I'][-1]['e'] = it
_yb = ek.ybot
def ybot(u, d, k=None):
    """下はし：横に2つならぶ語句は、次の行の上まで。@ の行に b=数 があれば、大問の下はしはそこ"""
    I = d['I']
    if k is not None:
        nx = [x['y'] for x in I[k + 1:] if x['y'] > I[k]['y'] + 12]
        if nx: return nx[0] - 13
    return d['b'] or _yb(u, d, None if k is None else len(I) - 1)
ek.ybot = ybot
import atexit
def _rep():
    B = list(dict.fromkeys(BAD))
    if B: print('型が合わない', len(B), *B, sep='\n  ')
    import ekana
    if ekana.MISS: print('読みがない', sorted(ekana.MISS))
atexit.register(_rep)
def done():
    if BAD: print('型が合わない', len(BAD), *BAD, sep='\n  ')
    BAD.clear()
__all__ = [n for n in dir() if not n.startswith("__")]
