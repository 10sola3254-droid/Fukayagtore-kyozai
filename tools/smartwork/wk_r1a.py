"""理科 学校ワーク 中1 大地（幡羅中 p.76〜103、上柴中 p.84〜103：同じワーク）。中身は src/w_r1a.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
GRADE, SUBJ = "中1", "理科"
import rk; rk.U.clear()      # 学校ワークごとに単元表を分ける
import w_r1a as _w
UNITS, ROWS = rk.units(), rk.rows()
SCHOOLS = {"中1 幡羅中": None, "中1 上柴中": [u[0] for u in UNITS if int(u[0]) >= 84]}
