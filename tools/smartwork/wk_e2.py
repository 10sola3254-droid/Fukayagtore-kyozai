"""英語スマートワーク 中2（NEW HORIZON 準拠）。中身は src/e2.txt"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
GRADE, SUBJ, BOOK = "中2", "英語", "スマートワーク"
import rk; rk.U.clear()      # 学校ワークごとに単元表を分ける
import w_e2 as _w
UNITS, ROWS = rk.units(), rk.rows()
# 学校ごとの3学期期末の範囲（範囲表 Book1.xlsx：2学期期末2026の続き＋去年の実績・予想）。None＝全部
_f = lambda n: [u[0] for u in UNITS if int(u[0]) >= n]
_h = ["132", "138", "144", "150", "170", "176", "182", "188"]      # Here We Go!（三尻中・江南中）：比較・受け身だけ文法が合う
SCHOOLS = {"中2 上柴中": None, "中2 川本中": None, "中2 南中": _f(126), "中2 藤沢中": _f(132), "中2 幡羅中": _f(150), "中2 明戸中": _f(150), "中2 三尻中": _h, "中2 江南中": _h}
