"""理科 学校ワーク 中2 明戸中 気象（p.52〜59）。中身は src/w_r2j.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
GRADE, SUBJ = "中2", "理科"
import rk; rk.U.clear()      # 学校ワークごとに単元表を分ける
import w_r2j as _w
UNITS, ROWS = rk.units(), rk.rows()
SCHOOLS = {"中2 明戸中": None}
