"""国語 学校ワーク 中2 江南中 p.83〜87・114〜130（2026-12-23 先生の指示：3学期期末の範囲）。中身は src/dk2h.py。ワークに解答がないため、答えは自分で解いたもの"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
import kk, dk2h
GRADE, SUBJ, EASY = "中2", "国語", False
U = dk2h.U; UNITS, ROWS = kk.units(U), kk.rows(U)
SCHOOLS = {"中2 江南中": None}
