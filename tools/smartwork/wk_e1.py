"""英語スマートワーク 中1（NEW HORIZON 準拠）。中身は src/e1.txt"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
GRADE, SUBJ, BOOK = "中1", "英語", "スマートワーク"
import rk; rk.U.clear()      # 学校ワークごとに単元表を分ける
import w_e1 as _w
UNITS, ROWS = rk.units(), rk.rows()
# 学校ごとの3学期期末の範囲（範囲表 Book1.xlsx：2学期期末2026の続き＋去年の実績・予想）。None＝全部
_k = ["168", "174", "180", "188", "194"]      # Here We Go!（三尻中）：過去形・was／were・過去進行形だけ文法が合う
SCHOOLS = {"中1 上柴中": None, "中1 幡羅中": None, "中1 岡部中": None, "中1 藤沢中": None, "中1 三尻中": _k}
