import re,html,functools
import os
OCR=os.path.join(os.path.dirname(os.path.abspath(__file__)),'y'+os.environ['TSY'],'ocr','p%d.hocr')
from html.parser import HTMLParser
class _P(HTMLParser):
    def __init__(s): super().__init__(); s.words=[]; s.depth=0; s.cur=None
    def handle_starttag(s,tag,attrs):
        d=dict(attrs)
        if s.cur is not None: s.depth+=1; return
        if d.get('class')=='ocrx_word':
            bb=re.search(r'bbox (\d+) (\d+) (\d+) (\d+)',d['title']).groups()
            s.cur=[tuple(map(int,bb)),'']; s.depth=0
    def handle_endtag(s,tag):
        if s.cur is None: return
        if s.depth>0: s.depth-=1; return
        s.words.append(s.cur); s.cur=None
    def handle_data(s,data):
        if s.cur is not None: s.cur[1]+=data
@functools.lru_cache(None)
def chars(p):
    P=_P(); P.feed(open(OCR%p).read())
    out=[]
    for (x0,y0,x1,y1),t in P.words:
        t=re.sub(r'\s','',t)
        if not t: continue
        n=len(t)
        vert = (y1-y0) >= (x1-x0)*0.8 or n==1
        for k,ch in enumerate(t):
            if vert:
                out.append((ch,x0,int(y0+(y1-y0)*k/n),x1,int(y0+(y1-y0)*(k+1)/n)))
            else:
                out.append((ch,int(x0+(x1-x0)*k/n),y0,int(x0+(x1-x0)*(k+1)/n),y1))
    return out
NORM=str.maketrans({'，':'、','．':'。','　':'',' ':''})
def find(p,target,maxerr=None):
    """semi-global edit-distance match; returns list of boxes"""
    cs=chars(p); S=[c[0] for c in cs]; T=target.translate(NORM).replace(' ','')
    n,m=len(S),len(T)
    prev=[0]*(n+1)
    starts=list(range(n+1))
    for i in range(1,m+1):
        cur=[i]+[0]*n; cst=[0]*(n+1)
        for j in range(1,n+1):
            sub=prev[j-1]+(0 if S[j-1]==T[i-1] else 1)
            de=prev[j]+1; ins=cur[j-1]+1
            if sub<=de and sub<=ins: cur[j]=sub; cst[j]=starts[j-1]
            elif de<=ins: cur[j]=de; cst[j]=starts[j]
            else: cur[j]=ins; cst[j]=cst[j-1]
        prev=cur; starts=cst
    best=min(range(1,n+1),key=lambda j:prev[j])
    err=prev[best]; s=starts[best]
    if maxerr is None: maxerr=max(2,len(T)*0.35)
    if err>maxerr: raise ValueError(f'p{p} not found ({err}/{len(T)}): {target} ~ {"".join(S[s:best])}')
    return cs[s:best],err,''.join(S[s:best])
def columns(boxes,gap=None):
    """group boxes into vertical columns -> list of (x0,y0,x1,y1)"""
    cols=[]
    for ch,x0,y0,x1,y1 in boxes:
        cx=(x0+x1)/2
        if cols and abs(cx-cols[-1]['cx'])<25:
            c=cols[-1]; c['x0']=min(c['x0'],x0);c['x1']=max(c['x1'],x1);c['y0']=min(c['y0'],y0);c['y1']=max(c['y1'],y1)
        else: cols.append(dict(cx=cx,x0=x0,x1=x1,y0=y0,y1=y1))
    return [(c['x0'],c['y0'],c['x1'],c['y1']) for c in cols]
if __name__=='__main__':
    import sys
    b,e,s=find(int(sys.argv[1]),sys.argv[2]); print(e,s); print(columns(b))

def align(p, target):
    """semi-global alignment; returns list of (target_index, char_index) exact matches."""
    cs = chars(p); S = [c[0] for c in cs]; T = target.translate(NORM)
    n, m = len(S), len(T)
    import array
    D = [array.array('i', [0] * (n + 1))]
    for i in range(1, m + 1):
        prev = D[-1]; cur = array.array('i', [i] + [0] * n); ti = T[i - 1]
        for j in range(1, n + 1):
            a = prev[j - 1] + (0 if S[j - 1] == ti else 1)
            b = prev[j] + 1; c = cur[j - 1] + 1
            cur[j] = a if a <= b and a <= c else (b if b <= c else c)
        D.append(cur)
    j = min(range(1, n + 1), key=lambda j: D[m][j]); err = D[m][j]
    i = m; pairs = []
    while i > 0 and j > 0:
        if D[i][j] == D[i - 1][j - 1] + (0 if S[j - 1] == T[i - 1] else 1):
            if S[j - 1] == T[i - 1]: pairs.append((i - 1, j - 1))
            i -= 1; j -= 1
        elif D[i][j] == D[i - 1][j] + 1: i -= 1
        else: j -= 1
    if err > max(2, m * 0.4): raise ValueError(f'p{p} not found {err}/{m}: {target}')
    return pairs[::-1], err

@functools.lru_cache(None)
def grid(p):
    cs = chars(p)
    # 列：文字の中心xで束ねる
    xs = sorted(((c[1] + c[3]) / 2, k) for k, c in enumerate(cs))
    groups = []
    for x, k in xs:
        if groups and x - groups[-1][-1][0] < 28: groups[-1].append((x, k))
        else: groups.append([(x, k)])
    groups = [g for g in groups if len(g) >= 6]
    cols = sorted([sum(x for x, _ in g) / len(g) for g in groups], reverse=True)  # 右→左
    hs = sorted(c[4] - c[2] for c in cs if 20 < c[4] - c[2] < 70)
    pitch = hs[len(hs) // 2]
    tops = sorted(min(cs[k][2] for _, k in g) for g in groups)
    bots = sorted(max(cs[k][4] for _, k in g) for g in groups)
    return cols, pitch, tops, bots

def cells(p, target, ytop=None, lmax=None):
    """target の各文字のマス (列のx中心, y0, y1) を返す。"""
    pairs, err = align(p, target)
    cs = chars(p); cols, pitch, tops, bots = grid(p)
    if ytop is None:
        # このあたりの列の上端（いちばん多い値）
        ytop = tops[len(tops) // 4]
    if lmax is None:
        lmax = round((bots[len(bots) * 3 // 4] - ytop) / pitch)
    def colidx(x): return min(range(len(cols)), key=lambda k: abs(cols[k] - x))
    # 各一致文字の通し位置 = 列*lmax + 行 - 目標の位置 → 開始位置の推定（多数決）
    votes = {}
    for ti, cj in pairs:
        c = cs[cj]; ci = colidx((c[1] + c[3]) / 2)
        row = int(((c[2] + c[4]) / 2 - ytop) // pitch)
        s = ci * lmax + row - ti
        votes[s] = votes.get(s, 0) + 1
    start = max(votes, key=lambda s: (votes[s], -abs(s)))
    out = []
    for k in range(len(target.translate(NORM))):
        pos = start + k; ci, row = divmod(pos, lmax)
        if 0 <= ci < len(cols):
            out.append((cols[ci], ytop + row * pitch, ytop + (row + 1) * pitch, ci))
    return out, pitch

def segs(p, target, **kw):
    cl, pitch = cells(p, target, **kw)
    res = {}
    for x, y0, y1, ci in cl:
        r = res.setdefault(ci, [x, y0, y1]); r[1] = min(r[1], y0); r[2] = max(r[2], y1)
    w = pitch * 0.62
    return [(x - w, y0, x + w, y1) for ci, (x, y0, y1) in sorted(res.items())]

import numpy as np
from PIL import Image
ROTP = os.path.join(os.path.dirname(os.path.abspath(__file__)),'y'+os.environ['TSY'],'rot','p%d.png')
@functools.lru_cache(None)
def ink(p):
    return np.array(Image.open(ROTP % p).convert('L')) < 110

@functools.lru_cache(None)
def bands(p, y0=300, y1=1650):
    b = ink(p); prof = b[y0:y1, :].sum(0)
    out = []; inb = False
    for x, v in enumerate(prof):
        if v > 15 and not inb: inb = True; s = x
        elif v <= 15 and inb:
            inb = False
            if x - s >= 22: out.append((s, x))
    # 列の上端・下端（インクの最初と最後）
    res = []
    for a, c in out:
        col = b[:, a:c].sum(1); col[:90] = 0; ys = np.nonzero(col > 1)[0]  # 上のはしの影は数えない
        res.append([a, c, int(ys.min()), int(ys.max())])
    res.sort(key=lambda r: -r[0])  # 右→左
    return res

PITCH = 36.3
PITCHES = [x / 2 for x in range(66, 92)]  # 33〜45.5：ページごとに文字の大きさがちがうので、いちばん票がそろう値を使う
def cells2(p, target, pitch=None):
    pairs, err = align(p, target)
    cs = chars(p); B = bands(p)
    tops = np.array([r[2] for r in B]); bots = np.array([r[3] for r in B])
    def bandof(x):
        for k, (a, c, t, bt) in enumerate(B):
            if a - 12 <= x <= c + 12: return k
        return min(range(len(B)), key=lambda k: abs((B[k][0] + B[k][1]) / 2 - x))
    def ytop(k):
        lo, hi = max(0, k - 4), min(len(B), k + 5)
        return float(np.median(tops[lo:hi]))
    def ybot(k):
        lo, hi = max(0, k - 4), min(len(B), k + 5)
        return float(np.median(bots[lo:hi]))
    def run(pitch):
        def lmax(k): return int(round((ybot(k) - ytop(k)) / pitch))
        def back(k, r, t):
            while t > 0:
                if r > 0: r -= 1
                else:
                    k -= 1
                    if k < 0: return None
                    r = lmax(k) - 1
                t -= 1
            return (k, r)
        votes = {}
        for ti, cj in pairs:
            c = cs[cj]; k = bandof((c[1] + c[3]) / 2)
            row = int(((c[2] + c[4]) / 2 - ytop(k)) // pitch)
            st = back(k, row, ti)
            if st: votes[st] = votes.get(st, 0) + 1
        if not votes: return 0, None, lmax
        best = max(votes, key=votes.get)
        return votes[best], best, lmax
    if pitch is None:
        res = [(run(pt), pt) for pt in PITCHES]
        top = max(r[0][0] for r in res)
        # 票が同じなら 36.3 にいちばん近い値
        (_, (k, r), lmax), pitch = min([x for x in res if x[0][0] == top], key=lambda x: abs(x[1] - PITCH))
    else:
        _, (k, r), lmax = run(pitch)
    n = len(target.translate(NORM)); out = []
    for _ in range(n):
        if r >= lmax(k): k += 1; r = 0
        if k >= len(B): break
        a, c = B[k][0], B[k][1]; yt = ytop(k)
        out.append((a, c, yt + r * pitch, yt + (r + 1) * pitch, k))
        r += 1
    return out

def segs2(p, target):
    res = {}
    for a, c, y0, y1, k in cells2(p, target):
        r = res.setdefault(k, [a, c, y0, y1]); r[2] = min(r[2], y0); r[3] = max(r[3], y1)
    return [tuple(v) for k, v in sorted(res.items())]
