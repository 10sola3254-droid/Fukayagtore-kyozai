"""やさしい教科書（中1）：学校ワークのデータ（dk1a〜1d の V）から、教科書の場所を取る"""
import dk1a, dk1b, dk1c, dk1d
U = {u[0]: u for M in (dk1a, dk1b, dk1c, dk1d) for u in M.U}
def v(u, sec, lb, k=0):
    s = next(s for s in U[u][5] if s[0] == sec); q = next(q for q in s[3] if q[1] == lb); p, t = [b[2:] for b in q[5] if b[0] == 'V'][k].split('|', 1); return t, int(p)
