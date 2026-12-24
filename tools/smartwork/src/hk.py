"""歴史の学校ワークを組む部品。やさしい解説は hz.py が自動で図を組む（2026-12-24 先生の指示：歴史もやさしい解説を。文字は少なく図で）。
 座標は**幅860px**のページ画像（view の確認画像）で書く。中で760に直す。
 COL(はじめの番号, x, y, 間, '答え|答え|…')＝番号が等間隔でならぶ所。答えが辞書（kh.py）にあれば説明が入る。なければ '答え＝説明'。
 Q(番号, x, y, 答え[, 説明, 図])＝1問。"""
import sk, rk, sr
from sk import *
import hz
sk.HT.update(ef=hz.efh, cp=hz.cph, tl=hz.tlh); rk.item = hz.item; rk.CSS += hz.CSS
_render = rk.render
def _r2():
    n0 = len(rk.SECS); _render()
    if rk.MODE['ez']:
        for j in range(n0, len(rk.SECS)): rk.SECS[j] = (*rk.SECS[j][:3], hz.render_pair(rk.SECS[j][3]))
rk.render = _r2
u8 = lambda v: None if v is None else round(v * 760 / 860)
def HD(name, p, x, y, title, xr, b, col=None, f=(), xl=None): sk.D(name, p, u8(x), u8(y), title, xr=u8(xr), b=u8(b), col=col, xl=u8(xl if xl is not None else x), f=[(t[0], *map(u8, t[1:])) for t in f])
def Q(lab, x, y, a, why=None, fig=None, p=None): sk.i(lab, u8(x), u8(y), a, why, fig, p=p)
LB = MARU
def COL(lab, x, y, dy, s, p=None, lb=None):
    n = (lb or LB).index(lab)
    for j, t in enumerate(s.split('|')):
        a, _, w = t.strip().partition('＝'); f = None
        if '〔' in w: w, f = w[:-1].split('〔')
        Q((lb or LB)[n + j], x, y + dy * j, a, w or None, f, p=p)
def dic(s):
    for l in s.strip().split('\n'):
        if '::' not in l: continue
        w, d, *f = [t.strip() for t in l.split('::')]; k(w, d, None, f[0].replace('\\n', '\n') if f else None)
def MZ(n, p, x, y, title, xr, b, ax, ay, dy, s, lb=None):
    """「まず確認」：番号が解答らんに等間隔でならぶ所。大問の名前は「まず1」"""
    HD('まず' + n, p, x, y, title, xr, b, col=1); COL('①', ax, ay, dy, s, lb=lb)
def QQ(s, x, xs={}):
    """1行に1問：'(1) 520 答え＝説明'（説明がなければ辞書）。ページが変わる問は '(2)@4,78 57 答え'"""
    for l in s.strip().split('\n'):
        a, y, t = l.strip().split(' ', 2); p = None; X = x
        if '@' in a: a, q = a.split('@'); q = q.split(','); p = int(q[0]); X = int(q[1])
        t, _, w = t.partition('＝＝'); f = None
        if '〔' in w: w, f = w.rstrip('〕').split('〔')
        Q(a, X, int(y), t.strip(), w.strip() or None, f, p=p)
def SQ(t):
    """図の中に番号がちらばる所：'① 162,227 答え＝＝説明' を1行に1つ"""
    for l in t.strip().split('\n'):
        a, xy, s = l.strip().split(' ', 2); x, y = map(int, xy.split(',')); s, _, w = s.partition('＝＝'); Q(a, x, y, s.strip(), w.strip() or None)
def G(p, nx, ny, nxr, nb, ts, mx, my, ms, gt=None):
    """左ページ：年表・地図・教科書のまとめ。gt＝まとめ [(番号,x,y,題,xr,b,問)]"""
    HD('年表', p, nx, ny, '年表でまとめよう', nxr, nb, col=1); SQ(ts)
    HD('地図', p, nx, nb + 15, '地図を完成させよう', nxr, 1165, col=2); SQ(f'④ {mx},{my} {ms}')
    for n, x, y, t, xr, b, s in gt: HD('まとめ' + n, p, x, y, t, xr, b, col=1); SQ(s)
