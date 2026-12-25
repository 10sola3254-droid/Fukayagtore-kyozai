"""英語スマートワークの解説を組む部品（2026-12-23 先生の指示）。
 中身は e1.txt（中1）・e2.txt（中2）＝1行1問（書き方は e1.txt の先頭）。番号の位置は e1.pos.json（eigo_box.py が□をさがして作る）。
 わけ・図は「#型」ごとに自動（下の G）。主語・動詞の形は答えの文から読む。発音カタカナは ekana.py。"""
import re, os, json
from html import escape as X
import rk
from rk import D as D_, i as i_, unit, crop, badge, km, lns, HM
from lib import T, MODE, SECS
from ekana import kana
H = os.path.dirname(os.path.abspath(__file__))
# ================ 読みこみ
def parse(k):
    U = []; d = None; pos = json.load(open(f'{H}/e{k}.pos.json'))
    for l in open(f'{H}/e{k}.txt', encoding='utf-8'):
        l = l.rstrip('\n')
        if not l or l[0] == '#': continue
        if l.startswith('=='):
            n, t, p, r, y = l[3:].split('|', 4); a, b = map(int, r.split('-')); U.append(dict(no=n, t=t, pr=p, a=a, b=b, yz=y.replace('\\n', '\n'), D=[])); continue
        if l[0] == '@':
            m = re.match(r'@(\d+):(\d+) (\S+) #(\w+)(.*)', l); d = dict(p=int(m[1]), y=int(m[2]), n=m[3], ty=m[4], fl=m[5].split(), I=[], P=[], xy=pos[f'{m[1]}:{m[2]}']); U[-1]['D'].append(d); continue
        if l.startswith('P '): d['P'].append(sen(l[2:])); continue
        if l[0] == '>': a, w = l[1:].split(' | ', 1); d['I'].append(dict(ja=a, w=w, ty=d['ty'], S=[], note='')); continue
        ty = d['ty']; m = re.search(r' #(\w+)', l)
        note = ''
        if ' !' in l: l, note = l.split(' !', 1); m2 = re.search(r' #(\w+)$', note); m = m or m2; note = re.sub(r' #\w+$', '', note)
        if m: ty = m[1]; l = re.sub(r' #\w+', '', l)
        d['I'].append(dict(S=[sen(x) for x in l.split(' // ')], ty=ty, note=note, ja=None))
    return U
def sen(s):
    s = s.strip(); dash = s.startswith('- '); s = s[2:] if dash else s; e, j = s.split(' = ', 1); C = list(zip(e.split(' / '), j.split(' / ')))
    pl = re.sub(r'[\[\]]', '', e.replace(' / ', ' ')); parts = []
    for a, b in re.findall(r'\[([^\]]*)\]([^\[]*)', e.replace(' / ', ' ')): parts.append((a, b))
    an = []
    for a, b in parts:
        an.append(a)
        if b.strip(' '): an.append('…')
    while an and an[-1] == '…': an.pop()
    A = re.sub(r' … ', ' … ', ' '.join(an)); ja = re.findall(r'\[([^\]]*)\]', j)
    return dict(dash=dash, C=C, pl=pl, A=A or (ja[0] if ja else ''), parts=[a for a, _ in parts], jaA=bool(ja))
# ================ 英文（1語ずつカタカナ）＋区切りの下に日本語
SPW = {'13.5': 'サーティーンポイントファイヴ', '1,300': 'ワンサウザンドスリーハンドレッド', '$3': 'スリーダラーズ', '1st': 'ファースト', '2nd': 'セカンド', '3rd': 'サード', '7th': 'セヴンス', '15th': 'フィフティーンス', '10th': 'テンス', '20th': 'トゥエンティイス', '25th': 'トゥエンティフィフス', '$10': 'テンダラーズ', '$15': 'フィフティーンダラーズ', 'a.m.': 'エイエム', 'p.m.': 'ピーエム', 'u.k.': 'ユーケイ', 'mt.': 'マウント', '&': ''}
RDP = re.compile(r"(mother (?:\[?did not )?read (?:the newspaper|this book)|Jun read it|^I read a book / about|^I read a book about)")
def _kw(w, nx, red):
    lw = w.lower().strip('“”"\',!?()'); lw = lw if lw in SPW else lw.rstrip('.,')
    if lw in SPW: return SPW[lw]
    if lw == 'read' and red: return 'レッド'
    n = re.sub(r'[^a-z]', '', nx.lower())
    if lw == 'the' and n[:1] in tuple('aeiou') and not n.startswith(('uni', 'use', 'one', 'u.k')) : return 'ズィ'
    return '・'.join(filter(None, (kana(x) for x in re.findall(r"[A-Za-z]+(?:['’][A-Za-z]+)*|\d[\d:,]*s?|\d+", w))))
def words(en, blank=False, red=False):
    """[ ] の中は赤（blank＝空らん）"""
    o = []; on = False; L = en.split(' ')
    for k, w in enumerate(L):
        if '[' in w: on = True
        c = re.sub(r'[\[\]]', '', w); nx = re.sub(r'[\[\]]', '', L[k + 1]) if k + 1 < len(L) else ''
        if re.sub(r'[\W_]', '', c):
            m = re.match(r"^(.*?)([.?!,]*)$", c)
            if on and blank: o.append(f'<span class="w bl"><small>&nbsp;</small><b><u>{"&nbsp;" * max(5, int(len(m[1]) * 1.7))}</u>{m[2]}</b></span>')
            else: o.append(f'<span class="w{" a" if on else ""}"><small>{_kw(c, nx, red)}</small><b>{X(c)}</b></span>')
        else: o.append(f'<span class="w"><small>&nbsp;</small><b>{X(c)}</b></span>')
        if ']' in w: on = False
    return ''.join(o)
JA = lambda s: T(re.sub(r'\[([^\]]+)\]', r'[[\1]]', X(s)))
TIME = re.compile(r'(毎|今日|今朝|今、|^今|昨日|明日|先週|先月|昨年|今年|今晩|以前|正午|時に|時間|曜日|日曜|週末|夏|冬|朝|夜|いつ|そのとき|まもなく|すぐに|ときどき|最近|永遠)')
def col(j, k):
    if TIME.search(j) and len(j) < 14: return 'p'
    if re.search(r'(は|が|も)$', j) and k < 2: return 's'
    if re.search(r'(です|ます|した|せん|たい|である|だ|でしょう|ください|きだ|見える|ある|しい|いる|ない)$', j) or re.search(r'(ですか|ますか|たか)$', j): return 'v'
    if re.search(r'(を|に|が)$', j): return 'o'
    return 'x'
def line(s, blank=False, big=False, ja=True):
    red = bool(RDP.search(s['pl'])); o = []
    for k, (e, j) in enumerate(s['C']):
        nx = s['C'][k + 1][0].split(' ')[0] if k + 1 < len(s['C']) else ''
        o.append(f'<span class="ch k{col(j, k)}"><span class="wl">{words(e, blank, red)}</span>' + (f'<span class="cj">{JA(re.sub(r"[[][^]]+[]]", "［　　？　　］", j) if blank else j)}</span>' if ja else '') + '</span>')
    return f'<div class="es{" big" if big else ""}">{"<i class=ds>―</i>" if s["dash"] else ""}' + '<i class="sl">/</i>'.join(o) + '</div>'
# ================ 図の部品
def form(*b):
    """箱を ＋ でつなぐ。b＝(英語, 下の説明[, 赤]) か '→'"""
    o = []
    for x in b:
        if isinstance(x, str): o.append(f'<i class="pl">{x}</i>'); continue
        if o and not o[-1].startswith('<i'): o.append('<i class="pl">＋</i>')
        o.append(f'<div class="bx{" h" if len(x) > 2 and x[2] else ""}"><b>{X(x[0])}</b><small>{x[1]}</small></div>')
    return f'<div class="fx">{"".join(o)}</div>'
def cards(L, on):
    """どれをえらぶ？ L＝[(上, 英語[, 下])]。on＝えらぶ番号"""
    on = on if isinstance(on, (list, tuple, set)) else [on]
    return '<div class="cs">' + ''.join(f'<div class="{"on" if k in on else ""}"><small>{x[0]}</small><b>{x[1]}</b>{f"<small>{x[2]}</small>" if len(x) > 2 else ""}</div>' for k, x in enumerate(L)) + '</div>'
def flow(*r):
    """書きかえ：上の文 → 下の文（[ ] が赤）"""
    f = lambda s: re.sub(r'\[([^\]]+)\]', r'<b class="r">\1</b>', X(s))
    return '<div class="fw">' + '<i>↓</i>'.join(f'<div><small>{a}</small><span>{f(b)}</span></div>' for a, b in r) + '</div>'
def bars(L, kind):
    """くらべる図。L＝[(名前, 長さ, 印)]"""
    return f'<div class="br"><small class="bt">{kind}</small>' + ''.join(f'<div><span>{X(n)}</span><i style="width:{w}px" class="{c}"></i>{f"<b>{m}</b>" if m else ""}</div>' for n, w, c, m in L) + '</div>'
stack = lambda *a: '<div class="sk">' + ''.join(a) + '</div>'
def phr(L, on): return '<table class="ph" data-wide>' + ''.join(f'<tr class="{"on" if k in on else ""}"><td>{X(a)}</td><td>{b}</td></tr>' for k, (a, b) in enumerate(L)) + '</table>'
# ================ 動詞・形容詞の表
IRR = {x.split()[0]: x.split()[1:] for x in '''go went gone|see saw seen|meet met met|eat ate eaten|write wrote written|buy bought bought|come came come|do did done|get got got|have had had|read read read|say said said|spend spent spent|make made made|win won won|run ran run|take took taken|find found found|know knew known|build built built|leave left left|think thought thought|give gave given|tell told told|speak spoke spoken|sing sang sung|swim swam swum|drink drank drunk|teach taught taught|become became become|put put put|bring brought brought|feel felt felt|draw drew drawn'''.split('|')}
REG = 'play help open visit watch study enjoy practice cook stay travel borrow walk use try work want clean turn look need love wash park decide carry like select thank collect call save cover list protect finish adjust listen start show live'.split()
def ed(v): return IRR[v][0] if v in IRR else v + 'd' if v[-1] == 'e' else v[:-1] + 'ied' if v[-1] == 'y' and v[-2] not in 'aeiou' else v + 'ed'
def pp(v): return IRR[v][1] if v in IRR else ed(v)
VB = set(IRR) | set(REG); PAST = {ed(v): v for v in VB}; PP = {pp(v): v for v in VB}
def es(v): return {'have': 'has', 'do': 'does', 'go': 'goes'}.get(v) or (v[:-1] + 'ies' if v[-1] == 'y' and v[-2] not in 'aeiou' else v + 'es' if v.endswith(('ch', 'sh', 's', 'x')) else v + 's')
def edr(v): return 3 if v in IRR else 1 if v[-1] == 'e' else 2 if v[-1] == 'y' and v[-2] not in 'aeiou' else 0
EDN = ['ed をつける', 'e で終わるので d だけつける', 'y を i にかえて ed', '形がかわる動詞。このまま覚える']
EDC = [('ふつう', '＋ ed', 'play → played'), ('e で終わる', '＋ d', 'use → used'), ('最後が y', 'y → ied', 'study → studied'), ('形がかわる', '覚える', 'go → went')]
def cmpb(w):
    """newer → (new, 規則の番号)"""
    s = w[:-2] if w.endswith('er') else w[:-3]
    if s.endswith('i'): return s[:-1] + 'y', 2
    if len(s) > 3 and s[-1] == s[-2] and s[-1] in 'gt': return s[:-1], 3
    if s in ('larg', 'nic', 'brav', 'cut'): return s + 'e', 1
    return s, 0
ERC = lambda e: [('ふつう', f'＋ {e}', f'new{e}'), ('e で終わる', f'＋ {e[1:]}', f'large{e[1:]}'), ('最後が y', f'y → i{e}', f'busi{e}'), ('最後の字を重ねる', f'＋ {e}', f'bigg{e}')]
ERN = lambda e: [f'{e} をつける', f'e で終わるので {e[1:]} だけつける', f'y を i にかえて {e}', f'最後の字を重ねて {e}']
def pro(s):
    """主語 → 答えの文の代名詞とその説明"""
    return s
def toks(s): return re.findall(r"[A-Za-z][A-Za-z'’\-]*", s)
def vb_in(s, st=0):
    for w in toks(s)[st:]:
        if w in VB and w not in ('like',): return w
    return next((w for w in toks(s)[st:] if w in VB), None)
one = lambda s: s.strip() in ('he', 'she', 'it', 'He', 'She', 'It')
Q = lambda s: f'「{s}」'
WH = {'What': '何を', 'Where': 'どこ（へ・で）', 'When': 'いつ', 'How': 'どうやって', 'Who': 'だれ', 'Which': 'どの'}
def low(s): return s if re.match(r"(I\b|Mr|Ms|[A-Z][a-z]+ (?:and|is|was)|[A-Z]\w+$)", s) and not re.match(r'(My|Your|His|Her|This|That|These|Those|The|He|She|They|We|You|It|Our|Some|All)\b', s) else s[:1].lower() + s[1:]
def cap(s): return s[:1].upper() + s[1:]
def rest(s): return s.rstrip('.?! ')
# ================ 型：it → (わけ, コマの題, 図)
G = {}
def g(*n):
    def f(h):
        for x in n: G[x] = h
        return h
    return f
MEAN = {'want': '～したい', 'try': '～しようとする', 'need': '～する必要がある', 'like': '～するのが好き'}
V3 = {'wants': 'want', 'tries': 'try', 'needs': 'need', 'likes': 'like'}
def _pers(sj, v, s3): return f'主語が {sj} なので、[[{v}]]' if sj.lower() in ('i', 'you') else f'主語の {sj} は{"1人（I・you 以外）" if s3 else "2人以上"}なので、[[{v}]]'
@g('want')
def _(it):
    s = it['S'][0]['pl']; m = re.match(r"(.*?)\b(wants?|tr(?:y|ies)|needs?|likes?) to (\w+)", s); sj, v, b = m[1].strip(), m[2], m[3]; vb = V3.get(v, v); s3 = v in V3
    return (f'「{MEAN[vb]}」は [[{vb} to ＋ 動詞のもとの形]]。{_pers(sj, v, s3)}{"（s がつく）" if s3 else "（s はつけない）"}。to のあとは、いつでも[[もとの形]]の {b}。', f'「{MEAN[vb]}」の形',
            stack(form((v, MEAN[vb], 1), ('to', '', 1), (b, 'もとの形', 1)), cards([('I・you・2人以上', vb), ('he・she・だれか1人', es(vb))], int(s3))))
@g('wantq', 'wantu')
def _(it):
    s = it['S'][0]['pl']; m = re.match(r"(What|Where|When) (do|does) (.*?) (want|try|need|like) to (\w+)", s); w, d, sj, vb, b = m.groups(); s3 = d == 'does'
    t = (f'下線の部分が答えになるので、「{WH[w]}」とたずねる文にする。' if it['ty'] == 'wantu' else f'「{WH[w]}」とたずねるので、[[{w}]] を最初に置く。') + f'次は疑問文の順番。{"主語が you なので [[do]]" if sj == "you" else f"主語の {sj} は1人なので [[does]]" if s3 else f"主語の {sj} は2人以上なので [[do]]"}。{f"does があるので、{vb} に s はつけない。" if s3 else ""}to のあとは、もとの形 {b}。'
    if len(it['S']) > 1:
        m2 = re.match(r"(.*?)\b(wants?|tr(?:y|ies)|needs?|likes?) to (\w+)", it['S'][1]['pl']); v2 = m2[2]; t += f'答えの文は {m2[1].strip()} が主語なので [[{v2} to {m2[3]}]]。'
    return t, f'「{WH[w]}」とたずねる形', stack(form((w, WH[w], 1), (d, '', 1), (sj, 'だれが'), (vb, MEAN[vb].replace('～', '…')), (f'to {b}', 'もとの形')), cards([('I・you・2人以上', 'do'), ('he・she・だれか1人', 'does')], int(s3)))
@g('wantn')
def _(it):
    s = it['S'][0]['pl']; m = re.match(r"(.*?)\b(do not|does not|doesn't|don't) (want|try|need|like) to (\w+)", s); sj, d, vb, b = m[1].strip(), m[2], m[3], m[4]; s3 = d.startswith('does')
    return (f'否定文は、{vb} の前に [[{d}]] を入れる。{_pers(sj, d, s3)}。{f"does があるので、{es(vb)} は [[{vb}]]（もとの形）にもどす。" if s3 else ""}to のあとはかえない。', '「～ない」の文にする',
            stack(flow(('もとの文', f'{sj} [{es(vb) if s3 else vb}] to {b} ～.'), ('否定文', f'{sj} [{d} {vb}] to {b} ～.')), cards([('I・you・2人以上', 'do not', 'don\'t'), ('he・she・だれか1人', 'does not', 'doesn\'t')], int(s3))))
@g('wantyn')
def _(it):
    s = it['S'][0]['pl']; m = re.match(r"(Do|Does) (.*?) (want|try|need|like) to (\w+)", s); d, sj, vb, b = m.groups(); s3 = d == 'Does'
    return (f'疑問文は、最初に [[{d}]] を置く。{f"主語の {sj} は1人なので Does" if s3 else "主語が you なので Do"}。{f"does があるので、{es(vb)} は [[{vb}]] にもどす。" if s3 else ""}最後は「?」。', '「～ですか」の文にする',
            stack(flow(('もとの文', f'{cap(sj)} [{es(vb) if s3 else vb}] to {b} ～.'), ('疑問文', f'[{d}] {sj} [{vb}] to {b} ～?')), cards([('I・you・2人以上', 'Do'), ('he・she・だれか1人', 'Does')], int(s3))))
@g('look')
def _(it):
    s = rest(it['S'][0]['pl']); m = re.match(r"(.*?)\b(looks?) (\w+)", s); sj, v, a = m[1].strip(), m[2], m[3]; s3 = v == 'looks'; ps = {'It': '天気を表す it（1つと考える）'}.get(sj)
    return (f'「～に見える」は [[look ＋ 様子を表す単語]]。{"主語が You なので、" if sj == "You" else f"主語の {sj} は" + (ps or ("1人・1つ" if s3 else "2人（2つ）以上")) + "なので、"}[[{v}]]{"（s がつく）" if s3 else "（s はつけない）"}。be動詞（am・is・are）は使わない。', '「～に見える」の形',
            stack(form((sj, 'だれ・何が'), (v, '見える', 1), (a, '様子', 1)), cards([('I・you・2人（2つ）以上', 'look'), ('he・she・it・1人（1つ）', 'looks')], int(s3))))
WOULD = [('What would you like?', '何になさいますか（注文をとる）'), ('What would you like to drink?', '飲み物は何になさいますか'), ("I'd like ～.", '～をお願いします（I would like の短い形）'), ('～, please.', '～をお願いします'), ('Would you like ～?', '～はいかがですか（ていねいにすすめる）'), ('Yes, please.', 'はい、お願いします'), ('No, thank you.', 'いいえ、けっこうです')]
def _w(p): return 1 if p.startswith('What would') and 'drink' in p else 0 if p.startswith('What would') else 2 if p.startswith("I'd") else 4 if p.startswith('Would') else 5 if p.startswith('Yes') else 6 if p.startswith('No') else 3
def table_type(name, L, pick, ttl):
    def h(it):
        on = sorted({pick(s['pl']) for s in it['S']})
        w = ''.join(f'「{L[k][1]}」は [[{L[k][0].rstrip(".")}]]。' for k in on)
        if any(L[k][0].rstrip('.?').replace('～', '').strip(', ')[:9] in it['note'] for k in on) and 'full' not in it['note']: it['note'] = ''
        return w, ttl, phr(L, on)
    G[name] = h
table_type('would', WOULD, _w, 'レストランで使う、決まった言い方')
@g('past')
def _(it):
    s = it['S'][0]; w = next((x for p in s['parts'] for x in toks(p) if x in PAST), None); v = PAST[w]; k = edr(v); tm = re.search(r'(last \w+|this morning)', s['pl']); tj = next((j for e, j in s['C'] if tm and tm[1] in e), '')
    return (f'{tm[1]}（{re.sub("に$", "", tj).strip("[]")}）は、もう終わった[[過去]]のこと。だから動詞を過去形にする。{v} → [[{w}]]（{EDN[k]}）。過去形は、主語が何でも同じ形。', f'{v} を過去形にする', stack(form((v, 'いま'), '→', (w, '過去', 1)), cards(EDC, k)))
@g('pastd')
def _(it):
    a, b = it['S'][0]['pl'], it['S'][1]['pl']; w = next(x for x in toks(b) if x in PAST); v = PAST[w]; sj = b[:b.index(w)].strip(); s3 = es(v) in toks(a); f = es(v) if s3 else v
    t1 = it['S'][0]['C'][-1]; t2 = it['S'][1]['C'][-1]; z = lambda x: x.strip('[].')
    return (f'{z(t1[0])}（{t1[1]}）は、いつもすること → [[{f}]]{"（主語が1人なので s）" if s3 else ""}。{z(t2[0])}（{t2[1]}）は、終わったこと → 過去形 [[{w}]]（{EDN[edr(v)]}）。過去形には、主語が1人でも s はつかない。', 'いつもすること ／ 先週したこと',
            stack(form((f, f'いつも：{z(t1[0])}', 1), '／', (w, f'過去：{z(t2[0])}', 1)), cards(EDC, edr(v))))
def _did(s):
    p = s['pl']; m = re.match(r"(?:(What|Where|When|How) did|Did) (.*)", p); t = m[2]; w = [x for x in toks(t)]
    k = next(j for j, x in enumerate(w) if x in VB and j > 0); sj = ' '.join(w[:k]).replace('Mr ', 'Mr. ').replace('Ms ', 'Ms. '); return m[1], sj, w[k]
@g('pastq')
def _(it):
    wh, sj, v = _did(it['S'][0]); r = rest(it['S'][0]['pl'].split(v, 1)[1]).strip()
    t = f'過去の疑問文は、主語の前に [[Did]] を置く。did が「過去」を表すので、動詞は[[もとの形]]の {v} にもどす（{ed(v)} のままにしない）。'
    if wh: t = f'「{WH[wh]}」とたずねるので、[[{wh}]] を最初に置く。次は [[did]] ＋ 主語 ＋ [[もとの形]]。{ed(v)} は [[{v}]] にもどす。'
    return t, '過去の疑問文にする', flow(('もとの文', f'{cap(sj)} [{ed(v)}] {"curry " if v == "eat" and wh else ""}{r}.'), ('疑問文', f'[{wh + " did" if wh else "Did"}] {sj} [{v}] {r}?'))
PR = {'you': 'I', 'they': 'they', 'your brothers': 'they'}
def pron(sj, a): return f'答えの主語は、you（あなたは）→ [[{a}]]（{"私は" if a == "I" else "私たちは"}）' if sj.lower() == 'you' else f'答えの主語は [[{a}]] のまま' if sj.lower() == a.lower() else f'答えの主語は、{sj} → [[{a}]]（{ {"he": "彼は", "she": "彼女は", "it": "それは", "they": "彼らは・それらは", "there": ""}.get(a, "")}）'
@g('dida')
def _(it):
    _, sj, v = _did(it['S'][0]); a = it['S'][1]['pl']; y = a.startswith('Yes'); p = re.match(r'\w+, (\w+)', a)[1]
    return (f'Did ～? とたずねられたら、[[did]] を使って答える。{pron(sj, p)}。「{"はい" if y else "いいえ"}」なので [[{rest(a)}]]{"" if y else "（didn’t ＝ did not）"}。', 'Did ～? への答え方', stack(form((f'Did {sj} ～?', 'きかれた'), '→', (rest(a), '答え', 1)), cards([('はい', f'Yes, {p} did.'), ('いいえ', f"No, {p} didn't.")], 0 if y else 1)))
@g('pastw')
def _(it):
    if len(it['S']) < 2: return G['pastq'](it)
    wh, sj, v = _did(it['S'][0]); b = it['S'][1]['pl']; w = next(x for x in toks(b) if x in PAST); v2 = PAST[w]
    return (f'「{WH[wh]}」とたずねるので [[{wh}]] が最初。次に [[did]] ＋ 主語 ＋ もとの形（{v}）。答えの文は過去のことなので、過去形の [[{w}]]（{v2} の過去形。{EDN[edr(v2)]}）。', '「何を・どこで・いつ」＋ did', stack(form((wh, WH[wh], 1), ('did', '過去', 1), (sj, 'だれが'), (v, 'もとの形')), form((v2, 'いま'), '→', (w, '答えは過去形', 1))))
@g('pastn')
def _(it):
    s = it['S'][0]['pl']; m = re.match(r"(.*?)\b(did not|didn't) (\w+)", s); sj, d, v = m[1].strip(), m[2], m[3]
    return (f'過去の「～しませんでした」は、動詞の前に [[{d}]] を入れる。did が「過去」を表すので、動詞は[[もとの形]]の {v} にもどす（{ed(v)} のままにしない）。主語が何でも did not は同じ。', '過去の否定文にする', flow(('した', f'{sj} [{ed(v)}] ～.'), ('しなかった', f'{sj} [{d} {v}] ～.')))
def _be(sj):
    s = sj.lower()
    return 'I なので' if s == 'i' else 'you なので' if s == 'you' else '1人・1つなので'
BE = [('I・1人・1つ', 'was', 'am・is の過去形'), ('you・2人（2つ）以上', 'were', 'are の過去形')]
def _bn(sj, w): return f'主語が {sj} なので [[{w}]]' if sj.lower() in ('i', 'you') else f'主語の {sj} は{"1人・1つ" if w.lower() == "was" else "2人（2つ）以上"}なので [[{w}]]'
@g('bep')
def _(it):
    s = it['S'][0]['pl']; m = re.match(r"(.*?) (was|were) (.*)", s); sj, w, r = m.groups()
    return f'「～でした・～にいました」は、be動詞を過去形にする。am・is → [[was]]、are → [[were]]。{_bn(sj, w)}。', 'be動詞の過去形', stack(flow(('いま', f'{sj} [{"am" if sj == "I" else "is" if w == "was" else "are"}] ～.'), ('過去', f'{sj} [{w}] ～.')), cards(BE, int(w == 'were')))
@g('bepq')
def _(it):
    s = it['S'][0]['pl']; w = s.split()[0]; sj = _qs(it['S'][0])
    return f'be動詞の疑問文は、[[{w}]] を主語の前（文の最初）に出すだけ。{_bn(sj, w)}。did は使わない。', 'be動詞を前に出す', stack(flow(('ふつうの文', f'{cap(sj)} [{w.lower()}] ～.'), ('疑問文', f'[{w}] {sj} ～?')), cards(BE, int(w == 'Were')))
def _qs(s):
    """be動詞の疑問文の主語"""
    p = re.sub(r"^(What|When|Where|How) ", '', s['pl']); p = p.split(' ', 1)[1]
    m = re.match(r"((?:your|his|her|my|the|these|those|this|that|The) (?:old |new |baseball |two )?\w+|(?:Mr|Ms)\. \w+|\w+ and \w+|\w+)", p); return m[1]
@g('bepa', 'pasa')
def _(it):
    q = it['S'][0]; w = q['pl'].split()[0]; sj = _qs(q); a = it['S'][1]['pl']; p = re.match(r'\w+, (\w+)', a)[1]; n = it['S'][2]['pl'] if len(it['S']) > 2 else ''
    return f'{w} ～? とたずねられたら、同じ [[{w.lower() if p != "I" else "was"}]] を使って答える。{pron(sj, p)}{"。I に合わせて were → [[was]]" if sj == "you" and p == "I" else ""}。「いいえ」のときは not をつける。', f'{w} ～? への答え方', stack(form((f'{w} {sj} ～?', 'きかれた'), '→', (p, '主語をかえる', 1)), cards([('はい', a), ('いいえ', n)], [0, 1]))
@g('bepn')
def _(it):
    s = it['S'][0]['pl']; m = re.match(r"(.*?) (was|were) not", s)
    if not m: return G['bepq'](it)
    return f'「～ではありませんでした」は、[[{m[2]}]] のうしろに [[not]] を入れる。{"天気・寒暖を言うときの主語は it。" if m[1] == "It" else _bn(m[1], m[2]) + "。"}', 'be動詞 ＋ not', stack(form((m[1], '主語'), (m[2], '過去のbe動詞', 1), ('not', '～ない', 1)), cards(BE, int(m[2] == 'were')))
def _ing(s): return next(x for x in toks(s) if x.endswith('ing') and x not in ('morning', 'evening', 'during'))
@g('pp')
def _(it):
    s = it['S'][0]['pl']; m = re.match(r"(.*?) (was|were) (\w+ing)", s); sj, w, v = m.groups()
    return f'「～していました」は [[was／were ＋ 動詞の ing 形]]。{_bn(sj, w)}。ing の形（{v}）はそのまま。', '「～していました」の形', stack(form((sj, 'だれが'), (w, '過去', 1), (v, '～している', 1)), cards(BE, int(w == 'were')))
@g('ppq')
def _(it):
    s = it['S'][0]; w = s['pl'].split()[0]; v = _ing(s['pl']); sj = s['pl'][len(w) + 1:s['pl'].index(v)].strip(); a = it['S'][1]['pl']; p = re.match(r'\w+, (\w+)', a)[1]
    return f'疑問文は、[[{w}]] を主語の前に出すだけ。{v} はそのまま。答えるときも was／were を使う。{pron(sj, p)}{"。I に合わせて were → [[was]]" if sj == "you" else ""}。', 'was・were を前に出す', stack(flow(('ふつうの文', f'{cap(sj)} [{w.lower()}] {v} ～.'), ('疑問文', f'[{w}] {sj} {v} ～?')), form((f'{w} {sj} ～?', 'きかれた'), '→', (re.sub(r' \(.*', '', rest(a)), '答え', 1)))
@g('ppw')
def _(it):
    s = it['S'][0]['pl']; m = re.match(r"What (was|were) (.*?) (\w+ing)", s); w, sj, v = m.groups()
    return f'「何を」とたずねるので [[What]] が最初。次は疑問文の順番で [[{w} ＋ 主語 ＋ {v}]]。{_bn(sj, w)}。', '「何を～していましたか」の順番', stack(form(('What', '何を', 1), (w, '過去', 1), (sj, 'だれが', 1), (v, '～している', 1)), cards(BE, int(w == 'were')))
@g('ppn')
def _(it):
    s = it['S'][0]['pl']; m = re.match(r"(.*?) (was not|were not|wasn't|weren't) (\w+ing)", s); sj, w, v = m.groups()
    return f'「～していませんでした」は、was／were のうしろに [[not]] を入れる。{_bn(sj, w[:4] if w.startswith("were") else "was")}。{"空らんの数に合わせて、短い形 [[" + w + "]] にする。" if "n" + chr(39) + "t" in w else ""}{v} はそのまま。', 'was・were ＋ not', stack(form((sj, 'だれが'), (w, '～ではなかった', 1), (v, '～している')), cards([(a, b + ' not', b + "n't") for a, b, _ in BE], int(w.startswith('were'))))
TH = [('いま・1つ', 'There is'), ('いま・2つ以上', 'There are'), ('過去・1つ', 'There was'), ('過去・2つ以上', 'There were')]
BI = {'is': 0, 'are': 1, 'was': 2, 'were': 3}
def _noun(s): return re.match(r"(?:There \w+|\w+ there) ((?:a|an|some|any|many|two|three|thirty) (?:large |beautiful |unique and precious )?\w+)", s)[1]
@g('th')
def _(it):
    s = it['S'][0]['pl']; b = s.split()[1]; n = _noun(s); k = BI[b]
    return f'「（場所に）～があります・います」は [[There ＋ be動詞]] で始める。うしろの {n} は{"1つ" if k % 2 == 0 else "2つ以上"}、{"「ありました」＝過去" if k > 1 else "いまのこと"}なので [[{b}]]。', '「～がある」の形', stack(form(('There', '', 1), (b, 'be動詞', 1), (n, '何が')), cards(TH, k))
@g('thq')
def _(it):
    s = it['S'][0]['pl']; b = s.split()[0]; n = _noun(s); k = BI[b.lower()]
    return f'「～がありますか」は、be動詞を there の前に出して [[{b} there ～?]]。{n} は{"1つ" if k % 2 == 0 else "2つ以上"}{"、「いましたか」＝過去" if k > 1 else ""}なので [[{b}]]。', '「～がありますか」の形', stack(flow(('ふつうの文', f'[There {b.lower()}] {n} ～.'), ('疑問文', f'[{b} there] {n} ～?')), cards([(a, c.split()[1].capitalize() + ' there') for a, c in TH], k))
@g('tha')
def _(it):
    s = it['S'][0]['pl']; b = s.split()[0]; a, n = it['S'][1]['pl'], it['S'][2]['pl']
    return f'{b} there ～? には、[[there]] と同じ be動詞の [[{b.lower()}]] を使って答える。「いいえ」のときは not をつける{"（空らんが2つなので短い形）" if "n" + chr(39) + "t" in n else ""}。', f'{b} there ～? への答え方', stack(form((f'{b} there ～?', 'きかれた'), '→', (f'there {b.lower()}', '答え', 1)), cards([('はい', a), ('いいえ', n)], [0, 1]))
HOSP = [("What's wrong?", 'どうしましたか（具合をたずねる）'), ('I have a headache.', '頭が痛いです（have ＝ 症状がある）'), ('I have a fever.', '熱があります'), ('I have a stomachache.', 'おなかが痛いです'), ('I have a toothache.', '歯が痛いです'), ('When did ～ start?', '～はいつ始まりましたか'), ('I have a pain here.', 'ここが痛いです'), ('Take this medicine.', 'この薬を飲みなさい'), ('Take a rest.', 'ひと休みしなさい')]
def _h(p):
    for k, w in enumerate(('wrong', 'have a headache', 'fever', 'stomach', 'tooth', 'When', 'pain', 'medicine', 'rest')):
        if w in p: return k
for _n in ('hosp', 'hosp2', 'hosp3'): table_type(_n, HOSP, _h, '病院で使う、決まった言い方')
EMO = dict(x.split('=') for x in '''cousin=👧👦 volunteer=🙋 teach=👩‍🏫 child=👦 children=👧👦 countries=🌍 best=💪 reduce=📉 reusable=👜 original=✨ African=🌍 right=⭕ get=💧 village=🏘️ collect=🧺 far=🛣️ group=👥 build=🏗️ money=💰 happy=😊 river=🏞️ hand=✋ time=⏳ Just=☝️ else=➕ during=📅 for=⏱️ mountain=⛰️ snowboarding=🏂 stay=🏨 vacation=🏖️ week=🗓️ Day=🎄 relax=🛋️ home=🏠 family=👨‍👩‍👧 ate=🍛 tried=😋 traditional=👘 special=🌟 grandparents=👵👴 wrote=✍️ How=😲 Good=👏 rice=🍚 board=🎲 spend=📆 spent=📆 bought=🛍️ read=📰 future=🔮 came=🚲 wish=🌠 had=😄 got=🎫 remember=💭 bored=🥱 place=🥇 realize=💡 mistake=❌ made=🔨 won=🏆 best_=🏅 break=☕ yesterday=📅 heart=❤️ fast=🏃 all=👥 These=📚 way=🚶 brings=🖼️ trip=✈️ spring=♨️ main=🔥 around=🌸 lot=💬 set=⛺ product=📦 can=🗼 will=🚉 automatic=🚪 facility=🏟️ bottle=🍾 public=🏛️ city=🏢 design=👕 touch=🖐️ adjustable=💺 baby=👶 staff=🧑‍💼 left-handed=🤚 young=👱 American=🗽 stairs=🪜 useful=📖 childhood=🧒 ability=🧠 baggage=🧳 Both=👬 of=🎣 Thanks=🙏 1990s=📼 court=🎾 trivia=🤓 quiz=❓ Which=⚖️ strategy=♟️ survey=📋 skill=🩺 curling=🥌 other=📐 Half=🌓 graph=📊 According=🗺️ conclusion=🏁 surprised=😮 more=📈 such=⚽ letters=🔤 speaker=🎤 spoke=🗣️ feedback=💬 comments=💬 delivery=🎙️ slides=🖥️ content=📄 contact=👀 topic=🗨️ data=🔢 second=🥈 like=🙂 to=🚲 Goodbye=👋 direction=🧭 Shall=🙋 natural=🥦 decided=✅ types=🚗 as=⚽ Heritage=🏯 cultural=🎭 selection=☑️ conference=🏛️ selected=🎯 general=📎 are=🗾 hometown=🏡 plant=🌱 region=🗾 species=🐦 floral=🌼 diversity=🌈 fantastic=🤩 known=🌊 Emperor=👑 marble=⬜ architecture=🏛️ government=🏛️ jewel=💎 wife=👰 Pollution=🏭 protect=🛡️ materials=🧱 memory=🕯️ because=☔ most=⚾ covered=🏔️ sunrise=🌅 listed=📜 climb=🧗 trail=🥾 cloud=☁️ crater=🌋 tourists=📸 recently=🕒 forever=♾️ campaign=📣 and=📈 amount=🥛 price=🏷️ customer=🛒 goods=🛍️ always=🔁 respect=🙇 need=🆘 these=👇 Of=👌 Anyone=🙌 anyway=▶️ At=1️⃣ then=🕐 each=📆 this=👉 in=📅 isn't=🙅 aren't=🙅 There's=🐕 let's=🍱 Let's=🍱'''.split())
@g('voc')
def _(it):
    s = it['S'][0]; w = ' '.join(s['parts']) if len(s['parts']) == 1 else ' '.join(s['parts']); em = next((EMO[x] for p in s['parts'] for x in [p] + p.split() if x in EMO), '🔑'); n = it['note'] or w
    return n + '。', 'この単語を覚えよう', f'<div class="vc"><i>{em}</i><div>{line(dict(C=[(p, "") for p in s["parts"]], pl="", dash=False), ja=False, big=True)}</div></div>'
@g('read')
def _(it): return it['note'] + '。', 'ここに注目', None
# ---------------- 中2
QT = [('～のし方', 'how to ～'), ('何を～すべきか', 'what to ～'), ('いつ～すべきか', 'when to ～'), ('どこで（へ）～すべきか', 'where to ～')]; QI = dict(how=0, what=1, when=2, where=3)
def _qt(s): m = re.search(r"\b(how|what|when|where) to (\w+)", s); return m[1], m[2]
@g('qto')
def _(it):
    s = it['S'][0]; w, v = _qt(s['pl']); k = QI[w]
    if s['jaA']: return f'[[{w} to ～]] は「{QT[k][0]}」。{v} の意味を入れて考える。', f'{w} to ～ の意味', stack(form((f'{w} to', QT[k][0].replace('～', '…'), 1), (v, '動詞のもとの形')), cards(QT, k))
    m = re.search(r"(do|does|did)(?: not|n't) know", s['pl'])
    return f'「{QT[k][0]}」は [[{w} to ＋ 動詞のもとの形]]。to のあとは、いつでももとの形の {v}。{"know（知っている・わかっている）のうしろに、そのまま続ける。" if "know" in s["pl"] else ""}', f'「{QT[k][0]}」の形', stack(form((w, {'how': 'どうやって', 'what': '何を', 'when': 'いつ', 'where': 'どこで'}[w], 1), ('to', '', 1), (v, 'もとの形', 1)), cards(QT, k))
@g('qton')
def _(it):
    s = it['S'][0]['pl']; m = re.match(r"(.*?) (do|does) not know", s); w, v = _qt(s); s3 = m[2] == 'does'
    return f'「知らない・わからない」は、know の前に [[{m[2]} not]] を入れる。{"主語の " + m[1] + " は1人なので does。knows は [[know]]（もとの形）にもどす" if s3 else "主語が I なので do"}。うしろの {w} to {v} ～ はかえない。', '「知りません」の文にする', stack(flow(('もとの文', f'{m[1]} [{"knows" if s3 else "know"}] {w} to {v} ～.'), ('否定文', f'{m[1]} [{m[2]} not know] {w} to {v} ～.')), cards([('I・you・2人以上', 'do not', "don't"), ('he・she・だれか1人', 'does not', "doesn't")], int(s3)))
@g('qh')
def _(it):
    s = it['S'][0]['pl']; w, v = _qt(s); m = re.search(r"\b(show|showed|tell|told)\b (.*?) (?:how|what|when|where) to", s); vb, p = m[1], m[2]; k = QI[w]; mj = '見せる' if vb.startswith('show') else '教える'; pj = {'me': '私に', 'you': 'あなたに', 'him': '彼に', 'her': '彼女に', 'us': '私たちに', 'them': '彼らに'}.get(p, '人に')
    return f'「人に{QT[k][0]}を{mj}」は [[{vb} ＋ 人 ＋ {w} to ＋ 動詞]]。「だれに」（{p}）を先に言うのがポイント。「{QT[k][0]}」は {w} to {v}。', '「だれに」を先に言う', stack(form((vb, mj, 1), (p, f'だれに（{pj}）', 1), (f'{w} to', QT[k][0].replace('～', '…'), 1), (v, 'もとの形')), cards(QT, k))
@g('sure')
def _(it):
    s = it['S'][0]['pl']; m = re.match(r"(I am|We are) (sure|glad) that (.*)", s); a = m[2]
    return f'「～{"だと確信している" if a == "sure" else "してうれしい"}」は [[{m[1]} {a} that ＋ 文]]。that のうしろには、もとの文をそのまま続ける（最初の文字だけ小文字にする）。' + ('Japan のような名前は大文字のまま。' if 'Japan' in s else ''), '2つの文をつなぐ', stack(form((f'{m[1]} {a}', '確信している' if a == 'sure' else 'うれしい', 1), ('that', 'つなぐ言葉', 1), (rest(m[3]), '文をそのまま')), cards([('～だと確信している', 'be sure that ～'), ('～してうれしい', 'be glad that ～')], int(a == 'glad')))
def _ab(s, w):
    """くらべる2つの名前"""
    p = rest(s); p = re.sub(r"^(I think|I know|Mike thinks) ", '', p); a = re.split(r" (?:is|are|swim|runs|rides|walks|speaks|will|gets|leave|play|don't|doesn't|can't|can|am|answered|think|cooks)\b", p)[0]; b = p.split(' than ')[-1] if ' than ' in p else ''
    a0 = a; a = re.sub(r'^(Is|Are) ', '', a); a = a if a == a0 else re.split(r' (?:' + (w or 'as') + r'|more|better|the|as)\b', a)[0]; a = {'Who': 'だれ'}.get(a, a); return a[:24], re.sub(r' in August$', '', b)[:24]
@g('er')
def _(it):
    s = it['S'][0]['pl']; w = next(x for x in toks(s) if x.endswith('er') and x not in ('soccer', 'ruler', 'sister', 'brother', 'mother', 'father', 'her', 'computer', 'other', 'river', 'River', 'later', 'under', 'number', 'over', 'Her', 'paper', 'sweater')); b, k = cmpb(w); A, B = _ab(s, w)
    return f'2つをくらべて「～よりも…」は [[-er ＋ than]]。{b} → [[{w}]]（{ERN("er")[k]}）。than は「～よりも」。', '2つをくらべる形（-er than）', stack(bars([(A, 150, 'r', w), (B or 'もう1つ', 95, '', '')], f'{b} の度合い'), cards(ERC('er'), k))
@g('est')
def _(it):
    s = it['S'][0]['pl']; w = next(x for x in toks(s) if x.endswith('est') and x not in ('best', 'rest', 'forest', 'contest')); b, k = cmpb(w); A, _ = _ab(s, w); o = ' of ' in s; tl = re.search(r"\b(in|of) (.*)", s)
    tail = f'「～の中で」の {tl[1]} {rest(tl[2])} もセットで覚える。' if tl else ''
    return f'3つ以上の中で「いちばん…」は [[the ＋ -est]]。{b} → [[{w}]]（{ERN("est")[k]}）。前の the を忘れない。{tail}', 'いちばん…の形（the -est）', stack(bars([(A, 160, 'r', 'the ' + w), ('ほか', 100, '', ''), ('ほか', 70, '', '')], f'{b} の度合い'), cards(ERC('est'), k))
@g('inof')
def _(it):
    s = it['S'][0]['pl']; m = re.search(r"\b(in|of) ([^.]*)\.?$", s); k = int(m[1] == 'of')
    return f'「～の中で」は、うしろの言葉で in と of を使い分ける。{m[2]} は{"数・all（同じ仲間のみんな）" if k else "場所・グループ"}なので [[{m[1]}]]。', '「～の中で」は in？ of？', cards([('場所・グループ', 'in', 'in Japan ／ in his class'), ('数・all（全部）', 'of', 'of the four ／ of all')], k)
def _mw(s, m): return re.search(m + r" (\w+)", s)[1]
@g('more')
def _(it):
    s = it['S'][0]['pl']; w = _mw(s, 'more'); A, B = _ab(s, w)
    return f'{w} はつづりが長いので、-er をつけず、前に [[more]] を置く。「～よりも…」は [[more {w} than]]。{w} の形はかえない。', '長い単語は more をつける', stack(bars([(A, 150, 'r', 'more'), (B or 'もう1つ', 95, '', '')], f'{w} の度合い'), form(('more', 'もっと', 1), (w, 'そのままの形', 1), ('than', '～よりも', 1)))
@g('most')
def _(it):
    s = it['S'][0]['pl']; w = _mw(s, 'most'); A, _ = _ab(s, w)
    return f'{w} はつづりが長いので、-est をつけず、前に [[the most]] を置く。「いちばん…」は [[the most {w}]]。the を忘れない。', '長い単語は the most をつける', stack(bars([(A, 160, 'r', 'the most'), ('ほか', 100, '', ''), ('ほか', 70, '', '')], f'{w} の度合い'), form(('the most', 'いちばん', 1), (w, 'そのままの形', 1)))
LD = [('よい・じょうずに', 'good／well'), ('もっとよい', 'better', '2つをくらべる'), ('いちばんよい', 'the best', '3つ以上')]
@g('bet')
def _(it):
    s = it['S'][0]['pl']; A, B = _ab(s, 'better')
    return f'good・well（よい・じょうずに）は、-er をつけず [[better]] に形がかわる。「～よりもよい（じょうずに）」は [[better ～ than]]。', 'good・well の変身', stack(bars([(A, 150, 'r', 'better'), (B or 'もう1つ', 95, '', '')], 'よさ・じょうずさ'), cards(LD, 1))
@g('best')
def _(it):
    s = it['S'][0]['pl']; A, _ = _ab(s, 'best')
    return f'good・well は、「いちばんよい（じょうずに）」のとき [[the best]] に形がかわる。goodest とは言わない。the を忘れない。', 'good・well の変身', stack(bars([(A, 160, 'r', 'the best'), ('ほか', 100, '', ''), ('ほか', 70, '', '')], 'よさ・じょうずさ'), cards(LD, 2))
@g('like')
def _(it):
    s = it['S'][0]['pl']; m = re.search(r"likes? (.*?) (better than|the best)(?: (.*))?$", rest(s)); a, k = m[1], m[2]; b = m[3] or ''
    if k == 'better than': return f'「B よりも A が好き」は [[like A better than B]]。好きなほう（{a}）を先に言う。', '「～よりも…が好き」の順番', stack(form(('like', '好き'), (a, 'A：もっと好き', 1), ('better than', '～よりも', 1), (b, 'B')), bars([(a[:22], 150, 'r', '♥♥'), (b[:22], 95, '', '♥')], '好きな気持ち'))
    return f'「A がいちばん好き」は [[like A the best]]。好きなもの（{a}）を like のすぐあとに置き、the best はそのうしろ。', '「…がいちばん好き」の順番', stack(form(('like', '好き'), (a, 'A：好きなもの', 1), ('the best', 'いちばん', 1)), bars([(a[:22], 160, 'r', '♥♥♥'), ('ほか', 95, '', '♥')], '好きな気持ち'))
@g('as')
def _(it):
    s = rest(it['S'][0]['pl']); m = re.search(r"\bas (\w+) as (.*)", s); A, _ = _ab(s, ''); A = re.split(r' (?:eats|get)\b', A)[0]
    return f'「～と同じくらい…」は [[as ＋ もとの形 ＋ as]]。2つの as で {m[1]} をはさむ。er や more はつけない。', '「同じくらい」の形', stack(bars([(A, 130, 'r', '＝'), (m[2][:24], 130, 'r', '')], f'{m[1]} の度合い（同じ）'), form(('as', '', 1), (m[1], 'もとの形', 1), ('as', '～と', 1)))
@g('asn')
def _(it):
    s = rest(it['S'][0]['pl']); m = re.search(r"\bas (\w+) as (.*)", s); A, _ = _ab(re.sub(r"^I'm", 'I am', s).replace(' am ', ' is '), ''); A = re.split(r" (?:is|don't)\b", A)[0]; vb = re.search(r"(doesn't|don't|can't) (.*?) as", s)
    t = f'「～ほど…ではない」は [[not as ＋ もとの形 ＋ as]]。{A} のほうが、{m[2]} より下ということ。'
    if vb: t = f'「～ほど…しない」は、否定文（{vb[1]}）のうしろに動詞 [[{vb[2]}]] を続け、[[as {m[1]} as ～]]。'
    return t, '「～ほど…ない」の形', stack(bars([(A, 90, 'r', ''), (m[2][:24], 150, '', '')], f'{m[1]} の度合い'), form((vb[1] if vb else 'not', '～ない', 1), *([(vb[2], '動詞', 1)] if vb else []), ('as', '', 1), (m[1], 'もとの形', 1), ('as', '～ほど', 1)))
@g('form')
def _(it):
    s = it['S'][0]; w = s['parts'][0]; pl = s['pl']; v = w if w in VB else PAST.get(w) or next((x for x in VB if es(x) == w), None) or 'use'
    L = [('いま・I／you／2人以上', v), ('いま・だれか1人', es(v)), ('過去「～した」', ed(v)), ('「～される」be動詞＋', pp(v)), ('「～している」be動詞＋', (v[:-1] if v[-1] == 'e' else v) + 'ing')]
    k = 4 if w.endswith('ing') else 3 if re.search(r"\b(is|are|was|were) " + w, pl) else 2 if w == ed(v) else 1 if w == es(v) else 0; sj = s['C'][0][0]
    R = [f'「いつもすること」で、主語が {sj}（I・you・2人以上）なので、[[そのまま]]の {w}。', f'「いつもすること」で、主語の {sj} が1人なので、s をつけて [[{w}]]。', f'「～しました」＝過去のことなので、過去形の [[{w}]]。', f'前に be動詞があり、「～される」という意味なので、過去分詞の [[{w}]]。', f'前に be動詞があり、「～しています」という意味なので、ing の形の [[{w}]]。']
    return R[k], '意味から形をえらぶ', cards(L, k)
BP = [('いま・1つ（1人）', 'is'), ('いま・2つ以上・you', 'are'), ('過去・1つ・I', 'was'), ('過去・2つ以上・you', 'were')]
def _pas(s):
    p = s['pl']; m = re.match(r"(.*?) (am|is|are|was|were) (?:not )?(?:sometimes )?(\w+)", p); return m[1], m[2], m[3]
def _bw(sj, b):
    if b == 'am': return f'主語が I で、いまのことなので [[am]]'
    k = BI[b]; return f'主語が I で、過去のことなので [[{b}]]' if sj == 'I' else f'主語の {sj} は{"1つ（1人）" if k % 2 == 0 else "2つ（2人）以上"}で、{"過去" if k > 1 else "いま"}のことなので [[{b}]]'
PPN = lambda v: '形がかわる動詞。このまま覚える' if v in IRR else EDN[edr(v)]
@g('pas')
def _(it):
    sj, b, w = _pas(it['S'][0]); v = PP[w]
    return f'「～される・された」は [[be動詞 ＋ 過去分詞]]（受け身）。{_bw(sj, b)}。{v} の過去分詞は [[{w}]]（{PPN(v)}）。', '受け身の形', stack(form((sj, 'されるもの'), (b, 'be動詞', 1), (w, '過去分詞', 1)), cards(BP, BI[b]))
@g('call')
def _(it):
    s = it['S'][0]; p = s['pl']
    if p.startswith('What'):
        m = re.match(r"What (is|are|was|were) (.*?) called", p); return f'名前をたずねるので [[What]] が最初。次は疑問文の順番で、[[{m[1]} ＋ 主語 ＋ called]]。What のうしろを「is called」とならべないこと。', '「何と呼ばれていますか」の順番', stack(flow(('ふつうの文', f'{cap(m[2])} [{m[1]} called] 名前.'), ('疑問文', f'[What {m[1]}] {m[2]} [called]?')), form(('What', '何と', 1), (m[1], 'be動詞', 1), (m[2], '主語'), ('called', '呼ばれる', 1)))
    sj, b, w = _pas(s); nm = re.split(r' (?:by|in|before)\b', rest(p.split('called ', 1)[1]))[0]
    return f'「～と呼ばれている」は [[be動詞 ＋ called ＋ 名前]]。{_bw(sj, b)}。名前（{nm}）は called のすぐあとに置く。', '「～と呼ばれている」の形', stack(form((sj, '主語'), (b, 'be動詞', 1), ('called', '呼ばれる', 1), (nm, '名前', 1)), cards([('いま・I', 'am')] + BP, 0 if b == 'am' else BI[b] + 1))
@g('pasq')
def _(it):
    s = it['S'][0]; p = s['pl']; m = re.match(r"(?:(When|Where|What) )?(is|are|was|were|Is|Are|Was|Were) (.*)", p); wh, b, r = m.groups(); w = next(x for x in toks(r)[1:] if x in PP and (x not in VB or x == 'read')); sj = r[:r.index(' ' + w)]
    t = f'受け身の疑問文は、be動詞の [[{b}]] を主語の前に出すだけ。過去分詞の {w} は、主語のうしろにそのまま残す。Do・Did は使わない。'
    if wh: t = f'「{WH[wh]}」をたずねるので、[[{wh}]] を最初に置く。次は疑問文の順番で [[{b} ＋ 主語 ＋ {w}]]。'
    if len(it['S']) > 1: t += f'答えるときも be動詞を使い、{sj} は it／they にかえて [[{re.sub(r" [(].*", "", it["S"][1]["pl"])}]]'.replace('.]]', ']]') + '。'
    return t, 'be動詞を前に出す', flow(('ふつうの文', f'{cap(sj)} [{b.lower()}] {w} ～.'), ('疑問文', f'[{wh + " " if wh else ""}{b}] {sj} {w} ～?'))
@g('pasn')
def _(it):
    s = it['S'][0]; sj, b, w = _pas(s)
    return f'「～されない・されなかった」は、be動詞の [[{b}]] のうしろに [[not]] を入れるだけ。過去分詞の {w} はそのまま。{b} not は {dict(am="I’m not", **{"is": "isn’t", "are": "aren’t", "was": "wasn’t", "were": "weren’t"})[b]} と短くしてもよい。', 'be動詞 ＋ not', flow(('ふつうの文', f'{sj} [{b}] {w} ～.'), ('否定文', f'{sj} [{b} not] {w} ～.'))
@g('by')
def _(it):
    s = it['S'][0]; sj, b, w = _pas(s); v = PP[w]; who = rest(re.search(r"\bby (.*)", s['pl'])[1]).replace(' every day', '')
    return f'「～によって…される」は [[be動詞 ＋ 過去分詞 ＋ by ＋ する人]]。{_bw(sj, b)}。{v} の過去分詞は [[{w}]]。する人（{who}）は [[by]] のうしろ。', '「だれによって」は by', stack(form((sj, 'されるもの'), (b, 'be動詞', 1), (w, '過去分詞', 1), *([(re.search(r'called (\w+)', s['pl'])[1], '名前')] if w == 'called' else []), ('by', '～によって', 1), (who, 'する人')), cards(BP, BI.get(b, [])) if b != 'am' else cards([('いま・I', 'am')] + BP, 0))
@g('aux')
def _(it):
    m = re.match(r"(.*?) (will|can|must) be (\w+)", it['S'][0]['pl']); sj, a, w = m.groups(); v = PP[w]; L = [('～されるだろう', 'will be ～'), ('～されることができる', 'can be ～', '見られる・できる'), ('～されなければならない', 'must be ～')]; k = ('will', 'can', 'must').index(a)
    return f'{a} のあとは、いつでも動詞のもとの形。だから is・are・was ではなく [[be]] を使い、[[{a} be ＋ 過去分詞]]。{v} の過去分詞は [[{w}]]（{PPN(v)}）。', f'{a} ＋ be ＋ 過去分詞', stack(form((sj[:26], 'されるもの'), (a, L[k][0], 1), ('be', 'いつも be', 1), (w, '過去分詞', 1)), cards(L, k))
COULD = [('Could you ～?', '～してくださいませんか（ていねいに頼む）'), ('Could you tell me ～?', '私に～を教えてくださいませんか'), ('Could you tell me how to get to ～?', '～への行き方を教えてくださいませんか'), ('Could you tell me how to ～?', '～のし方を教えてくださいませんか'), ('Could you tell me what to ～?', '何を～すべきか教えてくださいませんか')]
table_type('could', COULD, lambda p: 2 if 'how to get' in p else 3 if 'how to' in p else 4 if 'what to' in p else 1 if 'tell' in p else 0, 'ていねいに頼む言い方')
TRAIN = [('Could you tell me how to get to ～?', '～への行き方を教えてくださいませんか'), ('Take the ～ Line.', '～線に乗ってください'), ('Take the ～ Line to …, and change trains there.', '～線で…まで行き、そこで乗りかえてください'), ('It is four stops from here.', 'ここから4駅です')]
table_type('train', TRAIN, lambda p: 0 if 'Could' in p else 3 if 'stops' in p else 2 if 'change' in p else 1, '電車の道案内の言い方')
WAY = [("It'll take about ～.", '～ぐらいかかるでしょう'), ('Shall I ～?', '（私が）～しましょうか'), ('Which line should I take?', '何線に乗ればよいですか'), ('Which train should I take?', 'どの電車に乗ればよいですか')]
table_type('way', WAY, lambda p: 0 if "It'll" in p else 1 if 'Shall' in p else 2 if 'line' in p else 3, '道案内でよく使う言い方')
SHOP = [('May I help you?', '何かおさがしですか（店員）'), ('Yes, please.', 'はい、お願いします'), ("I'm looking for ～.", '～をさがしています'), ('Can I try this on?', 'これを試着してもよいですか'), ('What color are you looking for?', '何色をおさがしですか'), ('What size are you looking for?', 'どのサイズをおさがしですか'), ('Do you have a smaller（bigger） one?', 'もう少し小さい（大きい）のはありますか'), ('It looks nice on you.', 'お似合いです'), ("I'll take it.", 'それをください')]
def _sh(p):
    for k, w in ((0, 'May'), (1, 'please'), (4, 'color'), (5, 'size'), (2, 'looking'), (3, 'try'), (6, 'Do you have'), (7, 'nice on'), (8, 'take')):
        if w in p: return k
@g('shop')
def _(it):
    on = {_sh(s['pl']) for s in it['S']}; on.discard(1) if len(on) > 1 else 0
    return it['note'] + '。', '買い物で使う、決まった言い方', phr(SHOP, on)
@g('much')
def _(it): return '値段をたずねるときは [[How much is ～?]]（～はいくらですか）。答えるときは、値段をたずねられたものを it にして [[It’s ～.]]（It is の短い形）。', '値段のたずね方・答え方', phr([('How much is ～?', '～はいくらですか'), ("It's ～ dollars.", '～ドルです')], [0, 1])
@g('one')
def _(it): return it['w'], 'one は、前に出た言葉のかわり', form((it['ja'], '前に出た言葉', 1), '→', ('one', 'かわりに使う', 1))
# ================ 組み立て
def load(k, F):
    """rk の単元表に入れる"""
    for u in parse(k):
        unit(u['no'], u['t'], [(F, p) for p in range(u['a'], u['b'] + 1)], u['pr'], u['yz'])
        for d in u['D']:
            D_(d['n'], d['p'] - u['a'] + 1, 46, d['y'], d['n'], xr=748); rk.U[-1]['D'][-1]['e'] = d
            for j, (it, (x, y)) in enumerate(zip(d['I'], d['xy'])):
                i_('' if len(d['I']) == 1 else f'({j + 1})', x, y, 'x', ''); rk.U[-1]['D'][-1]['I'][-1]['e'] = it
TTL = {'やって': 'やってみよう ', '練習❶': '練習しよう❶ ', '練習❷': '練習しよう❷ ', '練習': '練習しよう ', '語句': '語句と表現', '仕上': '仕上げの問題 '}
def ttl(n):
    for a, b in TTL.items():
        if n.startswith(a): return b + n[len(a):]
def ybot(u, d, k=None):
    """大問・小問の下はし（ページの下に出ないように）"""
    p = d['p']; f, q = u['src'][p - 1]; crop_doc(f); r = rk._doc[f][q - 1].rect; bt = 760 * r.height / r.width - 4
    j = u['D'].index(d) + 1; nx = u['D'][j] if j < len(u['D']) else None; I = d['I']
    if nx and nx['p'] == p: end = nx['y'] - 15
    else:
        g = sorted(b['y'] - a['y'] for a, b in zip(I, I[1:])); e = I[-1]['e']; n = len(e['S']) or 1
        h = 118 if e['ja'] is not None else 62 + 27 * (n - 1); h = max(h, g[len(g) // 2] - 8 if g and not d['e']['P'] else 0, 105 if n > 1 else 0, 82 if len(I) == 1 or 'pic' in d['e']['fl'] else 0)
        if d['e']['P'] and n > 1: h = 175
        end = I[-1]['y'] + h
    if k is not None:
        if I[k].get('b'): return min(I[k]['b'], bt)      # 下はしを決めてある（語句の2列。ekm.py）
        lo = [q for q in I[k + 1:] if q['y'] > I[k]['y'] + 6]      # 同じ行の右の問題はとばす
        if lo: end = lo[0]['y'] - 14
    return min(end, bt)
def crop_doc(f):
    import pymupdf
    if f not in rk._doc: rk._doc[f] = pymupdf.open(rk.M + f)
NG = []
def info(it):
    if it['ja'] is not None and it['ty'] != 'one': return it['w'], '本文の、ここに書いてある', None
    try:
        w, t, f = G[it['ty']](it); n = it['note'].rstrip('。')
        if n and n not in w and 'build の' not in n and not (n.startswith('空所が') and '空らん' in w): w += n + '。'
        return w, t, f
    except Exception as e: NG.append(f"{it['ty']} {it['S'][0]['pl'] if it['S'] else it['ja']} {type(e).__name__} {e}"); return 'エラー', '', ''
def ans(it):
    if it['ja'] is not None: return X(it['ja'])
    return '　／　'.join(X(s['A']) for s in it['S'] if s['A'])
def evid(d, w):
    """わけに引用した英語がある本文の行"""
    n = lambda s: re.sub(r'[^a-z0-9 ]', '', s.lower()); o = []
    fr = [n(x).strip() for x in re.findall(r"[A-Za-z0-9][A-Za-z0-9 ,.'’\-:“”!?]*", w)]; fr = [x for x in fr if len(x.split()) >= 3]
    for p in d['P']:
        a = n(p['pl']); 
        if any(f in a or a in f for f in fr) or any(' '.join(f.split()[k:k + 4]) in a for f in fr for k in range(max(0, len(f.split()) - 3)) if len(f.split()) > 3): o.append(p)
    if not o:
        W = {x for x in n(' '.join(re.findall(r"[A-Za-z']+", w))).split() if len(x) > 2}; o = [p for p in d['P'] if W & set(n(p['pl']).split())][:3]
    return o
def item(u, d, n, k):
    t = d['I'][k]; it = t['e']; cl = (n - 1) % 3 + 1; src = u['src'][t['p'] - 1]; w, tt, f = info(it); A = ans(it)
    hd = f'<div class="q {"ez " if MODE["ez"] else "ri "}d{cl}" data-d="{n}" data-c="{t["c"]}" data-n="{t["l"] or d["n"]}">'
    ev = evid(d['e'], w) if d['e']['P'] else []
    if d['e']['P'] and not ev and (it['ja'] is not None): NG.append(f'本文の根拠なし {u["no"]} {d["n"]} {t["l"]} {w[:30]}')
    if not MODE['ez']:
        h = hd + badge(d, n, t, f'<b class="ra">{A}</b>') + ''.join(line(s) for s in it['S'])
        return h + f'<div class="rw">{T(w)}</div></div>'
    y1 = ybot(u, d, k); im = crop(src, t['x'] - 12, t['y'] - 15, t.get('xr') or d['xr'], min(y1, t['y'] + 330), 590)
    h = hd + badge(d, n, t) + f'<div class="rq">{im}</div>'; z = 0
    if it['S']:
        z += 1; h += km(z, '英語は、この順番で言う', '<div data-wide>' + ''.join(line(s, blank=True) for s in it['S']) + '</div>', '')
    if ev and it['ja'] is not None or ev and it['ty'] == 'read':
        z += 1; h += km(z, '本文の、ここを読む', '<div data-wide>' + ''.join(line(s) for s in ev[:4]) + '</div>', '' if f or it['ja'] is None else lns(w))
        if it['ja'] is None: z += 1; h += km(z, tt, form((A, '答え', 1)), lns(w))
        elif f: z += 1; h += km(z, tt, f, lns(w))
    else: z += 1; h += km(z, tt, f or form((A, '答え', 1)), lns(w))
    if it['S'] and any(s['parts'] for s in it['S']):
        z += 1; h += km(z, 'できあがり。声に出して3回読もう', '<div data-wide>' + ''.join(line(s, big=True) for s in it['S']) + '</div>', '')
    h += f'<div class="an"><i>{t["l"]}{"の" if t["l"] else ""}答え</i><span>{A}</span></div>'
    return h + '</div>'
def render():
    for u in rk.U:
        b = f'<div class="yz"><b>この単元の<br>ポイント</b><div>{T(X(u["yz"], False).replace("&amp;", "&"))}</div></div>' if MODE['ez'] else f'<div class="us"><b>この単元のポイント</b><br>{T(u["yz"])}</div>'
        for n, d in enumerate(u['D'], 1):
            cl = (n - 1) % 3 + 1; e = d['e']; b += f'<div class="bw d{cl}" data-d="{n}">{ttl(d["n"])}</div>'
            HM[0] = (640 if n == 1 else 770) * (.93 if MODE['ez'] else 1)
            y1 = ybot(u, d); x0 = min(d['I'][0]['x'], 60) - 24
            if not MODE['ez'] or e['P'] or 'pic' in e['fl'] or 'pick' in e['fl']: b += f'<div class="rl"><b>問題</b>{crop(u["src"][d["p"] - 1], max(0, x0), d["y"] - 15, d["xr"], y1, 575 if MODE["ez"] else 600)}</div>'
            Ps = e['P']; cn = 10 if sum(len(s['pl']) for s in Ps) > 900 else 99      # 長い本文は1ページに入らないので分ける
            for c0 in range(0, len(Ps), cn): b += f'<div class="ld2"><b>本文を読もう{"（つづき）" if c0 else "（スラッシュの所で区切って、前から順に）"}</b>{"".join(line(s) for s in Ps[c0:c0 + cn])}</div>'
            b += ''.join(item(u, d, n, k) for k in range(len(d['I'])))
        SECS.append((u['no'], u['t'], u['pr'], b))
    if NG: print('要確認', len(NG), *NG, sep='\n  ')
CSS = '''
.es{display:flex;flex-wrap:wrap;align-items:flex-start;gap:3px 5px;padding:3px 4px 4px}.es .sl{color:#999;font-size:16px;align-self:center}.es .ds{font-size:16px;align-self:center;margin-right:2px}
.ch{display:inline-flex;flex-direction:column;align-items:flex-start;border-bottom:3px solid #bbb;padding:0 3px 1px;max-width:100%}.wl{display:flex;flex-wrap:wrap;gap:0 5px}
.w{display:inline-flex;flex-direction:column;align-items:center;line-height:1.15}.w small{font-size:10.2px;color:#1769AA;white-space:nowrap;line-height:1.25}.w b{font-size:15.6px;font-weight:bold;white-space:nowrap}.w.a b{color:#C00000}.w.a small{color:#C00000}
.w.bl u{text-decoration:none;border-bottom:1.6px solid #C00000;background:#FFF3F3}
.cj{font-size:12.3px;color:#333;line-height:1.35}
.ks{border-color:#1769AA;background:#EEF5FC}.kv{border-color:#C07000;background:#FFF6E8}.ko{border-color:#2E7D32;background:#EFF7EF}.kp{border-color:#7B2D8E;background:#F8F0FB}.kx{border-color:#888;background:#F6F6F6}
.big .w b{font-size:18px}.big .w small{font-size:12px}.big .cj{font-size:13px}
.q.ri .rw{font-size:13.4px;line-height:1.5;padding:1px 4px 3px;border-top:1px dashed #ccc;margin-top:2px}.q.ri .es{padding-top:1px}
.fx{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:4px 5px}.bx{border:1.6px solid #888;border-radius:7px;padding:2px 9px;text-align:center;background:#fff;line-height:1.25;max-width:230px}.bx b{font-size:15.5px;display:block}.bx small{font-size:11px;color:#444}.bx.h{border-color:#C00000;background:#FFF3F3}.bx.h b{color:#C00000}.pl{font-weight:bold;font-size:15px;color:#555}
.cs{display:flex;gap:5px;justify-content:center;flex-wrap:wrap}.cs>div{border:1.5px solid #bbb;border-radius:7px;padding:2px 8px;text-align:center;color:#777;line-height:1.3;min-width:78px}.cs b{display:block;font-size:14px}.cs small{font-size:10.6px;display:block}.cs .on{border:2.4px solid #C00000;background:#FFF6B3;color:#111}
.fw{display:inline-flex;flex-direction:column;align-items:center;gap:1px}.fw>div{border:1.5px solid #1F4E79;border-radius:7px;padding:2px 10px;background:#fff;font-size:15px;display:flex;align-items:center;gap:8px}.fw small{background:#1F4E79;color:#fff;border-radius:3px;padding:0 6px;font-size:10.6px;white-space:nowrap}.fw>i{color:#C07000;font-weight:bold;line-height:1}
.sk{display:flex;flex-direction:column;gap:6px;align-items:center}
.br{display:grid;gap:3px;justify-content:center}.br>div{display:flex;align-items:center;gap:6px;font-size:12.4px}.br span{width:150px;text-align:right;line-height:1.2}.br i{height:15px;background:#bbb;border-radius:3px}.br i.r{background:#F2A33A}.br b{color:#C00000;font-size:13px;white-space:nowrap}.bt{text-align:center;font-size:11px;color:#555}
.ph{border-collapse:collapse;font-size:12.6px;text-align:left;margin:0 auto}.ph td{border:1px solid #bbb;padding:1px 8px;color:#777}.ph .on td{background:#FFF6B3;color:#111;font-weight:bold;border-color:#C00000}.ph td:first-child{white-space:nowrap}
.vc{display:flex;align-items:center;justify-content:center;gap:12px}.vc>i{font-size:34px;line-height:1.1;font-family:"Noto Color Emoji"}.vc .ch{border:0;background:none}.vc .w b{font-size:22px}.vc .w small{font-size:13px}.vm{font-size:15px;font-weight:bold;text-align:left;max-width:300px}
.ld2{border:1.6px solid #1F4E79;border-radius:7px;padding:3px 7px;margin:0 0 7px}.ld2>b{color:#1F4E79;font-size:13.4px}
.q.ez .km.wd .kf{text-align:left}.q.ez .km.wd .kf .sk,.q.ez .km.wd .kf .fx{justify-content:center}.q.ez .km{margin-bottom:5px}.q.ez .kh{padding:1px 9px;font-size:14px}.q.ez .kn{width:23px;height:23px;font-size:14px}.q.ez .kt{font-size:13.8px;line-height:1.5}.q.ez .ln{margin:1px 0}
.q>.pb .mk .no{margin-right:10px!important}.q.ez .an{font-size:17px}.q.ez .kf{max-width:62%}.q.ez .km.wd .kf{max-width:100%}.q.ez .kb{padding:3px 9px}.q.ez{padding:5px 8px 3px;margin-bottom:7px}
.loc.tight .g{padding:0 1.5px}.loc.tight .g b{font-size:10px;margin-right:0}.loc.tight .g span{min-width:11px;font-size:10px}.loc.tight .t{padding:0 5px}
'''
if MODE['ez']: CSS += '''.page .in{zoom:1;width:734px}.br i{height:12px}.br{gap:1px}.sk{gap:4px}.cs>div{padding:1px 8px}.q.ez .rq{padding:1px 6px;margin-bottom:4px}.q.ez .km{margin-bottom:4px}.q.ez>.rp{min-height:26px}.big .w b{font-size:18.6px}.big .w small{font-size:12.4px}.w small{font-size:10.8px}.q.ez .kt{font-size:14.2px}.cj{font-size:12.8px}.q.ez .rq .cr{max-height:none}
'''
