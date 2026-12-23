"""歴史の学校ワークを組む部品（くわしい解説だけ。やさしい解説は作らない＝先生の指示 2026-12-23「丁寧な解説はいらない」）。
 座標は**幅860px**のページ画像（view の確認画像）で書く。中で760に直す。
 COL(はじめの番号, x, y, 間, '答え|答え|…')＝番号が等間隔でならぶ所。答えが辞書（kh.py）にあれば説明が入る。なければ '答え＝説明'。
 Q(番号, x, y, 答え[, 説明, 図])＝1問。"""
import sk, rk, sr
from sk import *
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
