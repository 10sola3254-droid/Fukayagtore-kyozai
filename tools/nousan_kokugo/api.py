"""解説の中身（s2026_N.py）を書くための部品。"""
DAI = {}      # id -> dict
QS = []       # 小問の並び

def Dai(id, title, pages, intro=None, kobun=None, listpages=None, flows=None):
    """pages：本文のさがす範囲（ページ番号）。listpages：本文一覧に載せる [(page, 段 or None)]。"""
    DAI[id] = dict(id=id, title=title, pages=pages, intro=intro, kobun=kobun, flows=flows,
                   listpages=listpages if listpages is not None else [((pp[0] if isinstance(pp, tuple) else pp), None) for pp in pages])

def B(t, tag=None, p=None, rects=None, tol=None): return dict(k='bou', t=t, tag=tag, p=p, rects=rects, tol=tol)
def E(t, tag=None, p=None, rects=None, chip=True, tol=None): return dict(k='ev', t=t, tag=tag, p=p, rects=rects, chip=chip, tol=tol)

def Q(dai, no, ask, m=(), **kw):
    """kw: j（判定の種類 s/d/n を選択肢順）, miss（間違えやすい）, go（関連する語句）, how（解き方の1行）,
    steps（[(見出し, 本文)] で r4 の考え方を置きかえ）, left（左に足すHTML）, prob/choices/ans/rule（r4 の上書き）,
    r4（r4 の小問番号がちがうとき）, img=False（切り出しなし）"""
    QS.append(dict(dai=dai, no=no, ask=ask, m=list(m), **kw))
