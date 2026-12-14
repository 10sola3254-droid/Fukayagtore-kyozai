# 確認問題→解答→チェックテスト→解答 を組み立てる共通部分（2026-12 中1図形 演習教材）
import asyncio
from common import *

REDO = ('<div class="blue"><div class="t">解き直しのしかた</div>□ ① ×の問題の解説を読んで、どこで間違えたか見つける　□ ② 解説をかくして、ノートにもう一度自分で解く　'
        '□ ③ 解けたら記録表「解き直し」に✓　□ ④ ×だった番号と同じ番号のチェックテストを解く</div>')

import re as _re
def aq(U, i, q, ans, st, miss, fig="", go=True, p=None):
    if fig: q = _re.sub(r'<div class="fig"><svg.*?</svg></div>', '', q, flags=_re.S)
    lab = f'<span class="go">×だったら → チェックテスト{CIRC[i]}へ</span>' if go else f'<span class="go2">まだ×なら → p.{p}（{U[i]}）を読み直す</span>'
    f = f'<div style="flex:0 0 auto">{fig}</div>' if fig else ""
    return (f'<div class="aq">{lab}<b>{CIRC[i]}</b><span class="utag">{U[i]}</span><div class="re">{q}</div>'
            f'<div class="row" style="align-items:center">{f}<div><span class="ansl">答え</span><span class="ans">{ans}</span>{st}</div></div>'
            f'<div class="miss" style="margin:2px 0"><span class="t">間違えやすい！</span> {miss}</div></div>')

def run(NAME, TITLE, U, EXPL, Q, QA, QSPLIT, T, TA, TSPLIT, PTS, lead="次の問いに答えなさい。", tpage=None, qcols=2, qbreak=None, tbreak=None):
    """EXPL=[(ラベル, html)]、Q=[(文, 図, ヒント, 答え欄あり)]、QA=[(答え, steps, まちがい, 解答図)]、
    T=[(文, 図, 答え欄あり)]、TA 同様、*SPLIT=解答ページの区切り番号、tpage=チェックテストで×のとき読み直す解説のページ番号"""
    P = list(EXPL)
    grid = f'<div class="grid" style="grid-template-columns:{" ".join(["1fr"]*qcols)}">'
    qb = [qbox(i, U[i], q[0], q[1], q[2], ans=q[3]) for i, q in enumerate(Q)]
    if qbreak:
        P.append(("確認問題", howto() + grid + "".join(qb[:qbreak]) + '</div>'))
        P.append(("確認問題", grid + "".join(qb[qbreak:]) + '</div>' + record(U)))
    else:
        body = howto() + (f'<div style="font-weight:bold;margin:3px 0">{lead}</div>' if lead else '') + grid + "".join(qb) + '</div>' + record(U)
        P.append(("確認問題", body))
    A = [aq(U, i, Q[i][0], *QA[i]) for i in range(len(Q))]
    parts = [A[a:b] for a, b in zip([0] + QSPLIT, QSPLIT + [len(A)])]
    for k, part in enumerate(parts):
        lab = "確認問題　解答・解説" + (CIRC[k] if len(parts) > 1 else "")
        extra = REDO if k == 0 else ""
        tail = ('<div class="box"><div class="t">解き直しが終わったら</div>例：確認問題②と⑤が× → チェックテスト②と⑤を解く。全部○の人は全問解いて力だめし。</div>'
                if k == len(parts) - 1 else "")
        P.append((lab, extra + "".join(part) + tail))
    grid = f'<div class="grid" style="grid-template-columns:{" ".join(["1fr"]*qcols)}">'
    tb = [qbox(i, U[i], t[0], t[1], same=True, pt=PTS[i], ans=t[2]) for i, t in enumerate(T)]
    if tbreak:
        P.append(("チェックテスト", testhead(U) + grid + "".join(tb[:tbreak]) + '</div>'))
        P.append(("チェックテスト", grid + "".join(tb[tbreak:]) + '</div>'))
    else:
        P.append(("チェックテスト", testhead(U) + grid + "".join(tb) + '</div>'))
    tp = tpage or [1] * len(T)
    B = [aq(U, i, T[i][0], *TA[i][:4], go=False, p=tp[i]) for i in range(len(T))]
    parts = [B[a:b] for a, b in zip([0] + TSPLIT, TSPLIT + [len(B)])]
    for k, part in enumerate(parts):
        P.append(("チェックテスト　解答・解説" + (CIRC[k] if len(parts) > 1 else ""), "".join(part)))
    html = [page(lab, "中1 数学", TITLE, b, i + 1, len(P), TITLE) for i, (lab, b) in enumerate(P)]
    asyncio.run(build(NAME, html))
