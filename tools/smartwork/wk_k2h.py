"""国語 学校ワーク 中2 江南中 p.83〜87・96〜104・114〜130（2026-12-23 先生の指示：3学期期末の範囲）。中身は src/dk2h.py。ワークに解答がないため、答えは自分で解いたもの"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
import kk, dk2h
GRADE, SUBJ, EASY = "中2", "国語", False
import dk2h_natsu; U = [x for x in dk2h.U if x[0] == "83"] + [dk2h_natsu.N96] + [x for x in dk2h.U if x[0] != "83"]; UNITS, ROWS = kk.units(U), kk.rows(U)
SCHOOLS = {"中2 江南中": None}
