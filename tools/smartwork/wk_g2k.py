"""社会（地理）学校ワーク 中2 上柴中（p.28〜80）。中身は src/w_g2k.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
GRADE, SUBJ, KIND = "中2", "社会", "地理"
import rk; rk.U.clear()
import w_g2k as _w
UNITS, ROWS = rk.units(), rk.rows()
SCHOOLS = {"中2 上柴中": None}
