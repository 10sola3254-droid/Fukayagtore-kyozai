"""理科 学校ワーク 中2 三尻中 電気（p.92〜125）。川本中と同じワーク。中身は src/w_r2e.py・w_r2e2.py、位置は src/remap.py で移す"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
GRADE, SUBJ = "中2", "理科"
import rk; rk.U.clear()      # 学校ワークごとに単元表を分ける
for m in ('w_r2e', 'w_r2e2'): sys.modules.pop(m, None)      # 川本中（wk_r2e）で読んだあとでも、はじめから組みなおす
import w_r2e as _w
from remap import remap
K, M = "rika-work-kawa2-denki%d.pdf", "rika-work-mika2-denki.pdf"
remap({**{(K % 1, p): (M, p) for p in range(1, 22)}, **{(K % 2, p): (M, p + 21) for p in range(1, 12)}}, "r2g")
UNITS, ROWS = rk.units(), rk.rows()
SCHOOLS = {"中2 三尻中": None}
