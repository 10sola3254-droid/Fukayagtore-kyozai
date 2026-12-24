"""社会 冬休み課題 中1 上柴中（気候帯・宗教の復習／歴史マスターへの道 1〜7）。中身は src/x1s.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
GRADE, SUBJ, KIND, BOOK, EASY = "中1", "社会", "社会", "冬休み課題", True
EZZ = (1, 734)
import rk; rk.U.clear()
import w_x1s as _w
UNITS, ROWS = rk.units(), rk.rows()
SCHOOLS = {"中1 上柴中": None}
