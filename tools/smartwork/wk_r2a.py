"""理科 学校ワーク 中2 上柴中 天気（p.86〜103）。中身は src/w_r2a.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
GRADE, SUBJ = "中2", "理科"
import rk; rk.U.clear()      # 学校ワークごとに単元表を分ける
import w_r2a as _w
UNITS, ROWS = rk.units(), rk.rows()
SCHOOLS = {"中2 上柴中": None}
