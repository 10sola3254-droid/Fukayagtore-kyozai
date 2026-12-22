"""理科 学校ワーク 中2 三尻中 天気（p.74〜91）。川本中と同じワーク。中身は src/w_r2d.py、位置は src/remap.py で移す"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
GRADE, SUBJ = "中2", "理科"
import rk; rk.U.clear()      # 学校ワークごとに単元表を分ける
sys.modules.pop('w_r2d', None)      # 川本中（wk_r2d）で読んだあとでも、はじめから組みなおす
import w_r2d as _w
from remap import remap
remap({("rika-work-kawa2-tenki.pdf", p + 3): ("rika-work-mika2-tenki.pdf", p) for p in range(1, 17)}, "r2f")
UNITS, ROWS = rk.units(), rk.rows()
SCHOOLS = {"中2 三尻中": None}
