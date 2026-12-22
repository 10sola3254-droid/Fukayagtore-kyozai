"""理科 学校ワーク 中2 川本中 電気（p.92〜128）。中身は src/w_r2e.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
GRADE, SUBJ = "中2", "理科"
import rk; rk.U.clear()      # 学校ワークごとに単元表を分ける
import w_r2e as _w
UNITS, ROWS = rk.units(), rk.rows()
SCHOOLS = {"中2 川本中": None}
