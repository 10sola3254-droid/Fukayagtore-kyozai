"""社会 冬休み課題 中2 上柴中（歴史復習テスト 近代世界史編④〜⑥・近世編⑬〜⑮）。漢字すべてにふりがな（2026-12-24 先生の指示）。中身は src/x2h.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
GRADE, SUBJ, KIND, BOOK, EASY, FURI, NP = "中2", "社会", "社会", "冬休み課題", True, True, True      # NP：くわしい解説を、問題と同じページで切る
EZZ = (1.12, 656)
KSZ = (1.0, 734)      # くわしい解説の倍率
import rk; rk.U.clear()
import w_x2h as _w
UNITS, ROWS = rk.units(), rk.rows()
SCHOOLS = {"中2 上柴中": None}
