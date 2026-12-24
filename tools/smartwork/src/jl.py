"""地理（日本）のワーク用：1行に1語をならべる書き方。三尻中・幡羅中などで共通。
 CK(大問の名前, 題, ページ, (x0,y0,x1,y1), 色, 項目, f=続きの範囲)  … 文や解答らんの番号。切り抜きなしの2列カードにする
   項目は1行に '番号 x,y 答え＝＝説明〔図〕'。説明がなければ辞書（kg.py・kj.py）。'＝＝=言葉' なら、その言葉の説明を使う。別のページは '番号@ページ x,y …'
 YL(番号のはじめ, x, 'y y y…' か 'はじめ-おわり*個数', '答え|答え…')  … 解答らんが縦にならぶとき、項目の行を作る"""
from hk import *
import rk, sk
def YL(n, x, ys, ans, p=None):
    Y = []
    for t in ys.split():
        if '*' in t: r, c = t.split('*'); a, b = map(float, r.split('-')); c = int(c); Y += [a + (b - a) * j / (c - 1) for j in range(c)]
        else: Y.append(float(t))
    A = [a.strip() for a in ans.strip().split('|')] if '\n' not in ans.strip() else [a.strip() for a in ans.strip().split('\n')]
    assert len(A) == len(Y), (len(A), len(Y), A[0])
    return ''.join(f'{rk.M99[n - 1 + j]}{f"@{p}" if p else ""} {x},{y:.0f} {a}\n' for j, (a, y) in enumerate(zip(A, Y)))
def CK(name, ttl, p, reg, col, items, f=(), card=True):
    HD(name, p, reg[0], reg[1], ttl, reg[2], reg[3], col=col, f=f)
    for l in items.strip().split('\n'):
        a, xy, s = l.strip().split(' ', 2); q = None
        if '@' in a: a, q = a.split('@'); q = int(q)
        X, Y = map(int, xy.split(',')); s, _, w = s.partition('＝＝'); w = w.strip(); g = None
        if '〔' in w: w, g = w.rstrip('〕').split('〔')
        if w.startswith('='): k_ = K.get(w[1:]) or (sk.MISS.append(w), ('？', None, None))[1]; Q(a, X, Y, s.strip(), k_[0], g or k_[2], p=q)
        else: Q(a, X, Y, s.strip(), w or None, g, p=q)
    rk.U[-1]['D'][-1]['card' if card else 'nocrop'] = True      # card=False：問題文は大問の切り抜きだけ（解答らんの切り抜きは出さない）
def IMI(n, p, y, x, b, a, w, xr=780):
    """「用語の意味を書こう！」：1問だけの大問。y＝問題文の高さ、b＝わくの下"""
    HD('意味' + n, p, x, y - 32, '用語の意味を書こう！', xr, b, col=3); f = None
    if '〔' in w: w, f = w.rstrip('〕').split('〔')
    Q('答え', x + 30, y, a, w, f)
