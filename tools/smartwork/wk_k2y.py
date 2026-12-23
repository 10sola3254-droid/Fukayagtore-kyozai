"""国語 学校ワーク 中2「よくわかる国語の学習2」p.81〜140（2026-12-23 先生の指示：3学期期末の範囲。2学期期末までの範囲は入れない）。中身は src/dk2y1〜3.py、部品は src/kk.py・src/kk_book.py
SCHOOLS：先生の範囲表（2026年度 1学期中間〜2学期期末）で、すでに出た単元を引いた残り"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
import kk, dk2y1, dk2y2, dk2y3
GRADE, SUBJ, EASY = "中2", "国語", False
U = dk2y1.U + dk2y2.U + dk2y3.U; UNITS, ROWS = kk.units(U), kk.rows(U)
ALL = [u[0] for u in U]; no = lambda *x: [k for k in ALL if k not in x]
SCHOOLS = {"中2 上柴中": None, "中2 幡羅中": None, "中2 川本中": None,
           "中2 藤沢中": no("94", "102"), "中2 三尻中": no("94"), "中2 明戸中": no("94", "106", "115"),
           "中2 南中": no("118")}          # 南中：2学期期末の国語は範囲が未発表。発表されたら見直す
