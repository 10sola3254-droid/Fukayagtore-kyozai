"""英語 学校ワーク（Here We Go! 準拠。三尻中1年＝em1）の解説を組む部品（2026-12-25 先生の指示：解説を作成・発音をのせる）。
 中身は em1.txt＝1行1問（書き方は e1.txt と同じ。ちがう所は下）。組み立て・発音カタカナは ek.py・ekana.py をそのまま使う。
 ・番号の位置は @ の行に書く： @ページ:見出しのy 名前 #型 | x,y x,y …（座標は幅760px。□のまん中）
 ・行の先頭に {(1)①} と書くと、その番号になる（書かなければ (1)(2)…、語句は ①②…）
 ・ひとこと（!）を「（例）」で始めると、答えに（例）が付く（自己表現の問題）
 型：tim（時刻）・way（道案内・How long）・pst／pstq／pstn／dans（過去形）・exc（感嘆文）・be／beq／ben（was・were）・ing／ingq／ingn（進行形）・vo（語句）・x（ひとことだけ）"""
import re, os, json
from html import escape as X
import rk, ek
from rk import D as D_, i as i_, unit, MARU
from ek import g, G, form, cards, flow, stack, phr, toks, cap, rest, sen, line, EDN, EDC, BE, ed, edr
H = os.path.dirname(os.path.abspath(__file__))
# ---------------- 動詞を足す
ek.IRR.update({x.split()[0]: x.split()[1:] for x in 'keep kept kept|catch caught caught|hear heard heard|send sent sent|sit sat sat|stand stood stood|sleep slept slept'.split('|')})
ek.REG += 'bake talk dance climb learn paint join chew promise roar cry'.split()
ek.VB |= set(ek.IRR) | set(ek.REG); ek.PAST.update({ed(v): v for v in ek.VB}); ek.PP.update({ek.pp(v): v for v in ek.VB})
ek.TTL.update({'A': 'A 基本を確認する！ ', 'B': 'B 伝える練習をする！ ', '語句': '必ず覚えたい語句', '大問': '大問 '})
_ttl = ek.ttl
def ttl(n):
    for a, b in ek.TTL.items():
        if n.startswith(a): return b + (n[len(a):] if a != '語句' else '')
    return n
ek.ttl = ttl
# ---------------- 読みこみ（ek.parse と同じ。位置・番号・（例）を足した）
def spread(x):
    """[a / b] → [a] / [b]：区切りをまたぐ答えも、全部を赤・空らんにする"""
    e, j = x.split(' = ', 1); return re.sub(r'\[[^\]]*\]', lambda m: m[0].replace(' / ', '] / ['), e) + ' = ' + j
def parse(k):
    U = []; d = None
    for l in open(f'{H}/e{k}.txt', encoding='utf-8'):
        l = l.rstrip('\n')
        if not l or l[0] == '#': continue
        if l.startswith('=='):
            n, t, p, r, y = l[3:].split('|', 4); a, b = map(int, r.split('-')); U.append(dict(no=n, t=t, pr=p, a=a, b=b, yz=y.replace('\\n', '\n'), D=[])); continue
        if l[0] == '@':
            m = re.match(r'@(\d+):(\d+) (\S+) #(\w+)(.*?) \| (.*)', l); xy = [tuple(float(v) for v in q.split(',')) for q in m[6].split()]
            d = dict(p=int(m[1]), y=int(m[2]), n=m[3], ty=m[4], fl=m[5].split(), I=[], P=[], xy=xy); U[-1]['D'].append(d); continue
        lab = None; m = re.match(r'\{(.+?)\} ', l)
        if m: lab = m[1]; l = l[m.end():]
        ty = d['ty']; m = re.search(r' #(\w+)', l); note = ''
        if ' !' in l: l, note = l.split(' !', 1); m2 = re.search(r' #(\w+)$', note); m = m or m2; note = re.sub(r' #\w+$', '', note)
        if m: ty = m[1]; l = re.sub(r' #\w+', '', l)
        rei = note.startswith('（例）'); note = re.sub(r'^（例）。?', '', note)
        d['I'].append(dict(S=[sen(spread(x)) for x in l.split(' // ')], ty=ty, note=note, ja=None, lab=lab, rei=rei))
    for u in U:
        for d in u['D']: assert len(d['I']) == len(d['xy']), (u['no'], d['n'], len(d['I']), len(d['xy']))
    return U
def load(k, SRC):
    """SRC＝[(PDF, ページ)…]（em1.src.json）。@ のページはこの表の番号"""
    for u in parse(k):
        unit(u['no'], u['t'], [tuple(SRC[p - 1]) for p in range(u['a'], u['b'] + 1)], u['pr'], u['yz'])
        for d in u['D']:
            D_(d['n'], d['p'] - u['a'] + 1, 46, d['y'], d['n'], xr=748); rk.U[-1]['D'][-1]['e'] = d
            for j, (it, (x, y)) in enumerate(zip(d['I'], d['xy'])):
                lab = it['lab'] or ('' if len(d['I']) == 1 else MARU[j] if d['n'] == '語句' else f'({j + 1})')
                nx = [q for q in d['xy'] if abs(q[1] - y) < 9 and q[0] > x + 60]      # 同じ行の右にも問題がある（語句の2列）→ 切り抜きはその手前まで
                if d['n'][0] == 'B' and not re.search('[①-⑳]', lab): y -= 15      # B の問題は、番号の下に□がある → 番号の高さに合わせる
                i_(lab, x, y, 'x', '', xr=min(q[0] for q in nx) - 16 if nx else None, b=y + 20 if d['n'] == '語句' else None); rk.U[-1]['D'][-1]['I'][-1]['e'] = it
_info, _ans = ek.info, ek.ans
def info(it):
    w, t, f = _info(it)
    if it.get('rei'): w += '（答えは例。自分で考えた文でもよい）'
    return w, t, f
def ans(it): return ('（例）' if it.get('rei') else '') + _ans(it)
ek.info, ek.ans = info, ans
# ---------------- 共通
def main(it): return next((s for s in it['S'] if s['parts']), it['S'][0])
def _bew(sj, b):
    s = sj.lower(); b = b.lower()
    if s in ('i', 'you', 'it'): return f'主語が {sj if s != "i" else "I"} なので [[{b}]]'
    return f'主語の {sj} は{"2人（2つ）以上" if b in ("are", "were") else "1人・1つ"}なので [[{b}]]'
BEC = [('I', 'am'), ('you・2人（2つ）以上', 'are'), ('1人・1つ（I・you 以外）', 'is')]
def becards(b): b = b.lower(); return cards(BEC, ('am', 'are', 'is').index(b)) if b in ('am', 'are', 'is') else cards(BE, int(b == 'were'))
YN = lambda s: s['pl'].startswith(('Yes', 'No'))
# ---------------- ひとことだけ
@g('x')
def _(it): return (it['note'] or 'ここがポイント') + ('' if it['note'].endswith('。') else '。'), 'ここがポイント', None
# ---------------- 語句
BR = re.compile(r'\[([^\]]+)\]')
EMO = dict(x.split('=') for x in '''museum=🏛️ corner=↪️ street=🛣️ left=⬅️ long=📏 straight=⬆️ along=🏞️ get=🚉 foot=🚶 volunteer=🙋 shopping=🛍️ house=🏠 buy=👜 temple=⛩️ clean=🧹 take=🎉 How=👋 tell=🗣️ traditional=👘 drink=🥛 interesting=📖 bad=😢 By=💬 Because=💡 wish=🌠 lucky=🍀 drank=🥤 secret=🤫 still=😊 soon=⏩ photo=📷 fever=🤒 Sorry=😢 present=🎁 wonderful=✨ delicious=😋 people=👥 exciting=🤩 this=📅 Thank=🙏 first=🥇 I=🙏 kitchen=🍳 stand=🧍 we're=👫 album=📔 Everything=🌈 See=👋 How's=👍 Get=🎒 That's=⭕ message=✉️ decorate=🎀 pretty=👜 far=👍 put=📌 tonight=🌙 surprise=🎉 program=📻 story=📕 inside=📦 last=📅 no=🤷 so=🙏 bus=🚌 number=🔢 o'clock=🕒 Bye=👋 fun=⚽ trip=✈️ Excuse=🙇 welcome=😊 sunrise=🌅 custom=🎎 Eve=🎍'''.split())
@g('vo')
def _(it):
    s = main(it); em = next((EMO[x] for x in [w for p in s['parts'] for w in p.split()] + s['pl'].split() if x in EMO), '🔑')
    if s['jaA']:      # 英語 → 日本語
        return f'{rest(s["pl"])} は「[[{s["A"]}]]」という意味。', 'この言葉を覚えよう', f'<div class="vc"><i>{em}</i><div>{line(dict(C=[(s["pl"], "")], pl="", dash=False), ja=False, big=True)}</div><b class="vm">＝ {X(s["A"])}</b></div>'
    C = [(e, j) for e, j in s['C'] if '[' in e] or s['C']
    w = '、'.join(f'「{j.rstrip("。")}」は {BR.sub(lambda m: "[[" + m[1] + "]]", e).rstrip(".,!")}' for e, j in C) + '。'
    return w, 'この言葉を覚えよう', f'<div class="vc"><i>{em}</i><div>{line(dict(C=C, pl="", dash=False), big=True)}</div></div>'
# ---------------- Daily Life 4：道案内・How long
WAY = [('How can I get to ～?', '～へはどうやって行けばいいですか'), ('How do you ～?', 'あなたはどうやって～しますか（方法・手段）'), ('How long does it take (to ～)?', '（～まで）どれぐらい時間がかかりますか'), ('It takes ～ minutes.', '～分かかります（主語は it、動詞は takes）'),
       ('Go straight.', 'まっすぐ行ってください'), ('Turn right（left） at ～.', '～を右（左）に曲がってください'), ('on foot ／ by bus', '徒歩で ／ バスで（by のあとに a・the はつけない）')]
WAYJ = ['～へはどうやって行けばいいですか', 'あなたはどうやって～しますか', '（～まで）どれぐらい時間がかかりますか', '～分かかります', 'まっすぐ行ってください', '～を右（左）に曲がってください']
def _way(p):
    o = set()
    for k, r in enumerate((r'How can', r'How do\b', r'How long', r'\b[Tt]akes?\b.*minutes|^It takes', r'straight', r'[Tt]urn', r'on foot|by (bus|bicycle|bike|train|car)')):
        if re.search(r, p): o.add(k)
    if 'How long' in p: o.discard(3)
    if 'minutes' in p and 'How' not in p: o.add(3)
    return o
@g('way')
def _(it):
    on = sorted(set().union(*(_way(s['pl']) for s in it['S'])))
    if not on: return G['x'](it)
    w = ''.join(f'「{WAYJ[k]}」は [[{WAY[k][0].rstrip(".")}]]。' for k in on if k < 6)
    if 6 in on: w += '乗り物・手段は [[by ＋ 乗り物]]（by bus）、「徒歩で」だけは [[on foot]]。'
    if any(s['pl'].startswith('How long') for s in it['S']): w += 'How（どうやって）と How long（どれぐらいの時間）を区別する。'
    return w, '道案内・時間のたずね方', phr(WAY, on)
# ---------------- Daily Life 3：時刻
TIMC = [('何時に～しますか', 'What time do ～?', '答え：at ＋ 時刻'), ('今、何時ですか', 'What time is it?', '答え：It is ＋ 時刻')]
@g('tim')
def _(it):
    s = main(it)['pl']; m = re.match(r"What time (do|does) (the next \w+|\w+) (\w+)\b(?: |\?|$)", re.sub(r'\bget up\b', 'get', s))
    if m:
        d, sj, v = m.groups(); v = 'get up' if 'get up' in s else v
        return (f'「何時に～しますか」は [[What time]] を最初に置き、次は疑問文の順番で [[{d} ＋ 主語 ＋ 動詞のもとの形]]。主語{"が you なので" if sj == "you" else f"の {sj} は1人・1つなので"} [[{d}]]。' + (f'does があるので、動詞に s はつけない（{v}）。' if d == 'does' else ''), '「何時に～しますか」の順番',
                stack(form(('What time', '何時に', 1), (d, '', 1), (sj, 'だれが・何が'), (v, 'もとの形')), cards(TIMC, 0)))
    m = re.search(r"\bat (seven|ten|11:30)", s)
    if m:
        return f'「～時に」は [[at ＋ 時刻]]。文の最後に [[at {m[1]}]] を置く。', '「～時に」は at', stack(form((rest(s.split(' at ')[0]), '～する'), ('at', '～に', 1), (m[1], '時刻', 1)), cards(TIMC, 0))
    if s.startswith('What time is it'):
        pl = re.search(r'in \w+', s)
        return '「（今）何時ですか」は [[What time is it?]]。時刻を言うときの主語は [[it]]（「それは」と訳さない）。' + (f'場所（{pl[0]}）は it のうしろに置く。' if pl else ''), '「何時ですか」の形', stack(form(('What time', '何時', 1), ('is', '', 1), ('it', '時刻の主語', 1), *([(pl[0], '場所')] if pl else [])), cards(TIMC, 1))
    m = re.match(r"(It's|It is) (.*?)(?: (a\.m\.))?(?: (in \w+))?(?: now)?\.?$", s)
    return f'「～時です」は [[It is ＋ 時刻]]（短い形は It’s）。主語は [[it]]（「それは」と訳さない）。' + ('「午前」の a.m. は時刻のすぐうしろに置く。' if m[3] else '') + (f'場所（{m[4]}）はそのあと。' if m[4] else ''), '時刻の答え方', stack(form((m[1], '時刻の主語 it', 1), (m[2], '時刻', 1), *([(m[3], '午前')] if m[3] else []), *([(m[4], '場所')] if m[4] else [])), cards(TIMC, 1))
# ---------------- Unit 7：過去形
TM = r"(yesterday morning|yesterday|last \w+|this morning|this summer|this winter|today|in December)"
def _pw(it):
    for s in sorted(it['S'], key=lambda s: not s['parts']):
        L = [x for p in s['parts'] for x in toks(p)] + toks(s['pl'])
        for x in L:
            if x in ek.PAST and x not in ('read', 'put'): return s, x, ek.PAST[x]
@g('pst')
def _(it):
    s, w, v = _pw(it); k = edr(v); tm = re.search(TM, s['pl']); tj = next((j for e, j in s['C'] if tm and tm[1].split()[0] in e), '').strip('[]')
    t = (f'{tm[1]}（{tj}）は、もう終わった[[過去]]のこと。' if tm else '「～しました」は、終わった[[過去]]のこと。') + f'だから動詞を過去形にする。{v} → [[{w}]]（{EDN[k]}）。過去形は、主語が何でも同じ形。'
    return t, f'{v} を過去形にする', stack(form((v, 'いま'), '→', (w, '過去', 1)), cards(EDC, k))
def _dq(p):
    m = re.match(r"(?:(What|Where|When|How) did|Did) (.*)", p); w = m[2].split(); k = next(j for j, x in enumerate(w) if j > 0 and re.sub(r'\W', '', x) in ek.VB)
    return m[1], ' '.join(w[:k]), re.sub(r'\W', '', w[k])
@g('pstq')
def _(it):
    q = next(s for s in it['S'] if re.match(r"(?:(What|Where|When|How) did|Did) ", s['pl'])); wh, sj, v = _dq(q['pl']); a = next((s for s in it['S'] if YN(s)), None)
    t = f'「～しましたか」とたずねるときは、主語の前に [[Did]] を置く。did が「過去」を表すので、動詞は[[もとの形]]の {v}（{ed(v)} にしない）。'
    if wh: t = f'「{ek.WH[wh]}」とたずねるので、[[{wh}]] を最初に置く。次は [[did ＋ 主語 ＋ 動詞のもとの形]]。{ed(v)} ではなく [[{v}]]。'
    f = flow(('ふつうの文', f'{cap(sj)} [{ed(v)}] ～.'), ('疑問文', f'[{wh + " did" if wh else "Did"}] {sj} [{v}] ～?'))
    if a:
        y = a['pl'].startswith('Yes'); p = re.match(r'\w+, (\w+)', a['pl'])[1]
        t += f'Did ～? には [[did]] を使って答える。{ek.pron(sj, p)}。「{"はい" if y else "いいえ"}」なので [[{rest(a["pl"])}]]{"" if y else "（didn’t ＝ did not）"}。'
        f = stack(f, cards([('はい', f'Yes, {p} did.'), ('いいえ', f"No, {p} didn't.")], 0 if y else 1))
    return t, '過去の疑問文', f
@g('pstn')
def _(it):
    s = main(it)['pl']; m = re.match(r"(.*?)\b(did not|didn't) (\w+)", s); sj, d, v = m[1].strip(), m[2], m[3]
    return (f'「～しませんでした」は、動詞の前に [[{d}]] を置く。did が「過去」を表すので、動詞は[[もとの形]]の {v}{"" if ed(v) == v else "（" + ed(v) + " にしない）"}。主語が何でも {d} は同じ。', '過去の否定文', flow(('した', f'{sj} [{ed(v)}] ～.'), ('しなかった', f'{sj} [{d} {v}] ～.')))
@g('dans')
def _(it):
    a = main(it)['pl']; y = a.startswith('Yes'); p = re.match(r'\w+, (\w+)', a)[1]
    return f'Did ～? とたずねられたら、[[did]] を使って答える。「{"はい" if y else "いいえ"}」は [[{rest(a)}]]{"" if y else "（didn’t ＝ did not の短い形）"}。', 'Did ～? への答え方', cards([('はい', f'Yes, {p} did.'), ('いいえ', f"No, {p} didn't.")], 0 if y else 1)
# ---------------- 感嘆文
PERSON = set('student player boy girl teacher man woman singer friend'.split())
@g('exc')
def _(it):
    p = rest(main(it)['pl']); L = [('様子を表す単語だけ', 'How ～!', 'How cute!'), ('様子 ＋ もの・人', 'What a ～!', 'What a cute dog!')]
    if p.startswith('How'):
        a = p.split()[1]
        return f'「なんて～なんだ！」の文。うしろが、様子を表す単語（{a}）だけなので [[How]] を使う。最後は「!」。', 'How ～! の形', stack(form(('How', 'なんて', 1), (a, '様子を表す単語')), cards(L, 0))
    w = p.split()[1:]; art = w[0] if w[0] in ('a', 'an') else ''; w = w[1:] if art else w; a, n = w[0], ' '.join(w[1:])
    return (f'「なんて～な…なんだ！」の文。うしろに、もの・人を表す単語（{n}）があるので [[What]] を使う。順番は [[What ＋ a ＋ 様子を表す単語 ＋ もの・人]]。{n.split()[-1]} は{"1人" if n.split()[-1] in PERSON else "1つ"}なので [[{art or "a"}]] を忘れない。', 'What a ～! の形',
            stack(form(('What', 'なんて', 1), (art or 'a', '1つの', 1), (a, '様子を表す単語'), (n, 'もの・人')), cards(L, 1)))
# ---------------- was・were
def _bq(p):
    m = re.match(r"(Was|Were|Is|Are|Am) ((?:your|his|her|my|the|this|that) \w+|\w+ and \w+|\w+)", p); return m[1], m[2]
@g('be')
def _(it):
    s = main(it)['pl']; m = re.match(r"(.*?) (was|were) (.*)", s); sj, w, r = m.groups()
    it_ = '天気を言うときの主語は It。' if sj == 'It' else ''
    return f'「～でした・～にいました」は、be動詞を過去形にする。am・is → [[was]]、are → [[were]]。{it_}{_bew(sj, w)}。', 'be動詞の過去形', stack(flow(('いま', f'{sj} [{"am" if sj == "I" else "is" if w == "was" else "are"}] ～.'), ('過去', f'{sj} [{w}] ～.')), cards(BE, int(w == 'were')))
@g('ben')
def _(it):
    s = main(it)['pl']; m = re.match(r"(.*?) (was|were|wasn't|weren't)( not)?\b", s); sj, w = m[1], m[2]; b = w[:3] if w.startswith('was') else 'were'; sh = "n't" in w
    return (f'「～ではありませんでした・～にいませんでした」は、[[{b}]] のうしろに [[not]] を置く。{_bew(sj, b)}。' + (f'短い形は {b} not → [[{w}]]。' if sh else f'{b} not は {b}n’t と短くできる。'), 'be動詞の過去形 ＋ not',
            stack(form((sj, '主語'), (w if sh else b, '過去のbe動詞' + ('＋not' if sh else ''), 1), *([] if sh else [('not', '～ない', 1)])), cards(BE, int(b == 'were'))))
@g('beq')
def _(it):
    q = next(s for s in it['S'] if re.match(r"(Was|Were) ", s['pl'])); w, sj = _bq(q['pl']); a = next((s for s in it['S'] if YN(s)), None)
    t = f'be動詞の疑問文は、[[{w}]] を主語の前（文の最初）に出すだけ。{_bew(sj, w)}。Did は使わない。'
    f = stack(flow(('ふつうの文', f'{cap(sj)} [{w.lower()}] ～.'), ('疑問文', f'[{w}] {sj} ～?')), cards(BE, int(w == 'Were')))
    if a:
        p = re.match(r'\w+, (\w+)', a['pl'])[1]; ab = re.search(r"(wasn't|weren't|was|were)", a['pl'])[1]
        t += f'答えるときも was／were を使う。{ek.pron(sj, p)}{"。I に合わせて were → [[was]]" if sj == "you" and p == "I" else ""}。' + (f'「いいえ」で空らんが1つなので、短い形の [[{ab}]]。' if "n't" in ab else '')
    return t, 'was・were を前に出す', f
# ---------------- 進行形
NOING = set('morning evening something everything anything nothing thing during interesting exciting king sing bring spring ring wedding building ceiling'.split())
INGB = dict(x.split('=') for x in 'using=use having=have making=make dancing=dance practicing=practice taking=take baking=bake decorating=decorate writing=write coming=come running=run swimming=swim shopping=shop putting=put sitting=sit getting=get'.split())
INGC = [('ふつう', '＋ ing', 'play → playing'), ('e で終わる', 'e をとって ing', 'use → using'), ('最後から2番目が a・i・u・e・o', '最後の字を重ねて ing', 'run → running')]
def _ingr(v):
    b = INGB.get(v, v[:-3]); k = 0 if b + 'ing' == v else 1 if b.endswith('e') else 2
    return b, k, ['そのまま ing をつける', 'e をとって ing をつける', f'最後から2番目の文字が {b[-2]}（a・i・u・e・o）なので、最後の {b[-1]} を重ねて ing'][k]
CT = {"'m": 'am', "'re": 'are', "'s": 'is'}
def _prog(p):
    """ふつうの文・否定文 → (主語, be動詞, 見えている形, not, ing形)"""
    q = p.replace('’', "'"); w = q.split(); k = next(j for j, x in enumerate(w) if re.sub(r'\W', '', x).endswith('ing') and re.sub(r'\W', '', x).lower() not in NOING and j > 0); v = re.sub(r'\W', '', w[k]); j = k - 1; neg = False
    if w[j] == 'not': neg = True; j -= 1
    b = w[j]; m = re.match(r"(.+)('m|'re|'s)$", b)
    if b.endswith("n't"): return ' '.join(w[:j]), b[:-3], b, True, v
    if m: return m[1], CT[m[2]], b, neg, v
    return ' '.join(w[:j]), b, b, neg, v
def _progq(p):
    q = re.sub(r"^[A-Z]\w+, ", '', p.replace('’', "'")); m = re.match(r"(?i)(?:(what|where)\s+)?(am|are|is|was|were)\s+(.+?)\s+(\w+ing)\b", q); return m.groups()
@g('ing')
def _(it):
    s = main(it)['pl']; sj, b, sh, neg, v = _prog(s); base, k, rule = _ingr(v); past = b in ('was', 'were')
    hd = '「（そのとき）～していました」は [[was／were ＋ 動詞の ing 形]]' if past else '「（今）～しています」は [[be動詞（am・are・is）＋ 動詞の ing 形]]'
    ct = f'{sh} は {sj} {b} の短い形。' if sh != b else ''
    return (f'{hd}。{ct}{_bew(sj, b)}。{base} → [[{v}]]（{rule}）。', '「～していました」の形' if past else '「～しています」の形',
            stack(form((sj, 'だれが'), (b, 'be動詞', 1), (v, '～している', 1)), becards(b), cards(INGC, k)))
@g('ingn')
def _(it):
    s = main(it)['pl']; sj, b, sh, neg, v = _prog(s); past = b in ('was', 'were')
    return (f'「～してい{"ませんでした" if past else "ません"}」は、be動詞（{b}）のうしろに [[not]] を置く。{_bew(sj, b)}。' + (f'短い形は {b} not → [[{sh}]]。' if "n't" in sh else '') + f'{v} はそのまま。', 'be動詞 ＋ not ＋ ing 形',
            stack(flow(('ふつうの文', f'{sj} [{b}] {v} ～.'), ('否定文', f'{sj} [{sh if "n" + chr(39) + "t" in sh else b + " not"}] {v} ～.')), becards(b)))
@g('ingq')
def _(it):
    q = next(s for s in it['S'] if s['pl'].rstrip().endswith('?')); wh, b, sj, v = _progq(q['pl']); past = b.lower() in ('was', 'were'); a = next((s for s in it['S'] if YN(s)), None); o = next((s for s in it['S'] if not s['pl'].rstrip().endswith('?') and not YN(s)), None)
    B = b if not wh else b.lower(); whj = {'what': '何を', 'where': 'どこで'}.get((wh or '').lower())
    if wh: t = f'「{whj}」とたずねるので [[{cap(wh)}]] が最初。次は疑問文の順番で [[{B} ＋ 主語 ＋ {v}]]。{_bew(sj, b)}。'
    else: t = f'「～してい{"たのですか" if past else "るところですか"}」とたずねるときは、be動詞の [[{cap(b)}]] を主語の前に出す。{_bew(sj, b)}。{v}（ing 形）はそのまま。Do・Does・Did は使わない。'
    f = flow(('ふつうの文', f'{cap(sj)} [{b.lower()}] {v} ～.'), ('疑問文', f'[{cap(wh) + " " if wh else ""}{B}] {sj} {v} ～?'))
    if a:
        p = re.match(r'\w+, (\w+)', a['pl'])[1]; t += f'答えるときも be動詞を使う。{ek.pron(sj, p)}。答えは [[{rest(a["pl"])}]]。'
    if o and wh:
        _, b2, sh2, _, v2 = _prog(o['pl']); t += f'答えるときは Yes／No ではなく、していることを [[{sh2 if sh2 != b2 else b2} ＋ {v2}]] で言う。'
    elif o:
        _, b2, sh2, _, v2 = _prog(o['pl']); t += f'そのあとに、していることを {v2}（ing 形）で言う。'
    return t, 'be動詞を前に出す', stack(f, becards(b))
