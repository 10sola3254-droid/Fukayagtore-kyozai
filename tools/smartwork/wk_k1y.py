"""国語 学校ワーク 中1「よくわかる国語の学習1」p.72〜140（2026-12-24 先生の指示：3学期期末の範囲。2学期期末までの範囲は入れない）。中身は src/dk1a〜1d.py、部品は src/kk.py・src/kk_book.py
元のスキャンの書きこみ・指は koku1_prep.py で消した。「読みを広げる」（p.92・110〜113・134〜137）は入れていない（教科書以外の文章）。
SCHOOLS：先生の範囲表（2026年度 1学期〜2学期期末）で、すでに出た単元を引いた残り"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
import kk, dk1a, dk1b, dk1c, dk1d
GRADE, SUBJ, EASY = "中1", "国語", False
A, B, N = "kokugo-work-1-a.pdf", "kokugo-work-1-b.pdf", 29          # A＝0〜28枚目（p.72〜103）、B＝29枚目〜（p.104〜140）
def _fix(M, view):
    """位置：1a・1b は確認画像（1000×1620 に入れた大きさ）で測ったので、幅1000にもどす"""
    out = []
    for u in M.U:
        def p(s):
            n, x, y = map(int, s.split(',')); f = SCALE.get(u[3][n - 1], 1.004) if view else 1
            return f'{n},{round(x * f)},{round(y * f)}'
        S = [(a, b, p(c), [(q[0], q[1], p(q[2]), *q[3:]) for q in Q]) for a, b, c, Q in u[5]]
        out.append((u[0], u[1], u[2], [(A, i + 1) if i < N else (B, i - N + 1) for i in u[3]], u[4], S))
    return out
SCALE = {1: 1.028, 5: 1.019, 7: 1.059, 9: 1.026, 13: 1.021, 18: 1.022, 22: 1.024, 28: 1.029, 30: 1.029, 32: 1.021, 34: 1.026, 38: 1.021, 40: 1.035, 44: 1.008}          # 枚数→倍率（縦に長いページだけ）
U = _fix(dk1a, 1) + _fix(dk1b, 1) + _fix(dk1c, 0) + _fix(dk1d, 0); UNITS, ROWS = kk.units(U), kk.rows(U)
ALL = [u[0] for u in U]; fr = lambda n, *x: [k for k in ALL if int(k) >= n or k in x]
SCHOOLS = {"中1 上柴中": fr(93, "72", "75"),          # 2学期：竹取・故事成語・河童・オツベル（ワーク p.55〜59・64〜71・77〜92）
           "中1 幡羅中": None,                            # 2学期：〜故事成語（ワーク p.71まで）
           "中1 岡部中": fr(94),                          # 2学期：〜日本語の文字（ワーク p.93まで）
           "中1 藤沢中": fr(104, "72", "77"),             # 2学期：漢字p.75〜76、オツベル〜漢字の音と訓（ワーク p.80〜103）
           "中1 三尻中": fr(77)}                          # 2学期：〜蜘蛛の糸（ワーク p.38〜76・94・95）
SCHOOLS["中1 三尻中"].remove("94")
