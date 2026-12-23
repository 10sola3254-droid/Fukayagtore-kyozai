"""理科 冬休み課題 中2 川本中（実戦問題 p.108〜127）。中身は src/w_r2l.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
GRADE, SUBJ, BOOK = "中2", "理科", "冬休み課題"
import rk; rk.U.clear()
import w_r2l as _w
UNITS, ROWS = rk.units(), rk.rows()
SCHOOLS = {"中2 川本中": None}
