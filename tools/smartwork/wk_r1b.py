"""理科 学校ワーク 中1 光・音・力（幡羅中・上柴中 p.104〜135：同じワーク）。中身は src/w_r1b.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
GRADE, SUBJ = "中1", "理科"
import rk; rk.U.clear()      # 学校ワークごとに単元表を分ける
import w_r1b as _w
UNITS, ROWS = rk.units(), rk.rows()
SCHOOLS = {"中1 幡羅中": None, "中1 上柴中": None}
