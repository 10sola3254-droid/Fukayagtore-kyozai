"""理科の学校ワークの「ふりがな」（2026-12-23 先生の指示：中1・中2 理科の解説は、漢字すべてにふりがな）。
 HT(html) が、文章・見出し・答え・表の漢字すべてに <ruby>、図（svg）の中の字には <tspan data-y="よみ"> を付ける（図のふりがなは build.py の JS＝SVGJS がかく）。
 1. fk_dic.txt（1行に「言葉 よみ」をいくつでも。長い言葉から順に当てる）  2. 数＋単位は CNT  3. のこりは fugashi（unidic-lite）。
 読みの確認：python3 fk.py 単元のhtml… で「言葉 よみ 回数 前後の文」の一覧を出す。まちがいは fk_dic.txt に足す。
 社会（sr.py）は、むずかしい漢字だけ。理科は全部なので別にしてある。"""
import re, os, sys, html as H_
import sr
HERE = os.path.dirname(os.path.abspath(__file__)); KJ = sr.KJ; rb = sr.rb; hira = sr.hira
D = {}
for l in open(os.path.join(HERE, 'fk_dic.txt'), encoding='utf-8'):
    a = l.split('#')[0].split()
    assert len(a) % 2 == 0, l
    for i in range(0, len(a), 2): D[a[i]] = a[i + 1]
MX = max(map(len, D), default=1); USED = {}; BAD = set(); _P = {}; _tg = None; _C = {}
def _cnt(n, c):
    """数＋単位の読み（1本＝ぽん、3本＝ぼん、5分＝ふん、1分＝ぷん）"""
    e = n[-1]; dec = '.' in n
    if c == '本': return 'ほん' if dec or e in '24579' else 'ぼん' if e == '3' else 'ぽん'
    if c == '分': return 'ふん' if e in '2579' else 'ぷん'
    if c == '杯': return 'はい' if e in '24579' else 'ばい' if e == '3' else 'ぱい'
    return dict(秒='びょう', 時='じ', 度='ど', 回='かい', 倍='ばい', 個='こ', 枚='まい', 月='がつ', 年='ねん', 日='にち', 番='ばん', 点='てん', 段='だん', 層='そう', 周='しゅう', 組='くみ', 種='しゅ', 目='め', 人='にん', 等='とう', 列='れつ', 行='ぎょう', 級='きゅう', 位='い', 割='わり', 字='じ', 方='ほう', 色='しょく', 歩='ほ', 台='だい', 階='かい', 次='じ', 号='ごう', 億='おく', 万='まん', 千='せん', 百='ひゃく')[c]
CN = re.compile(r'([0-9０-９]+(?:\.[0-9]+)?)(?!分の[0-9])([本分杯秒時度回倍個枚月年日番点段層周組種目人等列行級位割字方色歩台階次号億万千百])')
# 前後の言葉で読みが決まるもの：( ) の中の字に、よみ
CTX = [(re.compile(a), b) for a, b in [
    (r'[ァ-ヶA-Za-z0-9)）](間)(?!に合|にあ)', 'かん'), (r'分（(間)）', 'かん'), (r'(間)(?=に合)', 'ま'), (r'(?:m³|気)(中)(?=の|に)', 'ちゅう'), (r'(中)(?=くらい|かっこ)', 'ちゅう'), (r'岩、(中)(?= → )', 'ちゅう'),
    (r'②(軽)(?!い|く)', 'かる'), (r'③(低)(?!い|く)', 'ひく'), (r'その(後)(?=、|は)', 'ご'), (r'(?:秒|分|時間|日|年) ?(後)', 'ご'), (r'(導)（みち', 'みちび'), (r'[ァ-ヶA-Z] ?(波)', 'は'),
    (r'(露)（あらわ', 'あらわ'), (r'(成)（でき', 'でき'), (r'(透)（す', 'す'), (r'(多)(?=く巻)', 'おお')]]
def spans(s):
    """[(始め, 終わり, よみ)…]。漢字の所だけ"""
    if s in _C: return _C[s]
    global _tg
    o = []; free = [True] * len(s)
    def put(a, w, y):
        USED.setdefault((w, y), []).append(s[max(0, a - 7):a + len(w) + 7].replace('\n', '｜'))
        for m in re.finditer(r'<ruby>(.*?)<rt>(.*?)</rt></ruby>|(.)', rb(w, y), re.S):
            if m[1]: o.append((a, a + len(m[1]), m[2])); a += len(m[1])
            else: a += 1
    for r, y in CTX:
        for m in r.finditer(s):
            if free[m.start(1)]: put(m.start(1), m[1], y); free[m.start(1)] = False
    i = 0
    while i < len(s):
        if not free[i]: i += 1; continue
        for n in range(min(MX, len(s) - i), 0, -1):
            w = s[i:i + n]
            if n > 1 and w in D and all(free[i:i + n]):
                put(i, w, D[w]); free[i:i + n] = [False] * n; i += n; break
        else: i += 1
    for m in CN.finditer(s):
        a = m.start(2)
        if not free[a]: continue
        y = _cnt(m[1], m[2])
        if m[2] == '日' and (int(float(m[1])) in range(2, 11) or m[1] in ('14', '24')): y = 'か'
        if m[2] == '年' and s[a + 1:a + 2] == '中': free[a + 1] = False; put(a + 1, '中', 'じゅう')
        put(a, m[2], y); free[a] = False
        if s[a + 1:a + 2] in ('後', '間') and s[a + 1:a + 2]: put(a + 1, s[a + 1], 'ご' if s[a + 1] == '後' else 'かん'); free[a + 1] = False
    i = 0
    while i < len(s):
        if not free[i]: i += 1; continue
        j = i
        while j < len(s) and free[j]: j += 1
        g = s[i:j]
        if KJ.search(g):
            if _tg is None: import fugashi; _tg = fugashi.Tagger()
            p = 0
            for t in _tg(g):
                w = t.surface; p = g.index(w, p); y = getattr(t.feature, 'kana', None)
                if KJ.search(w):
                    q = i + p
                    if len(w) == 1 and w in D and not (q and KJ.match(s[q - 1]) or q + 1 < len(s) and KJ.match(s[q + 1])): y = D[w]
                    if y and y != '*': put(i + p, w, hira(y))
                    else: BAD.add((w, s[max(0, i + p - 8):i + p + 8]))
                p += len(w)
        i = j
    r = []
    for a, b, y in sorted(o):      # となりの熟語はまとめる（火山＋噴出＋物 → かざんふんしゅつぶつ）。長いものは分けたまま
        if r and r[-1][1] == a and b - r[-1][0] <= 6: r[-1] = (r[-1][0], b, r[-1][2] + y)
        else: r.append((a, b, y))
    _C[s] = r; _P[s] = sorted(o); return r
ON = {}      # 1字の読み（太字の切れ目で言葉が分かれるとき用）
def cut(w, y, k):
    """言葉 w（よみ y）を k 字目で分けたときの、前の字の読みの長さ"""
    for a, b in SPL.items():
        if a == w: return len(b.split('・')[0]) if k == 1 and b.count('・') else len(''.join(b.split('・')[:k]))
    BAD.add((w[:k] + '|' + w[k:], y)); return None
SPL = {}
for l in open(os.path.join(HERE, 'fk_dic.txt'), encoding='utf-8'):
    for x in re.findall(r'(\S+)=(\S+)', l.partition('#切')[2]): SPL[x[0]] = x[1]
INL = re.compile(r'</?(?:b|sup|sub)\b[^>]*>')
def _run(ts, f):
    """ts＝[文字／行内タグ…]。タグをまたいでも言葉としてつなげて読む"""
    txt = ''; at = []
    for t in ts:
        if t[0] == '<': at.append((len(txt), t))
        else: txt += H_.unescape(t)
    if not KJ.search(txt): return ''.join(ts)
    S = []
    L = []
    for t in spans(txt):      # 太字の切れ目が中にあるときは、まとめる前の熟語ごとに
        L += [q for q in _P[txt] if t[0] <= q[0] < t[1]] if any(t[0] < p < t[1] for p, _ in at) else [t]
    for a, b, y in L:
        for p, _ in at:
            if a < p < b:
                n = cut(txt[a:b], y, p - a)
                if n is not None: S.append((a, p, y[:n])); a, y = p, y[n:]
        S.append((a, b, y))
    o = ''; p = 0; at = at[:]
    def flush(e, last=False):
        nonlocal p, o
        while at and (at[0][0] < e or (at[0][0] == e and (last or at[0][1][1] == '/'))):
            q, t = at.pop(0); o += H_.escape(txt[p:q], quote=False) + t; p = q
        o += H_.escape(txt[p:e], quote=False); p = e
    for a, b, y in S:
        flush(a); 
        while at and at[0][0] == a: o += at.pop(0)[1]
        o += f(H_.escape(txt[a:b], quote=False), y); p = b
        while at and at[0][0] < b: o += at.pop(0)[1]      # 分けられなかった切れ目は、言葉のあとへ（BAD に出る）
    flush(len(txt), True); return o
RUBY = lambda w, y: f'<ruby>{w}<rt>{y}</rt></ruby>'
TS = lambda w, y: f'<tspan data-y="{y}">{w}</tspan>'
VT = {}      # 1字ずつ縦にならべた言葉（グラフの縦じく）：字ごとの読み
for l in open(os.path.join(HERE, 'fk_dic.txt'), encoding='utf-8'):
    for a, b in re.findall(r'(\S+?)=(\S+)', l.partition('#縦')[2]): VT[a] = b.split('・')
def _svg(s):
    P = re.split(r'(<text\b[^>]*>.*?</text>)', s, flags=re.S); K = [k for k in range(1, len(P), 2)]
    ch = lambda k: re.sub(r'<[^>]+>', '', P[k]); one = ''.join(c if len(c) == 1 else '\n' for c in map(ch, K)); done = set()
    for w, y in VT.items():
        for m in re.finditer(re.escape(w), one):
            for n in range(len(w)):
                k = K[m.start() + n]; done.add(k)
                if KJ.match(w[n]): P[k] = P[k].replace(f'>{w[n]}<', f'><tspan data-v="1" data-y="{y[n]}">{w[n]}</tspan><')
    for k in K:
        if k not in done: P[k] = re.sub(r'(<text\b[^>]*>)(.*)(</text>)', lambda m: m[1] + ''.join(x if x[:1] == '<' or not x else _run([x], TS) for x in re.split(r'(<[^>]+>)', m[2])) + m[3], P[k], flags=re.S)
    return ''.join(P)
def HT(h):
    o = []; run = []
    def end():
        if run: o.append(_run(run, RUBY)); run.clear()
    for t in re.findall(r'<svg.*?</svg>|<ruby>.*?</ruby>|<[^>]+>|[^<]+', h, flags=re.S):
        if t[:4] == '<svg': end(); o.append(_svg(t))
        elif t[0] == '<' and not INL.fullmatch(t): end(); o.append(t)
        else: run.append(t)
    end(); return ''.join(o)
CSS = """ruby{ruby-align:center}rt{font-size:7.6px;line-height:1.08;font-weight:normal;letter-spacing:0;color:#333}.r rt,.ra rt,.an rt{color:#a01010}.an rt,.ra rt{font-size:8.6px}.bw rt,.loc rt,.an i rt,.rl>b rt,.yz>b rt,.us>b rt,.hm>b rt{color:inherit}.g rt{color:inherit}
.rw,.kt,.sb .tx{line-height:1.85!important}.us,.yz,.hm{line-height:1.85}.loc .t{line-height:1.25}.bw{line-height:1.5;padding:5px 12px 1px!important}.sh,.kh{line-height:1.6}.loc .t rt{font-size:7px}.ft ruby rt{font-size:6px}td,th{line-height:1.6}
.fr>span:last-child ruby{ruby-position:under}
.no rt{color:#fff!important;font-size:6.5px}.no:has(ruby){padding-top:7px!important}
.q.ri .ra{margin-left:34px}
.again .tx:before{content:"もんだい（もういちど）"!important}"""
# 図の中のふりがな：字の上（だめなら下・横）の、ほかの字と重ならない所に小さくかく。図の上にはみ出すときは viewBox を広げる
SVGJS = r"""()=>{const NS='http://www.w3.org/2000/svg';let n=0;const bad=[];
 const hit=(a,b)=>Math.max(0,Math.min(a[2],b[2])-Math.max(a[0],b[0]))*Math.max(0,Math.min(a[3],b[3])-Math.max(a[1],b[1]));
 document.querySelectorAll('svg').forEach(S=>{const Y=[...S.querySelectorAll('tspan[data-y]')];if(!Y.length)return;
  const inv=S.getScreenCTM().inverse(),sc=(e,x,y)=>{const m=inv.multiply(e.getScreenCTM());return [m.a*x+m.c*y+m.e,m.b*x+m.d*y+m.f]};
  const box=(e,b)=>{const P=[[b[0],b[1]],[b[2],b[1]],[b[0],b[3]],[b[2],b[3]]].map(p=>sc(e,...p));return [Math.min(...P.map(p=>p[0])),Math.min(...P.map(p=>p[1])),Math.max(...P.map(p=>p[0])),Math.max(...P.map(p=>p[1]))]};
  const T=[...S.querySelectorAll('text')].filter(t=>t.textContent.trim()).map(t=>{const N=t.getNumberOfChars(),F=parseFloat(getComputedStyle(t).fontSize),a=t.getExtentOfChar(0),z=t.getExtentOfChar(N-1);const c=(a.y+a.height/2);return [t,box(t,[a.x,c-F*.44,z.x+z.width,c+F*.44])]});
  const used=[];let vb=S.viewBox.baseVal,top=0,bot=0,lf=0,rt=0;const W=vb&&vb.width?[vb.x,vb.y,vb.x+vb.width,vb.y+vb.height]:null;
  Y.forEach(s=>{const t=s.closest('text'),F=parseFloat(getComputedStyle(t).fontSize),N=s.getNumberOfChars(),a=s.getExtentOfChar(0),z=s.getExtentOfChar(N-1);
   const x0=a.x,x1=z.x+z.width,cy=a.y+a.height/2,y=s.dataset.y,L=y.length;let best=null;
   for(const k of [.5,.44,.39]){const r=Math.max(k*F,4.6),full=L*r,w=Math.min(full,Math.max(full*.74,x1-x0+F*.34));
    const cand=s.dataset.v?[[(x0-w/2-1.2),cy+r*.36]]:[[(x0+x1)/2,cy-F*.5-r*.12],[(x0+x1)/2,cy+F*.5+r*.86]];
    cand.forEach(([cx,by],i)=>{const b=box(t,[cx-w/2,by-r*.8,cx+w/2,by+r*.1]);let h=i*.8+(.5-k)*9;
      T.forEach(([o,q])=>{if(o!==t)h+=hit(b,q)*1.0});used.forEach(q=>h+=hit(b,q)*1.6);
      if(W)h+=(Math.max(0,W[0]-1-b[0])+Math.max(0,b[2]-W[2]-1))*3;
      if(!best||h<best.h-.01)best={h,cx,by,r,w,b,L}})}
   const g=document.createElementNS(NS,'text'),q=best,col=getComputedStyle(t).fill;const m=col.match(/\d+/g).map(Number),lum=(m[0]*3+m[1]*6+m[2])/10;
   Object.entries({x:q.cx,y:q.by,'font-size':q.r,'text-anchor':'middle',fill:lum>170?'#222':col,stroke:'#fff','stroke-width':q.r*.32,'stroke-linejoin':'round','paint-order':'stroke','font-weight':'normal','class':'yr'}).forEach(([k,v])=>g.setAttribute(k,v));
   if(q.w<q.L*q.r-.1){g.setAttribute('textLength',q.w);g.setAttribute('lengthAdjust','spacingAndGlyphs')}
   const tr=t.getAttribute('transform');if(tr)g.setAttribute('transform',tr);g.dataset.t=y;s.__g=g;(t.__a=t.__a||[]).push(g);used.push(q.b);n++;
   if(q.h>14)bad.push(t.textContent.slice(0,14)+'('+y+') '+q.h.toFixed(0));
   if(W){top=Math.max(top,W[1]-q.b[1]);bot=Math.max(bot,q.b[3]-W[3]);lf=Math.max(lf,W[0]-q.b[0]);rt=Math.max(rt,q.b[2]-W[2])}});
  S.querySelectorAll('text').forEach(t=>{if(t.__a)t.after(...t.__a)});S.querySelectorAll('text.yr').forEach(g=>g.textContent=g.dataset.t);
  if(W&&(top>0||bot>0||lf>0||rt>0)){const w0=vb.width,h0=vb.height,w=w0+lf+rt,h=h0+top+bot,kw=parseFloat(S.getAttribute('width'))/w0||1,kh=parseFloat(S.getAttribute('height'))/h0||1;
   S.setAttribute('viewBox',[vb.x-lf,vb.y-top,w,h].join(' '));if(S.getAttribute('width'))S.setAttribute('width',w*kw);if(S.getAttribute('height'))S.setAttribute('height',h*kh)}
 });return [n,bad]}"""
if __name__ == '__main__':
    for f in sys.argv[1:]: HT(re.sub(r' data-g=\'[^\']*\'|src="data:[^"]*"', '', open(f, encoding='utf-8').read()))
    for (w, y), c in sorted(USED.items()): print(w, y, len(c), *sorted(set(c), key=lambda x: hash(x))[:3], sep='\t')
    for b in sorted(BAD): print('⚠', *b)
